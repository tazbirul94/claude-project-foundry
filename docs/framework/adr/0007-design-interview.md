# ADR 0007: Responsibility-based skills and guided design choices
Date: 2026-12-01. Status: implemented local candidate under the user's request. Source base: 3921980.

Context: the user wants skill names that describe their implementation, and interactive choices about architecture, patterns, backend, validation and dummy versus supplied-schema entities before code generation.

Decision: rename six skill identities to project-kickoff, architecture-design, implement-change, codebase-onboarding, project-status and framework-audit. Add design-interview and backend-scaffold. Do not retain duplicate aliases. Existing planner/reviewer agents keep their names and read-only responsibilities. The optional installer removes obsolete owned paths through its existing ownership mechanism; user-edited managed paths still block update.

Canonical questionnaire data is design-options.json; the native skill asks small batches using available question UI or numbered chat, records actual answers and waits before dependent generation. A read-only helper validates conditions, enums, current-value-bound confirmations and schema artifact pins. Deployment, layering, DDD, CQRS, event communication and saga coordination remain separate axes. None of these choices implies installing a package or connecting to a service.

Supplied schema mode requires a local sanitized artifact, inspection and SHA-256 pin; missing/changed artifacts block dependent scaffolding. Hashes and self-reported confirmations do not prove semantic acceptance. No persistence still permits domain/request models. Dummy entities, no generated validation and deferred tests are explicit modes with omissions recorded; none is silently swapped for another mode.

Alternatives: rename only (insufficient); one exclusive menu mixing architecture/DDD/CQRS/sagas (misleading); eager all-task questionnaire (excessive context/interruptions); hardcoded architecture defaults (not responsive to requirements); separate orchestrator (unnecessary).

Consequences: seven model-selectable skills plus one explicit audit skill; more discovery metadata than 0.3.0, with costs unmeasured. Existing settled projects are not automatically re-interviewed. Native prompting/delegation and actual backend generation remain unverified by deterministic tests. Backend profiles are guidance, not a claim that arbitrary stacks/packages are qualified.

Evidence: docs/design-interview.md links official Claude skills and Microsoft CQRS/Saga/event-driven references checked on 2026-12-01. tests/test_design.py covers conditional questions, contradictions, confirmation changes, schema absence/mutation/path refusal, no-validation/deferred tests, no-persistence models and standalone helper behavior. Source/report evidence is recorded in reports/DESIGN-INTERVIEW-VALIDATION.md.
