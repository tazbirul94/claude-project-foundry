> Historical qualification record. For current implementation and remaining limits, see [implementation status](../docs/implementation-status.md) and the [2026-12-09 audit](DOCUMENTATION-IMPLEMENTATION-AUDIT.md). Original results below retain their original scope.

# Automation template update — 2026-12-03
[Qualification](AUTOMATION-TEMPLATE-VALIDATION.md): workspace setup/readiness, shared explicit checks, mode-aware startup, user-selected MIT distribution and reusable runbook. No additional native role/hook, permission grant, global/service/model installation or publication. Readiness/configuration is not application success. Historical evidence below retains its original scope.

# Skill lab update — 2026-12-02
[Dashboard qualification](SKILL-LAB-VALIDATION.md): local structure/observed-grade separation, bounded candidate lifecycle and portable offline UI. Actual behavior is NOT_MEASURED (0/15); structural scores are a separately defined heuristic, not a replacement for the framework scorecard. No installs/model calls/credentials/publication or automatic promotion. Final independent semantic review and live/cross-platform/hosted behavior remain unverified. Historical reports below preserve their original scope.

## Styled documentation handbook — 2026-12-02
Current scope/evidence: [DOCUMENTATION-SITE-VALIDATION.md](DOCUMENTATION-SITE-VALIDATION.md). Historical checks below do not qualify the new renderer/UI or live application behavior.

## Clean boilerplate update — 2026-12-02
Current scope/evidence: [BOILERPLATE-VALIDATION.md](BOILERPLATE-VALIDATION.md). Historical source checks below do not qualify the new standalone output or live backend behavior.

## n8n integration and reliability ADRs — 2026-12-02
Current scope/evidence: [N8N-INTEGRATION-VALIDATION.md](N8N-INTEGRATION-VALIDATION.md). Historical checks below do not qualify n8n target behavior or the new skill.

## Skill authoring and arguments update — 2026-12-01
Current audit, evidence and qualification limits: [SKILL-AUTHORING-VALIDATION.md](SKILL-AUTHORING-VALIDATION.md). Historical checks below do not qualify the revised skill contracts or live model behavior.

## Focused testing skills update — 2026-12-01
Current inventory, evidence and qualification limits: [TESTING-SKILLS-VALIDATION.md](TESTING-SKILLS-VALIDATION.md). Historical results below do not qualify live application testing or measured load/performance.

## Collaboration update — 2026-12-01
Current scope and evidence: [COLLABORATION-VALIDATION.md](COLLABORATION-VALIDATION.md). Historical results below do not qualify the new skill or live semantic conflict resolution.

## Current bootstrap/review update — 2026-12-01
See [BOOTSTRAP-VALIDATION.md](BOOTSTRAP-VALIDATION.md) and [focused research](../docs/research/bootstrap-and-review.md) for current scope/evidence. Prior sections are historical. Independent final review unavailable; live model/security service/MR integration and savings unverified. No new score or token savings is asserted.

# Compatibility matrix
Date: 2026-11-30. Source pins: evidence/upstream-lock.json; official documents: evidence/official-fetch.json.

| Surface | Evidence | Status and limit |
|---|---|---|
| macOS ARM64, Python 3.14 | evidence/platform.txt, tests | VERIFIED local execution |
| Python >=3.10 syntax intention | standard library source | UNVERIFIED on other Python versions |
| Claude 2.1.332 | evidence/claude-version.txt and native validator | VERIFIED CLI and temporary plugin inventory; Markdown schema NOT validated by native command |
| Native project skill paths/frontmatter | official-skills.md; native validation | VERIFIED documented/static subset + native inventory; live invocation UNVERIFIED |
| Native agent paths/tools/model inherit | official-sub-agents.md; native validation | VERIFIED documented/static subset + native inventory; model invocation UNVERIFIED |
| Optional PreToolUse hook shape | official-hooks.md; unit hook inputs | VERIFIED source contract and script tests; live dispatch UNVERIFIED |
| CLAUDE_PROJECT_DIR and exit 2 | official-hooks.md | VERIFIED documented contract, not end-to-end hook dispatch |
| Settings merge | unit isolated repositories | VERIFIED tested keys; not every native settings field |
| Agent teams | official-agent-teams.md | experimental/default-off; not enabled/tested |
| Plugins/marketplace | official docs and CLI help | evaluated; distribution deferred |
| MCP/RTK/Caveman | pinned source inspection | default-off; no installation, connectivity or compatibility claim |
| Linux/Windows | CI file only | UNVERIFIED; not qualified |
| .NET/Angular and Go/Vue, optional stacks | profile guidance | no stack builds or API examples qualified |

Template 0.2.0 delta: canonical root .claude contains six skills and two agents; five skills are model-invocation eligible and framework audit is explicit. Root helper and template doctor are locally tested; docs/project config selects profiles. Static metadata/native inventory do not prove actual model selection. See PROJECT-TEMPLATE-VALIDATION.md for current evidence; earlier four-skill counts are historical.

Foundry 0.3.0 delta: project renamed locally while Git history and /eng-* names remain stable. New standard-library initializer/checker is tested in template and optional installed layouts on the same macOS/Python platform. Document structure is distinct from semantic/app acceptance. No native schemas/tool grants are added; live model and cross-platform qualification remain open.

0.4.0 delta: eight skill identities, unchanged agent names, explicit questionnaire data and standalone local helper; new backend-only profiles are unexecuted stack guidance. Native inventory and actual question UI are separate qualification layers. See DESIGN-INTERVIEW-VALIDATION.md for current checks.
