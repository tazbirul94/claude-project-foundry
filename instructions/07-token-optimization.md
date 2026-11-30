# Token and productivity optimization
Optimize verified task success per cost, not shortest output. Keep CLAUDE.md small, load skills progressively, scope MCP tools, use targeted search and semantic navigation, compact handoffs and persistent verified state. Route routine work to cheaper supported models and complex/high-risk reasoning to capable models; configure names rather than assuming availability. Avoid needless agents, repeated reviews and duplicate instructions.

Evaluate RTK command-output compression and Caveman concise communication against baseline. Preserve compiler errors, failed assertions, security warnings and important diagnostics. Provide explicit raw-output bypass. Concise mode must not degrade code, documentation or safety-critical explanations. Verify compatibility with hooks and shell behavior.

Benchmark equivalent tasks with fixed repository revision, model/settings, acceptance criteria and documented cache conditions. Compare native baseline, core, RTK, concise mode, selective MCP and combined configuration. Repeat runs where feasible. Measure input/output/cache tokens, cost, latency, tool/agent calls, retries, first-pass success, rework, human intervention and unsupported claims. Mark unavailable metrics as not measured. Reject savings that materially degrade correctness. Do not invent percentages or extrapolate unsupported results.

Deliver reproducible benchmark fixtures, runner instructions, raw evidence and `reports/TOKEN-USAGE.md`. Ask before running costly evaluations.
