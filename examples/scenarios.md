# Representative target scenarios
These are acceptance plans, not executed stack examples.

| Scenario | Profile/workflow | Evidence required |
|---|---|---|
| .NET/Angular endpoint plus UI | dotnet-angular; api/frontend | installed SDK/package versions, contract/auth tests, build, UI error/accessibility checks |
| Go/Echo + Vue vertical slice | go-vue; feature | go.mod/client versions, handler failure tests, UI tests, build |
| Legacy schema migration | database; migration | isolated representative data, expand/contract compatibility, backup/restore and rollback rehearsal |
| Event-driven order processing | messaging/database; architecture | duplicate handling, outbox justification, poison/retry/crash recovery checks |
| Architecture review | architecture + eng-planner | requirement-linked alternatives, ADR, risk review |
| Security audit | security + eng-reviewer | trust boundaries and negative authorization tests |
| Large-repo discovery | discovery | bounded rg queries, inspected symbol/file evidence, no full repository dump |

Example scoped prompt: “Implement the existing OpenAPI endpoint in the current service boundary. Inspect installed versions, add authorization/failure tests, run existing build/tests, and report failures. No new packages.” Never claim API compatibility from these plans alone.
