# Skill lab usability and comparison qualification — 2026-12-03

Source base: d208007. Scope: improve the existing lab without adding a model runner, agent, dependency, permission, hook, service or write API. Root application STATE/ROADMAP remain untouched.

## Findings and changes

| ID | Severity / status | Inspected problem and implemented result |
|---|---|---|
| LAB2-001 | Medium / resolved locally | Stored result envelope fields were merged after validated scores. Unexpected top-level fields could override displayed summaries. Envelopes now require exactly id/at/record and a timezone-bearing timestamp; reimports validate the existing envelope. A regression rejects supplied score/valid overrides. This is display/data integrity within a trusted local workspace, not a privilege bypass. |
| LAB2-002 | Medium / resolved locally | Result authoring required manual hashes/case duplication. Read-only prepare-eval pins actual baseline/candidate and suite hashes, assertions/repetitions and suggested artifact paths. Grades/provenance remain null and import rejects unfinished templates. The dashboard can download the selected snapshot's template when its suite exists. |
| LAB2-003 | Low / resolved locally | Comparison output showed aggregate scores but left individual changes and measurement gaps implicit. CLI and dashboard now expose assertion transitions, explicit blockers and token/elapsed-second values/deltas, with null retained as not measured. Same-condition/nonregression gates remain required; no savings or generalization inferred. |
| LAB2-004 | Low / resolved locally | Table actions were vague and did not reflect the workflow state. Each skill now has a concrete next action and scoped command; two evaluated blocked drafts direct the workflow to stop. Tab/skill fragments support bookmarks. Draft counts exclude promoted/rolled-back candidates. |
| LAB2-005 | Low / resolved locally | Malformed suite shapes could raise unhandled attribute errors; boolean schema versions/blank provenance were accepted. Local subset checks now fail closed with explicit validation errors. This is not a full native schema/parser claim. |

## Executed evidence

**166 regression tests passed**, including **33 focused lab tests**. Static skill/agent checks, documentation checks, source doctor and dashboard freshness passed. A fresh disposable boilerplate exported without source scores/history; standalone lab scan/check, doctor and handbook checks passed. Its CLI created a disposable starter suite, prepared eight null assertion grades for two repetitions, rejected import of that unfinished envelope, and regenerated a current inventory. [Raw commands, exits, outputs and source hashes](evidence/skill-lab-v2-checks.json).

Chrome 158 desktop and 390px mobile checks passed for actual inventory, search/selection, missing-score labels, next action, keyboard tabs, local exports and adversarial text rendering. Additional explicitly synthetic runtime DOM fixtures exercise template downloads, passing/blocked comparison views, assertion transitions and missing measurements; these fixtures never become source evaluation records or claimed model runs. Download APIs are stubbed. [Source browser evidence](evidence/skill-dashboard-v2-browser/checks.json), [exported boilerplate browser evidence](evidence/skill-dashboard-v2-browser-boilerplate/checks.json). Desktop/mobile screenshots were visually inspected; no full accessibility audit or OS download verification is claimed.

## Review and limits

The existing independent reviewer still reports its service usage limit until December 6. No completed independent final semantic review is claimed or bypassed with another paid action. Validation consists of local diff inspection, regression tests, CLI workflows and browser checks.

Actual source behavior evaluations remain **0/15**; skills still score 80/100 under the existing structural rubric because per-skill evaluation definitions have not been authored. No source skill was promoted. Model execution, autonomous improvement, provider-attested grading, authenticated review, held-out quality, native trigger accuracy, savings, hosting and Linux/Windows behavior remain unverified. Shared context/tool/configuration coverage still depends on reviewed supplied provenance. Trusted exclusive local access and existing per-file rollback limitations apply.

## Next action

Open the dashboard, select a real skill and follow its next action. Author concrete cases, prepare the pinned result envelope, run evaluations only under existing authorization, then import actual artifacts and inspect the paired comparison. A ready comparison is an invitation for human review, not automatic promotion.
