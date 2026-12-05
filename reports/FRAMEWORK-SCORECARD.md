# Skill lab update — 2026-12-02
[Dashboard qualification](SKILL-LAB-VALIDATION.md): local structure/observed-grade separation, bounded candidate lifecycle and portable offline UI. Actual behavior is NOT_MEASURED (0/15); structural scores are a separately defined heuristic, not a replacement for the framework scorecard. No installs/model calls/credentials/publication or automatic promotion. Final independent semantic review and live/cross-platform/hosted behavior remain unverified. Historical reports below preserve their original scope.

## Current bootstrap/review update — 2026-12-01
See [BOOTSTRAP-VALIDATION.md](BOOTSTRAP-VALIDATION.md) and [focused research](../docs/research/bootstrap-and-review.md) for current scope/evidence. Prior sections are historical. Independent final review unavailable; live model/security service/MR integration and savings unverified. No new score or token savings is asserted.

# Framework scorecard
Criteria defined before scoring; no aggregate until semantic/live coverage is available. Previous value: NOT_MEASURED. Current measured local checks are reported in VALIDATION-STATUS.md; no invented numeric quality score.

| Dimension | Weight | Criterion | Current |
|---|---:|---|---|
| Correctness | 20% | local suite + native live invocation acceptance | local suite measured; live not measured |
| Hallucination prevention | 15% | adversarial observed semantic outcomes | not measured |
| Token efficiency | 15% | accepted-task cost under matched conditions | not measured |
| Architecture | 10% | boundaries/ADRs and independent source review | inspected, not numerically scored |
| Security | 10% | negative tests + effective policy/live controls | local tests; live not measured |
| Agents/skills | 10% | documented/static metadata + native inventory and actual invocation | metadata checked; invocation not measured |
| Testing | 10% | meaningful installer/gate/hook regressions | executed local suite; no coverage percentage claimed |
| Developer experience | 5% | real onboarding and rollback task study | scripted onboarding/rollback only |
| Documentation | 5% | local links/commands and actual user trial | static links checked; user trial not measured |

Critical findings block release regardless of aggregate. Missing metrics are not zero or perfect. No production-readiness score assigned.
