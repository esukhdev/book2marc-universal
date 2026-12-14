# Changelog

All notable changes to Book2MARC are documented here.

## 0.2.0 - 2026-12-14

MARC21 engine development release.

- Added conservative JSON-to-MARC21 mapping using pymarc.
- Added structural MARC validation.
- Added ISO 2709 binary .mrc export and round-trip reader.
- Added MARCEdit-style .mrk export.
- Added tests for mapping, export, round-trip and local item-field boundaries.
- Updated CI to install and test the optional MARC dependency.

The generated 008 uses fill characters until fixed-field data is supplied. This is a development placeholder, not a production-ready fixed field. CI results are pending.

## 0.1.0 - 2026-12-14

Initial core development release.

- Added source-neutral bibliographic record, item and library profile JSON Schemas.
- Added schema-based validation with JSON Schema Draft 2020-12.
- Added ISBN-10 and ISBN-13 checksum checks.
- Added a review gate for AI-generated metadata on records marked approved.
- Added automated tests and GitHub Actions workflow.
- Established the core package validation API.
