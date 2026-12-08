# Learning helper reference for maintainers

Use [/learn and /benchmark](../project-learning.md) for ordinary work. The commands below document internal helpers for maintainers and automation; users do not need to type them.

Skills can improve from real project work without treating every failure as an instruction defect. The lifecycle is:

**Use → capture evidence → review the cause → queue one skill → freeze tests → benchmark baseline/candidate → review/update or retain → refresh reports → next skill.**

The existing skill lab owns comparison, promotion and rollback. The learning helper connects project observations to that lab and permits one active cycle at a time. Neither helper invokes a model automatically or claims that project use alone is a benchmark.

A copyable maintenance prompt is also available with `python3 scripts/foundry.py prompt learn`. It does not start models or apply changes by itself.

## Daily use: short requests stay short

Use `/work` or `/orchestrate` normally. At meaningful task closure, the workflow can capture reviewed, sanitized evidence for the skills actually used. An author/observer classifies the outcome, leaving uncertain causes unknown. Do not create a large documentation pack for a tiny change or upload raw conversations.

For maintenance, ask:

```text
/framework-audit improvement: process the project's reviewed skill-use queue one skill at a time. Benchmark the baseline and candidate under matched conditions, retain failures, apply only reviewed eligible updates within existing authorization, and refresh the report after each cycle.
```

This is synchronous work in the existing session, not a scheduled background job. Extra model execution requires an existing approved model/tool/budget scope. Without it, prepare the candidate/evaluation plan and close blocked with NOT_RUN rather than manufacture a measured result.

## Record a real project observation

From the application checkout:

```sh
python3 .claude/framework/learning.py prepare --skill bugfix
```

Save the printed JSON under `docs/project/skill-lab/artifacts/`, then fill it from inspected evidence. The template is intentionally ungraded and cannot be recorded until complete. Do not substitute example data for actual use.

| Field | Meaning |
|---|---|
| kind | observed for an actual project use; synthetic for fixtures, which never enter the improvement queue |
| skill / skill_sha256 | Actual used skill and full directory digest supplied by prepare |
| project_revision | Current Git commit or UNVERSIONED; dirty working changes require a precise diff/receipt reference in the raw evidence |
| outcome | passed, failed, blocked or unverified; passed cannot hide failed/unrun checks |
| category | instruction_gap only after technical review; otherwise application_defect, environment or unknown |
| summary / reviewer | Finding-backed explanation and actual observer/reviewer attribution; not authenticated identity |
| evidence | Reviewed local artifact paths plus exact SHA-256, under the lab artifacts directory |
| checks | Actual argv, PASS/FAIL/NOT_RUN and consistent exit code; these entries do not execute commands |
| metrics | Actual tokens, latency_seconds, cost_usd or null; no estimates or missing-as-zero |

Use a new evidence path per real attempt. Reimporting the same record is idempotent rather than inflating usage counts.

```sh
python3 .claude/framework/learning.py record --file docs/project/skill-lab/artifacts/use.json
python3 .claude/framework/learning.py record --file docs/project/skill-lab/artifacts/use.json --apply
python3 .claude/framework/learning.py queue
```

Only valid observed **failed instruction_gap** records become candidates for improvement. Failure can include a demonstrated missed quality or resource-budget criterion even when application tests pass; the agreed threshold and actual measurements must be in the reviewed evidence. Application bugs, environment failures, unknown causes and synthetic fixtures remain diagnostics, not automatically blamed on the skill. Usage outcomes and costs are observations; they are not paired benchmark scores.

## Begin one cycle

First define/freeze concrete `evals/evals.json` cases using the [existing lab contract](../skill-dashboard.md#define-and-run-an-evaluation). A missing suite blocks cycle creation. Add the demonstrated failure plus representative normal, missing-input/adversarial and holdout cases. Generic seed cases alone do not measure useful behavior.

```sh
python3 .claude/framework/learning.py begin --skill bugfix --reviewer "Actual reviewer" --reason "Reviewed failure and frozen regression coverage"
python3 .claude/framework/learning.py begin --skill bugfix --reviewer "Actual reviewer" --reason "Reviewed failure and frozen regression coverage" --apply
```

The output supplies the cycle id and baseline/suite digests. If adding tests or other changes made the usage observation older than the current skill digest, inspect applicability and add `--allow-stale`. That records a reviewed rebase, not permission to reuse old benchmark results. Another cycle cannot start until this one closes. Run one maintenance writer; the journal is not a process lock.

## Benchmark and update sequentially

Use the existing commands, replacing IDs with actual output:

```sh
python3 .claude/framework/skill_lab.py propose --skill bugfix --file docs/project/skill-lab/artifacts/bugfix-candidate.md --reason "Correction grounded in the reviewed failure"
python3 .claude/framework/skill_lab.py prepare-eval --skill bugfix --repetitions 3
python3 .claude/framework/skill_lab.py prepare-eval --skill bugfix --candidate CANDIDATE_ID --repetitions 3
```

Run the baseline in a clean disposable copy, then the candidate in a separate clean copy, one arm/run at a time. Use the same frozen task/fixture, model, settings/context/tool/permission digest, cache condition, evaluator and repetitions. For repeated runs, record actual ordering and warm-up/cache effects; use counterbalanced order when feasible. No benchmark process is launched by preparing a template.

Fill grades and hashes only from actual reviewed run artifacts. Import both complete result envelopes, compare, then inspect the diff and evidence:

```sh
python3 .claude/framework/skill_lab.py import-eval --record docs/project/skill-lab/artifacts/baseline-result.json
python3 .claude/framework/skill_lab.py import-eval --record docs/project/skill-lab/artifacts/candidate-result.json
python3 .claude/framework/skill_lab.py compare --candidate CANDIDATE_ID --baseline-eval BASELINE_EVAL_ID --candidate-eval CANDIDATE_EVAL_ID
```

An increased assertion pass count with no previously passing assertion regression is required; ties fail closed. The lab rejects synthetic/partial/stale results and mismatched conditions. Missing token/time data stays null; lower tokens alone cannot justify promotion. At most two candidate proposals are allowed per baseline.

When the update and actual named review are authorized, preview then apply existing lab promotion. The cycle manager does not promote anything itself:

```sh
python3 .claude/framework/skill_lab.py promote --candidate CANDIDATE_ID --baseline-eval BASELINE_EVAL_ID --candidate-eval CANDIDATE_EVAL_ID --reviewer "Actual reviewer"
python3 .claude/framework/skill_lab.py promote --candidate CANDIDATE_ID --baseline-eval BASELINE_EVAL_ID --candidate-eval CANDIDATE_EVAL_ID --reviewer "Actual reviewer" --apply
```

## Close, refresh and report before the next skill

```sh
python3 .claude/framework/learning.py close --id CYCLE_ID --decision promoted --reviewer "Actual reviewer" --reason "Reviewed matched benchmark improvement without regressions" --candidate CANDIDATE_ID --baseline-eval BASELINE_EVAL_ID --candidate-eval CANDIDATE_EVAL_ID --apply
python3 .claude/framework/learning.py refresh
python3 .claude/framework/learning.py report
python3 .claude/framework/learning.py queue
```

Close previews without --apply. A promoted closure requires the matching actual promotion and revalidates the observed comparison, not merely a supplied approval string.

Use retained for an unchanged baseline, supplying the pair if evaluated. Use blocked when execution is unavailable, evidence is lost or prerequisites cannot be met. Without an executed pair the result is NOT_RUN. Blocked closure records evidence problems and releases the cycle so the queue does not wedge; retained/promoted outcomes require intact use evidence. Closed observations are consumed rather than immediately requeued. New actual evidence can begin a subsequent cycle.

The report shows sequential cycle decisions and revalidated paired scores/token/time deltas. If source, suite or raw benchmark evidence changed, the row becomes INVALID_OR_STALE and current metrics are suppressed. No actual observations/evaluations means no measured improvement is reported. The report is an editable local journal, not a signed attestation.

## Privacy, source freshness and distribution

Raw artifacts and `docs/project/skill-lab/learning/` are ignored by default in source/export/managed installs. Removal retains their ignore rules when local data remains. The handbook generator also rejects links to these private directories and excludes their contents, even if a public page accidentally references them. Do not force-add logs, private prompts, credentials or customer data. Share only explicitly reviewed sanitized results; there is no automatic cross-project collection or global learning store.

Capture private observations at meaningful delivery closure. Updating a tracked dashboard, suite or skill is a subsequent maintenance change: finalize it before taking final source-bound evidence and rerun relevant checks. Do not alter instructions midway through a task and reuse an earlier receipt as current.

A local promotion changes only that project's SKILL.md. Managed installations will detect the customization and refuse overwrite. For general improvements, review a change in the shared Foundry source/fork, qualify it and distribute through ordinary update PRs. Never rewrite the installer manifest to bypass ownership. Separate projects retain separate observations and baselines; incomparable project outcomes are not pooled as a single benchmark.

See the [runtime learning procedure](../../.claude/framework/project-learning.md), [candidate lifecycle](../../.claude/framework/skill-improvement.md), [evaluation protocol](../../evaluation/README.md) and [ownership guide](../installation.md).
