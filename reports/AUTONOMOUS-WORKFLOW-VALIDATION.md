# Autonomous workflow validation — 2026-12-09

Base: 6cf53cf8f7b7f147cb447413a5f3d66c9a118a39 (feature/claude-codex-integration).
Work branch: feature/autonomous-project-workflow in its isolated linked checkout. The base branch/source checkout are preserved; no integration-branch edits, commits, pushes or deployment occur.

The supplied Notion page remains inaccessible; README, Skills, workflow, hooks and practices coverage is missing. Inventory derives only from verifiable base Git blobs. A delegated inventory task wrote the two inventory artifacts before hitting a service usage limit; its independent final review did not complete. The parent verified inventory partition/hashes locally; no unavailable review is claimed or retried through paid calls.

## Implemented and changed files

- Claude and Codex autonomous-project entries read .claude/framework/portable-workflows/autonomous-project.md.
- scripts/workflow.py and its installed wrapper implement plan/setup/implement/resume plus checkpoint, verify, review and handoff commands. The active agent performs real setup/code/review work; no LLM/background executor is hidden in the helper.
- .claude/framework/capability-inventory.json and docs/autonomous-capabilities.md contain 282 capability groups / 411 included assets / 748 explicit exclusions covering all 1159 tracked base paths. Every included SHA-256 was checked against exact base Git blob bytes; required purpose/prerequisite/runtime/usage/side-effect metadata was checked. Inventory values remain static source claims, not live qualification.
- Installer/export/package changes ship three Codex entry folders and a marked application AGENTS.md block. Existing AGENTS bytes including CRLF content survive merge and exact removal restoration; changed managed content blocks updates. Source-maintenance instructions are not copied as app instructions. Hook defaults/settings are unchanged.
- README, workflow/installation/runtime guides, helper reference, capability index, catalog/scenario definitions and generated outputs are updated.

## Executed verification

- 281 framework tests run in a disposable committed source snapshot: 280 passed, 1 skipped because PowerShell is unavailable locally. An earlier run exposed an AGENTS collision allow-list omission; it was fixed and this suite passed afterward.
- Final 14 workflow tests passed after a small handoff metadata improvement. They cover no-write plan; passing/failed idempotent setup; real test/code edits; fast/full gates; stale source/branch resume; check-induced source changes; two total verification/review repair rounds; secret-bearing text rejection/no raw output persistence; managed AGENTS preservation/update refusal; and separate state storage per linked worktree.
- `python3 scripts/check_workflow.py`: both claude and codex runtime-parameter fixtures passed all four modes. The fixture establishes a passing existing baseline, adds an actual failing addition test, captures exit 1, refuses unrelated drift, repairs the real code, runs focused/full checks, corroborates the fixture-specific diff/assertions and emits a current handoff. Its exact resume command was executed successfully on this local POSIX environment. This is not a general automated semantic review or native model invocation.
- Built-wheel lifecycle passed, including installed dual-runtime entry paths, shared AGENTS and standalone workflow helper plan in a linked checkout. Existing profile/update/removal checks also passed.
- Codex generic frontmatter validation passed and native app-server skills/list discovered autonomous-project without a thread/model turn. Claude source metadata validation passed (30 skills / 7 agents); the existing native plugin inventory probe enumerated the entry. Its malformed negative control also passes, so it is not claimed as full metadata/native semantic validation.
- Static/docs checks and generated handbook/dashboard freshness pass after final regeneration; semantic scenario fixtures are linted, not executed as model evaluations. Whitespace checks pass.

## Safety and remaining qualification

The helper stores minimal state in each worktree's Git administration and never records/prints raw gate output. Review statements are agent-supplied, not authenticated independent attestations. It does not sandbox commands; actual gate side effects must be inspected. Resume checks the named branch, HEAD, safe Git-visible file/index hashes and gate configuration. Private/ignored content is excluded, changed tracked private paths block, and large/submodule snapshots require qualification. No automatic reset/stash, force unlock, new hook or external write is introduced.

Native Claude/Codex model-driven delivery and hosted/cross-platform runs were not executed. Exact entry invocations are in README and the workflow guide. Notion sections and unavailable dependencies remain explicit gaps. Independent final semantic review is UNVERIFIED due to the reviewer usage limit; parent inspection, real fixtures and regression tests are the available evidence. No token/productivity savings, human acceptance or production readiness is claimed.

The integration branch remains at the pinned base with its original source/settings intact. The workflow branch is local, uncommitted and unpushed. Temporary fixture/snapshot commits occurred only in disposable repositories, not this branch.

Final staging correction: binary-derived diagram descriptions in the inventory were replaced with reviewed text, Markdown whitespace was normalized, and source/docs/freshness checks were rerun before publication. Source hashes and base asset partitioning remain unchanged.
