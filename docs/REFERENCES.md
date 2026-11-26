# References and source boundaries

## Local normative sources

- [SPECIFICATION.md](SPECIFICATION.md): 5.3 ownership, version families and integration.
- [GENERATIVE_MUSIC.md](GENERATIVE_MUSIC.md): generation requests, contexts, offers, results and adoption.
- [EDITABILITY.md](EDITABILITY.md): operation-specific editable output contracts and their limits.
- [GENERATION_EXCHANGE.md](GENERATION_EXCHANGE.md): exact request bytes, job lifecycle, delivery, cancellation and idempotency.
- [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md): 1.3 container and history-free snapshots.
- [CONFORMANCE.md](CONFORMANCE.md): truthful capability and acceptance claims.
- [COMPLETE_MANUAL.md](COMPLETE_MANUAL.md): current chapters and adopted 5.2 foundations.
- [Original 5.2 release](../inherited/OSTF_5.2.0_GitHub_Release.zip) and [BASELINE_PROVENANCE.json](BASELINE_PROVENANCE.json): exact source archive and schema provenance.

## External format foundations

The new contract uses established JSON/schema/byte encodings. These references describe those encodings; they do not standardize OSTF generation semantics or certify this release.

- [JSON Schema Draft 2020-12 Core](https://json-schema.org/draft/2020-12/json-schema-core): resource identification, references, schema composition and the declared dialect.
- [RFC 8259 — The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259): JSON representation. OSTF's explicit no-duplicate-member and exact-byte binding rules are additional profile requirements.
- [RFC 4648 — Base-N Encodings](https://www.rfc-editor.org/rfc/rfc4648): the standard Base64 alphabet and padding used for exact request bytes. Generation Exchange names its stricter acceptance rules.

The inherited MusicXML, notation and acoustic references remain in the adopted 5.2 manual. 5.3 does not add a new universal score converter, source separator or audio algorithm. The generation requirements and snapshots are an OSTF design built over the supplied baseline; no equivalence with a particular commercial product is claimed.
