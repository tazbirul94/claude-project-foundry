# Start a project. Keep the engineering decisions.

Claude Project Foundry is a reusable engineering workspace: describe your application, resolve the important choices, implement a small slice and keep evidence beside the work.

[Workspace setup and automation](automation-template.md) · [Open the styled handbook](site/index.html) · [Skill arguments](skill-usage.md) · [Engineering field notes](cheatsheets/engineering-workflow.md)

> [!NOTE]
> You choose the product and stack. The template supplies the engineering workflow; it does not preselect architecture, install services or manufacture passing checks.

## Start with your project

Create a clean application workspace from the source checkout. Preview before writing:

```sh
mkdir ../my-application
python3 scripts/create_project.py --target ../my-application --name "My Application"
```

Apply the reviewed plan, then start your own project history:

```sh
python3 scripts/create_project.py --target ../my-application --name "My Application" --apply
cd ../my-application
git init
claude
```

Describe an actual goal, users, constraints and the first useful behavior:

```text
/project-kickoff Build our booking API for office staff.
First slice: create and cancel bookings, with authorization and conflict tests.
Ask about unresolved architecture, data and stack choices before implementation.
```

Read the [boilerplate guide](boilerplate.md) for available profiles, hooks, ownership and updates. For existing application code, start with [codebase-onboarding](reference/skills/codebase-onboarding.md) instead of reinitializing it.

## Choose your starting point

| Situation | Start here | What happens next |
|---|---|---|
| New application | [project-kickoff](reference/skills/project-kickoff.md) | Capture requirements and material choices, then deliver the first authorized slice |
| Existing codebase | [codebase-onboarding](reference/skills/codebase-onboarding.md) | Inspect actual contracts, versions, decisions and checks |
| Feature or bug fix | [implement-change](reference/skills/implement-change.md) | Make a bounded change within established architecture |
| Returning to work | [project-status](reference/skills/project-status.md) | Recover facts, stale evidence, blockers and next action |
| Shared repository or conflict | [resolve-conflicts](reference/skills/resolve-conflicts.md) | Coordinate ownership and integrate both intents with checks |

## From brief to verified change

This sequence describes a new product. A small fix can start directly with its existing requirements.

```mermaid
flowchart LR
    A[Describe the product] --> B[Confirm material choices]
    B[Confirm material choices] --> C[Record consequential ADRs]
    C[Record consequential ADRs] --> D[Implement a usable slice]
    D[Implement a usable slice] --> E[Run actual application checks]
    E[Run actual application checks] --> F[Review evidence and update state]
```

The main conversation implements; the existing planner/reviewer support substantial decisions and independent review. This is a bounded engineering process, not a guaranteed autonomous scheduler.

## Build and decide

| Guide | Use it for |
|---|---|
| [Design interview](design-interview.md) | Separate layering, DDD, deployment, CQRS, events, sagas, validation and model-source choices |
| [Meaningful ADRs](adr-guide.md) | Idempotency, concurrency/races, delivery/recovery, compatibility and trust boundaries |
| [Testing selection](testing-guide.md) | Unit, integration, load and performance tests with distinct evidence |
| [n8n integration](reference/skills/n8n-workflow-integration.md) | Add automation to an existing application without inventing target schemas or deployment results |
| [Combined review](reference/skills/iteration-review.md) | Specification and quality/security findings, actual checks and bounded regression lessons |

## Use the right mechanism

| Mechanism | Responsibility | Read more |
|---|---|---|
| CLAUDE.md | Short project guidance and boundaries | [Project structure](project-structure.md) |
| Skill | A scoped procedure and input contract | [All sixteen skills](reference/skills/README.md) |
| Agent | Scoped independent planning/review | [Planner](reference/agents/eng-planner.md), [reviewer](reference/agents/eng-reviewer.md) |
| Hook/settings | Registered events and actual configuration | [Native mechanisms](reference/native-mechanisms.md), [configuration](reference/configuration.md) |
| Helpers/gates | Deterministic local checks and explicitly reviewed commands | [CLI reference](reference/helpers.md) |

## Read evidence correctly

> [!IMPORTANT]
> Template checks verify the framework. They do not prove your application works, a real integration connected, a race was prevented or a performance target was met.

Use [verification](verification.md) for evidence status and [current validation](../reports/VALIDATION-STATUS.md) for what was actually checked. Root STATE/ROADMAP and docs/project belong to your application; framework maintenance/history stays separate. Native invocation and semantic skill quality still require live observation.

## Reference and recovery

[Workflows](reference/workflows.md) · [Profiles](reference/profiles.md) · [Security](security.md) · [Troubleshooting](troubleshooting.md) · [Extension guide](extending-foundry.md) · [Documentation style](documentation-style.md)

## Inspect and improve the skills

[Open the skill dashboard](skill-dashboard/index.html) to search the actual inventory, inspect criteria and review evaluation evidence. [The skill lab guide](skill-dashboard.md) explains structural scores, complete observed results, bounded candidates and explicit promotion/rollback. No model evaluation is started by opening the dashboard.
