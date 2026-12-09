# /worktree
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/worktree/SKILL.md)

## Purpose
Create a separate linked Git checkout for a feature, bugfix or modernization task, then use that checkout in the current or a new session. Parallel sessions use different branches and worktree paths in the same repository.

## When to use
Isolate tasks before editing, continue an existing task branch, list available checkouts or move session operations to a verified worktree.

## When not to use
Ordinary branch switching in a shared checkout, automatic integration/cleanup, copying private configuration, or claiming the helper changes the conversation's project root.

## Invocation
```text
/worktree Add invoice export.
```
Autocomplete hint: `[task | list | ready | enter branch/path] [base or existing branch]`. Arguments are task text, not helper CLI flags.

**Minimal example:**
```text
/worktree Add invoice export.
```
**With optional context:**
```text
/worktree Create bugfix/expired-session from main in a separate worktree, switch this session there and fix the 500 response. Keep my current edits untouched.
```

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| task or mode | Required before creation | Recover the active task; otherwise list worktrees and ask which task to isolate. |
| branch, base and path | Optional | Follow repository naming, use committed HEAD and an unused sibling path; honor explicit existing-branch requests. |
| session ownership | Required before reuse | Confirm the selected checkout is not owned by another active session; do not silently attach. |

**No arguments:** Inspect current branch and worktrees. Create for a clear active task; otherwise remain read-only and ask the intended task.

## What it does
Inventories registered worktrees and dirty source state, chooses an unused task branch/path, previews and applies Git worktree creation, then verifies registration/branch/HEAD. It uses a supported native session switch when available. Otherwise it binds operations explicitly to that path when permitted, or supplies commands for a fresh session. The [full procedure](../../../.claude/skills/worktree/references/workflow.md) is linked directly from SKILL.md.

## Outputs and ownership
Absolute path, branch, base commit, original dirty-work warning and actual context-verification result. Worktrees share Git refs/objects/configuration but have separate files and indexes. Session ownership is an agreement, not a distributed lock. Existing worktrees and private files remain user-owned.

## Questions and decisions
Use a meaningful task branch and committed HEAD unless a base is supplied. Existing branches require explicit reuse and cannot already be checked out elsewhere. Before entering an existing checkout, establish that another active session does not own it. Confirm consequential missing task/base choices rather than guessing an integration target.

## Permissions and side effects
Creation writes a new checkout and branch/local Git metadata; checkout may invoke trusted repository hooks or filters. No fetch, dependency installation, automatic stash/commit, private-file copy, merge, delete, prune or push. Native switching can require host permission for a sibling path; do not bypass a denied switch through another tool. No background Claude process or paid session is launched.

## Validation and completion
The helper is invoked internally from a physical repository root:

```sh
python3 .claude/framework/worktrees.py list
python3 .claude/framework/worktrees.py create --branch feature/invoice-export --base main
python3 .claude/framework/worktrees.py create --branch feature/invoice-export --base main --apply
```

Global --target precedes the subcommand. Creation previews unless --apply is given. Use create --existing for an existing local branch; omit --base in that mode. Enter --path verifies a registered checkout but never switches the session. Exit 0 means the helper operation succeeded, 1 means refusal/error; neither proves native session activation or application correctness. Verify actual top-level path, branch and HEAD through the tools used for subsequent edits.

Readiness is inspected by the ready subcommand against shared .claude/framework/readiness.json. It checks configured presence prerequisites and momentary local IPv4 port availability without installs, .env loading or environment-value output. Missing config/prerequisites return 2; passing configured checks return 0. Readiness is distinct from session switching and application checks.

## Failure and recovery
Busy branch: show its path and select another branch, or explicitly reuse after confirming session ownership. Invalid/existing/nested/symlink destination: choose an unused separate path. Unborn repository: a committed base is required. Failed checkout: inspect Git's result and inventory; do not delete, prune or reset automatically. Missing tracked toolkit files or dependencies: report the setup gap; never copy ignored state or claim readiness. Native switch unavailable: provide the exact directory/new-session handoff; refused switching stays blocked.

## Example
Run `/worktree feature invoice export` in session A and `/worktree bugfix expired sessions` in session B. Each gets a distinct sibling checkout and branch. Use `/worktree list` to inspect paths and `/worktree enter bugfix/expired-session` to select an existing checkout only when it is free. Integration and semantic conflict review are separate tasks.

For a manual new-session handoff, quote the actual absolute path for the user's shell, change directory and launch `claude`. Do not resume the same live conversation concurrently in two terminals.

## Related components
[Worktree guide](../../worktrees.md) · [Conflict resolution](resolve-conflicts.md) · [Everyday work](work.md) · [Helper reference](../helpers.md) · [Git worktree reference](https://git-scm.com/docs/git-worktree) · [Claude native worktrees](https://code.claude.com/docs/en/worktrees)
