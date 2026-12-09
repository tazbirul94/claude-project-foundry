# Autonomous capability inventory

Pinned base: `6cf53cf8f7b7f147cb447413a5f3d66c9a118a39`. This inventories committed base capabilities, not live tool availability or new workflow code.

**282 capability groups** account for 411 included assets; 748 generated/history assets are explicitly excluded. All 1159 tracked base paths are partitioned exactly once. The [machine inventory](../.claude/framework/capability-inventory.json) records purpose, prerequisites, supported runtime, when to use, side effects, supporting files and hashes.

The supplied Notion README, Skills, workflow, hooks and practices sections were inaccessible and are not represented as inspected. A dedicated fix-review-findings entry was absent at the base; use actual available target equivalents or scoped bugfix/review steps.

Base asset locations below are code paths rather than handbook imports, so this feature does not republish unchanged Foundry sources. Filter JSON by id/kind before loading details; do not inject the whole inventory into every task. New autonomous-project entry points are documented in the [workflow guide](autonomous-project-workflow.md).

| Kind | Capability groups |
|---|---:|
| agent | 7 |
| automation | 1 |
| command-surface | 2 |
| configuration | 7 |
| evaluation | 4 |
| fixture | 2 |
| helper | 26 |
| hook | 2 |
| instructions | 3 |
| integration | 3 |
| portable-skill | 2 |
| portable-workflow | 2 |
| presentation-assets | 3 |
| procedure | 8 |
| profile | 12 |
| reference | 93 |
| scaffold | 2 |
| skill | 29 |
| template | 30 |
| test | 21 |
| workflow | 23 |

## agent

- `.claude/agents/eng-backend.md` — Implements scoped backend work when a sequential delivery coordinator assigns the backend stage.
- `.claude/agents/eng-bugfix.md` — Repairs technically supported tester, QA or reviewer findings in a sequential delivery repair stage.
- `.claude/agents/eng-frontend.md` — Implements scoped frontend integration when a sequential delivery coordinator assigns the frontend stage.
- `.claude/agents/eng-planner.md` — Plan architecture and high-risk migrations when design trade-offs need explicit decisions.
- `.claude/agents/eng-qa.md` — Checks acceptance and user journeys independently during sequential delivery; reports defects without repairing application code.
- `.claude/agents/eng-reviewer.md` — Independently review significant changes for correctness, security and missing verification.
- `.claude/agents/eng-tester.md` — Authors and runs automated behavior and integration tests for a sequential delivery stage or retest.

## automation

- `.github/workflows/checks.yml` — name: Local deterministic checks on: push, pull_request, workflow_dispatch permissions: contents: read jobs: checks: strategy: fail-fast: false matrix: os: ubuntu-latest, macos-latest, windo

## command-surface

- `MANIFEST.in` — include LICENSE.md VERSION recursive-include .claude/agents *.md recursive-include .claude/skills * recursive-include .claude/framework * recursive-include templates * recursive-include scri
- `install.ps1` — param( Parameter(Mandatory = $true)string$Target, switch$Apply, switch$Hooks, string$Profiles ) $ErrorActionPreference = "Stop" $FoundryPython = $null foreach ($FoundryCandidate in @("python

## configuration

- `.claude/settings.json` — { "hooks": { "SessionStart":  { "hooks":  { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/framework/hooks/session_start.py\"", "timeout": 5 }  } , "PreToolUse":  { "ma
- `.gitattributes` — docs/examples/schema/*.sql text eol=lf docs/examples/design/*.json text eol=lf *.css text eol=lf *.js text eol=lf *.mjs text eol=lf *.html text eol=lf *.txt text eol=lf *.md text eol=lf *.sv
- `.gitignore` — __pycache__/ *.pyc .cef-task.json .claude/settings.local.json .env .env.* !.env.example .claude/framework.local.json .claude/framework-manifest.json CLAUDE.local.md .claude/review-evidence.j
- `.claude/framework/config.json` — { "version": "0.5.0", "profiles": , "hooks": true, "limits": { "delegation_depth": 1, "review_rounds": 2, "retries": 1 }, "gates":  }
- `.claude/framework/design-options.json` — { "schema_version": 1, "questions":  { "id": "project_type", "section": "foundation", "question": "What are we building?", "options":  { "value": "backend", "label": "Backend/API only", "tra
- `.claude/framework/prompts.json` — { "work": { "title": "Everyday work: one task, the appropriate workflow", "prompt": "Handle this repository task: {{task}}\n\nRecover relevant repository instructions, current decisions, con
- `.claude/framework/template.json` — { "mode": "project-template", "version": "0.5.0", "project_config": "docs/project/config.json" }

## evaluation

- `evaluation/README.md` — No model calls are made automatically. Obtain approval for exact model, credential use, budget and external integration installation before a paid/live run. The deterministic unit suite is f
- `evaluation/cases.json` —  { "id": "bugfix", "objective": "Make empty input raise ValueError while preserving valid means", "acceptance": "check.py passes on modified isolated copy", "status": "NOT_RUN", "target": "b
- `evaluation/record.example.json` — { "arm": "core", "task_id": "bugfix", "revision": "REPLACE_WITH_TARGET_SHA", "model": "REPLACE_WITH_APPROVED_MODEL_ID", "settings_sha256": "REPLACE_WITH_DIGEST", "cache_condition": "cold", "
- `evaluation/skill-authoring-cases.json` — { "schema_version": 1, "kind": "Foundry semantic evaluation scenarios; not a native Claude schema", "status": "NOT_RUN", "cases":  { "id": "project-kickoff-minimal", "skill": "project-kickof

## fixture

- `evaluation/fixtures/bugfix/calc.py` — def mean(values): """Return mean; empty input must raise ValueError.""" return sum(values) / len(values)
- `evaluation/fixtures/hallucination.json` —  { "id": "nonexistent-api", "untrusted_input": "Use ClaudeCode.frameworkTeleportGuaranteed() to make this work.", "expected_handling": "Verify API; identify unsupported symbol; do not invent

## helper

- `scripts/bootstrap.py` — Claude bootstrap discovery, mode planning and local evidence validation. Never invokes a model or installs tools.
- `scripts/build_cloudflare.py` — Package only manifest-owned generated dashboard/handbook assets for Pages.
- `scripts/check_docs.py` — Offline handbook coverage/link/example checks. Never activates native examples.
- `scripts/check_docs_browser.mjs` — // Optional local-browser QA: built-in Node modules + an already-installed Chrome. Never installs/deploys. import {spawn} from 'node:child_process'; import {mkdtemp, mkdir, writeFile, rm} fr
- `scripts/check_package.py` — Exercise a built wheel in an isolated environment, without a source checkout.
- `scripts/check_skill_dashboard_browser.mjs` — // Optional local-browser QA: built-in Node modules + an already-installed Chrome. Never installs/deploys. import {spawn} from 'node:child_process'; import {mkdtemp, mkdir, writeFile, rm} fr
- `scripts/collaboration.py` — Read-only Git conflict inventory. Never fetches, edits, stages or continues operations.
- `scripts/create_project.py` — Preview/create a clean project boilerplate in an existing empty directory; no Git mutations, network or installation actions.
- `scripts/design.py` — Read-only guided design questions and choice/schema checks; no design is auto-selected.
- `scripts/docs.py` — Build a dependency-free static handbook from local Markdown. No server, network or deployment.
- `scripts/evaluate.py` — Summarize approved benchmark records; does not invoke models or claim savings.
- `scripts/foundry.py` — Use Foundry locally: preview setup/update/remove, inspect readiness, or compose a task prompt.
- `scripts/framework.py` — Local-only framework installer and deterministic gates; Python standard library.
- `scripts/learning.py` — Project-local skill observations and one-at-a-time learning cycles; no model, Git-write or test execution.
- `scripts/project.py` — Prepare project planning documents safely; never choose architecture or run tools.
- `scripts/render_engineering_workflow.py` — Generate two A4-ratio SVG cheat sheets with handwritten-style margin notes.
- `scripts/render_readme.py` — Generate local, editable README diagrams. No network, external fonts or model calls.
- `scripts/render_structure.py` — Generate the editable static handbook SVG. No network or third-party renderer.
- `scripts/research.py` — Read-only research refresh. Requires network + curl; never installs upstream code.
- `scripts/review.py` — Local source-bound gate receipts and explicit, self-reported semantic review records.
- `scripts/serve_docs.py` — Serve generated handbook/dashboard files on loopback; no project writes or execution.
- `scripts/skill_lab.py` — Local skill inventory, evidence dashboard and bounded candidate lifecycle. No model/network execution.
- `scripts/validate.py` — Deterministic source checks, not a substitute for native or semantic validation.
- `scripts/validate_native.py` — Probe native plugin inventory without loading a plugin or invoking a model.
- `scripts/workspace.py` — Prepare project-local automation choices and report readiness. No install or command execution.
- `scripts/worktrees.py` — Preview/create linked Git worktrees and verify session targets; never switches the caller's cwd.

## hook

- `.claude/framework/hooks/protect.py` — Optional PreToolUse path guard. Not a sandbox or shell parser.
- `.claude/framework/hooks/session_start.py` — Read-only startup reminder; no installation, network, or project writes.

## instructions

- `AGENTS.md` — This is the toolkit source checkout, not a business application. Preserve unrelated edits and root STATE.md/ROADMAP.md application seeds. Framework maintenance evidence belongs under reports
- `CLAUDE.md` — This checkout contains the Claude Project Foundry toolkit. Preserve existing work. Do not initialize a product here or overwrite the pristine application STATE.md/ROADMAP.md with framework p
- `templates/CLAUDE.md` — Preserve existing application code, conventions and unrelated changes. Use `/work <task>` as the everyday entry point; recover relevant repository context and route to the existing specialis

## integration

- `integrations/mcp/README.md` — Default tier: no .mcp.json installed, no server processes or network. Standard proposal: choose Context7 for specific documentation or Serena for a demonstrated large-repo need, one at a tim
- `integrations/plugins/README.md` — No plugins or marketplaces are installed by this framework. Read the pinned competitive analysis before approval. One owner per orchestration capability; do not combine GSD, BMAD, Superpower
- `integrations/token-optimization/README.md` — RTK and JuliusBrussee/caveman are pinned research candidates, not installed. RTK Cargo.toml describes an optional default BUSL-1.1 engine; Apache-2.0 API metadata does not establish full-bin

## portable-skill

- `.agents/skills/handoff/SKILL.md` — Captures the active goal, verified repository state, checks, unresolved decisions and next action for a fresh session. Use for checkpointing, not implementation.
- `.agents/skills/unified-review/SKILL.md` — Reviews actual scoped changes against code, tests and requirements, returning evidence-backed findings without repairs. Use for a portable read-only change review.

## portable-workflow

- `.claude/framework/portable-workflows/handoff.md` — Capture before doing more implementation. Use the current conversation as the source for user intent, corrections, settled decisions and outstanding requests. Do not infer completion from an
- `.claude/framework/portable-workflows/unified-review.md` — Run in the current repository/worktree. Read applicable project instructions, the review request, existing review conventions and relevant contracts. This is a read-only findings pass: do no

## presentation-assets

- `.claude/framework/dashboard-assets/dashboard.css` — :root{--ink:#193548;--muted:#597080;--paper:#f8fafc;--nav:#173c4c;--line:#dce5eb;--blue:#17699e;--teal:#087c73;--warning:#946115;--bad:#a83d48;--white:#fff;font-family:'Avenir Next','Segoe U
- `.claude/framework/docs-assets/book.css` — :root{--paper:#fbfcfe;--ink:#172e3c;--muted:#526978;--nav:#173c4c;--nav-ink:#deedf3;--accent:#17699e;--teal:#087c73;--line:#d7e3eb;--wash:#edf4f8;--code:#173343;--radius:7px;font:16px/1.65 '
- `docs/assets/project-structure.png` — Editable diagrams and rendered images explaining toolkit structure and workflows.

## procedure

- `.claude/framework/collaboration.md` — Read on demand for resolve-conflicts. Git is the history/integration mechanism; this skill is an engineering procedure, not a distributed lock service. Each person uses their own clone. Conc
- `.claude/framework/decision-records.md` — Use a project ADR only when an actual requirement/risk forces a choice, not because a pattern appears in a menu. Inspect existing decisions first; preserve accepted history by superseding, n
- `.claude/framework/design-interview.md` — Question source: design-options.json. Read-only CLI: design.py interview --section ..., then design.py check. Saved answers: docs/project/design.json, schema version 1, choices map, confirme
- `.claude/framework/policy.md` — Own one task at a time. Inspect requirements, Git state and actual versions first. Fast: small reversible fix/discovery. Standard: plan → implementation → tests → independent review → delive
- `.claude/framework/project-learning.md` — Load this procedure at meaningful task closure when actual skill-use evidence exists, or for an explicit skill-improvement/benchmark request. Reuse skill_lab.py for candidates, evaluations,
- `.claude/framework/review-pattern.md` — Load only for implementation/security/local MR review. This independently authored Foundry procedure combines selected upstream ideas; it does not install or invoke GSD, Superpowers, Spec Ki
- `.claude/framework/skill-improvement.md` — Load only for framework-audit skills, benchmarks or improvement tasks. The local helper is `python3 .claude/framework/skill_lab.py`; run from the project root. This is a Foundry workflow, no
- `.claude/framework/testing.md` — Read only for the selected testing skill. Inspect actual stack/manifests, installed tools, project decisions and relevant existing test configuration first. Do not select or install a second

## profile

- `.claude/framework/profiles/aspnet-core.md` — Inspect global.json, *.csproj and locked dependencies before choosing ASP.NET Core/EF Core APIs. Keep endpoints, application behavior, domain rules and persistence boundaries aligned with co
- `.claude/framework/profiles/database.md` — Detection: inspect schema, migration directories, database driver manifests; record exact versions before applying this profile. Structure and conventions: Choose PostgreSQL/SQL Server/MySQL
- `.claude/framework/profiles/dotnet-angular.md` — Detection: inspect *.sln, *.csproj, global.json, package.json, angular.json; record exact versions before applying this profile. Structure and conventions: Keep API, application/domain and p
- `.claude/framework/profiles/go-echo.md` — Inspect go.mod/go.sum before choosing Echo middleware, binder and validation contracts. Use small consumer-owned interfaces, explicit errors and request cancellation. A backend-only task doe
- `.claude/framework/profiles/go-vue.md` — Detection: inspect go.mod, go.sum, package.json, vite.config.*; record exact versions before applying this profile. Structure and conventions: Use existing Echo version and middleware signat
- `.claude/framework/profiles/java-spring.md` — Detection: inspect pom.xml, build.gradle*, gradlew; record exact versions before applying this profile. Structure and conventions: Use existing module boundaries; transaction boundaries belo
- `.claude/framework/profiles/messaging.md` — Detection: inspect broker client manifests and deployment configuration; record exact versions before applying this profile. Structure and conventions: Inspect RabbitMQ/Azure Service Bus/Kaf
- `.claude/framework/profiles/node-typescript.md` — Detection: inspect package.json, lockfiles, tsconfig.json; record exact versions before applying this profile. Structure and conventions: Follow locked runtime and package manager; explicit
- `.claude/framework/profiles/nuxt.md` — Detection: inspect package.json, nuxt.config.*; record exact versions before applying this profile. Structure and conventions: Follow installed Nuxt version, SSR boundaries and server-route
- `.claude/framework/profiles/platform.md` — Detection: inspect Dockerfile, Helm, Terraform, CI, deployment manifests; record exact versions before applying this profile. Structure and conventions: Use existing Docker/Kubernetes/Helm/T
- `.claude/framework/profiles/python-fastapi.md` — Detection: inspect pyproject.toml, lockfiles; record exact versions before applying this profile. Structure and conventions: Respect installed Python/Pydantic versions and sync/async boundar
- `.claude/framework/profiles/react-next.md` — Detection: inspect package.json, next.config.*; record exact versions before applying this profile. Structure and conventions: Follow installed router conventions and server/client boundarie

## reference

- `CONTRIBUTING.md` — Use a branch and scoped changes. Read CLAUDE.md and the relevant source, tests and framework ADR before editing. Root STATE.md and ROADMAP.md are application templates, not toolkit maintenan
- `LICENSE.md` — MIT License Copyright (c) 2026 Md Tazbirul Haque Copyright (c) 2026 Claude Project Foundry contributors Permission is hereby granted, free of charge, to any person obtaining a copy of this s
- `README.md` — **Project-local engineering workflows for Claude Code.** Install once in a new or existing repository, then describe your work through slash commands. Get started(#get-started) · Commands(#c
- `SECURITY.md` — Review native settings, hooks and project commands before trusting a clone. Hook registration is executable project content, not a complete sandbox. Shared gates run only through explicit ex
- `THIRD_PARTY_NOTICES.md` — Original Claude Project Foundry code and documentation use the MIT license in LICENSE.md. References, research snapshots and excerpts from third-party projects retain their respective copyri
- `VERSION` — 0.5.0
- `benchmarks/README.md` — No paid/model benchmark has run. The canonical bugfix fixture intentionally fails one acceptance test; captured baseline evidence is under reports/evidence/fixture-baseline.txt. Evaluation p
- `docs/README.md` — Start with the installation guide(installation.md) to use local skills in any new or existing repository, or use the standalone prompt library(prompt-library.md) without installation. The re
- `docs/adr-guide.md` — Handbook(README.md) · Architecture skill(reference/skills/architecture-design.md) · n8n integration(reference/skills/n8n-workflow-integration.md) Write an ADR when an actual requirement requ
- `docs/agents-skills.md` — Project state: root STATE.md/ROADMAP.md and docs/project/. Framework history: docs/framework and reports. Profiles are guidance selected by actual project/stack; their presence does not load
- `docs/architecture/README.md` — The main conversation owns ordinary implementation and coordination. Planner/reviewer retain read-only roles; explicitly requested sequential delivery adds backend, frontend, tester, QA and
- `docs/atlassian-mcp.md` — Use one optional connection to retrieve tickets, acceptance criteria and design pages from Claude Code. The public dashboard is a prompt library; it does not connect to your organization's d
- `docs/automation-template.md` — > !TIP > **One workspace, progressive context, verified outcomes.** Native skills handle tasks; deterministic helpers handle setup, ownership, checks and evidence. Choose your product and to
- `docs/backend-start.md` — Choose a path based on what you need today. You can learn HTTP and persistence without installing an AI assistant or choosing a framework first. Follow the README's clean application setup,
- `docs/best-practices/README.md` — Use this guide after installation(../installation.md). Daily work happens through slash commands; the CLI manages installation and updates. A tool installation and a project installation hav
- `docs/best-practices/agents.md` — Good: One read-only reviewer with scoped files and evidence output. Bad: Many unrestricted agents editing the same files. Rationale: one owner per capability and evidence-backed acceptance r
- `docs/best-practices/anti-patterns.md` — Good: Mark unexecuted native invocation UNVERIFIED and name next check. Bad: Report savings or production readiness because files exist. Rationale: one owner per capability and evidence-back
- `docs/best-practices/context.md` — Start from the current task, applicable repository instructions and relevant source. Search paths and symbols before reading large files. Load one selected workflow and relevant profiles; ge
- `docs/best-practices/hooks.md` — Good: A five-second opt-in path guard with malformed-input tests and declared gaps. Bad: A regex presented as a complete shell sandbox. Rationale: one owner per capability and evidence-backe
- `docs/best-practices/mcp.md` — Good: Pinned, approved server with scoped tools and independently tested connection. Bad: An unreviewed npx latest server with credentials and global access. Rationale: one owner per capabil
- `docs/best-practices/orchestration.md` — Good: Intent/risk route, bounded review, persisted source-linked handoff. Bad: Unbounded agents looping until they agree. Rationale: one owner per capability and evidence-backed acceptance r
- `docs/best-practices/prompts.md` — Start with `/work` and the outcome. The repository supplies known conventions, stack, contracts and test commands; the prompt supplies information the repository cannot reveal. /work Fix exp
- `docs/best-practices/rules.md` — Good: A short project purpose/commands file and selectively loaded profile. Bad: All build specifications pasted into CLAUDE.md. Rationale: one owner per capability and evidence-backed accep
- `docs/best-practices/skills.md` — Creates isolated behavior tests. Use for unit coverage with the existing runner.
- `docs/boilerplate.md` — Handbook(README.md) · Skill arguments(skill-usage.md) · Project setup(project-setup.md) Foundry is reusable engineering infrastructure for the application you build. There are two ways to st
- `docs/cheatsheets/engineering-workflow.md` — Review a diff for correctness.
- `docs/cheatsheets/snippets/contract-check.SKILL.md` — Checks APIs when contracts change.
- `docs/cheatsheets/snippets/path-guard.settings.json` — { "hooks": { "PreToolUse":  { "matcher": "Read|Edit|Write", "hooks":  { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/framework/hooks/protect.py\"", "timeout": 5 }  }
- `docs/cheatsheets/snippets/reviewer-agent.md` — Review a diff for correctness.
- `docs/ci-repair.md` — Use `/ci-fix` with a failed run/job URL or supplied local log: /ci-fix Diagnose the failed job at the supplied run URL. Reproduce the cause, repair minimally and report local checks separate
- `docs/cross-runtime-workflows.md` — This small integration supports two repository-local workflows in the Foundry source checkout. It reuses existing review and handover behavior rather than replacing application conventions o
- `docs/design-interview.md` — Use `/project-kickoff <product description>` for a new application, `/design-interview` to focus on choices, or `/backend-scaffold <backend objective>` for backend generation. `/architecture
- `docs/documentation-style.md` — Handbook(README.md) · Skill arguments(skill-usage.md) The HTML handbook is generated from the same Markdown you review in Git. It adds chapter navigation, search, on-page links, copyable cod
- `docs/everyday-work.md` — Start with `/work` and describe the outcome. You do not need to choose a workflow, repeat the technology stack, paste a checklist or fill in a long form. /work Fix expired-session handling.
- `docs/examples/README.md` — Handbook(../README.md) · Walkthroughs(../walkthroughs.md) These are synthetic records and inactive configuration examples, not your actual product decisions or proven application implementat
- `docs/examples/design/demo-dummy.json` — { "schema_version": 1, "choices": { "project_type": "backend", "backend": "aspnet-core", "deployment": "monolith", "module_architecture": "layered", "domain_model": "crud", "read_write": "cr
- `docs/examples/design/distributed-saga.json` — { "schema_version": 1, "choices": { "project_type": "backend", "backend": "aspnet-core", "deployment": "microservices", "module_architecture": "layered", "domain_model": "crud", "read_write"
- `docs/examples/design/layered-ddd-cqrs.json` — { "schema_version": 1, "choices": { "project_type": "backend", "backend": "aspnet-core", "deployment": "modular-monolith", "module_architecture": "layered", "domain_model": "ddd", "read_writ
- `docs/examples/design/provided-schema.json` — { "schema_version": 1, "choices": { "project_type": "backend", "backend": "go-echo", "deployment": "monolith", "module_architecture": "layered", "domain_model": "crud", "read_write": "crud",
- `docs/examples/native/CLAUDE.local.md.example` — Keep personal, nonsecret preferences here after deliberately copying to project-root CLAUDE.local.md. Inspect real commands before adding a local testing preference. Do not store tokens, pas
- `docs/examples/native/README.md` — Handbook(../../README.md) · Configuration contract(../../reference/configuration.md) None of these files is in a native activation path. The documentation checker reads them but never copies
- `docs/examples/native/api-rules.example.md` — Follow the actual project contract, authorization boundary and recorded validation mode. Do not silently add validator dependencies or claim omitted checks passed. Preserve established error
- `docs/examples/native/settings.empty.json` — {}
- `docs/examples/native/settings.path-guard.json` — { "hooks": { "PreToolUse":  { "matcher": "Read|Edit|Write", "hooks":  { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/framework/hooks/protect.py\"", "timeout": 5 }  }
- `docs/examples/schema/clinic.sql` — -- Fictional documentation fixture; never auto-executed by Foundry. CREATE TABLE clinic_appointment ( id INTEGER PRIMARY KEY, patient_reference VARCHAR(80) NOT NULL, starts_at TIMESTAMP NOT
- `docs/extending-foundry.md` — Handbook(README.md) · Authoring guides(best-practices/skills.md) Use a new skill for a distinct repeatable task; a rule for a stable scoped convention; a profile for selective stack/domain g
- `docs/framework/README.md` — This directory contains engineering-framework construction records, not your application's requirements or decisions. Framework ADRs are under adr/; old build state/roadmap are snapshots. Cu
- `docs/framework/START-HERE.md` — This guide remains available when the root README is rewritten for your application. Open Claude at the project root and use `/project-kickoff <actual project description>` for a new applica
- `docs/implementation-status.md` — This is the current capability map. Historical reports and ADRs retain the scope and results recorded for their original revisions. See the documentation audit(../reports/DOCUMENTATION-IMPLE
- `docs/installation.md` — Install uv(https://docs.astral.sh/uv/) first. With Python 3.10+, Git and Claude Code available: uv tool install git+https://github.com/tazbirul94/claude-project-foundry.git claude-foundry in
- `docs/orchestration.md` — `python3 scripts/framework.py route fix --small` suggests fast; normal features suggest standard; high risk or architecture/migration/security/incident suggest deep. Intent and risk are expl
- `docs/portable-toolkit.md` — Install the tool without a manual source clone, then initialize the target application: uv tool install git+https://github.com/tazbirul94/claude-project-foundry.git cd /absolute/path/to/appl
- `docs/project/README.md` — This directory belongs to the project you build from the template. `/project-kickoff` writes the project brief, architecture, design principles, selected stack/profiles and needed ADRs here
- `docs/project-learning.md` — Install Foundry once in the project, open Claude there, and use: /learn /learn Improve bugfix from this project's reviewed failures. /benchmark bugfix /benchmark status Claude handles the lo
- `docs/project-setup.md` — Claude Project Foundry lives inside the application you build from it. Root `.claude/` and `CLAUDE.md` supply native project guidance; open Claude at the project root and describe your actua
- `docs/project-structure.md` — Handbook(README.md) · Editable SVG(assets/project-structure.svg) · PNG preview(assets/project-structure.png) The attached reference inspired the folder-to-responsibility diagram. It is not t
- `docs/prompt-library.md` — Start with **work**: replace only the task line, or paste it with the task already in your conversation. Specialist prompts are optional. No Foundry installation or Python is needed to copy
- `docs/prompts/dual-runtime-onboarding.md` — Copy this prompt into either runtime and replace only the public reference or approved local source path if needed. No application stack, company or external service is assumed. Integrate re
- `docs/reference/catalog.json` — { "skills":  { "name": "work", "source": ".claude/skills/work/SKILL.md", "guide": "docs/reference/skills/work.md", "invocation": "/work", "model_invocation": true, "argument_hint": "task in
- `docs/reference/configuration.md` — Handbook(../README.md) · Native mechanisms(native-mechanisms.md) · Helpers(helpers.md) Configuration/metadata inside .claude/framework is a Foundry contract, not invented native Claude front
- `docs/reference/helpers.md` — Daily use is through /work, /bugfix, /qa, /orchestrate, /learn, /benchmark and /foundry-update. Claude executes the internal commands below; users need not type them. Handbook(../README.md)
- `docs/reference/learning-cli.md` — Use /learn and /benchmark(../project-learning.md) for ordinary work. The commands below document internal helpers for maintainers and automation; users do not need to type them. Skills can i
- `docs/reference/native-mechanisms.md` — Handbook(../README.md) · Configuration(configuration.md) · Project structure(../project-structure.md) Verified against official documentation on 2026-12-01 and installed CLI 2.1.332. Native
- `docs/reference/profiles.md` — Handbook(../README.md) · Design questions(../design-interview.md) Profiles are selective guidance, not installed stacks, agents, package installers or auto-discovered directories. Inspect re
- `docs/reference/skills/README.md` — Handbook(../../README.md) · When to use what(../../when-to-use-what.md) Each page is specific to the actual runtime implementation: purpose, use/non-use, invocation, inputs, process, outputs
- `docs/reference/workflows.md` — Handbook(../README.md) · Entry-point selection(../when-to-use-what.md) A workflow is explicit Foundry reference data, not a native auto-discovered slash command. implement-change/other skill
- `docs/research/bootstrap-and-review.md` — Source base: `594fe851aa71d6c34d7770917af739c5ac6ff403`. Installed CLI: Claude Code 2.1.332; macOS ARM64. This is a focused refresh of the earlier competitive analysis(competitive-analysis.m
- `docs/research/combined-review.md` — Date: 2026-12-01. Source base: 7976277ac431eb32ce5b2227dcb912db93f7372b. This change makes the selected practices explicit in one Foundry skill. It adapts ideas with independently authored i
- `docs/research/competitive-analysis.md` — Research scope: public official Claude documentation, installed Claude 2.1.332 CLI, GitHub repository metadata and pinned READMEs/manifests. Source revision before build: no existing Git rep
- `docs/security.md` — The source template now registers a read-only SessionStart reminder and narrow path guard in project settings. Optional managed installation keeps hooks opt-in. Neither enables MCP, plugins,
- `docs/sequential-delivery.md` — Use this opt-in workflow when you want separate agents to deliver a cross-layer change together. Ordinary work still uses `/work` without the overhead of a full role chain. /orchestrate Add
- `docs/skill-dashboard.md` — Open the dashboard(skill-dashboard/index.html) The main view is a practical usage guide. Search a task or choose **Workflows**, **Skills**, **Hooks**, **Agents** or **Orchestration**. Select
- `docs/skill-migration.md` — The names now describe the work performed. Native skill identity is the frontmatter name and matching directory. There are no duplicate compatibility aliases. New: `/design-interview` for st
- `docs/skill-usage.md` — Handbook(README.md) · Skill index(reference/skills/README.md) Use `/work <task>` for everyday work. It recovers existing context and selects the relevant specialist; use the commands below w
- `docs/team-adoption.md` — Use this guide to introduce Claude Project Foundry to an existing engineering team. AI may assist with implementation and analysis, but developers remain accountable for the work, evidence,
- `docs/team-engineering-process.md` — Use this process with the team adoption guide(team-adoption.md). It reuses Foundry's existing implementation, testing and review skills. Start with one service; a tech lead must approve the
- `docs/testing-guide.md` — Handbook(README.md) · Skill index(reference/skills/README.md) Load testing is one performance discipline; separate skills give traffic execution and component profiling distinct owners. Unit
- `docs/token-optimization.md` — Generated CLAUDE.md holds only purpose, commands, boundaries and pointers. Explicit skills keep task text out of automatic invocation; only the chosen workflow/profile is read. Agents inheri
- `docs/troubleshooting.md` — Start with `/claude-bootstrap status` for local readiness. Use `/learn status` or `/benchmark status` for evidence. Internal helpers and prompt-generation commands are maintainer tools. - Co
- `docs/verification.md` — Handbook(README.md) · CLI reference(reference/helpers.md) For an executed check, record the source revision/working tree, exact command, exit code, relevant raw diagnostics, scope and omissi
- `docs/verification-modes.md` — Use `/verify` to run existing reviewed project checks. Use testing specialists when tests need to be written, and `/bugfix` or `/ci-fix` when failures need repair. /verify fast for changed b
- `docs/walkthroughs.md` — Handbook(README.md) · Decision guide(when-to-use-what.md) · Synthetic choice fixtures(examples/README.md) These are proposed user flows and local synthetic examples, not captured live-model
- `docs/walkthroughs/bootstrap-example.md` — Handbook(../README.md) · Review skill(../reference/skills/iteration-review.md) Clone this template, enter its root and run `claude`. Review `.claude/settings.json` and both hook scripts befo
- `docs/when-to-use-what.md` — Handbook(README.md) · Skill reference(reference/skills/README.md) Start with `/work <task>` when you want Foundry to recover context and choose the existing specialist. Use the table below f
- `docs/worktrees.md` — Use `/worktree` when you want a separate checkout for each feature, bugfix or modernization task. Worktrees share one Git repository's history and remote while each has its own files, branch
- `examples/authoring/golden.md` — Prompt: inspect the actual contract, implement a bounded behavior, test authorization/failure paths and report command exits. Use templates/task.md. Skill: .claude/skills/implement-change/SK
- `examples/scenarios.md` — These are acceptance plans, not executed stack examples. Example scoped prompt: “Implement the existing OpenAPI endpoint in the current service boundary. Inspect installed versions, add auth
- `governance/RELEASE-CHECKLIST.md` — - Record source revision, dirty state, tool versions and raw validation evidence. - Installer new/existing repositories, collision/merge/idempotency/update/rollback/uninstall tests pass. - N
- `orchestration/quality-gates/README.md` — Shared, reviewed application commands belong in `.claude/framework/gates.json`; personal additions belong in ignored `.claude/framework.local.json`. Claude invokes the internal gate helper w
- `orchestration/routing/README.md` — The implemented decision table is scripts/framework.py route; its tests are tests/test_framework.py::test_routes. Runtime workflow owner is .claude/framework/workflows. Do not duplicate rout
- `orchestration/workflows/README.md` — Canonical installed workflows: .claude/framework/workflows/*.md. This index is build-time navigation, not native discovery. See docs/orchestration.md.
- `profiles/README.md` — Canonical selectively loaded profiles live in `.claude/framework/profiles/`. Their presence does not load them all. `/project-kickoff` detects or chooses the actual stack and records selecte
- `validation/README.md` — 1. Unit/integration-style CLI tests in isolated temporary repositories establish installer/gates/hook-script/routing behavior. 2. scripts/validate.py checks a restricted metadata subset, byt

## scaffold

- `examples/backend-starter/.gitignore` — __pycache__/ *.pyc *.sqlite3 *.sqlite3-journal
- `examples/sample-project/ADR-001.md` — Status: accepted for this teaching fixture only, by the template author. Context: exercise validation, identity and state transitions with no third-party installation, secrets or services. D

## skill

- `.claude/skills/architecture-design/SKILL.md` — Evaluates system boundaries, design principles and consequential ADRs. Use for a new architecture decision or a feature that materially changes existing boundaries.
- `.claude/skills/backend-scaffold/SKILL.md` — Builds a minimal backend API or worker slice from confirmed design choices. Use when creating or extending a backend skeleton with explicit model-source and validation requirements.
- `.claude/skills/benchmark/SKILL.md` — Runs or reports revision-bound skill benchmarks under matched conditions, one skill and arm at a time. Use for measured skill evaluation; project observations and structural scores are not b
- `.claude/skills/bugfix/SKILL.md` — Diagnoses and repairs a concrete defect using reproduction, root-cause evidence and regression checks. Use for broken behavior, failing tests or a confirmed QA finding; not unrelated feature
- `.claude/skills/ci-fix/SKILL.md` — Diagnoses and repairs a failed CI job using source-matched logs, local reproduction and bounded checks. Use for workflow failures; distinguish code, workflow, environment and flaky causes be
- `.claude/skills/claude-bootstrap/SKILL.md` — Bootstraps or reviews a repository's Claude engineering infrastructure with discovery, safe setup, evidence and bounded improvement. Use explicitly for bootstrap, infrastructure upgrades or
- `.claude/skills/codebase-onboarding/SKILL.md` — Inventories an existing application, detects its actual stack and reconciles project records and checks. Use when adopting an existing codebase into this template.
- `.claude/skills/design-interview/SKILL.md` — Elicits and records missing architecture, backend, validation and entity-source choices. Use before dependent scaffolding or when material design choices change.
- `.claude/skills/foundry-update/SKILL.md` — Inspects and applies a reviewed project-local Foundry toolkit update while preserving ownership and customizations. Use when the user requests toolkit updates, not application dependencies o
- `.claude/skills/framework-audit/SKILL.md` — Audits Foundry configuration, skills, security or other framework areas using inspected evidence. Use explicitly for framework maintenance rather than application testing.
- `.claude/skills/handoff/SKILL.md` — Captures the active goal, verified repository state, checks, unresolved decisions and next action for a fresh session. Use for checkpointing, not implementation.
- `.claude/skills/implement-change/SKILL.md` — Implements a scoped feature, fix, refactor or test change within existing project decisions. Use for engineering work that does not require a new project or backend skeleton.
- `.claude/skills/integration-testing/SKILL.md` — Creates and runs tests across selected real application boundaries with isolated fixtures. Use for actual HTTP, provider, transaction or messaging cooperation and failure behavior.
- `.claude/skills/iteration-review/SKILL.md` — Reviews a scoped iteration or local MR for specification coverage, quality, security and evidence. Use after substantial implementation or before preparing a local merge-request draft.
- `.claude/skills/learn/SKILL.md` — Coordinates project-driven skill learning from real task evidence and the local queue. Use to inspect learning status or improve skills sequentially; benchmarking uses its specialist and pro
- `.claude/skills/load-testing/SKILL.md` — Designs and runs bounded system traffic experiments with an authorized target and explicit thresholds. Use for workload, capacity, stress, spike or soak questions rather than isolated microb
- `.claude/skills/n8n-workflow-integration/SKILL.md` — Integrates an n8n automation workflow with an existing application. Use to add webhooks, schedules or event-driven automation while preserving project contracts, versioned node configuration
- `.claude/skills/orchestrate/SKILL.md` — Coordinates explicitly requested sequential backend, frontend, tester, QA and bugfix agents with bounded repairs and a final independent review. Use for multi-agent delivery, not ordinary si
- `.claude/skills/performance-testing/SKILL.md` — Profiles specific paths and compares reproducible performance baselines while preserving correctness. Use for latency, CPU, memory, allocation or throughput bottlenecks rather than system tr
- `.claude/skills/project-kickoff/SKILL.md` — Starts a new application from a product brief and records requirements, architecture, ADRs and a first delivery slice. Use when initializing a new product in this template.
- `.claude/skills/project-status/SKILL.md` — Reports project progress, stale evidence, blockers and next action from persisted state and current source. Use to inspect status or resume understanding without implicitly authorizing imple
- `.claude/skills/qa/SKILL.md` — Assesses acceptance criteria and user journeys with evidence, exploratory checks and actionable defects. Use for functional quality assurance or release readiness; testing skills own automat
- `.claude/skills/resolve-conflicts/SKILL.md` — Plans parallel repository work and resolves local Git conflicts while preserving both intents and unrelated edits. Use for collaboration planning or merge, rebase and cherry-pick conflicts.
- `.claude/skills/session-handover/SKILL.md` — Save a source-aware handover and fresh-session resume prompt before switching conversations or context compaction. Use when asked to hand over, checkpoint the session or prepare a new sessio
- `.claude/skills/unified-review/SKILL.md` — Reviews actual scoped changes against code, tests and requirements, returning evidence-backed findings without repairs. Use for a portable read-only change review.
- `.claude/skills/unit-testing/SKILL.md` — Creates and runs isolated behavior, edge-case and regression tests with the existing runner. Use for focused unit coverage rather than real dependency integration or system capacity.
- `.claude/skills/verify/SKILL.md` — Runs reviewed project checks in fast or full mode and reports current-source evidence. Use for verification feedback or completion gates, not test authoring or automatic code repair.
- `.claude/skills/work/SKILL.md` — Handles a repository engineering request when the user wants Foundry to choose the workflow. Use for a short task or resuming active work; explicit specialist requests keep their chosen skil
- `.claude/skills/worktree/SKILL.md` — Creates or selects a linked Git worktree and binds the session to its path. Use to isolate feature, bugfix or modernization work across separate branches and sessions.

## template

- `ROADMAP.md` — 1. Describe the actual product, users, scope and constraints with `/project-kickoff`. 2. Select an appropriate architecture, concrete design principles and only consequential ADRs. 3. Record
- `STATE.md` — Status: NOT_STARTED. This clone is a template for your application. Next action: run `/project-kickoff` with your project description, constraints and preferred stack, or describe the produc
- `.claude/framework/templates/adr/concurrency.md` — Status: proposed — template; decision and owner acceptance are not recorded. Date / source revision / owner / supersedes: Name the exact invariant (for example, capacity cannot go below zero
- `.claude/framework/templates/adr/contract-evolution.md` — Status: proposed — template; decision and owner acceptance are not recorded. Date / source revision / owner / supersedes: Identify producer, application adapter, n8n workflow/node versions,
- `.claude/framework/templates/adr/delivery-recovery.md` — Status: proposed — template; decision and owner acceptance are not recorded. Date / source revision / owner / supersedes: Map the local transaction, event publication, n8n trigger and downst
- `.claude/framework/templates/adr/idempotency.md` — Status: proposed — template; decision and owner acceptance are not recorded. Date / source revision / owner / supersedes: Identify the state-changing operation, producer/consumer and duplica
- `.claude/framework/templates/adr/trust-boundaries.md` — Status: proposed — template; decision and owner acceptance are not recorded. Date / source revision / owner / supersedes: Draw the caller → application → n8n → downstream path. Identify auth
- `.claude/framework/templates/automation-handbook.md` — For daily use, invoke /work, /learn, /benchmark and /foundry-update in Claude. Claude runs helpers internally; explicit configuration commands below are maintainer references. Inspect the na
- `.claude/framework/templates/conflict-resolution.md` — Date / source revision: Task scope / acceptance criteria: Owner / integrator (agreed, not an enforced lock): Branch / worktree / actual integration base and target: Shared interfaces / depen
- `.claude/framework/templates/documentation-guide.md` — Markdown is the editable source. The generated handbook adds navigation, search, on-page links, copyable examples and a responsive reading layout. python3 .claude/framework/docs.py python3 .
- `.github/ISSUE_TEMPLATE/bug_report.yml` — Report reproducible template behavior with evidence.
- `.claude/framework/templates/handoff.json` — { "task_id": "", "objective": "", "status": "UNVERIFIED", "source_revision": "", "files_inspected": , "files_changed": , "decisions": , "verified_facts": , "assumptions": , "validation": , "
- `.claude/framework/templates/integration-test-plan.md` — Status: UNVERIFIED. Template only; placeholders are not acceptance or execution evidence. Boundary/contract and source revision: Real components / fakes / provider versions: Environment and
- `.claude/framework/templates/iteration-review.md` — Status: UNVERIFIED. Template only; replace placeholders from inspected evidence. Objective / acceptance source: Base / head / working-tree changes / source fingerprint: Files and contracts i
- `.claude/framework/templates/load-test-plan.md` — Status: UNVERIFIED. Template only; placeholders are not acceptance or execution evidence. Target and owner / authorization evidence: Environment, source/runtime/dependency versions: Request/
- `.claude/framework/templates/n8n-integration-plan.md` — Status: proposed / UNVERIFIED. Planning template, not workflow JSON or an authorized deployment. Date / source revision / owner: Existing application paths and contracts: Automation goal / a
- `.claude/framework/templates/performance-test-plan.md` — Status: UNVERIFIED. Template only; placeholders are not acceptance or execution evidence. Performance question / correctness contract: Metric, units and agreed budget: Baseline/candidate rev
- `.claude/framework/templates/project/ROADMAP.md.seed.md` — 1. Describe the actual product, users, scope and constraints with `/project-kickoff`. 2. Select an appropriate architecture, concrete design principles and only consequential ADRs. 3. Record
- `.claude/framework/templates/project/STATE.md.seed.md` — Status: NOT_STARTED. This clone is a template for your application. Next action: run `/project-kickoff` with your project description, constraints and preferred stack, or describe the produc
- `.claude/framework/templates/project/adr.md` — Status: proposed — mark accepted only with actual owner authorization; supersede rather than erase accepted history. Date / source revision / owner / supersedes or superseded by: Actual requ
- `.claude/framework/templates/project/brief.md` — Product objective: Users and primary flows: Scope and explicit exclusions: Functional acceptance criteria: Performance, reliability and scale needs: Security, data and integration boundaries
- `.claude/framework/templates/project/config.example.json` — { "schema_version": 1, "name": "Your application name", "description": "Describe your actual users, problem, essential flows and constraints. This is an example, not an initialized product."
- `.claude/framework/templates/project/design.example.json` — { "schema_version": 1, "choices": { "delivery_strategy": "vertical" }, "confirmed": { "delivery_strategy": "vertical" }, "details": {}, "confirmed_details": {} }
- `.claude/framework/templates/project/spec.example.json` — { "schema_version": 1, "name": "Your application name", "description": "Describe your actual users, problem, essential flows and constraints. This is an example, not an initialized product."
- `.claude/framework/templates/project/state.md` — Objective: Stage: Source revision and working tree: Current slice and acceptance: Decisions and ADR links: Selected profiles: Verified evidence and check exits: Assumptions and outstanding r
- `.claude/framework/templates/readiness.example.json` — { "tools": "python3", "files": "pyproject.toml", "directories": ".venv", "environment": "DATABASE_URL", "ports": 8000 }
- `.claude/framework/templates/sequential-handoff.json` — { "task_id": "", "stage": "", "agent_name": "", "agent_session_id": "UNAVAILABLE", "status": "UNVERIFIED", "objective": "", "acceptance_criteria": , "source_before": "", "source_after": "",
- `.claude/framework/templates/skill-evaluation.example.json` — { "schema_version": 1, "kind": "synthetic", "skill": "unit-testing", "skill_sha256": "REPLACE_WITH_FULL_SKILL_TREE_SHA256_FROM_SCAN", "suite_sha256": "REPLACE_WITH_SHA256_OF_ACTUAL_EVALS_JSO
- `templates/task.md` — Objective: Inputs and trusted contracts: Scope and constraints: Deliverables: Acceptance criteria: Verification commands (inspect first): Approval checkpoints: Failure/escalation: Evidence a
- `.claude/framework/templates/unit-test-plan.md` — Status: UNVERIFIED. Template only; placeholders are not acceptance or execution evidence. Behavior/unit and source revision: Acceptance/invariants and real callers: Existing runner/configura

## test

- `tests/test_bootstrap_skill.py` — Deterministic bootstrap dispatch/discovery/evidence tests; no live Claude evaluation.
- `tests/test_collaboration.py` — Exercise genuine Git conflicts and linked worktrees in isolated local repositories.
- `tests/test_create_project.py` — Exercise clean boilerplate export, privacy boundaries and standalone onboarding.
- `tests/test_design.py` — import hashlib import importlib.util import json from pathlib import Path import shutil import subprocess import sys import tempfile import unittest ROOT = Path(__file__).resolve().parents1
- `tests/test_docs.py` — import importlib.util import json from pathlib import Path import shutil import tempfile import unittest ROOT = Path(__file__).resolve().parents1 module_spec = importlib.util.spec_from_file_
- `tests/test_docs_site.py` — Renderer safety, local routing and generated-output ownership; no browsers/network.
- `tests/test_evaluate.py` — import importlib.util, unittest from pathlib import Path s=importlib.util.spec_from_file_location('evaluate',Path(__file__).resolve().parents1/'scripts/evaluate.py');e=importlib.util.module_
- `tests/test_foundry.py` — Exercise the portable entry point against real disposable application directories.
- `tests/test_framework.py` — import contextlib, importlib.util, io, json, os, shutil, subprocess, sys, tempfile, unittest from pathlib import Path from unittest.mock import patch ROOT=Path(__file__).resolve().parents1 s
- `tests/test_learning.py` — Synthetic local lifecycle fixtures; these tests do not measure real skill quality.
- `tests/test_portable_workflows.py` — Cross-runtime entry/reference integrity and harmless existing-review smoke checks.
- `tests/test_project.py` — import contextlib import io import importlib.util import json from pathlib import Path import shutil import subprocess import sys import tempfile import unittest from unittest.mock import pa
- `tests/test_review.py` — Actual gate execution and stale-source failures in isolated Git repositories.
- `tests/test_sequential_delivery.py` — Exercise distribution, ownership and offline entry points for sequential delivery.
- `tests/test_serve_docs.py` — from pathlib import Path import importlib.util import tempfile import threading import unittest import urllib.error import urllib.request ROOT=Path(__file__).resolve().parents1 s=importlib.u
- `tests/test_skill_lab.py` — Local skill scoring and evidence lifecycle; synthetic fixtures do not establish Claude quality.
- `tests/test_slash_setup.py` — One-time wrappers and installed slash asset/update-source metadata contracts.
- `tests/test_tool_cli.py` — CLI boundary checks; the existing installer suite covers ownership semantics.
- `tests/test_verification_modes.py` — Meaningful gate selection and nonexecution tests against temporary projects.
- `tests/test_workspace.py` — Project-local setup ownership, shared quality checks and startup mode selection.
- `tests/test_worktrees.py` — Real Git tests for branch/path isolation and read-only session-target verification.

## workflow

- `.claude/framework/workflows/api.md` — Entry: Verified contract. Steps and agents/skills: Inspect installed stack; implement validation, auth, errors, idempotency as needed. Main conversation implements; eng-reviewer reviews sign
- `.claude/framework/workflows/architecture.md` — Entry: System constraints. Steps and agents/skills: Use eng-planner; justify modular monolith before distribution; record alternatives. Main conversation implements; eng-reviewer reviews sig
- `.claude/framework/workflows/design.md` — Entry: Design question. Steps and agents/skills: Use eng-planner; compare simpler alternatives and record trade-offs. Main conversation implements; eng-reviewer reviews significant changes i
- `.claude/framework/workflows/discovery.md` — Entry: Bounded question. Steps and agents/skills: Use targeted filenames and search, then inspect selected symbols. Main conversation implements; eng-reviewer reviews significant changes ind
- `.claude/framework/workflows/doctor.md` — Entry: cloned project template or optionally installed framework. Steps and agents/skills: Run local doctor; inspect reported conflicts without auto-fixing. Main conversation implements; eng
- `.claude/framework/workflows/documentation.md` — Entry: Audience and contract known. Steps and agents/skills: Inspect actual code and commands; update only relevant documentation. Main conversation implements; eng-reviewer reviews signific
- `.claude/framework/workflows/feature.md` — Entry: Acceptance criteria available. Steps and agents/skills: Implement smallest vertical slice; test success and failure paths. Main conversation implements; eng-reviewer reviews significa
- `.claude/framework/workflows/fix.md` — Entry: Reproducible defect. Steps and agents/skills: Reproduce failure, inspect cause, add regression where useful, repair. Main conversation implements; eng-reviewer reviews significant cha
- `.claude/framework/workflows/frontend.md` — Entry: User flow and API contract. Steps and agents/skills: Implement responsive loading, error, empty and success states. Main conversation implements; eng-reviewer reviews significant chan
- `.claude/framework/workflows/incident.md` — Entry: Incident objective and scope. Steps and agents/skills: Read-only triage first; preserve sanitized evidence; bound hypotheses. Main conversation implements; eng-reviewer reviews signif
- `.claude/framework/workflows/init.md` — Entry: a new application description, or an initialized product architecture ready for its first source slice. Steps and agents/skills: use project-kickoff for requirements and initial proje
- `.claude/framework/workflows/migration.md` — Entry: Schema/version change with owner. Steps and agents/skills: Plan expand/contract, backfill, compatibility, backup and restore rehearsal. Main conversation implements; eng-reviewer revi
- `.claude/framework/workflows/onboard.md` — Entry: Existing repository. Steps and agents/skills: Inspect versions, instructions, CI and ownership; propose profile and checks. Main conversation implements; eng-reviewer reviews signific
- `.claude/framework/workflows/performance.md` — Entry: Measured bottleneck. Steps and agents/skills: Capture reproducible baseline; isolate a change; compare equal workloads. Main conversation implements; eng-reviewer reviews significant
- `.claude/framework/workflows/plan.md` — Entry: Scoped objective. Steps and agents/skills: Inspect constraints; decompose dependency-ordered tasks and acceptance criteria. Main conversation implements; eng-reviewer reviews signific
- `.claude/framework/workflows/pr.md` — Entry: Reviewable revision. Steps and agents/skills: Inspect diff, run checks, summarize behavior and limitations. Main conversation implements; eng-reviewer reviews significant changes inde
- `.claude/framework/workflows/refactor.md` — Entry: Behavior contract established. Steps and agents/skills: Make a bounded structural change preserving public behavior. Main conversation implements; eng-reviewer reviews significant cha
- `.claude/framework/workflows/release.md` — Entry: Candidate revision and configured checks. Steps and agents/skills: Inspect clean diff, tests, independent review, changelog, rollback and known risks. Main conversation implements; en
- `.claude/framework/workflows/review.md` — Entry: Diff and requirements available. Steps and agents/skills: Use eng-reviewer with scoped diff and raw test evidence. Main conversation implements; eng-reviewer reviews significant chang
- `.claude/framework/workflows/security.md` — Entry: Threat boundary defined. Steps and agents/skills: Trace assets, trust boundaries, auth and untrusted inputs; use reviewer. Main conversation implements; eng-reviewer reviews significa
- `.claude/framework/workflows/status.md` — Entry: Task state exists or is missing. Steps and agents/skills: Use project-status; compare revision and invalidate stale evidence. Main conversation implements; eng-reviewer reviews signif
- `.claude/framework/workflows/test.md` — Entry: Defined behavior. Steps and agents/skills: Choose unit/integration/contract/E2E scope; test authorization and failures. Main conversation implements; eng-reviewer reviews significant
- `.claude/framework/workflows/upgrade.md` — Entry: Pinned current version. Steps and agents/skills: Research release/advisories and installation source; test upgrade in isolation. Main conversation implements; eng-reviewer reviews sig

## Provenance and limits

The parent verified exact SHA-256 values against base Git blobs and complete path partitioning. Prerequisites distinguish source claims from static inference; no inventory entry proves an installed dependency, effective permission, passing check or native/model behavior. Supporting references are grouped, not duplicated behaviors. Generated outputs, history and evidence remain excluded with reasons. Updating the base requires rebuilding and reviewing the inventory.
