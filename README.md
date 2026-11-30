# Open Song Timeline Format 5.3.0

> [!IMPORTANT]
> **The current OSTF specification and SDK documentation have moved.**
>
> The [official Open Song Timeline Format repository](https://github.com/yoh-nak/Open-Song-Timeline-Format) is the permanent home for OSTF 6.0 and later. The specification, schemas, SDK, developer documentation, and examples will continue to be maintained together in that repository. Future specification and SDK releases will also be published there.
>
> - [Find the current OSTF specification](https://github.com/yoh-nak/Open-Song-Timeline-Format#specification-and-demo-songs)
> - [Explore the OSTF SDK and developer documentation](https://github.com/yoh-nak/Open-Song-Timeline-Format#specification-and-developer-resources)
> - [Browse official specification and SDK releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases)
>
> This page remains available as a historical reference for **OSTF 5.3.0**, including the original Generative Music profile, Generation Exchange protocol, and release examples.

## ☕ Support OSTF on Buy Me a Coffee

**[Buy me a coffee to support OSTF development](https://buymeacoffee.com/yohsukenak)**

OSTF is an open specification by Yohsuke Nakano. If you use it to exchange editable music, carry lyrics and performance data alongside generated audio, or build music production tools, consider supporting its independent development. Your contribution helps fund ongoing work on the open specification, SDK, illustrated guides, and runnable examples.

## Editable Generative Music

**Official written specification · 2026-11-26 · Tag `v5.3.0`**

OSTF 5.3 defines common requests and result contracts for generating audio, symbolic music and linked hybrid music that can remain editable. It connects generation instructions, existing musical context, requested post-generation editing, actual output data, engine capabilities and explicit adoption into a DAW project.

An engine can generate a melody with sung audio and deliver it inside an `.ostfp`. The project can also retain lyrics, notes, phonemes, alignments, isolated components and regeneration state when requested and actually available. The contract records which edits can be performed directly on public audio representations, which require an identified resynthesis engine, and which remain unsupported or incomplete.

### Start here

- [日本語実装マニュアル](docs/COMPLETE_MANUAL.ja.md)
- [OSTF 5.3 specification](docs/SPECIFICATION.md)
- [Complete integrated normative manual](docs/COMPLETE_MANUAL.md)
- [Generative Music Profile](docs/GENERATIVE_MUSIC.md)
- [Editable output contracts](docs/EDITABILITY.md)
- [Generation Exchange protocol](docs/GENERATION_EXCHANGE.md)
- [Complete structural reference](docs/PARAMETER_REFERENCE.md)
- [Authored examples and workflows](docs/EXAMPLES_GUIDE.md)
- [Release scope](docs/RELEASE_REPORT.md)

## What changes in 5.3

| Area | Defined behavior |
|---|---|
| Generation request | Audio/symbolic/hybrid outputs; frozen base, operation, target, instruction and conditioning |
| Required output | Separate requirements for audio, Score data, notation, lyrics, phonemes, alignments and engine state |
| Editing contract | Explicit action, method, material domain, target coverage, evidence, dependencies and limitations |
| Partial regeneration | Writable scope, read-only surrounding context, protected material and boundary handling |
| Continuity | Declared voice/instrument/engine identity and retained state without a cross-engine equality promise |
| Capability offers | One coherent versioned engine offer; unsupported required conditions remain visible |
| Candidate handling | Immutable staged outputs, requirement assessments, lineage and explicit host adoption |
| Remote jobs | Exact request bytes, idempotency, ordered state, cancellation races and complete artifact delivery |

The new **Generative Music 1.0** profile is an optional native companion such as `generation.json`, declared by the manifest. It does not replace the existing Core `generation` metadata. Musical data and waveforms remain in their established Score and Production owners. History-free context snapshots separate immutable input/output music states from active generation history and avoid circular hashes.

The new **Generation Exchange 1.0** protocol is transport-neutral. It defines ten message operations and their state rules. It does not require a specific service, network transport, AI model or implementation language.

## Existing music remains usable

5.2 already supports generated audio sources and non-destructive pitch/time editing. Its Musical Model, Notation, Interchange, Audio Model and Special Tracks profiles remain unchanged. Canonical lyric/Voice/phonetic data, MIDI, Takes/Comps, mixing, routing and materialized audio selection retain their meaning.

A minimal 5.3 document requires no new generation data. Pure audio may have no MIDI Notes. A generated mix with aligned notes still does not prove independently editable acoustic components; declared editability must be supported by the actual data and processor capability. A preserved render remains playable when its editing engine is unavailable.

| Family | Current version |
|---|---|
| Score | 5.3.0 |
| Production | 0.6.0 |
| Distributed | 0.6 |
| OSTFP Manifest | 1.3.0 |
| Plugin Context | 1.3.0 |
| Generative Music | 1.0.0 |
| Generation Exchange | 1.0.0 |
| Five inherited native profiles and common primitives | Existing 1.0 schemas |

All 24 schemas from the exact 5.2 distribution remain included. Seven new versioned schemas define this release; thirteen schemas form the current complete reference. Old readers require [explicit backward export](docs/PACKAGE_AND_MIGRATION.md), not a silent version relabel or a claim that the new generation contract is native to them.

## Examples and release scope

The examples include MIDI-free generated audio, inherited hybrid notation/audio, frozen generation requests, staged and adopted candidates, editable-output requirements, vocal/phoneme contracts, mixtures with missing isolation, partial regeneration, continuity state, rejected stale adoption and full exchange messages. Waveform fixtures are original synthetic illustrations. The vocal examples describe generation contracts and associated data; they do not claim that a singing AI was run.

The publisher requested release without verification. No 5.3 test suite, schema validator, AI model, DAW/DSP, converter or interoperability trial was run. This package supplies the written specification, schemas, manuals, authored examples, source provenance and packaging hashes. The precise boundary is in [RELEASE_REPORT.md](docs/RELEASE_REPORT.md); this is not an implementation or quality-certification claim.

The [file index](FILE_INDEX.md) lists the distribution within the publisher's 100-file packaging convention. Native `.ostfp` projects and the exact historical ZIP are each one repository file; their internal members are not separate upload items. The complete 5.2 archive also preserves its original examples and reports under their original scope.

## Regenerate documentation

The included documentation generators use Python's standard library:

```sh
python3 tools/build_reference.py
python3 tools/build_manual.py
```

The first writes the parameter reference and schema coverage inventory. The second assembles the current normative chapters and the complete adopted baseline into the integrated manual. Neither validates implementations or runs music processing. Refresh publication checksums after regenerating files.

## Publication and licenses

Extract the release ZIP to a repository root while preserving `docs`, `schema`, `examples`, `inherited` and `tools`. Use tag **`v5.3.0`** and [RELEASE_NOTES.md](RELEASE_NOTES.md) for the release text. GitHub upload, commit and Release creation are separate publication actions.

Publisher-controlled specification, schemas and original examples: **CC0 1.0**, [LICENSE](LICENSE). Original documentation-generation code: **MIT**, [LICENSE-CODE](LICENSE-CODE). See [LICENSE-POLICY.md](LICENSE-POLICY.md) and [NOTICE.md](NOTICE.md).
