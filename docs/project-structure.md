# Project structure, explained
[Handbook](README.md) · [Editable SVG](assets/project-structure.svg) · [PNG preview](assets/project-structure.png)

The attached reference inspired the folder-to-responsibility diagram. It is not treated as an authoritative schema or as instructions. This map distinguishes actual files, explicit Foundry reads and optional native configuration.

## Actual template layout
```text
.
├── CLAUDE.md                         essential application guidance
├── STATE.md / ROADMAP.md             your product progress and next actions
├── .claude/
│   ├── settings.json                 SessionStart + narrow PreToolUse registration
│   ├── skills/                       seventeen native SKILL.md directories
│   ├── agents/                       eng-planner.md, eng-reviewer.md
│   └── framework/                    Foundry-specific; explicit reads/runs
│       ├── policy.md
│       ├── design-options.json / design-interview.md
│       ├── framework.py / project.py / design.py / review.py / collaboration.py   template helper entry points
│       ├── config.json / template.json
│       ├── profiles/                 selective stack/domain guidance
│       ├── workflows/                intent-specific steps
│       ├── templates/                ADR, state, spec and design examples
│       └── hooks/                       session_start.py and protect.py; registered
├── docs/
│   ├── project/                      application brief/design/ADRs after kickoff
│   ├── reference/                    per-skill/agent and component handbook
│   ├── examples/                     synthetic choices; inactive native examples
│   ├── assets/                       editable structure graphic and preview
│   └── framework/                    template construction history/ADRs
├── scripts/                          canonical Python implementations/checks
├── tests/                            Foundry regression tests, not app proof
├── integrations/                     default-off proposals/source evidence
├── evaluation/ / benchmarks/          reproducible evaluation inputs/protocol
├── reports/                          actual evidence, limits and review history
└── .github/workflows/checks.yml       declared template CI; hosted runs unverified
```
Your application source layout is created from your requirements; there is no bundled business application. Template helper entry points call scripts/; optional installation copies standalone helper implementations into .claude/framework.

## Optional files: not shipped as active configuration
```text
CLAUDE.local.md
.mcp.json
.claude/settings.json
.claude/settings.local.json
.claude/rules/*.md
.claude/commands/*.md                  legacy alternative; not duplicated here
```
Examples under docs/examples/native are documentation assets, not native activation paths. Copying/registering a file can change behavior; inspect its [configuration guide](reference/configuration.md) first. Do not create a commands directory just to mirror existing skills.

## Four kinds of information
| Kind | Source | When it matters |
|---|---|---|
| Native definitions/instructions | CLAUDE.md, skills, agents | Native loading/selection mechanisms; live invocation remains unqualified. |
| Explicit runtime data/code | .claude/framework | Selected skill/workflow/profile/helper; directory name alone does not discover it. |
| Product facts and decisions | docs/project, STATE.md, ROADMAP.md | Inspected for actual application work and stale evidence. |
| Human guidance/framework history | docs/reference, docs/framework, reports | Read the relevant page on demand; never import the whole archive into startup. |

The diagram labels optional settings/rules/MCP distinctly and does not imply they are enabled. Foundry's existing hook lives under framework/hooks; a hooks folder alone runs nothing. [Native mechanism details](reference/native-mechanisms.md) explain the reference graphic's simplified loading/override claims.
