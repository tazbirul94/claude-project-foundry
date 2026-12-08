# /learn

## Purpose
Project-driven learning coordinated through one slash command.

## When to use
learn requests after project-local installation; a short natural-language goal supplies any new scope.

## When not to use
Do not substitute this command for unrelated application work, unapproved external execution or automatic publication. Status requests stay read-only.

## Invocation
```text
/learn
/learn Improve bugfix from the reviewed failures in this project, one cycle at a time.
```

Native argument hint: `[status | skill or improvement goal]`.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| scope or goal | Optional | Inspect the active cycle and reviewed queue, then process the next eligible skill within existing authorization. |
| evidence and review | Required before an update | Recover actual task evidence and attribution; leave uncertain causes unknown and do not invent observations. |

**No arguments:** Inspect the active cycle and queue; continue the next eligible skill when evidence and authorization suffice, otherwise explain the missing prerequisite.

## What it does
Calls internal learning/lab helpers itself, distinguishes status-only from maintenance, routes matched execution to benchmark and preserves promotion/ownership/privacy gates.

## Outputs and ownership
Actual use evidence, queue and cycle status, reviewed candidate work and refreshed reports. No manual JSON/helper steps for the user.

## Questions and decisions
Recover existing context before asking. Clarify only consequential missing source, scope, provenance, execution/budget or actual review/authorization; never fabricate the answer.

## Permissions and side effects
Uses actual current tools and existing authorization. No added permission grants or background job. Helper execution belongs to Claude, not manual user steps. Preserve managed ownership and private artifacts.

## Validation and completion
Report actual source/evidence/check outcomes. Static metadata or a generated template does not prove live behavior or measured improvement.

## Failure and recovery
Keep the baseline and concrete gaps when prerequisites fail. Read-only status stays useful without mutating state. Do not silently force updates, simulate executions or invent reviewers.

## Example
The invocation examples are proposed usage, not captured live-model executions.

## Related components
[Daily slash workflow](../../everyday-work.md) · [Project learning](../../project-learning.md) · [Native source](../../../.claude/skills/learn/SKILL.md)
