# Project-driven skill learning validation — 2026-12-07

## Delivered lifecycle

Actual project use → reviewed sanitized observation → instruction-gap triage → one active skill cycle → frozen matched baseline/candidate evaluations → existing reviewed promotion or retention/blocking → dashboard/report refresh → next queued skill.

The implementation reuses skill_lab.py's candidate, paired-result, promotion and rollback ownership. learning.py supplies local usage observations, queue/cycle state, closure and a dynamically revalidated history report; it never runs models/tests or promotes skills itself.

## Evidence and safety behavior

- Observation records are content-addressed, evidence-linked and bound to the used skill digest and current project commit when recorded. A commit identifier does not fingerprint dirty working changes; raw evidence must identify the actual diff/current-source receipt when relevant.
- Synthetic examples, application/environment defects, unknown causes and nonfailed uses do not automatically become instruction-gap improvements. Named review/observer attribution remains self-reported.
- One active cycle is enforced in a trusted single-writer checkout; no interprocess lock or background scheduler is claimed. Historical use evidence needs explicit reviewed applicability before rebasing to a different skill digest.
- Frozen suites, matched conditions, complete observed results, improvement without assertion regressions and existing promotion review still govern updates. A read-only post-promotion comparison path rechecks both original baseline resources and candidate evidence; it does not relax promotion's strict baseline precondition.
- Retained/promoted closure requires intact referenced observations. Blocked closure captures lost/invalid use evidence and releases the active cycle. Missing skills can also close blocked without wedging subsequent work.
- Reports suppress current metrics after artifact/source/suite changes or rollback. NOT_RUN/null values are not converted into benchmark scores or zero measurements. Project-use costs are not pooled as comparable paired benchmarks.
- Raw artifacts and learning observations/cycles are ignored by default; uninstall retains their ignore rules if local data remains. Handbook generation excludes those private paths and rejects links to them rather than publishing raw context.
- Local promotions remain project-scoped and trigger managed-file ownership protection. Sharing a general correction requires a reviewed source/fork change; no global update, manifest bypass, automatic aggregation, Git push or publication occurs.

## Executed validation

| Check | Result |
|---|---|
| Complete Python suite | 226 tests passed in a disposable committed source snapshot, including clean export and standalone helper execution |
| Learning lifecycle | Ten synthetic fixture tests cover ungraded preparation, idempotent recording, classification exclusions, one active cycle, reviewed rebasing, metric/revision validation, missing/changed evidence, blocked recovery, actual matching promotion, stale history and rollback |
| Existing skill lab | 35 tests pass with original evidence/promotion boundaries retained |
| Privacy/distribution | Added installer/uninstall retention, handbook private-path rejection and standalone clean-export queue checks |
| Source/documentation | Static checks pass for 21 skills/7 agents; 64 semantic scenarios are definitions, not model-executed results |
| Fresh source checkout | Handbook/dashboard freshness pass in a separate real Git checkout using core.autocrlf=true |
| Browser | [Desktop/mobile handbook checks pass](evidence/project-learning-handbook-checks.json), with navigation/search/copy/fallback/layout coverage; not a full accessibility audit |
| Context budget | Application template is 1,711 bytes; generated application instructions also pass the 1,800-byte export regression |
| Generated outputs | Dashboard inventory refreshed; handbook regenerated; freshness and Git whitespace checks pass |

An independent read-only review reproduced two lifecycle defects during development: missing observations bypassed acceptance closure, and invalid evidence prevented blocked recovery. Both were fixed and regression-tested; the follow-up review found no further supported defect. The full suite also caught the export instruction budget after adding learning guidance; the template was shortened and the complete suite rerun successfully.

## Qualification limits

The lifecycle tests use explicitly synthetic temporary fixtures, including observed-shaped records needed to exercise acceptance gates. They are not real model/project outcomes. The source project's actual learning queue is empty and no real paired benchmark improvement has been measured. No paid/live Claude evaluation, production service, remote publication or scheduled execution was performed. Historical/private records and grader identities are editable local evidence rather than signed provider attestations. Cross-platform checkout normalization was exercised locally; this iteration was not pushed or run in hosted CI.

See the [human workflow](../docs/project-learning.md) and [runtime procedure](../.claude/framework/project-learning.md) for commands, scope and ownership.
