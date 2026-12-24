# Troubleshooting

<!-- agent-hint
covers: common problems of the listener and the settings that fix them
source: ovos_dinkum_listener/service.py, ovos_dinkum_listener/voice_loop/voice_loop.py
generated: no
verify: grep -n -e 'save_utterances' -e 'remove_silence' -e 'instant_listen' -e 'connected_event.wait' ovos_dinkum_listener/service.py
see: recordings.md, configuration.md
-->

Start with the audio that the listener recorded. It shows most problems.

## Listen to your recordings

```json
{"listener": {"save_utterances": true}}
```

The files go to the [`utterances` directory](recordings.md#files-on-disk).
Check that the speech is clear, complete and loud enough.
When the audio is good and the text is wrong, try another [STT plugin](plugins.md#speech-to-text).

## The same word is wrong each time

The [ovos-utterance-corrections-plugin](https://github.com/OpenVoiceOS/ovos-utterance-corrections-plugin)
replaces words in the utterance. It runs in ovos-core, after the listener.
Put your replacements in `~/.local/share/mycroft/word_corrections.json`:

```json
{
  "Jimmy Hendricks": "Jimi Hendrix",
  "Eric Klappton": "Eric Clapton"
}
```

## Words are cut off

With the default configuration, the listener cuts silence before a non-streaming STT plugin.
To send the whole recording:

```json
{"listener": {"remove_silence": false}}
```

When the command ends too early, increase `listener.silence_end`.

## The listen sound appears in the text

A listen sound that holds speech can reach STT. To drop the audio while the sound plays:

```json
{"listener": {"instant_listen": false}}
```

Wait for the sound to end before you speak. Restart the listener after this change.

## The log never shows `Service ready`

The listener connects to the message bus before it loads its plugins.
Check that the message bus of OpenVoiceOS runs.

## The listener stops soon after the start

Check that an entry with `listen` loaded. Search the log for `Failed to load hotword`.
Install the plugin that `module` of the [hotword entry](hotwords.md#entry-keys) names.

## The microphone changes after a settings change

See the [reload limit of the microphone](plugins.md#microphone). Restart the listener.

## The wake word starts too often

[Measure the false activations](false-activations.md) of your wake word engine and
of a [verifier plugin](hotwords.md#verifier-plugins).

---
[← Saved and uploaded audio](recordings.md) · [Home](index.md) · [Next →](false-activations.md)
