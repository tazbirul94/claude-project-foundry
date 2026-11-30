# Architecture
The native main conversation owns implementation. Two read-only agents own planning and independent review; domain expertise is selected profile data, avoiding an agent per stack. Four explicit skills own onboarding, work, status and audit. Deterministic Python owns installation, routing suggestions, diagnostics and gate execution. No external orchestrator is enabled.

```mermaid
flowchart LR
 U[User objective] --> S[Native explicit skill]
 S --> W[One workflow and selected profile]
 W --> M[Main conversation implements]
 M --> R[Independent read-only reviewer]
 M --> G[Reviewed deterministic gates]
 R --> E[Evidence and handoff]
 G --> E
 E --> D[Human release decision]
```

Only `.claude/agents`, `.claude/skills`, CLAUDE.md and optional `.claude/settings.json` are native discovery/config locations. `.claude/framework` files are loaded explicitly by skills/instructions; folders called orchestration/profiles do not imply discovery. Build specifications and downloaded research never become default runtime instructions.

Boundaries and ownership: policy defines evidence/approval behavior; workflows define task steps; profiles define stack concerns; agents define role/tool limits; installer owns bytes; project owners own gate commands and acceptance. Handoffs persist source revision and evidence paths rather than transcripts. Limits on depth/retries/review rounds/time/tokens are advisory; deterministic subprocess timeouts only bound each gate to 1–600 seconds. No custom agent scheduler.

Settings precedence follows native documentation: managed policy, command line, local project settings, shared project settings, user settings. Instruction memory is assembled context, not a security boundary or the same precedence mechanism as settings. More specific instructions can refine broad instructions; contradictory policies require resolution. Native permissions/managed policies remain effective and can constrain this framework. Skill `allowed-tools` grants are deliberately absent. Agents have only Read/Grep/Glob and inherit model; no guaranteed cheaper-model alias. A human can change model selection after verifying availability; no automatic API probing occurs.

Configuration contract: installed config has version, profiles, hooks, limits and empty legacy gates; local config accepts only `gates` array. Each gate has unique nonempty name, nonempty string argv array, optional integer timeout (1–600), optional boolean blocking. Unknown gate keys/types are rejected before any gate runs. Framework metadata schema checks are intentionally limited; native command inventory probing is separate and does not validate Markdown frontmatter on this installed version. Extension points: new native skills/agents, explicit profiles/workflows, reviewed project gates; do not bypass the installer ownership contract.

Trust boundaries: upstream documents/MCP/logs are untrusted data; hook and gate scripts execute with current user privileges; manifest is trusted local restoration metadata, not authenticated. No credentials or upstream executable fetched during installation. Failure modes: missing tool/version mismatch → diagnostic, collisions/modified managed files → refusal, empty gates → blocked, test failure → evidence and bounded retry, stale task revision → revalidation. Migration: uninstall original distribution after exporting modifications, install pinned new revision in isolation, rerun checks, then restore reviewed local configuration. Plugin/marketplace distribution is deferred to avoid duplicate discovery and global state.

Evidence: [official sources](../../reports/evidence/official-fetch.json), [CLI help](../../reports/evidence/claude-help.txt), [ADRs](../adr/0001-native-core.md).
