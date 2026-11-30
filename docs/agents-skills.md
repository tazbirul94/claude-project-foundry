# Capability registry
| Capability | Owner | Invocation | Access |
|---|---|---|---|
| Stack detection/check setup | eng-onboard skill | `/eng-onboard` | normal native permissions |
| Task workflow | eng-work skill + main conversation | `/eng-work <intent> <objective>` | normal native permissions |
| Resume | eng-status skill | `/eng-status` | no automatic model call from scripts |
| Audit areas | eng-audit skill | `/eng-audit <area>` | no automatic installation |
| Architecture trade-offs | eng-planner agent | ask Claude to use eng-planner | Read/Grep/Glob |
| Independent review | eng-reviewer agent | ask Claude to use eng-reviewer | Read/Grep/Glob |
| Stack implementation | main conversation + selected profile | eng-work | existing project boundaries |
| Routing/checks | framework.py | route/gate/doctor | gate executes argv only with --execute |

Backend/frontend/QA/security/platform/documentation work use profiles/workflows, not overlapping specialized agents. The reviewer cannot run tests: the main conversation supplies actual raw check evidence and reviewer identifies missing evidence. Read-only tool inventory limits offered tools but is not a filesystem sandbox. All skill invocation is explicit (`disable-model-invocation: true`). Native paths are inventory-enumerated; frontmatter is documentation/static-checked; semantic behavior still needs approved live evaluation.
