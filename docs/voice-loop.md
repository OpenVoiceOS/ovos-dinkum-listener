# Voice loop

<!-- agent-hint
covers: listening modes, listening states, the order of one command, sleep and recording mode
source: ovos_dinkum_listener/voice_loop/voice_loop.py, ovos_dinkum_listener/service.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md, service.md
-->

The voice loop reads the microphone chunk by chunk. This page says what the listener does in each mode.

## Modes

| Mode | How to select it | Behaviour |
| :--- | :--- | :--- |
| `wakeword` | default | A wake word starts each command. |
| `continuous` | `listener.continuous_listen`, or the bus | Each piece of speech is a command. No wake word is detected. |
| `hybrid` | `listener.hybrid_listen`, or the bus | A wake word starts the first command. Follow-ups need no wake word. |
| `sleeping` | the bus | Do not use it. See [Sleep](#sleep). |

To change the mode at run time, send `recognizer_loop:state.set` with `{"mode": "<mode>"}`.
A mode change does not reset the state.

## One command in wake word mode

```mermaid
stateDiagram-v2
    pre_wake_vad --> wakeword: VAD hears speech
    wakeword --> pre_wake_vad: no wake word for 5 s
    wakeword --> confirmation: wake word, with a sound
    wakeword --> before_cmd: wake word, no sound
    confirmation --> before_cmd
    before_cmd --> in_cmd: speech for speech_begin
    before_cmd --> after_cmd: timeout
    in_cmd --> after_cmd: silence for silence_end, or timeout
    after_cmd --> wakeword
    after_cmd --> pre_wake_vad: with vad_pre_wake_enabled
```

1. The wake word engine detects the word. The verifier plugins check it.
2. The listener sends `recognizer_loop:wakeword`, then `ovos.listener.record.started`.
3. The listener records until the voice activity detector (VAD) hears the end of the command,
   or until a time limit.
4. The [audio transformers](transformers.md) get the whole recording.
5. The STT plugin returns the text.
6. The listener sends `ovos.listener.record.ended`.
7. The listener sends `ovos.utterance.handle` with the text, or `recognizer_loop:speech.recognition.unknown` with no text.

## VAD pre-wake detector

With `listener.vad_pre_wake_enabled`, the wake word engines get audio only after the VAD hears speech.
The listener then gives the engines the last five chunks, because the VAD can be late.
When no wake word follows in 5 seconds, the listener waits for the VAD again.

## States

`recognizer_loop:state.get` returns the current mode and state.

| State | Meaning |
| :--- | :--- |
| `wakeword` | Waits for a wake word. |
| `continuous` | Waits for speech, with no wake word. |
| `recording` | Recording mode. |
| `sleeping` | Sleep mode. |
| `wake_up` | Sleep mode, after a wake word. Waits for the wake-up word. |
| `confirmation` | The listen sound plays. |
| `before_cmd` | Waits for the command to start. |
| `in_cmd` | Records the command. |
| `after_cmd` | Transcribes the command. |
| `pre_wake_vad` | Waits for the VAD to hear speech. |

## Sleep

Send `ovos.listener.sleep` to put the listener to sleep. In sleep mode, it sends no microphone audio to STT.

To wake it, say the wake word, then the wake-up word within 10 seconds.
The listener then sends `ovos.listener.awoken`.
`recognizer_loop:wake_up` also wakes it.

Limits:

- The wake word sends `ovos.listener.record.started` in sleep mode too.
  When no wake-up word follows, the listener sends no `ovos.listener.record.ended`.
- A listen request (`ovos.mic.listen`) starts a command in sleep mode.
- A reload of the hotwords or of the listener settings ends sleep mode.
- [More sleep defects](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/299): the mode `sleeping` never wakes for a command.

## Continuous mode

The listener waits for `speech_begin` seconds of speech, then records until silence.
Each such piece of speech goes to STT, a television included.
An empty result sends no `recognizer_loop:speech.recognition.unknown`.

Limits:

- A command in this mode sends `ovos.listener.record.ended` with
  [no `ovos.listener.record.started` before it](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/299).
- With `listener.continuous_listen`, the listener can
  [end a later command as soon as it starts](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/300).
  That command then loses its start.

## Hybrid mode

After a command, the listener waits for speech with no wake word.

Limits:

- The listener does not read `listener.listen_timeout`. The wait for a follow-up has no time limit.
- A follow-up loses the first `speech_begin` seconds of speech.
- With `listener.remove_silence` and a non-streaming STT plugin, a short follow-up can
  [go to STT together with the audio of the command before it](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/295).
- A follow-up sends `ovos.listener.record.ended` with
  [no `ovos.listener.record.started` before it](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/299).
- With a streaming STT plugin that keeps the default methods of the plugin manager, the first follow-up stops the listener with an error.

## Recording mode

Recording mode saves audio to a file with no STT.

1. Send `recognizer_loop:state.set` with `{"state": "recording", "recording_name": "note"}`.
2. Speak.
3. Say the stop word, or send `recognizer_loop:record_stop` or `mycroft.stop`.

Silence for `recording_mode_max_silence_seconds` also ends the recording.
The [file goes to the `recordings` directory](recordings.md).

Limit: when no voice command comes between two recordings,
the [second file also holds the audio of the first](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/301).

## Mute

A muted listener replaces each microphone chunk with silence. The loop continues to run.

With `listener.mute_during_output`, the listener mutes while OVOS plays audio.
Then it restores the earlier mute state.
Limit: [an end message with no start message unmutes the microphone](https://github.com/OpenVoiceOS/ovos-dinkum-listener/issues/298).

---
[← Wake words and hotwords](hotwords.md) · [Home](index.md) · [Next →](plugins.md)
