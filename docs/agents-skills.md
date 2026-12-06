# Capability registry
| Need | Owner | Explicit invocation | Automatic eligibility |
|---|---|---|---|
| New product requirements, initial decisions and first slice | project-kickoff skill | /project-kickoff <project description> | yes, product-start description |
| Choice interview and recorded preferences | design-interview skill | /design-interview | yes, missing material design choices |
| Backend skeleton with chosen data/validation | backend-scaffold skill | /backend-scaffold <objective> | yes, backend scaffolding request |
| Architecture, principles, consequential project ADRs | architecture-design skill | /architecture-design <question> | yes, material design request |
| Features, fixes, refactoring and tests | implement-change skill + main conversation | /implement-change <intent> <objective> | yes, scoped engineering request |
| Existing application onboarding | codebase-onboarding skill | /codebase-onboarding | yes, existing-code onboarding |
| Project progress/resume | project-status skill | /project-status | yes, status/resume request |
| Iteration/local MR security, evidence and ADR review | iteration-review skill + eng-reviewer | /iteration-review <scope/base/criteria> | yes, scoped implementation/MR/security review |
| Parallel work / local Git conflicts | resolve-conflicts skill | /resolve-conflicts <scope> | yes, collaboration/conflict request |
| unit-testing | unit-testing skill | /unit-testing <scope> | yes, specific testing request |
| integration-testing | integration-testing skill | /integration-testing <scope> | yes, specific testing request |
| load-testing | load-testing skill | /load-testing <scope> | yes, specific testing request |
| performance-testing | performance-testing skill | /performance-testing <scope> | yes, specific testing request |
| n8n automation in an existing application | n8n-workflow-integration skill | /n8n-workflow-integration <goal> | yes, scoped n8n integration request |
| Framework catalog audit | framework-audit skill | /framework-audit <area> | no, explicit only |
| Substantial architecture alternatives | eng-planner agent | ask Claude to use eng-planner | description-based delegation, read-only |
| Independent significant-change review | eng-reviewer agent | ask Claude to use eng-reviewer | description-based delegation, read-only |

Project state: root STATE.md/ROADMAP.md and docs/project/. Framework history: docs/framework and reports. Profiles are guidance selected by actual project/stack; their presence does not load them all. The main conversation owns ordinary implementation. Explicit orchestrate requests run backend/frontend/tester/QA/bugfix roles sequentially; no parallel writers or nested delegation.
Task skills are model-selectable except explicit infrastructure/audit entry points. Native matching is not guaranteed. Planner/reviewer retain Read/Grep/Glob; delivery writers have scoped Edit/Write/Bash, while QA has Bash but no Edit/Write inventory. Bash is not a sandbox. All roles inherit model preferences and existing permissions. [Sequential role contracts](sequential-delivery.md).

The design questionnaire is canonical data under .claude/framework/design-options.json. Read-only design.py checks confirmations bound to values, conditional questions and pinned schema artifacts; it never claims semantic approval, installs dependencies or generates a backend without the native skill/main conversation. See design-interview.md and skill-migration.md.
