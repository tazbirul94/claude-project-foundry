# ADR-0008: Project-native bootstrap and bounded iteration review
Date: 2026-12-01. Status: accepted for local template implementation, not production qualification.
Source base: 594fe851aa71d6c34d7770917af739c5ac6ff403.

Context: the user wants clone-and-describe onboarding, explicit architectural choices, reusable security/MR reviews, evidence checks, ADRs and review-pattern improvements.
Decision: register two reviewed project hooks (read-only SessionStart context and narrow existing path guard) in the source template. Native skills/agents need no global installer. Keep managed installer hooks opt-in and ownership-aware. Add one iteration-review skill reusing existing eng-reviewer, rather than duplicate security/MR agent roles or competing orchestrators. Separate delivery slicing from architectural organization. Use an isolated stdlib sample with real failure-path tests.

The Python review helper previews preparation/execution, prevalidates all gate argv, captures actual exits/output hashes and source/config fingerprints, and rejects stale evidence. Editable receipts and self-reported semantic records are not signed attestations. Review two rounds maximum; propose at most three observed-finding/regression lessons for reviewed application checklist updates. Consequential ADR changes remain explicit.

Alternatives: global auto-install (unnecessary privilege/surprise); plugin-first (contrary to clone-as-application); stacking GSD/Superpowers/SpecKit/OpenSpec (duplicate owners and unreviewed dependencies); Stop-hook self-rewrite loops (recursion/cost/weak evidence); hardcoded architecture (does not reflect requirements).
Consequences: source-template hooks now run after interactive trust, requiring python3 PATH; noninteractive trust differs. This supersedes historical default-off source behavior, while managed install stays opt-in. Older design files need an explicit delivery_strategy answer. Ignored files/review journals are outside fingerprints; no live dispatch/semantic review/zero-hallucination guarantee. Independent final review is currently unavailable due reviewer usage limit.
Evidence: [focused research](../../research/bootstrap-and-review.md), [walkthrough](../../walkthroughs/bootstrap-example.md), scripts/review.py and tests/test_review.py, existing installer regressions, [validation report](../../../reports/BOOTSTRAP-VALIDATION.md).
