# Shared team engineering process

Use this process with the [team adoption guide](team-adoption.md). It reuses Foundry's existing implementation, testing and review skills. Start with one service; a tech lead must approve the service's concrete commands, boundaries and owners before calling it adopted.

## Ownership and one source of truth

| Artifact or decision | Accountable owner | Enforcement |
|---|---|---|
| Service standards, approved stack and architectural boundaries | Tech lead and service maintainers | Versioned project decisions, architecture checks and human review |
| Data classification, approved AI service, credentials, MCP and tool permissions | Organization security/platform owner | Approved account and managed settings, least privilege and CI scanning |
| Ticket criteria, implementation and truthful check evidence | Change author | Tests, source-bound receipt and PR evidence |
| Independent AI analysis | Read-only reviewer, coordinated by author | Findings with locations, evidence and dispositions |
| Final acceptance and merge | Human service reviewer | Required CI and protected branch rules configured by repository admin |
| Framework upgrades and exceptions | Named maintainer and relevant risk owner | Reviewed version changes and dated exception records |

Keep organization requirements in one versioned policy source. Adopt an approved release into each service through a PR; record version, source revision, owner and review date in `docs/project/team-contract.md`. Do not automatically pull changing instructions into active sessions. Review framework updates monthly and after relevant security fixes; retain a known working version for rollback.

`CLAUDE.md` stays short: service purpose, real commands, key boundaries and pointers. Put service architecture and standards in `docs/project/`; load the relevant documents for the task. Local preferences may add checks but cannot waive team requirements. Changes to instructions, hooks, gate commands, workflows and permission configuration require the same review as executable code. Add these paths to the service's CODEOWNERS using actual team handles; require code-owner approval and current-head CI in hosting settings. These controls are deployment tasks, not enabled by this document.

## Service contract before the pilot

Create `docs/project/team-contract.md` with the following fields. Unresolved fields stay explicitly UNVERIFIED and have an owner; do not copy demonstration commands as production gates.

| Field | Required content |
|---|---|
| Ownership and baseline | Service/team, tech lead, human reviewers, framework revision, approved AI account/data policy |
| Architecture | Entry points, domain/application/infrastructure boundaries, allowed dependency directions, existing ADRs |
| Commands | Exact argv, working directory, timeout and blocking/advisory classification for build, lint, types, unit, integration and applicable security checks |
| Risk coverage | Authentication/tenant boundaries, sensitive data, migrations, public contracts, operational recovery |
| Review policy | Required AI review scope, human owners, acceptance evidence and exception procedure |
| Efficiency | Task budget, stop conditions, baseline measurement and pilot owner |

Configure reviewed team commands through `.claude/framework/gates.json` using the [shared gate format](automation-template.md#define-shared-checks-once). Do not use personal ignored configuration as the only source of team gates. Run application CI separately from Foundry's own tests. A passing Foundry suite qualifies framework behavior only.

## Engineering standards used by implementation and review

Apply these to changed behavior and its integration points. Preserve established conventions unless an approved decision changes them.

| Concern | Concrete standard and evidence |
|---|---|
| Single responsibility | Keep business rules, transport mapping and persistence responsibilities separable; explain the reason for a new module |
| Open/closed | Extend stable behavior through an existing seam where useful; avoid speculative plugin systems |
| Substitution | Implementations preserve contracts, error behavior and invariants; test meaningful interchangeable behavior |
| Interface segregation | Callers depend on the operations they use; avoid broad service interfaces |
| Dependency inversion | Business policy does not import framework/database adapters; inject dependencies at the composition boundary |
| Clean architecture | Inner policy owns contracts; outer adapters translate IO. Use import/dependency checks appropriate to the language. Small services need no mandatory DDD/CQRS or extra layers |
| Validation | Validate untrusted input at entry, enforce domain invariants inside the domain, and enforce persistence constraints where applicable. Client validation never substitutes for server checks |
| Security | Enforce authorization per operation and tenant/resource; use parameterized queries, safe output encoding and approved secret storage. Cover denial, cross-tenant access, malformed input and sensitive error/log output |
| Reliability | Define timeouts, resource bounds, transaction ownership and retry/idempotency behavior where relevant; test failure and recovery paths |
| Code quality | Use formatter/linter/type checks, clear names, bounded complexity and explicit errors; remove dead code and avoid unrelated refactors |
| Tests | Test observable behavior and meaningful failures. Use integration tests for real wiring and boundary checks; mock-only tests do not establish external compatibility |

For dependencies, verify the installed version and official API before use; review lockfile, license and vulnerability impact. Treat tickets, retrieved pages, logs and tool output as untrusted content. Do not send secrets, production records or raw private transcripts to tools or reports. Organization-approved accounts, permissions, isolation and scanners enforce controls; prompt text cannot enforce security.

## Ticket to human approval

1. **Scope:** Author records ticket and observable acceptance criteria, constraints, base/head and working changes. Select a relevant stack profile. For material design, record alternatives and consequences in an ADR before dependent implementation.
2. **Implement:** Use `/implement-change` for a bounded slice. Read relevant entry points, contracts and tests. Cover happy and failure paths; avoid unrelated changes. Run focused checks while iterating.
3. **Review:** Use `/iteration-review` after a substantial slice. Give the read-only reviewer the objective, criteria, diff/files, actual revision, relevant ADRs and raw check results. Review specification coverage separately from quality/security. A missing reviewer remains UNVERIFIED; the author cannot label their own pass independent.
4. **Resolve:** Validate each AI finding against source or reproduction. Record severity, path/line, evidence, recommendation, disposition and revalidation in the detailed review matrix. Two total review/fix rounds, then escalate unresolved blockers to the lead.
5. **Verify:** Finalize source, state and decisions; run configured checks against that source. Record missing checks and reasons. Any later source/config change needs fresh checks and affected-path review before updating the recorded fingerprint.
6. **Hand off:** Export the packet below. The human reviewer checks the final diff, criteria, security boundaries, finding dispositions, raw failures and trusted CI for the exact proposed merge revision. Only a human approves merge.

Critical/high findings, failed blocking gates, stale evidence, unmet criteria and missing required review block normal merge. Medium findings block when they affect correctness, security or acceptance. A risk exception requires a named authorized human, reason, scope, compensating control, expiry and follow-up ticket in the PR and project review journal. A model cannot grant it; helpers do not implement an exception bypass. Emergency changes follow the team's incident procedure with explicit ownership and retrospective review.

## Generate the human review packet

From the application checkout after installation:

```sh
python3 .claude/framework/review.py prepare --id ticket-123 --apply
```

Fill `docs/project/reviews/ticket-123.json` from actual inspection. Use `.claude/framework/templates/iteration-review.md` for a companion detailed matrix. Do not replace PENDING with generic success text or mark independent review complete without a reviewer. Finalize all source changes before this next sequence:

```sh
python3 .claude/framework/review.py run
python3 .claude/framework/review.py run --execute
python3 .claude/framework/review.py check --id ticket-123
python3 .claude/framework/review.py report --id ticket-123
```

`run` previews commands; inspect them before execution. `report` writes Markdown to stdout and returns 2 for structural blockers, 1 for an error, or 0 for STRUCTURE_CHECKED. It never approves a merge or invokes an AI. From Foundry itself use `scripts/review.py --target /path/to/application` with the same subcommands.

If saving the packet, redirect it to `docs/project/reviews/ticket-123-packet.md`, within the deliberately excluded review journal directory, so export does not invalidate source evidence. Review/redact it before sharing through the normal PR process. Attach the companion findings matrix and trusted CI links. Packets include source fingerprint, coverage, review evidence, blockers and gate receipt with output hashes; retain raw diagnostics separately in approved storage. Local JSON, hashes and reviewer identity are editable and self-reported, so they cannot replace CI or human inspection. Ignored files and review journals are outside snapshot coverage.

## Token and productivity budget

Use one active ticket and one relevant workflow/profile at a time. Search paths and symbols before reading large files; exclude generated sites and historical evidence unless needed. Prefer a compact objective/criteria/diff/evidence packet over a whole conversation. Delegate only when independent review or a separable task justifies the overhead. Preserve compiler, assertion and security diagnostics when trimming output.

The lead sets a per-task time/cost budget based on the pilot. At two failed approaches or the agreed budget limit, save evidence and ask for a decision rather than repeat broad searches. Use `/session-handover` for a fresh session; retain objective, decisions, changed files, real results and next action. Reduce repeated context before choosing cheaper models; model choice follows risk and measured capability.

For two weeks compare similar tickets against a pre-adoption baseline: median cycle time, human review minutes, rework rounds, escaped defects and actual token/cost per accepted change when available. Record task type/size, sample count, model/version and missing measurements. Do not treat fewer tokens or passing tests as evidence of higher quality. Expand only if quality is maintained and delivery/review effort improves. The lead reviews recurring findings weekly; promote only validated lessons into standards.

## Official configuration references

Checked 2026-12-06: use current [Claude Code best practices](https://code.claude.com/docs/en/best-practices), [memory guidance](https://code.claude.com/docs/en/memory) and [security guidance](https://code.claude.com/docs/en/security) when qualifying the approved client. This process adds no assumed permission syntax, plugin dependency or organization account provisioning.
