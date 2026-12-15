# MARC21 Engine Mapping Specification

Version: 0.2.0  
Status: Initial implementation, automated verification pending.

## 1. Design

The canonical Book2MARC manifestation record remains JSON. MARC21 is an export representation. Mapping must not mutate the canonical record or replace its provenance and verification data.

The initial implementation uses pymarc. It produces one MARC bibliographic record per manifestation. Copy-level item records remain separate and are not silently folded into bibliographic data.

## 2. Field mapping

| Canonical JSON source | MARC21 field | Mapping |
|---|---|---|
| record_id or supplied control_number | 001 | Control number |
| identifiers, ISBN-10/13 | 020 $a | ISBN |
| languages[0] | 041 $a | Language code as supplied |
| agents with author/creator role | 100 or 110 | Personal or corporate creator |
| title.main_title | 245 $a | Title |
| title.subtitle | 245 $b | Subtitle |
| responsibility_statements[0].statement | 245 $c | Statement of responsibility |
| edition_statement | 250 $a | Edition statement |
| publication[].place/publisher/date | 264 $a/$b/$c | Publication statement |
| physical_description.extent/illustrations/dimensions | 300 $a/$b/$c | Physical description |
| series[].title/numbering | 490 $a/$v | Series statement |
| DDC classification | 082 $a/$2 | Dewey number and edition |
| LCC classification | 050 $a | LC class number |
| UDC classification | 080 $a | UDC number |
| LCSH subject | 650, second indicator 0, $a | Topical subject |
| Sears subject | 650, second indicator 7, $a and $2 | Sears subject |
| Other supplied subject scheme | 653 $a | Uncontrolled index term |

The mapper only emits fields for supplied non-empty values. It does not infer authority identifiers, relator codes, filing indicators or local library data.

## 3. Fixed fields and leader

The MARC leader is supplied by pymarc unless an explicit 24-character leader is passed. Field 008 is emitted as 40 fill characters. This makes unknown coding explicit and avoids fabricating publication year, date type, place of publication, language or other fixed-field values.

The 008 placeholder is not a production-ready bibliographic fixed field. A later profile-aware fixed-field service must populate it from verified data and the applicable MARC21 format rules. A librarian must review fixed-field coding before import.

## 4. Structural validation

The initial validator checks:
- Record object type.
- Leader length of 24 characters.
- Three-digit numeric field tags.
- Control-field versus data-field representation.
- Duplicate control fields.
- 008 length of 40 characters.
- Two indicators on data fields.
- One-character subfield codes.

This is a structural check, not a complete MARC21 format validation or cataloguing quality assessment. Future work should add tag-specific repeatability, indicator and subfield validation using maintained MARC specifications.

## 5. Exports

- .mrc: pymarc ISO 2709 binary serialization. The Python API returns bytes.
- .mrk: readable MARCEdit-style mnemonic text. The Python API returns text.
- read_mrc: reads MARC binary bytes for round-trip verification.

File writing, batch export, character-set policy and download handling belong to a later service/API layer.

## 6. Deliberate exclusions

- No 952 Koha item field.
- No invented barcode, branch, item type, shelving location or local call number.
- No automatically generated DDC, LCC or UDC number.
- No authority record creation.
- No automatic approval of AI-generated metadata.
- No automatic transformation of unverified fixed-field data.

## 7. Python API

    from book2marc import (
        bibliographic_record_to_marc,
        validate_marc_record,
        export_mrc,
        export_mrk,
        read_mrc,
    )

    marc_record = bibliographic_record_to_marc(canonical_json_record)
    report = validate_marc_record(marc_record)
    if report.is_valid:
        binary_marc = export_mrc(marc_record)
        mnemonic_marc = export_mrk(marc_record)
        round_trip_records = read_mrc(binary_marc)

Install the optional dependency with pip install "book2marc[marc]".
