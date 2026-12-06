# Claude Project Foundry

A local engineering toolkit for Claude Code. Add it to a new or existing repository, then describe the task in one sentence. Foundry provides focused implementation, architecture, testing and review workflows with practical standards and evidence for human review.

```text
/work Fix expired-session handling.
/work Add invoice CSV export and enforce tenant access.
/work Review the current changes without editing code.
```

The everyday entry point reads relevant repository context and selects an existing specialist. You supply the outcome and constraints the code cannot reveal. [How `/work` behaves](docs/everyday-work.md)

## Start in your repository

Requires Python 3.10+ and an existing Claude Code installation. Keep one source checkout outside your applications:

```sh
git clone https://github.com/tazbirul94/claude-project-foundry.git
cd claude-project-foundry
python3 scripts/foundry.py setup --target /absolute/path/to/your-repo
python3 scripts/foundry.py setup --target /absolute/path/to/your-repo --apply
```

The first command previews; the second writes the reviewed setup. For a new project, create an empty directory and use the same commands. Setup preserves unrelated work and refuses conflicting files. It adds local skills/helpers and a marked `CLAUDE.md` block; hooks are off by default. No stack, global settings, account or external service is configured.

Open Claude in your application and type `/work` followed by the task. For a new product, describe its users and first usable outcome. Material design choices are clarified before generation; existing services keep their decisions.

[Installation and ownership](docs/installation.md) · [Local customization and updates](docs/portable-toolkit.md) · [New-project clean export](docs/boilerplate.md)

## Prefer copy and paste?

Use the [standalone prompt library](docs/prompt-library.md) without installing Foundry in your application. Start with **work** and change only the task line, or compose the prompt locally:

```sh
python3 scripts/foundry.py prompt --task "Fix expired-session handling"
```

Optional detail stays optional:

```sh
python3 scripts/foundry.py prompt implement --task "Add invoice CSV export" \
  --criteria "Users can export only their own tenant's invoices" \
  --constraints "Preserve the current API"
```

These commands print text; they never call a model. `prompt list` shows the focused alternatives.

## Bugfix, QA and sequential agents

```text
/bugfix Expired sessions return 500 instead of 401.
/qa Check invoice export against tenant isolation and UI acceptance criteria.
/orchestrate Add tenant-scoped invoice CSV export to the API and UI.
```

The orchestrator uses separate backend → frontend → tester → QA agents, with bugfix → tester → QA cycles for supported defects and final independent code review. One agent works at a time, with two total repair rounds and a human review packet. [Roles, permissions and handoffs](docs/sequential-delivery.md)

For copy-and-paste use: `python3 scripts/foundry.py prompt orchestrate --task "Your delivery goal"`.

## What the toolkit covers

| Need | Everyday request or direct specialist |
|---|---|
| Understand code | `/work Explain authentication in this service` or `/codebase-onboarding` |
| Build a new product | `/work Build a booking API for office staff` or `/project-kickoff` |
| Features, fixes and refactors | `/work <task>` or `/implement-change` |
| Architecture and material tradeoffs | `/architecture-design` |
| Unit, integration, load and performance tests | [Testing skills](docs/testing-guide.md) |
| Correctness, security and acceptance review | `/work Review current changes` or `/iteration-review` |
| Resume or checkpoint | `/project-status` or `/session-handover` |
| Improve local skills | [Customization and evaluation](docs/portable-toolkit.md#customize-skills-locally) |

Use actual application checks and inspect the resulting diff. Significant work gets bounded independent review when available and evidence for a human reviewer. Missing review or checks remain explicit; AI does not approve merges. [Team standards and review packets](docs/team-engineering-process.md)

## Improve skills from project use

Meaningful tasks can capture reviewed skill-use evidence locally. A sequential queue processes one skill at a time through frozen baseline/candidate benchmarks, existing promotion gates and refreshed reports. Application bugs are not automatically blamed on instructions; unexecuted benchmarks stay NOT_RUN. [Project-driven learning guide](docs/project-learning.md)

```sh
python3 .claude/framework/learning.py queue
python3 .claude/framework/learning.py report
```

## Check, update or remove

From the application:

```sh
python3 .claude/framework/foundry.py status
```

From your separate source checkout, preview updates before applying:

```sh
python3 scripts/foundry.py update --target /absolute/path/to/your-repo
python3 scripts/foundry.py update --target /absolute/path/to/your-repo --apply
```

Local edits block replacement; omitted profile/hook flags preserve selections. `remove` follows the same preview/`--apply` pattern. Managed operations require the installation's ignored local ownership manifest. Committed skills work for teammates without that manifest; shared upgrades need deliberate maintainer ownership. [Lifecycle details](docs/portable-toolkit.md)

## Explore further

Run `python3 scripts/serve_docs.py --port 8000` and open [localhost:8000](http://127.0.0.1:8000/) for the optional local dashboard and handbook.

[Handbook](docs/README.md) · [All skills](docs/skill-usage.md) · [Team adoption](docs/team-adoption.md) · [Troubleshooting](docs/troubleshooting.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT license](LICENSE.md)

Framework tests qualify the toolkit, not your application's behavior. Native skill routing and improvements in token use or productivity require real-project evaluation; they are not guaranteed by prompt text.
