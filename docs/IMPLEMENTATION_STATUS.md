# Book2MARC Implementation Status

Last updated: 2026-12-14

This document distinguishes implemented and tested release functions from planned work.

| Component | Status | Notes |
|---|---|---|
| Public GitHub repository | Complete | Public source repository |
| Python package foundation | Implemented | Installable package, version 0.1.0 |
| Bibliographic JSON Schema | Implemented | Draft 2020-12, manifestation-level record |
| Item JSON Schema | Implemented | Copy-level data kept separate |
| Library profile schema | Implemented | Standards and local rules configurable |
| Document factories | Implemented | Creates draft records, provisional items and profiles |
| JSON Schema validation | Implemented | Bibliographic record, item and profile |
| ISBN checksum checks | Implemented | ISBN-10 and ISBN-13 |
| AI metadata review gate | Implemented | Approved records reject unverified AI provenance |
| Automated tests | Passed | 14 tests and Ruff checks passed on Python 3.11, 3.12 and 3.13 (core implementation commit) |
| Core REST API | Planned | Python validation/factory API exists; HTTP API not implemented |
| MARC21 generation | Planned | pymarc selected; not implemented |
| MARC structural validation | Planned | Not implemented |
| Classification | Planned | DDC 23 initial profile |
| Subject heading assignment | Planned | LCSH initial profile |
| Cutter generation | Planned | Cutter-Sanborn Three-Figure Table |
| Metadata retrieval | Planned | Providers and licensing to be evaluated |
| Image analysis workflow | Planned | Human verification required |
| MCP server | Planned | Tool contracts to be specified |
| Agent Skill | Planned | Portable skill instructions to be written |
| Koha connector | Planned | REST API; test against supported Koha versions |
| Standalone web application | Planned | Separate interface over shared core |

## Agreed initial design choices

- Internal representation: JSON.
- MARC binary generation: pymarc.
- Validation: JSON-level and MARC-level.
- Initial bibliographic format: MARC21.
- Initial cataloguing standard: RDA.
- Initial classification: DDC 23.
- Initial subject headings: LCSH.
- Initial Cutter: Cutter-Sanborn Three-Figure Table.
- First LMS integration: Koha.

## Release limitations

Version 0.1.0 is a core data-model and validation release. It is not yet an end-to-end book cataloguing application. It does not generate MARC records, assign classification numbers, retrieve external metadata, run an MCP server, or import into Koha.

No DDC, LCSH, or Cutter data is bundled. Schema validation does not certify cataloguing correctness. Librarian review remains required.

## Definition of done

A feature is marked implemented only after its code, tests, documentation, and integration checks pass. LMS imports additionally require a test instance and explicit librarian approval.
