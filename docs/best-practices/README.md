# Best practices and what to avoid

Use this guide after [installation](../installation.md). Daily work happens through slash commands; the CLI manages installation and updates.

## Install and share consistently

| Prefer | Avoid |
|---|---|
| Pin the tool's Git URL to a reviewed commit for team rollout. Record that revision in your team setup guide. | Installing different moving revisions across the team and assuming identical behavior. |
| Preview initialization and updates before applying them. Review the resulting project diff. | Assuming a tool upgrade also updates every application's installed skills. |
| Commit shared skills, agents, instructions and reviewed project gates. Keep ownership manifests and private learning artifacts ignored. | Force-adding manifests, credentials, raw transcripts or local settings. |
| Use the existing ownership-aware updater and reconcile modified managed files explicitly. | Deleting the manifest or overwriting customized skills to bypass a conflict. |

A tool installation and a project installation have separate lifecycles. Upgrade the tool first, then preview and apply the project update. See [installation and recovery](../installation.md).

## Give a small, testable request

Include the outcome, observable acceptance criteria and consequential constraints. Let Claude inspect conventions and recover existing decisions before asking you to repeat them.

```text
/work Add invoice CSV export to the existing billing page.
Acceptance: only this tenant's invoices; preserve filters; include date and total.
Constraints: preserve the existing API contract and use the repository's CSV library.
```

For a defect:

```text
/bugfix Expired sessions return 500 instead of 401 on GET /invoices.
Reproduce with the existing auth fixture. Preserve valid-session behavior.
```

Avoid “make everything production-ready,” unrelated tasks in one request, and long repeated instruction blocks. Supply a failing example or relevant path when available; leave secrets out. Split broad goals into reviewable slices and record material decisions once. See [context practices](context.md).

## Choose the workflow deliberately

| Need | Prefer | Avoid |
|---|---|---|
| Ordinary implementation | `/work <outcome>` | Repeating every engineering standard in each prompt. |
| Concrete broken behavior | `/bugfix <symptom and expected result>` | Speculative rewrites before reproducing or gathering evidence. |
| Acceptance verification | `/qa <scope and criteria>` | Treating a passing unit suite as proof of the complete user journey. |
| Separate role handoffs | `/orchestrate <bounded goal>` | Launching all roles for a trivial edit or letting agents edit concurrently. |
| Resume work | `/project-status` or `/session-handover` | Pasting entire old conversations or trusting stale receipts. |

Sequential delivery uses one active role at a time. Skip irrelevant roles with a reason, keep repair loops bounded, and identify unavailable verification. See [agent delivery](../sequential-delivery.md).

## Apply engineering standards to the actual change

- Follow the repository's established architecture. Keep business rules independent of transport and storage where the existing design supports that boundary. Apply SOLID when it reduces coupling or makes behavior easier to test; add abstractions for concrete responsibilities rather than speculative future needs.
- Validate input at trust boundaries and enforce authorization where protected data is accessed. Include negative cases such as cross-tenant access, malformed input and failed dependencies when relevant.
- Use existing libraries and conventions. Review dependency additions and migrations with their operational and rollback consequences.
- Test changed behavior and important failure paths with the project's real commands. Fix the cause of failures and keep unrelated edits intact.

Avoid architecture migrations hidden inside a bugfix, an interface for every class, duplicated validation without a clear owner, and tests that merely mirror implementation details. Do not disable checks or broaden permissions just to obtain a passing result. See the [engineering process](../team-engineering-process.md) and [testing guide](../testing-guide.md).

## Review evidence before merging

A useful human review packet answers:

1. What changed, why, and which acceptance criteria are covered?
2. Which source revision or working diff was checked, with what commands and results?
3. What did independent review find, and how were supported findings resolved?
4. What remains unverified, risky or dependent on a human decision?

Keep evidence tied to the current source. Distinguish passed, failed and unexecuted checks. Review the final diff, sensitive paths, migration consequences and unresolved findings before approving a merge.

Avoid claiming independent review when the implementing agent reviewed itself, accepting generated reports without inspecting their evidence, or counting framework self-tests as application qualification. Human approval remains the merge decision. See [verification](../verification.md).

## Improve skills from observed failures

Use `/learn` for reviewed instruction gaps and `/benchmark` for matched measurements. Work on one skill at a time, retain the baseline and compare candidates under the same task conditions, tools and acceptance criteria. Separate an application defect or environment failure from a skill instruction problem.

Avoid rewriting a skill after every unsuccessful task, promoting a candidate from structural scores alone, fabricating token or productivity savings, or treating missing measurements as zero. Keep project evidence private by default and review any reusable update before sharing it. See [learning and benchmarking](../project-learning.md).

## Keep context and maintenance small

Load relevant files and profiles, use targeted searches, and preserve useful compiler or security diagnostics when trimming output. Keep shared instructions short; move detailed procedures into linked skill references. Start a fresh session with a compact handover when needed.

Avoid loading the full handbook, all profiles, historical research and raw logs into every task. Measure tokens, delivery time, rework and human review effort on comparable accepted changes before claiming efficiency gains. Short prompts alone do not prove lower cost or better code.
