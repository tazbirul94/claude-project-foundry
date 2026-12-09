---
name: autonomous-project
description: "Plans, prepares or implements a scoped project task and resumes it from source-aware checkpoints. Use for agent-led setup/feature delivery with actual checks, bounded review repairs and handoff."
---
# Autonomous project workflow

Invoke $autonomous-project plan, setup, implement or resume with the task/criteria or run id. With no clear mode, inspect and plan read-only.

Read applicable AGENTS.md, then the [shared procedure](../../../.claude/framework/portable-workflows/autonomous-project.md) directly. Load relevant entries from the [base capability inventory](../../../.claude/framework/capability-inventory.json) and verify actual tools/source before use. The active agent implements code and performs review; workflow.py records state/checks and does not call a model or certify its own findings.

Use native Codex skills only when available; Claude slash commands, agents and hooks are not Codex features. Reuse inspected portable commands and existing procedures rather than inventing a translation. Continue authorized reversible local work through the selected mode, preserve unrelated edits, and pause for required missing inputs, destructive actions, secret access or external writes. New hooks remain opt-in and repairs are bounded to two. Return actual checks, unresolved issues and the helper's exact resume command; never fabricate passing or independent review.
