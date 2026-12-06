# Team guide: AI-assisted daily development

Use this guide to introduce Claude Project Foundry to an existing engineering
team. AI may assist with implementation and analysis, but developers remain
accountable for the work, evidence, and resulting changes. A human reviewer
still approves every merge.

Use the [shared engineering process](team-engineering-process.md) for ownership, coding standards, merge blockers, review packets and pilot metrics.

## 1. Introduce the workflow

Open the [engineering dashboard](https://claude-project-foundry.pages.dev/) and
demonstrate the complete workflow with one small, real ticket. In a 30-minute
session, cover requirements, implementation, testing, review, and handover.

Start with a two-week pilot on a single service. Agree in advance which AI tools
and data may be used, and keep the team's existing code-review, CI, and release
controls.

## 2. Prepare one application repository

Before starting, confirm access to an approved Claude Code installation,
Python 3.10+, Git, and the application's existing development tools. The
dashboard only requires a browser. Copyable prompts work without a Foundry
installation; native slash skills require Foundry's assets in the application
repository.

Create an adoption branch in the existing application repository and clone
Foundry separately:

```sh
git clone https://github.com/tazbirul94/claude-project-foundry.git
cd claude-project-foundry
```

Replace `/absolute/path/to/team-service` below with the existing application
checkout. Preview and inspect the installation before applying it:

```sh
python3 scripts/framework.py install --target /absolute/path/to/team-service --no-hooks --dry-run
python3 scripts/framework.py install --target /absolute/path/to/team-service --no-hooks
```

If existing files conflict, inspect ownership before proceeding. Do not
overwrite established team configuration. Select relevant stack profiles in the
[installation guide](installation.md) as needed. Hooks and external plugins are
optional and should be evaluated separately.

From the application checkout:

```sh
cd /absolute/path/to/team-service
python3 .claude/framework/workspace.py configure --mode existing --preset team
python3 .claude/framework/workspace.py configure --mode existing --preset team --apply
claude
```

Review and merge the setup through the normal pull-request process. Keep local
manifests, credentials, and personal settings out of Git. Configure real
build and test commands using the
[shared checks guide](automation-template.md#define-shared-checks-once);
template checks do not verify application behavior.

For ticket and design retrieval, use the optional
[Jira/Confluence connection guide](atlassian-mcp.md). Each developer should
authenticate independently.

## 3. Understand the service

In Claude Code, run:

```text
/codebase-onboarding Identify this service's startup commands, architecture,
authorization boundaries, persistence and existing tests. Preserve current
application decisions. Report missing setup information before changing code.
```

Confirm the findings against the repository before implementation. Escalate
missing setup details rather than guessing.

## 4. Work on one ticket

Supply the ticket, acceptance criteria, constraints and relevant design references:

```text
/implement-change Implement ticket <ID>: <objective>.
Acceptance criteria: <observable outcomes>.
Constraints and design references: <links or local paths>.
Keep the change scoped. Read relevant files, cover failure paths, run focused
checks and report actual results. Ask only unresolved material questions.
```

Inspect the diff and run the project's checks. Where relevant, verify
authorization, failure paths, and persistent state. Generated tests and AI
summaries support, but do not replace, developer and human review.

## 5. Review against the ticket

In the dashboard, select **Review a PR against its ticket and design**. Copy its prompt and supply the PR/base-head range, ticket and design references.

The review creates a local report under `reports/reviews/` with acceptance-
criteria coverage, prioritized findings, security and design checks,
verification results, and blockers. GSD and Superpowers may provide existing
integrations, but the prompt includes a native fallback. Plugin installation is
not required.

The developer verifies each finding and fixes confirmed defects. The human
reviewer checks the final diff and source-matched CI evidence before approval.

## 6. Hand over and resume

Before switching sessions:

```text
/session-handover
```

The skill saves `docs/project/HANDOVER.md` and returns a fresh-session resume
prompt. Paste the prompt into the next conversation. Use `/project-status` for
a read-only progress check.

## 7. Keep daily use focused

- Give AI a bounded objective and measurable acceptance criteria.
- Read relevant files and targeted output, including errors and failed
  assertions.
- Use agents or plugins only when they solve a concrete need.
- Avoid duplicate workflows and remove steps that do not improve the result.
- Use the dashboard's **Token savings** guides to evaluate overhead. Do not
  assume advertised savings apply to this project.

## 8. Evaluate the pilot

At the end of two weeks, the team should compare delivery time, review effort,
rework, escaped defects, and setup friction across equivalent examples. Record
useful prompts and mistakes the workflow caught. Include token or cost
measurements where available, while keeping context usage separate from billing.

Keep workflows that improve delivery and simplify steps that add friction.
Expand adoption only after the team reviews the evidence.
