# OSTF 5.3.0 — Publication report

**Publication status: ready as a written specification under the publisher's instruction to omit verification.**

Date: **2026-11-26**. Intended release tag: **`v5.3.0`**. Verification status: **not performed**. GitHub publication: **not performed by this preparation task**.

## 1. Completed publication material

This distribution contains the written OSTF 5.3.0 specification, versioned JSON Schemas, complete structural reference, integrated normative manual, Japanese implementation manual, authored examples, protocol messages, migration guidance and release metadata. It is a concrete source package for GitHub publication. It does not include a working AI model, singing synthesizer, pitch editor, DAW or service implementation.

| Material | Authored inventory |
|---|---:|
| Repository files in this ZIP | 71 |
| Schema files | 31 |
| Preserved baseline schemas | 24 |
| New versioned schemas | 7 |
| Current schemas documented in full | 13 |
| Named definitions, including inherited and nested declarations | 420 |
| Property declarations, including conditional/inherited repetitions | 2,618 |
| Schema nodes documented | 4,895 |
| New current normative source chapters in the integrated manual | 7 |
| Japanese manual sections | 24 |
| Current physical example files | 13 |
| Embedded complete Exchange message envelopes | 23 |
| Exchange scenarios | 5 |
| Exchange operations represented | 10 |

The 71-file count is the number of files placed in a GitHub repository after extracting this release ZIP. A native `.ostfp` and the historical release ZIP each count as one repository file; their internal packaged assets and documents are not separate repository entries. The retained baseline archive contains its original examples and historical source materials. The counting convention is explicit in [FILE_INDEX.md](../FILE_INDEX.md).

Definition, property and node counts are structural documentation inventory. They do not measure independent musical capabilities, successful processing, universal input support, acoustic quality or interoperability. [SCHEMA_COVERAGE.json](SCHEMA_COVERAGE.json) records the source declarations and their reference anchors.

## 2. What 5.3 establishes

The new **Generative Music 1.0.0** profile defines an optional native generation companion. It binds immutable music contexts, instructions and conditioning, required/preferred outputs, editing contracts, coherent engine offers, candidate results, requirement assessments and adoption receipts. The new **Generation Exchange 1.0.0** protocol defines capabilities, exact request-byte submission, job state, retry/idempotency, cancellation, complete candidate artifacts and diagnostics.

Audio generation is possible without a MIDI-note intermediary. Hybrid requests can require actual audio together with lyrics, notes or other Score data, phonemes and alignments. Direct public-audio edits and engine-dependent resynthesis are declared separately. Partial regeneration preserves the distinction between contextual input and authorized writable material. A complete mix plus aligned notes does not establish independent acoustic editability; coverage, gaps, component representations and necessary engine state remain explicit.

Existing 5.2 Core generation metadata, stored generated audio and Audio Model pitch/time editing already exist and retain their meaning. 5.3 supplies the cross-engine request, result, editability and adoption contract around those established data owners. It does not claim to make arbitrary mixed audio perfectly separable or editable through the file format alone.

## 3. Version set and preservation

| Family | Current version |
|---|---|
| Score | 5.3.0 |
| Production | 0.6.0 |
| Distributed | 0.6 |
| Manifest | 1.3.0 |
| Plugin Context | 1.3.0 |
| Generative Music | 1.0.0 |
| Generation Exchange | 1.0.0 |
| Common and the five inherited native profiles | Existing 1.0 schemas |

The exact completed 5.2 ZIP and all its 24 schema files were copied into this distribution without edits. [BASELINE_PROVENANCE.json](BASELINE_PROVENANCE.json) records their exact byte identities. The integrated manual includes all seven current normative documents and the complete 5.2 manual, including its earlier adopted source bodies. Historical navigation is adapted without silently substituting current files for older files with the same names.

Old document versions retain their own semantics. A writable generation base and candidate output use 5.3. Earlier contexts can be preserved as conditioning/history; explicit migration or backward export handles version changes. Native 5.3 generation history is not claimed to be understood by a 5.2 or 4.x reader merely because its opaque bytes were preserved. Existing lyrics, Voices and Special Tracks keep their inherited ownership and conversion rules.

## 4. Example scope

The 13 physical examples comprise one plain Score, eleven native OSTFP projects and one standalone Exchange submit. They cover a minimal project, audio with no MIDI, inherited notation/audio, staged versus adopted output, public pitch-edit planning, vocal/lyric/Score-data requests, stems and mixture limitations, partial regeneration, engine continuity, unavailable required editing, stale-base rejection and portable candidate delivery.

The five message scenarios provide 23 complete envelopes: normal success/publication/replay/late cancellation (12), alternative cancellation (6), alternative failure (2), rejection before job creation (2) and a diagnostic (1). Alternative terminal scenarios are separate continuations. They are not conflicting transitions in a single completed job.

Examples are authored illustrations. `authored-fixture` records are not evidence of an executed AI service or measured quality. Synthetic waveform bytes are original signal fixtures. The vocal example contains requests and associated music data; it is not an actual AI-generated sung performance. A preserved source with a pitch-edit plan is not represented as an already rendered edited waveform. [EXAMPLES_GUIDE.md](EXAMPLES_GUIDE.md) states the exact boundaries of every example.

## 5. Verification policy

At the publisher's explicit instruction, **no 5.3 validation or test phase was performed**. No schema validator, test suite, AI generation engine, singing engine, DAW/DSP processor, MusicXML/MIDI converter or interoperability trial was run for this release. No runtime, acoustic, security or cross-implementation certification is asserted.

Schema/manual/reference generation, ordinary authoring reads, JSON serialization, synthetic fixture construction, file inventories, byte lengths and SHA-256 digests are production steps used to create the deliverable. They are not a substitute test report and are not labeled as passed validation. The structural reference generator resolves its own links while writing documentation; this does not validate example projects or implementations.

Historical reports inside the preserved 5.2 archive retain their original dates and version scope. They do not constitute verification of 5.3. No later verification gate is imposed on this publisher-authorized written release.

## 6. Publication material and licenses

[README.md](../README.md), [RELEASE_NOTES.md](../RELEASE_NOTES.md), [CHANGELOG.md](../CHANGELOG.md), [FILE_INDEX.md](../FILE_INDEX.md) and [SHA256SUMS.txt](../SHA256SUMS.txt) are ready to accompany tag `v5.3.0`. Extract the release archive into the intended repository root, retaining its paths. This preparation task has not created a GitHub commit, tag or public Release.

Publisher-controlled specification text, schemas and original examples use CC0 1.0. Original documentation-generation code uses MIT. Existing notices and third-party rights remain governed by [LICENSE-POLICY.md](../LICENSE-POLICY.md) and [NOTICE.md](../NOTICE.md). No proprietary product integration or model distribution is required by the specification.
