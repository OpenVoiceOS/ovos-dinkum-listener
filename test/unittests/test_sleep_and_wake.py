"""Sleep mode on the bus (OVOS-AUDIO-IN-1, sections 6.1 to 6.4).

A real ``DinkumVoiceLoop`` in a real service. The hotword engines, the
microphone and the STT plugin are mocks.
"""
import unittest
from unittest.mock import MagicMock, Mock, patch

from ovos_bus_client.message import Message
from ovos_plugin_manager.templates.stt import StreamingSTT
from ovos_spec_tools import SpecMessage
from ovos_utils.fakebus import FakeBus

from ovos_dinkum_listener.service import OVOSDinkumVoiceService
from ovos_dinkum_listener.voice_loop.voice_loop import DinkumVoiceLoop, ListeningState

CHUNK = bytes(2048)
STARTED = str(SpecMessage.LISTENER_RECORD_STARTED.value)
ENDED = str(SpecMessage.LISTENER_RECORD_ENDED.value)
AWOKEN = str(SpecMessage.LISTENER_AWOKEN.value)


class _Config(dict):
    """A configuration that the test owns, in place of the files on the device."""

    def set_config_update_handlers(self, bus):
        pass

    def set_config_watcher(self, callback):
        pass


class TestSleepAndWake(unittest.TestCase):
    def setUp(self):
        self.config = _Config(listener={"silence_end": 0.7})
        for name in ("Configuration", "OVOSVADFactory", "OVOSMicrophoneFactory"):
            patcher = patch(f"ovos_dinkum_listener.service.{name}",
                            Mock(return_value=self.config))
            patcher.start()
            self.addCleanup(patcher.stop)
        # another test module leaves a mock in the place of the class
        patcher = patch("ovos_dinkum_listener.service.DinkumVoiceLoop", DinkumVoiceLoop)
        patcher.start()
        self.addCleanup(patcher.stop)

        bus = FakeBus()
        bus.started_running = True
        self.hotwords = Mock()
        self.hotwords.found.return_value = None
        self.hotwords.get_ww.return_value = {"sound": None}
        self.stt = MagicMock(spec=StreamingSTT)
        self.service = OVOSDinkumVoiceService(
            bus=bus, stt=self.stt, hotwords=self.hotwords, disable_fallback=True)
        self.loop = self.service.voice_loop
        self.loop.listenword_audio_callback = None
        self.loop.wakeupword_audio_callback = None
        self.loop._is_running = True

        self.events = []
        for topic in (STARTED, ENDED, AWOKEN):
            bus.on(topic, lambda message, topic=topic: self.events.append(topic))

    def hear_wake_word(self):
        """The wake word while asleep: the loop waits for the wake-up word."""
        self.hotwords.found.return_value = "hey_mycroft"
        self.loop._before_wakeup(CHUNK)
        self.hotwords.found.return_value = None

    def test_listen_opens_a_capture_when_awake(self):
        self.service._handle_listen(Message(SpecMessage.MIC_LISTEN))
        self.assertEqual(self.events, [STARTED])
        self.assertEqual(self.loop.state, ListeningState.BEFORE_COMMAND)

    def test_listen_is_ignored_while_asleep(self):
        self.loop.go_to_sleep()
        self.service._handle_listen(Message(SpecMessage.MIC_LISTEN))
        self.assertEqual(self.events, [])
        self.assertEqual(self.loop.state, ListeningState.SLEEPING)
        self.stt.stream_start.assert_not_called()

    def test_listen_is_ignored_while_the_loop_waits_for_the_wake_up_word(self):
        self.loop.go_to_sleep()
        self.hear_wake_word()
        self.service._handle_listen(Message(SpecMessage.MIC_LISTEN))
        self.assertEqual(self.events, [STARTED])
        self.assertEqual(self.loop.state, ListeningState.CHECK_WAKE_UP)

    def test_wake_up_ends_sleep_mode(self):
        self.loop.go_to_sleep()
        self.service._handle_wake_up(Message("recognizer_loop:wake_up"))
        self.assertEqual(self.events, [AWOKEN])
        self.assertEqual(self.loop.state, ListeningState.DETECT_WAKEWORD)

    def test_wake_up_does_nothing_when_awake(self):
        """A command that is being recorded is not lost."""
        self.loop.state = ListeningState.IN_COMMAND
        self.service._handle_wake_up(Message("recognizer_loop:wake_up"))
        self.assertEqual(self.events, [])
        self.assertEqual(self.loop.state, ListeningState.IN_COMMAND)

    def test_the_record_ends_when_no_wake_up_word_follows(self):
        self.loop.go_to_sleep()
        self.hear_wake_word()
        self.assertEqual(self.events, [STARTED])
        self.loop.last_ww -= 11
        self.loop._detect_wakeup(CHUNK)
        self.assertEqual(self.events, [STARTED, ENDED])
        self.assertEqual(self.loop.state, ListeningState.SLEEPING)

    def test_the_record_ends_when_the_bus_ends_the_wait(self):
        self.loop.go_to_sleep()
        self.hear_wake_word()
        self.service._handle_wake_up(Message("recognizer_loop:wake_up"))
        self.assertEqual(self.events, [STARTED, AWOKEN, ENDED])

    def test_the_wake_up_word_ends_sleep_mode(self):
        self.loop.go_to_sleep()
        self.hear_wake_word()
        self.hotwords.found.return_value = "wake_up"
        self.loop._detect_wakeup(CHUNK)
        self.assertEqual(self.events, [STARTED, AWOKEN, ENDED])
        self.assertEqual(self.loop.state, ListeningState.DETECT_WAKEWORD)

    def test_the_wake_word_ends_sleep_mode_when_no_wake_up_word_is_loaded(self):
        self.hotwords.wakeup_words = {}
        self.loop.go_to_sleep()
        self.hear_wake_word()
        self.assertEqual(self.events, [STARTED, AWOKEN, ENDED])
        self.assertEqual(self.loop.state, ListeningState.DETECT_WAKEWORD)
        # the next wake word opens a capture
        self.hotwords.found.return_value = "hey_mycroft"
        self.loop._detect_ww(CHUNK)
        self.assertEqual(self.loop.state, ListeningState.BEFORE_COMMAND)

    def test_a_recording_that_ends_sleep_mode_is_announced(self):
        self.loop.go_to_sleep()
        self.service._handle_change_state(
            Message("recognizer_loop:state.set", {"state": "recording"}))
        self.assertEqual(self.events, [AWOKEN, STARTED])
        self.assertEqual(self.loop.state, ListeningState.RECORDING)

    def test_a_state_change_that_ends_sleep_mode_is_announced(self):
        self.loop.go_to_sleep()
        self.service._handle_change_state(
            Message("recognizer_loop:state.set", {"state": "wakeword"}))
        self.assertEqual(self.events, [AWOKEN])
        self.assertEqual(self.loop.state, ListeningState.DETECT_WAKEWORD)

    def test_a_configuration_reload_does_not_end_sleep_mode(self):
        self.loop.go_to_sleep()
        self.config["listener"]["silence_end"] = 1.5
        self.service.reload_configuration()
        self.assertTrue(self.loop.running)

        def read_chunk():
            self.loop.chunk_callback = lambda info: self.loop.stop()
            return CHUNK

        self.loop.mic = Mock(chunk_size=len(CHUNK), sample_width=2, read_chunk=read_chunk)
        self.loop.run()
        self.assertEqual(self.loop.state, ListeningState.SLEEPING)
        self.assertEqual(self.events, [])


if __name__ == "__main__":
    unittest.main()
