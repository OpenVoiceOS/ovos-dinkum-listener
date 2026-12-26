# Wake words and hotwords

<!-- agent-hint
covers: hotword entries, hotword types, verifier plugins, listen sounds
source: ovos_dinkum_listener/voice_loop/hotwords.py, ovos_dinkum_listener/voice_loop/voice_loop.py, ovos_dinkum_listener/service.py
generated: no
verify: python3 docs/check_examples.py
see: voice-loop.md, false-activations.md
-->

A hotword is a word that the listener detects in the audio with a wake word plugin.
This page shows how to configure hotwords and how to filter false detections.

## Add a wake word

Add an entry in `hotwords` and name it in `listener.wake_word`.

```json
{
  "listener": {"wake_word": "hey_computer"},
  "hotwords": {
    "hey_computer": {
      "module": "ovos-ww-plugin-vosk",
      "rule": "fuzzy",
      "samples": ["hey computer"]
    }
  }
}
```

The keys `rule` and `samples` belong to the plugin, not to the listener.
Write entry names with `_` in place of spaces.

## Entry keys

| Key | Default | Effect |
| :--- | :--- | :--- |
| `module` | - | Wake word plugin. The plugin manager reads it. |
| `fallback_ww` | - | Name of the entry to try when the plugin does not load. The plugin manager reads it. |
| `active` | unset | `true` loads the entry. Unset loads it only when a `listener` key names it. |
| `listen` | `false` | A detection starts a command. |
| `wakeup` | `false` | A detection ends sleep mode. |
| `stopword` | `false` | A detection ends recording mode. |
| `sound` | - | Sound to play on a detection. A list gives a random choice. |
| `bus_event` | - | Message type to send on a detection. |
| `utterance` | - | Fixed text to send as an utterance on a detection. |
| `stt_lang` | `lang` | Language of the hotword messages and of its `utterance`. |

## Which entries load

With `active` unset, the listener loads only the entries that these keys name:
`listener.wake_word`, `listener.stand_up_word` and `listener.stop_word`.

The name alone gives a role only to the wake word: its `listen` is always true.
The entry of the stand-up word needs `"wakeup": true`.
The entry of the stop word needs `"stopword": true`.
The default entries of ovos-config set these two keys.

In wake word mode, the listener stops with an error when no entry with `listen` loads.

## Types

| Type | How an entry gets it | Heard when |
| :--- | :--- | :--- |
| Listen word | `listen`, or the name is `listener.wake_word` | The listener waits for a command, or it sleeps. |
| Wake-up word | `wakeup` | A listen word was heard in sleep mode. |
| Stop word | `stopword` | Recording mode runs. |
| Plain hotword | none of the three | The listener waits for a command. |

## What a detection sends

When the entry has an `utterance`, the listener sends that text as `ovos.utterance.handle`.
It sends no other hotword message for the detection and plays no sound.

Otherwise the listener first asks the audio service to play `sound`. Then it sends one of these messages:

| Entry | Message |
| :--- | :--- |
| Listen word | `recognizer_loop:wakeword` |
| Entry with `bus_event` that is not a listen word | the value of `bus_event` |
| Wake-up word | `recognizer_loop:wakeupword` |
| Stop word | `recognizer_loop:stopword` |
| Plain hotword | `recognizer_loop:hotword` |

The data holds `key_phrase`, `module`, `engine`, `sound`, `bus_event`, `utterance`,
`stt_lang`, `listen`, `wakeup` and `stopword`.
It holds `sound_duration` when the listener can read the length of the sound.
With `record_wake_words`, it holds `filename`.
It does not hold the other keys of the entry, such as `active` or `samples`.
In `recognizer_loop:wakeword`, `utterance` is the entry name with spaces in place of `_` and `-`.
The context holds `source: "audio"`, `destination: "skills"`, `lang` and `stt_lang`.

Limits:

- `stt_lang` [does not change the STT language](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/292) of the command that follows.
- A `bus_event` that is not a valid message type [sends nothing](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/287).

## Listen sound

A listen word without `sound` gets `sounds.start_listening` when `confirm_listening` is true.
A path that starts with `snd/` names a file of this package when the listener reads the sound length.
With `listener.instant_listen: false`, the listener drops the audio for the length of the sound.

## Verifier plugins

A verifier plugin gets the audio of a listen word detection and can reject it.
No command starts for a rejected detection.

Each installed verifier plugin runs, unless its entry sets `"enabled": false`.
The default configuration of ovos-config sets that for `ovos-ww-verifier-silero`,
which the package `ovos-vad-plugin-silero` provides. To enable it:

```json
{
  "listener": {
    "ww_verifiers": {
      "ovos-ww-verifier-silero": {"enabled": true, "threshold": 0.1}
    }
  }
}
```

The default configuration says not to enable this verifier together with `vad_pre_wake_enabled`.
To measure its effect on your own audio, see [False activations](false-activations.md).

- The plugin receives its entry as its configuration.
- When a verifier raises an error, the listener logs it and keeps the detection.
- The listener warns when an enabled entry names a verifier that is not loaded.
- After a VAD pre-wake trigger, the audio starts after the chunk in which the VAD heard speech.
  The listener saves and uploads this same audio.
- The listener loads verifiers only at startup. A [configuration change needs a restart](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/196).

---
[← Configuration](configuration.md) · [Home](index.md) · [Next →](voice-loop.md)
