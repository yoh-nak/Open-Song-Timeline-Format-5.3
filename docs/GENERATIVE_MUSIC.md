# OSTF Generative Music Profile 1.0.0

**Normative specification for OSTF 5.3.0.**

Schema: [ostf-generative-music-1.0.schema.json](../schema/ostf-generative-music-1.0.schema.json). Related contracts: [Editable generated music](EDITABILITY.md), [Generation Exchange](GENERATION_EXCHANGE.md), [package and migration](PACKAGE_AND_MIGRATION.md).

## 1. Purpose and placement

This profile specifies a portable generation request, the concrete music state used as input, the requested output and editability, an engine's capability declaration, actual candidate projects, and the host's decision to adopt a candidate. It applies to instruments, singing, spoken or unpitched material, and mixtures. It does not prescribe a generator, neural architecture, audio processor, model format, quality score or service.

The native companion identifies itself with `profile:"OSTF-Generative-Music"` and `profileVersion:"1.0.0"`. Manifest 1.3 identifies it using document role `generation`. A project has at most one active companion. Its root `score` is the same exact Score 5.3 binding used by Production 0.6; `productionSha256`, when applicable, pins the active Production bytes.

Actual musical data remains in its established location. Core owns Notes, MIDI, Harmony, Lyrics, Voices and singing metadata; Notation owns written music; Production owns playable assets, regions, channels and takes; Audio Model owns acoustic objects, representations, edit plans and renders. The inherited Core `generation` metadata retains its original meaning. This companion does not rename it, move it or extend the legacy Plugin write scope.

MUST, MUST NOT, SHOULD and MAY express normative requirements, recommendations and options. A conforming stored record does not establish that an engine ran or that an artistic criterion was achieved.

## 2. The four separate outcomes

An implementation MUST distinguish:

1. **Request acceptance:** an identified engine agrees to execute one immutable request under its advertised offer.
2. **Job completion:** computation finishes and the requested candidate count is published, or the job fails/cancels with available partial results.
3. **Requirement assessment:** actual outputs and post-generation capabilities are assessed against the request.
4. **Project adoption:** an authorized host atomically makes a particular candidate the current music state.

None implies the next. A successful job may produce candidates that fail required criteria. A cancelled job may already have published a usable candidate. Receiving a candidate never starts playback, changes routing, selects a take, executes a model or applies a Plugin patch.

`candidateCount` is the exact requested number of alternatives, from 1 through 256 for this profile version. Native Exchange `succeeded` requires that many published candidate identities. Each candidate remains independently assessable. A provider unable to deliver the count reports failure/cancellation and preserves already published candidates; it does not quietly reinterpret the count as a maximum.

## 3. Collections, ownership and immutable identity

The companion has a stable document `id`, an active Score binding, `activeContextId`, `resources` and `contexts`. Optional collections are `engines`, `requests`, `candidates` and `adoptions`. An absent collection supplies no records; it does not request their inference.

| Collection | Identity and meaning |
|---|---|
| `resources` | Exact non-audio bytes and their declared role. |
| `contexts` | Complete immutable music-state snapshots. |
| `engines` | Immutable capability/configuration declarations. |
| `requests` | Frozen input, scope, instruction and requirements. |
| `candidates` | Actual staged output contexts and honest assessments. |
| `adoptions` | Immutable host decisions; append-only history. |

IDs MUST be unique within each top-level collection. A resource, context, capability, request, candidate or adoption ID identifies an immutable payload. Changing its content or dependencies requires a new ID. The document's stable ID does not make its whole serialized companion immutable: appending history or changing the active binding produces new document bytes and a new manifest digest.

Within a Request, IDs of output requirements, edit requirements and constraints MUST be unique across all three collections. Conditioning IDs are local to that Request. Offer IDs are local to an EngineCapability. Candidate output IDs, assessment IDs and editability-claim IDs are local to their respective candidate collections. No identity is inferred from an array index or label.

All local ID references MUST resolve to their declared type. `supersedesRequestId` and `supersedesCandidateId`, if present, identify retained earlier records. Supersession and resource/context dependency graphs MUST be acyclic. An old record is not overwritten to make a later result appear compatible.

The profile does not add a `generation` domain to common EntityRef 1.0. Generation-local IDs are resolved by this profile's own named fields. A Selection wraps the existing EntityRef with an explicit context; its entities keep their established Core/Model/Notation/Production/Audio namespace and owner rules.

## 4. Exact music-state contexts

A Context contains `id`, `projectResourceId`, `scoreSha256` and, when the snapshot contains Production, `productionSha256`. The referenced resource MUST have kind `snapshot-project` and media type `application/vnd.ostf-project+zip`.

The resource bytes are a complete, self-contained OSTFP with compatible exact-version documents and all referenced music-state assets. It MUST obey ordinary mimetype ordering, path, byte hash, asset binding and input-safety rules. Native context snapshots contain Score 5.2 or 5.3. A writable Request base and every Candidate output MUST be 5.3; a 5.2 context is conditioning/history until an explicit migration creates a 5.3 base.

A native context snapshot MUST omit Generative Music companions, Generation Exchange messages and generation-resource bindings. A producer MUST NOT smuggle that omitted history into an opaque attachment merely to recreate recursive context history. The parent companion retains the complete generation history; the snapshot is an intentionally history-free projection of music state. Ordinary original-source attachments are retained when part of that music state's dependencies.

This separation avoids a document hashing itself and avoids a candidate embedding the history that already embeds that candidate. A snapshot's own archive digest identifies exact archive bytes. Its inner `scoreSha256` and `productionSha256` identify exact serialized document bytes, without JSON normalization. Presence of Production and its digest MUST agree; an omitted pin cannot conceal an existing Production document.

The active context MUST have exactly the same Score and optional Production bytes as the parent project's active pair, and their declared assets MUST resolve to the same exact byte identities. Archive member ordering or compression can differ between the parent and context. Appending Generation history or repacking an otherwise unchanged project does not by itself make its music state stale. Changing Score/Production bytes or an asset dependency does.

Contexts are independent binding environments. An ID in an old request cannot be silently resolved in the current Score because its spelling happens to match. Resources and snapshots are data; their presence never authorizes network retrieval, plugin execution or loading model code.

## 5. Generation resources and the existing audio registry

Resource kinds are `snapshot-project`, `engine-state`, `parameters`, `evidence` and `other`. Each supplies its exact SHA-256, byte length, media type and URI. Manifest `generationResource` bindings resolve the bytes for a resource in the named companion document. The digest is over original bytes; a parser's reserialization is different data.

This is a registry for Generation's non-audio dependencies, not a second waveform registry. A waveform used as music MUST be a Production `audioSource` asset within its relevant context, with real sampling metadata and bounds. Generated provenance belongs to the corresponding Audio Model source/object and any supplied generation record. Neither the word `generated` nor a pitch label supplies waveform bytes.

Engine state may be a private latent, continuation state, identity token recipe, processor parameters or another explicitly identified payload. Its bytes can be preserved without the software required to interpret them. A state resource does not grant portable editing or guarantee that an engine will remain available. An engine-required opaque state MUST NOT be substituted for a public waveform fallback without reporting the change in capabilities.

## 6. Selections and scope

A Selection names `contextId` and either `wholeProject:true` or one or more nonempty selector lists:

- `entities`: existing typed EntityRefs, with required owners for locally scoped entities.
- `jsonPointers`: an exact `score` or `production` document plus an RFC6901 location. The empty pointer selects that document root.
- `ranges`: explicit source-tick, finite-performance-tick or decoded-source-frame intervals.

Entries inside a selector list form a union. Different supplied lists restrict one another by intersection. For example, a Track entity and a source-tick range select the part of that Track within the range. A pointer to a different document cannot silently broaden a Track selection. If the intersection cannot be resolved unambiguously, the request is unresolved and MUST NOT execute as though it selected the whole project.

JSON Pointer is useful for immutable fields without their own durable ID, such as a tempo-list entry. It is a location inside exact pinned bytes, not a persistent object identity and not a permission to perform arbitrary JSON patches. Generation scope does not enlarge Plugin Context's mutation allow-list.

Scope contains `kind`, `target`, `readContext` and `protected`. `kind:"project"` requires a whole-project target; `selection` requires explicit selectors. All scope selections resolve in `baseContextId`. The writable target is the maximum authorized musical change. Read context grants read access only. Protected selections are excluded from the writable target even when the selections overlap.

Candidate snapshots MUST retain unaffected musical material. Required version/revision identifiers, hashes, newly allocated result IDs and dependency records may change as necessary to represent the authorized result, but bookkeeping is not permission to rewrite protected notes, words, source bytes, routing or selected takes. A producer MUST explain any impossible preservation constraint instead of broadening the scope.

## 7. Time, repetitions and edit boundaries

Source-tick ranges use the context Score's PPQ and source-global timeline. Performance-tick ranges use the global finite Performance Plan clock, identify a Plan and Visit, and MUST remain within that Visit's actual interval. Source-frame ranges use decoded sample frames of the named Production `audioSource` asset. Multi-channel frames retain the 5.2 meaning.

Intervals are half-open. Zero duration is a point and is permitted only as an insertion/continuation anchor, not as an existing playable region. Arithmetic MUST not overflow or silently round. A conversion between ticks, notation rational positions, Performance Visits and frames requires the corresponding explicit tempo/occurrence/time mapping and its known origin. A non-integral projection is reported or explicitly materialized under a declared policy.

Selecting one repeated Visit MUST NOT alter every playthrough of its source material. Different audible results for individual Visits continue to require the inherited Take/Comp/Visit selection mechanism or a new explicit materialized production revision. A Generation selection or Musical Model link cannot create an implicit new playback rule.

Coarticulation, reverberation, release tails, crossfades and continuity can require surrounding context. An engine may read declared neighbors, but it may only change handles already included in the writable target. A crossfade changing adjacent samples must fall inside that target. If natural output requires a larger write region, the producer returns a scope diagnostic and the caller creates a new request; it does not treat `readContext` as write permission.

## 8. Instructions, conditioning and operation meaning

`prompt.text` is the natural-language instruction. `language`, when known, is its language tag. `negativeText` is a preference about unwanted content; it cannot weaken explicit requirements or authorize an action outside scope.

Conditioning entries identify actual selections or exact resources. Kinds distinguish audio, score, notation, MIDI, lyrics, phonemes, style, performance and engine state. A weight is a relative engine preference, not a calibrated probability or a hard musical requirement. Hard constraints belong in `constraints` with explicit criteria and priority.

| Operation | Meaning within the declared writable scope |
|---|---|
| `generate` | Create requested musical material from the frozen context and conditions. |
| `regenerate` | Propose replacement material for existing selected content. |
| `continue` | Create a continuation at the explicit anchor; declared earlier material remains protected. |
| `insert` | Add musical events/content at a declared position. Rippling or extending following material requires that change to be in scope. |
| `delete` | Remove selected content; any necessary acoustic repair/re-synthesis is explicit. |
| `transform` | Change selected material under explicit preservation, output and editability requirements. |

These names do not specify DSP algorithms. Deleting a lyric unit and synthesizing a natural replacement transition is different from muting a source range. An engine unable to honor the requested interpretation MUST report the unsupported operation.

## 9. Output modes and requested products

An OutputRequirement has a stable local ID, `required` or `preferred` priority, kind, granularity and coverage requirement. An audio requirement also specifies a concrete WAV sample format, sample rate and one or two channels. Format conversion is an explicit production step; a consumer does not relabel incompatible bytes.

Optional `baseSelection` binds an existing intended part, Voice or other target in the Request base context. It MUST be consistent with the writable scope; it cannot grant additional authority. Newly requested parts need no invented pre-existing entity: their requirement IDs identify their intended result until actual candidate IDs exist. The generic symbolic kind `score-data` covers established Score information such as harmony, sections and arrangement. More specific kinds SHOULD be used when they apply. It never authorizes arbitrary fields or changes the Core contract.

| Output mode | Required primary products |
|---|---|
| `audio` | At least one required audio output; symbolic products may be preferred, not required. |
| `symbolic` | At least one required Core Notes, Score Data, Notation, Lyrics or Phonemes output; audio may be a preferred preview. |
| `hybrid` | Required audio, at least one required symbolic product and a required alignment product. |

An alignment requirement means actual native relationships between the named representations, not a matching label or filename. Retained input notation/lyrics can be part of a hybrid result when the actual generated audio is explicitly associated with them. The associations remain many-to-many and do not imply isolated sound components.

An audio result may include an explicitly silent selection under the inherited mute/Take/Comp rules, for example after deleting the final sounding event. Silence MUST be represented by that actual native playback state, not fabricated note events or an invented nonempty signal. A requested waveform encoding governs actual delivered waveforms; it does not require a dummy WAV merely to represent an existing native silence selection. The candidate still preserves the complete proposed state and dependencies.

Granularity distinguishes project, part, voice, note, phoneme and component. It describes the requested addressability/coverage, not a requirement for one WAV file per unit. Audio editability is separately specified by EditRequirements. A note-level label without a suitable acoustic representation or engine-supported re-synthesis contract cannot satisfy an independent-note-edit requirement.

An implementation MUST retain a failed or unknown requirement report even if another output is satisfactory. For example, producing a good mix does not satisfy a required vocal stem, and providing three instrument stems does not establish note-level isolation within each chord.

## 10. Constraints, continuity and reproducibility

Constraints have explicit `criterion`, kind and priority. Standard kinds are:

| Kind | Required interpretation |
|---|---|
| `preserve` | Named aspects of a selection remain equal under the declared comparison. |
| `musical-context` | The result satisfies the criterion against the referenced musical context. |
| `continuity` | Reuse declared engine identity/state or condition on exact references. |
| `boundary` | Apply the requested hard, crossfade or contextual join inside the writable scope. |
| `custom` | A versioned feature with a parameter resource, explicitly supported by the consumer. |

Preservation comparisons are byte identity, parsed JSON-value equality, declared tolerance or human approval. Byte identity applies to the exact identified byte resources. JSON comparison does not normalize strings, rename IDs, quantize timings or coerce types. A tolerance requires its exact parameter resource and stated units/method. Human approval remains unknown until a real decision is supplied. Native integrity requirements cannot be relaxed by a tolerance.

An unrecognized required custom feature MUST be rejected or retained unresolved; a private feature identifier SHOULD use a reverse-DNS namespace. Preferred unsupported features remain reported as such. `evaluator` identifies producer, host or human responsibility; it does not manufacture evidence.

Continuity separates `same-engine-identity` from `reference-conditioned`. The former pins engine ID/version and a token or exact state; the latter identifies concrete reference selections. A token from one engine is not a universal voice ID. Matching a token proves the same token was requested or returned, not the same perceived singer, timbre, articulation or emotion. A ContinuityResult preserves the actual returned handle and still needs its corresponding Assessment.

Reproducibility requests distinguish stored-output interchange, same-engine best effort and a requested same-engine deterministic contract. Seeds are opaque engine-defined strings. Deterministic execution requires the exact model/configuration/environment and an honest assessment; no shared random sequence, cross-platform equivalence or cross-engine identity follows from a seed. Exact existing output is reproduced by retaining its bytes and digest. Candidate `same-engine-asserted` remains a producer assertion, not an independent certification.

## 11. Capability snapshots and engine selection

EngineCapability identifies an implementation, optional model/configuration/environment and one or more offers. Each offer declares supported operations, output modes, material domains, conditioning kinds, output kinds, granularities, editing actions/methods, constraint kinds, formats and limitations. Audio-producing offers enumerate actual output formats. Missing language/limit information is unspecified, not unlimited support.

Each offer is one compatible capability row. A caller MUST NOT combine a feature from one offer with a different offer's material domain or format and claim support for that invented combination. Engines SHOULD split offers when their limits differ. Preferred capability selection cannot silently weaken a required output or constraint.

A saved Request can be unassigned. When `engineCapabilityId` is present, `offerId` is also required, and vice versa. Native Generation Exchange submission additionally requires this pair: the caller captures a concrete capability snapshot and freezes its choice before submission. A provider accepting the request retains the exact selected declaration and offer; a different model/configuration or changed contract requires a new request.

`declarationBasis:"self-declared"` is an engine's claim. `authored-fixture` identifies an illustrative declaration in examples. Neither is independent implementation certification. A consumer still decides which actions it actually supports and whether the required assets, states and engines are available now.

## 12. Actual candidates and coverage

A Candidate references its Request, exact base context, selected engine capability/offer and actual output context. The output context is a complete proposed project state, including unaffected material, all byte dependencies and explicit playback selection. An unpublished filename, a prompt, an anticipated asset digest or a placeholder WAV is not a delivered candidate.

Each CandidateOutput refers to an OutputRequirement, actual native selection and Coverage. Selection/universe/covered/gap references resolve in the candidate output context. Extra non-audio state/evidence resources may be identified separately. Audio outputs refer to actual Production sources/regions or related Audio Model representations; symbolic outputs refer to their canonical Score data.

Coverage declares granularity, universe, represented selections and gaps. The universe MUST cover the requested intended units, including absent or unresolved ones. A producer MUST NOT shrink it to the units it happened to detect or generate and then label the result complete. Missing requested phonemes, omitted chord tones and unexplained alignment portions are gaps. If the intended universe cannot be established, coverage is unknown. Complete coverage requires every actual member represented and no gaps; a schema cannot prove it from labels alone.

`origin.kind:"engine-output"` asserts an actual generator output. `authored-fixture` marks a hand-authored example/expected record and MUST NOT be presented as actual AI singing, measured inference or a completed external engine job. Sample waveforms may be synthetic authored data; their origin label remains honest.

## 13. Requirement assessment and eligibility

For ordinary acceptance, a candidate MUST have exactly one final Assessment for every output requirement, edit requirement and constraint in its Request. Unknown/omitted/duplicate/conflicting assessments prevent a complete acceptance decision. Reassessment creates a new candidate snapshot rather than overwriting an immutable report.

| Status | Acceptance meaning |
|---|---|
| `met` | The criterion is satisfied under the declared basis and available evidence. |
| `unmet` | The criterion is not satisfied. |
| `unknown` | Evaluation or evidence is insufficient. |
| `not-applicable` | The producer says the criterion does not apply; this does not waive a required request. |

Every required item must be `met` for `requirements-satisfied` adoption. Required `unmet`, `unknown`, `not-applicable` or missing items block it. Preferred failures remain visible and do not become hidden passes. Actual structural validity, exact dependency bindings, base freshness and scope preservation are mandatory regardless of request priorities.

The basis distinguishes structural inspection, producer assertion, signal measurement, human decision, authored fixture and not evaluated. Not evaluated means unknown. Signal measurement identifies actual evidence resources, including the method, units and scope sufficient to understand the claim. A producer MUST NOT invent a measurement because a request asked for one. A human-decision basis requires an actual recorded decision. Authored-fixture states explain a specification example and are not executed verification.

EditRequirements also require compatible, available EditabilityClaims with complete required coverage and actual dependencies. A `met` assessment cannot overrule an unsupported claim or turn inferred note alignment into separable audio. [EDITABILITY.md](EDITABILITY.md) specifies these obligations.

## 14. Atomic adoption and stale results

Adoption is performed by an authorized host, not by the generation provider merely delivering data. Before ordinary adoption, the host establishes the selected candidate's native integrity, request/capability correspondence, actual resource closure, required assessments, allowed scope, and exact current music-state match to the Request base. A change made after job submission cannot be silently overwritten.

If current music state differs, the candidate remains stored as stale relative to that state. The host rejects adoption or explicitly reconciles into a new Request/Candidate based on the new context. There is no implicit nearest-ID merge. Appending unrelated Generation history or repacking identical musical bytes is not itself a music-state change.

The host stages the complete new Score, Production, assets, applicable native links and selection, then publishes them together with the new active context and receipt. Any failure leaves the prior current project intact. Original audio and referenced prior snapshots remain recoverable. A renderer uses the 5.2 replacement/delta, mute and comp rules, so a stored candidate cannot accidentally double-play with its source.

An applied Adoption names the Request, Candidate, base and result contexts, actor label, reason and policy. The result context MUST match the candidate's exact output music state. A host that changes the candidate's musical content, IDs, timing, rendering or dependencies first creates a new reconciled candidate/context; it cannot claim it applied the original byte-exact proposal. Harmless archive repacking retains inner byte identity.

A rejected Adoption names the rejected candidate/base and reason, with no result context. It does not switch the active context. Receipts are append-only historical facts, not a chain that automatically replays on open.

`policy:"explicit-override"` records an actual authorized choice to use a candidate despite listed unmet/preferred-to-ignore contract expectations. Every overridden failing required ID is enumerated and the reason retained. The old assessments and capabilities stay unchanged: overriding a missing note-edit feature does not make the audio note-editable. An override cannot waive native schema/byte integrity, resolve a stale base by fiat, expand write scope, execute unavailable code or violate protected data. Those require a new resolved request/candidate or a different explicit authorized operation.

## 15. Preservation and migration

Unknown versioned extension data is preserved when preservation is claimed. A consumer may preserve Generation history and play materialized audio while reporting unsupported generation/editing. It must not advertise those as implemented actions.

A 5.2 export can retain current canonical Score/Production/Audio Model data and actual selected waveforms through the specified version migration. Generative Music contracts and Exchange lifecycle are not native 5.2 semantics. The original 5.3 project or an explicitly described opaque attachment preserves them; this does not constitute native lossless generation interoperability with an older reader.

## 16. Authoring and implementation boundary

This specification supplies data contracts and processing obligations. It does not supply an AI model, singing engine, source separator, DSP implementation or inference API client. Every operation's advertised limits and each artifact's origin remain explicit. The release can be authored without running these implementations, as requested by the publisher. No schema or example label is evidence that the bundled illustrative engine exists or that a sound-quality criterion has been measured.
