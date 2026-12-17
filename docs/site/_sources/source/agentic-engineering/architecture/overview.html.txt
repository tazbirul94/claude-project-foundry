# Architecture and operating model

Agentic engineering is a coordination discipline, not a claim that every task needs many agents. The coordinator owns scope, approvals, state and handoffs. Specialists produce bounded artifacts; humans own consequential decisions and delivery approval.

## Context separation

Load the smallest useful context: root instructions, path-scoped rules, the selected skill, relevant source and current evidence. Keep detailed references on demand. The handbook’s practical preference is to stay below roughly 200K tokens when possible; this is anecdotal operating guidance, not an official limit or a proven hallucination threshold. A roughly 48 KB `CLAUDE.md` ceiling is likewise not a target and does not override Foundry’s stricter installed-template budget.

`/context` inspects the current context when supported by the installed version. `/compact` summarizes the current conversation; `/clear` starts clean. `/session-handover` is Foundry’s project-specific state/evidence handoff. Before clearing, save approved decisions, source revision, pending work, blockers, commands and evidence. On resume, recheck source state rather than trusting memory.

## Ownership rules

| Role | Objective | Inputs / outputs | Write scope |
|---|---|---|---|
| Coordinator | Control scope and handoffs | request → approved plan and state | project records only unless delegated |
| Requirements analyst | Expose business gaps | domain facts → criteria/questions | requirements record |
| Business logic analyst | Define invariants and failure rules | criteria → rules/examples | design record |
| Architecture planner | Choose bounded design | rules and constraints → plan/ADRs | architecture records |
| Implementation engineer | Make approved change | plan/tests → source diff | assigned source |
| Test engineer | Prove behavior | criteria → tests and receipts | tests |
| Independent reviewer | Find unsupported scope/security defects | diff + spec → findings | review record |
| Verification coordinator | Map criteria to actual checks | final source → evidence packet | evidence/report |

Use Foundry’s existing roles where they match. Create a distinct template only where a responsibility is genuinely missing. One writer per shared worktree, delegation depth one, bounded repair loops and isolated worktrees for separate tasks.

## Delivery modes

- Sequential delivery: coordinator → specialist → tester → reviewer → verification.
- Read-only parallelism: independent inspection may run in parallel when the harness supports it.
- Isolated worktrees: use for separate write tasks or experiments; reconcile through review.
- Lightweight mode: one context, explicit acceptance criteria, focused checks.

Never simulate independent review by asking the same context to role-play independence. Never permit recursive delegation or uncontrolled execution.

