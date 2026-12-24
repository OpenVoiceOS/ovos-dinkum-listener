# Service and bus messages

<!-- agent-hint
covers: the service class, the bus messages that it handles and sends, configuration reload
source: ovos_dinkum_listener/service.py, ovos_dinkum_listener/__main__.py
generated: no
verify: python3 docs/check_examples.py
see: voice-loop.md, recordings.md
-->

This page is the reference for programs that talk to the listener.

The legacy names in this page come from
[ovos-spec-tools](https://github.com/OpenVoiceOS/ovos-spec-tools).
[ovos-bus-client](https://github.com/OpenVoiceOS/ovos-bus-client) applies them.
With its default settings, a client sends and receives both names.

## Messages that the listener handles

| Message | Legacy name | Effect |
| :--- | :--- | :--- |
| `ovos.mic.listen` | `mycroft.mic.listen` | Start a command with no wake word. |
| `mycroft.mic.mute` | - | Mute the microphone. |
| `mycroft.mic.unmute` | - | Unmute the microphone. |
| `mycroft.mic.mute.toggle` | - | Change the mute state. |
| `mycroft.mic.get_status` | - | Reply with `muted`. |
| `ovos.audio.output.started` | `recognizer_loop:audio_output_start` | Mute, with `mute_during_output`. |
| `ovos.audio.output.ended` | `recognizer_loop:audio_output_end` | Restore the mute state, with `mute_during_output`. |
| `ovos.listener.sleep` | `recognizer_loop:sleep` | Enter sleep mode. |
| `recognizer_loop:wake_up` | - | Reset the state and send `ovos.listener.awoken`. |
| `recognizer_loop:state.set` | - | Set `state`, `mode` or the two. Reply with `recognizer_loop:state`. |
| `recognizer_loop:state.get` | - | Reply with `recognizer_loop:state`. |
| `recognizer_loop:record_stop` | - | End recording mode. |
| `ovos.stop` | `mycroft.stop` | End recording mode. |
| `recognizer_loop:b64_audio` | - | Transcribe the audio and send it as an utterance. |
| `recognizer_loop:b64_transcribe` | - | Transcribe the audio and reply with the text. |
| `mycroft.audio.play_sound.response` | - | End the wait for the listen sound. |
| `volume.set.percent` | - | Remember the volume for `fake_barge_in`. |
| `mycroft.volume.increase` | - | Remember the volume for `fake_barge_in`. |
| `mycroft.volume.decrease` | - | Remember the volume for `fake_barge_in`. |
| `intent.service.skills.activated` | - | Record a time in hybrid mode. It does not end the wait for a follow-up. |
| `ovos.languages.stt` | - | Reply with the languages of the STT plugin. |
| `opm.stt.query` | - | Reply with the installed STT plugins. |
| `opm.ww.query` | - | Reply with the installed wake word plugins. |
| `opm.vad.query` | - | Reply with the installed VAD plugins. |

`recognizer_loop:state.set` accepts the states `wakeword`, `continuous`, `recording` and `sleeping`.
`wakeword` and `continuous` reset the state to the one of the current mode.
The handler applies `state` before `mode`.

The listener also answers `mycroft.voice.is_alive` and `mycroft.voice.is_ready`.
It loads the installer of [ovos-utils](https://github.com/OpenVoiceOS/ovos-utils),
which handles `ovos.pip.install` and `ovos.pip.uninstall` under the service name `ovos_dinkum_listener`.
The installer refuses these requests unless `skills.installer.allow_pip` is true.

## Messages that the listener sends

| Message | Legacy name | When |
| :--- | :--- | :--- |
| `ovos.listener.record.started` | `recognizer_loop:record_begin` | A recording starts. |
| `ovos.listener.record.ended` | `recognizer_loop:record_end` | A recording ends. |
| `ovos.listener.awoken` | `mycroft.awoken` | Sleep mode ends by the wake-up word or `recognizer_loop:wake_up`. |
| `ovos.utterance.handle` | `recognizer_loop:utterance` | The listener has the text of a command. |
| `recognizer_loop:speech.recognition.unknown` | - | A command gave no text. |
| `recognizer_loop:wakeword` | - | A listen word is detected. |
| `recognizer_loop:wakeupword` | - | A wake-up word is detected. |
| `recognizer_loop:stopword` | - | A stop word is detected. |
| `recognizer_loop:hotword` | - | A plain hotword is detected. |
| `recognizer_loop:state` | - | Reply with `mode` and `state`. |
| `recognizer_loop:b64_transcribe.response` | - | Reply with `transcriptions` and `lang`. |
| `ovos.audio.play_sound` | `mycroft.audio.play_sound` | A sound must play. |
| `mycroft.volume.get` | - | At startup, to read the volume. |
| `mycroft.volume.set` | - | Lower and restore the volume with `fake_barge_in`. |

A hotword with `bus_event` [sends its own message type](hotwords.md#what-a-detection-sends).

The data of `ovos.utterance.handle` is `{"utterances": [...], "lang": "..."}`.

## Base64 audio

A client without a microphone can send audio over the bus.
The two requests take this data:

| Field | Value | Default |
| :--- | :--- | :--- |
| `audio` | Raw PCM samples in base64 | required |
| `lang` | Language of the audio | language of the STT plugin |
| `sample_rate` | Samples per second | rate of the microphone |
| `sample_width` | Bytes per sample | width of the microphone |

`recognizer_loop:b64_transcribe` replies with a list of text and confidence pairs.
`recognizer_loop:b64_audio` drops results below `min_stt_confidence`.
It sends `ovos.utterance.handle`, or `recognizer_loop:speech.recognition.unknown` when no result stays.

The two requests use no audio transformer, no fallback plugin and no hallucination filter.
A streaming STT plugin that keeps the default methods of the plugin manager does not get this audio.
A `recognizer_loop:b64_transcribe` request during a voice command
[can stop the listener](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/299),
also with a non-streaming plugin such as the default one.
A `recognizer_loop:b64_audio` request can do this with a streaming plugin.

## Source validation

The listener checks `destination` in the context of `ovos.mic.listen` and `mycroft.audio.play_sound.response`.

- A message with no `destination` is accepted.
- A message with a `destination` must name one of `Audio.native_sources` exactly.
- For a list of destinations, one equal entry is enough.

## Configuration reload

The listener watches the configuration and reloads only the changed parts.

| A change in | Reloads |
| :--- | :--- |
| `lang`, `stt.module` or the block of that module | STT plugin |
| `lang`, `stt.fallback_module` or the block of that module | Fallback plugin |
| `hotwords`, `listener`, `sounds` or `confirm_listening` | Hotword engines |
| `listener` or a top-level `VAD` or `microphone` key | VAD, microphone and loop settings |

Restart the listener after a change of `instant_listen`, `vad_pre_wake_enabled`,
`ww_verifiers` or `audio_transformers`.
A reload of the microphone has [a limit](plugins.md#microphone).

## Start from Python

`OVOSDinkumVoiceService` is a `Thread`.

```python
from ovos_dinkum_listener.service import OVOSDinkumVoiceService

service = OVOSDinkumVoiceService()
service.start()
service.join()
```

| Argument | Use |
| :--- | :--- |
| `on_ready` | Called when the service is ready. |
| `on_error` | Called when the service fails. |
| `on_stopping` | Called when the service stops. |
| `on_alive` | Called when the service is alive. |
| `on_started` | Called when the service has started. |
| `watchdog` | Called every 0.5 seconds, for example for systemd. |
| `mic` | A microphone object. |
| `bus` | A bus client. |
| `validate_source` | `False` turns source validation off. |
| `stt` | An STT object. The listener then reloads no STT plugin. |
| `fallback_stt` | A fallback STT object. |
| `vad` | A VAD object. |
| `hotwords` | A `HotwordContainer`. The listener then does not reload it. |
| `disable_fallback` | `True` loads no fallback plugin. |

The function `main` in `ovos_dinkum_listener/__main__.py` accepts `ready_hook`, `error_hook`,
`stopping_hook` and `watchdog`.

---
[← Audio transformers](transformers.md) · [Home](index.md) · [Next →](recordings.md)
