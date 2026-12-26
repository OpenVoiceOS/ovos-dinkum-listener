# Audio transformers

<!-- agent-hint
covers: the audio_transformers section, the order of the plugins and the audio that each one gets
source: ovos_dinkum_listener/transformers.py, ovos_dinkum_listener/service.py, ovos_dinkum_listener/voice_loop/voice_loop.py
generated: no
verify: grep -n -e 'self.config.get("audio_transformers")' -e 'find_audio_transformer_plugins' -e 'self.transformers.transform(' ovos_dinkum_listener/service.py ovos_dinkum_listener/transformers.py ovos_dinkum_listener/voice_loop/voice_loop.py
see: plugins.md
-->

An audio transformer is a plugin that reads or changes the audio before STT.
It can also add keys to the message context, for example the language of the speaker.

## Enable a plugin

The listener loads only the plugins that the top-level `audio_transformers` section names.

```json
{
  "audio_transformers": {
    "ovos-audio-transformer-example": {
      "priority": 10
    }
  }
}
```

Replace the name with the entry point name of an installed plugin.
The entry point group is `opm.transformer.audio`.

- `"active": false` in an entry disables that plugin.
- Plugins run in ascending priority. A plugin with priority 1 runs first.
- An `"order"` list in the section replaces the priority order. Only the plugins in the list run.
  A plugin in the list loads also when it has no entry of its own.
- The listener does not read a `listener.audio_transformers` section.
- The listener loads the plugins only at startup.

`AudioTransformersService` of the package subclasses the runner of the plugin manager.

## What a plugin gets

| Method of the plugin | Audio |
| :--- | :--- |
| `feed_audio_chunk` | Audio with no detection, from outside a command, and the first `speech_begin` seconds of speech of a command |
| `feed_hotword_chunk` | The chunk with a hotword detection |
| `feed_speech_chunk` | The rest of the command, or the audio of recording mode |
| `feed_speech_utterance` | The whole command, after it ends |
| `transform` | The result of `feed_speech_utterance` |

`transform` returns the audio and a dictionary.
The listener merges each dictionary into the context of the utterance message.
The context starts with these keys:

```json
{"client_name": "ovos_dinkum_listener", "source": "audio", "destination": "skills"}
```

The listener reads the key `stt_lang` to [select the STT language](plugins.md#language).

## Changed audio

When a plugin changes the audio, STT gets the changed audio.
A streaming STT plugin that keeps the default methods of the plugin manager ignores it.
It transcribes the audio that it received during the command.
A saved command and an uploaded sample always hold the audio before the change.

Limit: the listener transcribes the command also when a plugin returns `canceled` in the context.

---
[← STT, VAD and microphone plugins](plugins.md) · [Home](index.md) · [Next →](service.md)
