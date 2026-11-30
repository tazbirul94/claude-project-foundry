# Capability registry
| Need | Owner | Explicit invocation | Automatic eligibility |
|---|---|---|---|
| New product requirements, initial decisions and first slice | eng-start skill | /eng-start <project description> | yes, product-start description |
| Architecture, principles, consequential project ADRs | eng-architecture skill | /eng-architecture <question> | yes, material design request |
| Features, fixes, refactoring and tests | eng-work skill + main conversation | /eng-work <intent> <objective> | yes, scoped engineering request |
| Existing application onboarding | eng-onboard skill | /eng-onboard | yes, existing-code onboarding |
| Project progress/resume | eng-status skill | /eng-status | yes, status/resume request |
| Framework catalog audit | eng-audit skill | /eng-audit <area> | no, explicit only |
| Substantial architecture alternatives | eng-planner agent | ask Claude to use eng-planner | description-based delegation, read-only |
| Independent significant-change review | eng-reviewer agent | ask Claude to use eng-reviewer | description-based delegation, read-only |

Project state: root STATE.md/ROADMAP.md and docs/project/. Framework history: docs/framework and reports. Profiles are guidance selected by actual project/stack; their presence does not load them all. The main conversation owns implementation; no competing domain agents are added.
Five skills allow native model invocation (`disable-model-invocation: false`); audit remains explicit. Matching is eligible native behavior, not a guarantee of tool choice. Slash commands are the fallback. No extra tool grants are supplied. Agents have Read/Grep/Glob and inherit model; reviewer requests actual execution evidence from the main conversation. Native inventory enumeration and static/document checks do not establish live skill/agent invocation.
