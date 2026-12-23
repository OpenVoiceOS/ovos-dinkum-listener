"""A configuration reload keeps the microphone of ``listener.microphone``."""
import unittest
from unittest.mock import MagicMock, Mock, patch

from ovos_plugin_manager.templates.stt import StreamingSTT
from ovos_utils.fakebus import FakeBus

from ovos_dinkum_listener.service import OVOSDinkumVoiceService


class _Config(dict):
    """A configuration that the test owns, in place of the files on the device."""

    def set_config_update_handlers(self, bus):
        pass

    def set_config_watcher(self, callback):
        pass


class TestReloadMicrophone(unittest.TestCase):
    def setUp(self):
        self.microphone = {"module": "my-mic", "my-mic": {"device": "plughw:1"}}
        self.config = _Config(listener={"silence_end": 0.7, "microphone": self.microphone})
        for name, new in (
            ("Configuration", Mock(return_value=self.config)),
            ("OVOSVADFactory", Mock()),
            ("OVOSMicrophoneFactory", Mock()),
        ):
            patcher = patch(f"ovos_dinkum_listener.service.{name}", new)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.create = new.create

    def start_service(self):
        bus = FakeBus()
        bus.started_running = True
        return OVOSDinkumVoiceService(
            bus=bus, stt=MagicMock(spec=StreamingSTT), hotwords=Mock(), disable_fallback=True)

    def test_startup_reads_the_listener_section(self):
        self.start_service()
        self.create.assert_called_once_with(self.microphone)

    def test_a_change_of_another_listener_key_keeps_the_microphone(self):
        service = self.start_service()
        self.config["listener"]["silence_end"] = 1.5
        service.reload_configuration()
        self.assertEqual([call.args[0] for call in self.create.call_args_list],
                         [self.microphone, self.microphone])

    def test_a_change_of_the_microphone_is_applied(self):
        service = self.start_service()
        self.config["listener"]["microphone"] = {"module": "other-mic"}
        service.reload_configuration()
        self.assertEqual(self.create.call_args.args[0], {"module": "other-mic"})

    def test_a_top_level_microphone_key_is_not_read(self):
        service = self.start_service()
        self.config["microphone"] = {"module": "other-mic"}
        service.reload_configuration()
        self.create.assert_called_once_with(self.microphone)

    def test_the_default_microphone_is_alsa(self):
        del self.config["listener"]["microphone"]
        service = self.start_service()
        self.config["listener"]["silence_end"] = 1.5
        service.reload_configuration()
        self.assertEqual([call.args[0] for call in self.create.call_args_list],
                         [{"module": "ovos-microphone-plugin-alsa"}] * 2)


if __name__ == "__main__":
    unittest.main()
