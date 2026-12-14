# Changelog

All notable changes to Book2MARC are documented here.

## 0.1.0 - 2026-12-14

Initial core development release.

- Added source-neutral bibliographic record, item, and library profile JSON Schemas.
- Added schema-based validation with JSON Schema Draft 2020-12.
- Added ISBN-10 and ISBN-13 checksum checks.
- Added a review gate for AI-generated metadata on records marked approved.
- Added automated tests and GitHub Actions workflow.
- Established the core package validation API.

Limitations: MARC21 generation, classification algorithms, Cutter generation, metadata retrieval, MCP server, web application, and Koha import are not implemented in this release.
