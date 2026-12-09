# /handoff
[Handbook](../../README.md) · [Runtime source](../../../.claude/skills/handoff/SKILL.md)

## Purpose
A common checkpoint and fresh-session handoff for Claude Code and Codex.

## When to use
Save the active goal, verified state, checks, decisions and next action before changing sessions.

## When not to use
New implementation, a read-only status check or automatic context-threshold detection.

## Invocation
Claude: `/handoff`. Codex: `$handoff`. Autocomplete hint: `[focus or next step]`.

**Minimal:**
```text
/handoff
```
**With context:**
```text
/handoff Capture the current task, checks and next action without starting new work.
```

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| scope or focus | Optional | Capture the current session and actual repository state without new implementation. |

**No arguments:** Capture the current session and actual repository state without new implementation.

## What it does
Both runtime entries read the same [common workflow](../../../.claude/framework/portable-workflows/handoff.md). They use actual instructions, source and checks; no translated Claude agent, hook, slash command or external workflow runner is assumed. The common workflow is linked directly from SKILL.md.

## Outputs and ownership
A concise handoff and resume prompt. Preserve unrelated existing notes and use a separate sibling when ownership conflicts. No product state is invented.

## Questions and decisions
Recover current scope/intent from inspected context; clarify consequential missing requirements, target ranges or next actions. Never infer acceptance or completion from templates.

## Permissions and side effects
Writes only the requested handoff checkpoint; do not rerun expensive suites merely to write a note. No installs, new hooks, settings changes, credentials, automatic agents, commit, push or publication. Redact secrets and preserve existing local edits.

## Validation and completion
Validate entry frontmatter and relative shared references, inspect actual diff/evidence, and check the returned findings or saved note against actual state. Static/smoke checks do not prove native model behavior. See [integration scope and verification](../../cross-runtime-workflows.md).

## Failure and recovery
Report unavailable Git/runtime/test evidence explicitly. Do not silently substitute another runtime or change permissions. An unrelated handoff is preserved; return the actual alternate checkpoint path.

## Example
Save current uncommitted changes, exact checks already run, unresolved design decisions and the next small task without performing it.

## Related components
[Cross-runtime guide](../../cross-runtime-workflows.md) · [Existing review](iteration-review.md) · [Existing handover](session-handover.md) · [Handbook](../../README.md)
