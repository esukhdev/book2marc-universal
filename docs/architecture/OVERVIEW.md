# Book2MARC Architecture Overview

## 1. Architectural objective

Book2MARC shall provide one reusable cataloguing engine for a standalone web application, AI assistant plugins, and LMS-specific connectors.

The core must not depend on ChatGPT, Claude, Gemini, Koha, or any single metadata provider.

## 2. Logical components

### Core domain

- Source-neutral bibliographic metadata model.
- Authority and holdings references.
- Library profile and local configuration.
- Provenance and verification status.
- Classification, subject, Cutter, and cataloguing services.
- MARC mapping and record validation.

### Application services

Application services orchestrate workflows. They enforce permissions, validation, review state, and error handling. They expose stable use cases to interfaces.

### Adapters

- REST API for web and institutional clients.
- MCP server for compatible AI clients.
- Agent Skill for assistant workflow guidance.
- LMS adapters, starting with Koha.
- Import and export adapters.

## 3. Data flow

1. A user supplies an ISBN, bibliographic details, or book images.
2. The ingestion service records the input and its provenance.
3. Metadata providers return candidate records.
4. The reconciliation service compares candidates without treating ISBN as a unique edition key.
5. The cataloguing workflow creates provisional metadata and suggestions.
6. Classification, subject, and Cutter services produce recommendations with evidence and status.
7. The MARC mapper creates a MARC21 representation.
8. JSON and MARC validations run.
9. A librarian reviews and approves the record.
10. An authorised export or LMS adapter handles the approved record.

## 4. Key boundaries

- Metadata retrieval does not imply verification.
- AI-generated suggestions remain provisional until reviewed.
- The cataloguing core does not generate institution-authorised values without configured rules or authorised input.
- The Koha adapter does not own bibliographic or classification logic.
- The MCP server exposes application use cases, not unrestricted internal functions.
- Credentials are supplied through secure deployment configuration and are never committed to Git.

## 5. Planned implementation order

1. Domain model and JSON schemas.
2. Library profiles and provenance.
3. MARC mapping and validation.
4. Classification, subject, and Cutter interfaces.
5. Metadata provider interface and ISBN lookup.
6. Core application API.
7. MCP server and Agent Skill.
8. Koha connector.
9. Web interface and additional LMS adapters.

## 6. Architecture decision records

Significant choices and changes will be recorded in `docs/decisions/`. Each decision should state context, decision, alternatives, consequences, and status.
