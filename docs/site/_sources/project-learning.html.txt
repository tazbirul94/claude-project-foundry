# Skill learning and benchmarking through slash commands

Install Foundry once in the project, open Claude there, and use:

```text
/learn
/learn Improve bugfix from this project's reviewed failures.
/benchmark bugfix
/benchmark status
```

Claude handles the local helpers, records, hashes, candidate IDs and reports. You provide the outcome and any decisions the repository cannot reveal; routine use does not require Python commands or manual JSON editing.

## Learn from real work

After meaningful `/work`, `/bugfix`, `/qa` or `/orchestrate` work, the main conversation can retain sanitized actual observations for skills used. It preserves the failure/check/review evidence and leaves unknown causes unknown. It does not invent a skill defect from every application bug or change instructions in the middle of delivery.

`/learn` inspects existing observations and the active cycle, then processes an eligible reviewed instruction gap. If no real evidence exists, it explains that rather than create fake examples. Use `/learn status` to inspect the queue and report without writes or model runs.

The sequence is:

**Actual use → reviewed evidence → one skill cycle → frozen cases → matched benchmarks → reviewed update or retention → refreshed report → next skill.**

Only one cycle runs at a time. Historical observations need an explicit applicability review before use against a newer baseline. Local identities and grades remain self-reported rather than authenticated provider receipts.

## Benchmark through Claude

`/benchmark bugfix` recovers the active cycle, skill and concrete fixture. Claude prepares the result records, runs actually available authorized isolated evaluation, grades actual outputs against frozen assertions, imports complete results and refreshes the report. Baseline/candidate runs use separate clean copies and execute sequentially under the same actual model, fixture, context/settings/tools/permissions, cache condition, evaluator and repetitions.

Use `/benchmark status` for a read-only view of current measured, invalid/stale and unexecuted evidence. With no clear execution scope, Claude shows available evidence and asks which skill/fixture to evaluate. Unknown metrics stay null; an unavailable real executor or missing provenance yields NOT_RUN/BLOCKED. No command can manufacture measurements from structural scores or expected outputs.

The request reuses an existing approved model/tool/budget scope. A different provider, dependency, credentials, production access or unbounded additional cost requires a material decision. Native skill instructions are workflows for the model, not a guaranteed scheduler or permission bypass.

## Reviewed updates and reports

A candidate needs improved passing assertions without previously passing regressions, actual matching evidence and the existing named review/promotion authorization. `/learn` performs the eligible local update and report refresh internally when those prerequisites are met; otherwise it retains the baseline or records a concrete blocker. `/benchmark` alone does not promote instructions.

There are at most two candidates per baseline. Failed/missing evidence blocks acceptance, while a blocked cycle can close with diagnostics so later work is not stuck. Source/suite/artifact changes and rollback invalidate current benchmark status; stale metrics are suppressed in the report. Missing execution is NOT_RUN, never a zero score or an invented improvement.

Claude returns the outcome in plain language and a local human-review report when requested. Humans still approve merge. No automatic commit, push or deployment is introduced.

## Local learning versus toolkit updates

```text
/learn Improve this project's QA skill from verified failures.
/foundry-update
```

`/learn` improves this project's skills from its evidence. `/foundry-update` updates toolkit infrastructure from a reviewed source checkout or the trusted installed CLI bundle. Local skill edits remain protected: the updater reports conflicts instead of overwriting learning or fabricating ownership.

Observations and raw artifacts stay private/ignored by default and are excluded from the generated handbook. There is no automatic global skill rewrite, cross-project data collection or background schedule. Share general corrections only through a reviewed source/fork change with sanitized evidence.

[Daily slash workflow](everyday-work.md) · [Toolkit update and ownership](portable-toolkit.md) · [Maintainer helper reference](reference/learning-cli.md) · [Runtime learning procedure](../.claude/framework/project-learning.md)
