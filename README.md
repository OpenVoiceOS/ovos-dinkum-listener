# OpenVoiceOS Dinkum Listener

<!-- agent-hint
covers: what the listener does, install, start, a minimal configuration, the page list
source: pyproject.toml, ovos_dinkum_listener/__main__.py, ovos_dinkum_listener/service.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

`ovos-dinkum-listener` is the voice input service of [OpenVoiceOS](https://openvoiceos.com).
It reads audio from the microphone and waits for a wake word.
Then it records the command, sends the audio to a Speech-to-Text (STT) plugin and puts the text on the message bus.

## Install

```bash
uv pip install --prerelease=allow "ovos-dinkum-listener[extras,linux]"
```

These pages describe prerelease versions, so the command allows prereleases.

| Extra | Packages |
| :--- | :--- |
| `extras` | `ovos-stt-plugin-server`, `ovos-vad-plugin-silero`, `ovos-microphone-plugin-sounddevice`, `ovos-ww-plugin-vosk`, `ovos_ww_plugin_precise_onnx`, `ovos-ww-plugin-wakeforge` |
| `linux` | `ovos-microphone-plugin-alsa` |

The `linux` extra needs `pyalsaaudio`, which PyPI ships as source code only.
Install a C compiler and the ALSA development files first.
On other systems, use only `extras`.
The default configuration then falls back to the `sounddevice` microphone plugin.

Without extras, install one STT plugin, one VAD plugin, one microphone plugin and one wake word plugin yourself.

## Start

Run the message bus of OpenVoiceOS first. Then start the listener in the same environment:

```bash
ovos-dinkum-listener
```

The command takes no options. It waits until it can connect to the message bus.
The log shows `Service ready` when the listener is ready.

## Configuration

The listener reads `mycroft.conf` through [ovos-config](https://github.com/OpenVoiceOS/ovos-config).
The default configuration of ovos-config names a plugin for each part. This example shows the main sections:

```json
{
  "listener": {
    "wake_word": "hey_mycroft",
    "microphone": {"module": "ovos-microphone-plugin-alsa"},
    "VAD": {"module": "ovos-vad-plugin-silero"}
  },
  "stt": {"module": "ovos-stt-plugin-server"}
}
```

The default STT plugin sends the audio of each command to a public server when you set no server address.
To use your own server, see [STT, VAD and microphone plugins](docs/plugins.md).

## Documentation

The [documentation index](docs/index.md) gives the reading order.

| Page | What you get there |
| :--- | :--- |
| [Configuration](docs/configuration.md) | Each key that the listener reads, with its default |
| [Wake words and hotwords](docs/hotwords.md) | Hotword entries, verifier plugins, sounds |
| [Voice loop](docs/voice-loop.md) | Listening modes, states, sleep, recording |
| [STT, VAD and microphone plugins](docs/plugins.md) | Plugin selection and fallbacks |
| [Audio transformers](docs/transformers.md) | Plugins that change the audio before STT |
| [Service and bus messages](docs/service.md) | Each message that the listener handles and sends |
| [Saved and uploaded audio](docs/recordings.md) | Audio files on disk and opt-in uploads |
| [Troubleshooting](docs/troubleshooting.md) | Causes and fixes for common problems |
| [False activations](docs/false-activations.md) | A script that measures recall and false activations |
| [OVOS technical manual: speech service](https://openvoiceos.github.io/beta-technical-manual/speech-service/) | The listener as a part of OpenVoiceOS |

## Credits

[Synesthesiam](https://github.com/synesthesiam) wrote the voice loop state machine for
[mycroft-dinkum](https://github.com/MycroftAI/mycroft-dinkum).

## License

Apache License 2.0. See [LICENSE](LICENSE).
The file `ovos_dinkum_listener/transformers.py` carries a BSD-3 notice of Neongecko.com Inc.
