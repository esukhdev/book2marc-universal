# Book2MARC Universal

**Universal Book Cataloguing Assistant for Libraries**

Book2MARC is an open, modular project to help libraries classify and catalogue books, retrieve and verify bibliographic metadata, generate MARC records, validate cataloguing output, and connect to Library Management Systems (LMS).

The project uses one source-neutral cataloguing core with multiple interfaces and deployment options.

## Project status

**Stage:** Repository and project foundation  
**Implementation status:** Specifications and scaffolding only. Cataloguing functions are not yet implemented or production-ready.

See [IMPLEMENTATION_STATUS.md](docs/IMPLEMENTATION_STATUS.md) for current status and limitations.

## Objectives

- Retrieve bibliographic metadata from configurable sources.
- Support title-page and verso-page image input.
- Generate classification suggestions and Cutter numbers.
- Suggest subject headings.
- Create, validate, and export MARC21 records.
- Support standalone web deployment and AI assistant integrations.
- Integrate with Koha first, while keeping other LMS adapters independent.
- Preserve provenance, confidence, and verification status.
- Require librarian review before production import.

## Architecture

Book2MARC has a shared Python core and separated adapters:

1. **Core engine:** metadata model, cataloguing workflows, classification, subject headings, Cutter, MARC and validation.
2. **Core API:** stable service interface for user interfaces and integrations.
3. **MCP server:** exposes selected core operations to compatible AI clients.
4. **Agent Skill:** provides workflow instructions to AI assistants. It does not replace the cataloguing engine.
5. **Web application:** standalone user interface.
6. **LMS connectors:** Koha first, followed by other systems.

See [Architecture](docs/architecture/OVERVIEW.md).

## Initial configurable defaults

| Area | Initial default |
|---|---|
| Bibliographic format | MARC21 |
| Content standard | RDA |
| Classification | Dewey Decimal Classification, 23rd edition |
| Subject headings | Library of Congress Subject Headings (LCSH) |
| Cutter | Cutter-Sanborn Three-Figure Table |
| First LMS adapter | Koha |
| Internal exchange model | JSON |
| MARC binary generation | pymarc |
| Validation | JSON schema and MARC-level checks |

These are profile defaults, not hard-coded institutional rules. Library profiles must configure standards, local fields, item data, and validation rules.

## Repository layout

```text
book2marc-universal/
├── book2marc/            # Python core package
├── core/                 # Domain specifications and modules
├── api/                  # Core API
├── mcp-server/           # MCP adapter
├── skills/book2marc/     # Portable Agent Skill
├── connectors/           # LMS integrations
├── exporters/            # MARC and other exports
├── schemas/              # JSON schemas
├── tests/                # Automated tests
├── docs/                 # Specifications and decisions
└── .github/              # Contribution and CI configuration
```

## Development principles

- Keep the core independent of AI platforms and LMS products.
- Use a source-neutral metadata model.
- Make library rules configurable through profiles.
- Record source, retrieval date, verification state, and transformations.
- Never merge editions on ISBN alone.
- Never invent institution-authorised values, barcodes, item types, or shelving locations.
- Distinguish retrieved facts, generated suggestions, and librarian-approved values.
- Protect credentials and institutional data.
- Test every module independently.
- Do not import unapproved AI-generated records into production catalogues.

## v0.1.0 core release

The first core release provides:
- JSON Schemas for bibliographic records, copy-level items, and library profiles.
- Python factories for draft bibliographic records, provisional items, and configurable profiles.
- JSON Schema validation with ISBN-10 and ISBN-13 checksum checks.
- A validation gate that prevents approval when AI-generated provenance remains unverified.
- Automated tests and GitHub Actions CI.

It is a developer release, not yet an end-to-end cataloguing application. MARC generation, classification, Cutter generation, external metadata lookup, MCP, the web application, and Koha import remain planned.

## Installation

Python 3.11 or later.

```bash
git clone https://github.com/esukhdev/book2marc-universal.git
cd book2marc-universal
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

Install the optional MARC dependency when beginning MARC adapter development:

```bash
pip install -e ".[marc]"
```

## Quick start

```python
from book2marc import (
    create_bibliographic_record,
    create_item,
    create_library_profile,
    validate_bibliographic_record,
    validate_item,
    validate_library_profile,
)

record = create_bibliographic_record("Introduction to Library Science")
record_check = validate_bibliographic_record(record)

item = create_item(record["manifestation_id"])
item_check = validate_item(item)

profile = create_library_profile("default", "Default Library")
profile_check = validate_library_profile(profile)

print(record_check.to_dict())
print(item_check.is_valid, profile_check.is_valid)
```

Factories create draft/provisional objects. They do not invent barcodes, branch codes, item types, shelving locations, classification numbers, or other institution-authorised values.

## Validation boundary

Validation checks schema structure and selected deterministic rules. It does not certify bibliographic accuracy, edition identity, classification correctness, subject heading quality, or Cutter accuracy. AI-generated metadata remains provisional until librarian verification.

## Contribution

Please read [CONTRIBUTING.md](CONTRIBUTING.md) and specifications in `docs/` before proposing changes. Open an issue for significant design changes.

## Licence and attribution

Proposed licence: MIT. The licence file and its terms should be reviewed before redistribution.

Project attribution: **Sukhdev Singh**  
Website: https://sukhdevsingh.com

Classification schedules, subject heading lists, cataloguing standards, and bibliographic data sources remain subject to their own licences and terms. This repository does not grant rights to proprietary standards or datasets.
