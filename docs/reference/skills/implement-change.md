# /implement-change
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/implement-change/SKILL.md)

## Purpose
Implement a bounded feature, bug fix, refactor or test task within the application’s existing decisions and ownership boundaries.

## When to use
The application has a defined direction and you want an actual scoped change with relevant verification, not a fresh project or backend setup.

## When not to use
Do not use it as an unbounded “make everything perfect” request, or silently change architecture and install dependencies to make a task easier.

## Invocation
```text
/implement-change Fix the booking overlap bug.
```
Autocomplete hint: `<change request> [scope] [acceptance criteria]`. Required information can be supplied in context; this is not a shell command or a CLI parser. Use plain-language arguments. See [argument conventions](../../skill-usage.md) for notation and permission boundaries.

**Minimal example:**
```text
/implement-change Fix the booking overlap bug.
```
**With optional context:**
```text
/implement-change Fix the booking overlap bug in the existing service. Preserve API compatibility and add a regression for adjacent time ranges.
```

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| change request | Required | Use current task; otherwise ask before editing. |
| acceptance criteria | Required before declaring done | Inspect requirements/tests; clarify material ambiguity. |
| paths and constraints | Optional | Inspect callers/current architecture; choose the smallest relevant scope. |

**No arguments:** Resume a clear active task; otherwise ask what change is wanted without editing unrelated code.

Optional inputs are discovered where reliable; recommendations do not become confirmed choices. Conditional requirements must be resolved before their dependent action. Required information is enforced by skill instructions, not by native autocomplete. The detailed procedure is [linked directly from SKILL.md](../../../.claude/skills/implement-change/references/workflow.md).

## What it does
1. Inspect the actual repository, current decisions and source revision.
2. Route intent/risk with the helper when useful; read the matching workflow and only relevant selected profiles.
3. Use kickoff for an undescribed product, architecture-design for new material boundaries, or backend-scaffold for a new backend skeleton. Otherwise reuse settled choices.
4. Implement the smallest reviewable change, preserving unrelated files. Inspect existing commands before running them.
5. Run applicable actual checks, inspect diff, obtain independent review for significant work and update state/roadmap/evidence.

## Outputs and ownership
Scoped implementation/tests/docs and explicit command/exit evidence, risks, blockers and next action. Project state is updated; it is not replaced with the framework build history. Optional handoffs reference compact source evidence rather than transcripts.

## Questions and decisions
Only material missing/changed decisions are asked. Small changes should not replay the full design interview. Confirmation of an earlier unrelated choice does not authorize new credentials, package installs or destructive operations.

## Permissions and side effects
Baseline main-conversation tools/model; no extra skill grants. Gate commands execute only through the reviewed --execute path. Global changes, package installation, credentials, paid services, publication and destructive actions require authorization.

## Validation and completion
Use actual target commands: build/lint/typecheck/unit/integration/contracts/accessibility/security as relevant. Empty or unavailable checks cannot prove completion. Static project records and framework self-tests do not establish application correctness. Depth/retry/review limits are advisory except deterministic gate timeouts.

## Failure and recovery
Record raw relevant diagnostics with secrets redacted. Retry at most once after a reasoned fix, review at most twice, then report a blocker/next action. Do not remove tests or invent results to turn a failed check green. Resume from project state after interruption.

## Example
```text
/implement-change fix Reproduce the cancellation authorization failure,
repair the existing policy boundary, add a meaningful regression test
and run the targeted suite. Keep the public API unchanged.
```
This is a usage example, not evidence that a live model completed the task.

## Related components
[architecture-design](architecture-design.md) · [backend-scaffold](backend-scaffold.md) · [project-status](project-status.md) · [codebase-onboarding](codebase-onboarding.md)

See [helper commands](../helpers.md), [configuration](../configuration.md), [workflow selection](../../when-to-use-what.md) and [known qualification limits](../../../reports/DOCUMENTATION-VALIDATION.md).
