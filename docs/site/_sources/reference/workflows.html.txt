# Workflow reference
[Handbook](../README.md) · [Entry-point selection](../when-to-use-what.md)

A workflow is explicit Foundry reference data, not a native auto-discovered slash command. implement-change/other skills choose and read the appropriate file. Each declares Entry, Steps/agents, Artifacts, Dependencies, Gates, Approval, Recovery and Completion. No background task scheduler or unlimited delegation is installed.

| Workflow | Entry condition from the actual source |
|---|---|
| [api](../../.claude/framework/workflows/api.md) | Verified contract. |
| [architecture](../../.claude/framework/workflows/architecture.md) | System constraints. |
| [design](../../.claude/framework/workflows/design.md) | Design question. |
| [discovery](../../.claude/framework/workflows/discovery.md) | Bounded question. |
| [doctor](../../.claude/framework/workflows/doctor.md) | cloned project template or optionally installed framework. |
| [documentation](../../.claude/framework/workflows/documentation.md) | Audience and contract known. |
| [feature](../../.claude/framework/workflows/feature.md) | Acceptance criteria available. |
| [fix](../../.claude/framework/workflows/fix.md) | Reproducible defect. |
| [frontend](../../.claude/framework/workflows/frontend.md) | User flow and API contract. |
| [incident](../../.claude/framework/workflows/incident.md) | Incident objective and scope. |
| [init](../../.claude/framework/workflows/init.md) | a new application description, or an initialized product architecture ready for its first source slice. |
| [migration](../../.claude/framework/workflows/migration.md) | Schema/version change with owner. |
| [onboard](../../.claude/framework/workflows/onboard.md) | Existing repository. |
| [performance](../../.claude/framework/workflows/performance.md) | Measured bottleneck. |
| [plan](../../.claude/framework/workflows/plan.md) | Scoped objective. |
| [pr](../../.claude/framework/workflows/pr.md) | Reviewable revision. |
| [refactor](../../.claude/framework/workflows/refactor.md) | Behavior contract established. |
| [release](../../.claude/framework/workflows/release.md) | Candidate revision and configured checks. |
| [review](../../.claude/framework/workflows/review.md) | Diff and requirements available. |
| [security](../../.claude/framework/workflows/security.md) | Threat boundary defined. |
| [status](../../.claude/framework/workflows/status.md) | Task state exists or is missing. |
| [test](../../.claude/framework/workflows/test.md) | Defined behavior. |
| [upgrade](../../.claude/framework/workflows/upgrade.md) | Pinned current version. |

## Risk and stage decisions
Use the smallest relevant path. Requirements/plan/design apply where choices are unresolved; established changes reuse current architecture. Existing code enters onboarding. Initialization means the application, not reinstalling Foundry into its own clone. Deep routing identifies planning/approval checkpoints; it does not itself enforce every permission or budget.

By default the native main conversation implements and read-only agents plan/review. Explicit sequential delivery delegates scoped role stages one at a time under the main coordinator; see [the role workflow](../sequential-delivery.md). Actual checks prove only what they cover. Design-only work may complete after applicable documentation checks with application gates NOT_CONFIGURED. Release/publishing/deployment is a separate authorized action; no workflow automatically publishes because files exist.

## Persistence and bounds
Application STATE.md/ROADMAP.md and optional compact handoff carry source revision, inspected/changed files, decisions, verified facts, assumptions, validation, risks, blockers and next action. Recheck stale evidence after source changes. Policy bounds depth 1, retries 1 and review rounds 2 as instructions; only helper subprocess timeouts are deterministic here. Stop at unresolved blocking evidence rather than loop indefinitely or invent completion.
