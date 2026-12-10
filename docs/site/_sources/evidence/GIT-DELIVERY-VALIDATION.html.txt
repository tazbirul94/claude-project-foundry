# Git delivery, prompting and workflow navigation validation

Date: 2026-12-10. Source checkout: `main`, observed HEAD `574ef3194ffe36f230f25b10a7ca916eeafed648` plus working changes. Test fixtures use their own disposable Git histories. Existing commits, staged work and other worktrees were preserved; no commit or push command was issued against the source checkout by this implementation.

## Delivered scope

- Claude Code `/git-strategy` and `/ticket-branch`; Codex `$git-strategy` and `$ticket-branch`, backed by shared procedures.
- Standard-library Git policy/ticket helper: read-only inspection/planning, preserved idempotent policy, explicit hotfix/assignment decisions, key-only naming, reviewed base/policy pins, isolated worktree creation and receipt-based resume.
- Provider helper: GitHub/GitLab/Bitbucket metadata detection, explicit custom-host selection, offline preview, explicit remote reads and separately authorized create-only publication through existing Git authentication. No provider API, token store, PR/MR or ticket automation is invented.
- Improved reusable work/implementation/Git prompts: compact specifications, observable numbered acceptance criteria, bounded questions, source-bound evidence and exact next steps.
- Dedicated **Workflow walkthrough** handbook menu with a start-to-finish page, per-stage copyable skill invocations, expected outputs, gates, repair/handoff paths and accurate sequential learning/benchmark guidance. Codex support limits are stated explicitly.
- Three editable SVG/PNG diagrams: task-to-branch delivery, parallel feature/bugfix merges with hotfix forward-port, and implementation-to-learning flow. README/handbook links and derived outputs updated.

## Executed verification

- Delivery helper: 17 disposable Git tests passed, including type mapping, explicit hotfix/assignment, policy idempotence/collision, safe labels, dirty preservation, pinned previews, worktree collisions and resume checks.
- Provider helper: 14 tests passed, including common provider URLs, self-hosted selection, credential-bearing URL refusal, multiple destinations/chained rewrites, auth errors, no-overwrite publication, an actual bare-remote race, repeated publication and ambiguous timeout read-back.
- Framework fixture tests: 31 passed after copying both `.claude` and `.agents` into template fixtures. Initial full-suite failures correctly identified that the old fixture omitted the new Codex entries; the fixture was updated rather than weakening the doctor.
- Built wheel and `scripts/check_package.py`: PASS in an isolated environment. Installs both runtimes, previews/applies/repeats policy, plans/creates/resumes a worktree, publishes once to a disposable bare remote, verifies repeat reuse, and preserves the user-owned policy on removal. This is local Git transport evidence, not hosted authentication.
- `scripts/validate.py`: PASS, 30 Claude skills and seven agents. Both new Codex skill frontmatter checks passed using skill-creator's quick validator.
- Native Codex `app-server` `skills/list` discovered both new repo skills. No model turn was run.
- Native Claude plugin inventory enumerated components. Its malformed-metadata negative control also exits zero on the installed CLI, so inventory success does not prove metadata semantics or live invocation.
- `scripts/check_docs.py`: PASS; 96 semantic scenario fixtures linted, none executed as model evaluations. Prompt library regenerated from its canonical JSON catalog.
- Handbook navigation target/link assertions and rendered Chrome inspection passed. All three PNG diagrams were visually inspected against their editable SVGs.
- Handbook/dashboard regeneration and freshness, plus `git diff --check`, passed after updates.

Final full-suite rerun: `python3 -m unittest discover -s tests` in the disposable source snapshot ran **305 tests: 304 passed, one skipped** (PowerShell unavailable). The complete rerun passed after the fixture correction.

## Independent review

A separate agent reviewed the two helpers against code and disposable fixtures. Round one found a supported base-ref ambiguity: a tag named `main` could win Git's shorthand resolution over the branch. The repair resolves only explicit heads/remotes, refuses ambiguous shorthand and has a regression for the colliding tag. Creation also refuses moved bases or changed policy hashes after preview. Round two confirmed the fix and stale-pin refusal; no unresolved corroborated finding remained. Instruction/implementation mismatch for subtask classification was corrected.

## Boundaries and pending qualification

No live GitHub, GitLab, Bitbucket or Jira authentication/read/write was run. No remote branch, PR/MR, ticket comment/status or release was created on a company service. Actual native MCP schemas, identities, hosted permissions/protections and model task quality remain unverified. Portable Git is the implemented publication path; native MCP PR/MR/ticket actions are optional skill steps requiring actual available tools and concrete authorization.

The local ticket schema currently uses Jira-style keys, fixed type/base mappings and explicit decisions for custom types or maintenance targets. It is not a full release/versioning engine. Strategy labels document policy; they do not enforce server protections or compute a version bump. Resume verifies local receipts/ancestry and reports dirty state; it is not a distributed session lock or signed ownership proof. Git configuration, hooks, filters and credential helpers must be trusted.

Provider creation uses an empty expected-ref lease that atomically requires absence, never an ordinary force push or an overwrite lease. Existing different remote tips are refused. Submodule pushes and automatic tag following are disabled. After a potentially ambiguous write, the helper reports actual read-back or uncertainty without a blind retry.

Skill learning remains the existing reviewed, project-local, one-active-cycle workflow. No background rewriting, paid model evaluation, fabricated benchmark result or automatic promotion was added. Scenario definitions are future evaluation inputs, not measured success.

## Usage

Start with the [workflow skill-call menu](../docs/development-workflow.md#which-skill-to-call-and-how) or [Git delivery guide](../docs/git-delivery.md). The [backlog](../docs/framework/FUTURE-WORK.md) distinguishes local implementation from pending live qualification. The repository's existing check commands remain unchanged.

## Dashboard navigation follow-up

The task-first dashboard maintained a separate recipe/navigation list from the handbook. Added direct development-workflow and Git-delivery sidebar links, a default end-to-end workflow recipe, specification/acceptance-criteria recipe, dedicated Git/Jira skill prompts and the learning-cycle image as an owned shipped dashboard asset. Regenerated the dashboard and handbook. Browser-rendered DOM checks confirmed all new skill recipes, menu links, workflow steps and diagram; the screenshot was visually inspected. All 36 skill-lab tests passed, including menu-link and asset ownership checks; static/documentation/freshness checks passed.
