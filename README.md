# Claude Project Foundry

A Claude Code project template for building your application from a description, with requirement-driven architecture, design principles, ADRs, implementation workflows and verification.

[Open the styled handbook](docs/site/index.html) · [Build/read documentation](docs/documentation-style.md)

## Use as boilerplate

Keep this full source template, or create a clean application workspace without framework maintenance history:
```sh
mkdir ../my-application
python3 scripts/create_project.py --target ../my-application --name "My Application"
python3 scripts/create_project.py --target ../my-application --name "My Application" --apply
```
Then open Claude in the new directory and use `/project-kickoff` with your actual requirements. All fifteen skills, native hooks, standalone helpers and ADR templates are available; no backend architecture or packages are preselected. See [the complete boilerplate guide](docs/boilerplate.md) for flags, profiles, rollback and GitHub template setup.

## Understand the template

Use the [short engineering workflow cheat sheet](docs/cheatsheets/engineering-workflow.md) for annotated agent/skill/hook recipes. Start with the [complete handbook](docs/README.md), [when-to-use-what guide](docs/when-to-use-what.md), [fifteen skill manuals](docs/reference/skills/README.md) and [component/agent references](docs/reference/native-mechanisms.md).

![Foundry project structure: native definitions, explicit helpers and inactive optional configuration](docs/assets/project-structure.svg)

The [structure guide](docs/project-structure.md) includes an editable SVG, PNG preview and real/optional file map. Human docs stay outside automatic startup context.

## Start building

Clone your copy, or use GitHub's **Use this template** after an administrator enables the template setting. Open Claude Code inside the project:

```sh
cd claude-project-foundry
claude
```

Describe what you want to build:

```text
/project-kickoff Build a booking platform for a small clinic.
Users: receptionists, clinicians and patients.
First slice: create and cancel an appointment, with authorization tests.
Preferred stack: .NET and Angular.
Choose a suitable architecture and design principles, record the necessary
ADRs, then implement the first usable slice. Ask only material questions.
```

The startup skill asks unresolved design questions in small batches, saves actual choices, prepares project records, selects relevant guidance, reasons about architecture and proceeds with authorized implementation. You can also use natural-language prompts; explicit commands remain available if native skill selection is missed. Selection is model-directed and has not been live-qualified here.

## Your day-to-day workflow

| Intent | Prompt or command |
|---|---|
| New application | `/project-kickoff <project description>` |
| Ask architecture/backend/data questions | `/design-interview` |
| Generate a backend slice from confirmed choices | `/backend-scaffold <objective>` |
| Architecture or consequential decision | `/architecture-design <design question>` |
| Feature, fix, refactor or test | `/implement-change <intent> <objective>` or a normal request |
| Existing code | `/codebase-onboarding` |
| Resume/progress | `/project-status` |
| Framework audit | `/framework-audit <area>` |

The main conversation implements. A read-only planner supports substantial choices; an independent read-only reviewer examines significant changes. Established decisions are reused; specialized profiles are read only when relevant.

The [design interview](docs/design-interview.md) offers layered/clean/DDD, CRUD/CQRS, synchronous/events, saga choices, backend stack, validation and dummy/schema/existing entity sources. It keeps these as separate compatible axes, preserves explicit no-validation choices, and requires a pinned supplied schema instead of inventing one.

Project documents and ADRs live in `docs/project/`. Root `STATE.md` and `ROADMAP.md` track your application. Application source layout follows your chosen architecture. Framework construction history is separate under `docs/framework/` and `reports/`.

## Safe project preparation

`/project-kickoff` can use the deterministic initializer. For manual use, write `docs/project-request.json` following `.claude/framework/templates/project/spec.example.json`, then preview:

```sh
python3 .claude/framework/project.py init --spec docs/project-request.json
```

Add `--apply` to write the plan. It creates planning records, replaces only exact pristine state seeds, and refuses conflicting project files. It does not choose architecture, create accepted ADRs or run application commands. Existing projects use `/codebase-onboarding` rather than forced reinitialization.

```sh
python3 .claude/framework/project.py check
python3 .claude/framework/framework.py doctor
```

The project checker validates known config fields, profile availability, document presence and pending initialization markers. It does not judge architectural correctness or prove application tests passed. Doctor inspects template/local configuration. Generated planning documents remain incomplete until the actual decisions are supplied and reviewed.

Configure inspected application checks in ignored `.claude/framework.local.json`; see [project setup](docs/project-setup.md). `gate` previews those commands; `gate --execute` runs them. Empty application checks cannot establish success. The framework's own tests are separate from application verification.

## Requirements and boundaries

Installed Claude Code and Python 3.10+ for helpers. Locally qualified: macOS ARM64, Python 3.14 and Claude Code 2.1.332 CLI/inventory. Live model selection, target-stack builds, other operating systems and token savings remain unverified. The source template registers a SessionStart reminder and narrow Read/Edit/Write path guard after workspace trust; optional managed installs keep hooks opt-in. No external MCP servers or plugins are enabled by default. Global changes, package installation, credentials, paid services and destructive actions require approval.

There is no installer or plugin step for normal template use. Review upstream changes in a branch after your application diverges; preserve application code and decisions. An [optional installer](docs/installation.md) remains available for other existing repositories.

[Design interview](docs/design-interview.md) · [Skill rename guide](docs/skill-migration.md) · [Setup and configuration](docs/project-setup.md) · [Template architecture](docs/framework/adr/0006-project-foundry.md) · [Current validation](reports/VALIDATION-STATUS.md) · [Security](docs/security.md)

This repository is publicly hosted. Its GitHub template flag was off when checked on 2026-12-02; no remote setting was changed here. A distribution license has not been selected. Local checks do not establish production readiness.

See the [clone-to-review walkthrough](docs/walkthroughs/bootstrap-example.md) for automatic project discovery, the requirements interview, runnable sample, iterative security/MR review, ADRs and evidence limits. The source template now registers two local hooks; historical default-off reports describe earlier revisions.

See the [skill argument reference](docs/skill-usage.md) for required/optional inputs, missing-input behavior and minimal/full examples for all fifteen commands.

Add n8n automation to an existing app with [n8n-workflow-integration](docs/reference/skills/n8n-workflow-integration.md). Use [meaningful ADRs](docs/adr-guide.md) for actual idempotency, concurrency/race, recovery, contract and trust decisions.

### Skill evaluation dashboard

Run `python3 .claude/framework/skill_lab.py scan --apply`, then open [the local skill dashboard](docs/skill-dashboard/index.html). Search skills, inspect structural scores, import measured assertion results and review bounded improvement candidates. [Usage and evidence rules](docs/skill-dashboard.md).
