# Foundry future-work backlog

Updated: 2026-12-10. Local implementations now exist for the delivery items below. These IDs are not published Jira tickets; live provider/model qualification remains pending. IDs below are local planning references. No owner, estimate, deadline or company project is assumed.

## Epic FW-GIT — Ticket-driven Git delivery

Enable teams to turn assigned tickets into correctly based branches on GitHub, GitLab or Bitbucket while following their own Git and release policy. Reuse the Jira product-owner skill, worktree helper, review and handoff procedures. Support Claude Code and Codex through thin native entry points and shared repository-local instructions.

### FW-GIT-01 — Git versioning strategy skill

Status: implemented locally; live policy/protection discovery requires an authorized connector. Priority: first. Dependencies: none.

As a team maintainer, I want a skill to inspect and document our Git and release conventions so subsequent branch and version decisions follow an agreed policy.

- [x] Inspect existing branches, default/release branches, tags, contribution rules, release configuration and branch protections where access permits.
- [x] Ask only unresolved choices: trunk-based development, GitHub Flow, GitFlow or an existing custom strategy; branch prefixes; merge/rebase policy; release versioning; tag format and maintenance branches.
- [x] Propose a repository-local policy with examples for features, bugs, urgent production fixes, chores and releases. Keep branch naming distinct from semantic version bump decisions.
- [x] Preview changes and preserve existing policy on reruns; never rewrite history, change protections, tag or release as a side effect of choosing a strategy.

Acceptance: a new repository gets a reviewable policy after necessary user decisions; an existing repository retains its conventions unless explicitly changed; reruns introduce no duplicate or conflicting policy. Unsupported or inaccessible protection settings are reported as unknown.

### FW-GIT-02 — Assigned-ticket classification and branch planning

Status: implemented for Jira-style keys and explicit type mapping; live ticket evidence requires an authorized connector. Priority: second. Depends on: FW-GIT-01 and the existing Jira product-owner workflow.

As an assigned developer, I want a branch plan derived from a verified ticket so the branch links to the correct work and starts from the appropriate base.

- [x] Read the selected ticket, assignee, issue type, parent, summary and relevant release context through the user's available MCP connection. Confirm another assignee's ticket rather than silently taking ownership.
- [x] Map story/feature → configured feature prefix; bug → configured bugfix prefix; task → configured task/chore prefix. Treat hotfix as an explicit production-urgency/release decision, not an automatic synonym for bug or high priority.
- [x] Use the agreed policy to select default, development, release or production base. Ask when multiple maintained versions or target branches are plausible.
- [x] Generate a bounded, sanitized name such as `feature/DEMO-123-invoice-export`, `bugfix/DEMO-124-session-expiry` or `hotfix/DEMO-125-payment-outage`; validate with `git check-ref-format --branch` and the repository's naming rules.
- [x] Show the ticket, repository, provider, base commit and proposed name before creation. Keep local-only planning available without remote writes; report unverifiable ticket details honestly.

Acceptance: feature, bugfix, hotfix and task fixtures produce the expected policy-based plan; ambiguous classification/base selection requests a decision; untrusted ticket text cannot inject Git commands or expose confidential ticket content in branch names.

### FW-GIT-03 — Provider-aware branch creation

Status: implemented with portable Git transport and local fixtures; hosted qualification pending. Priority: third. Depends on: FW-GIT-02.

As a developer, I want the approved branch created on the selected provider or in a local worktree so I can begin work in the correct session.

- [x] Inspect actual remotes and support separate GitHub, GitLab and Bitbucket adapters. Verify current MCP/API/CLI capabilities and authentication before relying on them; report missing capabilities and offer local Git when appropriate.
- [x] Resolve the base to a verified commit; preview local branch/worktree creation separately from a remote push or provider API write. Use existing authorization for its concrete scope; request publication approval when absent.
- [x] Reuse the existing worktree skill/helper for isolated sessions. Preserve dirty changes and never force-switch, reset, overwrite another session's branch or delete an existing worktree.
- [x] On a collision, inspect the existing branch and resume only when its repository, ticket and base/history match the task; otherwise ask for a different name or intended branch.
- [x] On timeout, check whether the remote branch exists before retrying. Verify the resulting branch/base and return the exact path and session-switch instructions. Do not claim to switch the caller's session when the host cannot do so.
- [x] Keep provider credentials user-specific in the approved client/OS store; honor expiration and revocation without copying tokens into Git or checkpoints.

Acceptance: each provider adapter has explicit capability/error handling; local fixture creation is repeatable without duplicate branches; dirty work, collisions, missing auth and ambiguous remote outcomes preserve existing work. No push, pull/merge request or ticket update occurs merely from asking for a plan.

### FW-GIT-04 — Ticket linkage, review and handoff

Status: implemented as shared skill steps using existing review/handoff and actual available native tools; live PR/MR and ticket writes unverified. Priority: fourth. Depends on: FW-GIT-03.

- [x] Carry the verified ticket key into branch/commit/PR or MR naming according to team policy; make ticket URLs or comments optional and separately authorized.
- [x] Reuse review and handoff to record ticket, base commit, branch/worktree, actual checks, unresolved decisions and the next command.
- [x] Preview PR/MR creation and ticket status/assignee/comment changes; perform only requested external writes. Avoid duplicate links/comments after retries.

Acceptance: users can stop after local creation, resume the same work safely and optionally publish a reviewed change without unrelated ticket transitions or automatic release/tag creation.

### FW-GIT-05 — Verification, documentation and skill evaluations

Status: local checks and scenario definitions implemented; paid model evaluations and live service runs not executed. Priority: completion gate. Depends on: FW-GIT-01 through FW-GIT-04.

- [x] Test policy discovery, each ticket mapping, base selection, malformed refs, command injection, repeated runs, branch collisions, dirty worktrees, missing/expired authentication and ambiguous provider responses using disposable repositories and adapter fixtures.
- [x] Validate Claude Code and Codex entry points separately, shared references and installation/update preservation. Keep hooks opt-in; add none unless needed and reviewed.
- [x] Add semantic skill scenarios and benchmark definitions. Record actual observed results separately from static checks and mocks; do not describe fixture tests as successful live provider runs.
- [x] Document first use, example prompts, company policy customization, per-user authentication, external-write boundaries and recovery. Update the catalog, handbook and dashboard when the skills are implemented.
- [ ] Run authorized live qualification per available provider and report untested providers explicitly; never require credentials or paid services just to run the local test suite.

Acceptance: documented commands work in disposable projects, reruns preserve user configuration, relevant Foundry checks pass, and the delivery report distinguishes local tests, native discovery, model evaluations and live service evidence.

## Suggested delivery order

Complete FW-GIT-01, then FW-GIT-02, then FW-GIT-03. Add FW-GIT-04 after branch creation is reliable; satisfy FW-GIT-05 throughout and before claiming completion. Implemented entry points are `/git-strategy` and `/ticket-branch`, with Codex equivalents `$git-strategy` and `$ticket-branch`. The [visual guide](../git-delivery.md) documents exact scope. Checked items denote local implementation or documented workflow, not proof of hosted/model success. The unchecked live qualification item requires a concrete authorized company target.
