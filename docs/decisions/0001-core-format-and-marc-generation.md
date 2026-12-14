# ADR 0001: JSON Internal Model and MARC Generation

- Status: Accepted as initial design
- Date: 2026-12-14

## Context

Book2MARC needs an internal representation independent of MARC and external catalogue systems. It also needs reliable generation of MARC binary records.

## Decision

- Use a source-neutral JSON data model internally.
- Use pymarc for MARC21 binary generation.
- Validate the internal representation against versioned JSON Schemas.
- Validate generated MARC records separately for MARC structure and configured cataloguing rules.

## Consequences

- The internal model remains independent of a single exchange format.
- MARC mapping and export become replaceable modules.
- JSON validity does not prove MARC validity, and MARC structural validity does not prove cataloguing correctness.
- Mapping rules and validation profiles need version control and tests.

This decision does not imply that the model, mapper, or validators have been implemented.
