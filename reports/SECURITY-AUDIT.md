# claude-bootstrap update — 2026-12-03
[Qualification and scope](CLAUDE-BOOTSTRAP-SKILL-VALIDATION.md): explicit staged entry skill, progressive mode dispatch, bounded discovery and source-bound findings/pending feedback. Sixteen native skills/two agents; no new hook/permission, global install, third-party execution or model job. Structure checks do not verify defects; live/global/historical/metrics/scheduling gaps are explicit. Prior evidence retains its original scope.

# Automation template update — 2026-12-03
[Qualification](AUTOMATION-TEMPLATE-VALIDATION.md): workspace setup/readiness, shared explicit checks, mode-aware startup, user-selected MIT distribution and reusable runbook. No additional native role/hook, permission grant, global/service/model installation or publication. Readiness/configuration is not application success. Historical evidence below retains its original scope.

# Skill lab follow-up — 2026-12-03
[Qualification and findings](SKILL-LAB-V2-VALIDATION.md): pinned ungraded preparation, explicit workflow stages, paired assertion/metric views and strict result envelopes. 166 regressions passed with local/source/export/browser checks; synthetic fixtures do not establish model behavior. Source observed behavior remains 0/15. No model job, installation or automatic promotion. Historical scope below is preserved.

# Skill lab update — 2026-12-02
[Dashboard qualification](SKILL-LAB-VALIDATION.md): local structure/observed-grade separation, bounded candidate lifecycle and portable offline UI. Actual behavior is NOT_MEASURED (0/15); structural scores are a separately defined heuristic, not a replacement for the framework scorecard. No installs/model calls/credentials/publication or automatic promotion. Final independent semantic review and live/cross-platform/hosted behavior remain unverified. Historical reports below preserve their original scope.

## Styled documentation handbook — 2026-12-02
Current scope/evidence: [DOCUMENTATION-SITE-VALIDATION.md](DOCUMENTATION-SITE-VALIDATION.md). Historical checks below do not qualify the new renderer/UI or live application behavior.

## Clean boilerplate update — 2026-12-02
Current scope/evidence: [BOILERPLATE-VALIDATION.md](BOILERPLATE-VALIDATION.md). Historical source checks below do not qualify the new standalone output or live backend behavior.

## n8n integration and reliability ADRs — 2026-12-02
Current scope/evidence: [N8N-INTEGRATION-VALIDATION.md](N8N-INTEGRATION-VALIDATION.md). Historical checks below do not qualify n8n target behavior or the new skill.

## Collaboration update — 2026-12-01
Current scope and evidence: [COLLABORATION-VALIDATION.md](COLLABORATION-VALIDATION.md). Historical results below do not qualify the new skill or live semantic conflict resolution.

## Current bootstrap/review update — 2026-12-01
See [BOOTSTRAP-VALIDATION.md](BOOTSTRAP-VALIDATION.md) and [focused research](../docs/research/bootstrap-and-review.md) for current scope/evidence. Prior sections are historical. Independent final review unavailable; live model/security service/MR integration and savings unverified. No new score or token savings is asserted.

# Security audit
Scope: scripts/framework.py, runtime policy/agents/hooks, installer tests, config/rollback ownership and integration defaults. Independent reviewer inspected source in two rounds and ran the then-current 20-test suite. Findings and fixes in REVIEW-SUMMARY.md; later deterministic suite includes their regressions.
VERIFIED local: no external installer/model execution; default no MCP/hooks/plugin/permission grants; symlink/collision/global Claude directory refusal; backup ignore entries; all gates prevalidated before execution; path guard malformed-input and protected-path cases; failing/timed-out checks block as configured. Original starter hashes checked separately.
Residual risks: path guard excludes shell and alias/symlink/content bypasses, local manifest is not authenticated/encrypted, installer has no concurrent writer lock or crash-atomic transaction, inherited user/managed settings can widen access, gate executable has user privileges. No end-to-end sandbox or prompt-injection-resistance claim. External vulnerability/advisory audits and live credential scopes remain UNVERIFIED. See docs/security.md for trust boundaries.

Foundry 0.3.0 delta: initializer uses scoped data-only JSON, fixed paths, full preflight and exact pristine-state ownership. Tests cover no writes in preview/refusal, input and output symlinks, and restoration both before and after STATE replacement. Standalone installed helper uses the same local engine. Malformed nested permissions/hooks/MCP map shapes produce diagnostics instead of an AttributeError or unvalidated merge. Configuration validation remains a documented subset, not a complete native settings audit. No global, paid, credential or external installation actions occurred.

0.4.0: read-only design helper validates scoped file paths, option/value and custom-text confirmation bindings, conditional data and schema digest pins. No schema SQL is executed or database connected. Tests cover traversal/symlinks and changed schema content. Confirmation fields remain self-reported rather than authenticated evidence of user interaction; code suitability and runtime question behavior are not certified. No generated validation/auth/test omissions are silently reported as passed verification.

Documentation delta: examples remain outside native activation paths; docs checking invokes only reviewed local read-only inspectors on synthetic records. Generated SVG validation uses a restricted tag/attribute vocabulary and excludes CSS URLs/animation rather than claiming generic SVG safety. The canonical optional path-guard entry is shared with the installer for drift comparison. Private local instruction ignore preservation is regression tested. No external service, model, credential or global configuration was used.
