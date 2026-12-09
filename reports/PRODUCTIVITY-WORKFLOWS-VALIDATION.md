# Readiness, verification and CI repair — 2026-12-09

## Changes

- Worktree ready mode reads user-owned `.claude/framework/readiness.json` and reports configured executable, file/directory, environment-presence and IPv4 loopback port checks. It runs no project command, loads no .env, copies no private file and exposes no environment value. Unconfigured/failed prerequisites return 2; passing configured checks return 0. Presence does not prove dependency/version integrity, and ports are not reserved.
- `/verify` and the installed CLI expose fast/full modes over the existing gate engine. Fast requires explicitly selected gate names and lists omissions; it never qualifies completion. Full refuses a subset and preserves all configured blocking/advisory rules. Full success qualifies that gate stage only; current-source coverage, independent review and human approval remain separate.
- `/ci-fix` matches actual run/log source and environment, classifies the first causal failure, reuses bounded bugfix/verification/review procedures and reports local versus hosted validation separately. It adds no automatic remote rerun or model executor.
- Managed, packaged and tracked-source export inventories include the new skills. Readiness configuration is user-owned and excluded from managed payload replacement; an inactive example ships with the toolkit. No hook or permission grant was added.

## Executed checks

- Disposable committed source snapshot: 263 framework tests run, 262 passed, 1 skipped because PowerShell is unavailable locally. No staging of the user's source work was required.
- Seven gate-mode tests cover explicit subset execution, omitted-check reporting, fast completion refusal, full blocking failures, full execution versus preview, invalid selections, and absent configuration. Five added readiness tests cover no-config no-write behavior, presence checks without secret disclosure, missing prerequisites, occupied local ports and malformed/path-traversal input.
- Built-wheel lifecycle: PASS in an isolated environment, including fast/full CLI forwarding/execution, worktree readiness in a committed linked checkout and retention of user-owned readiness config through removal.
- Static source validator: PASS, 27 skills and 7 agents. Documentation contracts/examples and generated handbook/dashboard freshness pass their final source checks. Ten additional semantic scenarios are defined/linted; no measured model evaluation is claimed.
- Whitespace validation: `git diff --check` passes.

## Independent forward testing

An independent agent used only temporary fixtures and the actual skills/procedures/helpers:

1. Fast verification selected unit, omitted contract, discovered a failing test, preserved its assertion diagnostics and exited 1 with completion_eligible false.
2. Readiness passed existing tool/file checks and reported a missing dependency directory/environment variable as NOT_READY, exit 2. File snapshots were unchanged and environment values were absent from output.
3. A supplied local failure log matched the committed fixture SHA and actual command. The reproduced defect returned 500 rather than the required 401. A minimal fixture repair preserved the assertion and full verification passed both gates with one passing discovered test. Hosted validation stayed NOT_RUN.

No supported unresolved defect was reported. This qualifies local helper behavior and manually exercised procedures, not live slash-command interpretation.

## Limits

Local environment: macOS, Python 3.14 and local Git. Hosted CI access/reruns, native Claude invocation, live session switching, other platform runners and real project benchmarks were not executed. Existing full source-bound review receipts remain the completion-evidence owner; a fast result cannot replace them. The generic Codex skill validator's Claude-frontmatter incompatibility remains documented in the earlier worktree validation; native Claude metadata was not removed to satisfy it.

No project dependency installation, credential/global setting change, paid model run, remote mutation, commit, push or publication occurred. Package builds and smoke installs used temporary isolated environments.
