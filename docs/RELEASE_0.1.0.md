# Book2MARC v0.1.0

**Release type:** Initial core development release  
**Date:** 14 December 2026  
**Python:** 3.11, 3.12 and 3.13

## Included

- Source-neutral bibliographic record schema for manifestation-level descriptions.
- Separate Item schema for copy-level holdings data.
- Configurable Library Profile schema.
- Python factories for draft bibliographic records, provisional items, and library profiles.
- JSON Schema Draft 2020-12 validation.
- ISBN-10 and ISBN-13 checksum validation.
- Semantic review gate: a record with AI-generated provenance cannot be approved while that provenance remains unverified.
- Structured validation reports with error codes, messages, and JSON paths.
- Automated test suite and GitHub Actions workflow.

## Verification

GitHub Actions run for the core implementation commit completed successfully:
- Python 3.11: 14 tests passed; Ruff checks passed.
- Python 3.12: 14 tests passed; Ruff checks passed.
- Python 3.13: 14 tests passed; Ruff checks passed.

The workflow is configured to run on pushes to `main`, pull requests, and manual dispatch.

## Install

```bash
git clone https://github.com/esukhdev/book2marc-universal.git
cd book2marc-universal
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

## Not included yet

This release does not provide:
- MARC21 record generation or binary `.mrc` export.
- MARC structural validation.
- DDC, LCSH, or Cutter assignment algorithms.
- External bibliographic metadata lookup.
- Image-based book data extraction.
- Core HTTP REST service.
- MCP server or Agent Skill package.
- Koha import or other LMS integration.
- Standalone web application.

These are planned for subsequent releases and must pass their own tests before being marked implemented.

## Review requirement

The release supports data modelling and validation. It does not replace professional cataloguing judgement. Librarians must verify provisional metadata and approve records before any production LMS import.
