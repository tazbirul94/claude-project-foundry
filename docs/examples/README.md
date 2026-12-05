# Documentation examples
[Handbook](../README.md) · [Walkthroughs](../walkthroughs.md)

These are synthetic records and inactive configuration examples, not your actual product decisions or proven application implementations. Do not copy their confirmations as real user approval.

| Example | Demonstrates | Does not establish |
|---|---|---|
| [Demo dummy](design/demo-dummy.json) | Fictional in-memory model, explicit no-validation/deferred tests | Durable data, passing tests or production readiness |
| [Layered + DDD + CQRS](design/layered-ddd-cqrs.json) | Separate design axes with module-local events, no saga | Suitability of adding every pattern to a real application |
| [Supplied schema](design/provided-schema.json) | Scoped fictional schema path and exact content pin | ORM/dialect compatibility or live database access |
| [Distributed saga](design/distributed-saga.json) | Actual participant/compensation detail shape | Provisioned broker/services or tested recovery |
| [Fictional SQL](schema/clinic.sql) | Keys, nullability and uniqueness in a tiny artifact | A real clinical data model or executable migration approval |
| [Native examples](native/README.md) | Optional personal/settings/rules shapes outside activation paths | Enabled permissions, hooks, MCP or private preferences |

Run `python3 scripts/check_docs.py` to validate example structures offline with the actual design helper. You can also use `design.py check --answers <example-path>`; these checks never execute schema SQL. Exact schema bytes use repository LF rules so the committed pin is reproducible. Model behavior, application generation and semantic design acceptance remain unverified.
