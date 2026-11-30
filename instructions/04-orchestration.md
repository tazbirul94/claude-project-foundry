# Orchestration and workflows
Route requests by intent, complexity, risk and dependencies. Fast: direct small fixes and discovery. Standard: plan, implement, test and review normal features. Deep: architecture, migrations, distributed systems and security-sensitive changes with approval checkpoints.

Lifecycle: requirements → architecture/plan → task decomposition → implementation → testing → independent review → security/quality gates → documentation → delivery. Skip irrelevant stages explicitly. Use parallel work only for independent tasks with isolated ownership or worktrees where supported. Set configurable limits on delegation depth, retries, review rounds, time and tokens; stop and report blockers when limits are reached. Do not promise hard enforcement unless implemented and tested.

Provide workflows for initialization, onboarding, feature, bug fix, refactoring, architecture, database migration, API/frontend development, security, performance, dependency upgrades, PR, release, incident investigation and documentation. Each defines entry conditions, agents/skills, artifacts, dependencies, gates, approval, failure recovery and completion.

Use concise structured handoffs: task_id, objective, status, files_inspected, files_changed, decisions, verified_facts, assumptions, validation, risks, blockers, next_action. Reference evidence instead of copying transcripts. Persist task state and resume safely. Review GSD/spec-driven alternatives before implementing equivalent functionality.

Expose natural-language entry points and supported commands/skills for init, onboard, plan, design, feature, fix, review, test, security, refactor, release, status and doctor. Verify actual registration syntax.
