# 0001-native-core: Use a native project-local core
Date: 2026-11-30. Status: implemented local candidate.
Source revision: starter SHA256 inventory in reports/evidence/starter-sha256.json; implementation revision recorded in STATE.md and Git history.
Context: standalone reusable framework, no global changes or unapproved third-party execution; native contracts must be verified.
Decision: Native skills/subagents plus deterministic scripts; adapt general spec/handoff ideas without copying an orchestrator.
Alternatives: Full GSD/BMAD/Superpowers orchestration; custom scheduler; native plugin.
Consequences: Fewer dependencies and discovery surfaces; no automatic orchestration enforcement. Native plugin/marketplace packaging deferred until invocation tested.
Evidence: official skills/sub-agents/settings/hooks documentation snapshots under reports/evidence; installed CLI 2.1.332 help; pinned upstream-lock.json; tests/test_framework.py. Live invocation remains UNVERIFIED.
