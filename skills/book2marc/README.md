# Book2MARC Agent Skill

The portable Agent Skill will document how an AI assistant should orchestrate Book2MARC tools.

It must:
- Treat retrieved metadata as candidate evidence, not automatic truth.
- Preserve provenance and verification state.
- Ask for librarian review of provisional fields.
- Never infer institutional values without a configured profile.
- Never merge editions based on ISBN alone.
- Use MCP/API tools for deterministic operations rather than inventing results.

The formal SKILL.md will be added after the MCP contracts are specified.
