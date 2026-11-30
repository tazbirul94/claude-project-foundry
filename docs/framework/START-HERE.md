# Claude Project Foundry usage

This guide remains available when the root README is rewritten for your application.

Open Claude at the project root and use `/eng-start <actual project description>` for a new application or `/eng-onboard` for existing code. Continue with normal requests or `/eng-work <intent> <objective>`; `/eng-architecture` covers material design decisions and `/eng-status` resumes project state.

The starter uses root native `.claude/` assets; no plugin or installer is needed. The main conversation implements, a planner assists substantial trade-offs and an independent reviewer examines significant changes. Matching skill selection is model-directed and unverified by static checks.

Canonical instructions:

- [Project setup, initializer, configuration and application checks](../project-setup.md)
- [Skill and agent responsibilities](../agents-skills.md)
- [Security boundaries](../security.md)
- [Template architecture decision](adr/0006-project-foundry.md)
- [Latest local validation](../../reports/FOUNDRY-VALIDATION.md)

Product records live under docs/project/ and root STATE.md/ROADMAP.md. This directory contains framework construction history, not application progress. Do not copy framework ADRs as product decisions. Application setup/check commands belong in your application's README; framework self-tests do not establish application correctness.
