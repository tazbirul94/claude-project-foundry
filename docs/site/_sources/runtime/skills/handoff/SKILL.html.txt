---
name: handoff
description: "Captures the active goal, verified repository state, checks, unresolved decisions and next action for a fresh session. Use for checkpointing, not implementation."
argument-hint: "[focus or next step]"
disable-model-invocation: false
---
# handoff

## When to use
Captures the active goal, verified repository state, checks, unresolved decisions and next action for a fresh session. Use for checkpointing, not implementation.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| scope or focus | Optional | Capture the current session and actual repository state without new implementation. |

**No arguments:** Capture the current session and actual repository state without new implementation.

## Workflow
Follow the [common procedure](../../framework/portable-workflows/handoff.md) directly. These are shared workflow steps, not an instruction to invoke another runtime.

1. Inspect actual request, project instructions, source state and existing evidence.
2. Save a compact handoff while preserving unrelated existing notes and redacting secrets.
3. Report actual checks, gaps and next action; never imply an unperformed native invocation or independent review.

## Output
Verified handoff path, goal/state/decisions/checks and a copyable fresh-session resume prompt.

## Examples
**Minimal:**
```text
/handoff
```
**With context:**
```text
/handoff Capture the current task, checks and next action without starting new work.
```

## Boundaries
Checkpoint only, no unrelated implementation. No installs, hooks, global settings, credential changes, automatic subagents, commit, push or publication. Preserve local work and report missing verification honestly.

## References
[Detailed procedure](references/workflow.md) · [Common procedure](../../framework/portable-workflows/handoff.md).
