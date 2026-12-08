# /benchmark

## Purpose
Measured skill evaluation coordinated through one slash command.

## When to use
benchmark requests after project-local installation; a short natural-language goal supplies any new scope.

## When not to use
Do not substitute this command for unrelated application work, unapproved external execution or automatic publication. Status requests stay read-only.

## Invocation
```text
/benchmark status
/benchmark bugfix using the active learning cycle and approved model context.
```

Native argument hint: `[status | skill or benchmark scope]`.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| scope | Required before execution | Recover the active learning cycle or used skills; otherwise report available evidence and ask for scope. |
| fixture and conditions | Required for a measured run | Inspect frozen cases, target fixture and approved model/tool/budget context; clarify only missing material conditions. |

**No arguments:** Recover an active cycle or clear skill scope; with none, show existing benchmark status and ask which skill to evaluate before execution.

## What it does
Recovers scope and frozen fixtures, runs only actual authorized isolated arms sequentially, grades real outputs and imports/compares internally. It does not promote instructions.

## Outputs and ownership
Current measured or stale/NOT_RUN results, real conditions/repetitions, paired deltas when available, failures and report location.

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
[Daily slash workflow](../../everyday-work.md) · [Project learning](../../project-learning.md) · [Native source](../../../.claude/skills/benchmark/SKILL.md)
