# Portable toolkit validation — 2026-12-06

## Delivered behavior

- README now starts with project-local setup and copyable prompts for new/existing repositories; backend examples, full template and clean exports remain optional paths.
- `scripts/foundry.py` delegates setup/update/remove/doctor to the existing ownership engine. Mutating operations preview by default and require `--apply`; initial setup defaults to no hooks. Updates preserve omitted selections and require the existing local manifest.
- Seven standalone prompts are stored in `.claude/framework/prompts.json`, rendered in `docs/prompt-library.md` and available through the installed offline helper. Prompt printing never calls a model or installs anything.
- Custom project skills and deliberate shipped-skill customization are documented, including the distinction between local manifest ownership and committed team assets. No automatic promotion or conflict overwrite was added.

## Executed checks

- Full Python suite: 204 tests passed in a disposable committed source snapshot. The exporter intentionally requires Git-tracked canonical source, so the initial direct working-tree run refused the new untracked helper in seven export tests. The snapshot copied tracked working bytes plus the six intended new toolkit files, initialized only its temporary Git history, and left the application's source Git index unchanged.
- Four focused entry-point tests passed again after adding path-with-spaces and custom-skill preservation assertions. Coverage includes read-only previews, existing application/instruction preservation, missing ownership refusal, local-edit update refusal, profile/hook preservation, removal boundaries, offline installed prompts and catalog/documentation consistency.
- Static validator: PASS, 17 skills and 2 agents unchanged.
- Documentation source checks: PASS, 556 links checked; semantic scenarios remain unexecuted.
- Skill dashboard: CURRENT; no behavioral model evaluation performed.
- Handbook regenerated and freshness checked after source/documentation updates.

## Limits

No Claude model session, paid request, dependency installation, remote fetch/update, publication or deployment was performed. No independent semantic AI review, cross-platform qualification, token-saving measurement or maximum-productivity claim is made. Local ownership manifests are not distributed account/organization management. Existing template/clean-export ownership remains application-managed rather than silently converted.
