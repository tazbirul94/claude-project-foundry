## n8n integration and reliability ADRs — 2026-12-02
Current scope/evidence: [N8N-INTEGRATION-VALIDATION.md](N8N-INTEGRATION-VALIDATION.md). Historical checks below do not qualify n8n target behavior or the new skill.

## Skill authoring and arguments update — 2026-12-01
Current audit, evidence and qualification limits: [SKILL-AUTHORING-VALIDATION.md](SKILL-AUTHORING-VALIDATION.md). Historical checks below do not qualify the revised skill contracts or live model behavior.

## Combined review update — 2026-12-01
Current skill synthesis and limits: [COMBINED-REVIEW-VALIDATION.md](COMBINED-REVIEW-VALIDATION.md). Historical results below do not qualify live model behavior.

## Current bootstrap/review update — 2026-12-01
See [BOOTSTRAP-VALIDATION.md](BOOTSTRAP-VALIDATION.md) and [focused research](../docs/research/bootstrap-and-review.md) for current scope/evidence. Prior sections are historical. Independent final review unavailable; live model/security service/MR integration and savings unverified. No new score or token savings is asserted.

# Research status
2026-11-30 — VERIFIED source/document inspection; no upstream code execution.
Official docs fetched with system curl TLS validation; GitHub metadata/readme/manifests pinned in evidence/upstream-lock.json. Starter source hashes and installed CLI help captured. Full analysis: docs/research/competitive-analysis.md.
Identity findings: original GSD archived; separate open-gsd/gsd-core evaluated. Claude Flow redirects to Ruflo, Everything Claude Code to ECC. Caveman candidates distinguished; failed PleasePrompto guess rejected. RTK Cargo describes default engine BUSL-1.1 despite API Apache-2.0 metadata. NOASSERTION licenses unresolved.
Remaining: full install/lifecycle source and transitive dependency/license review, advisories at approval/update time, live native invocation and integration compatibility. None are claimed completed. No network blocker remains; Python certificate-store failure avoided with system curl without disabling TLS.

Native validator probe: direct project-directory success had empty inventory; temporary plugin wrapper enumerated four skills/two agents. Deliberately malformed metadata also exited 0, so no native Markdown-schema validation claim is supported. See scripts/validate_native.py and final raw probe output.
