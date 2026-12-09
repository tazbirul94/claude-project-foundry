---
name: autonomous-project
description: "Carries project setup or feature delivery through inspected planning, small slices, checks, review, bounded fixes and handoff. Use plan, setup, implement or resume with durable source-aware checkpoints."
argument-hint: "<plan | setup | implement | resume> [task, criteria or run id]"
disable-model-invocation: false
---
# autonomous-project

## When to use
Carries project setup or feature delivery through inspected planning, small slices, checks, review, bounded fixes and handoff. Use plan, setup, implement or resume with durable source-aware checkpoints.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| mode | Optional | Use read-only plan until an active setup/implementation/resume request is clear. |
| task and acceptance | Required before implementation | Recover actual requirements/contracts; ask only about consequential gaps. |
| run id | Required before resume | Recover the current checkpoint path/id or ask which run to resume. |

**No arguments:** Inspect current context and produce a read-only plan; do not infer authority to implement from dirty files.

## Workflow
Follow the [shared autonomous procedure](../../framework/portable-workflows/autonomous-project.md) directly; use the [capability inventory](../../framework/capability-inventory.json) selectively.

1. Inspect target, criteria, actual commands and available runtime capabilities.
2. Carry the selected mode through real setup or small code slices, targeted/full checks and corroborated review; the helper records checkpoints, not AI execution.
3. Bound repairs to two and return an actual handoff/resume command with remaining blockers.

## Output
Plan or prepared/delivered outcome, source-aware run state, actual checks/findings, blockers and exact resume command.

## Examples
**Minimal:**
```text
/autonomous-project plan
```
**With context:**
```text
/autonomous-project implement Add integer addition. Acceptance: add(2, 3) returns 5; preserve existing behavior. Use run id addition.
```

## Boundaries
Plan writes nothing. Preserve local changes and runtime-specific settings. No implicit destructive changes, secret access, hook activation, external writes, installs or paid model executor. Check tool availability; do not fabricate setup, checks, review or acceptance.

## References
[Detailed procedure](references/workflow.md) · [Shared procedure](../../framework/portable-workflows/autonomous-project.md).
