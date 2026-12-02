# Claude Project Foundry handbook
Start here to understand the template, choose the right mechanism and use every skill without loading the entire handbook into model context.

![Foundry project structure: native paths, explicit helpers, project records and optional features](assets/project-structure.svg)

For a compact annotated reference, open the [two-page engineering workflow cheat sheet](cheatsheets/engineering-workflow.md): handwritten-style notes beside exact agent, skill and hook snippets.

## Choose a reading path
| You want to… | Read |
|---|---|
| Understand the folders and the reference-style diagram | [Project structure](project-structure.md) |
| Know which skill or mechanism to use | [When to use what](when-to-use-what.md) |
| Start or inherit an application | [Walkthroughs](walkthroughs.md) and [setup](project-setup.md) |
| Understand every skill | [Eight skill guides](reference/skills/README.md) |
| Know what agents can/cannot do | [Planner](reference/agents/eng-planner.md), [reviewer](reference/agents/eng-reviewer.md) |
| Choose patterns, backend, validation or model source | [Design interview](design-interview.md) |
| Configure memory/settings/rules/hooks/MCP | [Native mechanisms](reference/native-mechanisms.md), [configuration](reference/configuration.md) |
| Run actual helper commands and interpret results | [CLI reference](reference/helpers.md) |
| Choose a workflow or technology profile | [Workflows](reference/workflows.md), [profiles](reference/profiles.md) |
| Know what constitutes verified work | [Verification and evidence](verification.md) |
| Extend or update the template | [Extension guide](extending-foundry.md), [contribution guide](../CONTRIBUTING.md) |
| Recover from a failure or renamed command | [Troubleshooting](troubleshooting.md), [migration](skill-migration.md) |

## The intended path
```mermaid
flowchart LR
    A[Actual product brief] --> B[project-kickoff]
    B --> C[design-interview: missing choices]
    C --> D[architecture-design and necessary ADRs]
    D --> E[backend-scaffold or implement-change]
    E --> F[Actual application checks]
    F --> G[Independent eng-reviewer]
    G --> H[Project state and next slice]
```
For existing code, start with codebase-onboarding. For a bounded fix, use implement-change directly rather than restarting design. For status, use project-status. The helper scripts check structures and execute only explicitly selected reviewed operations; native model behavior is not a deterministic orchestrator.

## Read the status correctly
The native skill/agent definitions and deterministic tools exist. Local source tests and static/inventory probes are recorded in [documentation validation](../reports/DOCUMENTATION-VALIDATION.md). They do not prove live Claude interaction, generated application builds, other operating systems, external connectivity or token savings. Examples are synthetic, not your actual project decisions. Optional native settings/rules/hooks/MCP examples are inactive until deliberately configured.

Framework maintenance/history stays under docs/framework and reports. Your application decisions belong under docs/project with root STATE.md/ROADMAP.md. Do not copy the framework's own ADRs or test results into product acceptance.

See the [clone-to-review walkthrough](walkthroughs/bootstrap-example.md) for automatic project discovery, the requirements interview, runnable sample, iterative security/MR review, ADRs and evidence limits. The source template now registers two local hooks; historical default-off reports describe earlier revisions.

For multiple contributors or concurrent sessions, use [/resolve-conflicts](reference/skills/resolve-conflicts.md) for branch/worktree coordination, ownership and verified local conflict resolution.

Choose among unit-testing, integration-testing, load-testing and performance-testing using the [testing selection guide](testing-guide.md); each skill has a distinct boundary and evidence requirements.

See the [skill argument reference](skill-usage.md) for required/optional inputs, missing-input behavior and minimal/full examples for all fourteen commands.

Use [n8n-workflow-integration](reference/skills/n8n-workflow-integration.md) to add automation to an existing application. The [meaningful ADR guide](adr-guide.md) covers idempotency, concurrency/races, delivery/recovery, contract evolution and trust boundaries.

For a fresh workspace without framework maintenance artifacts, use the [boilerplate exporter](boilerplate.md). It retains native skills/hooks/helpers and starts application README/changelog/state separately.
