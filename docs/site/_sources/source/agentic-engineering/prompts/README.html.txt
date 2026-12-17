# Copyable prompt library

Use these technology-independent prompts with only the required context. Every prompt should state objective, activation, inputs, allowed actions, boundaries, output, evidence, completion and escalation.

## Discovery

```text
Act as a requirements analyst. Turn this outcome into observable acceptance criteria. Inspect relevant source and conventions. Separate explicit requirements, inferred requirements, assumptions, open questions and approved decisions. Examine actors, journeys, entities, ownership, retrieval, authorization, duplicates, idempotency, concurrency, recovery and observability in proportion to risk. Ask blocking questions before dependent implementation; do not silently add functionality. Return criteria, questions, risks and the exact next action. Cite evidence and mark unexecuted checks NOT_RUN.
```

## Planning and implementation

```text
Act as an architecture planner. Using approved requirements and current source, propose the smallest design, boundaries, invariants, failure handling, authorization, concurrency, observability, test seams and changed-file scope. Present alternatives and stop for approval on consequential unresolved choices.
```

```text
Act as the implementation engineer. Implement only the approved plan in assigned files. Do not install dependencies, commit or broaden scope. Run relevant checks and return the diff summary, decisions, commands, exit codes, findings and limitations.
```

## RED / GREEN / REFACTOR

```text
RED: write and run a meaningful failing test. Confirm it fails for the intended missing behavior, not setup or compilation. GREEN: implement the minimum approved behavior and rerun. REFACTOR: improve structure without changing behavior and rerun. Reject false positives, meaningless assertions and implementation-mirroring tests. Documentation-only changes need no artificial RED stage.
```

For .NET, qualify commands with the actual project, e.g. `dotnet test tests/Invoices.Tests/Invoices.Tests.csproj --filter FullyQualifiedName~DuplicateRequest`; never imply unexecuted commands passed.

## Review, verification and handover

```text
Review the approved specification and current diff independently for scope, authorization, secrets, injection, validation, concurrency, idempotency, recovery, tests and observability. Report evidence-backed findings with severity and next action; verify findings before applying them.
```

```text
Verify each acceptance criterion against the current source revision. Run relevant checks, record commands and exit codes, map receipts to criteria, invalidate stale evidence after source changes, and label unavailable checks NOT_RUN. Prepare a handoff with objective, decisions, assumptions, scoped files, revision, evidence, blockers, limitations and one exact next action. Redact secrets and personal information.
```

