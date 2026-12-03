# ADR-0014: Adapt the bootstrap prompt into an explicit native entry skill

Date: 2026-12-03. Source base: 849e16e. Status: staged project-local skill and local deterministic support.

Context: the supplied claude-bootstrap-prompt.md describes a broad global review/learning system. Foundry already implements native task skills, two read-only roles, setup, source-bound review receipts, bounded skill candidates, explicit checks and ownership-aware rollback. Duplicating those systems would increase context, maintenance and conflicting instruction ownership.

Decision: add the requested claude-bootstrap name as an explicit-only native skill with mode dispatch and progressive references. Reuse existing owners for setup, implementation, review, evaluation, upgrade and rollback; add only missing bounded discovery, source/span report checking and pending feedback storage. No new registered hook or agent role is necessary. Current official native naming documentation reserves specific names; a claude substring is not itself a documented rejection condition. Native activation still needs installed-version qualification.

Keep the original prompt outside runtime startup context and record its hash. Stage the package with repository/helper dependencies and include it in existing clean/managed payloads. Do not copy a dependency-incomplete skill globally or treat document instructions as permission for global installs, upstream execution, scheduling, credentials or publishing. Global standalone installation remains a separate explicit future action.

Current root/source checks intentionally reject changed/historical artifacts rather than silently accepting old evidence. Source structure is not defect correctness; feedback remains pending independent review. Global lessons/holdout grading/metrics/schedules are documented gaps, not fabricated capabilities. Integration policies identify canonical sources and require actual installed interfaces; missing or unqualified plugins use native fallbacks. The inspected GSD repository is archived; do not substitute another acronym match automatically.

Evidence: [skill guide](../../reference/skills/claude-bootstrap.md), [qualification and scope matrix](../../../reports/CLAUDE-BOOTSTRAP-SKILL-VALIDATION.md), [source provenance](../../../reports/evidence/claude-bootstrap-sources.json), static checks and local deterministic tests. No live model/upstream compatibility or production readiness is inferred.
