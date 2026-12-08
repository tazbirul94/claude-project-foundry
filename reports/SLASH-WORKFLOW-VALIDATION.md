# Install-once, slash-command workflow validation — 2026-12-07

## User-facing result

One-time Bash/PowerShell wrappers install into a new or existing project using the existing ownership-aware setup engine. Daily use is through /work, /bugfix, /qa, /orchestrate, /learn, /benchmark and /foundry-update. Claude executes internal helpers and manages records, hashes and candidate IDs; users do not need to type Python commands or fill JSON for routine workflows.

New native skills:

- /learn recovers real observations/current cycle and coordinates reviewed sequential learning and report refresh.
- /benchmark runs or reports actually available authorized isolated measured evaluation, with matched conditions and no promotion by implication.
- /foundry-update recovers minimal remembered source metadata, validates the trusted source/distribution and runs the existing preview/apply updater while protecting customizations.

Status-only requests stay read-only. Missing material scope, provenance, source ownership or execution authorization remains explicit rather than simulated. Promotion, privacy, source freshness and bounded-cycle rules are preserved.

The installer records source_checkout only in the ignored ownership manifest. The internal source query returns selected metadata without original-file backups. Legacy manifests remain compatible and gain the hint on an actual reviewed update. Committed teammate assets and clean exports do not gain fabricated managed ownership.

README, daily/learning/portable guides and generated application README now lead with slash commands. Explicit helper schemas remain in maintainer references. Python 3.10+ remains the internal runtime, invoked by the wrapper or Claude rather than manual daily user steps.

## Executed validation

- Full Python suite: 232 tests ran successfully, with one PowerShell execution test skipped because pwsh is unavailable locally. Validation used a disposable committed source snapshot, leaving the source Git index untouched by the test harness.
- New setup/source regressions cover Bash preview/apply, paths with spaces, exact installation of the three skills/procedures/cases, preserved application files and default-off hooks, private source metadata without backup exposure, legacy-source compatibility, unmanaged ownership and custom-skill collision refusal.
- Static/docs checks pass: 24 skills, 7 agents and 73 semantic scenario definitions. Scenario definitions are not live-model results.
- Native CLI inventory enumerated 24 skills/7 agents. Its malformed-metadata negative control also succeeded; enumeration does not fully qualify metadata semantics or live invocation.
- [Dashboard browser checks](evidence/slash-dashboard-checks.json) and [handbook browser checks](evidence/slash-handbook-checks.json) pass for local desktop/mobile interaction, navigation, copy/fallback and no document overflow. These are not a full accessibility audit or OS clipboard verification.
- Fresh committed source checkout with core.autocrlf=true passes handbook and dashboard freshness, preserving the Windows line-ending fix.
- Generated handbook/dashboard/structure preview refreshed; source and generated application instruction byte-budget regression passes; Git whitespace check passes.

An independent read-only review found no supported defect in the reviewed slash skills, wrapper, source metadata or documentation boundaries. It confirmed the Bash quoting/status/ownership gates; PowerShell execution and live Claude behavior remained unverified.

## Limits

No live Claude slash workflow, benchmark/model execution, paid provider call, package/global installation or deployment was performed. PowerShell was not locally execution-qualified. The workflows depend on actual native tool availability, permission/model context and inspected evidence; they do not bypass approvals or manufacture results. This iteration was not pushed or run in hosted CI.

Official command naming/extension guidance was inspected in the [Claude command reference](https://code.claude.com/docs/en/commands). The public interface is the installed native skill set; source helper commands remain supported maintainer implementation details.
