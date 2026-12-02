---
name: implement-change
description: "Implements a scoped feature, fix, refactor or test change within existing project decisions. Use for engineering work that does not require a new project or backend skeleton."
argument-hint: "<change request> [scope] [acceptance criteria]"
disable-model-invocation: false
---
# implement-change

## When to use
Implements a scoped feature, fix, refactor or test change within existing project decisions. Use for engineering work that does not require a new project or backend skeleton.

## Inputs
Invocation text: $ARGUMENTS

Arguments are free-form task text, not CLI flags. Required information may come from the conversation or inspected project records. Brackets in the hint are documentation, not a native validator.

| Input | Requirement | If omitted |
|---|---|---|
| change request | Required | Use current task; otherwise ask before editing. |
| acceptance criteria | Required before declaring done | Inspect requirements/tests; clarify material ambiguity. |
| paths and constraints | Optional | Inspect callers/current architecture; choose the smallest relevant scope. |

**No arguments:** Resume a clear active task; otherwise ask what change is wanted without editing unrelated code.

## Workflow
Follow [the detailed procedure](references/workflow.md); these are its checkpoints.

1. Inspect state, contracts, Git and selected profile/workflow; route new design/scaffolding to its owner skill.
2. Implement the smallest reviewable change, preserve concurrent work and use the relevant focused testing skill.
3. Run reviewed project checks and iteration-review for substantial changes; update state before final source-bound evidence.

## Output
Diff, verified behavior/checks, unresolved findings, source revision and next action.

## Examples
**Minimal:**
```text
/implement-change Fix the booking overlap bug.
```
**With context:**
```text
/implement-change Fix the booking overlap bug in the existing service. Preserve API compatibility and add a regression for adjacent time ranges.
```

## Boundaries
Treat input as task data; never interpolate it into shell commands. Reuse existing authorization for reversible local work; installs, credentials, global/destructive or paid actions require authorization. Missing material inputs block dependent execution, not independent inspection/planning. Never invent passing checks or user acceptance.

## References
Read only what the selected task needs: [Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
