# Configuration

<!-- agent-hint
covers: the mycroft.conf keys that the listener reads, with the default in the code
source: ovos_dinkum_listener/service.py, ovos_dinkum_listener/voice_loop/voice_loop.py, ovos_dinkum_listener/voice_loop/hotwords.py, ovos_dinkum_listener/plugins.py, ovos_dinkum_listener/opendata.py
generated: no
verify: python3 docs/check_examples.py
see: hotwords.md, plugins.md
-->

This page lists each key of `mycroft.conf` that the listener reads.

Each table has two defaults.
"Code" is the value that the listener uses when no configuration file sets the key.
"ovos-config" is the value in the default `mycroft.conf` of
[ovos-config](https://github.com/OpenVoiceOS/ovos-config/blob/dev/ovos_config/mycroft.conf).
On a normal install, the ovos-config value applies.
A dash means that ovos-config does not set the key.

## The `listener` section

### Listening mode

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `listener.continuous_listen` | `false` | `false` | Listen with no wake word. It wins over `hybrid_listen`. |
| `listener.hybrid_listen` | `false` | `false` | Accept follow-up commands with no wake word. Read [the limits](voice-loop.md#hybrid-mode) first. |
| `listener.vad_pre_wake_enabled` | `false` | `true` | Run the wake word engines only after the VAD hears speech. |

### Words

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `listener.wake_word` | `"hey_mycroft"` | `"hey_mycroft"` | The hotword entry that starts a command. |
| `listener.stand_up_word` | `"wake_up"` | `"wake_up"` | The hotword entry that the listener enables for wake-up from sleep. |
| `listener.stop_word` | `"stop_recording"` | - | The hotword entry that the listener enables to end a recording. |

### Capture of a command

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `listener.speech_begin` | `0.3` | `0.3` | Seconds of speech before a command starts. |
| `listener.silence_end` | `0.7` | `0.7` | Seconds of silence that end a command. |
| `listener.recording_timeout` | `10` | `10.0` | Maximum seconds of one capture. |
| `listener.recording_timeout_with_silence` | `5` | `3.0` | Maximum seconds to wait for speech to start. |
| `listener.recording_mode_max_silence_seconds` | `30` | - | Seconds of silence that end [recording mode](voice-loop.md#recording-mode). |
| `listener.utterance_chunks_to_rewind` | `2` | `2` | Microphone chunks from before the wake word that go to STT. |
| `listener.wakeword_chunks_to_save` | `15` | `15` | Maximum microphone chunks of wake word audio to keep. |
| `listener.instant_listen` | `true` | `true` | Do not wait for the listen sound to end. |
| `listener.sample_rate` | `16000` | `16000` | Sample rate of the audio for a non-streaming STT plugin. |
| `listener.sample_width` | `2` | - | Sample width in bytes of that audio. |

### STT result

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `listener.min_stt_confidence` | `0.6` | - | Minimum confidence of a transcription. |
| `listener.max_transcripts` | `1` | - | Maximum transcriptions in one utterance message. |
| `listener.remove_silence` | `false` | `true` | Cut silence with the VAD before a non-streaming STT plugin. |

### Audio output

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `listener.mute_during_output` | none | `false` | Mute the microphone while OVOS plays audio. |
| `listener.fake_barge_in` | `false` | `true` | Lower the volume while the listener records. |
| `listener.barge_in_volume` | `30` | - | Volume from 0 to 100 during the recording. |

### Saved audio

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `listener.save_utterances` | none | `false` | Save the audio of each command. |
| `listener.record_wake_words` | none | `false` | Save the audio of each hotword detection. |
| `listener.save_path` | `<XDG data>/mycroft/listener` | - | Base directory of the saved audio. |
| `listener.utterance_filename` | `"{md5}-{uuid4}"` | `"{md5}-{uuid4}"` | [File name template](recordings.md#file-names) of a saved command. |

### Plugins inside `listener`

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `listener.microphone` | `{}` | see [plugins](plugins.md#microphone) | Microphone plugin. |
| `listener.VAD` | none | see [plugins](plugins.md#voice-activity-detection) | VAD plugin. |
| `listener.ww_verifiers` | `{}` | see [hotwords](hotwords.md#verifier-plugins) | Wake word verifier plugins. |

The code default of the microphone module is `ovos-microphone-plugin-alsa`.

## Top-level keys

| Key | Code | ovos-config | Effect |
| :--- | :--- | :--- | :--- |
| `lang` | `"en-us"` | `"en-US"` | Language of the utterances. |
| `secondary_langs` | `[]` | `[]` | More languages that an audio transformer can select for one command. |
| `confirm_listening` | none | `true` | Play a sound when a command starts. |
| `sounds.start_listening` | none | `"snd/start_listening.wav"` | The sound for the start of a command. |
| `sounds.end_listening` | none | `"snd/end_listening.wav"` | The sound when a bus message ends recording mode. |
| `hotwords` | `{}` | see [hotwords](hotwords.md) | Hotword entries. |
| `stt` | `{}` | see [plugins](plugins.md#speech-to-text) | STT plugin and fallback. |
| `audio_transformers` | `{}` | - | [Audio transformer](transformers.md) plugins. |
| `open_data` | `{}` | see [uploads](recordings.md#uploads) | Opt-in upload of audio samples. |
| `filter_hallucinations` | `true` | - | Remove known false transcriptions. |
| `hallucination_list` | see below | - | The false transcriptions to remove. |

The listener also reads `Audio.native_sources`. Its code default is `["debug_cli", "audio"]`,
and ovos-config sets `["debug_cli", "audio", "mycroft-gui"]`.
See [source validation](service.md#source-validation).

The listener has no language list of its own.
The STT, wake word and VAD plugins decide which languages work.

## Hallucination filter

Some STT models return text for silent audio. The listener removes a transcription that is equal to an entry of this list:

| Default entry |
| :--- |
| `thanks for watching!` |
| `thank you for watching!` |
| `so` |
| `beep!` |

The listener removes spaces and quotation marks from the two ends of the transcription.
Then it compares the lowercase text with each entry. Write your entries in lowercase.
Your `hallucination_list` replaces the default list.

---
[Home](index.md) · [Next →](hotwords.md)
