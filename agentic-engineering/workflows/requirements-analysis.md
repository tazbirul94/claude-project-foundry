# Requirements analysis

Use discovery when a literal request may hide a business dependency. Trace actors, journeys, entities, ownership, retrieval, authorization, duplicates, idempotency, concurrency, recovery and observability. Keep a decision ledger:

| Category | Statement | Evidence / owner |
|---|---|---|
| Explicit | directly requested | request/source |
| Inferred | likely necessary | reasoning, needs approval |
| Assumption | temporary interpretation | owner/date |
| Open | unresolved | blocking or non-blocking |
| Approved | decided | approver/date |

Technical correctness proves code matches an interpretation; it does not prove the interpretation is business-complete.

