> Historical qualification record. For current implementation and remaining limits, see [implementation status](../docs/implementation-status.md) and the [2026-12-09 audit](DOCUMENTATION-IMPLEMENTATION-AUDIT.md). Original results below retain their original scope.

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

## Skill authoring and arguments update — 2026-12-01
Current audit, evidence and qualification limits: [SKILL-AUTHORING-VALIDATION.md](SKILL-AUTHORING-VALIDATION.md). Historical checks below do not qualify the revised skill contracts or live model behavior.

## Focused testing skills update — 2026-12-01
Current inventory, evidence and qualification limits: [TESTING-SKILLS-VALIDATION.md](TESTING-SKILLS-VALIDATION.md). Historical results below do not qualify live application testing or measured load/performance.

## Collaboration update — 2026-12-01
Current scope and evidence: [COLLABORATION-VALIDATION.md](COLLABORATION-VALIDATION.md). Historical results below do not qualify the new skill or live semantic conflict resolution.

## Combined review update — 2026-12-01
Current skill synthesis and limits: [COMBINED-REVIEW-VALIDATION.md](COMBINED-REVIEW-VALIDATION.md). Historical results below do not qualify live model behavior.

## Current bootstrap/review update — 2026-12-01
See [BOOTSTRAP-VALIDATION.md](BOOTSTRAP-VALIDATION.md) and [focused research](../docs/research/bootstrap-and-review.md) for current scope/evidence. Prior sections are historical. Independent final review unavailable; live model/security service/MR integration and savings unverified. No new score or token savings is asserted.

# Current validation — handbook/documentation
Current handbook coverage, visual checks, example checks and qualification limits are in [DOCUMENTATION-VALIDATION.md](DOCUMENTATION-VALIDATION.md). Earlier sections below remain historical. Raw current evidence is recorded in reports/evidence/documentation-checks.json.

# Current validation — design interview and skills 0.4.0
Current skill names, question/data handling and limitations are in [DESIGN-INTERVIEW-VALIDATION.md](DESIGN-INTERVIEW-VALIDATION.md), with raw current evidence in reports/evidence/design-interview-checks.json. Prior sections below preserve historical checks rather than claiming they cover this change.

# Current validation — Claude Project Foundry 0.3.0
Current renamed-project checks and limitations are in [FOUNDRY-VALIDATION.md](FOUNDRY-VALIDATION.md), with raw command evidence under reports/evidence/foundry-checks.json. Sections below preserve previous 0.2.0/0.1.0 results rather than claiming they cover this change.

# Current validation — project template 0.2.0
Primary use is now clone-and-prompt in the actual application repository. Current evidence: reports/evidence/template-checks.json and reports/PROJECT-TEMPLATE-VALIDATION.md. The former 0.1.0 installer-first results below are historical and do not establish native prompt behavior.

## Historical 0.1.0 validation
# Validation status
Raw commands/exits/output: reports/evidence/final-checks.json and evidence/*.txt. Source revision recorded in evidence/revisions.json. Current local checks are determined by those files, not this summary alone.

VERIFIED: isolated CLI installer/merge/idempotency/profile selection/update/rollback/uninstall tests; changed-file/collision/symlink/global-target refusals; sensitive backup ignore handling; local config retention; injected ordinary-write-failure restoration; gate empty/failure/advisory/timeout/missing executable/full prevalidation; explicit route cases; optional hook script inputs; evaluation-record parser checks; static links/metadata/byte budgets; installed Claude temporary plugin inventory (four skills/two agents). Native validator did not reject malformed metadata in the negative control; no native Markdown-schema validation is claimed.

Fixture baseline: expected nonzero check.py because empty-list bug intentionally exists; captured separately and not counted as a framework regression. No model solved the fixture.

UNVERIFIED/NOT_RUN: actual model-driven skills/agents and native hook dispatch, effective inherited user/managed settings, live MCP, external dependency/plugin setup, target stack builds, Linux/Windows execution, paid token/productivity benchmarks and semantic adversarial model tests. Local passing tests establish only covered behaviors. CI configuration exists but hosted execution is unverified. Publication/release withheld; version 0.1.0 is a local candidate.

Final observed suite: **30 tests passed** on macOS ARM64/Python 3.14; static validator PASS; onboarding install/doctor/uninstall exit 0 and no residual files. Implementation revision: `1a63bbb37d1779face9695930d96ea9211f9eb98`. Intentional bug fixture baseline exited 1 as expected. Source staged whitespace check passed excluding preserved raw upstream evidence and original specifications.
