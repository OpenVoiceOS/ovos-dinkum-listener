# Saved and uploaded audio

<!-- agent-hint
covers: which audio the listener writes to disk and which audio it uploads
source: ovos_dinkum_listener/service.py, ovos_dinkum_listener/opendata.py, ovos_dinkum_listener/_util.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md
-->

The listener can keep audio on the device and can send samples to a server that you select.

## Files on disk

| Audio | Written when | Directory under the save path |
| :--- | :--- | :--- |
| Command | `listener.save_utterances` is true | `utterances/` |
| Hotword detection | `listener.record_wake_words` is true | `wake_words/` |
| Recording mode | always | `recordings/` |

The save path is `listener.save_path`. Without it, the path is `listener/` in the `mycroft`
data directory, usually `~/.local/share/mycroft/listener`.

Each audio file is a WAV file with a JSON file of the same name.
With `record_wake_words`, the hotword message also holds `filename`, the `file://` address of the WAV file.

Limit: with `{md5}` in the file name template, the listener does not save a command
when STT returns no transcription, for example when each STT server fails.
The default template holds `{md5}`. To save each command, use `"{uuid4}"`.

## File names

`listener.utterance_filename` is the name template of a saved command.

| Field | Value |
| :--- | :--- |
| `{md5}` | Hash of the first transcription |
| `{uuid4}` | A random identifier |
| `{now}` | Local date and time |
| `{utcnow}` | UTC date and time |

The date fields accept a format, for example `{now:%Y-%m-%dT%H%M%S}`.
With a field that is not in this table, the listener logs an error and saves nothing.
The same occurs with text after the last field, so end the template with a field.

A recording takes its name from `recording_name` of the request, or from the time.

## Uploads

Uploads are off by default. The listener sends audio only when the `open_data` section holds a URL.

```json
{
  "open_data": {
    "ww_urls": ["https://opendata.example.org/wake_word"],
    "stt_urls": ["https://opendata.example.org/stt"]
  }
}
```

| Key | Effect |
| :--- | :--- |
| `open_data.ww_urls` | Each hotword detection sends its audio with `name`, `lang` and `plugin`. |
| `open_data.stt_urls` | Each command with text sends its audio with `transcript`, `lang` and `plugin`. |
| `open_data.user_agent` | The `User-Agent` header. The default is `ovos-metrics`. |
| `open_data.api_key` | Sent in the `X-API-Key` header. |

A URL key takes a string or a list.
The upload is an HTTP POST with the audio in the field `audio`.
It runs in a background thread with a timeout of 5 seconds. The listener logs a failure and continues.

The `transcript` is the text before the hallucination filter.
The `plugin` of a command is `stt.module`, also when the fallback plugin made the text.
The server project is [ovos-opendata-server](https://github.com/OpenVoiceOS/ovos-opendata-server).

---
[← Service and bus messages](service.md) · [Home](index.md) · [Next →](troubleshooting.md)
