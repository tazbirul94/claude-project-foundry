# Current maintenance — clean application boilerplate
Date: 2026-12-02. Source base: d8828b2. Added create-only/preview-first exporter for tracked canonical native assets, fresh application metadata/state/changelog and generated input docs. Standalone project-boilerplate diagnostics no longer require root source scripts. Source payload reuse excludes private/untracked files and records byte/revision provenance. Existing full-template/managed-install paths remain available.
Validation: 123 regressions, static/docs/source and standalone doctor, startup-context, generation/onboarding and failure checks passed locally. Empty application gates correctly return NOT_CONFIGURED. Next action: use an empty destination and actual product requirements. No GitHub setting, global installation, account, remote or product architecture was changed. Independent final reviewer/live model behavior, real target-stack builds and GitHub template creation remain UNVERIFIED. Root product STATE/ROADMAP remain untouched. Evidence/report: reports/BOILERPLATE-VALIDATION.md.

# Current maintenance — existing-project n8n integration and meaningful ADRs
Date: 2026-12-02. Source base: 615624f. Added n8n-workflow-integration with required/conditional/optional inputs, direct procedure/template links and an existing-project-only workflow. Added proposed ADR templates for idempotency, cross-writer concurrency/races, delivery/recovery, contract evolution and trust boundaries, and improved the generic ADR skeleton. Fifteen native skills share the existing two read-only agents; no new hook/tool/permission.
Validation: 113 regression tests and static/docs/doctor/native-inventory/disposable install/rollback checks passed locally. Next action: use the skill for a real project automation goal with a verified target n8n version/export. n8n and n8n-cli are not installed; target validation/import/execution/publishing and semantic review remain UNVERIFIED. Independent final reviewer remains unavailable following its previously observed service usage limit. Root application STATE/ROADMAP remain untouched. Evidence/report: reports/N8N-INTEGRATION-VALIDATION.md.

# Current maintenance — skill authoring and input contracts
Date: 2026-12-01. Source base: 01f8513. Reworked all fourteen skills using official Claude Code/Anthropic guidance: third-person what/when discovery, argument-hint, full invocation binding, explicit required/conditional/optional inputs, omission behavior, structured workflow/output/examples and direct progressive-disclosure references. Updated each manual and added docs/skill-usage.md. Runtime/helper schema and permission grants remain unchanged; argument hints do not enforce requirements.
Validation: 113 regression tests, static/contracts/docs/doctor/native-inventory and disposable install/rollback checks passed locally. Next action: evaluate the 42 prepared semantic scenarios in an authorized live session. Those scenarios are NOT_RUN; real-use/multi-model behavior and independent final review remain UNVERIFIED. Existing reviewer was previously unavailable due service usage limit. Root application STATE/ROADMAP remain untouched. Evidence/report: reports/SKILL-AUTHORING-VALIDATION.md.

# Current maintenance — focused testing skills
Date: 2026-12-01. Source base: 204622f. Added unit-testing, integration-testing, load-testing and performance-testing, four plan/evidence templates, shared on-demand procedure and per-skill manuals. Fourteen native skills share the existing two read-only agents; no new runner, hook or service enabled.
Validation: 105 framework regression tests, static/docs/doctor/native-inventory and disposable install/uninstall checks passed. Next action: invoke the relevant testing skill for actual application requirements. Evidence/report: reports/TESTING-SKILLS-VALIDATION.md. No application unit/integration/load/performance result is claimed from template checks. Live semantic skill execution and independent final review remain UNVERIFIED; the existing reviewer was previously unavailable due service usage limit. Root application STATE/ROADMAP remain untouched.

# Current maintenance — shared-repository collaboration
Date: 2026-12-01. Source base: 868460c. Added resolve-conflicts, a read-only local Git inventory helper, coordination/resolution template and file-specific handling for code, generated files, lockfiles, migrations, ADRs, state and native settings. Ten skills now share the same two read-only agents. No remote or global action is enabled.
Validation: 105 regression tests and static/docs/doctor/native-inventory checks passed locally. Next action: use the skill for an actual scoped collaboration plan/conflict. Evidence/report: reports/COLLABORATION-VALIDATION.md. Independent final review and live semantic resolution remain UNVERIFIED; the existing reviewer was previously unavailable due service usage limit. Root application STATE/ROADMAP remain untouched.

# Current maintenance — role-neutral workflow guides
Date: 2026-12-01. Source base: 5f71200. Renamed the cheat sheet, visual assets, renderer and navigation around engineering workflows for all template users. Regenerated and visually inspected both pages; handbook/static checks passed. Runtime definitions and actual product state are unchanged. Evidence: reports/evidence/engineering-workflow-rename.json. Next action: use the handbook and relevant skill for the actual project objective.

# Current maintenance — combined review procedure
Date: 2026-12-01. Source base: 7976277. iteration-review now explicitly combines selected GSD, Superpowers, Spec Kit and OpenSpec ideas in one workflow: goal/spec coverage, separate quality/security findings, validated feedback, current evidence and bounded lessons. Existing reviewer role/helper schema reused; no upstream installation. Source mapping and validation: docs/research/combined-review.md and reports/COMBINED-REVIEW-VALIDATION.md.
Validation: 95 regression tests, static checks and handbook checks passed; evidence is recorded in reports/evidence/combined-review-checks.json. Next action: exercise the skill on an actual scoped change in an authorized live session. Semantic behavior and independent final review remain UNVERIFIED; the existing reviewer is unavailable due the previously observed usage limit. Root application STATE/ROADMAP remain untouched.

# Current maintenance — bootstrap and iteration review 0.5.0
Date: 2026-12-01. Source base: 594fe85. Implemented project-local SessionStart/path guard registration, iteration-review skill, source/config-bound gate helper, delivery-strategy question, isolated executable teaching slice and fresh ecosystem research. Root application STATE/ROADMAP remain pristine; these changes do not choose a product architecture.
Current deterministic qualification: 95 framework regressions passed; handbook/static checks and doctor passed. Final reproducible evidence capture and isolated sample checks are recorded in reports/BOOTSTRAP-VALIDATION.md. Next action: inspect evidence in reports/BOOTSTRAP-VALIDATION.md; maintenance plan is docs/framework/BOOTSTRAP-ROADMAP.md. Independent reviewer failed due usage limit and remains unavailable; live model/dispatch/semantic review, actual backend builds, external security scans/MR services and savings remain unverified.

# Current maintenance addition — engineering workflow cheat sheet
Date: 2026-12-01. Source base: 2d7abdd. Added docs/cheatsheets/engineering-workflow.md, two SVG/PNG pages and inactive teaching snippets for reviewer, skill and hook preparation. Handwritten-style annotations are explicitly styled, not claimed human handwriting. Sources and renderer are reproducible; code snippets remain exact/copyable in Markdown.
Validation: local 83-test suite, static/docs checks and visual/snippet/dimension checks passed; see reports/ENGINEERING-CHEATSHEET-VALIDATION.md and reports/evidence/tech-lead-cheatsheet-checks.json. No active native definitions/settings changed, and actual user product state remains untouched. Next: use the handbook or /project-kickoff with a real project brief. Live native/model behavior remains unqualified.

## Prior maintenance snapshots

# Current framework maintenance state — documentation handbook
Date: 2026-12-01. Initial documentation base: 0ab8747; review/fix continuation preserves the user's 81f2165 documentation commit.
Completed artifacts: docs/README handbook; full guides for eight skills/two agents; when-to-use-what, structure, configuration/native mechanisms, helper/workflow/profile reference, walkthroughs, verification/extension/troubleshooting; synthetic design/native examples and editable SVG/full PNG preview. Runtime instructions remain concise and human docs on-demand.
Checks: scripts/check_docs.py validates source-linked coverage/metadata, internal links/anchors, four synthetic design records, three inactive native JSON shapes and a generated-asset SVG vocabulary plus PNG dimensions. It never activates examples, runs SQL, invokes models or contacts external services. CLAUDE.local.md remains ignored/preserved across optional uninstall. Canonical hook entry behavior is unchanged and factored for exact example comparison.
Review: preliminary independent review identified SVG CSS/animation and native-JSON comparison gaps. Reviewer then stopped due a usage limit; no completed final independent re-review is claimed. Both findings were fixed and revalidated locally with regressions. Current evidence/report: reports/DOCUMENTATION-VALIDATION.md and reports/evidence/documentation-checks.json.
Next action: use docs/README and choose the relevant skill for an actual product brief. Product state remains uninitialized; no user choices or business source were created by documentation maintenance. Live model/UI/delegation, actual backend builds, other OS execution and savings remain unverified.

## Prior maintenance snapshots

# Current framework maintenance state — guided design 0.4.0
Date: 2026-12-01. Source base: 3921980. User request: responsibility-based skill names and option-driven questions for patterns/architecture/backend/validation/entity sources.
Implemented: eight skills (seven model-selectable, one explicit audit), conditional read-only interview/check helper, separate architectural axes, value-bound confirmations, pinned schema artifacts, explicit dummy/no-model/no-validation/test-defer modes, backend-only ASP.NET Core/Go profiles and owned rename migration. Agents remain read-only and unchanged.
Current evidence: reports/DESIGN-INTERVIEW-VALIDATION.md and reports/evidence/design-interview-checks.json. Product state remains uninitialized; framework maintenance does not choose a product architecture or generate an application without a real request and answers.
Next action: run Claude with an actual product brief and /project-kickoff; /design-interview or /backend-scaffold focuses the requested questions. Old skill names are mapped in docs/skill-migration.md. Live model interaction/credential use/paid evaluations still need authorization before agent-run qualification.

## Prior maintenance snapshots

# Current framework maintenance state — Claude Project Foundry
Date: 2026-11-30. Version: 0.3.0 local candidate. Source base: 5945c04.
User request: rename project and improve the clone-to-application workflow. Project folder is now claude-project-foundry; Git history and stable /eng-* skill entry points are preserved.
Added: preview-first initializer from scoped JSON, exact-seed state ownership, explicit pending planning records, read-only structural project checker, aligned examples/skills, ordinary-failure restoration regressions and nested-settings diagnostics. Source guide is docs/framework/START-HERE.md; project setup contract is docs/project-setup.md.
Validation: current results/evidence in reports/FOUNDRY-VALIDATION.md and reports/evidence/foundry-checks.json. No actual product has been initialized; root STATE/ROADMAP remain starter records. Keep framework maintenance state here, separate from application progress.
Next action: supply an actual product description in Claude and use /eng-start. Further live model/credential/paid testing still needs approval; current checks cannot establish native semantic behavior, application readiness or token savings.

## Previous template maintenance snapshot (0.2.0)

# Framework template maintenance state
Date: 2026-11-30. Version: 0.2.0 local candidate. Previous source revision e42fe14.
Requirement: user clones this as the actual application workspace, describes product requirements, and invokes skills for architecture/principles/ADRs and implementation. Primary distribution is project template, not plugin or installer.
Implemented: canonical root .claude assets, eng-start/eng-architecture and native model-selectable work/onboard/status, root product STATE/ROADMAP, distinct framework vs project documentation, template diagnostics and optional installer compatibility.
Validation: current commands/results in reports/evidence/template-checks.json; independent review bounded to two passes with findings in reports/REVIEW-SUMMARY.md. Native discovery/invocation remains unverified because no live model/credential invocation was authorized here. No actual product is initialized.
Next action: supply an actual product description in a trusted Claude session and run /eng-start; for further framework qualification obtain approval before credential/paid live tests. Keep normal product tasks out of framework construction history. Do not mark an application complete from template self-tests.
