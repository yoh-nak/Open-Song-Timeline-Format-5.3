# OSTF 5.3.0 — Editable Generative Music

**Official written specification · 2026-11-26 · Release tag `v5.3.0`**

## 1. Purpose and authority

OSTF 5.3 standardizes generation of music that retains explicit post-generation editing contracts. A request can ask for audio, symbolic music, or a hybrid result; require lyrics, notes, phonemes, alignments, audio components or engine state; and state which edits must remain available for which outputs. The generator reports what it actually supplies, including gaps and unavailable dependencies. A host makes an explicit decision before adopting a candidate into the active project.

The baseline already supports generation metadata in Core, generated audio sources, Audio Model edit plans, lyrics and vocal expression, Notation, Musical Model, Special Tracks, Takes and Comps. None of those facilities is redefined or made exclusive to MIDI. This release adds common generation requests, capability offers, result assessments, history and exchange semantics over the existing representations.

The versioned schemas govern structure. This document and [Generative Music](GENERATIVE_MUSIC.md), [Editability](EDITABILITY.md), [Generation Exchange](GENERATION_EXCHANGE.md), [Package and migration](PACKAGE_AND_MIGRATION.md), and [Conformance](CONFORMANCE.md) govern semantics. Unchanged 5.2 rules remain normative and are reproduced in the [complete manual](COMPLETE_MANUAL.md#baseline-5-2). Current amendments override only their named subject. Examples do not override requirements.

MUST/MUST NOT are requirements; SHOULD is a recommendation permitting a reasoned exception; MAY is an option. Requirements apply to the features an implementation claims. This written specification does not implement a generation model, singing synthesizer, DSP processor, converter or DAW.

## 2. Exact document families

| Family | Current identification | Change from 5.2 |
|---|---|---|
| Score | `format:"OSTF"`, `version:"5.3.0"` | Exact version; inherited fields retain their meaning |
| Production | `profile:"OSTF-Production-Session"`, `profileVersion:"0.6.0"` | Exact 5.3 Score binding |
| Distributed | `profile:"OSTF-Distributed-Session-0.6"` | Exact 5.3 Score binding; inherited state/event rules |
| Plugin Context | `protocol:"OSTF-Plugin-Context"`, `protocolVersion:"1.3.0"` | Adds 5.3 among accepted Score versions; existing write scope |
| OSTFP manifest | `packageFormat:"OSTFP"`, `packageVersion:"1.3.0"` | 5.3 family combination, optional generation companion/resource binding |
| Generative Music | `profile:"OSTF-Generative-Music"`, `profileVersion:"1.0.0"` | New optional native companion |
| Generation Exchange | `protocol:"OSTF-Generation-Exchange"`, `protocolVersion:"1.0.0"` | New transport-neutral generation protocol |
| Musical Model, Notation, Interchange, Audio Model, Special Tracks, common primitives | Existing 1.0 schemas | Unchanged |

The public file forms remain `.ostf` and `.ostfp`. A minimal 5.3 Score does not require a generation companion, MIDI Notes, notation, analysis, or a fictitious generator. Production-only `audioTrack` channels remain valid and do not claim a Core Track ID.

## 3. Representation ownership

| Information | Canonical owner |
|---|---|
| Composition, concrete Notes/MIDI, canonical lyrics/Voices/phonetics, performance intent, Core generation metadata | Score and its inherited fields |
| Written music and source-format preservation | Score Notation/Interchange |
| Musical correspondence, authority and time maps | Score Musical Model |
| Lyrics/Vocal/Chorus identities and grouping | Score Special Tracks over canonical data |
| Actual recorded/generated waveforms, audio regions, channels, devices, takes/comps | Production assets and saved playback selection |
| Acoustic objects, source provenance, decomposition, edit plans and materialized renders | Production Audio Model |
| Generation instructions, capability snapshots, requested editability, candidate assessments and adoption history | Generative Music companion |
| Remote job lifecycle and artifact delivery | Generation Exchange messages |

The companion MUST NOT create a parallel audio, note, lyric, voice or mixer registry. Its `resources` contain snapshot projects and non-audio generation dependencies. A generated playable waveform is still a Production asset with `purpose:"audioSource"`; its Audio Model source may use `role:"generated"`. A `generated` label states provenance, not guaranteed isolation, musical correctness or engine availability.

Core `generation` remains its original musical-process metadata. It is not renamed, removed, or interpreted as the new companion. An adapter MAY add compatible Core generation records for actual Core outputs, while linking the broader provenance through the new companion. It MUST NOT insert unsupported audio references into old Core reference types.

## 4. Immutable contexts without circular digests

The active companion binds exact active Score bytes and, when Production exists, its exact bytes. `activeContextId` identifies a context with the same music state. A context resource is a complete, closed, history-free OSTFP snapshot. Its inner Score and optional Production hashes identify the actual documents; the resource hash identifies the whole snapshot ZIP. A repacked ZIP may change its package hash even when inner music documents are unchanged.

History-free means the native snapshot contains no Generative Music companion or Generation Exchange messages. It retains the musical/production state and actual dependencies; the parent companion retains generation history. This projection prevents the current history document from requiring its own digest, and avoids an endlessly nested native job-history chain. Source and candidate snapshots remain immutable after use.

Requests name their `baseContextId`. Candidates name both the base and `outputContextId`. Referents are interpreted inside the explicitly named context; a same-spelled ID in the current live Score does not silently replace a pinned earlier referent. The inherited common `EntityRef` namespaces are unchanged. Generation-local request/candidate/receipt IDs are not new common EntityRef domains.

A writable request base and a candidate output context MUST use Score 5.3.0. A retained 5.2 context may supply conditioning or history; it requires an explicit migration before serving as a writable generation base.

## 5. Requests and conditioning

The standard request operations are `generate`, `regenerate`, `continue`, `insert`, `delete`, and `transform`. Output modes are `audio`, `symbolic`, and `hybrid`. These state the requested result, not the internal algorithm: an audio request need not create MIDI, and a hybrid request need not obtain its symbolic data by post-hoc transcription.

A request freezes its base, write scope, read-only context, protected selections, text instruction, conditioning, output requirements, edit requirements, constraints and candidate count. It can select a specific immutable engine capability and one coherent offer. Changing accepted scope or instructions creates a new request ID; lineage records the prior request.

Conditioning can identify audio, Score/notation/MIDI, lyrics/phonemes, performance context, style, or engine state. Availability and permissions are distinct from a stored reference. Natural-language text remains authored input data and does not override numerical bounds, protected ranges, host authority, or declared requirements.

An initial empty-musical-content project can request a new melody, lyrics and audio together. Existing notes are not a mandatory bridge. Conversely, a request can preserve existing notes/lyrics and ask only for their acoustic realization. Each requested output is separately identified, so returning a mixed WAV cannot silently satisfy a requirement for independent vocal stems or usable phoneme alignments.

## 6. Required results and editable outputs

Output and edit requirements use `required` or `preferred`. Their scopes and coverage are explicit. An assessment uses `met`, `unmet`, `unknown`, or `not-applicable`, with a basis and details. Omission is not evidence of success. A required outcome assessed as unmet, unknown or not-applicable blocks ordinary requirements-satisfied adoption. An explicit user decision can retain an unsatisfactory result while preserving the unmet report; it cannot fabricate capability or bypass structural integrity, stale-base protection or protected write scope.

An editing contract states its target, operation, method, material domain, coverage, evidence, limitations and dependencies. Public DSP operations retain their 5.2 numerical meanings. Engine resynthesis identifies a suitable engine and necessary state; it may be unavailable to another reader. A reader can play preserved output bytes even when it cannot perform the advertised optional edit, but MUST disclose that distinction.

An aligned MIDI note or a pitch label is not an isolated acoustic component. Cropping a mixture for each detected note is not source separation. A complete note mapping does not prove perfect reconstruction. The [Editability contract](EDITABILITY.md) defines the required distinctions for singing, polyphony and mixtures.

## 7. Singing, instruments and many-to-many correspondence

Generated singing may supply canonical lyric units, Voices, phonemes, note timing, expression, acoustic objects and usable regeneration state. The existing owners remain authoritative. A lyric unit can span several notes; a note can contain several phonetic components; coarticulation, breaths, unison, reverberation and ties can require overlapping or shared representations. No one-note/one-word/one-WAV correspondence is required.

The same contract applies to instrumental and unpitched sound. Changing a sung word or inserting a guitar note may require resynthesizing neighboring context. A request MUST distinguish material read for context from the portion that may be changed. Transition handles, crossfades or contextual re-rendering must fit the accepted write scope and protected-range rules. A processor needing a larger write region must negotiate a new request rather than enlarge it silently.

Voice/instrument identity can be retained as versioned engine identity, opaque state and declared references. Matching identity tokens does not establish acoustic equivalence across models. Missing state or unsupported model formats must remain visible as missing dependencies; opaque preservation does not imply another engine can interpret the latent representation.

## 8. Time, partial regeneration and output placement

Existing source-score ticks, clip-local note coordinates, rational notation clocks, finite Performance Plan ticks and decoded audio frames retain their units and origins. New generation scopes identify the applicable domain explicitly. An audio frame counts one multichannel sample frame. Source frame positions cannot be used as Score ticks without a declared timing relationship.

Performance-scoped requests identify a finite plan/Visit. A single occurrence-specific result still requires the inherited supported Take/Comp Visit selection or another explicitly authored production revision. An occurrence reference alone does not change ordinary source-global audio-region playback.

Candidate snapshots contain the full proposed state, including unchanged material. The generator MUST preserve data outside its authorized write scope and protected selections according to the contract. Array order or nearest pitch cannot replace stable identity reconciliation. Insertion, deletion, split and merge must update dependent relationships or report unresolved mappings; later analysis does not overwrite protected manual edits.

## 9. Generation jobs and host adoption

Capability exchange, submission acceptance, job completion, candidate delivery, requirement assessment and active-project adoption are separate facts. A provider can complete computation yet deliver a candidate with missing requested editability. A candidate message is not a playback or file-write command.

The host compares the active music state with the pinned request base before applying a result. If the user changed the base in the meantime, the result is stale. Preserve it, reject adoption, or produce an explicit rebase with a new request/candidate and reconciled references. Never silently overwrite the later user edit.

An applied adoption publishes Score, Production, assets, selection state and updated generation history as one coherent transaction. The result context describes the actual committed music state. An adoption receipt does not contain the digest of its own enclosing document. A rejected receipt changes no active musical content.

Inherited Plugin Context write allowlists remain unchanged. Generation Exchange does not route new mutations through an old Plugin `editProposal`; a host's explicit generation-adoption transaction owns those changes. Distributed performance commitments likewise remain subject to their existing authority and revision rules.

## 10. Preservation, reproducibility and open implementation

Stored output bytes and hashes provide an exact portable result. A seed, model name or public operation name does not promise bit-identical independently generated audio. Engine-specific reproducibility claims remain limited to the declared implementation/configuration. A package is not required to contain all external model weights merely because it contains a playable generated result.

Self-contained musical snapshots retain their actual resource closure. Re-editing that requires an unavailable engine, private state or model remains a separate capability. No proprietary product, specific cloud service, network protocol or neural architecture is mandatory.

Unknown optional extensions are preserved according to the inherited rules. Unknown required semantics cannot be silently considered met. No extension, model-state resource, URI or prompt authorizes automatic code execution, plugin loading or network access.

## 11. Compatibility and publication scope

The 24 schemas from the completed 5.2 distribution remain included unchanged. New Score/companion discriminators are explicit; old readers are not assumed to accept them. A 5.2 export can retain the inherited musical data and current materialized audio, while the new generation contract/history requires explicit opaque preservation and a loss report. Lower-version vocal and Special Tracks rules remain those of 5.2.

The publisher authorizes release of this written specification without verification. No 5.3 schema validator, test suite, DAW, generation engine, DSP processor, converter or interoperability trial was run for this distribution. Authored examples and generated documentation are deliverables, not evidence of executed AI generation or audio quality. Exact scope is recorded in [RELEASE_REPORT.md](RELEASE_REPORT.md).
