# OSTFP 1.3, generation snapshots and version migration

**Normative for OSTF 5.3.0.** The adopted packaging and byte-resolution rules remain in the [complete manual](COMPLETE_MANUAL.md#baseline-5-2). This document adds the generation-specific binding and names the version changes.

## 1. Physical container and exact versions

An `.ostfp` is a ZIP. Its first member MUST be `mimetype`, stored without compression, with exactly `application/vnd.ostf-project+zip` and no newline. Its second member MUST be `manifest.json`. Keep the inherited path, duplicate-member, traversal, size and digest rules. There is exactly one active Score and at most one recognized active Production, Distributed, and Generative Music companion of each kind.

| Score | Production | Distributed | Manifest supporting this combination |
|---|---|---|---|
| 4.3.0 | 0.2.0 | OSTF-Distributed-Session-0.2 / 0.2 | Existing accepted versions; 1.3 preserves the old combination |
| 5.0.0 | 0.3.0 | OSTF-Distributed-Session-0.3 / 0.3 | Existing accepted versions; 1.3 preserves the old combination |
| 5.1.0 | 0.4.0 | OSTF-Distributed-Session-0.4 / 0.4 | 1.1 / 1.2 / 1.3 |
| 5.2.0 | 0.5.0 | OSTF-Distributed-Session-0.5 / 0.5 | 1.2 / 1.3 |
| 5.3.0 | 0.6.0 | OSTF-Distributed-Session-0.6 / 0.6 | 1.3 |

Companions remain optional. The table does not require every companion to exist. A native Generative Music 1.0 companion is allowed only with the current 5.3 Score combination. Generation 1.0 contexts may retain 5.2 music snapshots, but an executable writable request base and candidate output MUST use 5.3. A 5.2 context remains conditioning/history until explicitly migrated.

## 2. Companion and resource descriptors

The generation companion descriptor uses `role:"generation"`, `family:"OSTF-Generative-Music"`, `version:"1.0.0"` and the exact file digest. The conventional path is `generation.json`; the manifest path is authoritative. This is a recognized native role, not a disguised vendor supplement.

Generation Exchange messages, when included as supplemental documents, use `role:"supplement"`, `family:"OSTF-Generation-Exchange"`, `version:"1.0.0"`. They are stored messages, not commands to execute on project open. More than one message may be preserved as distinct declared documents. A history-free snapshot cannot contain these messages.

| Binding `resourceKind` | Registry selected by `documentPath` | Meaning |
|---|---|---|
| `coreResource` | Score `resources[]` | Existing source/import resource binding |
| `productionAsset` | Production `assets[]` | Existing waveform, plugin-state and other asset binding |
| `generationResource` | Generative Music `resources[]` | New snapshot-project or non-audio generation dependency binding |

`resourceId` MUST name an actual record in that registry. `assetId` MUST name the corresponding manifest asset. The declared SHA and length, where present, MUST describe the actual bytes. `generationResource` is not permitted on an older Score or without the native generation companion. It does not select arbitrary JSON Pointer locations or files belonging to another document.

Generation resources do not replace Production audio assets. Snapshot projects, parameters, engine state and evidence normally use manifest asset purpose `other`. Generated WAVs used by ordinary audio regions use Production `purpose:"audioSource"` and existing `productionAsset` bindings. This applies even if their Audio Model role is generated or rendered. The older opaque `renderedAudio` purpose does not gain sampling fields.

## 3. Three different project roles

### 3.1 Active project

This is the user's normal 5.3 OSTFP. Its manifest selects the active Score, optional Production, optional generation companion, supplemental messages and assets. Generation history is optional; ordinary playback remains the Production region/take/comp selection.

### 3.2 History-free context snapshot

A Generation `Context.projectResourceId` identifies a resource with `kind:"snapshot-project"`. That resource is a complete closed OSTFP containing the music state: Score, optional compatible Production/Distributed/plugin context and all declared required music/resource dependencies. Its native documents MUST omit Generative Music companions and Generation Exchange messages. It has no live link back to the enclosing history document.

All declared source resources and Production assets of a native context MUST resolve to actual internal snapshot members. `externalAssets` MUST be absent or empty. Origin URI strings may remain unchanged when manifest bindings provide the bytes. Model identity text alone is not an asset that the specification promises to redistribute; an explicitly required state resource is an actual dependency and cannot be replaced by such a label.

The context resource's SHA/length pin the whole ZIP. `Context.scoreSha256` and optional `productionSha256` pin its actual inner documents. If Production is absent, its hash MUST be absent. If it exists, its hash MUST be supplied. The root companion's active Score/Production binding and `activeContextId` MUST agree with that actual music state. Original context resources remain immutable after reference.

When producing a history-free snapshot, the writer omits the generation companion and its own history-only resources and bindings, while retaining every resource still needed by the musical state. It does not delete the history from the parent active project. Source attachments remain source attachments; their presence does not instruct a reader to recursively interpret unknown nested files.

### 3.3 Exchange request/result project

Generation Exchange `requestProject` and `resultProject` are complete immutable exchange artifacts. They DO contain the native Generative Music companion and the matching request/candidate plus its context and resource closure. They therefore are not Generation `snapshot-project` resources. Their references to history-free contexts terminate the native history dependency chain.

The exchange message carries these artifacts' exact hashes outside the artifacts themselves. The raw request bytes are also independently bound by the submit envelope. No artifact is required to contain a digest of itself, its enclosing archive, or a later response. The normative exact-byte/decoded-value rules are in [GENERATION_EXCHANGE.md](GENERATION_EXCHANGE.md).

## 4. Byte identity and active-base comparison

Hashes always apply to exact stored bytes. A JSON parse followed by serialization is not a substitute for the stored Score, Production, request or package bytes. Whitespace, member ordering and ZIP compression can alter an artifact digest even when interpreted values are similar. No generic canonical JSON algorithm is silently assumed.

An immutable snapshot resource remains bound to its exact package bytes. Host adoption compares the current musical state with the request base: exact Score bytes, exact Production presence/bytes, and their actual declared resource/asset closure. Adding an unrelated history record to the parent generation document does not change that music state. Repacking the enclosing active ZIP alone must not be treated as a musical edit, while its newly produced package digest is still different.

Changes to musical data, playback selection, routing, bound source bytes or relevant companion data cannot be dismissed as packaging differences. A receiver MUST resolve and compare the actual dependencies; a same filename or document ID is not enough. Authorization, policy and resource limits remain host responsibilities.

## 5. Candidate assembly and atomic adoption

A candidate's output context contains the complete proposed music state. It may retain unchanged resources by copying their exact bytes, or use a host's verified content store during staging; the native exchanged snapshot remains closed. The active project is unchanged while the candidate is stored or auditioned.

For adoption, the host resolves the pinned request/base and candidate, evaluates the required outputs/edits/constraints and the write/protection rules, and checks that the active music state still matches the base. An existing user policy may authorize automatic adoption; the standard does not require a new interactive confirmation for every result. The decision and actor are still explicit records.

On application, write the new Score, Production, declared assets and generation history with a coherent manifest. Publish them as one logical project transaction. An incomplete temporary archive is not the active committed result. The result context records the actual committed music state. If host-authorized reconciliation changes the candidate state, record the resulting context and explain the decision rather than pretending that the candidate bytes were applied unchanged.

The unchanged 5.2 selection rules remain mandatory: a replacement render cannot double-play alongside its covered input; inactive alternatives stay inactive; adding an Audio Model or a generation history record does not select a take, unmute a region or start processing. A stale-base result is preserved/rejected or explicitly rebased under a new request. Native scope/protection and referential-integrity rules cannot be overridden with a success label.

## 6. Upgrading 5.2 to 5.3

1. Preserve the original 5.2 file or package.
2. Author a new Score revision with `version:"5.3.0"`; keep existing musical fields and their meanings.
3. If companions exist, change Production to 0.6.0, Distributed to 0.6 and Plugin Context to 1.3 as appropriate. Reconcile actual referents and update exact Score hashes, including dependent Audio Model render pins where their intended result remains applicable.
4. Produce Manifest 1.3 with exact enclosed-family/version declarations, asset bytes and hashes.
5. Add a generation companion only when real requests/history are supplied. Existing 5.2 projects need not invent empty requests, fake analyses or generated provenance.
6. To start generation, form a closed history-free 5.3 context from the music state. Older retained 5.2 snapshots can serve as explicit conditioning/history.

The old Core `generation`, Musical Model, Notation, Interchange, Audio Model and Special Tracks fields retain their contracts. A family discriminator alone is insufficient for migrating a whole bound project if companion hashes remain stale.

## 7. Exporting 5.3 to 5.2

Export creates a separate projection. Retain the 5.3 original. Existing music, notation, lyrics, vocal expression, special tracks and Audio Model records can remain when they are otherwise representable in 5.2. Reconcile dependencies, lower family discriminators and update exact hashes and Manifest 1.2. Materialized audio remains actual playable assets subject to the inherited selection rules.

The new Generative Music companion, resource binding kind and Generation Exchange contract are not native 5.2 semantics. Remove those native descriptors/bindings from the projection. A writer MAY preserve the original 5.3 package or generation material as explicit opaque resources/assets using already valid 5.2 storage, and MUST report that generation-contract/editability-offer/history interpretation is no longer native. It MUST NOT relabel the new companion as active old-format data or claim a native lossless generation workflow because its bytes were retained.

| Data |5.2 projection|
|---|---|
| Existing Core/MIDI/lyrics/Voice/phonetics and five 5.2 profiles | Retained when valid; reconcile changed byte pins |
| Selected generated/rendered waveform | Retained through existing Production assets/regions |
| Public Audio Model edit plans | Retained if valid and dependencies supplied; execution still depends on reader capability |
| Generative requests, capability offers, editability promises and adoption history | Non-native; preserve opaquely or report omission |
| Engine-specific resynthesis state | May be preserved as opaque bytes; no automatic execution or old-reader understanding |
| Outstanding remote jobs | Not migrated into active old-format execution; retain explicit history/status only |

Exports to4.x or earlier5.x apply the inherited additional losses and compatibility rules, including the Special Tracks compatibility envelope. Generation records do not make unsupported notation, audio editing, phonetics or group identities native to an older format.

## 8. Preserved material and input limits

The [exact 5.2 release archive](../inherited/OSTF_5.2.0_GitHub_Release.zip) is retained unchanged, together with all 24 of its schemas. It also contains the earlier preserved history. [BASELINE_PROVENANCE.json](BASELINE_PROVENANCE.json) identifies its exact source and byte hashes.

Apply inherited safe archive/path handling and bounded decompression. Native history-free contexts prevent generation-history recursion; opaque resources still require normal byte/count/depth limits. Base64 is a byte encoding, not trust or authorization. Declared URLs, hashes, prompts, engine state and filenames do not authorize downloads, plugin loading or execution. A host reports unsupported limits instead of silently truncating dependencies and claiming a complete editable result.
