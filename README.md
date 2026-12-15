# Book2MARC Universal

Universal Book Cataloguing Assistant for Libraries

Book2MARC is an open, modular project to help libraries classify and catalogue books, retrieve and verify bibliographic metadata, generate MARC records, validate cataloguing output, and connect to Library Management Systems (LMS).

## Project status

Current development version: 0.2.0  
Stage: Source-neutral core and initial MARC21 engine.  
Release status: Development branch. Automated CI verification is pending.

See [Implementation Status](docs/IMPLEMENTATION_STATUS.md) and [Roadmap](docs/ROADMAP.md).

## Architecture

One source-neutral Python core supports multiple interfaces:
1. Core engine for metadata, cataloguing, classification, subjects, Cutter, MARC and validation.
2. Core REST API for user interfaces and integrations.
3. MCP server and portable Agent Skill.
4. Standalone web application.
5. LMS connectors, Koha first.

## Initial defaults

| Area | Initial default |
|---|---|
| Bibliographic format | MARC21 |
| Content standard | RDA |
| Classification | DDC 23 |
| Subject headings | LCSH |
| Cutter | Cutter-Sanborn Three-Figure Table |
| First LMS adapter | Koha |
| Internal exchange model | JSON |
| MARC binary generation | pymarc |
| Validation | JSON Schema and MARC structural checks |

These are profile defaults, not hard-coded institutional rules.

## MARC21 engine

The initial mapper converts supplied canonical JSON data into a pymarc record. It supports identifiers, language, title, responsibility statement, edition, publication, physical description, series, classification and subjects. It provides .mrc ISO 2709 bytes, .mrk mnemonic text, structural validation and a reader for round-trip checks.

Install MARC support:

    pip install -e ".[marc]"

See [MARC21 Mapping Specification](docs/MARC21_MAPPING.md).

Important fixed-field limitation: Field 008 is initially populated with 40 fill characters because Book2MARC must not guess publication dates, place codes, language codes or other fixed-field values. Supply reviewed 008 coding before production import. The current mapper does not create Koha 952 item data.

## Repository layout

    book2marc-universal/
    ├── book2marc/       Python core package and schemas
    ├── connectors/      LMS integrations
    ├── docs/            Specifications and decisions
    ├── exporters/       MARC and other exports
    ├── mcp-server/      MCP adapter
    ├── skills/          Portable Agent Skill
    └── tests/           Automated tests

## Development principles

- Keep the core independent of AI platforms and LMS products.
- Use a source-neutral metadata model.
- Make library rules configurable through profiles.
- Record source, retrieval date, verification state and transformations.
- Never merge editions on ISBN alone.
- Never invent institution-authorised values, barcodes, item types or shelving locations.
- Distinguish retrieved facts, generated suggestions and librarian-approved values.
- Protect credentials and institutional data.
- Test every module independently.
- Do not import unapproved AI-generated records into production catalogues.

## Installation

Python 3.11 or later.

    git clone https://github.com/esukhdev/book2marc-universal.git
    cd book2marc-universal
    python -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    pip install -e ".[dev,marc]"
    pytest

## Quick start

    from book2marc import (
        create_bibliographic_record,
        validate_bibliographic_record,
        bibliographic_record_to_marc,
        validate_marc_record,
        export_mrc,
        export_mrk,
    )

    record = create_bibliographic_record("Introduction to Library Science")
    json_report = validate_bibliographic_record(record)
    if json_report.is_valid:
        marc = bibliographic_record_to_marc(record)
        marc_report = validate_marc_record(marc)
        if marc_report.is_valid:
            binary_data = export_mrc(marc)
            mnemonic_text = export_mrk(marc)

Factories create draft/provisional objects. They do not invent barcodes, branch codes, item types, shelving locations, classification numbers or other institution-authorised values.

## Validation boundary

JSON validation checks schema structure and selected deterministic rules. MARC validation checks basic structural constraints. Neither certifies bibliographic accuracy, edition identity, classification correctness, subject heading quality or Cutter accuracy. The current 008 placeholder requires review and replacement. Librarian approval remains necessary before production import.

## Contribution

Read CONTRIBUTING.md and specifications in docs/ before proposing changes. Open an issue for significant design changes.

## Licence and attribution

Proposed licence: MIT. The licence file and its terms should be reviewed before redistribution.

Project attribution: Sukhdev Singh  
Website: https://sukhdevsingh.com

Classification schedules, subject heading lists, cataloguing standards and bibliographic data sources remain subject to their own licences and terms. This repository does not grant rights to proprietary standards or datasets.
