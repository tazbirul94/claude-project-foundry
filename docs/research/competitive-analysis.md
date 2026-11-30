# Competitive analysis — 2026-11-30
Research scope: public official Claude documentation, installed Claude 2.1.332 CLI, GitHub repository metadata and pinned READMEs/manifests. Source revision before build: no existing Git repository; starter SHA256 inventory preserved. See reports/evidence/upstream-lock.json for exact machine-readable pins and sources; raw snapshots remain build-time evidence, never runtime context.

Methods: system curl with TLS validation; GitHub API repository/default-branch commit metadata; fetched source at that SHA. No upstream installer/code was executed. Python default certificate-store failure was bypassed using verified system curl, not TLS disabling. API archive state and redirects changed candidate identity assumptions; archived GSD was rejected, active open-gsd/gsd-core separately investigated. Spec/workflow ideas are independently implemented; no third-party source is bundled into runtime.

Decision owner: native Claude handles agents/skills/models/permissions; Python handles deterministic local install/gates; project owner handles acceptance. No competing orchestrator installed. Adopt native primitives; adapt only general planning/handoff/testing patterns. All installation candidates remain deferred or rejected. Vendor benchmarks are claims, not local measurements. License fields are metadata only; RTK manifest explicitly describes additional BUSL-1.1 engine code in its default binary. License/install-script approval remains a prerequisite to execution.

Official evidence: [skills](https://code.claude.com/docs/en/skills), [subagents](https://code.claude.com/docs/en/sub-agents), [settings](https://code.claude.com/docs/en/settings), [permissions](https://code.claude.com/docs/en/permissions), [hooks](https://code.claude.com/docs/en/hooks), [MCP](https://code.claude.com/docs/en/mcp), [models](https://code.claude.com/docs/en/model-config), [plugins](https://code.claude.com/docs/en/plugins), [marketplaces](https://code.claude.com/docs/en/plugin-marketplaces), [memory](https://code.claude.com/docs/en/memory). Official agent teams require an experimental environment opt-in and interactive sessions to spawn teammates; no teams enabled here. Native inventory enumeration does not validate Markdown metadata or establish model behavior; the malformed-metadata negative control also exited 0.

## gsd-build/get-shit-done
Canonical URL: https://github.com/gsd-build/get-shit-done

Exact source revision: `bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-05-31T13:34:35Z; archived=True.

Decision: **reject** — Archived upstream; do not install. Maintained alternatives must be separately authenticated.

Dependencies: Node installer; install scripts not audited. Strength: fresh-context planning. Weakness/security: archived ownership and installer risk. Overlap: phase/state management; substantial overlap. Context evidence: 329 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## obra/superpowers
Canonical URL: https://github.com/obra/superpowers

Exact source revision: `22f0b463e7a5e579904dd6211a520321035526f7`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-03T22:17:07Z; archived=False.

Decision: **adapt** — Use the general bounded plan/test/review pattern without copying or installing upstream content.

Dependencies: native plugin per README; hook audit pending. Strength: development workflow. Weakness/security: eager methodology and context overlap. Overlap: skills/workflows duplicate core owner. Context evidence: 14847 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## bmad-code-org/BMAD-METHOD
Canonical URL: https://github.com/bmad-code-org/BMAD-METHOD

Exact source revision: `6f79ae327c59d65be3ee502c0fd0fd625caa7978`. Verified date: 2026-11-30. License metadata: NOASSERTION; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T06:29:39Z; archived=False.

Decision: **defer** — Broader product methodology exceeds minimal core.

Dependencies: README: uv, Node 22+, Git; plugin variants. Strength: rich planning. Weakness/security: large process and tool footprint; API license unresolved. Overlap: specialist agents and orchestration overlap. Context evidence: 14458 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## github/spec-kit
Canonical URL: https://github.com/github/spec-kit

Exact source revision: `67f3e67f2ae2e59e43fed44bbaead65557a6edcc`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T19:06:38Z; archived=False.

Decision: **adapt** — Use specification/acceptance artifacts as a design pattern; no dependency.

Dependencies: Python project manifest and setup; exact install path pending audit. Strength: explicit contracts. Weakness/security: extra lifecycle artifacts. Overlap: spec workflows overlap work skill. Context evidence: 14337 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## Fission-AI/OpenSpec
Canonical URL: https://github.com/Fission-AI/OpenSpec

Exact source revision: `d0ee451308f09992e6adbf1693c3d4f4c37424ed`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T09:50:03Z; archived=False.

Decision: **defer** — Evaluate only if target needs long-lived change proposals.

Dependencies: Node manifest; installation audit pending. Strength: change tracking. Weakness/security: duplicate state owner. Overlap: change lifecycle overlaps task handoff. Context evidence: 11088 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## ruvnet/claude-flow
Canonical URL: https://github.com/ruvnet/ruflo

Exact source revision: `b610002c66a03dfd275a75f8c833cb4900593473`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T20:37:24Z; archived=False.

Decision: **reject** — Redirects to Ruflo; autonomous swarm infrastructure unnecessary.

Dependencies: Node manifest; extensive dependency review pending. Strength: broad coordination. Weakness/security: larger attack surface and unclear budget enforcement. Overlap: orchestration and memory duplicate native primitives. Context evidence: 35743 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## affaan-m/everything-claude-code
Canonical URL: https://github.com/affaan-m/ECC

Exact source revision: `4adeee6732a12d1540f49a4d50a38ce8c97f9a53`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-20T01:13:45Z; archived=False.

Decision: **defer** — Redirects to ECC; use curated core instead of a broad catalog.

Dependencies: Node/package/plugin paths; audit pending. Strength: wide capability catalog. Weakness/security: context and instruction overlap. Overlap: skills, hooks and agents overlap. Context evidence: 118458 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## rtk-ai/rtk
Canonical URL: https://github.com/rtk-ai/rtk

Exact source revision: `bec5b70bfd19d0bcafec08ee5b30a026958aec28`. Verified date: 2026-11-30. License metadata: Apache-2.0; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T15:10:04Z; archived=False.

Decision: **defer** — Benchmark correctness before compression; default binary has composite licensing concerns.

Dependencies: Cargo: rtk 0.49.0, Rust >=1.91; optional engine default; install not audited. Strength: output filtering. Weakness/security: may remove diagnostic context; Cargo states default engine BUSL-1.1 despite API Apache-2.0. Overlap: output compression distinct; can interfere with hooks. Context evidence: 23300 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## PleasePrompto/caveman
Canonical URL: UNVERIFIED; attempted https://github.com/PleasePrompto/caveman

Exact source revision: `UNVERIFIED`. Verified date: 2026-11-30. License metadata: UNVERIFIED; NOASSERTION is unresolved, not approval. Maintenance evidence: commit UNVERIFIED; archived=UNVERIFIED.

Decision: **reject** — Unverified guessed identity: fetch failed; not a trusted canonical source.

Dependencies: unknown. Strength: not evaluated. Weakness/security: source identity unavailable. Overlap: unknown. Context evidence: not measured; runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## oraios/serena
Canonical URL: https://github.com/oraios/serena

Exact source revision: `46f5dca7a0847be965bee988b4efa3ca14cedb3b`. Verified date: 2026-11-30. License metadata: NOASSERTION; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-27T15:49:38Z; archived=False.

Decision: **defer** — Opt-in only for repos where semantic navigation beats native search.

Dependencies: pyproject/README; tool/runtime audit pending. Strength: symbol navigation. Weakness/security: language-server scope and write access; license unresolved. Overlap: semantic code navigation complements native tools. Context evidence: 15472 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## upstash/context7
Canonical URL: https://github.com/upstash/context7

Exact source revision: `4bd22b292aa48f37fb5789a36b4575bbc5cedf48`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T12:54:08Z; archived=False.

Decision: **defer** — Opt-in for frequently changing library docs after connection approval.

Dependencies: Node manifest; network service; auth plan pending. Strength: versioned documentation. Weakness/security: external content, network and tool context. Overlap: documentation retrieval overlaps direct official docs. Context evidence: 13039 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## github/github-mcp-server
Canonical URL: https://github.com/github/github-mcp-server

Exact source revision: `1a3b6a7a9151343200f3566ac24ea5db29f7319e`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-27T12:59:00Z; archived=False.

Decision: **defer** — Native local git is enough until remote operations requested.

Dependencies: Go/binary or remote service per README; credentials approval needed. Strength: official remote tool source. Weakness/security: token scopes, writes and network trust. Overlap: remote repository operations distinct. Context evidence: 131076 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## microsoft/playwright-mcp
Canonical URL: https://github.com/microsoft/playwright-mcp

Exact source revision: `5acc195d2e4ebb9283d3465e765082bbb7a6544c`. Verified date: 2026-11-30. License metadata: Apache-2.0; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T10:46:02Z; archived=False.

Decision: **defer** — Enable only when browser tests require it.

Dependencies: Node/browser runtime per README; installation approval needed. Strength: interactive browser. Weakness/security: browser data and external navigation. Overlap: browser automation distinct. Context evidence: 70759 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## modelcontextprotocol/servers
Canonical URL: https://github.com/modelcontextprotocol/servers

Exact source revision: `b502fd9fc711de7285977396db3b8a732d1c9f64`. Verified date: 2026-11-30. License metadata: NOASSERTION; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-27T09:38:51Z; archived=False.

Decision: **defer** — Reference filesystem server is unnecessary when native tools suffice; database/cloud/API servers need named scope.

Dependencies: server-specific dependencies and licenses unresolved. Strength: reference implementations. Weakness/security: broad file/data access; no generic database/platform server approval. Overlap: filesystem duplicates native read/edit. Context evidence: 10844 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## JuliusBrussee/caveman
Canonical URL: https://github.com/JuliusBrussee/caveman

Exact source revision: `41d4d9afb04a62a4ced3285326998b44895493b1`. Verified date: 2026-11-30. License metadata: Apache-2.0; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T06:19:03Z; archived=False.

Decision: **defer** — Canonical candidate distinguished from caveman-mode; no vendor savings accepted as local evidence.

Dependencies: README now skill + local proxy + app; setup audit pending. Strength: concise answers and recoverable output claims. Weakness/security: proxy/hook compatibility and diagnostic preservation untested. Overlap: concise style overlaps short-output policy; proxy is distinct. Context evidence: 28458 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## tohmsc/caveman-mode
Canonical URL: https://github.com/tohmsc/caveman-mode

Exact source revision: `a588b611800def5f8357a2e77244668870073017`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-04-04T07:22:11Z; archived=False.

Decision: **reject** — Different project; do not confuse with JuliusBrussee/caveman.

Dependencies: skill installation per README. Strength: small style surface. Weakness/security: no local correctness/cost evidence. Overlap: style-only skill overlaps normal concise instructions. Context evidence: 1088 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.

## open-gsd/gsd-core
Canonical URL: https://github.com/open-gsd/gsd-core

Exact source revision: `bbf5e4981cc491d723c72818ecf0da81019dc8ac`. Verified date: 2026-11-30. License metadata: MIT; NOASSERTION is unresolved, not approval. Maintenance evidence: commit 2026-11-30T07:30:12Z; archived=False.

Decision: **defer** — Active separately named alternative; no need for a second orchestrator.

Dependencies: Node package per README; lifecycle source audit pending. Strength: structured milestones. Weakness/security: extra orchestration and install surface. Overlap: phase orchestration overlaps work skill. Context evidence: 5922 README bytes (not runtime tokens); runtime overhead NOT_MEASURED. Compatibility: documentation/source inspection only; no installation or live Claude execution. Setup/install source is not fully audited and must be inspected at the pinned revision before any execution.
