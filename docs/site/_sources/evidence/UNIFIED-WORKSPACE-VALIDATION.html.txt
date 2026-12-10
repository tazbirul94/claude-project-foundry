# Unified workspace validation

Date: 2026-12-10. Changes are repository-local; no deployment or push was performed.

## Result

Tools, skills, workflows and reference pages use one dashboard shell and detail pane. The navigation is clustered into collapsible Work, Review & improve, and Guides & reference groups. Related pages appear in the same left-hand list as skill recipes. Guides use the dashboard's typography, colors, code blocks and mobile menu; there is no embedded iframe or second application.

The documentation builder emits a versioned public-page bundle from the existing rendered Markdown. The dashboard imports only the selected page into a restricted DOM allowlist, rebasing local images and routing internal links within the workspace. Native skill prompts remain available. No source-file fetching, model calls, installation, telemetry or external writes are triggered by navigation.

Existing reader/bookmark URLs enter the workspace with the original page and section. Static pages remain available as non-JavaScript/explicit standalone fallbacks. Collapse preferences use browser-local storage where available and contain only group expansion state. On mobile the shared menu stays reachable while reading long pages.

## Verification

- Full suite in a disposable committed source snapshot: **306 tests, 305 passed, one skipped** (PowerShell unavailable).
- Documentation renderer tests: 13 passed, including public bundle routing, section anchors, escaping and private-record exclusion.
- Skill-lab tests: 36 passed, including generated asset ownership and in-workspace menu targets.
- Existing documentation-contract tests: 16 passed.
- Built wheel and installed lifecycle: PASS. A temporary managed project generated the same dashboard assets and public-guide bundle, then completed the existing policy/worktree/provider fixture and removal checks.
- `node scripts/check_workspace_browser.mjs docs/skill-dashboard/index.html /tmp/foundry-unified-browser`: PASS in installed Chrome, with zero runtime exceptions. The existing `check_skill_dashboard_browser.mjs` command forwards to the same current checks.
- The same browser checks passed through `scripts/serve_docs.py` on a temporary loopback HTTP port.
- Browser checks cover 320, 390, 768, 1024 and 1440px widths, no horizontal document overflow, native skills to detailed guides and back, document search, mobile menu/Escape behavior, persisted group expansion, existing bookmarks/anchors, browser Back, generated-content injection boundaries, hook prompts and keyboard evaluation tabs.
- Desktop and mobile screenshots were inspected. Documentation/static validation, dashboard/handbook freshness and whitespace checks passed after regeneration.

## Review and limits

Local source review caught and repaired a competing hash writer in the evaluation panel that initially overwrote guide bookmarks during startup. The browser regression now exercises that entry path. Asset-manifest validation includes the new workspace module rather than bypassing ownership checks. Public Markdown remains the only content source; no private learning records were added to the bundle.

No independent agent review was run for this change. Local browser interaction tests are not a complete accessibility audit, hosted deployment verification or proof of model quality. File URLs and loopback HTTP were both tested; production hosting/cache configuration remains outside this local change. The installed browser is required only for the optional maintainer QA command, not normal workspace use or unit tests.
