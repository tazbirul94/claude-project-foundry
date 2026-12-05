# Verification, evidence and completion
[Handbook](README.md) · [CLI reference](reference/helpers.md)

## Different checks answer different questions
| Check | What it establishes | What it does not establish |
|---|---|---|
| Foundry unit/regression suite | Covered helper/installer/choice behavior under local fixtures | Your application or live model task success |
| Static source validator | Supported metadata subset, links, byte budgets, workflow markers | Complete native schema or semantic quality |
| Documentation checker | Guide coverage, source metadata alignment, internal references, generated SVG vocabulary/dimensions, example structural validity | Live UI, semantic architectural suitability or application builds |
| Native inventory probe | Enumerated component paths in temporary wrapper | Full Markdown metadata validation; its malformed negative control also passes on tested CLI |
| doctor | Its local template/ownership/configuration subset | Every inherited setting, MCP connectivity or model availability |
| project.py check | Known fields, documents, pending markers and existing design pending status | Accepted design or correct implementation |
| design.py check | Recorded choices/details and schema pins structurally consistent | Actual user interaction, schema dialect compatibility or generated application success |
| Actual application commands | Only behavior covered by their execution and assertions | Unrun suites, production readiness or unsupported guarantees |

## Evidence record
For an executed check, record the source revision/working tree, exact command, exit code, relevant raw diagnostics, scope and omissions. Redact secrets before committing. Evidence statuses are VERIFIED, INFERRED, ASSUMPTION, UNVERIFIED, BLOCKED and FAILED. A passing test is scoped evidence; agreement between models is not proof.

Examples here are synthetic documentation fixtures. A design example can pass the structural checker while its application correctness is explicitly NOT_VERIFIED. A planning-only task can finish after relevant document checks; it must not claim application gates ran. Empty gates return 2 rather than establish success. Deferred tests are NOT_IMPLEMENTED. Missing tools are missing tools, not permission to fabricate output or install them automatically.

## Before delivering an application slice
Inspect actual diff and contracts; run relevant actual project checks; independently review significant changes; revalidate actual fixes; update application state/roadmap and remaining risks. Bound retries/reviews under policy. If requirements or source changed, invalidate stale evidence. Authorization for the task does not imply package/global/credential/paid/destructive actions.

## Before maintaining Foundry
Run the relevant regression suite plus static/docs checks. Use native inventory probing only when native definitions change or the review requires it. Record skipped checks and reasons. A docs-only change does not justify paid model evaluation; actual native behavior remains unqualified until an approved isolated run is observed. Platform/stack coverage must be demonstrated before being claimed.
