# /qa
[Native source](../../../.claude/skills/qa/SKILL.md)

## Purpose
Independent acceptance and user-journey assessment, separate from automated-test authoring and defect repair.

## When to use
Functional QA, exploratory checks, acceptance coverage, readiness recommendations or revalidation of a repaired journey.

## When not to use
Application fixes, assertion weakening, authoring a whole automated test suite or replacing human acceptance/merge decisions.

## Invocation
```text
/qa Check the invoice export journey.
/qa Validate invoice export for tenant isolation, empty/error states, keyboard access and narrow screens using the local app.
```

Native argument hint: `[scope or user journey] [acceptance criteria] [environment]`.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| scope and acceptance criteria | Required before a QA verdict | Recover the task, requirements and actual diff; ask only about material ambiguity. |
| environment and test evidence | Required for executed validation | Inspect available local tools and supplied results; report inaccessible coverage as UNVERIFIED. |

**No arguments:** Inspect the active change and requirements; ask for scope if unclear and do not invent a release verdict.

## What it does
Maps criteria/journeys to current-source evidence; inspects tester results and runs applicable approved local smoke/acceptance/browser checks. Reports confirmed defects separately from hypotheses and missing coverage.

## Outputs and ownership
Acceptance matrix, executed/exploratory evidence and reproducible severity-ranked defects. QA does not own application/test repairs; bugfix and tester do.

## Questions and decisions
Clarify missing material criteria or environment constraints before a verdict. Missing tools, accounts or fixtures remain visible.

## Permissions and side effects
Normal session permissions apply. Review-only requests run no checks and write no files. Otherwise bounded approved local checks may run; no production data, transactions, dependency installation or code edits by implication.

## Validation and completion
Check actual outcomes against requirements and current source. Failed required criteria, unresolved material defects or missing mandatory evidence block readiness. No findings is not a guarantee of no defects.

## Failure and recovery
Return defects to bugfix and request affected tester/QA revalidation after changes. Record inaccessible browser/environment coverage as UNVERIFIED or BLOCKED.

## Example
The invocation examples above illustrate requests, not captured live-model executions.

## Related components
[Bugfix](bugfix.md) · [Iteration review](iteration-review.md) · [Sequential delivery](../../sequential-delivery.md)
