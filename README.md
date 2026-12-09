# Claude Project Foundry

**Project-local engineering workflows for Claude Code.** Install once in a new or existing repository, then describe your work through slash commands.

[Get started](#get-started) · [Commands](#choose-your-command) · [Agent workflow](#deliver-with-sequential-agents) · [Learning](#improve-skills-from-real-work) · [Guides](#find-the-right-guide)

![Foundry connects a short slash-command task with repository conventions, local skills, scoped agents and review evidence.](docs/assets/readme/overview.svg)

## Claude Code and Codex: review and handoff

This checkout includes shared workflows with thin native entry points:

| Task | Claude Code | Codex |
|---|---|---|
| Evidence-led read-only review | `/unified-review <scope>` | `$unified-review <scope>` |
| Save state for a fresh session | `/handoff [focus]` | `$handoff [focus]` |

Existing Claude commands remain available. Managed setup and clean exports now carry three native Codex skills (autonomous-project, unified-review and handoff) plus shared project instructions. Other Claude agents/skills/hooks are not automatically translated.

[Runtime scope and verification](docs/cross-runtime-workflows.md) · [Reusable onboarding prompt](docs/prompts/dual-runtime-onboarding.md)

## Autonomous setup and feature delivery

Use one runtime-native entry for four modes:

| Mode | Claude Code | Codex |
|---|---|---|
| Read-only plan | `/autonomous-project plan` | `$autonomous-project plan` |
| Prepare existing stack | `/autonomous-project setup <goal>` | `$autonomous-project setup <goal>` |
| Deliver a task | `/autonomous-project implement <task and acceptance>` | `$autonomous-project implement <task and acceptance>` |
| Revalidate and resume | `/autonomous-project resume <id>` | `$autonomous-project resume <id>` |

Example: `/autonomous-project implement Add integer addition. Acceptance: add(2, 3) returns 5; preserve existing behavior. Use run id addition.` In Codex, start the same request with `$autonomous-project`.

The agent performs actual code/setup work; a portable helper records checkpoints, checks, two-round repair limits and an exact resume command. Plan writes nothing. Resume rejects branch/source drift. Hooks remain opt-in, secrets stay out of checkpoints, and external writes require authorization.

[Workflow and commands](docs/autonomous-project-workflow.md) · [Complete base capability inventory](docs/autonomous-capabilities.md) · [Feature branch scope](docs/autonomous-branch-scope.md)

## What you get

- **A short everyday request.** `/work` recovers relevant code, conventions, decisions and tests before choosing a workflow.
- **Focused specialists.** Dedicated bugfix, QA, architecture, testing and review skills stay available when you need direct control.
- **Sequential agent delivery.** Separate backend, frontend, tester and QA agents hand work off one at a time, with bounded defect repair.
- **Evidence for human review.** Actual check results, acceptance coverage, supported findings and missing verification remain visible.
- **Project-driven improvement.** Review real skill-use evidence, benchmark candidates under matched conditions and update one skill at a time.

Claude handles internal helpers, evidence files and candidate IDs. You supply the outcome and material decisions the repository cannot reveal.

## Get started

**Prerequisites:** Claude Code, Python 3.10+ and [uv](https://docs.astral.sh/uv/). Installing directly from GitHub also requires Git. Python remains the internal runtime; daily work uses slash commands.

### 1. Install the tool and initialize your project

No manual clone is needed:

```sh
uv tool install git+https://github.com/tazbirul94/claude-project-foundry.git
```

For an existing repository, run inside it:

```sh
claude-foundry init --here --apply
```

For a new project:

```sh
claude-foundry init my-project --apply
cd my-project
```

Omit `--apply` to preview. The tool preserves unrelated work and refuses conflicting files; hooks are off by default. These commands work in PowerShell too.

The installer adds local skills, agents and framework files plus a managed instruction block. It does not generate your application. Review and commit the installed project files so teammates share the same conventions; the local ownership manifest and private evidence stay ignored.

**Versioning:** install a revision containing the CLI package. Teams can pin the Git URL to a reviewed commit with `@<commit>`. No PyPI release is claimed.

[Tool installation and updates](docs/installation.md) · [Source-checkout alternative](docs/portable-toolkit.md)

### 2. Open Claude in the application

```sh
cd /absolute/path/to/your-project
claude
```

### 3. Describe the outcome

For an existing service:

```text
/work Add invoice CSV export. Preserve the existing API and enforce tenant access.
```

For a new application:

```text
/work Build a booking API for office staff. First slice: create and cancel bookings without overlaps.
```

Foundry follows existing project decisions and clarifies consequential gaps before dependent work. You do not need to repeat the engineering checklist or invoke helper files manually.

## Choose your command

| You want to… | Use |
|---|---|
| Implement, refactor or understand code | `/work <task>` |
| Isolate a task in another branch and checkout | `/worktree <task>` |
| Check worktree prerequisites | `/worktree ready` |
| Run fast feedback or all configured checks | `/verify fast <scope>` or `/verify full` |
| Diagnose and repair a failed CI job | `/ci-fix <run URL or log>` |
| Diagnose and repair a concrete defect | `/bugfix <broken behavior>` |
| Validate acceptance criteria and user journeys | `/qa <scope>` |
| Deliver through separate sequential agents | `/orchestrate <delivery goal>` |
| Improve skills from reviewed project evidence | `/learn` or `/learn <skill or goal>` |
| Measure a skill under matched conditions | `/benchmark <skill or scope>` |
| Inspect learning or benchmark evidence read-only | `/learn status` or `/benchmark status` |
| Review a substantial change | `/iteration-review <scope>` |
| Check progress or prepare a fresh session | `/project-status` or `/session-handover` |
| Inspect toolkit health or update its installation | `/claude-bootstrap doctor` or `/foundry-update` |

Architecture and testing specialists are also available. [All skills and inputs](docs/skill-usage.md) · [Daily workflow](docs/everyday-work.md)

## Work on separate tasks simultaneously

```text
/worktree Add invoice export in a feature branch and continue there.
```

Use a separate session for each task. `/worktree` creates or selects a linked Git checkout, then uses native session switching when available or provides an explicit path/handoff. Each active session gets a different branch and checkout; current uncommitted edits stay in the original one.

[Parallel-session worktree guide](docs/worktrees.md)

## Deliver with sequential agents

```text
/orchestrate Add tenant-scoped invoice CSV export to the existing API and UI.
```

![Backend, frontend, tester, QA, independent reviewer and human run in sequence. Supported findings go through bugfix, then tester and QA again.](docs/assets/readme/delivery.svg)

The main conversation coordinates actual separate agents and inspects each handoff before starting the next. Supported defects trigger **bugfix → tester → QA** within two total repair/review rounds. Inapplicable roles are skipped with a reason; unavailable agents are reported explicitly.

The result includes scoped changes, current-source checks, acceptance coverage, findings and a human review packet. **A human approves the merge.**

[Role responsibilities, tool boundaries and handoffs](docs/sequential-delivery.md)

## Improve skills from real work

```text
/learn Improve bugfix from this project's reviewed failures.
/benchmark bugfix
```

![Real project use leads to reviewed instruction-gap evidence, matched benchmarks, a reviewed update and refreshed reports before the next skill.](docs/assets/readme/learning.svg)

Observations stay distinct from benchmark results. A candidate needs real matched evidence and reviewed promotion; unknown metrics stay unknown, and unexecuted work stays `NOT_RUN`. Private learning records and raw artifacts remain local by default.

`/learn` improves this project's skills. `/foundry-update` updates toolkit infrastructure from the reviewed source checkout while protecting local customizations.

[Learning and benchmarking](docs/project-learning.md) · [Updates and ownership](docs/portable-toolkit.md)

## Explore the local dashboard

![Actual Foundry dashboard preview showing searchable task guides, slash-command examples and copyable prompts.](docs/assets/readme/dashboard.png)

The optional dashboard helps you browse task guides, inspect available skills and copy prompts. It does not start agents or run benchmarks. Daily development stays inside Claude through slash commands.

[Dashboard guide](docs/skill-dashboard.md) · [Handbook](docs/README.md)

## Where things live

| Location | Purpose |
|---|---|
| `.claude/skills/` and `.claude/agents/` | Task instructions and agent roles |
| `.claude/framework/` | Shared procedures, selected profiles and internal helpers |
| `docs/project/` | Your application decisions and project records |
| `docs/` | User guides and component reference |
| `scripts/`, `tests/`, `reports/` | Toolkit maintenance and dated validation evidence |

Normal tasks load relevant instructions, rather than the entire handbook or historical evidence. See [context practices](docs/best-practices/context.md) for keeping requests and handoffs focused.

## Find the right guide

| Situation | Start here |
|---|---|
| First day using Foundry | [Everyday workflow](docs/everyday-work.md) |
| Bring Foundry into an existing team | [Team adoption](docs/team-adoption.md) and [engineering standards](docs/team-engineering-process.md) |
| Customize skills or maintain the installation | [Portable toolkit and ownership](docs/portable-toolkit.md) |
| Prefer a prompt without installation | [Standalone prompt library](docs/prompt-library.md) |
| Start from a clean application workspace | [Clean export](docs/boilerplate.md) |
| Resolve setup or evidence problems | [Troubleshooting](docs/troubleshooting.md) |
| Contribute to the toolkit | [Contributing and checks](CONTRIBUTING.md) |

## Best practices and common mistakes

- Describe one outcome with acceptance criteria; let `/work` recover existing conventions.
- Keep changes small, test important failure paths, and inspect current evidence before merging.
- Use sequential agents for work that benefits from role handoffs; improve one skill at a time from reviewed failures.
- Pin reviewed tool revisions for teams and preview project updates. Keep manifests, secrets and raw learning evidence private.

Avoid broad rewrites for narrow fixes, oversized repeated prompts, bypassing ownership conflicts, and accepting unmeasured quality or token-saving claims.

[Practical examples and what to avoid](docs/best-practices/README.md)

## Scope and trust

Foundry provides workflows and deterministic helpers; actual tool availability, permissions, project checks and human decisions still govern the work. Framework tests do not establish application correctness, and structural scores do not establish measured model quality. Productivity and token improvements require actual project evidence.

[Implementation status](docs/implementation-status.md) · [Security](SECURITY.md) · [MIT license](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Maintainer helper reference](docs/reference/helpers.md)

Copyright © 2026 [Md Tazbirul Haque](https://github.com/tazbirul94). Distributed under the [MIT license](LICENSE.md).
