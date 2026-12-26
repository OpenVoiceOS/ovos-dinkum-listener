# Changelog

## [0.11.4a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.4a3) (2026-12-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.4a2...0.11.4a3)

**Merged pull requests:**

- docs: rewrite the README and add a docs folder [\#302](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/302) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.11.4a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.4a2) (2026-12-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.4a1...0.11.4a2)

**Merged pull requests:**

- ci: publish the alpha when a fork pull request is merged [\#290](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/290) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- test: assert the b64\_transcribe answer carries the caller's session [\#266](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/266) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.11.4a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.4a1) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.3a1...0.11.4a1)

**Merged pull requests:**

- fix: audio transformers could not modify the audio sent to STT [\#276](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/276) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.11.3a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.3a1) (2026-10-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.2a1...0.11.3a1)

**Merged pull requests:**

- fix: reset the VAD when the pre-wake window closes without a wake word [\#282](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/282) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.11.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.2a1) (2026-10-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.1a2...0.11.2a1)

**Merged pull requests:**

- fix\(deps\): accept ovos-plugin-manager 3 [\#284](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/284) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.11.1a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.1a2) (2026-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.1a1...0.11.1a2)

**Merged pull requests:**

- docs: measure false activations through the real voice loop [\#277](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/277) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.11.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.1a1) (2026-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.0a3...0.11.1a1)

**Merged pull requests:**

- fix: feed the pre-VAD rewind to the wake word engines in the LISTEN state [\#280](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/280) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.11.0a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.0a3) (2026-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.0a2...0.11.0a3)

**Merged pull requests:**

- ci: install the tests extra for coverage [\#278](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/278) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: read the full utterance from FakeStreamingSTT and drop stale audio on stream\_start [\#274](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/274) ([mikejgray](https://github.com/mikejgray))

## [0.11.0a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.0a2) (2026-10-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.11.0a1...0.11.0a2)

**Merged pull requests:**

- test: end-to-end recording mode, stop word and max-silence timeout [\#271](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/271) ([JarbasAl](https://github.com/JarbasAl))

## [0.11.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.11.0a1) (2026-10-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.6a1...0.11.0a1)

**Merged pull requests:**

- feat: listener.stop\_word setting, enabled automatically like stand\_up\_word [\#270](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/270) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.6a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.6a1) (2026-10-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.5a2...0.10.6a1)

**Merged pull requests:**

- fix: depend on ovos-ww-plugin-wakeforge instead of vosk and precise-onnx [\#268](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/268) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.5a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.5a2) (2026-09-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.5a1...0.10.5a2)

**Merged pull requests:**

- chore\(ci\): drop the broken Dependabot config [\#262](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/262) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.5a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.5a1) (2026-09-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.4a1...0.10.5a1)

**Merged pull requests:**

- fix: a string Audio.native\_sources setting is one source, not a substring set [\#263](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/263) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.4a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.4a1) (2026-09-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.3a1...0.10.4a1)

**Merged pull requests:**

- fix: compare destination by equality per OVOS-MSG-1 3.4 [\#260](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/260) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.3a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.3a1) (2026-09-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.2a1...0.10.3a1)

**Merged pull requests:**

- fix: emit destination as a string \(OVOS-MSG-1 §3.3\) [\#258](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/258) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.2a1) (2026-09-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.1a1...0.10.2a1)

**Merged pull requests:**

- fix: derive b64\_transcribe answer topic via reply\(\) instead of response\(\) [\#252](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/252) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.1a1) (2026-09-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.10.0a1...0.10.1a1)

**Merged pull requests:**

- fix: give the audio transformer stage its own config section [\#254](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/254) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.10.0a1) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.9.1a1...0.10.0a1)

**Merged pull requests:**

- feat: opt-in open\_data upload of wake word and stt samples [\#243](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/243) ([JarbasAl](https://github.com/JarbasAl))

## [0.9.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.9.1a1) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.9.0a1...0.9.1a1)

**Merged pull requests:**

- fix: allow ovos-config 3.x [\#249](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/249) ([JarbasAl](https://github.com/JarbasAl))

## [0.9.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.9.0a1) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.8.2a3...0.9.0a1)

**Merged pull requests:**

- feat: run ServiceInstaller so plugins install into the listener env over the bus [\#246](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/246) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.2a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.8.2a3) (2026-07-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.8.2a2...0.8.2a3)

**Merged pull requests:**

- docs: rewrite README in Simplified Technical English [\#244](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/244) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.2a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.8.2a2) (2026-07-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.8.2a1...0.8.2a2)

**Merged pull requests:**

- refactor: consume transformer runner services from ovos-plugin-manager [\#241](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/241) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.8.2a1) (2026-06-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.8.1a1...0.8.2a1)

**Merged pull requests:**

- fix: lift ovos-spec-tools upper bound \(spec-tools 1.x\) [\#238](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/238) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.8.1a1) (2026-06-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.8.0a1...0.8.1a1)

**Merged pull requests:**

- fix: order audio-transformer chain ascending per OVOS-TRANSFORM-1 §4 [\#236](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/236) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.8.0a1) (2026-06-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.7.2a1...0.8.0a1)

**Merged pull requests:**

- feat: migrate to OVOS spec bus namespace [\#232](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/232) ([JarbasAl](https://github.com/JarbasAl))

## [0.7.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.7.2a1) (2026-06-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.7.1a1...0.7.2a1)

**Merged pull requests:**

- fix: allow ovos-bus-client 2.x [\#228](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/228) ([JarbasAl](https://github.com/JarbasAl))

## [0.7.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.7.1a1) (2026-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.7.0a2...0.7.1a1)

## [0.7.0a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.7.0a2) (2026-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.7.0a1...0.7.0a2)

**Merged pull requests:**

- test: cover \_load\_ww\_verifiers; fix stale verify\(\) docs [\#224](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/224) ([JarbasAl](https://github.com/JarbasAl))

## [0.7.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.7.0a1) (2026-06-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.6.0a1...0.7.0a1)

**Merged pull requests:**

- feat: gate utterance entry topic by legacy\_namespace \(AUDIO-IN-1 §5\) [\#219](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/219) ([JarbasAl](https://github.com/JarbasAl))

## [0.6.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.6.0a1) (2026-06-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a10...0.6.0a1)

**Merged pull requests:**

- feat: Hotword verifier [\#191](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/191) ([JarbasAl](https://github.com/JarbasAl))

## [0.5.1a10](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a10) (2026-03-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a9...0.5.1a10)

**Merged pull requests:**

- chore: add tests, docs and migrate CI workflows to OpenVoiceOS gh-automations [\#216](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/216) ([JarbasAl](https://github.com/JarbasAl))

## [0.5.1a9](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a9) (2026-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a6...0.5.1a9)

**Merged pull requests:**

- Refactor audio handling to use direct AudioData construction [\#209](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/209) ([JarbasAl](https://github.com/JarbasAl))

## [0.5.1a6](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a6) (2026-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a5...0.5.1a6)

## [0.5.1a5](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a5) (2026-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a4...0.5.1a5)

**Merged pull requests:**

- chore\(deps\): update actions/setup-python action to v6 [\#206](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/206) ([renovate[bot]](https://github.com/apps/renovate))
- chore\(deps\): update actions/checkout action to v6 [\#205](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/205) ([renovate[bot]](https://github.com/apps/renovate))

## [0.5.1a4](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a4) (2026-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a3...0.5.1a4)

**Merged pull requests:**

- refactor: drop speech\_recognition [\#208](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/208) ([JarbasAl](https://github.com/JarbasAl))

## [0.5.1a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a3) (2025-12-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a2...0.5.1a3)

**Merged pull requests:**

- chore\(deps\): update dependency python to 3.14 [\#201](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/201) ([renovate[bot]](https://github.com/apps/renovate))

## [0.5.1a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a2) (2025-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.1a1...0.5.1a2)

**Merged pull requests:**

- chore: Configure Renovate [\#200](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/200) ([renovate[bot]](https://github.com/apps/renovate))

## [0.5.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.1a1) (2025-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.0...0.5.1a1)

**Merged pull requests:**

- fix: python 3.13 support [\#197](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/197) ([JarbasAl](https://github.com/JarbasAl))

## [0.5.0](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.0) (2025-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.5.0a2...0.5.0)

**Merged pull requests:**

- Release 0.5.0a2 [\#195](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/195) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.5.0a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.5.0a2) (2025-11-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.2a5...0.5.0a2)

## [0.4.2a5](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.2a5) (2025-11-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.2a4...0.4.2a5)

**Merged pull requests:**

- Default to onnx [\#193](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/193) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.2a4](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.2a4) (2025-11-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.2a3...0.4.2a4)

**Merged pull requests:**

- Add pre-wakeword VAD state for reduced false activations [\#189](https://github.com/OpenVoiceOS/ovos-dinkum-listener/pull/189) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.2a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.2a3) (2025-06-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.2a2...0.4.2a3)

## [0.4.2a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.2a2) (2025-06-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.2a1...0.4.2a2)

## [0.4.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.2a1) (2025-06-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.1...0.4.2a1)

## [0.4.1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.1) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.1a1...0.4.1)

## [0.4.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.1a1) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.0...0.4.1a1)

## [0.4.0](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.0) (2025-04-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.4.0a1...0.4.0)

## [0.4.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.4.0a1) (2025-04-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.8...0.4.0a1)

## [0.3.8](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.8) (2025-04-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.8a1...0.3.8)

## [0.3.8a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.8a1) (2025-04-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.7...0.3.8a1)

## [0.3.7](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.7) (2025-03-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.7a1...0.3.7)

## [0.3.7a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.7a1) (2025-03-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.6...0.3.7a1)

## [0.3.6](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.6) (2025-01-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.6a1...0.3.6)

## [0.3.6a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.6a1) (2025-01-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.5a1...0.3.6a1)

## [0.3.5a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.5a1) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.4...0.3.5a1)

## [0.3.4](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.4) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.4a1...0.3.4)

## [0.3.4a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.4a1) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.3...0.3.4a1)

## [0.3.3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.3) (2024-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.3a1...0.3.3)

## [0.3.3a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.3a1) (2024-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.2...0.3.3a1)

## [0.3.2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.2) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.2a1...0.3.2)

## [0.3.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.2a1) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.1...0.3.2a1)

## [0.3.1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.1) (2024-10-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.1a1...0.3.1)

## [0.3.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.1a1) (2024-10-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.0...0.3.1a1)

## [0.3.0](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.0) (2024-10-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.3.0a1...0.3.0)

## [0.3.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.3.0a1) (2024-10-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.4...0.3.0a1)

## [0.2.4](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.4) (2024-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.4a1...0.2.4)

## [0.2.4a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.4a1) (2024-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.3...0.2.4a1)

## [0.2.3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.3) (2024-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.3a1...0.2.3)

## [0.2.3a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.3a1) (2024-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.2...0.2.3a1)

## [0.2.2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.2) (2024-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.1...0.2.2)

## [0.2.1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.1) (2024-09-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.1a1...0.2.1)

## [0.2.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.1a1) (2024-09-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.2.0a1...0.2.1a1)

## [0.2.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.2.0a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.1.3...0.2.0a1)

## [0.1.3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.1.3) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.1.3a1...0.1.3)

## [0.1.3a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.1.3a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.1.2...0.1.3a1)

## [0.1.2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.1.2) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.1.2a1...0.1.2)

## [0.1.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.1.2a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.1.1...0.1.2a1)

## [0.1.1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.1.1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.1.0a2...0.1.1)

## [0.1.0a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.1.0a2) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.1.0a1...0.1.0a2)

## [0.1.0a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.1.0a1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.1.0...0.1.0a1)

## [V0.1.0](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.1.0) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a47...V0.1.0)

## [0.0.3a47](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a47) (2024-07-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a46...0.0.3a47)

## [0.0.3a46](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a46) (2024-06-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a45...0.0.3a46)

## [0.0.3a45](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a45) (2024-06-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a44...0.0.3a45)

## [0.0.3a44](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a44) (2024-06-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a43...0.0.3a44)

## [0.0.3a43](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a43) (2024-06-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a42...0.0.3a43)

## [0.0.3a42](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a42) (2024-06-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a41...0.0.3a42)

## [0.0.3a41](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a41) (2024-06-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a40...0.0.3a41)

## [0.0.3a40](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a40) (2024-06-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a39...0.0.3a40)

## [0.0.3a39](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a39) (2024-05-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a38...0.0.3a39)

## [0.0.3a38](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a38) (2024-04-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a37...0.0.3a38)

## [0.0.3a37](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a37) (2024-04-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a36...0.0.3a37)

## [0.0.3a36](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a36) (2024-04-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a35...0.0.3a36)

## [0.0.3a35](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a35) (2024-04-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a34...0.0.3a35)

## [0.0.3a34](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a34) (2024-03-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a33...0.0.3a34)

## [0.0.3a33](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a33) (2024-03-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a32...0.0.3a33)

## [0.0.3a32](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a32) (2024-03-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a31...0.0.3a32)

## [0.0.3a31](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a31) (2024-03-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a30...0.0.3a31)

## [0.0.3a30](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a30) (2024-03-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a29...0.0.3a30)

## [0.0.3a29](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a29) (2024-02-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a28...0.0.3a29)

## [0.0.3a28](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a28) (2024-02-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a27...0.0.3a28)

## [0.0.3a27](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a27) (2024-01-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a26...0.0.3a27)

## [0.0.3a26](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a26) (2024-01-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a25...0.0.3a26)

## [0.0.3a25](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a25) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a24...0.0.3a25)

## [0.0.3a24](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a24) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a23...0.0.3a24)

## [0.0.3a23](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a23) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a22...0.0.3a23)

## [0.0.3a22](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a22) (2023-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a21...0.0.3a22)

## [0.0.3a21](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a21) (2023-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a20...0.0.3a21)

## [0.0.3a20](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a20) (2023-12-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a19...0.0.3a20)

## [0.0.3a19](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a19) (2023-11-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a18...0.0.3a19)

## [0.0.3a18](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a18) (2023-11-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a17...0.0.3a18)

## [0.0.3a17](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a17) (2023-11-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a16...0.0.3a17)

## [0.0.3a16](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a16) (2023-10-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a15...0.0.3a16)

## [0.0.3a15](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a15) (2023-10-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a14...0.0.3a15)

## [0.0.3a14](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a14) (2023-10-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a13...0.0.3a14)

## [0.0.3a13](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a13) (2023-10-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a12...0.0.3a13)

## [0.0.3a12](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a12) (2023-10-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a11...0.0.3a12)

## [0.0.3a11](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a11) (2023-09-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a10...0.0.3a11)

## [0.0.3a10](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a10) (2023-09-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a9...0.0.3a10)

## [0.0.3a9](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a9) (2023-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a8...0.0.3a9)

## [0.0.3a8](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a8) (2023-09-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a7...0.0.3a8)

## [0.0.3a7](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a7) (2023-09-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a6...0.0.3a7)

## [0.0.3a6](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a6) (2023-09-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a5...0.0.3a6)

## [0.0.3a5](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a5) (2023-08-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a4...0.0.3a5)

## [0.0.3a4](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a4) (2023-08-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a3...0.0.3a4)

## [0.0.3a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a3) (2023-07-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a2...0.0.3a3)

## [0.0.3a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a2) (2023-07-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/0.0.3a1...0.0.3a2)

## [0.0.3a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/0.0.3a1) (2023-07-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2...0.0.3a1)

## [V0.0.2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2) (2023-06-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a35...V0.0.2)

## [V0.0.2a35](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a35) (2023-06-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a34...V0.0.2a35)

## [V0.0.2a34](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a34) (2023-06-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a33...V0.0.2a34)

## [V0.0.2a33](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a33) (2023-06-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a32...V0.0.2a33)

## [V0.0.2a32](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a32) (2023-05-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a31...V0.0.2a32)

## [V0.0.2a31](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a31) (2023-05-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a30...V0.0.2a31)

## [V0.0.2a30](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a30) (2023-05-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a29...V0.0.2a30)

## [V0.0.2a29](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a29) (2023-05-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a28...V0.0.2a29)

## [V0.0.2a28](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a28) (2023-05-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a27...V0.0.2a28)

## [V0.0.2a27](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a27) (2023-05-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a26...V0.0.2a27)

## [V0.0.2a26](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a26) (2023-05-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a25...V0.0.2a26)

## [V0.0.2a25](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a25) (2023-05-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a24...V0.0.2a25)

## [V0.0.2a24](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a24) (2023-05-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a23...V0.0.2a24)

## [V0.0.2a23](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a23) (2023-05-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a22...V0.0.2a23)

## [V0.0.2a22](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a22) (2023-05-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a21...V0.0.2a22)

## [V0.0.2a21](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a21) (2023-05-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a20...V0.0.2a21)

## [V0.0.2a20](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a20) (2023-05-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a19...V0.0.2a20)

## [V0.0.2a19](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a19) (2023-05-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a18...V0.0.2a19)

## [V0.0.2a18](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a18) (2023-05-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a17...V0.0.2a18)

## [V0.0.2a17](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a17) (2023-05-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a16...V0.0.2a17)

## [V0.0.2a16](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a16) (2023-05-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a15...V0.0.2a16)

## [V0.0.2a15](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a15) (2023-05-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a14...V0.0.2a15)

## [V0.0.2a14](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a14) (2023-05-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a13...V0.0.2a14)

## [V0.0.2a13](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a13) (2023-05-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a12...V0.0.2a13)

## [V0.0.2a12](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a12) (2023-05-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a11...V0.0.2a12)

## [V0.0.2a11](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a11) (2023-05-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a10...V0.0.2a11)

## [V0.0.2a10](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a10) (2023-05-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a9...V0.0.2a10)

## [V0.0.2a9](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a9) (2023-05-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a8...V0.0.2a9)

## [V0.0.2a8](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a8) (2023-04-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a7...V0.0.2a8)

## [V0.0.2a7](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a7) (2023-04-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a6...V0.0.2a7)

## [V0.0.2a6](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a6) (2023-04-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a5...V0.0.2a6)

## [V0.0.2a5](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a5) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a4...V0.0.2a5)

## [V0.0.2a4](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a4) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a3...V0.0.2a4)

## [V0.0.2a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a3) (2023-04-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a2...V0.0.2a3)

## [V0.0.2a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a2) (2023-04-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.2a1...V0.0.2a2)

## [V0.0.2a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.2a1) (2023-04-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.1...V0.0.2a1)

## [V0.0.1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.1) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.1a3...V0.0.1)

## [V0.0.1a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.1a3) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.1a2...V0.0.1a3)

## [V0.0.1a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.1a2) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.1a1...V0.0.1a2)

## [V0.0.1a1](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.1a1) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.0...V0.0.1a1)

## [V0.0.0](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.0) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.0a3...V0.0.0)

## [V0.0.0a3](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.0a3) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/V0.0.0a2...V0.0.0a3)

## [V0.0.0a2](https://github.com/OpenVoiceOS/ovos-dinkum-listener/tree/V0.0.0a2) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-dinkum-listener/compare/d79a0a12906051a608d887fd755f7242cfae2ad8...V0.0.0a2)



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
