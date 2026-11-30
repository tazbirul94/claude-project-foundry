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
