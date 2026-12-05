# Historical framework build roadmap
This is the 0.1.0 build roadmap, not the application roadmap. ADR 0005 changes primary distribution to a cloneable project template.

# Roadmap
## Minimal viable core
Native project-local skills + two read-only agents + selective profiles; deterministic Python install/update/uninstall/doctor/route/gate; evidence-first handoffs. No third-party orchestrator, MCP or global installer.

| Phase | Result | Remaining gate |
|---|---|---|
| Discovery | local inspection and official/upstream snapshots | license/install audits before external use |
| Architecture | four ADRs, ownership boundaries, distribution decision | none for local candidate |
| Minimal core | reversible installer and runtime policy | crash/concurrency hardening deferred |
| Agents/skills | four skills, two agents; native inventory validation (not markdown-schema validation) | approved live invocation |
| Orchestration/profiles | explicit routes, workflows, selective stack guidance | target-stack qualification |
| Approved integrations | none approved; disabled catalog/templates | approval and isolated setup/source review |
| Security/optimization | opt-in tested path guard, review fixes, raw diagnostics | no sandbox guarantee; token experiments unmeasured |
| Validation | local tests, native validator, evaluation protocol | live model/stack and cross-platform checks |
| Release | version 0.1.0 local candidate, Git history and reproducible checks | public release/production-readiness withheld |

Next: approve a bounded trusted Claude invocation/evaluation budget, then qualify actual skill discovery, agent invocation and hook dispatch; run selected stack onboarding in an isolated real project; run CI on Linux/Windows before expanding support. External installs require a separate named approval after source audit. No automatic scheduled work.
