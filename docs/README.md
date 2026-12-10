# Handbook

Start with the [installation guide](installation.md) to use local skills in any new or existing repository, or use the [standalone prompt library](prompt-library.md) without installation. The [repository README](../README.md) contains quickstart commands. The [backend guide](backend-start.md) is an optional runnable learning example.

For team rollout, follow the [step-by-step team guide](team-adoption.md) and [shared engineering process](team-engineering-process.md).

Install once with the wrapper, then use Claude slash commands; helper files are implementation details. [Setup](installation.md)

[Implementation status and remaining limits](implementation-status.md) maps current capabilities to their implementation and verification.

[Best practices and what to avoid](best-practices/README.md) covers requests, engineering standards, review evidence, updates and learning.

## Everyday work

Use `/work <task>` after setup. It recovers existing context, selects the appropriate specialist and reports actual evidence. [Short task guide](everyday-work.md) · [Copyable prompts](prompt-library.md)

Use `/bugfix` for concrete defects, `/qa` for acceptance checks and `/orchestrate` for explicitly requested separate-agent delivery. [Sequential role guide](sequential-delivery.md)

Use `/worktree <task>` for [separate branches and checkouts across parallel sessions](worktrees.md).

Use `/verify` for [fast/full checks](verification-modes.md), `/worktree ready` for configured prerequisites and `/ci-fix` for [failed jobs](ci-repair.md).

## Build an application

| Need | Guide |
|---|---|
| Create a clean workspace | [Boilerplate](boilerplate.md) |
| Configure new or existing projects | [Workspace setup](automation-template.md) |
| Understand existing code | [Codebase onboarding](reference/skills/codebase-onboarding.md) |
| Decide stack, data and architecture | [Design interview](design-interview.md) |
| Implement a backend slice | [Backend scaffold](reference/skills/backend-scaffold.md) |
| Choose useful tests | [Testing guide](testing-guide.md) |
| Recover from setup problems | [Troubleshooting](troubleshooting.md) |

Use `/implement-change` for a bounded feature or fix and `/project-status` to resume. Keep product decisions in `docs/project/` and actual progress in root STATE/ROADMAP. Framework self-tests are separate from application tests.

Connect team knowledge with the [Jira and Confluence MCP guide](atlassian-mcp.md).

## Reference

[Skills and arguments](skill-usage.md) · [Profiles](reference/profiles.md) · [Quality checks](verification.md) · [Security](security.md) · [Architecture decisions](adr-guide.md)

## Learn from project use

`/learn` and `/benchmark` handle [project-driven skill learning](project-learning.md), connecting real task evidence to one-at-a-time benchmark/update cycles and refreshed reports. Local observations are private by default and do not become benchmark scores automatically.

## Maintain the framework

[Contributing](../CONTRIBUTING.md) · [Extension guide](extending-foundry.md) · [Framework history](framework/README.md) · [Validation evidence](../reports/VALIDATION-STATUS.md) · [Skill dashboard](skill-dashboard.md)

These maintenance tools are optional for application development. They are documented here so the quickstart stays focused.

[Jira product owner](jira-product-owner.md): personal MCP authentication, bilingual professional tickets and explicit language preferences.

Maintainers: see the [future-work backlog](framework/FUTURE-WORK.md) for planned Git strategy and ticket-driven GitHub, GitLab and Bitbucket branch workflows.

[Git strategy and ticket delivery](git-delivery.md): team policy, isolated feature/bugfix/hotfix worktrees and optional GitHub, GitLab or Bitbucket publication.

[Development workflow: specification to learning](development-workflow.md) walks through acceptance criteria, implementation, tests, independent review, handoff and evidence-based skill improvements. Find it under **Workflow walkthrough** in the handbook menu.
