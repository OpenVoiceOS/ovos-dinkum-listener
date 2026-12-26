# False activations

<!-- agent-hint
covers: the script that measures recall and false activations through the real voice loop
source: examples/measure_false_activations.py
generated: no
verify: python3 docs/check_examples.py
see: hotwords.md
-->

The script `examples/measure_false_activations.py` runs the voice loop on your recordings.
It reports recall and false activations per hour.
Use it to choose a wake word engine, the VAD pre-wake detector and verifier plugins.

## Run it

Clone this repository. Then install the listener, your plugins, `ovoscope`, `numpy`, `scipy` and `soundfile`.

```bash
python examples/measure_false_activations.py \
    --module ovos-ww-plugin-wakeforge --ww-config '{"model": "wakehubert_hey_floyd"}' \
    --vad ovos-vad-plugin-silero --verifier ovos-ww-verifier-silero \
    --positives hey_floyd/ --negatives noise/ --out results.json
```

`--positives` is a folder of clips that each hold the wake word.
`--negatives` are folders of audio with no wake word. The script reads `.wav` and `.flac` files.

## Setups

| Setup | What runs |
| :--- | :--- |
| `baseline` | The wake word engine only |
| `pre_wake_vad` | The engine after the VAD hears speech |
| `verifiers` | The engine, then each verifier |
| `pre_wake_vad+verifiers` | The two |

The last two setups run only when you give `--verifier`.

## Options

| Option | Default | Meaning |
| :--- | :--- | :--- |
| `--module` | required | Wake word plugin |
| `--ww-config` | `{}` | Hotword configuration as JSON |
| `--vad` | `ovos-vad-plugin-silero` | VAD plugin |
| `--verifier` | none | Verifier plugin. Repeat it for more plugins. |
| `--positives` | required | Folder of wake word clips |
| `--negatives` | required | Folders of audio with no wake word |
| `--lead-silence` | `3.0` | Seconds of noise before each positive clip |
| `--lead-phases` | `8` | Start offsets of each clip, spread over one chunk |
| `--noise-floor-dbfs` | `-60.0` | Level of that white noise |
| `--chunk-bytes` | `4096` | Microphone chunk size in bytes |
| `--setups` | all | Setups to measure |
| `--out` | required | JSON file for the results |

Give the chunk size of your microphone plugin, because it changes what the verifiers hear.
Each positive clip plays once for each offset, and recall counts each play.
The script replaces the clock of the voice loop with a clock that counts audio time.

The result file holds `false_activations`, `false_activations_per_hour`, `recall` and
`wall_seconds` for each setup.

---
[← Troubleshooting](troubleshooting.md) · [Home](index.md)
