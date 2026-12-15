# Book2MARC Implementation Status

Last updated: 2026-12-14

The initial CI attempts exposed a pymarc Leader API mismatch, a stale package-version assertion, an absent-field test assertion, and two Ruff import-order issues. The code and test corrections are committed. A fresh CI run is required to verify the complete branch.

This document distinguishes implemented and tested release functions from planned work.

| Component | Status | Notes |
|---|---|---|
| Public GitHub repository | Complete | Public source repository |
| Python package foundation | Implemented | Installable package, version 0.2.0 |
| Bibliographic, item and profile schemas | Implemented | JSON Schema Draft 2020-12 |
| Document factories and JSON validation | Implemented | Includes ISBN checks and AI metadata review gate |
| MARC21 JSON mapper | Implemented, CI pending | Conservative mapping from supplied canonical JSON fields |
| MARC structural validation | Implemented, CI pending | Leader, tags, control fields, indicators, subfields and 008 length |
| MARC binary export | Implemented, CI pending | pymarc ISO 2709 serialization to .mrc bytes |
| MARC mnemonic export | Implemented, CI pending | MARCEdit-style .mrk text |
| MARC round-trip reader | Implemented, CI pending | Reads generated .mrc bytes with pymarc |
| Automated tests | Implemented, CI pending | Python 3.11, 3.12 and 3.13; tests and Ruff |
| Core REST API | Planned | HTTP API not implemented |
| Classification assignment | Planned | DDC 23 initial profile, no schedule bundled |
| Subject heading assignment | Planned | LCSH initial profile, no authority data bundled |
| Cutter generation | Planned | Cutter-Sanborn Three-Figure Table |
| Metadata retrieval | Planned | Providers and licensing to be evaluated |
| Image analysis workflow | Planned | Human verification required |
| MCP server and Agent Skill | Planned | Tool contracts and portable skill to be specified |
| Koha connector | Planned | REST API; test against supported Koha versions |
| Standalone web application | Planned | Separate interface over shared core |

## Agreed design choices

- Internal representation: JSON.
- MARC binary generation: pymarc.
- Validation: JSON-level and MARC-level.
- Initial bibliographic format: MARC21.
- Initial cataloguing standard: RDA.
- Initial classification: DDC 23.
- Initial subject headings: LCSH.
- Initial Cutter: Cutter-Sanborn Three-Figure Table.
- First LMS integration: Koha.

## MARC21 mapping boundary

The mapper handles supplied identifiers, language, title, responsibility statement, edition, publication, physical description, series, classification and subjects. It maps DDC to 082, LCC to 050, UDC to 080, LCSH to 650 with second indicator 0, and Sears to 650 with second indicator 7 and subfield 2.

The generated 008 contains 40 fill characters because date, place, language and other fixed-field values must not be guessed. Replace it through a reviewed profile or librarian input before production use. The mapper does not generate 952 Koha item data, barcodes, branch codes, local call numbers or authority identifiers.

Structural validation is not full MARC21 bibliographic rule validation and does not certify cataloguing correctness. Librarian review remains required.

## Release limitations

Version 0.2.0 is a development release. It does not provide classification algorithms, Cutter generation, external metadata retrieval, an HTTP API, an MCP server, a web application or Koha import. CI must pass before this release is treated as tested.
