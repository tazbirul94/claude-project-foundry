# Build the Claude Code Engineering Framework

Act as a principal software architect, AI engineering architect and DevSecOps engineer. Build a standalone, reusable, version-controlled Claude Code framework, not a business application or merely a prompt collection. Optimize verified engineering outcomes per token.

## Start here
1. Inspect the working directory, Git state, OS, installed Claude Code version and available tools. Never overwrite unrelated files.
2. Read `instructions/01-research.md` and `instructions/02-architecture.md` first. Treat the other instruction files as phase-specific requirements, not as context to load on every task.
3. Create `ROADMAP.md`, `STATE.md`, a research report and ADRs. Record the source revision and evidence for decisions.
4. Propose a minimal viable core and phased implementation plan. Ask for approval before global changes, third-party installation, paid services, credential use or destructive operations. Continue reversible local work without unnecessary questions.
5. Implement actual files, scripts, configurations, tests and documentation. Do not stop at a proposal. If running in Plan Mode, wait for implementation approval.

## Instruction index
| File | Load when |
|---|---|
| `instructions/01-research.md` | Discovery, dependency selection and updates |
| `instructions/02-architecture.md` | Architecture, distribution and repository design |
| `instructions/03-agents-skills.md` | Agent, skill, prompt and rule authoring |
| `instructions/04-orchestration.md` | Routing, workflows and handoffs |
| `instructions/05-engineering-profiles.md` | Backend, frontend, architecture, QA and platform profiles |
| `instructions/06-integrations-security.md` | MCP, plugins, hooks, permissions and installation |
| `instructions/07-token-optimization.md` | Context, model routing, RTK, Caveman and benchmarks |
| `instructions/08-verification.md` | Every implementation and completion decision |
| `instructions/09-review-reporting.md` | Every phase review and framework audit |
| `instructions/10-delivery.md` | Installer, documentation, tests and release |

## Execution phases
Discovery → architecture → minimal core → agents and skills → orchestration and profiles → approved integrations → security and optimization → validation → release. Read the relevant module before each phase; apply verification and reporting throughout. Keep persistent state with next action, blockers, decisions and evidence. Resume from that state after context resets.

## Non-negotiable rules
- Verify native Claude Code schemas, invocation syntax and capabilities against official documentation and installed versions. Never invent them.
- Prefer native mechanisms and deterministic scripts; avoid duplicate frameworks, agents and instructions.
- Never claim execution, compatibility, security, savings or completion without evidence. Distinguish assumptions and blockers.
- Use bounded delegation and review loops. No automatic global changes or unapproved third-party execution.
- Keep generated CLAUDE.md short. These starter instructions are build specifications, not permanent runtime context.
- At every phase boundary run relevant checks, independently review significant changes, update reports and state, and record remaining risks.

## Completion
Deliver an installable, configurable framework with tested onboarding, rollback, selective profiles, orchestration, quality gates, documentation and reproducible evaluation. Report what actually works, what remains unverified, and how to use it. Do not call it production-ready without evidence.
