# STT, VAD and microphone plugins

<!-- agent-hint
covers: how the listener selects its STT, VAD and microphone plugins, and the STT fallback
source: ovos_dinkum_listener/plugins.py, ovos_dinkum_listener/service.py, ovos_dinkum_listener/voice_loop/voice_loop.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md, transformers.md
-->

The listener does no speech processing of its own. It loads plugins through
[ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager).

## Speech to Text

`stt.module` names the plugin. `stt.fallback_module` names a second plugin.

```json
{
  "stt": {
    "module": "ovos-stt-plugin-server",
    "ovos-stt-plugin-server": {"url": "https://stt.example.org/stt"},
    "fallback_module": "ovos-stt-plugin-vosk"
  }
}
```

Replace the address with your own server. Install the fallback plugin yourself.
With this server plugin, the fallback [does not cover a server failure](#fallback).
The default of ovos-config is `ovos-stt-plugin-server` with no fallback.
Without `url`, that plugin sends the audio to a public server.

### Streaming and other plugins

A streaming plugin receives the audio while you speak.
For any other plugin, the listener collects the audio and transcribes it once, after the command.

### Fallback

The fallback plugin runs when the first plugin raises an error or returns an empty list.
A plugin that returns one empty transcription does not start the fallback.
Limit: when each server request fails, `ovos-stt-plugin-server`
[returns one empty transcription](https://github.com/OpenVoiceOS/ovos-stt-server-plugin/issues/61).
The fallback does not start in that case.
When the fallback plugin does not load, the listener logs the error and runs without it.

### Choice of the transcription

The listener drops transcriptions below `listener.min_stt_confidence`.
When all are below it, the listener keeps the best one.
Then it keeps at most `listener.max_transcripts` of them.

### Language

By default, the listener transcribes in `lang`.
An audio transformer can set `stt_lang` for one command.
The listener accepts it when its primary subtag is in `lang` or `secondary_langs`.
When the primary subtag is equal to that of `lang`, the listener uses `lang`.
With a streaming plugin, `stt_lang` can have no effect, because the stream starts first.

Limit: a language in the `stt` section can
[have no effect or stop the listener](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/293).

## Voice Activity Detection

The VAD finds the start and the end of speech. `listener.VAD.module` names the plugin.
The default of ovos-config is `ovos-vad-plugin-silero`.
A plugin section can name a `fallback_module` for the case that the plugin does not load.

```json
{
  "listener": {
    "VAD": {"module": "ovos-vad-plugin-silero"}
  }
}
```

## Microphone

`listener.microphone.module` names the plugin.
The default is `ovos-microphone-plugin-alsa`.
The default configuration of ovos-config sets a `fallback_module` chain:
`ovos-microphone-plugin-sounddevice`, then `ovos-microphone-plugin-pyaudio`.

```json
{
  "listener": {
    "microphone": {"module": "ovos-microphone-plugin-sounddevice"}
  }
}
```

Limit: a reload of the listener settings reads a top-level `microphone` key, not `listener.microphone`.
After a reload, the listener uses the ALSA plugin with no fallback.
When you change the `listener` section, restart the listener.

## Bus queries for installed plugins

| Query | Answer |
| :--- | :--- |
| `opm.stt.query` | STT plugins by language, with their configurations |
| `opm.ww.query` | Wake word plugins by language, with their configurations |
| `opm.vad.query` | VAD plugins with their configurations |
| `ovos.languages.stt` | Languages of the loaded STT plugin |

---
[← Voice loop](voice-loop.md) · [Home](index.md) · [Next →](transformers.md)
