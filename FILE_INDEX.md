# OSTF 5.3.0 — Complete file index

This distribution contains **71 repository files**, within the requested 100-file limit. The ZIP has no extra enclosing directory; extract its members into the intended repository root.

This is an outer repository-file count. Each native `.ostfp` and the exact historical `.zip` is one file; their internal members are packaged documents/assets, not additional repository upload entries. The historical archive preserves its own original file inventory.

| Area | Files |
|---|---:|
| root | 9 |
| docs | 15 |
| schema | 31 |
| examples | 13 |
| tools | 2 |
| inherited | 1 |

The checksum inventory records every file below except `SHA256SUMS.txt` itself, avoiding a self-hash. Counts and digests describe the authored publication package; no implementation or example-validation claim is made.

## Every repository file

| Path | Purpose |
|---|---|
| [CHANGELOG.md](CHANGELOG.md) | Changes from OSTF 5.2.0 |
| [FILE_INDEX.md](FILE_INDEX.md) | Complete outer repository inventory and counting convention |
| [LICENSE](LICENSE) | CC0 1.0 license text |
| [LICENSE-CODE](LICENSE-CODE) | MIT license text for original documentation tools |
| [LICENSE-POLICY.md](LICENSE-POLICY.md) | License scope and treatment of inherited/external material |
| [NOTICE.md](NOTICE.md) | Authorship, source and implementation boundary notices |
| [README.md](README.md) | Entry point, feature overview and publication instructions |
| [RELEASE_NOTES.md](RELEASE_NOTES.md) | GitHub release text, description and suggested commit message |
| [SHA256SUMS.txt](SHA256SUMS.txt) | Exact-byte SHA-256 inventory excluding the checksum file itself |
| [docs/BASELINE_PROVENANCE.json](docs/BASELINE_PROVENANCE.json) | Exact inherited sources and integrated manual provenance |
| [docs/COMPLETE_MANUAL.ja.md](docs/COMPLETE_MANUAL.ja.md) | Japanese implementation manual with 24 sections |
| [docs/COMPLETE_MANUAL.md](docs/COMPLETE_MANUAL.md) | Seven current chapters plus the complete adopted baseline manual |
| [docs/CONFORMANCE.md](docs/CONFORMANCE.md) | Feature claims, requirements and host obligations |
| [docs/EDITABILITY.md](docs/EDITABILITY.md) | Normative editing methods, representations, evidence and regeneration |
| [docs/EXAMPLES_GUIDE.md](docs/EXAMPLES_GUIDE.md) | All current examples and exchange scenarios explained |
| [docs/EXAMPLE_CATALOG.json](docs/EXAMPLE_CATALOG.json) | Example metadata and 23 complete embedded Exchange envelopes |
| [docs/GENERATION_EXCHANGE.md](docs/GENERATION_EXCHANGE.md) | Normative ten-operation generation exchange protocol |
| [docs/GENERATIVE_MUSIC.md](docs/GENERATIVE_MUSIC.md) | Normative request, context, capability, candidate and adoption model |
| [docs/PACKAGE_AND_MIGRATION.md](docs/PACKAGE_AND_MIGRATION.md) | OSTFP integration, immutable snapshots and version conversion |
| [docs/PARAMETER_REFERENCE.md](docs/PARAMETER_REFERENCE.md) | Every node and declaration in the 13 current schemas |
| [docs/REFERENCES.md](docs/REFERENCES.md) | Local normative sources and external format foundations |
| [docs/RELEASE_REPORT.md](docs/RELEASE_REPORT.md) | Publication status, inventory and no-verification scope |
| [docs/SCHEMA_COVERAGE.json](docs/SCHEMA_COVERAGE.json) | Machine-readable structural reference inventory and anchors |
| [docs/SPECIFICATION.md](docs/SPECIFICATION.md) | Current 5.3 normative overview and family bindings |
| [examples/01-minimal.ostf](examples/01-minimal.ostf) | Minimal current Score |
| [examples/02-generated-audio-no-midi.ostfp](examples/02-generated-audio-no-midi.ostfp) | Actual waveform with zero Core MIDI notes |
| [examples/03-inherited-hybrid-notation-audio.ostfp](examples/03-inherited-hybrid-notation-audio.ostfp) | Notation, Core note and generated audio |
| [examples/04-request-and-staged-candidate.ostfp](examples/04-request-and-staged-candidate.ostfp) | Request and staged editable audio candidate |
| [examples/05-adopted-editable-audio.ostfp](examples/05-adopted-editable-audio.ostfp) | Adopted audio and later pitch-edit plan |
| [examples/06-vocal-hybrid-and-lyrics-requests.ostfp](examples/06-vocal-hybrid-and-lyrics-requests.ostfp) | Editable sung-melody and lyric-regeneration requests |
| [examples/07-stems-and-mixture-limits.ostfp](examples/07-stems-and-mixture-limits.ostfp) | Generated stems, mixture and honest editability limits |
| [examples/08-partial-audio-regeneration.ostfp](examples/08-partial-audio-regeneration.ostfp) | Partial regeneration and protected neighborhoods |
| [examples/09-engine-continuity.ostfp](examples/09-engine-continuity.ostfp) | Engine continuity and stored inputs without availability claims |
| [examples/10-required-editability-unavailable.ostfp](examples/10-required-editability-unavailable.ostfp) | Required unknown blocks adoption; unsupported requirements block submission |
| [examples/11-stale-base-rejection.ostfp](examples/11-stale-base-rejection.ostfp) | Stale base rejected while preserving human edits and the candidate |
| [examples/12-candidate-delivery.ostfp](examples/12-candidate-delivery.ostfp) | Portable candidate result project, without host adoption |
| [examples/13-generation-submit.json](examples/13-generation-submit.json) | Exact-byte native submission |
| [inherited/OSTF_5.2.0_GitHub_Release.zip](inherited/OSTF_5.2.0_GitHub_Release.zip) | Unmodified complete 5.2 distribution and earlier retained history |
| [schema/ostf-4.3.0.schema.json](schema/ostf-4.3.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-5.0.0.schema.json](schema/ostf-5.0.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-5.1.0.schema.json](schema/ostf-5.1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-5.2.0.schema.json](schema/ostf-5.2.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-5.3.0.schema.json](schema/ostf-5.3.0.schema.json) | New 5.3 release schema |
| [schema/ostf-audio-model-1.0.schema.json](schema/ostf-audio-model-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-common-1.0.schema.json](schema/ostf-common-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-distributed-session-0.2.schema.json](schema/ostf-distributed-session-0.2.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-distributed-session-0.3.schema.json](schema/ostf-distributed-session-0.3.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-distributed-session-0.4.schema.json](schema/ostf-distributed-session-0.4.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-distributed-session-0.5.schema.json](schema/ostf-distributed-session-0.5.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-distributed-session-0.6.schema.json](schema/ostf-distributed-session-0.6.schema.json) | New 5.3 release schema |
| [schema/ostf-generation-exchange-1.0.schema.json](schema/ostf-generation-exchange-1.0.schema.json) | New 5.3 release schema |
| [schema/ostf-generative-music-1.0.schema.json](schema/ostf-generative-music-1.0.schema.json) | New 5.3 release schema |
| [schema/ostf-interchange-1.0.schema.json](schema/ostf-interchange-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-musical-model-1.0.schema.json](schema/ostf-musical-model-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-notation-1.0.schema.json](schema/ostf-notation-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-package-manifest-1.0.schema.json](schema/ostf-package-manifest-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-package-manifest-1.1.schema.json](schema/ostf-package-manifest-1.1.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-package-manifest-1.2.schema.json](schema/ostf-package-manifest-1.2.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-package-manifest-1.3.schema.json](schema/ostf-package-manifest-1.3.schema.json) | New 5.3 release schema |
| [schema/ostf-plugin-context-1.0.schema.json](schema/ostf-plugin-context-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-plugin-context-1.1.schema.json](schema/ostf-plugin-context-1.1.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-plugin-context-1.2.schema.json](schema/ostf-plugin-context-1.2.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-plugin-context-1.3.schema.json](schema/ostf-plugin-context-1.3.schema.json) | New 5.3 release schema |
| [schema/ostf-production-session-0.2.schema.json](schema/ostf-production-session-0.2.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-production-session-0.3.schema.json](schema/ostf-production-session-0.3.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-production-session-0.4.schema.json](schema/ostf-production-session-0.4.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-production-session-0.5.schema.json](schema/ostf-production-session-0.5.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [schema/ostf-production-session-0.6.schema.json](schema/ostf-production-session-0.6.schema.json) | New 5.3 release schema |
| [schema/ostf-special-tracks-1.0.schema.json](schema/ostf-special-tracks-1.0.schema.json) | Unmodified schema retained from the 5.2 distribution |
| [tools/build_manual.py](tools/build_manual.py) | Standard-library integrated manual assembler |
| [tools/build_reference.py](tools/build_reference.py) | Standard-library structural reference/documentation generator |
