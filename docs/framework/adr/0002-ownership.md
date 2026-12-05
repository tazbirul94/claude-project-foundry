# 0002-ownership: Hash ownership and reversible local installation
Date: 2026-11-30. Status: implemented local candidate.
Source revision: starter SHA256 inventory in reports/evidence/starter-sha256.json; implementation revision recorded in STATE.md and Git history.
Context: standalone reusable framework, no global changes or unapproved third-party execution; native contracts must be verified.
Decision: Append a managed CLAUDE.md block, preserve settings keys, store original bytes in ignored manifest, refuse changed managed files. Editable gates are outside immutable ownership.
Alternatives: Overwrite existing configuration; forced three-way merge; global installer.
Consequences: Safe refusal may require exporting local edits; manifest is sensitive and not crash-safe or concurrency-safe.
Evidence: official skills/sub-agents/settings/hooks documentation snapshots under reports/evidence; installed CLI 2.1.332 help; pinned upstream-lock.json; tests/test_framework.py. Live invocation remains UNVERIFIED.
