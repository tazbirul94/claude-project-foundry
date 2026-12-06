# /work

## Purpose
One everyday entry point that routes a short repository request to the existing specialist skills.

## When to use
Use when you know the outcome but do not want to choose a workflow. A task may come from the current conversation or handover.

## When not to use
Keep explicit specialist invocations and their scope. /work does not install dependencies, schedule agents or authorize remote actions.

## Invocation
```text
/work Fix expired-session handling.
/work Add invoice CSV export. Keep the existing API and enforce tenant access.
```

Native argument hint: `[task in plain language]`.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| task | Required before changes | Recover the active request or current handover; otherwise ask one concise question. |
| acceptance and constraints | Optional | Recover relevant requirements, contracts and tests; clarify only consequential uncertainty. |

**No arguments:** Resume a clear active request after checking current source and evidence; otherwise ask what outcome is wanted. A dirty tree alone is not a task.

## What it does
Recovers relevant instructions and source context, establishes observable criteria, selects the existing task owner and completes authorized work. Reads only the selected procedure. Clarifies consequential uncertainty rather than asking users to restate facts already in the repository.

## Outputs and ownership
Scoped changes or requested read-only analysis, actual check results, findings and next action. Existing application decisions remain application-owned.

## Questions and decisions
Ask one concise question when no task can be recovered. Clarify consequential contract/security/product ambiguity; label inferred acceptance criteria and never invent confirmation.

## Permissions and side effects
Uses normal session permissions. Plan, review and status requests stay read-only: return findings in chat and skip specialist state/journal writes or gate execution unless that scoped output/action is requested. Source-bound review and independent analysis are reused when applicable; no automatic installation, publication or permission grants.

## Validation and completion
Run applicable actual project checks. Report unavailable independent review as UNVERIFIED. Human review remains required for merge approval.

## Failure and recovery
Preserve unrelated changes, explain concrete blockers and continue safe inspection. A dirty tree alone does not establish a task. Do not recursively route through /work or fabricate passing checks.

## Example
```text
/work Review the current changes for tenant authorization and data loss.
```
This requests read-only review, not a fix or deployment.

## Related components
[implement-change](implement-change.md) · [project-kickoff](project-kickoff.md) · [iteration-review](iteration-review.md) · [Native skill](../../../.claude/skills/work/SKILL.md)
