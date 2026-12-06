# Toolkit product and engineering review — 2026-12-06

## Scope and conclusion

Repository-wide inventory and targeted review of source entry points, native skills/agents, runtime policies and hooks, installation/update/removal, clean export, profiles, workflows, prompt generation, application gates/review evidence, CI/tests, dashboard/handbook generation and maintenance documentation. Historical evidence and generated copies were identified as reference/derived content, not separate implementations. This is not a line-by-line security audit.

The initial tracked inventory contained 909 files: 371 generated handbook files and 147 historical evidence files, alongside the runtime, scripts, tests and documentation. Current capabilities include 18 skills, 2 read-only agents, 12 profiles and 23 workflow definitions. Breadth was already present; the main product gap was the amount users had to understand and repeat before doing ordinary work.

The implemented direction is one everyday task entry point over the existing specialists, with precise context recovery, proportionate checks and explicit evidence. No second installer, orchestration engine, model runner or permission layer was added.

## Findings and disposition

| Priority | Finding | Change / remaining limit |
|---|---|---|
| High | No single everyday task entry point; users had to choose among specialist names and restate setup | Added `/work` with short task input, source/context recovery and routing to existing specialists. Explicit review/plan/status scope stays read-only. Native routing quality still needs live evaluation |
| High | Missing Foundry records could steer readiness/startup toward a new-product workflow in existing code | Readiness now offers `/work` when installed and does not infer a project mode. Startup guidance distinguishes an explicit new-workspace mode from missing metadata; a regression covers this case |
| Medium | Standalone prompts required several edited placeholder fields | Added literal --task filling with optional --criteria/--constraints. Work is the default prompt; specialized prompts remain available. Task text is rendered literally and never forwarded for command or model execution |
| Medium | Setup/update ended without an obvious next action | Successful apply points to `/work` and status; preview explicitly says no changes were written |
| Medium | Shared gate guidance was inconsistent across implementation and helper/troubleshooting docs | Aligned shared `.claude/framework/gates.json` and additive ignored `.claude/framework.local.json`; existing execution/freshness protections remain |
| Medium | Source checkout and installed-application instructions described different ownership poorly | Separated source maintenance guidance from a concise application template. Existing application records/conventions are preserved and tiny changes do not require a document pack |
| Medium | Skill counts were hard-coded in a structure renderer and export test | Structure counts now derive from the catalog; export inventory is compared to actual source skills. Updated native doctor requirements, guides and scenario definitions together |
| Medium | Dashboard still selected backend scaffolding as its first task | Added a short-task recipe and removed the hard-coded selected default. Browser verification covers the new default, local guide links, search, copying and mobile layout |
| Medium | Skill/prompt syntax could drift silently | Added prompt catalog shape/task-slot validation; source checks cover the work metadata, catalog, direct procedure and three scenario definitions. Scenario definitions are not behavioral results |

## Expected user experience

After local setup, type a short task such as:

```text
/work Fix expired-session handling.
/work Add invoice CSV export. Keep the existing API and enforce tenant access.
/work Review current changes without editing code.
```

Without installation, copy the work prompt and change its task line, or print a ready-filled prompt:

```sh
python3 scripts/foundry.py prompt --task "Fix expired-session handling"
```

The model recovers relevant facts rather than asking users to restate them. It still clarifies material ambiguity about business behavior, contracts, security or irreversible actions. Missing context is not fabricated, and a dirty tree alone does not establish a task. Direct specialist commands remain available.

## Verification

- **Full suite: 209 tests passed** in a disposable committed source snapshot. Source Git index and user changes were not staged. Clean export deliberately requires tracked canonical source; the snapshot includes intended new runtime/guide files.
- Focused CLI, workspace and installer regressions pass: literal multiline/Unicode/shell-like task data, invalid option combinations, malformed catalog, missing helper detection, readiness without product initialization, profile/hook preservation, collision refusal and custom-file preservation.
- Static metadata/source checks pass for 18 skills and 2 agents. Documentation checks pass with 55 semantic scenario definitions linted; none were model-executed.
- [Dashboard browser results](evidence/everyday-dashboard-checks.json): desktop/mobile DOM and interaction checks pass, including default task, every local recipe link, editable prompt copying/fallback and no document overflow.
- [Handbook browser results](evidence/everyday-handbook-checks.json): desktop/mobile navigation, search, code copying/fallback and layout checks pass. These are not a full accessibility audit or OS clipboard verification.
- Native CLI probe enumerated 18 skills and 2 agents. Its malformed-metadata negative control also exited successfully; native enumeration is not full metadata or behavior qualification.
- The generic Codex skill-creator validator rejects Claude-specific argument-hint/disable-model-invocation fields. Those fields are intentional native Claude extensions; the repository validator and official native reference are the applicable checks, not a claim that the generic validator passed.
- Handbook/dashboard regenerated and freshness checked. Structure SVG uses the catalog count; its PNG preview was rerendered locally. Git whitespace check passes.

The first full run exposed an outdated source-copy fixture missing the now-required CLI helper; it was corrected. The first dashboard run exposed the old selected default; it was corrected and the browser suite rerun successfully.

## Context and performance evidence

The installed application instruction template decreased from 1,727 to 1,590 bytes, within its 1,800-byte budget. The work skill is 2,815 bytes and loads its route procedure plus only the selected specialist. These are static context indicators, not token/cost measurements; the routing layer adds context compared with invoking a specialist directly. Direct specialists remain useful when users know the workflow.

No model billing, productivity increase, live skill-routing accuracy or application defect reduction was measured. Preserve compiler/assertion/security diagnostics and compare quality and accepted-change cost on representative tasks before claiming improvement.

## Remaining limits and next qualification

1. Run the three new work scenarios and representative real tickets in isolated Claude sessions on the team's approved client/model. Measure ordinary-fix routing, review-only behavior, missing-input handling and recovery of current decisions. This local work did not invoke a paid model or claim independent semantic review.
2. Managed updates remain tied to an ignored local ownership manifest. Teammates can use committed skills, but adopting update ownership on another machine requires deliberate reconciliation; no automatic adoption/force overwrite was introduced.
3. Organization accounts, approved data/tool policy, trusted application CI, code owners and branch protection are service/team deployment concerns. Prompt instructions and local editable review journals cannot enforce or authenticate them.
4. Local tests/browser checks do not qualify every OS, target stack, live MCP integration or hosted deployment. No global installation, external dependency install, publication or deployment was performed.

Official syntax and context guidance were checked against [Claude skills](https://code.claude.com/docs/en/skills) and [Claude best practices](https://code.claude.com/docs/en/best-practices). Historical reports remain dated snapshots; use this report for the changes in this iteration.
