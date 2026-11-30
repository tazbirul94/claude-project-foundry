# 0003-integrations: Keep integrations and compression off
Date: 2026-11-30. Status: implemented local candidate.
Source revision: starter SHA256 inventory in reports/evidence/starter-sha256.json; implementation revision recorded in STATE.md and Git history.
Context: standalone reusable framework, no global changes or unapproved third-party execution; native contracts must be verified.
Decision: No external orchestrator, MCP or compression by default. Pin research revisions; approve source/installer and credential use separately.
Alternatives: Enable RTK, Caveman, Context7 and Serena by default.
Consequences: Avoids untested dependencies and overhead; no measured savings or live connection claims.
Evidence: official skills/sub-agents/settings/hooks documentation snapshots under reports/evidence; installed CLI 2.1.332 help; pinned upstream-lock.json; tests/test_framework.py. Live invocation remains UNVERIFIED.
