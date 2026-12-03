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

# Review summary
ID: CEF-2026-11-30-01. Two bounded independent source review rounds. Source revision: implementation snapshot recorded in evidence/revisions.json; initial source inventory in evidence/starter-sha256.json. Inspected: scripts/framework.py, tests/test_framework.py, runtime policy, agents and path hook. Evidence: independent reviewer reported source traces and isolated reproductions; reviewer independently ran then-current 20 tests (pass). Final local suite revalidates subsequent fixes. Native docs/CLI snapshots ground schema decisions.

| Finding | Severity | Evidence | Recommendation/fix | Revalidation/status |
|---|---|---|---|---|
| F01 gate config conflicts with ownership | high | editing generated config blocked rollback | separate ignored user gate file | local_configuration_survives; resolved |
| F02 global Claude directory accepted | high | fake HOME/.claude passed target guard | reject global Claude descendants | global_refused; resolved |
| F03 update removes selections | medium | omitted update flags reset profile/hook | preserve omitted selections | update_preserves_selections; resolved |
| F04 sensitive original settings in manifest | medium | backup serializes original bytes | ignore manifest; document sensitive local backup | backup_ignored_by_git; resolved mitigation; encryption absent |
| F05 partial gate schema validation | medium | bad second gate could follow execution | strict full-batch validation | gate_prevalidation_executes_nothing; resolved |
| F06 retained config loses ignore on uninstall | medium | second reviewer reproduction | retain ignore entries for surviving state | local_configuration_survives; resolved after deterministic revalidation |
| F07 doctor invalid JSON object type crashes | low | settings=[] AttributeError | reject non-object JSON clearly | doctor_wrong_json_type; resolved after deterministic revalidation |

No third independent review round claimed. No accepted-risk authorization invented; residual risks are documented limitations/open backlog, not approved waivers. Phase review evidence: architecture ADRs, native validation, source tests, reports and revision history. Current local implementation checks pass per evidence/final-checks.json; native live qualification remains open. Next action: approved live invocation and real target-stack qualification. No public release.

Separate new-component review (one pass): evaluator, native inventory probe, README and validation report. Reviewer reproduced null provenance and fractional count acceptance (F08 low); fixed nonempty identifier/digest checks and integer count metrics, revalidated with parser regressions. Reviewer flagged ambiguous native-validation wording (F09 medium); report now explicitly says inventory only and records malformed frontmatter negative-control exit 0. No extra installer review round performed.

## Project-template review — 2026-11-30
Separate bounded two-pass review of distribution change, canonical root assets, new product skills, template diagnostics, docs and installer compatibility. Independent reviewer ran the then-current 30 and final 34 tests, static checks (six skills/two agents) and template doctor. Findings: missing template ignore entries, eng-start model invocation disabled, incomplete template diagnostics, stale validator assumptions, framework/product ADR confusion, design-only gate wording, and init workflow still installing framework. All fixed; final init workflow fix revalidated by inspection/static checks without claiming another independent review round. Native model selection/invocation remains unverified. Evidence: template-checks.json, PROJECT-TEMPLATE-VALIDATION.md.

## Claude Project Foundry 0.3.0 review — 2026-11-30
Two bounded independent review passes covered scripts/project.py, initializer/checker wrappers, installer payload integration, settings diagnostics, schemas/examples, skills and regression tests. First pass independently ran 46 tests; it found schema/example drift and requested output-symlink and post-state-replacement failure tests. Fixed the schema/skill integration, preserved additional project metadata in the checker, and added those regressions. Final reviewer independently ran 50 tests and template doctor, found no remaining material reviewed code/instruction defects, and flagged a then-pending report link. Report now exists; final static validation passed. No third review round claimed. See FOUNDRY-VALIDATION.md and evidence/foundry-checks.json.

## Skill naming and design interview — 2026-12-01
Two bounded independent review passes covered new skill identities, questionnaire/helper, structural confirmation/schema behavior and regression tests. First reviewer independently ran 69 tests; found bare-id confirmations stale after option changes and no-persistence suppressing request models. Those were fixed with option-bound confirmations, separate model source and artifact pins. Final reviewer independently ran 73 tests/static checks/doctor, then identified custom free-text changes bypassing reconfirmation. Added confirmed_details exact-text bindings and two regressions; deterministic final suite now passes 75 tests. No third independent review round is claimed. Native question interaction and actual generated stacks remain unverified.

## Handbook/documentation — 2026-12-01
Scope: source-linked eight-skill/two-agent manuals, visual structure map, native/config/helper/workflow/profile guides, examples and offline documentation checker. Initial independent source/visual review reported responsibility/eligibility/ownership alignment and a readable uncropped PNG, then found (D01) SVG CSS URL/animation not covered by the original blacklist and (D02) inactive native JSON not parsed/compared despite the reading claim. Reviewer turn subsequently failed on usage limit; a completed final independent re-review or independent full-suite result is not claimed.
D01 fixed with a generated tag/attribute vocabulary and explicit URL/animation exclusion, with negative regressions. D02 fixed by parsing three native JSON examples and comparing the path-guard entry to the shared actual installer function; invalid JSON/drift regressions added. Exact source behavior of the hook is unchanged. Local checks and skipped live/hosted behavior are recorded in DOCUMENTATION-VALIDATION.md and raw evidence. The user's documentation commit 81f2165 is preserved.
