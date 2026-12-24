"""Hybrid listening: a follow-up needs no wake word until ``listen_timeout`` ends."""
import time
import unittest
from collections import deque
from unittest.mock import Mock, patch

from ovos_bus_client.message import Message
from ovos_plugin_manager.templates.stt import StreamingSTT, StreamThread

from ovos_dinkum_listener.plugins import FakeStreamingSTT
from ovos_dinkum_listener.service import OVOSDinkumVoiceService
from ovos_dinkum_listener.voice_loop.voice_loop import (
    DinkumVoiceLoop,
    ListeningMode,
    ListeningState,
)

CHUNK_SIZE = 2048
SILENCE = bytes(CHUNK_SIZE)
SECONDS_PER_CHUNK = 0.128


def command(first):
    """Speech in chunks numbered from `first`, and the silence that ends it.

    The speech is long enough for `remove_silence`, which leaves an utterance
    with less than one second of speech as it is.
    """
    return [bytes([n]) * CHUNK_SIZE for n in range(first, first + 15)] + [SILENCE] * 8


# numbered too, so that a test can see which of them reach the plugin
QUIET = [bytes([n]) * CHUNK_SIZE for n in range(101, 111)]


def is_silence(chunk):
    return chunk == SILENCE or chunk in QUIET


def heard(chunks):
    """The numbers of the chunks that reached the plugin."""
    return " ".join(str(chunk[0]) for chunk in chunks if chunk != SILENCE)


def split(audio):
    return [audio[i:i + CHUNK_SIZE] for i in range(0, len(audio), CHUNK_SIZE)]


COMMAND = command(1)
FOLLOW_UP = command(21)
FOLLOW_UP_TEXT = "21 22 23 24 25 26 27 28 29 30 31 32 33 34 35"


class _Thread(StreamThread):
    def handle_audio_stream(self, audio, language):
        self.text = heard(audio)


class _StreamingSTT(StreamingSTT):
    """A plugin with a stream of its own, which ends with each transcription."""

    def create_streaming_thread(self):
        return _Thread(self.queue, self.lang)


def _plain_stt():
    """A plugin without a stream, in the wrapper that the listener gives it."""
    engine = Mock(transcribe=lambda audio, lang: [(heard(split(audio.frame_data)), 1.0)])
    return FakeStreamingSTT(engine, {"lang": "en-US"})


class TestHybridListening(unittest.TestCase):
    def setUp(self):
        self.now = 1000.0
        patcher = patch.object(time, "time", side_effect=lambda: self.now)
        patcher.start()
        self.addCleanup(patcher.stop)

        self.hotwords = Mock()
        self.hotwords.found.return_value = None
        self.hotwords.get_ww.return_value = {"sound": None}
        self.texts = []
        self.loop = DinkumVoiceLoop(
            mic=Mock(chunk_size=CHUNK_SIZE, sample_width=2, 
                     seconds_per_chunk=SECONDS_PER_CHUNK),
            hotwords=self.hotwords,
            stt=_StreamingSTT({"lang": "en-US"}),
            fallback_stt=_StreamingSTT({"lang": "en-US"}),
            vad=Mock(is_silence=is_silence,
                     extract_speech=lambda audio: b"".join(
                         chunk for chunk in split(audio) if not is_silence(chunk))),
            transformers=Mock(transform=lambda audio: (audio, {})),
            remove_silence=True,
            vad_pre_wake_enabled=False,
            text_callback=lambda utterances, context: self.texts.append(utterances),
        )
        self.addCleanup(self.loop.stt.stream_stop)
        self.addCleanup(self.loop.fallback_stt.stream_stop)

    def hear(self, chunks, mode=ListeningMode.HYBRID, timeout=45):
        """Run the loop over `chunks`. The clock moves with the audio.

        A callable among the chunks runs before the next chunk is read.
        """
        chunks = list(chunks)

        def read_chunk():
            if not chunks:
                self.loop.stop()
                return None
            if callable(chunks[0]):
                chunks.pop(0)()
            self.now += SECONDS_PER_CHUNK
            return chunks.pop(0)

        self.loop.mic.read_chunk = read_chunk
        config = {"listener": {"hybrid_listen": mode == ListeningMode.HYBRID,
                               "listen_timeout": timeout}}
        with patch("ovos_dinkum_listener.voice_loop.voice_loop.Configuration",
                   return_value=config):
            self.loop.start()
            self.loop.run()

    def say_wake_word_first(self):
        self.hotwords.found.side_effect = lambda: (
            "hey_mycroft" if self.loop.last_ww == -1 else None)

    def test_a_follow_up_is_transcribed(self):
        self.say_wake_word_first()
        self.hear([SILENCE] + COMMAND + FOLLOW_UP)
        self.assertEqual(len(self.texts), 2)
        self.assertEqual(self.texts[1], [(FOLLOW_UP_TEXT, 1.0)])

    def test_a_plugin_without_a_stream_gets_the_whole_follow_up(self):
        for remove_silence in (True, False):
            with self.subTest(remove_silence=remove_silence):
                self.texts.clear()
                self.loop.stt = _plain_stt()
                self.addCleanup(self.loop.stt.stream_stop)
                self.loop.remove_silence = remove_silence
                self.say_wake_word_first()
                self.hear([SILENCE] + COMMAND + FOLLOW_UP)
                self.assertEqual(len(self.texts), 2)
                self.assertEqual(self.texts[1], [(FOLLOW_UP_TEXT, 1.0)])

    def test_a_longer_speech_begin_loses_no_speech(self):
        self.loop.speech_seconds = 0.8
        self.say_wake_word_first()
        self.hear([SILENCE] + COMMAND + FOLLOW_UP)
        self.assertEqual(self.texts[1:], [[(FOLLOW_UP_TEXT, 1.0)]])

    def test_a_listen_request_sends_no_more_old_audio_than_a_wake_word(self):
        def listen():
            OVOSDinkumVoiceService._handle_listen(
                Mock(voice_loop=self.loop, config={"confirm_listening": False}),
                Message("mycroft.mic.listen"))

        self.say_wake_word_first()
        self.hear([SILENCE] + COMMAND + QUIET + [listen] + FOLLOW_UP)
        self.assertEqual(self.texts[1:], [[(f"109 110 {FOLLOW_UP_TEXT}", 1.0)]])

    def test_the_audio_kept_before_a_wake_word_is_the_same_after_a_follow_up(self):
        self.loop.stt_chunks = deque([SILENCE] * 6, maxlen=6)
        self.loop._detect_ww(SILENCE)
        self.assertEqual(len(self.loop.stt_chunks), self.loop.num_stt_rewind_chunks)

    def test_the_loop_waits_for_a_follow_up_within_the_timeout(self):
        self.say_wake_word_first()
        self.hear([SILENCE] + COMMAND + [SILENCE] * 10, timeout=5)
        self.assertEqual(self.loop.state, ListeningState.WAITING_CMD)

    def test_the_wake_word_is_needed_after_the_timeout(self):
        self.say_wake_word_first()
        self.hear([SILENCE] + COMMAND + [SILENCE] * 60 + COMMAND, timeout=5)
        self.assertEqual(self.loop.state, ListeningState.DETECT_WAKEWORD)
        self.assertEqual(len(self.texts), 1)

    def test_an_activated_skill_restarts_the_timeout(self):
        self.loop.listen_mode = ListeningMode.HYBRID
        self.loop.listen_timeout = 5
        self.loop.state = ListeningState.WAITING_CMD
        self.loop.last_ww = self.now - 4
        OVOSDinkumVoiceService._handle_extend_listening(
            Mock(voice_loop=self.loop), Message("intent.service.skills.activated"))
        self.now += 4
        self.loop._wait_cmd(SILENCE)
        self.assertEqual(self.loop.state, ListeningState.WAITING_CMD)
        self.now += 2
        self.loop._wait_cmd(SILENCE)
        self.assertEqual(self.loop.state, ListeningState.DETECT_WAKEWORD)

    def test_the_loop_returns_to_the_vad_when_it_precedes_the_wake_word(self):
        self.loop.vad_pre_wake_enabled = True
        self.loop.listen_mode = ListeningMode.HYBRID
        self.loop.state = ListeningState.WAITING_CMD
        self.loop.last_ww = self.now - 46
        self.loop._wait_cmd(SILENCE)
        self.assertEqual(self.loop.state, ListeningState.PRE_WAKE_VAD)

    def test_continuous_listening_has_no_timeout(self):
        self.loop.listen_mode = ListeningMode.CONTINUOUS
        self.loop.state = ListeningState.WAITING_CMD
        self.loop.last_ww = -1
        self.loop._wait_cmd(SILENCE)
        self.assertEqual(self.loop.state, ListeningState.WAITING_CMD)


if __name__ == "__main__":
    unittest.main()
