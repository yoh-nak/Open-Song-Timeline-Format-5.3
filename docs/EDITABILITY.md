# Editable generated music and audio

**Normative contract in OSTF Generative Music Profile 1.0.0 / OSTF 5.3.0.**

This chapter defines what a request for editable generated audio means, what evidence a candidate must retain, and what a receiving application can truthfully claim. It supplements [the Generation profile](GENERATIVE_MUSIC.md) and its [schema](../schema/ostf-generative-music-1.0.schema.json). Audio Model 1.0 remains the acoustic representation and edit-plan contract; its exact adopted text is retained in `docs/AUDIO_MODEL.md` within [the 5.2 distribution](../inherited/OSTF_5.2.0_GitHub_Release.zip).

## 1. Editability is scoped, not a universal level

A file can be playable without being regenerable. A waveform can be transposable as a whole without allowing an individual chord tone to move independently. A file with note labels can be navigable without supplying separated signals. A project can be editable by its original generator while another host can only preserve its state and play the cached waveform.

For that reason, this profile does not define a blanket label such as “fully editable audio.” An EditRequirement and its corresponding EditabilityClaim identify:

- The output and actual target entities/ranges.
- The requested action and material domain.
- The required/available processing method.
- The intended unit coverage and explicit gaps.
- Actual public representations or compatible engine/state dependencies.
- Limitations that affect the claim.

These are separate dimensions. An application MUST NOT replace them with a single ranking that silently implies unrelated capabilities. A one-note demonstration does not establish mixture support or complete phoneme coverage.

## 2. Existing data remains canonical

Generation does not create a new note, lyric, voice or waveform registry. A generated project uses the established structures:

| Data | Canonical representation |
|---|---|
| Concrete Notes, MIDI and performance events | Core Tracks/Clips/Notes and MIDI events. |
| Words, lyric units, voice ownership and alignments | Core Lyrics and singing structures; Notation lyrics where applicable. |
| Written pitch, spelling, rests, durations and notation symbols | Notation 1.0. |
| Cross-representation correspondence and aspect authority | Musical Model 1.0. |
| Playable waveform bytes, channels, regions and takes | Production audioSource assets, Audio Regions and Take/Comp. |
| Acoustic evidence, source-relative objects and representations | Audio Model sources, objects and representations. |
| Resolved acoustic edits and actual stored results | Audio Model editPlans and renders. |
| Generator state and generation-specific evidence | Generation resources with exact bytes and declared consumers. |

Generated material may have no Core Notes. Audio-only output is valid; the format does not force MIDI generation as an intermediate representation. A later producer can add a symbolic interpretation with honest analysis provenance. Conversely, a hybrid generator can supply symbolic content and acoustic associations directly when it actually knows them.

The provenance distinctions remain meaningful. Generated synthesis data is not relabeled as an analysis measurement. Post-generation estimates identify their analysis and hypothesis. Human corrections remain authored/confirmed information and are not silently overwritten by a newer estimate. Source role `generated` describes origin; it does not prove note separation, alignment accuracy or quality.

## 3. Public processing and engine re-synthesis

The request's method is `public-dsp`, `engine-resynthesis` or `either`. A claim names the method actually supplied, not the caller's unresolved preference. An available claim must be supported by the selected engine offer, its actual material domain and the concrete target dependencies.

| Method | Required meaning |
|---|---|
| `public-dsp` | Apply the inherited Audio Model operation meaning to actual public target representations with declared material support. The waveform algorithm and attainable quality can still vary between processors. |
| `engine-resynthesis` | A specifically identified compatible engine can produce a revised acoustic realization from preserved music/state/recipe under the stated limits. The old waveform is not promised unchanged. |
| `analysis-only` | Available information is an inferred association; acoustic editability has not been established. Availability is `unknown`. |
| `unsupported` | The requested action is unavailable in this supplied result. Availability is `unavailable`. |

The latter two are result descriptions, not affirmative requested methods. `either` does not permit an engine to satisfy a request with analysis-only data. A private engine operation requires its exact feature/version and relevant parameters; knowing the operation's container shape is not knowing its algorithm.

A public-DSP claim requires public-representation evidence for its target. An engine re-synthesis claim identifies the required capability snapshot and enough actual state or public input/recipe data for its compatible consumer. It may be stateless in the machine-learning sense: a frozen parameter/recipe resource can be sufficient when the declared engine contract says so. The file must not invent nonexistent model weights or hide a required dependency behind a generic engine name.

Saved `availability:"available"` is the producer's scoped claim under its declared dependencies. It is not a live guarantee that every receiving computer has that engine, compatible model, authorization or state. A receiving host determines its actual current ability. If it cannot execute the action, it preserves the claim and assets and exposes the operation as unavailable locally; it may play an applicable materialized result.

## 4. Action vocabulary and inherited semantics

The following actions preserve the exact Audio Model 1.0 meanings. Generation adds the ability to request and assess their future availability; it does not redefine their parameters or how they affect saved playback.

| Action | Resolved operation |
|---|---|
| `pitch-shift` | A cents offset, with frequency ratio `2^(cents/1200)`, applied to the declared target. |
| `pitch-curve` | A resolved Hz target or cents-offset curve in original source-frame coordinates. |
| `gain` | A dB gain applied once to the declared target. |
| `gain-curve` | A resolved gain trajectory with the inherited units and interpolation. |
| `formant-shift` | Requested spectral-envelope transposition, distinct from fundamental pitch. |
| `time-warp` | Explicit ordered source-frame/output-offset mapping and pitch-preserve/follow-rate intent. |
| `spectral-mask` | An actual versioned public STFT mask with its complete transform descriptor. |
| `replace` | A real supplied replacement waveform on a compatible sample grid. |
| `reverse` | Reversal of the target's decoded frame order. |
| `engine-operation` | A named versioned processor feature with retained parameters and actual supported dependencies. |

For `engine-operation`, a `public-dsp` classification still does not make the named private feature universal. The consumer must explicitly implement that feature; otherwise the operation is unsupported or a declared materialized fallback is used. A private latent cannot be reinterpreted as a public waveform or a different model's state.

The additional generative actions are:

| Action | Intended acoustic result |
|---|---|
| `note-insert` | Generate a new sounding event and its required context/dependencies. |
| `note-delete` | Remove a sounding event and, where required, regenerate its acoustic neighborhood. |
| `lyrics-replace` | Render changed words while respecting explicit retained music and voice constraints. |
| `phoneme-replace` | Render a corrected pronunciation/phoneme sequence with explicit affected scope. |
| `expression-change` | Regenerate specified expression or articulation under the request's criteria. |
| `regenerate` | Produce an alternative acoustic realization for the selected content. |

These require `engine-resynthesis` or a request accepting either method that resolves to engine re-synthesis. They do not introduce universal DSP formulas for natural language, singing or instrumental technique. A supported public pitch curve may alter vibrato numerically; a bare request for a different emotional performance belongs to the generative contract and needs explicit interpretation and assessment.

EditRequirements in this chapter describe post-generation acoustic editing and must name an audio OutputRequirement. Ordinary editing of Core MIDI or text remains the existing Core editor contract; it does not need a singing engine merely because `note-insert` here describes an audible re-synthesis operation.

## 5. Pitch metadata is not an edit command

An Audio Model object's `pitch.centerHz` describes its source-relative pitch information. Changing that number alone MUST NOT be treated as processing the waveform. Likewise, moving an associated Core MIDI Note does not automatically alter the audio or every linked notation event. Authority, scope and an explicit resolved transaction determine which representations change.

For example, a request to raise a generated note by two semitones may resolve to an existing Audio Model operation fragment:

```json
{
  "id": "raise-note-1",
  "kind": "pitch-shift",
  "targetObjectId": "generated-note-1",
  "coordinateSpace": "original-source-frames",
  "cents": 200
}
```

This is an illustrative operation fragment, not a complete project or proof that its target exists. A real plan binds the actual source/object/representation and relevant interpretation. The processor must support the target's actual domain. The immutable source remains unchanged; a new edit plan and actual output/render snapshot record the change. Original object metadata is not rewritten to pretend the source always contained the edited pitch.

Pitch curves may preserve a singer's deviation, use a corrected trajectory, or explicitly shape vibrato/drift/transitions. The resolved numerical curve governs. A textual instruction such as “remove vibrato” does not define identical results across engines. Undefined pitch through an unvoiced phoneme is not an instruction to invent a note there.

## 6. What supports independent-note editing

An independent-note claim must establish how the target contribution can actually be changed without falsely treating overlapping observations as separate signals. Valid approaches include actual suitable public component representations or an identified engine that can regenerate the required musical neighborhood from retained state. They have different preservation and quality characteristics.

| Supplied result | What it establishes |
|---|---|
| A stereo mix waveform | Playable bytes and whatever whole-target processing a host supports. |
| Instrument stems | Addressable instrument contributions; polyphony inside a stem may remain inseparable. |
| Waveform plus note/phoneme labels | Explicit labels/correspondence, with their declared provenance and uncertainty. |
| Actual note/component representations | Concrete acoustic contributions suitable for the declared public processing and decomposition contract. |
| Symbolic content plus compatible engine state/recipe | A bounded engine-mediated re-synthesis route, subject to that engine's real capabilities and availability. |

The rows are not universal quality levels. Several can coexist, and an implementation may supply public editing for one target and engine re-synthesis for another.

A crop of the same mixed waveform around every detected note is not independent-note evidence when the notes overlap. MIDI notes or pitch curves do not reverse that fact. A generator that directly knows separate contributions should retain them with their actual sampling grids, gain/delay/channel relationships and any residual required for reconstruction. A residual is not disposable noise. Shared reverberation, nonlinear processing, phase cancellation and unison contributions can invalidate naïve summation.

If re-synthesis changes a larger neighborhood, that neighborhood must be inside the writable scope. “Other notes unchanged” can mean unchanged intended notes, unchanged audible interpretation under a criterion, or byte-identical other audio; those are distinct constraints. The engine cannot claim byte preservation merely because it reused the same MIDI notes.

## 7. Notes, words, phonemes and acoustic boundaries

A lyric unit can span several notes; one note can contain multiple phonemes; a consonant can begin before the pitched vowel; repeated notes can share transitions; coarticulation and release tails can cross nominal note boundaries. A chorus can share one text while its Voices have independent timing, pitch and pronunciation.

Native alignment MUST therefore retain actual many-to-many relationships and their intended timing domains. A producer must not force one lyric unit, one phoneme, one MIDI Note and one waveform file into a universal one-to-one object. Audio Model evidence ranges may include attacks and tails beyond a nominal written duration. Written rhythm, intended performance timing and measured acoustic landmarks remain distinguishable.

For editable singing, a request can require audio, canonical lyric/phoneme/note products, an alignment product, and particular engine re-synthesis capabilities. The candidate reports which expected units have actual mappings and which remain missing or uncertain. A supplied phoneme string without alignment and a compatible rendering route does not establish phoneme-editable singing.

An edit to shared lyric text must account for every affected Voice. If only one Voice is intended to change, the implementation may need a new lyric document/unit and explicit rebinding of that Voice while preserving other Voices. It must not silently change a shared canonical document and describe the other singers as protected. The new identities and affected references form part of the authorized transaction.

Lyrics, Vocal and Chorus special tracks retain their 5.2 meanings: views/bindings over canonical words, voices and group membership. They do not synthesize sound by themselves. A Chorus declaration does not invent harmony pitches or authorize new mixer routing.

## 8. Complete coverage and truthful gaps

Every editability claim supplies a target Selection and Coverage. The claim's `outputId` resolves a CandidateOutput satisfying its EditRequirement's `outputRequirementId`. Action, material domain, method and required feature/version must match the request or an explicitly allowed alternative. Claim targets and coverage references resolve in the candidate output context.

The coverage universe is the intended set of requested units. For a known phrase, it includes the requested words/phonemes/notes even if the engine omitted some. For a newly generated phrase, the producer must establish the actual intended musical structure and identify unresolved portions of the audio; it cannot define the universe as only its confident detections. If it cannot establish the universe, coverage is unknown.

`complete` requires actual coverage of every member, no gaps and meaningful supporting dependencies for each required action. `partial` preserves explicit gaps; `unknown` makes no completeness claim. A selection that says `wholeProject:true` is not proof that every note in the project has an independently editable representation.

The engine must also report output requirements that it did not supply. A request for independent three-voice outputs is not fulfilled by a single mixed choir waveform with three labels. A request for a matching score is not fulfilled by an unrelated symbolic guess labeled authoritative. Such data can still be preserved with honest unmet/unknown assessments and estimated provenance.

## 9. Partial regeneration and continuity

Partial regeneration uses an immutable Request based on the exact state to be edited. It names the writable target, necessary neighboring read context, protected material, output requirements and relevant continuity constraints. Changed content becomes a new candidate snapshot; the original is retained.

For a changed syllable, an engine may need the preceding consonant transition or following vowel release. For a chord tone, it may need the complete instrument state or shared resonance. The request must distinguish readable context from writable handles. If the existing scope cannot accommodate the acoustic transition, the engine returns an unmet boundary/scope condition; the host may author a new, explicitly broader request.

A same-engine voice/instrument token or continuation state remains engine-scoped. An exact token can be retained even if its engine is unavailable. Reference-conditioned matching is an instruction to use known material, not a promise of identical identity or timbre. The producer reports actual returned continuity information and the corresponding criterion assessment.

When changing lyrics while preserving melody, the request refers to the actual retained melody and defines what preservation means. When changing melody while preserving pronunciation, it references canonical phonetic content and timing constraints. Retaining exact waveform bytes in a region whose words or pitches are changed is usually an inconsistent request for that region; the implementation reports the conflict rather than claiming all constraints were met.

## 10. Source preservation, rendering and playback

Public edits follow frozen Audio Model plans. Sources, objects, representations, analyses, plans and renders retain their immutable snapshot rules. A new result has its own actual asset/source and any necessary corresponding objects. Data and engine dependencies are pinned; stale output is not renamed into freshness.

An engine re-synthesis result is represented as actual generated audio in the candidate context. An actual Audio Model render record is used only when the output satisfies that model's plan/input/materialization contract; a generic text-to-audio generation must not invent a nonexistent Audio Model edit plan merely to fill a render field.

Ordinary saved playback remains Production Audio Regions, routing, mute and Take/Comp selection. Adding generation history, pitch labels, a request, a candidate or an Audio Model does not select playback. On adoption, the host must commit the intended actual output selection without double-playing the original mixture, separated stems and replacement. A generated dry stem remains pre-channel material unless explicit recorded processing says otherwise; a saved output cannot silently receive its effects twice.

Take alternatives remain alternatives until explicitly selected. Different generated results for different finite Visits use the established Visit-aware selection contract. This profile does not define an additional hidden playback scheduler.

## 11. Assessment, overrides and receiving-host behavior

An available editability claim is necessary evidence for an affirmative EditRequirement assessment, not sufficient proof of signal quality by itself. Required coverage, input domains, actual assets, compatible feature versions and constraints must also agree. A `met` result cannot contradict `analysis-only`, `unsupported`, missing state or incomplete required coverage.

When a receiving host cannot execute a stored available claim, it reports its own narrower capability while retaining the producer's immutable record. A valid stored waveform can remain playable. Playing it does not establish that the host can re-edit, regenerate, separate, pronounce new lyrics or decode private latents.

An explicit authorized adoption override can choose to retain/use a candidate with missing editability. The failed requirement stays failed. The UI or API must not relabel the candidate “editable” because the user accepted the sound. Integrity, actual base freshness and scope/protection obligations are not overridden this way.

Incoming generation-local IDs must be collision-checked when histories are combined. Implementations should choose sufficiently namespaced stable IDs. Equal spelling is not permission to merge different capability, context, resource or candidate payloads. A changed identifier/dependency set is a new record/request where required; exact submitted Request bytes remain the retry identity defined by Generation Exchange.

## 12. Worked request patterns

### Audio-only part

A host creates a minimal 5.3 music context with the requested tempo/harmony and an authorized generation range. It requests an `audio` product on a production-only audio track. The engine can return actual audio with no MIDI Notes. A whole-part pitch-shift requirement can be satisfied only to the extent the actual public target representation and processor domain support it; individual-note editing is not implied.

### Editable singing

A host requests `hybrid` output: required vocal audio, relevant symbolic/lyric/phonetic products, required alignment, and desired pitch or lyric re-synthesis actions. Existing Voices can be bound through OutputRequirement `baseSelection`; newly requested Voices are identified by requirement IDs until candidate entities exist. The generator returns real audio, canonical associated data, actual state/recipe when required, and per-action coverage. Unprovided phonemes or unavailable lyric re-synthesis remain explicit failures/unknowns.

### A new word in one Voice

A new request selects that Voice and its intended lyric change, identifies the fixed melody and voice continuity inputs, and includes sufficient writable boundary handles. A shared lyric document is not silently changed for other Voices. The result replaces only the authorized acoustic selection and related canonical data, creates fresh identities where meaning/dependencies changed, and is adopted atomically after exact-base comparison.

### A chord-tone change

A request identifies the intended tone and its actual material domain. Public processing needs suitable target contribution evidence; the presence of an instrument stem and a note label alone is insufficient. Alternatively, an identified engine regenerates a properly scoped instrument phrase from the preserved harmonic state. The candidate reports which neighboring intentions or audio bytes were preserved and the criteria used. Arbitrary mixed recordings do not acquire unique hidden-source recovery from this contract.

These are implementation patterns for the declared data model. Authored sample records are not claims of performed inference, singing synthesis, DSP quality assessment or application interoperability.
