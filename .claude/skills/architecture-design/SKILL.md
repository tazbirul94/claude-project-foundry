---
name: architecture-design
description: Choose or revise application architecture, design principles and consequential ADRs when the user asks how to structure a project or a feature changes system boundaries.
disable-model-invocation: false
---
Input: the scoped project/feature requirements and inspected current architecture. Not for routine changes within settled boundaries.
Read the brief and existing decisions under `docs/project/`, then relevant selected profiles from `.claude/framework/profiles/`. If project context is missing, use project-kickoff; do not infer product decisions from framework research or framework ADRs.
For missing or changed material choices, use design-interview and wait for actual answers. Reuse confirmed docs/project/design.json; do not re-interview for every change. Distinguish layered/clean structure from DDD, deployment, CQRS, events and sagas rather than offering them as one exclusive menu.
Compare the simplest architecture satisfying requirements with credible alternatives. Assess deployment, module/data boundaries, coupling, reliability, security, team/operational cost and testability. Apply KISS/YAGNI/DRY and relevant SOLID principles with concrete examples. DDD, hexagonal boundaries, modular monolith, microservices, EDA and CQRS need explicit trade-offs, not automatic inclusion.
Write/update `docs/project/architecture.md` and `docs/project/principles.md`. Create/update only consequential project ADRs using `.claude/framework/templates/project/adr.md`; preserve history by superseding accepted decisions. Use eng-planner for significant trade-offs and eng-reviewer independently for significant proposals. Proposed/accepted status must reflect actual authorization; source evidence is not model agreement.
Outputs: requirement-linked recommendation, necessary ADRs, assumptions, migration/rollback implications, acceptance checks and next action in STATE.md. Reconcile contradictions before irreversible action. No dependencies, infrastructure or credentials are provisioned by this skill.
