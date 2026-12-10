# Jira product-owner validation

Base: `main` at `99d93973e68be13de34d4ea35e54e72009e9211a`. Implementation stays in the original Foundry checkout on main; integration and autonomous worktrees were not modified. No commit or push was made.

## Delivered

Claude Code `/jira-product-owner` and Codex `$jira-product-owner` use one shared workflow. Installer and wheel payloads include both entry points, shared instructions, content guidance, the standalone local helper and a fictional five-type draft. Existing configurations and hooks are preserved; no new hook is enabled.

The skill checks personal identity, asks English/German and ticket type/parent, discovers actual Jira metadata, refines professional content, previews a concrete publication scope and verifies created keys. Missing credentials use secure personal client setup, never chat. Provider expiry applies; a skill cannot promise a permanent token. Only an explicit always-language choice is stored per OS user; one-off overrides preserve that default. No actual user preference was set during implementation.

## Executed checks

- `python3 -m unittest discover -s tests`: 273 tests, 272 passed and one skipped (PowerShell unavailable), in a disposable committed source snapshot. Ten new tests cover type-specific content, hierarchy/order, EN/DE rendering, credential-shaped text rejection, preference isolation/reset and CLI smoke behavior.
- `python3 scripts/validate.py`: PASS, 28 Claude skills and seven agents.
- `python3 scripts/check_docs.py`: PASS, links/contracts and 90 semantic scenario fixtures linted. Semantic model scenarios were not executed.
- Codex skill-creator `quick_validate.py .agents/skills/jira-product-owner`: PASS. Native Codex `app-server` `skills/list` discovered the repo-scoped skill; no model turn was run.
- `python3 scripts/validate_native.py`: Claude plugin inventory enumerated the skill. Its malformed-metadata negative control also passes on this CLI, so this is inventory evidence, not proof of semantic skill validity or live invocation.
- `python3 -m pip wheel --no-deps --wheel-dir /tmp/foundry-jira-wheel .` and `python3 scripts/check_package.py --wheel-dir /tmp/foundry-jira-wheel`: PASS. The isolated wheel installs both runtime entry points and runs standalone draft check/render. Existing update, ownership, hooks-off and removal checks also pass.
- Dashboard scan/check, documentation generation/freshness and `git diff --check`: PASS after regeneration.

## Limits and omitted capabilities

No Jira/Atlassian MCP server is configured in this session. The user clarified that this is a general company skill rather than a live site/project request. No API key was requested or stored, no account was connected and no remote issue, epic or subtask was created. Actual metadata discovery, field mappings, company permissions, OAuth/token authentication, live read-back and ambiguous-write recovery remain to be verified against a user's own authorized connector. No external writes or paid model evaluations were run. Independent agent review was unavailable; local code/diff review and deterministic checks were completed.

Local validation covers conventional epic → standard issue → subtask hierarchy only; custom hierarchies require actual remote metadata. Rendering localizes headings/story frames and does not translate supplied prose. Credential-pattern detection is a limited safeguard, not a general secret scanner; keep secrets out of drafts entirely.

Official authentication/tool references and installation instructions are in the [Jira guide](../docs/jira-product-owner.md). The source is reusable, with no company-specific project, credential or internal URL.
