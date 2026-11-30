# Golden authoring examples
Prompt: inspect the actual contract, implement a bounded behavior, test authorization/failure paths and report command exits. Use templates/task.md.
Skill: runtime/.claude/skills/eng-work/SKILL.md supplies verified native frontmatter, explicit input, steps, outputs and failure handling without tool grants.
Agent: runtime/.claude/agents/eng-reviewer.md supplies scoped read-only responsibility, input/output handoff, model inheritance and done criteria.
Rule: templates/CLAUDE.md points to runtime policy and commands; profile details stay outside startup context.
Hook: runtime/.claude/framework/hooks/protect.py includes malformed-input behavior and documented coverage limits.
These are framework examples; live semantic performance remains unmeasured.
