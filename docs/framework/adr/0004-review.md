# 0004-review: Two read-only agents and explicit skills
Date: 2026-11-30. Status: implemented local candidate.
Source revision: starter SHA256 inventory in reports/evidence/starter-sha256.json; implementation revision recorded in STATE.md and Git history.
Context: standalone reusable framework, no global changes or unapproved third-party execution; native contracts must be verified.
Decision: Main conversation implements; planner and reviewer use Read/Grep/Glob, model inherit. Depth 1 and two review rounds are advisory.
Alternatives: Many specialized agents, autonomous team loops, hard-coded model aliases.
Consequences: Small registry and selective profile context; no runtime enforcement of token/time/delegation budgets.
Evidence: official skills/sub-agents/settings/hooks documentation snapshots under reports/evidence; installed CLI 2.1.332 help; pinned upstream-lock.json; tests/test_framework.py. Live invocation remains UNVERIFIED.
