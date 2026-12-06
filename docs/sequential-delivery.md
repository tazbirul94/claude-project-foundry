# Backend, frontend, tester, QA and bugfix agents — one at a time

Use this opt-in workflow when you want separate agents to deliver a cross-layer change together. Ordinary work still uses `/work` without the overhead of a full role chain.

```text
/orchestrate Add tenant-scoped invoice CSV export to the existing API and UI.
```

Or print a self-contained prompt to paste into an agent-capable environment:

```sh
python3 scripts/foundry.py prompt orchestrate --task "Add tenant-scoped invoice CSV export to the API and UI"
```

Printing a prompt does not start agents. Native execution requires the actual available delegation tool and role definitions in a trusted Claude session. If the role definitions are not installed, the standalone prompt can use separate workers through an available delegation interface with equivalent role/scope limits. With no delegation capability, it reports BLOCKED; one session role-playing several people is not separate-agent execution.

## Sequence

```mermaid
flowchart LR
B[Backend] --> F[Frontend]
F[Frontend] --> T[Tester]
T[Tester] --> Q[QA]
Q[QA] --> R[Independent review]
R[Independent review] --> H[Human review]
```

A supported tester, QA or reviewer defect adds a **Bugfix → Tester → QA** repair cycle before closure. Use at most two total repair/review rounds for the whole delivery, including findings from the final reviewer. No defects means no bugfix edits; an inapplicable backend/frontend stage is SKIPPED with a reason. Do not invent a UI for a backend-only task.

| Stage | Native agent | Responsibility | Scope limits |
|---|---|---|---|
| Backend | eng-backend | API/domain/data work, validation, authorization and contract handoff | Assigned backend paths; coordinate shared contract changes |
| Frontend | eng-frontend | Integrate the actual API contract, accessible/responsive UI and success/error states | Assigned frontend paths; no invented endpoints |
| Tester | eng-tester | Automated unit/integration/applicable end-to-end coverage and retesting | Tests/fixtures and reviewed test config; no application fixes |
| QA | eng-qa | Acceptance matrix, exploratory/user-journey checks and reproducible defects | No application/test fixes; approved bounded local checks only |
| Bugfix | eng-bugfix | Reproduce supported defects, diagnose cause, minimal repair and regression | Assigned defect/paths; no requirement or assertion weakening |
| Final code review | eng-reviewer | Independent correctness/security/integration review | Read/Grep/Glob only; no code execution or edits |
| Coordinator | Main conversation | Criteria, stage sequencing, contract decisions, evidence and final packet | One foreground agent at a time; no implicit commit/merge/deployment |

## QA and tester are different

The tester authors and runs automated behavior checks. QA evaluates whether the actual feature meets acceptance criteria and user journeys, using those results plus applicable local acceptance/smoke/browser checks. Mocked tests do not establish browser-to-server compatibility, and a passing test count does not establish usability or acceptance.

Use either skill independently:

```text
/bugfix Expired sessions return 500 instead of 401.
/qa Validate invoice export for tenant isolation, empty/error states and keyboard access.
```

QA reports defects to bugfix instead of changing code while evaluating it. Missing browser, fixtures, accounts or environment stays UNVERIFIED. Humans decide acceptance and merge.

## Compact handoffs

Each stage receives the objective/criteria, allowed paths and shared-contract ownership, relevant decisions, source checkpoint and prior raw evidence. Load only relevant profiles/procedures; do not copy the whole conversation. Agents return the fields in [the handoff template](../.claude/framework/templates/sequential-handoff.json), including actual identity when available, inspected/changed files, contracts, check argv/exits/results, findings, gaps and next action.

The coordinator waits for each agent to return and inspects its changes before starting the next. After cancellation/timeout, confirm the prior agent terminated before shared paths can be reused. No agent delegates further. These definitions deliberately omit an Agent tool; the main conversation retains orchestration. Model inherit follows the selected model and does not guarantee availability or lower cost.

Backend/frontend/tester/bugfix roles have Edit/Write/Bash tools. QA has Bash but no Edit/Write inventory; Bash can still modify files, so role/path restrictions are instructions, not a filesystem sandbox. Existing user/managed permissions apply. No dependency installs, production transactions, credential use, global changes, push or deployment are authorized merely by loading the workflow.

## Evidence and stopping rules

Stages use VERIFIED, UNVERIFIED, FAILED, BLOCKED or SKIPPED with actual evidence or a reason. Do not start a dependent stage on a failed prerequisite as if it passed. Fixes invalidate affected checks and review; contract changes require rechecking both sides. A final reviewer finding uses the same repair budget, not a fresh two-round loop.

The final local report lives in the established review journal or `docs/project/reviews/<safe-task-id>-orchestration.md`. It includes:

- Objective and criterion-to-evidence matrix.
- Stage order, actual agent identities, source checkpoints and skipped-stage reasons.
- Changed files/contracts and before/after defect evidence.
- Automated, QA and final reviewer results/dispositions on current source.
- Required gate results, coverage gaps, rounds used, blockers and next action.

Reuse [source-bound review helpers](team-engineering-process.md#generate-the-human-review-packet) where available. Local journals/identities are self-reported and editable. Empty gates stay NOT_CONFIGURED. Required failures, stale evidence or missing mandatory stages block readiness. No model claims human approval or automatically publishes the result.

## Learn after delivery

The coordinator can retain sanitized real skill-use evidence in the private [project learning queue](project-learning.md). Role agents do not modify their own instructions. Benchmarks and reviewed skill changes run as a separate one-at-a-time maintenance cycle, with matched conditions and refreshed reports; they do not reuse stale application receipts.

## Install and update

The normal [managed setup/update](portable-toolkit.md) and [clean export](boilerplate.md) include these skills, role definitions and handoff template. Existing installations must receive the reviewed update before the new roles can be used; local modifications still block overwrite. Verify the roles in a fresh trusted session and inspect readiness. Native syntax is based on the [official subagent reference](https://code.claude.com/docs/en/sub-agents); local inventory checks do not prove live agent behavior.
