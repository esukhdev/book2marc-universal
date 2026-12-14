# Book2MARC Development Roadmap

The roadmap is sequential at the dependency level. Dates will be assigned after scope and testing capacity are agreed.

## Phase 0: Project foundation

- [x] Create public repository.
- [x] Add architecture and project documentation.
- [x] Add contribution guidance and Python package configuration.

## Phase 1: Source-neutral core, v0.1.0

- [x] Define manifestation-level bibliographic JSON model.
- [x] Define separate copy-level Item schema.
- [x] Define library profile schema.
- [x] Define provenance and verification fields.
- [x] Add JSON Schema validation.
- [x] Add ISBN-10 and ISBN-13 checksum checks.
- [x] Add safe document factories.
- [x] Add automated tests and CI workflow.
- [ ] Extend full Work and Expression entity registries in a later schema revision.

## Phase 2: MARC21 engine

- [ ] Define MARC mapping specification.
- [ ] Implement JSON-to-MARC mapper using pymarc.
- [ ] Implement MARC structural validation.
- [ ] Add .mrc and .mrk exporters.
- [ ] Test round-trip and invalid-record cases.

## Phase 3: Cataloguing services

- [ ] Define classification service interface.
- [ ] Define subject heading service interface.
- [ ] Define Cutter service interface.
- [ ] Implement configurable initial profiles.
- [ ] Record evidence and review status for suggestions.

## Phase 4: Metadata retrieval and ingestion

- [ ] Define provider adapter interface.
- [ ] Evaluate ISBN and bibliographic metadata sources.
- [ ] Record provider, source identifier, retrieval time, and licence.
- [ ] Add image-input workflow with review.
- [ ] Test edition reconciliation.

## Phase 5: API and AI plugin

- [ ] Define versioned core REST API.
- [ ] Implement authentication and authorisation.
- [ ] Define MCP tools and input/output schemas.
- [ ] Implement MCP adapter.
- [ ] Write portable Book2MARC Agent Skill.
- [ ] Package and test plugin distribution.

## Phase 6: Koha integration

- [ ] Define Koha adapter contract.
- [ ] Test against a supported Koha instance.
- [ ] Implement mapping and connection configuration.
- [ ] Add dry-run and preview.
- [ ] Require approval before import.
- [ ] Test failure recovery and duplicate handling.

## Phase 7: Web application and further LMS integrations

- [ ] Build standalone interface.
- [ ] Add institutional deployment profile.
- [ ] Define generic LMS adapter contract.
- [ ] Evaluate and implement additional LMS connectors.

## Release gate

A release requires passing automated tests, documented limitations, versioned schemas, and a reproducible installation. Production LMS import requires separate integration testing and librarian approval.
