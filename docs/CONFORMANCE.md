# OSTF 5.3 conformance and truthful generation claims

**Normative.** Feature declarations describe implementations; the publication of this specification does not certify an implementation. The five 5.2 profile contracts remain in the [complete manual](COMPLETE_MANUAL.md#baseline-5-2).

## 1. Independent capabilities

An implementation MUST state the exact document family/version and actions it supports. Parsing, preserving, requesting generation, producing output, editing, rendering and adopting are separate capabilities. A reader that preserves a generation companion and plays a stored WAV does not thereby support editable singing synthesis. An engine that emits notes alongside a mix does not thereby supply isolated note waveforms.

|5.3 feature identifier (version 1.0.0)|Meaning|
|---|---|
|`generation.document`|Read/preserve the native companion, contexts, resources and immutable records|
|`generation.request`|Interpret the frozen operation, base, scope, conditioning and requirements|
|`generation.capabilities`|Interpret an immutable engine snapshot and one coherent offer|
|`generation.outputs`|Produce/report requested output kinds and their actual coverage|
|`generation.editability`|Interpret operation/method/domain-specific edit claims and dependencies|
|`generation.regeneration`|Honor scoped partial regeneration, protected material and boundary rules|
|`generation.continuity`|Interpret declared engine/state/reference continuity with its limits|
|`generation.adoption`|Perform exact-base, authority-respecting atomic candidate adoption|
|`generation.history`|Preserve requests, candidates, assessments, decisions and lineage without retargeting|
|`generation.exchange`|Implement the Generation Exchange 1.0 message/state/idempotency contract|

These identifiers are vocabulary for capability documentation and existing common requirement mechanisms. They are not a new unversioned boolean field on the generative root. The detailed generator offer is `EngineCapability.offers[]`. A broad feature name never implies support for every output kind, edit action, material domain, language, duration or audio format.

## 2. Offers and requirements

An offer is one supported combination under an identified engine/configuration. A consumer cannot assemble a fictitious capability by taking audio formats from one offer, edit methods from a different engine and languages from a third offer. A provider must assess the requested combination as a whole. Unsupported required conditions are rejected or returned as unmet/unknown; they are not silently weakened.

`required` and `preferred` requirements remain distinct after submission. Every required output, edit and constraint has an explicit assessment. `not-applicable` is not a substitute for satisfying a declared required result. All asserted met outcomes require their stated basis; subjective criteria can require a human decision instead of a fabricated signal measurement.

Missing preferred results may be accepted when recorded honestly. An explicit override can adopt a result with unmet requested qualities, while retaining the actual assessments and affected IDs. Such an override cannot turn an unsupported editor into a supported one, authenticate different source bytes, grant a write outside the permitted scope, or bypass structural/reference/base-integrity rules.

## 3. Editing evidence and fallback

The ten public Audio Model operations retain their 5.2 semantics. Generative actions such as replacing lyrics/phonemes or inserting a newly sung note require a suitable generation/resynthesis capability. An engine state file only supports that capability when its format/version, engine and dependencies are available.

Coverage has an explicit universe, covered targets and gaps. Complete coverage cannot be claimed after quietly discarding difficult notes or unrecognized phonemes from the target universe. Completeness of a declared mapping does not certify perfect recognition, perceptual identity or separation quality.

An output can be playable while a requested edit remains unavailable. A stored render supports playback of those bytes, not arbitrary re-editing or reconstruction of private model state. Conversely, a plan or claim without actual output bytes is not a playable finished result. Different processors need not produce identical audio from the same semantic edit instruction.

## 4. Host integration obligations

A host adopting results MUST resolve exact contexts/assets, check source and candidate identities, respect scoped write/protection, distinguish computation success from requirement acceptance, preserve later user changes, reconcile dependent mappings, and publish the new state atomically. It must retain inactive takes/regions as inactive and avoid duplicated playback of a source and its replacement.

A stored actor name, offer, remote message or model identifier is not an authenticated authorization grant. Existing host policies may authorize automatic generation/adoption. Plugin Context 1.3 retains its older Core/Take mutation paths, and Distributed 0.6 retains its authority/commitment rules. Neither is bypassed by a generation result.

## 5. Diagnostic distinctions

The [exchange protocol](GENERATION_EXCHANGE.md) defines exact wire diagnostics. At the implementation level, retain at least these distinctions in user-visible or machine-readable reports:

|Condition|Required distinction|
|---|---|
|Malformed/unsupported structure|Document cannot be interpreted under the claimed exact family/version|
|Missing reference or dependency|A real target/source/state is unavailable; no fabricated substitute|
|Hash disagreement|Actual bytes differ from the bound artifact|
|Unsupported required capability|Requested result/edit cannot be promised by this offer|
|Incomplete coverage|Some declared required targets or representations are missing|
|Unknown assessment|Criterion has not been established; not a successful pass|
|Stale base|The active music state changed after the request snapshot|
|Scope/protection conflict|Candidate changes unauthorized or protected material|
|Cancellation race|Cancellation was requested, accepted, already terminal or actually cancelled; these are different states|
|Idempotency conflict|The same scoped key was reused with different bound bytes|
|Unavailable engine/state|Stored output may still play while resynthesis/editing is unavailable|

## 6. Examples and publication decision

Examples can deliberately show an unmet requirement, rejected adoption or cancellation branch while remaining meaningful examples of the record format. `authored-fixture` identifies manually authored illustrative records. Such records do not establish that an AI generated a voice, a job ran, a waveform was measured or a host applied a transaction.

The publisher requested specification work without verification. For 5.3 this release does not include a passed-validation report or claim schema, behavioral, acoustic, converter, security or cross-implementation testing. Documentation generation and exact-byte packaging metadata are production steps. Readiness means the written specification, schemas, explanations and authored examples are assembled for publication under that requested scope.
