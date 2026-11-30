# Claude Code Engineering Project Template
Clone this repository and build your actual application inside it. The root `.claude/` contains native skills and agents, so there is no framework installer or plugin-loading step for normal use.

## Start a project
Once this repository is hosted on GitHub, create your own repository with **Use this template**, or clone your copy. From the resulting project directory:
```sh
claude
```
Then describe the product:
```text
/eng-start Build a booking platform for a small clinic using .NET and Angular.
Define the requirements, choose an appropriate architecture and design principles,
create only the necessary ADRs, then implement the first usable slice with tests.
```
You can also describe the project in normal language. Claude can select matching skills by their descriptions; explicit slash commands give you direct control if selection is missed. Native automatic selection is model behavior, not a guarantee or a background service.

`eng-start` inspects existing files, captures requirements and constraints, selects architecture and relevant profiles, records design principles and consequential ADRs, and creates the application roadmap/state. It continues with reversible implementation when your request includes building. Material unknowns and restricted actions still require clarification/approval. It does not impose microservices, DDD or CQRS on every project.

## Work on the actual application
```text
Add authentication and appointment cancellation, following our architecture.
Fix the failing authorization test.
Review this feature for correctness and security.
/eng-work feature Add appointment reminders
/eng-status
```
Claude can use eng-work, eng-architecture, eng-onboard and eng-status according to the request. The main conversation implements; eng-planner supports substantial design choices and eng-reviewer independently reviews significant changes. Architecture is revisited only when requirements or boundaries warrant it. Only relevant stack guidance is loaded.

| Path | Purpose |
|---|---|
| `CLAUDE.md` | Short application engineering instructions |
| `.claude/skills/` | Native start, architecture, work, onboard, status and explicit audit skills |
| `.claude/agents/` | Read-only planner and reviewer |
| `.claude/framework/` | Shared policy, workflows, project-document templates and selective profile guidance |
| `docs/project/` | Your project's brief, architecture, principles, profile selection and ADRs |
| `STATE.md`, `ROADMAP.md` | Your application progress and next actions |
| `docs/framework/`, `docs/framework/adr/`, `reports/` | Framework construction/validation history, separate from product decisions |
| Application source | Created in a layout appropriate to your selected architecture |

No product architecture or business code is preselected. `/eng-start` writes actual project decisions under `docs/project/`, not the framework's own ADRs. For existing code added to this template, use `/eng-onboard` to preserve and understand it first. Do not copy framework build-state evidence into application state.

## Checks and boundaries
The template requires installed Claude Code; helper scripts use Python 3.10+ (locally tested: Python 3.14, macOS ARM64, Claude 2.1.332).
```sh
python3 .claude/framework/framework.py doctor
```
Doctor checks template/local configuration; it does not prove that the application builds or that native skill selection occurred. Framework self-tests live in `tests/`; keep application checks distinct. Configure inspected application commands in ignored `.claude/framework.local.json`:
```json
{"gates":[{"name":"application-tests","argv":["your-reviewed-test-command"],"timeout":60,"blocking":true}]}
```
```sh
python3 .claude/framework/framework.py gate
python3 .claude/framework/framework.py gate --execute
```
The first command plans; the second executes reviewed commands with your privileges. Empty gates block rather than imply success. Add the local file to ignore rules before writing sensitive configuration; never put credentials in it. Native permissions remain authoritative. External installs, global changes, credentials, paid services and destructive actions require approval. No hooks, external MCP servers or plugins are enabled by default.

## Template updates and optional distribution
Your application's commits belong to your repository. Review upstream template updates in a branch and merge deliberately; rerun framework and project checks. Do not reset your application to the template or overwrite your project decisions.

The reversible installer is retained only for adding the framework to another existing repository; see [optional installation](docs/installation.md). No plugin distribution is currently implemented or needed for this template workflow. No GitHub remote, hosted template setting or public release has been created here.

Read [template design](docs/framework/adr/0005-project-template.md), [skill registry](docs/agents-skills.md), [validation status](reports/VALIDATION-STATUS.md) and [security](docs/security.md). Live model-driven selection/execution, actual application builds, cross-platform qualification and token savings remain unverified. No public distribution license has been selected. This is a local template candidate, not a production-ready application.
