# Claude Project Foundry 0.3.0 validation
Date: 2026-11-30. Source base: 5945c04. Implementation revision: this change's Git history; raw current checks will be recorded in reports/evidence/foundry-checks.json.

Scope: directory/project rename, preview-first project initialization, exact-seed ownership, document-structure checking, schema-aligned examples and skills, standalone installed helper and nested settings validation. Existing eng-* entry points remain stable. Root project state remains NOT_STARTED; no user application is initialized by this maintenance work.

Current results are authoritative in the raw evidence index. Tests cover preview/no writes, repeat idempotency, existing project/state refusal, schema and examples, profiles, input/output symlinks, custom metadata preservation, rollback before/after state replacement, template/installed helpers, existing installer behavior, malformed nested settings and separation of document structure from semantic/application success.

Review: two bounded independent source review passes. Initial reviewer independently ran 46 tests; config-example/skill mismatch was identified and fixed, with extra regressions for canonical examples, custom metadata, symlink destinations and post-state-replacement failures. Final reviewer independently ran all 50 tests and template doctor successfully, found no remaining material defects in reviewed code/instructions, and identified a pending report link that has now been created and statically revalidated.

Limitations: document checks do not grade architecture/ADR quality or application behavior. Native skill selection/delegation, live MCP, real stack builds, Linux/Windows execution, token savings and paid/model evaluations remain unverified. Filesystem restoration covers ordinary exceptions under trusted exclusive local access, not crashes or concurrent writers. No global configuration, credentials, external installs or hosted GitHub settings changed.

Observed final local suite: **50 tests passed**; static validator passed with six skills/two agents; template doctor passed. Native inventory probing remains inventory-only, not Markdown semantic validation or actual model invocation. Clean-clone evidence is added after committing the implementation snapshot.
