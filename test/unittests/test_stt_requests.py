"""What the STT plugins get, and when the fallback plugin runs."""
import base64
import unittest
from unittest.mock import Mock, patch

from ovos_bus_client.message import Message
from ovos_plugin_manager.templates.stt import StreamingSTT, StreamThread
from ovos_spec_tools import SpecMessage
from ovos_utils.fakebus import FakeBus

from ovos_dinkum_listener.plugins import FakeStreamingSTT
from ovos_dinkum_listener.service import OVOSDinkumVoiceService
from ovos_dinkum_listener.voice_loop.voice_loop import DinkumVoiceLoop, ListeningState

CHUNK = bytes(200)
UNKNOWN = "recognizer_loop:speech.recognition.unknown"


class _Thread(StreamThread):
    def handle_audio_stream(self, audio, language):
        self.text = f"{language} {sum(len(chunk) for chunk in audio)}"


class _StreamingSTT(StreamingSTT):
    """A plugin with a stream of its own. The text is the language and the
    number of bytes that the stream got."""
    streams = 0

    def create_streaming_thread(self):
        self.streams += 1
        return _Thread(self.queue, self.lang)


def _wrapped(text):
    """A plugin that does not stream, in the wrapper of the listener."""
    engine = Mock()
    engine.transcribe.return_value = [(text, 1.0)]
    return FakeStreamingSTT(engine, {"lang": "en-US"})


class TestBase64Audio(unittest.TestCase):
    def request(self, handler, stt, **data):
        """The messages that answer a request with one chunk of audio."""
        mic = Mock(sample_rate=16000, sample_width=2, chunk_size=64)
        bus = FakeBus()
        messages = []
        for topic in (SpecMessage.UTTERANCE, UNKNOWN, "recognizer_loop:b64_transcribe.response"):
            bus.on(topic, messages.append)
        service = Mock(bus=bus, voice_loop=Mock(
            stt=stt, mic=mic, sample_rate=16000, sample_width=2, min_stt_confidence=0.6))
        data = {"audio": base64.b64encode(CHUNK).decode(), "lang": "es-ES", **data}
        handler(service, Message("request", data))
        return messages

    def test_audio_reaches_a_streaming_plugin(self):
        message, = self.request(OVOSDinkumVoiceService._handle_b64_audio,
                                _StreamingSTT({"lang": "en-US"}))
        self.assertEqual(message.data, {"utterances": ["es-ES 200"], "lang": "es-ES"})

    def test_audio_to_transcribe_reaches_a_streaming_plugin(self):
        message, = self.request(OVOSDinkumVoiceService._handle_b64_transcribe,
                                _StreamingSTT({"lang": "en-US"}))
        self.assertEqual([tuple(t) for t in message.data["transcriptions"]], [("es-ES 200", 1.0)])

    def test_a_stream_has_the_sample_rate_of_the_microphone(self):
        message, = self.request(OVOSDinkumVoiceService._handle_b64_audio,
                                _StreamingSTT({"lang": "en-US"}), sample_rate=8000)
        self.assertGreater(int(message.data["utterances"][0].split()[1]), 380)

    def test_the_stream_of_the_microphone_stays_open(self):
        stt = _wrapped("hello")
        stt.stream_start()
        self.addCleanup(stt.stream_stop)
        stream = stt.stream
        message, = self.request(OVOSDinkumVoiceService._handle_b64_transcribe, stt)
        self.assertEqual([tuple(t) for t in message.data["transcriptions"]], [("hello", 1.0)])
        self.assertIs(stt.stream, stream)

    def test_an_empty_transcription_is_not_an_utterance(self):
        for text in ("", None):
            with self.subTest(text=text):
                message, = self.request(OVOSDinkumVoiceService._handle_b64_audio, _wrapped(text))
                self.assertEqual(message.msg_type, UNKNOWN)


class TestCommand(unittest.TestCase):
    def transcribe(self, stt, fallback=None, context=None):
        """The text and the context of a command of three chunks."""
        loop = DinkumVoiceLoop(
            mic=Mock(sample_rate=16000, sample_width=2, chunk_size=64, seconds_per_chunk=0.1),
            hotwords=Mock(), stt=stt, fallback_stt=fallback, vad=Mock(),
            transformers=Mock(transform=lambda audio: (audio, dict(context or {}))),
            text_callback=Mock(), vad_pre_wake_enabled=False)
        plugins = [plugin for plugin in (stt, fallback) if plugin]
        for plugin in plugins:
            plugin.stream_start()
            self.addCleanup(plugin.stream_stop)
        for _ in range(3):
            loop.stt_audio_bytes += CHUNK
            for plugin in plugins:
                plugin.stream_data(CHUNK)
        config = {"lang": "en-US", "secondary_langs": ["es-ES"]}
        with patch("ovos_dinkum_listener.voice_loop.voice_loop.Configuration",
                   return_value=config):
            loop._after_cmd(CHUNK)
        return loop.text_callback.call_args.args

    def test_a_streaming_plugin_uses_the_detected_language(self):
        texts, _ = self.transcribe(_StreamingSTT({"lang": "en-US"}), context={"stt_lang": "es-ES"})
        self.assertEqual(texts, [("es-ES 600", 1.0)])

    def test_a_streaming_fallback_uses_the_detected_language(self):
        texts, _ = self.transcribe(_wrapped(""), _StreamingSTT({"lang": "en-US"}),
                                   context={"stt_lang": "es-ES"})
        self.assertEqual(texts, [("es-ES 600", 1.0)])

    def test_the_stream_is_kept_when_its_language_is_detected(self):
        stt = _StreamingSTT({"lang": "en-US"})
        texts, _ = self.transcribe(stt, context={"stt_lang": "en-GB"})
        self.assertEqual(texts, [("en-US 600", 1.0)])
        self.assertEqual(stt.streams, 1)

    def test_a_wrapped_plugin_uses_the_detected_language(self):
        stt = _wrapped("hola")
        self.transcribe(stt, context={"stt_lang": "es-ES"})
        self.assertEqual(stt.engine.transcribe.call_args.args[1], "es-ES")

    def test_the_fallback_runs_when_the_transcription_is_empty(self):
        for text in ("", None, " "):
            with self.subTest(text=text):
                texts, _ = self.transcribe(_wrapped(text), _wrapped("from the fallback"))
                self.assertEqual(texts, [("from the fallback", 1.0)])

    def capture(self, fallback, silent, stt=None):
        """The text of a capture from the wake word on. The default primary plugin hears nothing."""
        stt = stt or _wrapped("")
        for plugin in (stt, fallback):
            # the thread of a stream keeps the interpreter alive
            self.addCleanup(plugin.stream_stop)
        mic = Mock(sample_rate=16000, sample_width=2, chunk_size=len(CHUNK), seconds_per_chunk=0.1)
        vad = Mock()
        vad.is_silence.side_effect = lambda chunk: silent or loop.state == ListeningState.IN_COMMAND
        loop = DinkumVoiceLoop(
            mic=mic, hotwords=Mock(), stt=stt, fallback_stt=fallback, vad=vad,
            transformers=Mock(transform=lambda audio: (audio, {})),
            text_callback=Mock(), vad_pre_wake_enabled=False)
        loop.hotwords.found.return_value = "hey_mycroft"
        loop.hotwords.get_ww.return_value = {"sound": None}
        loop._detect_ww(CHUNK)
        for _ in range(200):
            if loop.state == ListeningState.AFTER_COMMAND:
                break
            step = loop._in_cmd if loop.state == ListeningState.IN_COMMAND else loop._before_cmd
            step(CHUNK)
        loop._after_cmd(CHUNK)
        return loop.text_callback.call_args.args[0]

    def test_a_wake_without_speech_does_not_reach_the_fallback(self):
        fallback = _wrapped("from the fallback")
        self.assertEqual(self.capture(fallback, silent=True), [])
        fallback.engine.transcribe.assert_not_called()

    def test_a_failed_plugin_reaches_the_fallback_after_a_short_word(self):
        """A short word does not start a command, so the capture has no IN_COMMAND state."""
        stt = _wrapped("")
        stt.engine.transcribe.side_effect = ConnectionError
        self.assertEqual(self.capture(_wrapped("yes"), silent=True, stt=stt), [("yes", 1.0)])

    def test_speech_that_the_plugin_does_not_hear_reaches_the_fallback(self):
        fallback = _wrapped("from the fallback")
        self.assertEqual(self.capture(fallback, silent=False), [("from the fallback", 1.0)])

    def test_the_fallback_runs_when_the_replay_of_the_recording_fails(self):
        stt = _StreamingSTT({"lang": "en-US"})
        with patch("ovos_dinkum_listener.voice_loop.voice_loop.stream_recording",
                   side_effect=ConnectionError):
            texts, _ = self.transcribe(stt, _wrapped("from the fallback"),
                                       context={"stt_lang": "es-ES"})
        self.assertEqual(texts, [("from the fallback", 1.0)])

    def test_the_fallback_does_not_run_after_a_transcription(self):
        fallback = _wrapped("from the fallback")
        texts, _ = self.transcribe(_wrapped("hello"), fallback)
        self.assertEqual(texts, [("hello", 1.0)])
        fallback.engine.transcribe.assert_not_called()

    def test_no_transcription_at_all(self):
        """The context keeps the key that names the file of a saved recording."""
        texts, context = self.transcribe(_wrapped(""), _wrapped(None))
        self.assertEqual(texts, [])
        self.assertEqual(context["transcriptions"], [])


if __name__ == "__main__":
    unittest.main()
