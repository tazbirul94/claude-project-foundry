# Team readiness review — 2026-12-06

## Scope and conclusion

Repository-wide inventory and targeted inspection of entry points, runtime policy, implementation/review workflows, installer/export ownership, native settings/hooks, profiles, gates and evidence, CI, tests, governance, evaluation and documentation. Generated handbook copies and historical upstream snapshots were treated as derived/reference material, not separate implementations. This is a local maintenance analysis, not a penetration test or exhaustive line-by-line audit. The supplied workspace has no Git repository metadata, so a commit range and upstream change history could not be established.

The existing framework is substantial. Reuse its lifecycle and add a concrete team contract rather than install another overlapping orchestration system. Team adoption is conditional on service-specific commands, owners, approved AI data policy and hosting controls; none of those can be inferred from this template.

## Findings and changes

| Priority | Observed gap and evidence | Action and disposition |
|---|---|---|
| High | Team mode is explicitly advisory in `.claude/framework/policy.md`; the repo cannot enforce remote merges. CI checks the framework and examples, not an adopter's application | Shared process assigns branch rules/current-head CI/CODEOWNERS to real service admins. External enforcement remains pending per-service setup |
| High | `scripts/review.py` binds checks to local source/config, but JSON and reviewer identity are self-reported; ignored files/review journals are excluded | Preserve limits; add `report` command reusing the same validation, with blocking exits and human decision required. Never claim authenticated AI review or automatic approval |
| Medium | `docs/team-adoption.md` describes a useful pilot but lacks a consolidated standards/ownership/exception contract | Added `docs/team-engineering-process.md` covering practical SOLID, dependency boundaries, validation, security, check ownership, severity and exception rules |
| Medium | Detailed review template and JSON helper exist, but no direct human-readable export of current record and receipt | Added stdout Markdown packet with source, evidence, review status, blockers and gate hashes; PR template requests packet, dispositions and trusted CI |
| Medium | Top-level README presents only a build starter despite a populated nested framework and contains nonexistent `instructions/` paths in follow-up prompts | Linked working framework and team entry points; corrected original module paths |
| Medium | Token guidance correctly reports no measured savings; no team adoption baseline is supplied | Added task budgets, focused context/handover guidance and two-week quality/delivery/cost measurements. Savings remain NOT_MEASURED |

## Preserve existing strengths

- Bounded workflows, relevant-only profile loading, read-only reviewer and two-round review cap.
- Installer ownership, collision/symlink refusal, rollback and source/config freshness checks.
- No automatic external framework installation; explicit gate execution and visible missing coverage.
- Distinct application versus framework state, detailed acceptance/findings matrix, source/version claim audit and failure-path review.
- Standard-library tooling, deterministic CI and clean application export support.

## Adoption sequence and remaining limits

1. Tech lead selects one service and fills the team contract using real application architecture and exact blocking commands.
2. Platform/security owner confirms approved AI account, permitted data/tools and hosting controls. Review hooks and commands as executable content.
3. Pilot one ticket through implementation, independent AI findings, actual checks, packet and human approval; measure comparable work for two weeks.
4. Review evidence before expanding. Assign owners and dates to unavailable checks and medium-risk debt; escalate blockers.

No Claude model session, independent semantic reviewer, organization account setup, remote CI, branch-rule change, production security scan or hosted deployment was performed. No token/productivity improvement has been measured. A generated packet is a review aid, not a signed attestation. This work does not establish application security or production readiness.

## Validation

Results are recorded after local checks below. Tests use isolated disposable Git repositories even though the supplied workspace itself has no Git metadata.

- Framework unit suite: 200 tests passed, including 13 review-helper tests. New coverage checks read-only export, human-decision wording, missing evidence and stale-source blocking.
- Teaching sample: 3 tests passed. Backend HTTP example: 5 tests passed.
- `scripts/validate.py`: PASS (17 skills, 2 agents).
- `scripts/check_docs.py`: PASS (545 links; semantic fixtures linted, not model-executed).
- Skill dashboard check: CURRENT; no behavioral evaluation performed.
- Native inventory probe: exit 0, enumerated 17 skills and 2 agents. Its malformed-metadata negative control also succeeded; this validator does not qualify skill metadata or runtime behavior. Temporary listing warnings are not production qualification.
- Handbook rebuilt after source changes; freshness checked locally. No remote CI or browser visual QA was run for this text/CLI change.

Two initial validation invocations used the wrong working directory and were rerun from the correct directories; the passing results above refer to those corrected runs.
