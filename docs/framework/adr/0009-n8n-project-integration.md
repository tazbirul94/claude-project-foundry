# ADR-0009: Version-verified n8n integration with explicit reliability decisions
Date: 2026-12-02. Source base: 615624f. Status: accepted for local framework implementation; not product architecture or runtime qualification.

Context: add n8n automation to an existing application, including meaningful idempotency and race-condition decisions. No n8n/n8n-cli executable or target instance is available locally. Current official n8n documentation distinguishes built-in administrative Server CLI from remote CLI and connected lifecycle tools; their capabilities cannot be assumed interchangeable or installed.

Decision: one n8n-workflow-integration skill owns discovery, version-aware artifact authoring, relevant reliability/trust ADRs, validation planning and authorized handoff. It reuses existing application contracts, testing and review skills; it does not initialize a new application, install upstream skills, connect credentials or publish workflows automatically. Unknown node/schema contracts block executable JSON; syntax parsing is not runtime validation. Required/optional/conditional arguments follow the current native skill conventions.

Provide five proposed reusable decision templates covering idempotency, cross-writer concurrency, delivery/recovery, contract evolution and trust boundaries. Distinct event IDs can still race, and durable publication can still duplicate deliveries, so these invariants have separate decisions and tests. Accepted product choices require actual owner authorization. No default business architecture or exactly-once effect guarantee is imposed.

Alternatives: import the entire upstream skill stack (requires tools/permissions not established here); fabricate a universal workflow/validator (unsupported); treat one execution/deduplication flag as end-to-end reliability (incorrect boundary); generate accepted ADRs for every pattern (manufactures requirements/approval).

Consequences: one additional model-selectable skill and direct on-demand references/templates; runtime token cost unmeasured. Local tests can verify metadata, documentation and distribution, not n8n graph semantics, credentials or integration behavior. Import/identity collision and irreversible side effects need explicit scope, backup and recovery. No new hooks, packages, remote service or permission grants enabled.

Evidence: [n8n skill manual](../../reference/skills/n8n-workflow-integration.md), [ADR guide](../../adr-guide.md), [qualification](../../../reports/N8N-INTEGRATION-VALIDATION.md). Primary sources were inspected 2026-12-02 and recorded in reports/evidence/n8n-integration-sources.json. Independent final reviewer remains unavailable following its previously observed usage limit.
