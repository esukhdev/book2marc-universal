# Core Metadata Model, v0.1.0

## Entity boundaries

Book2MARC separates intellectual content, published editions, and physical copies.

- **Work:** the distinct intellectual creation.
- **Expression:** a realisation of a Work, such as a language or revision.
- **Manifestation:** the published embodiment represented by a bibliographic record.
- **Item:** an individual physical or digital copy of a Manifestation.
- **Agent:** a person, organisation, or family associated with a resource.
- **Subject:** a topical or controlled access point.
- **Classification:** a scheme-specific notation and caption.
- **Provenance:** the source and verification history for supplied metadata.
- **Library Profile:** configurable institutional cataloguing and local rules.

The v0.1.0 JSON schema describes a bibliographic record for a manifestation and a separate item object. Work and Expression identifiers are relationship hooks; full entity registries are planned for a later version.

## Bibliographic record

Required top-level properties:

- `schema_version`
- `record_id`
- `record_status`
- `title.main_title`
- `created_at`
- `updated_at`

Optional groups cover identifiers, responsibility statements, edition, publication, physical description, series, languages, agents, subjects, classifications, provenance, item references, validation and extensions.

## Identifier policy

ISBN-10 and ISBN-13 are validated for syntax and checksum. An ISBN is an identifier, not a safe standalone key for merging editions. Records with a shared ISBN must retain separate manifestation identities until other edition evidence has been assessed.

## Provenance and verification

Each provenance entry records source, source type, method, and verification status. Confidence is a separate optional numeric value between 0 and 1. A confidence score does not mean a field has been verified.

AI-generated provenance cannot support an approved record until its verification status is `librarian_verified`.

## Library profiles

Profiles configure the bibliographic format, cataloguing code, classification scheme and edition, subject heading scheme, Cutter table, and institution-defined branch, item type, shelving location, barcode, call number and MARC overrides.

Book2MARC must not invent institution-authorised values when a profile does not supply them.

## Validation boundary

Schema and semantic validation check structure and selected rules. They do not certify the intellectual correctness of a subject heading, classification number, Cutter, or complete cataloguing record. Librarian review remains required.
