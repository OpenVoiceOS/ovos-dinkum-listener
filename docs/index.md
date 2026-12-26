# ovos-dinkum-listener documentation

<!-- agent-hint
covers: the reading order of the documentation
source: ovos_dinkum_listener/
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

The listener turns speech near the device into one text message on the OpenVoiceOS message bus.

```mermaid
flowchart LR
    Mic[Microphone plugin] --> WW[Wake word plugin]
    WW --> VAD[Records until the VAD hears silence]
    VAD --> AT[Audio transformers]
    AT --> STT[STT plugin]
    STT --> Bus["ovos.utterance.handle"]
```

For the install and the start command, see the [README](../README.md).

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | Each key that the listener reads, with its default |
| [Wake words and hotwords](hotwords.md) | Hotword entries, verifier plugins, sounds |
| [Voice loop](voice-loop.md) | Listening modes, states, sleep, recording |
| [STT, VAD and microphone plugins](plugins.md) | Plugin selection and fallbacks |
| [Audio transformers](transformers.md) | Plugins that change the audio before STT |
| [Service and bus messages](service.md) | Each message that the listener handles and sends |
| [Saved and uploaded audio](recordings.md) | Audio files on disk and opt-in uploads |
| [Troubleshooting](troubleshooting.md) | Causes and fixes for common problems |
| [False activations](false-activations.md) | A script that measures recall and false activations |
