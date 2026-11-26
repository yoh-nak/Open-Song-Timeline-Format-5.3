# OSTF 5.3.0 example guide

The release contains **13 new physical example files**: one plain Score, eleven complete OSTFP projects, and one standalone Generation Exchange submission. The machine-readable [EXAMPLE_CATALOG.json](EXAMPLE_CATALOG.json) records their actual byte identities and includes complete authored messages for every one of the ten Exchange operations. The original 5.2 distribution is retained separately under `inherited/OSTF_5.2.0_GitHub_Release.zip`.

These are reference fixtures and illustrative expected states. They are **not captured AI output, a test suite, a verified implementation, or evidence of successful singing synthesis**. The included WAV files are actual synthetic audio. Requests, capabilities, candidate assessments, adoption receipts and service traces are hand-authored examples and identify that basis where the native format supports it. No schema validation, engine execution, DSP test, singing synthesis, interoperability test or listening verification was performed for this release, as requested by the publisher.

日本語による全体の解説は[COMPLETE_MANUAL.ja.md](COMPLETE_MANUAL.ja.md)を参照してください。以下の例は、実際に鳴る合成音を含む保存形式と、未実行の生成契約・期待状態を区別して読むためのものです。

## 1. Reading order and file inventory

Paths below are relative to the release root. Every `.ostfp` contains its declared actual resources; it does not need an external music file to resolve its native music state.

| File | Main subject | What the file actually contains |
|---|---|---|
| `examples/01-minimal.ostf` | Optionality | A minimal Score 5.3 with no Generation companion, audio, Notes or optional model. |
| `examples/02-generated-audio-no-midi.ostfp` | Real audio without MIDI | A one-second synthetic A4 waveform, Production playback region and Audio Model generated source/object, with zero Core MIDI Notes. |
| `examples/03-inherited-hybrid-notation-audio.ostfp` | Existing musical correspondence | The inherited linked Notation, Core Note and Audio Model fixture, with current family bindings and actual audio. |
| `examples/04-request-and-staged-candidate.ostfp` | Frozen input and candidate | An empty active audio project, one complete candidate in a separate context, an engine-offer fixture, requirements, assessments and editability evidence. |
| `examples/05-adopted-editable-audio.ostfp` | Expected host adoption | The same candidate as active music, an authored applied-adoption receipt and an unrendered +200-cent pitch-edit plan. |
| `examples/06-vocal-hybrid-and-lyrics-requests.ostfp` | Singing, lyrics and symbolic generation | Three unexecuted requests using real native shared lyrics, three Voices, note ownership, phoneme data and Special Tracks. No sung waveform or candidate is claimed. |
| `examples/07-stems-and-mixture-limits.ostfp` | Honest mixture limits | Two independently authored synthetic stems plus their mixture; only the mixture plays. A full mixed-note edit request remains unexecuted. |
| `examples/08-partial-audio-regeneration.ostfp` | Bounded replacement | An actual source waveform and an unexecuted request for its middle half-second, with both neighboring quarters protected. |
| `examples/09-engine-continuity.ostfp` | Private state and continuity | An actual reference tone, an inert JSON state recipe, explicit parameters, a scoped identity and a best-effort reproducibility request. |
| `examples/10-required-editability-unavailable.ostfp` | Unknown and unsupported requirements | A real tone candidate with unknown required engine resynthesis, a rejected adoption, and a second saved Request incompatible with its selected offer. |
| `examples/11-stale-base-rejection.ostfp` | Concurrent human changes | A later active human revision, the retained earlier candidate and an authored stale-base rejection. |
| `examples/12-candidate-delivery.ostfp` | Portable result delivery | A complete result project with the candidate output active inside that artifact, without a host-adoption receipt. |
| `examples/13-generation-submit.json` | Exact-byte submission | An unsent native Exchange `submit` containing the exact standalone Request bytes and the actual byte identity of example 04. |

Start with 01–03 for the inherited music model, then read 04, 12 and 05 to distinguish storage, delivery and adoption. Examples 06–11 introduce the conditions that a realistic implementation must preserve. Read 13 with the embedded message traces after the project model is clear.

## 2. What is inside an OSTFP example

The package begins with the uncompressed `mimetype` member, whose bytes are `application/vnd.ostf-project+zip`, followed by `manifest.json`. The active Score is `score.ostf`; Production, when present, is `production.json`; the new optional companion is `generation.json`.

The companion has profile `OSTF-Generative-Music` version `1.0.0`. Manifest 1.3 records it with document role `generation`. Its non-audio resources use `generationResource` bindings. Public waveform resources remain ordinary Production `audioSource` assets and use `productionAsset` bindings.

The `snapshots/` members are complete inner OSTFP projects. They retain the exact music state and its assets but contain no Generative Music companion or Generation Exchange messages. This intentional history-free projection prevents recursive histories and self-digest cycles. The parent companion retains Requests, Candidates and Adoptions.

Each resource digest and byte length in the examples describes actual stored bytes. Context Score/Production digests describe the exact serialized documents in that snapshot. The parent active pair is the same exact music state as `activeContextId`. An archive can use different compression without changing that inner music identity, but reformatting the Score JSON changes its byte identity.

The catalog's `witnesses` locate important records by archive member and JSON Pointer. They are reading aids, not reports that a validator inspected those locations. A null member means the physical example file itself is JSON.

## 3. Audio without a MIDI conversion

Example 02 uses an empty Core Track array. The waveform is represented through Production and the Audio Model. The generated Source binds the actual WAV; the acoustic Object identifies its range and known synthetic pitch; the waveform Representation refers to that exact source range. An Audio Region places the source on an audio channel routed to the master.

This is sufficient to demonstrate the intended native audio path without inventing Core Notes. It does not require a Generation Request merely because the sound's provenance is generated. Existing 5.2 already provided the foundation for storing audio and audio editing; 5.3 adds an interoperable contract for asking an engine to supply particular results and post-generation capabilities.

Example 03 demonstrates the parallel path: Notation and a Core Note correspond to actual generated audio through inherited relationships. The waveform and note data are retained from the baseline example. They are not evidence that this release transcribed or rendered a musical performance.

## 4. Request, staged candidate, delivered result and adoption

Examples 04, 05, 11 and 12 intentionally reuse the same frozen base and candidate identities to show alternative host states. They are separate authored project states, not a command sequence to replay blindly.

| State | Active music context | Candidate retained | Applied adoption receipt |
|---|---|---|---|
| 04: staged | `ctx-base` | `candidate-tone` | No |
| 12: portable result artifact | `ctx-output` inside the result artifact | `candidate-tone` | No |
| 05: adopted host state | `ctx-output` | `candidate-tone` | Yes, authored expected receipt |
| 11: stale host state | `ctx-current-human` | Earlier `candidate-tone` | No; rejection retained |

The Request `request-tone` asks for actual audio and a later monophonic public-DSP pitch shift, while preserving all Score JSON values. It selects the illustrative `cap-tone-fixture` / `offer-tone` pair. Those records are marked `authored-fixture`; no installed generator or processor is asserted.

The candidate supplies a real independent synthetic waveform. Its output selection names the actual acoustic object in `ctx-output`; its coverage describes that one requested note. The authored editability claim names the real public waveform Representation. This illustrates the data contract for a compatible processor. It is not a measurement of output quality or evidence that such a processor was executed here.

Opening 04 keeps the original empty playback state. Receiving 12 supplies a candidate artifact for a host to stage or audition; it does not mutate that host's current project. Example 05 shows the expected state only after an authorized exact-base adoption.

The Audio Model edit plan in 05 requests +200 cents but has no new rendered waveform. Normal playback remains the stored A4. The plan's unsupported behavior preserves it for a later capable processor. Editing a pitch label alone is never presented as having changed audible samples.

## 5. Singing and lyric regeneration

Example 06 retains three explicit native Voices: lead, harmony and backing. Each owns its Track and alignment; all refer to the same lyric Document. Special Tracks expose the lyric, vocal and chorus organization. Existing phoneme events include separate consonant and vowel timing and refer to their native units and Notes.

The first Request, `request-editable-song`, has output mode `hybrid`. It requires voice audio, Core Notes, lyrics, phonemes and alignment, plus pitch editing and engine-supported lyric replacement. Its voice-audio requirement uses `baseSelection` to name the existing Voice collection. The fixture leaves engine selection open because no singer implementation is supplied.

The second Request, `request-lyrics-regeneration`, asks for the shared words `そら` to become `うみ` for all three Voices. A separate frozen conditioning context contains the desired text and phonetic alternatives. Its old phoneme event timings are removed rather than falsely labelled as a pronunciation of the new words. The short whole phrase is deliberately writable to permit coarticulation. The melody and timing remain explicit preservation requirements.

The third Request, `request-symbolic-harmony`, is symbolic. It asks for native `score-data` in `/harmony`, with the existing Tracks and lyrics protected. It requires no audio. Its `baseSelection` points at the existing harmony field, so a host need not infer the intended output from the English prompt.

There are no candidates, sung WAV files or applied decisions in this example. It demonstrates how a future capable implementation can be asked for editable singing without falsely claiming that this distribution contains or has run that implementation.

## 6. Independent stems and a mixed signal

Example 07 includes actual single-frequency stem fixtures and an actual combined waveform. The stems are independently authored originals. They are not claimed to have been separated from a historical recording. Their individual objects use generated provenance; the mixture object remains `kind:"mixture"` and `isolation:"not-separated"`.

Only the mixture Audio Region is unmuted. Keeping the individual stems in the project does not make them additional simultaneous playback layers. A consumer must retain that selection when preserving the project.

The Request deliberately demands full mixed-note pitch editing with `materialDomain:"multi-instrument-mixture"`. No capability or candidate asserts fulfillment. Having two known stems available in one synthetic example is not proof that every note of an arbitrary mixed recording is isolated. A production implementation must report actual representations, coverage and gaps for the target it receives.

## 7. Partial regeneration and boundaries

Example 08 selects the single Audio Region together with source frames `[12000,36000)`. The writable span is half a second at 48 kHz. The selected placement disambiguates which occurrence is intended; a source-frame selection by itself does not establish a new performance occurrence rule.

The preceding `[0,12000)` and following `[36000,48000)` spans are protected. The complete source is available as read context. The boundary criterion requires an acceptable join inside the writable span and explicitly asks the producer to report a conflict if more writable handles are necessary.

No crossfade is performed and no seam quality is asserted. The example teaches that read context is not write permission. A wider repair needs a new Request with a wider authorized scope, not a silent expansion of the old one.

## 8. Engine state and reproducibility

Example 09 stores actual small JSON resources for an inert private recipe and parameters. Their hashes are real. Their meaning is deliberately scoped to an example engine identity, and their contents state that they are not executable model weights or a singer identity.

The continuity request pins an engine ID/version and identity token and supplies the exact state resource. A human continuity decision remains requested, not performed. Its reproducibility mode is `same-engine-best-effort`; the seed is an opaque example string, not a portable random-number algorithm.

The actual WAV remains available independently of that private state. The fixture therefore distinguishes preserving an existing audible result from possessing the software needed to recreate or edit it. Presence of opaque state does not automatically yield an available editability claim.

## 9. Unknown, unsupported and stale outcomes

Example 10 uses a declared engine-resynthesis pitch capability in its first Request. The candidate returns an actual waveform but no usable private resynthesis state. The related claim has `availability:"unknown"`, coverage is unknown, and the corresponding required Assessment is unknown. The authored adoption is rejected and the active base remains unchanged.

The same project stores a second Request for required lyric replacement against a tone-only selected offer. That request is a representable saved contract, but the selected offer cannot accept it. The catalog contains a concrete rejected-submission envelope with `CAPABILITY_UNSUPPORTED` and the actual Request digest. No job is created in that scenario.

Example 11 concerns a different failure: the earlier candidate is complete for its own frozen base, but the active host Score has acquired a later human title and revision edit. The expected rejection preserves that edit and retains the candidate. An adoption override cannot erase the exact-base rule. A caller must explicitly reconcile or create a new Request/Candidate based on the current context.

These examples separate structural storage from executable eligibility. A saved unmet Request is not a successful request, and an honest diagnostic candidate is not a fulfilled contract.

## 10. Exact-byte submission

The standalone `13-generation-submit.json` uses example 04 as `requestProject`. Its artifact URI is relative to the `examples/` directory. The Request is serialized once as standalone UTF-8 JSON; those exact bytes are included as padded standard Base64, with their actual SHA-256 and byte length. The readable Request has the same JSON value. The digest is not inserted into the hashed Request itself.

The project hash is the hash of the complete already-authored OSTFP. The submit message is external to that archive, avoiding an enclosing-package self-reference. Reformatting either the Request bytes or the request archive changes its identity; a retry retains the exact original bytes.

The catalog has a second complete copy of the same submit semantics whose artifact URI resolves from `docs/EXAMPLE_CATALOG.json`. The URI differs because the containing document differs; the referenced project and Request bytes are the same.

No request was transmitted. No provider endpoint, credential, automatic fetch or runtime transport is included.

## 11. Complete Exchange message traces

The catalog's `embeddedExchangeExamples.scenarios` contains **23 complete envelopes** across five scenarios. The ten operation names all appear. This grouping keeps the physical file count compact while retaining exact message examples.

| Scenario ID | Envelopes | Meaning |
|---|---:|---|
| `normal-success-and-replay` | 12 | Capability lookup, submission, acceptance, progress/polling, candidate publication, success, idempotent replay and a late cancel returning already-terminal. |
| `alternative-cancellation` | 6 | An alternative continuation after the same initial submission: acceptance, running, cancel, nonterminal acknowledgement, terminal cancelled and replay. |
| `alternative-failure` | 2 | Another alternative continuation: acceptance followed by terminal failure with an error diagnostic. |
| `unsupported-contract-rejected` | 2 | A separate exact request from example 10 is submitted and rejected before a job exists. |
| `diagnostic-only` | 1 | A standalone idempotency-conflict diagnostic without a fabricated conforming conflicting input. |

The cancellation and failure scenarios start from the same submission premise as the normal scenario. They are **mutually exclusive branches**, not later events after the successful terminal snapshot. Do not concatenate them into one execution history.

The normal publication refers to example 12. Its result project exposes the exact candidate output as active music, has the candidate record and full closure, and contains no applied host-adoption receipt. The success trace publishes exactly the one requested candidate. A different requested candidate count requires the corresponding number before `succeeded`.

The cancellation acknowledgement reports a nonterminal snapshot with `cancellationRequested:true`. A later separate snapshot reports `cancelled`. The late-cancel response in the normal scenario returns the existing success snapshot unchanged. A repeated submit receives the retained job instead of starting it again.

The standalone diagnostic is an illustration of the failure vocabulary. It does not assert that any conflicting bytes were sent, mutate a job, or supply a malformed artifact as a conforming sample.

## 12. Catalog structure and URI bases

`examples[]` records physical release paths, titles, feature tags, descriptions, actual SHA-256/byte lengths and reading witnesses. Its paths are relative to the release root. `runtimeExecuted` and `verificationExecuted` are false. The top-level verification record also explicitly records the absence of schema validation and audio-engine tests.

`embeddedExchangeExamples` contains native message envelopes inside a documentation catalog. The catalog itself is not a native OSTF document and should not be fed directly to the Exchange schema. Extract an individual `messages[]` value when implementing a consumer of one envelope. Similarly, a stored archive should be interpreted through its manifest; its filename alone is not the family discriminator.

Embedded message artifact URIs resolve relative to the catalog's location in `docs/`. The standalone submit's URI resolves relative to its location in `examples/`. Inside each OSTFP, native resources resolve through that package's declared paths and bindings. Context snapshots form their own binding environments.

## 13. Inherited samples and coverage

The original `inherited/OSTF_5.2.0_GitHub_Release.zip` preserves the historical documentation and samples unchanged. This avoids silently relabelling every legacy example as current or losing features merely to keep the new release root compact. Read its internal paths after extracting or opening that archive.

The new examples focus on complete 5.3 workflows. The inherited archive supplies the wider baseline matrix for Core, harmony, MIDI, audio models, notation, special tracks, plugins, production, distributed sessions and migration. [COMPLETE_MANUAL.md](COMPLETE_MANUAL.md#baseline-5-2) carries the baseline documentation forward; current normative changes are in the 5.3 chapters.

Coverage here means the documented feature and scenario inventory. It does not mean every numeric boundary, invalid combination, future engine, natural-language instruction or possible sound has been exercised. The schemas and normative documents define the complete structural and semantic contract. The examples make the important combinations concrete without asserting runtime conformance.

## 14. Implementation pointers

| Implementation question | Primary document |
|---|---|
| Where do the native families and companions belong? | [SPECIFICATION.md](SPECIFICATION.md), [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md) |
| How are contexts, Requests, outputs and adoption related? | [GENERATIVE_MUSIC.md](GENERATIVE_MUSIC.md) |
| What actually establishes an editable output? | [EDITABILITY.md](EDITABILITY.md) |
| How do retries, jobs, cancellation and candidate delivery work? | [GENERATION_EXCHANGE.md](GENERATION_EXCHANGE.md) |
| What does an implementation need to claim conformance? | [CONFORMANCE.md](CONFORMANCE.md) |
| How do the retained musical and audio models work? | [COMPLETE_MANUAL.md](COMPLETE_MANUAL.md#baseline-5-2) |

An implementation can preserve these artifacts and play supported materialized audio without claiming to implement generation, singing, source separation or every declared edit action. A future capable engine can satisfy the stored contracts with actual output and evidence while retaining the same native music ownership and package structure.
