# /bugfix
[Native source](../../../.claude/skills/bugfix/SKILL.md)

## Purpose
Root-cause repair of a concrete broken behavior, failing test or confirmed finding.

## When to use
A defect and expected behavior can be recovered or clarified. Use a focused defect workflow rather than broad feature implementation.

## When not to use
Unrelated new features, speculative refactoring or changing an accepted requirement merely to make a test green.

## Invocation
```text
/bugfix Expired sessions return 500 instead of 401.
/bugfix Fix duplicate booking creation on retry. Preserve the API and prove idempotency with a regression.
```

Native argument hint: `<defect or failing behavior> [expected outcome] [evidence]`.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| defect or failing behavior | Required | Recover a clear active defect or finding; otherwise ask what is broken. |
| expected behavior and evidence | Required before claiming a fix | Inspect contracts, callers and actual failures; clarify consequential ambiguity. |

**No arguments:** Recover an active defect and expected behavior; otherwise ask one concise defect question before editing.

## What it does
Captures a safe reproduction or explicit diagnostic gap, traces the root cause, adds a meaningful regression where practical, applies the smallest repair and revalidates the original scenario plus affected suites.

## Outputs and ownership
Scoped repair and tests, file/evidence references, actual before/after checks and remaining risks. When run by eng-bugfix, the coordinator owns subsequent tester/QA stages.

## Questions and decisions
Clarify consequential uncertainty about expected behavior; do not assume every test failure is a production defect.

## Permissions and side effects
Uses normal session tools and existing authorization. No automatic dependency/production access, destructive operations, publishing or delegation from a role agent.

## Validation and completion
The original failing scenario and affected regressions must be checked on the repaired source. If reproduction or execution is unavailable, state UNVERIFIED rather than claim a verified fix.

## Failure and recovery
Preserve raw failures, unrelated work and remaining findings. Stop within the bounded repair/review policy and escalate rather than weaken assertions.

## Example
The invocation examples above illustrate requests, not captured live-model executions.

## Related components
[QA](qa.md) · [Unit testing](unit-testing.md) · [Integration testing](integration-testing.md) · [Sequential delivery](../../sequential-delivery.md)
