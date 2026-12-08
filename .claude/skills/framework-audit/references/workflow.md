# Detailed procedure

Use the input contract in SKILL.md; resolve its required information before dependent actions.

Input: the resolved request: prompts, skills, agents, context, security, integrations, benchmarks, improvement, reporting or updates. If omitted, audit local configuration. Read `.claude/framework/policy.md` and only relevant artifacts. Use `python3 .claude/framework/framework.py doctor`; inspect managed file changes, permissions and selected hooks. For updates read pinned upstream evidence; research is read-only and no installations are authorized. For benchmarks use the evaluation protocol; obtain approval before model calls. Output findings with ID, severity, inspected revision, evidence, recommendation, revalidation and next action. Limit review to two rounds. Report unavailable checks honestly.

For skill inventory/scoring or improvement, follow [the skill lab procedure](../../../framework/skill-improvement.md). Use scan for evidence, create at most two isolated candidates per baseline, and keep promotion explicit. Structural scores never substitute for executed behavior evaluations.

For project-driven improvement requests, follow [the learning queue procedure](../../../framework/project-learning.md): actual sanitized use observations, one active skill cycle, matched baseline/candidate benchmarks, existing reviewed promotion/rollback, close and refresh/report before the next skill. Never infer measured improvement from project use or structural scores.

Routine users can invoke /learn and /benchmark directly. The main conversation performs helper execution and evidence-file work; do not make manual Python commands or JSON entry the default user handoff.
