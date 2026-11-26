# OSTF Generation Exchange Protocol 1.0.0

**Normative specification · OSTF 5.3.0 · 2026-11-26**

Schema: [ostf-generation-exchange-1.0.schema.json](../schema/ostf-generation-exchange-1.0.schema.json). The shared musical contract is [Generative Music Profile 1.0.0](GENERATIVE_MUSIC.md); post-generation editing obligations are in [EDITABILITY.md](EDITABILITY.md).

This protocol exchanges immutable requests for generated audio, symbolic music or a hybrid result, publishes actual result projects, and reports asynchronous job state. It is transport-neutral: a local process, queue, host adapter or network service can carry the same messages. It does not supply an audio model, a server, an HTTP endpoint, credentials or a plugin-host implementation. No operation in this protocol adopts a result into the user's current project.

MUST, MUST NOT, SHOULD, SHOULD NOT and MAY have the requirement meanings used by the current OSTF specification. The schema describes structure; exact-byte, reference, state and authority rules below also apply.

## 1. Responsibilities and vocabulary

The **requester** prepares a frozen musical request and its resources. The **provider** accepts or rejects execution and owns a job's ordered state. The **host** owns the current project and any eventual adoption decision. One application may perform several roles, but their authorities remain distinct.

The native record identifiers are:

| Item | Identity and scope |
|---|---|
| Message | `messageId`, unique within the established requester/provider exchange context |
| Request | `Request.id`, an immutable Generative Music contract |
| Raw request | `requestSha256` and `requestByteLength`, over the exact submitted UTF-8 bytes |
| Request project | `requestProject.sha256`, over a complete frozen OSTFP bundle |
| Capability snapshot | `EngineCapability.id`, with an explicitly selected `offerId` |
| Job | Provider-assigned `jobId`, scoped to that provider's durable service namespace |
| Job revision | `sequence`, a nonnegative monotonically increasing integer within one job |
| Candidate | `Candidate.id`, identifying an immutable result record and output context |
| Result project | `resultProject.sha256`, over an actual complete OSTFP result bundle |

The transport binding MUST establish the service identity, requester identity, artifact-transfer mechanism and applicable resource limits. An engine/model identifier is not a service identity or a credential. A field naming a requester, resource, actor or job does not grant permission. Transport identity and authorization are outside the music document and MUST NOT be inferred from a prompt.

## 2. Envelope and operation registry

Every message is a JSON object with `protocol:"OSTF-Generation-Exchange"`, `protocolVersion:"1.0.0"`, `messageId`, `operation` and an operation-specific `payload`. `inReplyTo` and namespaced `extensions` are optional except where specified below. Unsupported protocol versions are not interpreted as the nearest known version.

| `operation` | Sender | Payload definition | Meaning |
|---|---|---|---|
| `capabilitiesRequest` | Requester | `CapabilitiesRequest` | Ask for complete or filtered generation offers. |
| `capabilitiesResponse` | Provider | `CapabilitiesResponse` | Return immutable capability records and their resource descriptors. |
| `submit` | Requester | `Submit` | Submit exact Request bytes, a readable Request view and a frozen request project. |
| `submission` | Provider | `Submission` | Accept once, replay an existing acceptance, or reject without starting a job. |
| `statusRequest` | Requester | `StatusRequest` | Ask for the current full state of a known job. |
| `jobState` | Provider | `JobSnapshot` | Report one complete authoritative job snapshot. |
| `cancel` | Requester | `Cancel` | Request cancellation of a specifically bound job. |
| `cancellation` | Provider | `Cancellation` | Acknowledge a pending request, report a pre-existing terminal state, or deny cancellation. |
| `candidate` | Provider | `CandidatePublication` | Publish an immutable Candidate and its complete result project. |
| `diagnostic` | Either party | `DiagnosticMessage` | Report a structural, capability, resource, identity or protocol failure. |

`capabilitiesResponse`, `submission` and `cancellation` MUST include `inReplyTo`, identifying the triggering message's `messageId`. A `jobState` sent in response to polling SHOULD include it; unsolicited progress and candidate publications need not. A diagnostic SHOULD include it when a trustworthy message identifier was parsed, and MUST NOT invent one when parsing failed.

Message identity does not order jobs. Retrying delivery of a message with the same `messageId` MUST preserve its complete JSON value. Reusing that identifier with different content is `STATE_CONFLICT`. A new message identifier can carry an idempotent retry of the same submission. Unknown vendor extensions remain inert; they do not silently add an executable operation or loosen native requirements.

## 3. Capability discovery and executable requests

`capabilitiesRequest` may filter by generation `operations` and `outputModes`. Its optional `knownCapabilityIds` is a cache hint for exact immutable records already retained under this provider's service namespace; the provider may omit unchanged known records and must then report `coverage:"filtered"`. An empty request payload asks for the available native offers. `capabilitiesResponse.coverage` is `complete` or `filtered`; an empty filtered response means no additional matching records were returned, not that a cached offer remains available. Availability is checked again at submission. No response promises that an unlisted operation will be attempted.

Each capability snapshot uses the shared `EngineCapability` definition, including the engine identity, individual offers, limitations and declaration basis. Configuration or environment resource references in these records MUST resolve through the response's `resources[]` descriptors. Actual bytes are obtained through the independently authorized artifact-transfer mechanism and preserved when constructing the request project. A provider MUST NOT label a response dependency-complete if it withholds a referenced required resource. Identifying model weights by a model ID or digest does not assert that those weights, engine code or an executable environment are included.

Capability and resource IDs are unique within their response collections. Providers SHOULD issue sufficiently namespaced stable IDs for records intended to coexist with other engines. An incoming record colliding with a stored ID but differing in value is a conflict, not an invitation to merge or silently rename references under the existing immutable capability identity. The requester must obtain a nonconflicting explicit record set or use a separately scoped project context. A stored provider capability is not evidence that the receiving host has the corresponding engine installed.

A saved Generative Music `Request` may initially omit `engineCapabilityId` and `offerId`. A native **`submit` MUST contain both**. Before submission, the requester selects one capability snapshot and one of its offers, captures that exact snapshot and any required resources in the request project, and freezes the resulting Request. Adding a selected engine or changing the accepted contract creates a new Request identity rather than mutating a previously submitted Request.

Capabilities from different offers MUST NOT be combined into an invented offer. The selected offer must support the requested operation, output mode, material domain, input conditioning, formats, language-dependent processing, requested edit methods and declared limits. The provider MUST reject an unsupported required output, edit or constraint with `CAPABILITY_UNSUPPORTED`; it MUST NOT silently replace required note-editable vocal audio with a mixed WAV or convert a required condition into a preference.

An unsupported preference can remain in the frozen Request and be reported honestly in result assessments. An operation outside the selected offer requires a new negotiated Request. Natural-language prompts describe musical intent; they do not override typed requirements, scope, protected material, the selected offer or host authority.

## 4. Exact request bytes and dependency closure

The `submit` payload has six required members:

| Member | Required meaning |
|---|---|
| `idempotencyKey` | Stable key for this exact submission under the authenticated requester and service namespace. |
| `request` | Readable structured value conforming to the shared `Request` schema, with selected engine and offer. |
| `requestBytesBase64` | Standard padded Base64 of a standalone Request JSON byte sequence. |
| `requestSha256` | Lowercase SHA-256 of those decoded bytes. |
| `requestByteLength` | Exact length of those decoded bytes. |
| `requestProject` | Artifact descriptor for the complete frozen OSTFP request bundle. |

The selected engine and offer are required inside `request`; they are not additional top-level fields. Optional namespaced `extensions` may accompany the six members.

### 4.1 Byte-to-value agreement

The decoded Request bytes MUST be BOM-free UTF-8 containing exactly one JSON object. Duplicate member names, non-finite numeric tokens, invalid Unicode, trailing non-whitespace data and coercive interpretation are forbidden. Base64 uses the standard `A–Z`, `a–z`, `0–9`, `+`, `/` alphabet with ordinary terminal `=` padding and no whitespace; URL-safe replacements are not accepted under this version.

The decoded byte length and hash MUST equal the advertised values. The parsed JSON value MUST equal `request`, including every extension value. JSON object member order is immaterial to this **value comparison**, while arrays retain order, strings retain their exact Unicode values, and numbers compare by their exact JSON numeric value without string/number coercion. A parser unable to preserve the required numeric distinctions must reject the input rather than guess. The raw byte hash remains authoritative even when differently formatted JSON would have the same value.

No hash is inserted into the Request being hashed. The outer message carries its digest and length. There is no implicit JSON canonicalization, no platform-newline substitution and no reserialization before hashing. Reindenting or changing line endings changes the byte pin and therefore changes the submission fingerprint.

### 4.2 Full request project versus history-free context

`requestProject` contains `uri`, `sha256`, `byteLength` and `mediaType:"application/vnd.ostf-project+zip"`. The bytes MUST form a complete self-contained OSTFP 1.3 project with a recognized Generative Music companion. That companion MUST contain the same Request JSON value, its selected capability snapshot, and the full stored-resource/context closure reachable from that Request. All referenced configuration, conditioning and state resources must be real declared bytes; missing dependencies are not repaired with fabricated values.

The provider resolves the Request's **`baseContextId`**, not whichever project happens to be open and not automatically the request project's `activeContextId`. A request bundle can preserve an older base after the active project has changed. That base remains an exact, immutable context; adoption later handles any stale current project separately.

The full request project may contain Generative Music history. Its `Context.projectResourceId` resources are different: each is a complete **history-free snapshot OSTFP** under the profile's rules, without Generative Music companions or Generation Exchange documents. Their exact Score and optional Production bytes are independently pinned. This separation prevents request/history/self-digest cycles while preserving the complete current history in the parent project.

The selected capability record in the request project MUST equal the selected `EngineCapability` JSON value that the provider accepts. If the provider has replaced that immutable capability identity, has different required settings, or can no longer execute the selected offer, it rejects the request. It cannot silently bind the existing request to a newer model, another offer or a different state resource.

An artifact URI is a locator, not a download command. The transfer binding supplies or authorizes bytes and verifies the advertised identity. Native package paths, manifest bindings, limits and input handling continue to follow [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md). No message may hash its own enclosing archive as `requestProject` or `resultProject`; store the message outside that archive or reference a separate immutable artifact.

## 5. Submission, idempotency and retries

After structure, identity, closure and capability checks, `submission` has one of three dispositions:

| Disposition | Required payload | Effect |
|---|---|---|
| `accepted` | `job`, selected `engineCapability`, selected `offerId` | Assign one new job. Its acceptance snapshot is sequence `0`, state `queued`, `cancellationRequested:false`, and an empty candidate list. |
| `replayed` | `job`, the originally selected `engineCapability`, original `offerId` | Return the existing job and its current snapshot. Do not create another job or silently restart terminal work. |
| `rejected` | `requestId`, `requestSha256`, nonempty `diagnostics` | No job was created by this attempt. `job`, `engineCapability` and `offerId` are absent. |

The engine snapshot and offer in accepted/replayed responses MUST match the frozen selected values. A late-delivered `accepted` snapshot can arrive after a newer progress event; sequence `0` does not overwrite the newer state.

The provider's idempotency lookup key is **(authenticated requester, durable service namespace, `idempotencyKey`)**. Its immutable submission fingerprint consists of the raw request digest/length and the request-project digest/length. Artifact locators and transport retry message identifiers do not change content identity. The provider serializes concurrent submissions of the same key: exactly one may create the job, and all equivalent retries return the same job. Different content under that key is `IDEMPOTENCY_CONFLICT`, never another accepted generation.

A provider also associates an accepted `Request.id` with that request's accepted raw-byte/project fingerprint within the same requester/service namespace. Reusing the Request ID for different bytes or dependencies is `REQUEST_ID_CONFLICT`. To change scope, seed, engine, lyrics, input context, protected material or other contract content, create a new Request ID, a new frozen request bundle and a new idempotency key. A profile-level `supersedesRequestId` can retain the relationship.

The provider MUST retain accepted deduplication associations while their jobs remain addressable. Its transport binding MUST state retention/expiry behavior. Expiry cannot silently turn a known old key into a fresh generation: the provider returns `IDEMPOTENCY_EXPIRED` or requires a new explicitly established service namespace before accepting a new key. A restart that loses deduplication/state records MUST NOT continue presenting the same durable namespace and accept ambiguous retries; it reports `SERVICE_STATE_LOST` until recovery or an explicit namespace change. A model version is not a replacement for this service identity.

A transport timeout means the requester does not yet know the outcome. It is not evidence that the job failed, was cancelled, or never started. The requester retries with the original bytes/project and the same key, or queries a known job. A rejected key may retain its rejection outcome under the provider's documented policy; an attempt with changed dependencies always uses a new key.

## 6. Job lifecycle and ordered state

A job starts `queued` at sequence zero. The provider serializes every authoritative change to its state, progress, cancellation flag and published-candidate set, incrementing `sequence` once per committed snapshot. Identical re-delivery preserves the sequence and complete payload. The sequence is an integer counter, not a wall-clock timestamp or a score revision.

```mermaid
stateDiagram-v2
    [*] --> queued
    queued --> running
    queued --> failed
    queued --> cancelled
    running --> succeeded
    running --> failed
    running --> cancelled
    succeeded --> [*]
    failed --> [*]
    cancelled --> [*]
```

Same-state updates are permitted for changed progress, a newly published candidate or a pending cancellation flag. These updates still increment the sequence. `succeeded`, `failed` and `cancelled` are terminal; their final complete snapshot is immutable. There is no terminal-to-running transition and no reuse of the same job ID for restarted work. A new attempt is a new request/job with explicit lineage where appropriate.

`JobSnapshot` contains `jobId`, `requestId`, `requestSha256`, `sequence`, `state`, `cancellationRequested` and `candidateIds`, with optional progress, diagnostics and extensions. The request identities remain fixed throughout the job. Candidate IDs are unique and append-only until the terminal snapshot; they refer only to immutable candidates published for that request and selected capability/offer.

`failed` requires at least one error diagnostic. A terminal cancellation preserves any already published candidate IDs and relevant diagnostics; it does not pretend the delivered bytes vanished. The host can inspect such partial artifacts under their actual assessments, while retaining the job's failed/cancelled outcome.

Job completion, candidate acceptance and host adoption are different facts. `succeeded` means the provider completed the requested computation and publication work. It does not state that every musical requirement is met, that note isolation is available, that a human likes the result, or that the current project was modified. The Generative Music candidate's assessments and the host's adoption receipt determine those separate outcomes.

`Request.candidateCount` is the exact requested number of alternatives, not an upper bound. A `succeeded` job MUST have published exactly that many immutable candidate records and their complete snapshot bundles. Individual candidates may still report unmet/unknown requirements. If execution fails or is cancelled before the requested count is published, the terminal state is `failed` or `cancelled`, retaining the smaller published set. A host may separately assess and explicitly adopt an eligible published candidate from that partial set; overall job success is not a prerequisite for candidate acceptance. A partial candidate's musical output may be incomplete, but its declared project/resource bytes must actually exist.

### 6.1 Progress and polling

When supplied, progress names a `phaseId`, `completedUnits`, `totalUnits` and a unit (`work`, `frames` or `candidates`). Completed units MUST be within `[0,totalUnits]`. Within one phase, unit and total are stable and completed units do not decrease; changed work accounting uses a new phase identity. Progress is neither a musical-quality measurement nor a wall-clock completion guarantee.

`statusRequest` binds `jobId` and `requestSha256`; the provider also checks the authenticated requester's ownership. Optional `afterSequence` is the latest snapshot the requester possesses, not a command to advance state. A response is the current complete `jobState`, even when unchanged. A value ahead of the provider's retained sequence is diagnosed as `SEQUENCE_CONFLICT`; the provider does not fabricate intervening states.

Delivery need not be ordered. A client keeps the highest accepted sequence for each correctly bound job, ignores stale snapshots for current display, and may retain them as history. Different snapshots claiming the same job/sequence are `SEQUENCE_CONFLICT`. Sequence gaps are permissible when updates were omitted or lost; the full snapshot supplies current state, and missing history is not invented.

## 7. Cancellation and terminal races

`cancel` identifies the job and exact request digest. It asks the provider to stop work; it is not an instruction to alter a saved OSTF project or delete accepted audio. The provider verifies job ownership independently of the fields in the message.

| `cancellation.disposition` | Required interpretation |
|---|---|
| `requested` | The provider committed `cancellationRequested:true` while the job was queued or running. The returned snapshot is nonterminal. Actual cancellation is reported later by `jobState.state:"cancelled"`. |
| `already-terminal` | A terminal snapshot already won the race. Return that exact snapshot, whether succeeded, failed or cancelled. |
| `denied` | Cancellation was not accepted; include a nonempty diagnostic list and the observed job snapshot. Do not imply that execution stopped. |

The first committed terminal transition wins. A cancellation request can be acknowledged while work is still running and lose a subsequent race to successful completion or failure. An acknowledgement by itself MUST NOT be shown as completed cancellation. The `cancellationRequested` flag can change from false to true while nonterminal; it does not revert to false. Terminal snapshots retain its final value.

Duplicate cancellation requests are harmless. While the flag is already true and work is nonterminal, the provider can return the same snapshot without another increment solely for the duplicate. Once terminal, it returns `already-terminal`. A timeout or disconnected requester does not imply cancellation. The provider MUST NOT publish new candidate identities after the terminal snapshot; a later network delivery may deliver an already committed candidate with an earlier `publishedAtSequence`.

## 8. Candidate publication and actual result artifacts

`candidate` publishes `jobId`, `requestId`, `requestSha256`, `publishedAtSequence`, a shared `Candidate` record and a `resultProject` artifact descriptor. Candidate identity, base context and selected capability/offer MUST match the accepted request. The provider first commits the candidate into the job's candidate set at the stated sequence; network delivery of the candidate and the corresponding job snapshot may occur in either order.

The result project is a real, complete, self-contained OSTFP bundle, not a promise to upload the waveform later. It includes the generated/symbolic musical state, relevant actual assets, a Generative Music companion containing the same Candidate JSON value, its Request, selected capability and complete stored dependency closure. Its active context MUST equal the candidate's `outputContextId`, and its active Score/Production bytes MUST match that context. The candidate's base context and original conditions remain available and are not retargeted to the generated output.

The contained output context is a history-free snapshot, while the surrounding result project may preserve generation history. Candidate snapshots preserve the whole proposed musical state, including the material outside the writable scope. Public audio remains in Production `audioSource` assets and the inherited Audio Model. A nested request/result reference does not create another waveform registry or redefine `EntityRef` resolution.

An output candidate can honestly report partial coverage, unmet constraints, unknown editability or an unavailable engine state. Such a result is representable; it MUST NOT label absent data as present or an inferred note alignment as acoustic isolation. Required unmet/unknown assessments prevent ordinary requirements-satisfied adoption under the profile. A provider can publish an incomplete diagnostic candidate without claiming the desired output was achieved.

Once published, the Candidate JSON value and its result-project byte identity are immutable. Corrected outputs receive a new Candidate ID and explicit supersession when applicable. Redelivery may use a different authorized locator for the **same** bytes, but it cannot silently replace the published result. The provider retains published resource availability according to its declared transport/retention contract; a descriptor alone is not evidence that a later transfer succeeded.

The examples accompanying this specification can use `origin.kind:"authored-fixture"` and `declarationBasis:"authored-fixture"`. Those are hand-authored illustrative states; they are not evidence that an AI engine, human vocalist, network service or measured signal assessment ran.

## 9. Host adoption remains a separate transaction

Receiving `submission`, `jobState` or `candidate` does not select a take, unmute a region, add notes, overwrite lyrics, replace audio, start a synthesizer or grant a plugin new write paths. The host may offer an explicit preview of a staged result. A preview does not constitute adoption.

For adoption, the host resolves the Candidate against its frozen Request and base context, evaluates the applicable required outputs/edits/constraints, and compares the actual current project to that exact base. Changed current Score or Production bytes make the base stale. The host rejects adoption or authors an explicit rebase/new Request and new Candidate; it does not apply an old complete candidate snapshot over later human edits.

An authorized adoption publishes the whole intended Score, Production, assets and history together, retaining original material and the required mute/comp/render selection semantics. The host then records the Generative Music `Adoption` receipt with actual base/candidate/result contexts. No receipt hashes itself or its enclosing companion. Explicit overrides preserve unmet reports and cannot override structural integrity, stale-base protection or unavailable real processing capabilities.

Plugin Context 1.3 keeps its inherited Core/Take mutation allowlist. Generation Exchange supplies no JSON Patch escape hatch and no implicit cross-document authority. Distributed Session 0.6 state revisions also remain independent from job sequences and project adoption revisions.

## 10. Diagnostic vocabulary

Diagnostics have a native `code`, severity (`info`, `warning`, `error`), optional message, requirement/resource IDs and namespaced extensions. Referenced requirement IDs identify the actual frozen Request; unknown IDs are not silently attached to another request. Additional vendor diagnostic detail belongs in `extensions`, not an invented meaning for a native code.

| Code | Meaning |
|---|---|
| `STRUCTURE_INVALID` | JSON, Base64, schema or duplicated readable/raw Request disagreement. |
| `FAMILY_UNSUPPORTED` | Unsupported exact protocol/profile/family combination. |
| `CAPABILITY_UNSUPPORTED` | The selected offer cannot satisfy a requested required action or limit. |
| `RESOURCE_UNAVAILABLE` | Required declared bytes cannot be obtained through the authorized transfer binding. |
| `RESOURCE_HASH_MISMATCH` | Actual artifact/request bytes or length disagree with their pin. |
| `CONTEXT_MISMATCH` | Request, capability, input/base/output context or project binding is inconsistent. |
| `REQUEST_ID_CONFLICT` | An accepted Request identity is reused with another immutable submission fingerprint. |
| `IDEMPOTENCY_CONFLICT` | The same idempotency key is reused for different content. |
| `IDEMPOTENCY_EXPIRED` | An old deduplication association is no longer actionable; no automatic new job is created. |
| `SERVICE_STATE_LOST` | Provider cannot safely maintain its durable service/deduplication namespace after state loss. |
| `JOB_UNKNOWN` | No addressable job matches this provider namespace. |
| `JOB_OWNERSHIP_MISMATCH` | The transport identity does not own or have access to that job. |
| `SEQUENCE_CONFLICT` | Same sequence has conflicting values, or a requester claims an impossible future revision. |
| `STATE_CONFLICT` | Invalid transition, changed immutable message/candidate, or contradictory operation state. |
| `LIMIT_EXCEEDED` | A declared size, complexity or service resource limit prevents the operation. |
| `INTERNAL_ERROR` | Provider processing failed without substituting invented musical data. |
| `AUTHORIZATION_REQUIRED` | The transport/host permission necessary for this action has not been established. |
| `CANCEL_DENIED` | Cancellation was not accepted under the service's stated policy. |
| `CONTRACT_UNMET` | Actual candidate output did not satisfy a requirement; detailed assessments remain in the Candidate. |

A diagnostic message alone does not change a job state or modify a project. State changes require a provider-authoritative snapshot. An opaque artifact locator or a successful file transfer does not establish successful generation, acceptance or adoption.

## 11. Native provider and requester obligations

A provider claiming this protocol implements all envelope and identity rules for the actions it exposes, reports unavailable actions truthfully, preserves the selected request contract, maintains ordered durable job state, and publishes real hashed result bytes. It need not implement every generative operation or material domain; its capability offers declare the supported subset.

A requester verifies identity and reference rules before treating messages as applicable, preserves raw request bytes for retries, retains failed/partial results as such, and distinguishes computation, output assessment and host adoption in its user interface. Required scope or content changes create a new request. Unsupported private engine payloads can be preserved without pretending to re-render them.

Transport adapters MUST declare their service namespace, authentication/authorization mapping, message/artifact size limits, delivery and polling behavior, retry retention, resource lifetime and cancellation limitations. They MUST NOT silently execute resource bytes, follow arbitrary URIs or infer a plugin load instruction from namespaced data. Native package extraction/path and inert-state rules continue unchanged.

## 12. Publication and examples

The exact message schemas, complete request/result fixtures and authored alternate outcomes accompany this written specification. [EXAMPLES_GUIDE.md](EXAMPLES_GUIDE.md) and [EXAMPLE_CATALOG.json](EXAMPLE_CATALOG.json) identify their actual artifact bindings and preconditions. The catalog's alternative cancellation, unsupported-capability and retry records are independent illustrations unless explicitly joined into one complete sequence.

No client/server exchange, schema validator, audio model, converter, cancellation race test or interoperability test was run as a release prerequisite. The user authorized a written-specification release without validation. This document defines obligations for future implementations; it does not present the authored fixtures as execution evidence.
