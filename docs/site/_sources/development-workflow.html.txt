# Start-to-finish development workflow

Use this page as a menu for taking a real task from implementation through testing, review, handoff and evidence-based skill learning. Foundry uses your repository's architecture and actual commands; it does not replace application tests or human acceptance.

The slash commands on this page are Claude Code entry points. Native Codex skills currently cover `$git-strategy`, `$ticket-branch` and `$jira-product-owner`; the other stages are shared engineering procedures you can follow with Codex, not additional installed native Codex commands. See the [skill reference](reference/skills/README.md) for each implemented contract.

## Start with one prompt

In a project where Foundry is installed, open Claude Code at the repository root and describe the outcome:

```text
/work Add invoice CSV export for the current tenant. Preserve the existing API and authorization rules. Inspect the repository, establish acceptance criteria, implement the smallest useful slice, run relevant tests and review the diff. Report actual checks and unresolved issues; keep the changes local for review.
```

This is an example, not a feature supplied by Foundry. Replace the domain behavior with your own task. `/work` selects the relevant workflow; you do not need to invoke every command below when the same work has already been completed and verified. For a known specialist task, start directly with `/implement-change`, `/bugfix` or the appropriate testing skill.

![Specification, implementation, testing, review, handoff and optional evidence-based skill learning](assets/development-learning-cycle.png)

[Editable workflow diagram](assets/development-learning-cycle.svg). The learning stage is optional and evidence-driven; the normal delivery path stops at a truthful human-review handoff.

## Workflow menu

| Stage | Purpose and inputs | Expected output | Evidence gate before moving on |
|---|---|---|---|
| 1. Inspect and define | Task, repository instructions, current Git state, contracts and acceptance criteria | Bounded plan, actual build/test commands, questions that affect behavior | Scope is clear enough to change code; unrelated edits are identified and preserved. |
| 2. Isolate work, when useful | Agreed Git policy and verified ticket or task | Local branch/worktree, pinned base and exact session path | Correct repository, branch and base verified; no implicit push or ticket transition. |
| 3. Implement a slice | Acceptance criteria, established architecture and relevant files | Small reviewable change with meaningful behavior | The slice addresses an observable requirement and preserves contracts. |
| 4. Test behavior | Changed behavior, failure cases and actual runner | Focused tests and relevant integration results | Actual exits, discovery counts and skips inspected; mocked boundaries are distinguished from real dependencies. |
| 5. Verify the source | Current diff and reviewed project gates | Fast feedback followed by applicable full checks | Failed blockers are resolved or reported; fast success is not a full completion receipt. |
| 6. Review and repair | Actual diff, acceptance criteria, source revision and check evidence | Actionable specification/quality findings with locations and disposition | Findings corroborated against code/tests; repaired source rechecked; remaining blockers explicit. |
| 7. Handoff | Verified outcome, current branch/worktree and pending decisions | Human-review summary or durable session checkpoint | Claims match the current source; next action is concrete; no secrets included. |
| 8. Learn and benchmark | Real reviewed skill-use evidence, frozen cases and authorized evaluation conditions | Reviewed local skill update, retained baseline or explicit blocker | Matched observed evidence and promotion authorization required; missing execution stays NOT_RUN. |

Learning follows delivery as a separate maintenance slice. Independent implementation work can be delegated when file ownership and integration are clear. Skill-learning cycles and benchmark arms remain sequential; parallel delivery does not authorize parallel self-modification.

## Which skill to call, and how

Type a slash invocation in Claude Code chat at the target repository. Everything after the skill name is ordinary task text, not helper CLI flags. Replace the example outcome/key with your own and reuse the specification already in context. The expected output is a checkpoint to inspect, not proof that the next stage has passed.

| Step | Call this skill | Copyable invocation | What to inspect / next step |
|---|---|---|---|
| 1 — Inspect/specify | `work` | `/work Add tenant-scoped invoice CSV export. Recover existing constraints, propose numbered acceptance criteria and identify actual checks.` | Inspect scope, proposed/inferred criteria and blocking questions; then isolate or implement. |
| 2 — Team policy, if missing or unclear | `git-strategy` | `/git-strategy Inspect our existing branching and versioning rules; ask unresolved choices and preview the policy.` | Agreed bases/prefixes/version policy; then plan the ticket branch. |
| 2 — Assigned ticket | `ticket-branch` | `/ticket-branch Create a local isolated worktree for DEMO-123. Verify assignment, preserve dirty work and keep publication out of scope.` | Verify ticket, pinned base/policy, path and branch before editing. |
| 2 — No ticket, isolation useful | `worktree` | `/worktree Isolate invoice export from main and give me the verified target path.` | Select this alternative to ticket-branch; do not create a second worktree for the same task. |
| 3 — Feature/refactor | `implement-change` | `/implement-change Implement the approved invoice export specification and AC1–AC3 in small verifiable slices; preserve existing contracts.` | Diff tied to agreed criteria; then test behavior. |
| 3 or repair — Defect | `bugfix` | `/bugfix Expired sessions return 500 instead of the agreed 401. Reproduce, repair minimally and verify the regression.` | Before/after evidence and root cause; rerun affected tests and review. |
| 4 — Isolated behavior | `unit-testing` | `/unit-testing Cover invoice filtering, empty results and invalid input with the existing runner.` | Real assertions, discovery/results and skips; add boundary tests where needed. |
| 4 — Cross-component boundary | `integration-testing` | `/integration-testing Verify invoice authorization and persistence in the approved disposable fixture; distinguish real dependencies from mocks.` | Fixture, actual boundary evidence and cleanup; missing access remains explicit. |
| 4 — Acceptance/user journey | `qa` | `/qa Validate invoice export against AC1–AC3, denied access, empty/error states and applicable UI accessibility. Report reproducible defects.` | Acceptance matrix and defects; send supported defects to bugfix, then retest. |
| 5 — Fast feedback | `verify` | `/verify fast using the actual unit and typecheck gates relevant to invoice export.` | Actual configured gate names; omitted gates are explicit. This is not completion. |
| 5 — Full configured checks | `verify` | `/verify full` | Every configured gate's current result; report missing gates/dependencies rather than inventing success. |
| 6 — Independent code/spec review | `iteration-review` | `/iteration-review Review the actual task diff against AC1–AC3 and current test evidence; report actionable findings with locations.` | Corroborated findings and disposition; at most two total repair rounds. |
| 7 — Human/session handoff | `session-handover` | `/session-handover Record the verified task state, AC evidence, branch/worktree, unresolved issues and exact resume prompt.` | Source-bound checkpoint; recheck source on resume. |
| 8 — Reviewed instruction improvement | `learn` | `/learn Improve implement-change from the reviewed instruction failures in this project, one cycle at a time.` | Cause attribution, active cycle, baseline and candidate; no automatic promotion. |
| 8 — Matched comparison | `benchmark` | `/benchmark implement-change using the active cycle and explicitly approved evaluation context.` | Actual baseline/candidate results, coverage and review; missing execution stays NOT_RUN. |

Use `/learn status` and `/benchmark status` before resuming an existing improvement cycle. Read the detailed learning sequence below before requesting evaluation or promotion.

For a **new product**, `/project-kickoff <product/users/first usable outcome>` establishes requirements. Use `/design-interview <unresolved design choices>` or `/architecture-design <boundary decision>` only when needed; `/backend-scaffold <approved stack and first slice>` applies to scaffolding, not every existing-project change. For an explicitly requested separate-agent sequence, `/orchestrate <task and acceptance criteria>` follows the [sequential role workflow](sequential-delivery.md), with actual available delegation tools and clear ownership.

For Jira refinement before coding, use `/jira-product-owner draft <outcome, type/parent when known>` and choose English/German when asked. This creates a draft workflow, not an implicit live ticket publication. Load testing and profiling are optional: `/load-testing <approved target, traffic and limits>` and `/performance-testing <behavior, comparable baseline and goal>` require applicable scope and execution authorization.

**Codex:** invoke `$git-strategy`, `$ticket-branch` and `$jira-product-owner` directly for their supported stages. For the other stages use the [copy-and-paste prompt library](prompt-library.md) or follow the linked shared procedure; do not type nonexistent `$work`, `$verify` or `$learn` and claim they are installed. This page documents support in the current branch, not capabilities on another integration branch.

## 1. Inspect and define the task

Start with `/work` or give the implementation specialist a clear request:

```text
/implement-change Add tenant-scoped invoice CSV export using existing service conventions. Preserve API compatibility; cover unauthorized access and empty results. Inspect actual commands before running checks.
```

The agent should read applicable instructions, inspect Git status and relevant callers/contracts, establish observable acceptance criteria and identify the existing build/lint/test commands. A new task does not require onboarding every directory or scaffolding a new architecture. Missing material requirements block dependent changes, while safe inspection can continue.

For larger work, copy this specification into the request or your existing task document. Keep unknowns visible instead of filling them with invented decisions:

```text
Goal: <observable user or system outcome>
Scope: <behavior and relevant area to change>
Non-goals: <explicit exclusions>
Acceptance criteria:
  AC1: Given <starting state>, when <action>, then <observable result>.
  AC2: Given <invalid/unauthorized/boundary state>, when <action>, then <safe expected result>.
Constraints: <compatibility, architecture, validation, security and performance requirements>
Verification: <known commands and required boundaries; discover existing commands where unknown>
Review: Compare the actual diff with AC1/AC2; corroborate findings against code/tests and report locations.
Handoff: Summarize changed behavior, current source, exact checks/results, omissions, unresolved issues and next action.
Publication: <local only, or an explicitly defined authorized external action>
```

A criterion such as “works correctly” is insufficient. Prefer an observable result, including denied access and invalid-input behavior where relevant. Estimates, release dates and company policy remain decisions, not agent-generated facts.

## 2. Isolate the task when needed

For ticket-driven work, use the [Git delivery workflow](git-delivery.md):

```text
/git-strategy Inspect our existing Git and release conventions; propose only unresolved policy choices.
/ticket-branch Create a local isolated worktree for DEMO-123 using our policy. Verify assignment and base; preserve my current edits.
```

For a task without a ticket, use the existing `/worktree` skill when isolation is useful. Confirm the target path, branch and commit before editing there. A helper cannot switch the conversation's working directory; use the supported host action or open the next session at that exact path. Do not copy private files or overwrite another session's work.

Ticket drafts belong to `/jira-product-owner`; branch creation does not itself create a ticket, publish a branch or move ticket status. Provider authentication and remote metadata are unavailable until an actual authorized connection is verified.

## 3. Implement one verifiable slice

Keep the change within existing boundaries. Prefer a complete narrow behavior over broad scaffolding, duplicated abstractions or an unsolicited dependency migration. Inspect input validation, authorization, error handling and public contract implications along with the normal path.

Use the existing test runner and established source layout. If a substantial architecture decision is required, resolve it through the repository's decision process before dependent implementation. Keep current task authorization separate from destructive changes, secret access, new services and external publication.

After a slice, inspect the diff before starting another. Record consequential unresolved decisions rather than hiding them in code or presenting an inference as user approval.

## 4. Test the behavior and relevant boundaries

Use the specialist matching the coverage you need:

```text
/unit-testing Cover invoice export filtering, empty results and invalid input using the existing runner.
/integration-testing Test invoice export authorization and persistence against the approved disposable fixture. Report real versus mocked components and cleanup.
```

Write assertions against the contract, not implementation details. For a defect, reproduce the failure or state the diagnostic gap, then add a regression that demonstrates the repaired behavior. Unit tests cannot establish real database, provider or browser behavior when those boundaries are mocked.

Run targeted checks first, then the relevant broader suites. Report what actually ran, pass/fail/skip counts, omitted boundaries and cleanup results. Missing dependencies or access are blockers or skips with reasons; installing tools or using production data is not an implicit testing step. See [testing guidance](testing-guide.md).

## 5. Verify the current source

Use configured project gates after inspecting their commands and side effects:

```text
/verify fast for the changed billing code using the existing unit and typecheck gates.
/verify full
```

`unit` and `typecheck` are illustrative names: select actual configured gates. A bare `/verify` defaults to full. Fast mode requires an explicit relevant subset and lists omitted checks; it is partial feedback. Full mode runs every configured gate and refuses a subset. Neither mode edits code or installs dependencies.

If gates are absent, the result is NOT_CONFIGURED rather than a pass. Ask `/work` to configure the actual reviewed commands when that is part of the task. Fix implementation defects through `/bugfix` or `/implement-change`, then rerun the affected checks. Changes to source or gate configuration can invalidate earlier evidence. See [fast/full verification](verification-modes.md).

## 6. Review, corroborate and repair

For a substantial change:

```text
/iteration-review Review the invoice export change against its acceptance criteria and actual diff. Check specification coverage, security, integration risks and regression evidence. Report actionable findings with file locations.
```

Supply the intended local base/head range when reviewing a branch. Include staged and unstaged changes when they are part of the task; a clean committed range alone may omit the delivered work.

The review checks specification coverage first, then quality/security and integration risks. Significant changes use an independent reviewer when available; an author's second pass is not an independent review. Missing independent review remains UNVERIFIED. Each finding needs evidence from code, tests or a reproducible failure before a repair is accepted. Record rejected feedback with its reason too.

Use at most two total review/fix rounds. Rerun checks for repaired behavior and escalate unresolved blockers with evidence instead of repeatedly rewriting or declaring completion. Proposed lessons should be limited to finding-backed corrections; application review does not automatically rewrite skill instructions. See the [review contract](reference/skills/iteration-review.md).

## 7. Handoff for human review or the next session

At task closure, report the outcome and its practical limits: acceptance criteria met or pending, changed files, current branch/worktree, actual check commands/results, findings/disposition, missing coverage and the next action. Link detailed evidence where useful; a tiny change does not need a document pack.

Before switching sessions, save a checkpoint:

```text
/session-handover Save the verified invoice export state, latest constraints, local changes, checks, unresolved findings and exact next action for a fresh session.
```

This writes a source-aware handover to `docs/project/HANDOVER.md` and returns a copyable resume prompt. The next session must recheck Git state and source before relying on old evidence. Handover does not commit, stash, push or guarantee automatic recovery. Keep credentials, private personal data and raw sensitive logs out of the report.

Human review and merge remain separate from local completion. Publish a branch, PR/MR or ticket update only within its concrete authorization; a successful local check is not deployment approval.

## 8. Learn from verified experience

After meaningful real use, inspect learning status or request a focused improvement:

```text
/learn status
/learn Improve implement-change from this project's reviewed failures, one skill at a time.
/benchmark status
/benchmark implement-change using the active learning cycle and approved model context.
```

The main conversation handles records, IDs, hashes and reports internally. Routine users do not need to type Python helper commands or edit evaluation JSON.

1. Capture sanitized evidence from skills actually used. Classify the cause after technical review: an application bug, unavailable environment or unknown cause is not automatically an instruction defect. Only reviewed instruction-gap evidence enters the improvement queue.
2. Inspect/resume the one active learning cycle. Freeze concrete cases covering the failure, representative normal behavior and missing/adversarial context; use independent holdouts when available. Generic seeded fixtures do not establish measured quality.
3. Prepare the smallest general candidate correction. Keep the active baseline intact while evaluating. At most two candidates are allowed per baseline; do not change permissions, weaken assertions or modify skills in the middle of delivery.
4. Benchmark baseline and candidate sequentially in separate clean copies under matched actual model, suite, fixture, context/settings/tools/permissions, cache condition, evaluator and repetition set. Existing execution and cost authorization still applies.
5. Compare complete observed results. Promotion requires increased passing assertions without previously passing regressions, matching current evidence, actual named review and user/team authorization. `/benchmark` alone never promotes a skill.
6. Close the cycle as promoted, retained or blocked, refresh the local evidence view and write the requested human report. Finish relevant checks after any intended tracked skill/docs changes before starting the next cycle.

If no real executor, required provenance, budget decision or approved access is available, retain the baseline and report NOT_RUN/BLOCKED. Unknown tokens, latency and cost remain unknown. Structural scores, scenario files and model agreement are not measurements of application quality or productivity. Old evidence becomes stale when bound source, suite or artifacts change.

Learning stays project-local and private by default. There is no background scheduler, automatic cross-project collection, global skill rewrite, commit or push. General improvements should reach other projects through a reviewed sanitized toolkit contribution. See [project learning](project-learning.md) and the [benchmark procedure](../.claude/skills/benchmark/references/workflow.md).

## Related guides

[Daily command selection](everyday-work.md) · [Testing](testing-guide.md) · [Verification](verification-modes.md) · [Git and tickets](git-delivery.md) · [Jira drafts](jira-product-owner.md) · [Learning and benchmarks](project-learning.md)
