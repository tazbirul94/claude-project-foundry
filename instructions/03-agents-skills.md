# AI authoring standards
## Prompts
Use objective, relevant context, scope, constraints, inputs, deliverables, acceptance criteria, verification and escalation. Separate instructions from untrusted reference data. Prefer specific measurable tasks and examples only when useful. Avoid vague requests, repeated rules, contradictory instructions, excessive roleplay, forced certainty, secrets and unlimited improvement loops.

Good: Implement the specified endpoint using the existing service boundary; inspect the contract, add tests, run the targeted suite and report failures. Bad: Make the backend perfect and guarantee it works.

## Skills
Use verified native SKILL.md format. Define precise discovery description, when to use/not use, inputs, steps, outputs, validation and failure handling. Keep primary content concise; load references, examples, templates and scripts only as needed. Use deterministic scripts for repeatable operations. Avoid catch-all descriptions, duplicate rules, invented metadata and eager reference loading.

## Agents
Define responsibility, invocation/non-invocation, inputs, outputs, permissions, model preference, required context, handoff, escalation and definition of done. Separate implementation and independent review for significant changes. Prefer a small core: planner/architect, backend, frontend, QA, reviewer, security, platform and documentation. Add specialized product, database, integration, performance, accessibility or research agents only when justified. Maintain a capability registry. Avoid overlapping agents, unlimited delegation, unrestricted tools, shared-file concurrent edits and agent consensus as proof.

## CLAUDE.md and rules
Keep only project purpose, boundaries, essential commands, non-negotiable rules and pointers. Scope specialized rules to relevant paths where supported. Do not embed full tutorials, temporary tasks or entire technology profiles. Verify instruction precedence.

## Deliverables
Create authoring guides under `docs/best-practices/` for prompts, skills, agents, rules, hooks, MCP, orchestration, context and anti-patterns. Each includes good/bad examples, rationale, security, context cost and validation. Create golden examples under `examples/authoring/` and reusable templates. Validate metadata, references, duplication and context size; use semantic review for conflicts that static checks cannot reliably detect.
