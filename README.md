# Claude Project Foundry

**A reusable Claude Code automation template for deliberate engineering.**

Clone it, bring your project, and work through requirements, architecture, implementation, testing and review with predefined native skills, hooks and agents. Keep decisions, task state and verification beside the code.

[Start here](docs/automation-template.md) · [Styled handbook](docs/site/index.html) · [Skill dashboard](docs/skill-dashboard/index.html) · [All skill arguments](docs/skill-usage.md) · [MIT license](LICENSE.md)

## Start a clean application

From this source checkout, generate an application-owned workspace. The first command previews; the second writes to an existing empty directory:

```sh
mkdir ../my-application
python3 scripts/create_project.py --target ../my-application --name "My Application"
python3 scripts/create_project.py --target ../my-application --name "My Application" --apply
cd ../my-application
git init
python3 .claude/framework/workspace.py configure --mode new --preset solo
python3 .claude/framework/workspace.py configure --mode new --preset solo --apply
claude
```

Then give Claude the actual project:

```text
/project-kickoff Build a clinic booking platform for receptionists and clinicians.
First slice: create and cancel an appointment with authorization tests.
Preferred stack: .NET and Angular. Ask unresolved design/data questions,
record consequential ADRs, then implement and verify the first slice.
```

These are example requirements, not a preselected business application. Setup creates workspace configuration; kickoff captures your actual product choices. Requirements: Claude Code and Python 3.10+ as `python3`. No npm package, external plugin, MCP server or global installer is required.

## Adopt existing code or work as a team

Keep this full clone when maintaining the framework, or use the [optional local installer](docs/installation.md) to add reviewed native assets to an existing repository. Once the assets are present:

```sh
python3 .claude/framework/workspace.py configure --mode existing --preset team
python3 .claude/framework/workspace.py configure --mode existing --preset team --apply
python3 .claude/framework/workspace.py status
```

Start Claude and use `/codebase-onboarding <scope>`. The existing mode preserves project architecture and avoids new-project initialization. Team mode supplies handoff/review guidance; it does not change branch protection or permissions. [Setup, profiles and rollback](docs/automation-template.md).

## What comes predefined

| Capability | Included components | How to use |
|---|---|---|
| Requirements and choices | `project-kickoff`, `design-interview` | Resolve actual goals, delivery shape, stack, architecture, validation and data sources |
| Design and delivery | `architecture-design`, `backend-scaffold`, `implement-change` | Record decisions and implement small verified slices |
| Testing | `unit-testing`, `integration-testing`, `load-testing`, `performance-testing` | Select meaningful checks and report actual execution |
| Review and collaboration | `iteration-review`, `resolve-conflicts` | Security/claim/MR review, integration plans and conflict resolution |
| Discovery and continuity | `codebase-onboarding`, `project-status` | Adopt existing code and resume from persistent state |
| Automation integration | `n8n-workflow-integration` | Add a reviewed workflow to an existing project |
| Unified bootstrap | `claude-bootstrap` | Explicit discovery, setup, review and bounded improvement modes |
| Framework improvement | `framework-audit` and Skill Lab | Inspect, evaluate and improve skills through bounded candidates |
| Native agents | Read-only `eng-planner`, `eng-reviewer` | Separate material design planning and significant-change review |
| Native hooks | `SessionStart`, narrow `PreToolUse` guard | Setup/resume guidance and reviewed Read/Edit/Write path checks |
| Stack guidance | Twelve selectable profiles | Load relevant guidance; no packages or architecture are silently chosen |

The main Claude session implements. Skills are on-demand instructions; model-directed selection is not a guaranteed scheduler. Explicit `/skill-name` invocations remain available. No agent swarm, blanket permission grants or background self-modification is configured.

## The delivery workflow

```mermaid
flowchart LR
    Requirements --> Decisions --> Plan --> Implement --> Verify --> Review
```

Use `/project-status` to resume, `/design-interview` for unresolved choices, and `/iteration-review` after significant slices. Keep product decisions in `docs/project/` and actual progress in `STATE.md`/`ROADMAP.md`. Framework maintenance history stays under `docs/framework/` and `reports/`.

Shared application checks live in `.claude/framework/gates.json`; ignored `.claude/framework.local.json` can add personal checks with distinct names. Configure actual reviewed argv commands, then preview or explicitly execute them:

```sh
python3 .claude/framework/framework.py gate
python3 .claude/framework/framework.py gate --execute
```

Empty checks report `NOT_CONFIGURED`; framework self-tests do not establish application success. [Quality checks and workflow details](docs/automation-template.md).

## Inspect and improve

```sh
python3 .claude/framework/skill_lab.py scan --apply
python3 .claude/framework/workspace.py status
```

Open [Skill Lab](docs/skill-dashboard/index.html) for the actual skill inventory, structural criteria, observed evaluations, next actions and candidate comparisons. Structural scores and measured behavior remain separate. Use `/framework-audit improvement SKILL_NAME` for at most two isolated candidates; promotion needs evidence, review and explicit apply.

The [handbook](docs/site/index.html), [annotated field notes](docs/cheatsheets/engineering-workflow.md), [project structure](docs/project-structure.md), [ADR guide](docs/adr-guide.md) and [full skill manuals](docs/reference/skills/README.md) explain when to use each component. Generated applications receive their own handbook/runbook and retain the framework MIT notice; their application license is a separate choice.

## Preview the documentation

Run `python3 .claude/framework/serve_docs.py --port 8000`, then open http://localhost:8000/docs/index.html. The preview finds this project independently of the shell directory and serves generated documentation only.

## Qualification and contribution

Local CLI/tooling qualification covers macOS ARM64. Live native/model behavior, real target-stack builds, other operating systems and savings need their own evidence. Inspect native code/settings before workspace trust. Installations, credentials, paid services, global/destructive actions and publication require authorization. This is not a production-readiness certification.

[Current validation](reports/VALIDATION-STATUS.md) · [Contributing](CONTRIBUTING.md) · [Security reporting](SECURITY.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)

GitHub's **Use this template** requires an administrator to enable the repository template setting. Local clone/export use works independently; no remote repository setting is changed by these scripts.
