# OSTF 5.3.0 — Editable Generative Music

**Release date: 2026-11-26 · Tag: `v5.3.0` · Official written specification**

OSTF 5.3 establishes common contracts for generating audio, symbolic music and linked hybrid results that retain explicit editing information. It builds on 5.2's existing generated-audio, notation, lyric/Voice, acoustic-editing and production data.

## New profiles

**Generative Music Profile 1.0.0** defines generation instructions, frozen input contexts, required outputs, post-generation editing requirements, protected scopes, coherent engine offers, candidate results, actual coverage, assessments, continuity and adoption history. It is an optional native OSTFP companion. Notes, lyrics, waveforms, mixer state and acoustic edit plans remain in their existing canonical owners.

**Generation Exchange 1.0.0** defines ten transport-neutral operations for capabilities, submission, status, cancellation, candidate delivery and diagnostics. Exact request bytes and complete project artifacts bind the transaction. Repeated submissions, changed idempotency-key content, cancellation races and stale host state have explicit behavior.

## Editing and generation

The contract distinguishes public audio processing from engine-specific resynthesis. A request can require an editable sung melody with lyrics, notes, phonemes, alignments and applicable state; an engine must report missing requirements instead of claiming that any generated WAV is fully editable. Partial regeneration has a bounded writable region and separate read-only context. Existing user edits and protected material are preserved by exact-base and scope rules.

Computation success, requirement acceptance, output receipt and active-project adoption remain separate. Existing host policy may authorize automatic adoption, but the result must still be recorded and published coherently. No proprietary model or particular DAW is mandated.

## Compatibility

- Core 5.3.0, Production 0.6.0, Distributed 0.6, Plugin Context 1.3.0 and Manifest 1.3.0.
- The five 5.2 native profiles and their common primitives remain at 1.0.
- All 24 baseline schemas and the complete original 5.2 archive are preserved.
- A 5.2 export can preserve existing musical data and materialized audio, with explicit preservation/loss reporting for the new non-native generation contracts and history.
- Plugin mutation allowlists and Distributed performance authority are unchanged.

## Included and release boundary

The package contains the normative texts, versioned JSON Schemas, complete current parameter/constraint reference, integrated English manual, Japanese implementation manual, authored project and protocol examples, source provenance, file inventory and SHA-256 metadata. Exact counts are recorded in [FILE_INDEX.md](FILE_INDEX.md) and [the release report](docs/RELEASE_REPORT.md).

**Verification was not performed, as requested by the publisher.** No 5.3 schema validator, tests, generation engine, singing synthesizer, DAW/DSP, converter or interoperability trial was run. Synthetic waveforms and authored expected protocol states are examples, not measured AI output or certification. This is a completed written-specification release, not a shipped music engine.

## Suggested GitHub metadata

Release title: **OSTF 5.3.0 — Editable Generative Music**

Commit summary: **Release OSTF 5.3.0 editable generative music specification**

Repository description:

> Open Song Timeline Format 5.3: an open standard for generating editable audio, vocals and symbolic music, with generation contracts, scoped regeneration, engine capabilities, candidate history and interoperable DAW projects.

Specification, schemas and original examples: CC0 1.0. Original reference-generation code: MIT. GitHub upload/tag/release creation is not performed by generating this package.
