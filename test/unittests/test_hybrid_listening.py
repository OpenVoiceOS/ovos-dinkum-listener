"""Hybrid listening: a follow-up needs no wake word until ``listen_timeout`` ends."""
import time
import unittest
from unittest.mock import Mock, patch

from ovos_bus_client.message import Message
from ovos_plugin_manager.templates.stt import StreamingSTT, StreamThread

from ovos_dinkum_listener.service import OVOSDinkumVoiceService
from ovos_dinkum_listener.voice_loop.voice_loop import (
    DinkumVoiceLoop,
    ListeningMode,
    ListeningState,
)

CHUNK_SIZE = 2048
SILENCE = bytes(CHUNK_SIZE)
SPEECH = b"\x02" * CHUNK_SIZE
COMMAND = [SPEECH] * 5 + [SILENCE] * 5


class _Thread(StreamThread):
    def handle_audio_stream(self, audio, language):
        self.text = f"{sum(chunk == SPEECH for chunk in audio)} chunks of speech"


class _StreamingSTT(StreamingSTT):
    """A plugin with a stream of its own, which ends with each transcription."""

    def create_streaming_thread(self):
        return _Thread(self.queue, self.lang)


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
            mic=Mock(chunk_size=CHUNK_SIZE, sample_width=2, seconds_per_chunk=0.1),
            hotwords=self.hotwords,
            stt=_StreamingSTT({"lang": "en-US"}),
            fallback_stt=_StreamingSTT({"lang": "en-US"}),
            vad=Mock(is_silence=lambda chunk: chunk != SPEECH),
            transformers=Mock(transform=lambda audio: (audio, {})),
            speech_seconds=0.1,
            silence_seconds=0.3,
            vad_pre_wake_enabled=False,
            text_callback=lambda utterances, context: self.texts.append(utterances),
        )
        self.addCleanup(self.loop.stt.stream_stop)
        self.addCleanup(self.loop.fallback_stt.stream_stop)

    def hear(self, chunks, mode=ListeningMode.HYBRID, timeout=45):
        """Run the loop over `chunks`. The clock moves with the audio."""
        chunks = list(chunks)

        def read_chunk():
            if not chunks:
                self.loop.stop()
                return None
            self.now += 0.1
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
        self.hear([SILENCE] + COMMAND + COMMAND)
        self.assertEqual(len(self.texts), 2)
        self.assertEqual(self.texts[1], [("5 chunks of speech", 1.0)])

    def test_the_loop_waits_for_a_follow_up_within_the_timeout(self):
        self.say_wake_word_first()
        self.hear([SILENCE] + COMMAND + [SILENCE] * 30, timeout=5)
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
