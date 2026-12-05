# /session-handover
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/session-handover/SKILL.md)

## Purpose
Save the active session as a source-aware checkpoint and provide a prompt for continuing in a fresh conversation.

## When to use
Before switching sessions or anticipated context compaction; when asked to hand over or checkpoint ongoing work.

## When not to use
Use project-status for a read-only progress question. This skill does not register an automatic compaction hook.

## Invocation
```text
/session-handover [focus or next task]
```
Arguments are ordinary task text; omit the brackets.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| focus or next task | Optional | Capture the active objective, latest user constraints and next unfinished action. |

**No arguments:** Checkpoint the current session and repository without starting new implementation.

## What it does
Inspect current context, source changes and project records; write a concise handover; read it back; return a resume prompt.

## Outputs and ownership
docs/project/HANDOVER.md and a copyable resume prompt. Preserve unrelated existing content by choosing a separate sibling file when necessary. No application source changes.

## Questions and decisions
Reuse settled choices and authorization. Record unresolved questions as pending; do not invent answers to make the handover appear complete.

## Permissions and side effects
Writes a local checkpoint. No commits, stashes, resets, process termination, installs or automatic new-session launch.

## Validation and completion
Read back the saved checkpoint and reconcile claims with actual source and observed checks. Record stale or unavailable evidence. A valid Markdown file does not establish application correctness.

## Failure and recovery
If the path is unrelated or cannot be written safely, preserve it and report the blocker or alternate path. Recheck Git state and processes when resuming.

## Example
```text
/session-handover
/session-handover Prepare a new session to continue the backend dashboard. Preserve the latest user preferences, uncommitted changes, test results and exact next steps before compaction.
```
Paste the returned resume prompt into the fresh session. Hook-based invocation is not configured.

## Related components
[project-status](project-status.md) · [Detailed procedure](../../../.claude/skills/session-handover/references/workflow.md)
