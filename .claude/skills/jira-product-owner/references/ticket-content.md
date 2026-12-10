# Professional Jira content by work type

Use actual project terminology and required fields. Do not fabricate metrics, dates, estimates, assignees or approvals. These sections are authoring guidance, not universal Jira API fields.

## Every ticket

- A concise action/outcome summary, context/problem and desired result.
- Scope and meaningful exclusions, observable acceptance criteria and verification.
- Dependencies, risks, assumptions and unresolved questions where relevant.
- Actual parent/linked work, priority/ownership and required project fields only when verified or explicitly selected.

Acceptance criteria must be independently checkable. For example: “Given an expired session, when GET /invoices is requested, then return 401 without invoice data.” German: “Angenommen, die Sitzung ist abgelaufen; wenn GET /invoices aufgerufen wird, wird 401 ohne Rechnungsdaten zurückgegeben.” Keep implementation steps separate. Avoid “works correctly”, invented compliance claims and a unit-test pass as the only user-facing acceptance.

## Epic

Describe the business/customer problem, target outcome, value and measurable success, scope/exclusions, stakeholders/dependencies and child outcome slices. Do not turn one small fix into an epic solely to fill the hierarchy. Child stories/tasks/bugs are proposed only where useful. Confirm the actual hierarchy supports any parent above an epic.

## Story

English: “As a [role], I want [capability], so that [benefit].” German: “Als [Rolle] möchte ich [Fähigkeit], damit [Nutzen].” Add behavior-focused acceptance, relevant access/error/edge cases and test approach. User value belongs in the story; technical decomposition belongs in tasks/subtasks where it helps delivery.

## Bug

Record observed versus expected behavior, minimal reproducible steps, environment/version, frequency, impact, severity rationale and safe evidence. Label root cause as unknown/inferred until supported. Include the regression acceptance and relevant unaffected behavior. Do not put credentials, private customer data or entire sensitive logs in the ticket.

## Task

State concrete work and deliverables, boundaries, dependencies and verifiable completion. Technical work need not be disguised as an end-user story. Include rollout/rollback or operational checks only when the change actually requires them.

## Subtask

Require an actual permitted parent and a bounded contribution to it, with deliverables and checkable completion. Keep parent acceptance authoritative and avoid copying whole stories into each subtask. No subtasks under epics or other subtasks unless verified project metadata explicitly supports a different custom hierarchy; the conventional local draft helper refuses such structures.

## Maintain existing work

Read the current issue and project workflow before updating. Preserve useful context, prior acceptance and unrelated fields. Distinguish correction, scope change, clarification and status transition. Duplicate detection is evidence, not an instruction to merge/delete work. Preview material edits and keep the user's approved scope.
