# Start backend development

Choose a path based on what you need today. You can learn HTTP and persistence without installing an AI assistant or choosing a framework first.

| Goal | Start here | First outcome |
|---|---|---|
| Run and understand a backend | [Local Python/SQLite example](../examples/backend-starter/README.md) | Create and list tasks with curl, then run HTTP tests |
| Build your own application with Claude Code | [Clean workspace setup](boilerplate.md) | An application-owned workspace with your chosen stack |
| Work on an existing backend | [Codebase onboarding](reference/skills/codebase-onboarding.md) | Locate startup commands, contracts, configuration and tests |

## Build your own backend

Follow the README's clean application setup, then give Claude a concrete brief. Replace these example choices with your own:

```text
/project-kickoff Build a backend task API for a small internal team.
First slice: an authenticated user creates and lists only their own tasks.
Acceptance: blank titles fail; tasks survive restart; users cannot see
another user's tasks. Backend only, no frontend. I am new to backend work:
explain the proposed stack and ask unresolved questions in small batches.
Prefer one deployable service. Record decisions and implement the first
slice with startup instructions and actual API integration tests.
```

If you have no stack preference, say so. If you have an existing schema or runtime requirement, provide it before scaffolding. The included profiles cover several backend stacks; profiles contain guidance, not installed dependencies. Use [design interview](design-interview.md) to settle important choices and [backend scaffold](reference/skills/backend-scaffold.md) to implement the agreed slice. A local learning example does not settle your application's architecture.

## What the first slice should deliver

- A documented runtime version, installation command and startup command that work from a clean checkout.
- An example configuration containing placeholders, with real credentials kept out of Git.
- One useful request path through validation, authorization and storage, with defined success and error responses.
- A repeatable database setup and an explanation of how local data persists and resets.
- Tests for successful requests, invalid input and access boundaries, using isolated data.
- Actual build/test evidence and any remaining blockers in project state.

For persistent applications, test behavior after a process restart. For private data, test with two distinct users. For schema changes, explain migration and recovery before running them. Add queues, multiple services or distributed coordination when requirements justify them.

## A repeatable daily workflow

1. Start with one observable behavior and its acceptance criteria.
2. Inspect existing contracts and decisions; use `/implement-change` for a bounded change.
3. Run focused tests and inspect the diff for unwanted changes or secrets.
4. Update startup instructions when commands or configuration change.
5. Record what passed, what remains unverified and the next action. Use `/project-status` when returning.

Configure actual application commands in shared quality gates once they exist; [the automation guide](automation-template.md) explains preview and execution. A successful framework doctor check is separate from application tests. Use [testing selection](testing-guide.md) for broader coverage and [security guidance](security.md) as the application grows.
