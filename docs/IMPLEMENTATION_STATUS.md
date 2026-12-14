# Book2MARC Implementation Status

Last updated: 2026-12-14

This document distinguishes agreed design choices from implemented and tested features.

| Component | Status | Notes |
|---|---|---|
| Public GitHub repository | Complete | Repository created at esukhdev/book2marc-universal |
| Project documentation | Initial draft | Subject to review |
| Architecture overview | Initial draft | See architecture/OVERVIEW.md |
| Core metadata model | Planned | JSON representation selected |
| JSON schema validation | Planned | Not implemented |
| MARC21 generation | Planned | pymarc selected for binary generation |
| MARC validation | Planned | JSON-level and MARC-level checks required |
| Classification module | Planned | DDC 23 initial profile |
| Subject heading module | Planned | LCSH initial profile |
| Cutter module | Planned | Cutter-Sanborn Three-Figure Table initial profile |
| ISBN metadata retrieval | Planned | Sources and licensing need evaluation |
| Image analysis workflow | Planned | Human verification required |
| MCP server | Planned | Tool contracts to be specified |
| Agent Skill | Planned | Portable skill instructions to be written |
| Koha connector | Planned | REST API; test against supported Koha versions |
| Other LMS connectors | Planned | Adapter interface to be specified |
| Web application | Planned | Standalone deployment |
| Automated tests and CI | Planned | No production readiness claim |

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

## Important limitations

- No cataloguing operation is implemented by this initial repository scaffold.
- No external metadata source has yet been selected or verified.
- No DDC, LCSH, or Cutter data has been bundled.
- No MCP endpoint is deployed.
- No Koha connection or import has been tested.
- No binary MARC file generation has been tested.
- No production import should be attempted.

## Definition of done

A feature is marked implemented only after its code, tests, documentation, and integration checks pass. LMS imports additionally require a test instance and explicit librarian approval.
