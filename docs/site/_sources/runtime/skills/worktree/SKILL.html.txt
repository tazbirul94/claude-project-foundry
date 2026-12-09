---
name: worktree
description: "Creates or selects a linked Git worktree and binds the session to its path. Use to isolate feature, bugfix or modernization work across separate branches and sessions."
argument-hint: "[task | list | ready | enter branch/path] [base or existing branch]"
disable-model-invocation: false
---
# worktree

## When to use
Creates or selects a linked Git worktree and binds the session to its path. Use to isolate feature, bugfix or modernization work across separate branches and sessions.

## Inputs
Invocation text: $ARGUMENTS

Arguments are free-form task text, not CLI flags. Required information may come from the conversation or inspected project records. Brackets in the hint are documentation, not a native validator.

| Input | Requirement | If omitted |
|---|---|---|
| task or mode | Required before creation | Recover the active task; otherwise list worktrees and ask which task to isolate. |
| branch, base and path | Optional | Follow repository naming, use committed HEAD and an unused sibling path; honor explicit existing-branch requests. |
| session ownership | Required before reuse | Confirm the selected checkout is not owned by another active session; do not silently attach. |

**No arguments:** Inspect current branch and worktrees. Create for a clear active task; otherwise remain read-only and ask the intended task.

## Workflow
Follow [the detailed procedure](references/workflow.md); these are its checkpoints.

1. Inventory source and registered worktrees; preserve dirty work and distinguish new-branch creation from existing-branch reuse.
2. Preview the helper plan, then apply authorized creation without forcing a busy branch or copying private files.
3. Inspect configured readiness in the target without installs or private-file copying. Bind subsequent operations to the verified target or hand off to a fresh session there; verify actual cwd/branch/HEAD before continuing the task.

## Output
Absolute worktree path, branch/base, source-dirty warning, verified session target or explicit handoff, checks and next task action.

## Examples
**Minimal:**
```text
/worktree Add invoice export.
```
**With context:**
```text
/worktree Create bugfix/expired-session from main in a separate worktree, switch this session there and fix the 500 response. Keep my current edits untouched.
```

## Boundaries
No main-checkout branch switch, force checkout, automatic stash, private-file copy, dependency installation, commit, merge, deletion, prune or push. Each active session owns a different worktree and branch. Git shares refs/objects/configuration: worktrees are not a security sandbox or process isolation. A helper cannot switch the conversation cwd; never claim it did. Session creation requires an available supported tool; otherwise return the exact handoff.

## References
[Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md) · [Collaboration](../../framework/collaboration.md).
