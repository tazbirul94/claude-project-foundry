# Implementation status and remaining limits

This is the current capability map. Historical reports and ADRs retain the scope and results recorded for their original revisions. See the [documentation audit](../reports/DOCUMENTATION-IMPLEMENTATION-AUDIT.md) for fixes and validation.

## Available capabilities

| Capability | Implementation | Verification and limits |
|---|---|---|
| Tool-based installation | `pyproject.toml`, bundled canonical runtime, `claude-foundry init` | Built-wheel lifecycle check in `scripts/check_package.py`; no PyPI publication implied. |
| New/existing project setup | CLI init and ownership-aware `scripts/framework.py` | Preview is read-only; profiles validated before target creation; collisions refused. |
| Profile/hook selection and updates | CLI init/update with `--profiles`, `--hooks`, `--no-hooks` | Omitted update options preserve selections; explicit options change them. Tool upgrades and application updates are separate. |
| Removal/restoration | Managed installer manifest and original-byte restoration | Modified managed paths block removal; private data and unrelated files are preserved. No force recovery. |
| Parallel-session worktrees | `/worktree`, standalone worktrees helper, linked Git checkout verification | Tested real Git creation/reuse/collision behavior. Session switching uses host tools when available; the helper cannot change caller context. |
| Worktree readiness | Configured tools/files/directories/environment/port checks | Read-only presence diagnostics; no .env load, installs or port reservation. |
| Fast/full verification | /verify, CLI verify and existing gate engine | Explicit fast selections are partial; full refuses subsets and runs every configured gate. |
| CI repair | /ci-fix and existing bugfix/review procedures | Source-matched causal diagnosis; hosted results need actual observation. |
| Everyday task routing | `/work` and specialist skill procedures | Definitions and helper tests exist. Model selection and successful application delivery require actual task evidence. |
| Sequential agents | `/orchestrate`, role definitions and bounded handoff procedure | Separate native roles are defined; no custom scheduler or proof of a live end-to-end agent run. |
| Engineering and review standards | Runtime policy, profiles, test/review skills and source-bound review helper | Instructions guide behavior; actual checks and humans establish whether a change meets its requirements. |
| Project learning | `/learn` and persistent one-active-cycle learning helper | Observations, classification, candidate lifecycle and evidence protection are implemented. An observation is not a benchmark. |
| Benchmark preparation/comparison | `/benchmark`, skill-lab suites, evidence hashes and comparison/promotion controls | Real results must be supplied from authorized runs. Missing metrics stay unknown; structural scores are not measured model quality. |
| Handbook and dashboard | Owned local HTML generation, search and evidence views | Freshness checks exist. Browsing does not execute agents, tests or benchmarks. |
| Team checks | Shared gates plus private additions, reviewed argv execution and receipts | Commands must be configured for the actual application. Empty gates block rather than pass. |
| Clean application export | Tracked-source exporter with separate application ownership | Requires a Git source checkout; it is not the package init/update lifecycle. |

## Ticket-driven Git delivery

`/git-strategy` and `/ticket-branch` (Codex `$git-strategy` and `$ticket-branch`) provide policy discovery, preview/preserved policy saving, ticket classification, pinned isolated worktrees and receipt verification. The optional Git provider helper supports create-only publication for selected GitHub, GitLab and Bitbucket remotes using existing authentication. PR/MR and ticket linkage remain skill steps requiring actual available native tools; they are not provider API automation in the helper. See the [visual guide](git-delivery.md) and [delivery status](framework/FUTURE-WORK.md). Live authentication, hosted protections and model outcomes require separate evidence.

## Deliberately outside the current implementation

| Item | Current behavior | What would qualify an extension |
|---|---|---|
| Automatic model benchmark executor | No model calls, fabricated measurements or unattended scoring | An explicitly configured runner, scoped credentials, budget limits and real matched-run evidence. |
| Background continuous skill rewriting | Learning is initiated and reviewed; one active cycle | Explicit scheduling, ownership/concurrency controls and reviewed promotion rules. |
| Global Claude skill deployment | CLI installs project-local assets; installing the tool does not enable skills globally | A separate dependency-aware discovery and ownership design. |
| Marketplace/plugin distribution or PyPI release | Git-based tool installation and local source installers are available | An actual reviewed publication/release, with its version and provenance. |
| Automatic external integrations | MCP, n8n, ticket and design services require their actual available tools and approvals | Isolated target validation with scoped authentication and recorded results. |
| Authenticated review attestations | Review records and receipts are local evidence, not signed proof of identity | A separately designed identity/signing and verification mechanism. |
| Multi-writer/crash-safe installation | One writer; individual atomic replacements with ordinary-error restoration | Transaction/recovery and concurrency tests beyond the current ownership contract. |
| Production security or productivity guarantees | No universal guarantee or measured savings from static checks | Current application-specific behavior, threat checks and comparable accepted-change measurements. |

These are scope boundaries, not hidden completed features. A documentation audit cannot substitute for paid model runs, service credentials, human acceptance or release publication. The repository's runnable teaching examples are not generated production applications.

## Maintain this map

Update behavior, tests, command examples and guides together. Run the package lifecycle check for packaging/CLI changes, the relevant regression tests, static/documentation checks and generated-output freshness checks. Record actual hosted, native or platform results separately from local execution.
