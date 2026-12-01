---
name: framework-audit
description: Audit one framework area using inspected files and deterministic evidence.
disable-model-invocation: true
---
Input: $ARGUMENTS: prompts, skills, agents, context, security, integrations, benchmarks, improvement, reporting or updates. If omitted, audit local configuration. Read `.claude/framework/policy.md` and only relevant artifacts. Use `python3 .claude/framework/framework.py doctor`; inspect managed file changes, permissions and selected hooks. For updates read pinned upstream evidence; research is read-only and no installations are authorized. For benchmarks use the evaluation protocol; obtain approval before model calls. Output findings with ID, severity, inspected revision, evidence, recommendation, revalidation and next action. Limit review to two rounds. Report unavailable checks honestly.
