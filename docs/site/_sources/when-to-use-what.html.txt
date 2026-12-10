# When to use what
[Handbook](README.md) · [Skill reference](reference/skills/README.md)

Start with `/work <task>` when you want Foundry to recover context and choose the existing specialist. Use the table below for direct control. [Everyday task guide](everyday-work.md)

## Choose the task entry point
| Situation | Use | Why / avoid |
|---|---|---|
| Brand-new product description | [project-kickoff](reference/skills/project-kickoff.md) | Capture scope and decisions; do not overwrite existing application records. |
| Missing or changed backend/design/data choices | [design-interview](reference/skills/design-interview.md) | Ask in small batches; do not replay settled choices for a tiny fix. |
| Material architecture/consistency/boundary decision | [architecture-design](reference/skills/architecture-design.md) | Compare justified alternatives and consequential ADRs; not routine code review. |
| New backend skeleton or first usable backend slice | [backend-scaffold](reference/skills/backend-scaffold.md) | Respect confirmed entity/schema/validation choices; not unrelated UI. |
| Feature, bug fix, refactor or tests in an established project | [implement-change](reference/skills/implement-change.md) | Follow actual contracts/architecture and verify behavior. |
| Existing code or stale documentation | [codebase-onboarding](reference/skills/codebase-onboarding.md) | Inspect source/version/ownership first; do not rerun pristine initialization. |
| Resume, progress, blockers or stale evidence | [project-status](reference/skills/project-status.md) | Read actual state; not a hidden implementation request. |
| Explicit review of the engineering template itself | [framework-audit](reference/skills/framework-audit.md) | Findings/evidence; not automatic package updates or paid benchmarks. |
| Significant planning alternative | [eng-planner](reference/agents/eng-planner.md) | Bounded read-only inspection; implementation stays in the main conversation. |
| Significant diff or proposed design needs another inspection | [eng-reviewer](reference/agents/eng-reviewer.md) | Read-only findings; actual tests are run by the main conversation. |
| Isolated task checkout or parallel sessions | [worktree](reference/skills/worktree.md) | Create/select a distinct branch and path; verify real session targeting. |
| Existing checks need execution | [verify](reference/skills/verify.md) | Fast is partial feedback; full runs all configured gates. |
| Failed CI run/job/log | [ci-fix](reference/skills/ci-fix.md) | Match source/environment before repair; local success is not hosted green. |
| Concrete defect with expected behavior | [bugfix](reference/skills/bugfix.md) | Diagnose, repair and verify a focused regression. |
| Acceptance criteria and user journeys | [qa](reference/skills/qa.md) | Independent validation; missing execution stays unverified. |
| Separate backend/frontend/test/QA handoffs | [orchestrate](reference/skills/orchestrate.md) | Sequential agents with bounded repairs, not concurrent editing. |
| Reviewed project-use instruction gaps | [learn](reference/skills/learn.md) | One skill improvement cycle at a time. |
| Matched measurement | [benchmark](reference/skills/benchmark.md) | Real observations and benchmark results remain distinct. |
| Toolkit infrastructure update | [foundry-update](reference/skills/foundry-update.md) | Ownership-aware project update; no implicit global upgrade. |

## Choose the right mechanism
| Need | Mechanism | Foundry use |
|---|---|---|
| Essential purpose/commands/boundaries in project context | CLAUDE.md | Keep short; point to selected runtime policy. |
| Personal project notes | CLAUDE.local.md | Optional, ignored; not a place for secrets or permission bypasses. |
| Stable path-scoped convention | rules | Optional example only; do not duplicate the whole architecture or selected validation policy. |
| Reusable task/reference behavior | Skill | Project-local task definitions; see the current skill reference for the complete inventory. |
| Separate scoped responsibility | Agent | Read-only planner/reviewer plus sequential delivery roles; tool limits vary by role. |
| Deterministic scoped file/check operation | Python helper | Preview initialization, validate choices, run reviewed gates. |
| Native configuration/permissions/hooks | Settings | Source/clean-export settings register two hooks; managed installation leaves hooks off unless selected. Inherited settings still matter. |
| External tool/service access | MCP | Disabled by default; approve named integration/auth/install separately. |
| Hook an event | Registered command hook | Optional limited path guard; not an entire security sandbox. |
| Recover/reason across sessions | Project state, roadmap, ADRs | Evidence/revision-linked application records, not framework build history. |

[Native mechanism details](reference/native-mechanisms.md) distinguish loading, activation and side effects. These are different from whether a model actually selects or obeys a skill.

## Do not mix decision axes
Deployment (monolith/modular monolith/services), code structure (layered/clean/slices), domain modeling, CQRS, event communication and saga coordination answer different questions. Start with requirements; use the [interview](design-interview.md), not a checklist that adds every pattern. Missing chosen schema blocks schema-dependent generation; no persistence still permits request/domain models.

## Stop or continue?
Continue already authorized reversible local work with verified facts and explicit safe assumptions. Ask for material missing choices before dependent work. Global changes, package installation, credentials, paid services and destructive actions require authorization. Failed blocking application checks stay failed; a planning/document check cannot turn them green. Native permissions/organization policy remain effective.

Use [/iteration-review](reference/skills/iteration-review.md) after significant slices or for local security/MR review, source-bound evidence, ADR impact and bounded checklist lessons.

Use [/resolve-conflicts](reference/skills/resolve-conflicts.md) to plan concurrent work or handle merge/rebase conflicts. Separate task branches/worktrees, agree owners/interfaces and verify integrated behavior; a clean textual merge is insufficient.

Choose among unit-testing, integration-testing, load-testing and performance-testing using the [testing selection guide](testing-guide.md); each skill has a distinct boundary and evidence requirements.

Use [n8n-workflow-integration](reference/skills/n8n-workflow-integration.md) to add automation to an existing application. The [meaningful ADR guide](adr-guide.md) covers idempotency, concurrency/races, delivery/recovery, contract evolution and trust boundaries.

For Jira epics, stories, bugs, tasks or subtasks, use `/jira-product-owner`; see the [guide](jira-product-owner.md).

Use `/git-strategy` for branching/release conventions and `/ticket-branch` for assigned-ticket branch planning, creation or resumption. See the [visual guide](git-delivery.md).
