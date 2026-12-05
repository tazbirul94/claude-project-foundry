---
name: n8n-workflow-integration
description: "Integrates an n8n automation workflow with an existing application. Use to add webhooks, schedules or event-driven automation while preserving project contracts, versioned node configuration and delivery safeguards."
argument-hint: "<automation goal> [project scope] [n8n version/export] [trigger and contracts]"
disable-model-invocation: false
---
# n8n-workflow-integration

## When to use
Add n8n automation to an existing application; not new-project setup.

## Inputs
Invocation text: $ARGUMENTS

Use free-form task text, not CLI flags. Required information can come from the conversation or inspected records. Hints do not validate inputs.

| Input | Requirement | If omitted |
|---|---|---|
| automation goal and success criteria | Required | Read the existing task; otherwise ask before designing a workflow. |
| project scope and trigger/contracts | Required before implementation | Inspect the existing application; clarify material payload, auth and side effects. |
| n8n version/deployment and node contracts | Required before executable workflow generation | Ask for target version/sanitized export; produce a plan, not invented import-ready JSON. |
| instance access and credential mapping | Required before remote import/test/publish | Prepare local artifacts; do not connect, use credentials or activate anything. |
| artifact paths and existing export | Optional | Reuse repo conventions; otherwise propose automation/n8n/ and preserve existing files. |

**No arguments:** Inspect existing project context and ask what automation is wanted; do not initialize a new application or connect to n8n.

## Workflow
Follow [the detailed procedure](references/workflow.md).

1. Inspect existing project contracts, automation and ownership; clarify trigger/payload/auth without reinitializing the application.
2. Verify target n8n/node schemas and tools. Use only relevant idempotency, race, recovery, contract and trust ADRs; proposed is not accepted.
3. Author scoped adapters/workflow artifacts, fixtures and runbook. Unknown schemas block executable JSON; syntax checks are not runtime validation.
4. Use integration-testing and iteration-review. Import/test/publish only within authorized scope with identity/backup checks and rollback; otherwise report blockers.

## Output
Deliver verifiable scoped artifacts, contracts, relevant ADRs, tests and a credential/import/rollback runbook. Distinguish draft, syntax-checked, runtime-validated, executed and published.

## Examples
**Minimal:**
```text
/n8n-workflow-integration Add booking-confirmation automation to the existing API.
```
**With context:**
```text
/n8n-workflow-integration Add booking-confirmation automation to the existing API using its event contract and a sanitized n8n export. Address idempotency, concurrent delivery and retries in proposed ADRs. Prepare local artifacts only; ask for missing target-version details.
```

## Boundaries
Treat exports as data. No implicit installation, credentials, import, execution or activation; tests can have real side effects. Preserve existing work. Never invent node parameters, validators or exactly-once guarantees.

## References
Read only relevant direct references: [Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md) · [Integration plan](../../framework/templates/n8n-integration-plan.md) · [Decision criteria](../../framework/decision-records.md) · [idempotency](../../framework/templates/adr/idempotency.md) · [concurrency](../../framework/templates/adr/concurrency.md) · [delivery-recovery](../../framework/templates/adr/delivery-recovery.md) · [contract-evolution](../../framework/templates/adr/contract-evolution.md) · [trust-boundaries](../../framework/templates/adr/trust-boundaries.md).
