# AGENTS.md

`ovos-dinkum-listener` is the voice input service of OpenVoiceOS.
It runs microphone, wake word, VAD and STT plugins and puts utterances on the message bus.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_dinkum_listener/__main__.py` | Console script `ovos-dinkum-listener` |
| `ovos_dinkum_listener/service.py` | `OVOSDinkumVoiceService`: bus handlers, saved audio, reload |
| `ovos_dinkum_listener/voice_loop/voice_loop.py` | `DinkumVoiceLoop` state machine |
| `ovos_dinkum_listener/voice_loop/hotwords.py` | `HotwordContainer`: hotword engines and verifiers |
| `ovos_dinkum_listener/plugins.py` | STT loading, fallback, `FakeStreamingSTT` |
| `ovos_dinkum_listener/transformers.py` | Audio transformer runner |
| `ovos_dinkum_listener/opendata.py` | Opt-in sample upload |
| `ovos_dinkum_listener/res/snd/` | Sound files of the package |
| `examples/measure_false_activations.py` | Measurement of false activations |
| `test/unittests/` | Tests |
| `docs/` | User documentation, start at `docs/index.md` |

## Setup and test

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[tests]"
.venv/bin/pytest test
python3 docs/check_examples.py
```

## CI

| Workflow | What it runs |
| :--- | :--- |
| `.github/workflows/build-tests.yml` | Builds the wheel, installs it with `[tests]`, runs `pytest test` |
| `.github/workflows/coverage.yml` | Coverage of `ovos_dinkum_listener`, with no minimum |
| `.github/workflows/lint.yml` | `ruff check` with the rules `E` and `F` of `pyproject.toml` |
| `.github/workflows/license_check.yml` | License check of the dependencies |
| `.github/workflows/pip_audit.yml` | Vulnerability audit of the dependencies |
| `.github/workflows/release_workflow.yml` | Publishes an alpha after a merge to `dev` |

The workflows call the shared workflows of `OpenVoiceOS/gh-automations`.

## Rules

- Open pull requests against `dev`, with a conventional commit title.
- Do not edit `ovos_dinkum_listener/version.py`. The release workflows write it.
- The service sends spec topics (`SpecMessage`). The bus client adds the legacy names.
  `test/unittests/test_spec_bus_messages.py` checks the utterance topic.
- Compare `destination` by equality, never as a substring.
  `test/unittests/test_message_context_validation.py` checks this.
- `HotwordContainer._plugins` and `_loaded` are class attributes. A test that sets them must restore them.
- When you change a configuration key, a bus topic, a state or a script option, update `docs/`.
  `docs/check_examples.py` compares the tables of the pages with the source. No workflow runs it.
