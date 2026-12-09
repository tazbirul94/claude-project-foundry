# Skill reference
[Handbook](../../README.md) · [When to use what](../../when-to-use-what.md)

Each page is specific to the actual runtime implementation: purpose, use/non-use, invocation, inputs, process, outputs/ownership, questions, permissions, checks, failure/recovery and examples. Runtime SKILL.md files stay concise; these human pages are not imported wholesale into startup context.

| Skill | Responsibility |
|---|---|
| [/claude-bootstrap](claude-bootstrap.md) | Explicit unified discovery, infrastructure setup/review and bounded improvement entry point. |
| [/learn](learn.md) | Project feedback, sequential learning cycles and reviewed updates. |
| [/benchmark](benchmark.md) | Actual matched skill measurements and reports. |
| [/foundry-update](foundry-update.md) | Reviewed project-local toolkit updates. |
| [/bugfix](bugfix.md) | Reproduce, diagnose, repair and verify a defect. |
| [/qa](qa.md) | Acceptance/user-journey QA without application fixes. |
| [/orchestrate](orchestrate.md) | Sequential separate-agent delivery and bounded repair. |
| [/verify](verify.md) | Run reviewed fast/full project checks with explicit coverage. |
| [/ci-fix](ci-fix.md) | Diagnose and repair source-matched CI failures. |
| [/unified-review](unified-review.md) | Shared Claude/Codex unified-review procedure; existing equivalents remain available. |
| [/handoff](handoff.md) | Shared Claude/Codex handoff procedure; existing equivalents remain available. |
| [/autonomous-project](autonomous-project.md) | Agent-led plan/setup/implement/resume with checkpoints and bounded repairs. |
| [/worktree](worktree.md) | Create/select isolated task checkouts and verify session context. |
| [/work](work.md) | Everyday entry point; routes a short task to an existing specialist. |
| [/project-kickoff](project-kickoff.md) | Turn a new product description into project records, explicit design choices and the first authorized implementation slice. |
| [/design-interview](design-interview.md) | Ask a staged set of material design questions and record the actual options and custom details chosen before dependent code generation. |
| [/architecture-design](architecture-design.md) | Turn requirements and recorded choices into justified system boundaries, applicable design principles and consequential ADRs. |
| [/backend-scaffold](backend-scaffold.md) | Generate or extend the smallest usable backend API/worker slice from actual confirmed structure, model-source and validation choices. |
| [/implement-change](implement-change.md) | Implement a bounded feature, bug fix, refactor or test task within the application’s existing decisions and ownership boundaries. |
| [/codebase-onboarding](codebase-onboarding.md) | Understand an existing application, reconcile its actual architecture/stack/ownership, and propose relevant profiles and project checks without resetting it. |
| [/session-handover](session-handover.md) | Save context, source state and verification before a fresh session. |
| [/project-status](project-status.md) | Resume or explain application progress from persisted project state and the actual source revision, without manufacturing progress. |
| [/iteration-review](iteration-review.md) | Review iteration/local MR correctness, security, claim evidence, ADR impact and bounded checklist lessons. |
| [/resolve-conflicts](resolve-conflicts.md) | Coordinate parallel repository work and resolve local conflicts with both intents and checks preserved. |
| [/unit-testing](unit-testing.md) | Create, improve and execute isolated behavior/edge-case/regression tests. |
| [/integration-testing](integration-testing.md) | Exercise real cooperation across a selected application boundary with isolated fixtures and explicit dependency evidence. |
| [/load-testing](load-testing.md) | Evaluate system correctness and agreed latency/error goals under a bounded authorized traffic profile. |
| [/performance-testing](performance-testing.md) | Create reproducible profiling/benchmark evidence and compare a candidate with a comparable baseline while preserving correctness. |
| [/n8n-workflow-integration](n8n-workflow-integration.md) | Add n8n automation to an existing application with versioned contracts, meaningful ADRs and controlled validation/release. |
| [/framework-audit](framework-audit.md) | Explicitly audit a selected Foundry area using inspected artifacts, source contracts and deterministic evidence. |

Fifteen skills are model-selection eligible; framework-audit and claude-bootstrap are explicit-only. Invocation eligibility does not guarantee Claude will choose it. No skill adds allowed-tools/model metadata. Commands are skills; the template does not duplicate them in a legacy commands directory. See [native mechanisms](../native-mechanisms.md) and [old-name migration](../../skill-migration.md).

Use [/iteration-review](iteration-review.md) after significant slices or for local security/MR review, source-bound evidence, ADR impact and bounded checklist lessons.

Every command now has native argument-hint guidance and an explicit input table. Use the [argument reference](../../skill-usage.md) to distinguish required/optional information, conditional execution prerequisites and helper CLI flags.
