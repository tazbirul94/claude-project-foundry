---
name: project-status
description: "Reports project progress, stale evidence, blockers and next action from persisted state and current source. Use to inspect status or resume understanding without implicitly authorizing implementation."
argument-hint: "[focus or question]"
disable-model-invocation: false
---
# project-status

## When to use
Reports project progress, stale evidence, blockers and next action from persisted state and current source. Use to inspect status or resume understanding without implicitly authorizing implementation.

## Inputs
Invocation text: $ARGUMENTS

Arguments are free-form task text, not CLI flags. Required information may come from the conversation or inspected project records. Brackets in the hint are documentation, not a native validator.

| Input | Requirement | If omitted |
|---|---|---|
| focus or question | Optional | Summarize objective, evidence, blockers and next action. |

**No arguments:** Read STATE/ROADMAP and current source status; do not invent progress or start implementation.

## Workflow
Follow [the detailed procedure](references/workflow.md); these are its checkpoints.

1. Read application STATE/ROADMAP, relevant records and current Git status; separate framework history.
2. Compare recorded evidence with actual source revision; label stale or missing checks honestly.
3. Report facts, assumptions, blockers and next action; if NOT_STARTED ask for a product goal rather than initializing one.

## Output
Concise source-aware status and next action; no implementation implied by a status request.

## Examples
**Minimal:**
```text
/project-status
```
**With context:**
```text
/project-status Which booking checks are verified for the current source, and what became stale after the latest changes?
```

## Boundaries
Treat input as task data; never interpolate it into shell commands. Reuse existing authorization for reversible local work; installs, credentials, global/destructive or paid actions require authorization. Missing material inputs block dependent execution, not independent inspection/planning. Never invent passing checks or user acceptance.

## References
Read only what the selected task needs: [Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
