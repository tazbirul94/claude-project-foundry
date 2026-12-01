# Worked task walkthroughs
[Handbook](README.md) · [Decision guide](when-to-use-what.md) · [Synthetic choice fixtures](examples/README.md)

These are proposed user flows and local synthetic examples, not captured live-model success stories. Shell commands below are helper previews/checks; actual application commands must be inspected in the target project.

## 1. Start a backend with fictional demo entities
```text
/project-kickoff Build a small inventory API demo for learning.
Use fictional Product/StockMovement entities, ask about appropriate structure,
validation and tests, then implement the first authorized slice.
```
Expected sequence: inspect pristine state -> interview unresolved choices in small batches -> preview/apply planning files -> reason about architecture/needed ADRs -> backend-scaffold. If no generated validation or deferred tests is actually chosen, those omissions remain explicit. Do not present an in-memory demo as durable or production-ready.

[Demo choices](examples/design/demo-dummy.json) is a complete synthetic option record. You can inspect its structure without using it as your actual decisions:
```sh
python3 .claude/framework/design.py check --answers docs/examples/design/demo-dummy.json
```
The checker says application correctness NOT_VERIFIED even when the example's choices are structurally recorded.

## 2. Use a provided schema
```text
/backend-scaffold Add a booking backend using the schema I supplied at
our repository-local schema path. Preserve real keys, relationships and
nullability. Ask missing architecture/validation choices before mapping.
```
Inspect the actual file/dialect; do not connect to a live database or run SQL just because the file exists. Record the path acknowledgment and inspected SHA-256. Missing/changing artifacts block dependent generation. Never fall back to fictional tables after the user chose schema mode.

[Schema fixture](examples/schema/clinic.sql) and [matching choices](examples/design/provided-schema.json) are fictional, intentionally small documentation examples. Their exact bytes are pinned for reproducible checks, not a claim that every real schema is supported:
```sh
python3 .claude/framework/design.py check --answers docs/examples/design/provided-schema.json
```
Do not overwrite your real design.json with this example. Actual generated entity/ORM/database compatibility still needs code inspection and real target checks.

## 3. Consider events or a saga
```text
/architecture-design Booking calls an external payment participant.
Compare local boundaries with an explicitly coordinated distributed workflow,
including partial failures, retries and compensation. Ask missing choices.
```
Do not select a saga merely because events exist. Use the interview's transaction-participant and coordination choices, and preserve real proposed/accepted status. [Distributed workflow choices](examples/design/distributed-saga.json) demonstrates the recorded shape; it does not justify that design for your product or instantiate a broker/service.

## 4. Inherit an existing application
```text
/codebase-onboarding Inspect our actual manifests, versions, CI and ADRs.
Preserve source and decisions; propose relevant profiles and exact existing
check commands. Do not reinstall or reset the project.
```
Inspect first; reconcile stale records; run only authorized inspected commands. Avoid the pristine initializer on established records. A successful template doctor is not an application test result.

## 5. Fix a scoped defect and resume
```text
/implement-change fix Reproduce this authorization regression, add a relevant
failure test, repair the existing boundary, and run the actual targeted suite.
```
After that task, send a separate request:
```text
/project-status Report current verified evidence, stale checks and next action.
```
Implementation reuses settled design rather than re-running kickoff. Significant work gets read-only independent review supplied with real outputs. Resume invalidates evidence when its source revision no longer applies.

## 6. Maintain the template itself
```text
/framework-audit skills Check trigger overlap, current names, source-linked
guides and context cost; report actual evidence and unverified live behavior.
```
Run Foundry's test/static/docs checks where relevant, not a paid model run without approval. Product state remains untouched by maintenance; framework reports do not become application progress.
