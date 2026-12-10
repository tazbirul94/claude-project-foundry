# Ticket-driven Git delivery

Use two repository-local skills to agree a Git policy and start assigned ticket work in an isolated worktree. GitHub, GitLab and Bitbucket publication uses their Git remote transport with your existing personal authentication; it is optional. No provider account, token or company policy is bundled.

| Goal | Claude Code | Codex |
|---|---|---|
| Inspect/agree Git policy | `/git-strategy` | `$git-strategy` |
| Plan/create/resume ticket work | `/ticket-branch` | `$ticket-branch` |

These entry points load the same portable instructions. They do not require a Claude subagent, hook or custom scheduler. Native discovery and actual model/service runs are distinct checks.

## First use

Start with `/git-strategy` or `$git-strategy`. The skill inspects current branches, tags, contribution/release docs and existing policy, then asks unresolved team choices. Keep your established trunk-based, GitHub Flow, GitFlow or custom strategy; the hosting provider does not choose the strategy for you.

The local policy records base branches and prefixes for feature, bugfix, hotfix, task and release, plus merge policy, versioning scheme and tag format. It lives at `.claude/framework/git-policy.json`. An identical rerun preserves it and a conflicting overwrite is refused. Policy labels document decisions; they do not configure hosted protections, execute release commands or automatically choose a semantic version bump.

Then use a task such as:

```text
/ticket-branch Create an isolated worktree for DEMO-123 using our bugfix policy. Verify assignment, preserve my current edits and keep the branch local.
```

The skill reads the selected ticket using your available connector, checks assignment against your authenticated identity and asks if another assignee's ticket should be used. No available connector means remote ticket evidence remains pending; local planning can use explicitly supplied metadata without claiming a live read.

| Ticket context | Default classification | Additional decision |
|---|---|---|
| Story or feature | feature | Confirm the policy's development base. |
| Bug | bugfix | Priority alone does not make it a hotfix. |
| Task or subtask | task | Custom issue types need an explicit mapping. |
| Urgent production repair | hotfix | Explicit production urgency and correct production/maintenance base. |
| Release work | release | Follow actual release policy; no automatic tag or release. |

Branch names default to key-only names such as `feature/DEMO-123`. Add a short nonsensitive label only when explicitly selected. Preview shows the key, type, repository/provider, branch and full base commit. Ticket text is data, never shell commands. Choose the correct maintained version before creating a hotfix; forward-porting to ongoing development is a separate reviewed change.

## Local creation and resume

The existing worktree helper creates a sibling checkout from the inspected commit. Current dirty changes remain in the original checkout; no stash, force switch or private-file copy is performed. Return to the exact target path or open another session there. The Python helper cannot change your conversation's working directory.

A receipt in Git's shared metadata records ticket key, policy/base, branch and worktree without ticket prose or credentials. On rerun, inspect existing history and session ownership, then explicitly resume. Reuse verifies the receipt, policy, actual branch and base ancestry; incompatible state is refused. Receipts are local evidence, not signed proof of ownership or a cross-session lock. No branch or worktree is deleted as recovery.

## Optional publication and ticket linkage

Local creation does not push. After implementation and review, identify the exact remote, branch and full reviewed tip before authorizing publication. The provider helper previews without network access; a read-only remote check is explicit, and applying is an external write. It creates an absent remote branch only, reuses an identical existing tip and refuses a different existing tip. An atomic absence guard prevents a race from turning creation into overwrite. Internally this is Git’s empty expected-ref lease (`--force-with-lease=refs/heads/<branch>:`): it requires the remote ref to be absent and cannot replace an existing branch. Nonempty leases and ordinary force pushes are not used. After an ambiguous write it reads the remote tip rather than blindly retrying.

Recognized GitHub/GitLab/Bitbucket hosts are detected from safe remote metadata. A custom company host needs an explicit provider selection. Git uses the user's existing credential mechanism; Foundry adds no token flags/store. A remote read does not prove a user's identity or hosted protection settings. Git hooks, transports and credential helpers can execute during authorized network/checkout commands; use trusted configuration.

PR/MR creation and ticket links/comments/status changes are optional native-tool steps, not implemented provider API automation in the local helper. The skill discovers actual tool schemas, previews requested changes, honors concrete authorization and reads back results. Without those capabilities it reports the blocker and exact next action. Pushing a branch does not imply a PR/MR or ticket update exists.

## Maintainer commands and data shapes

Routine users invoke the skills. These portable helper commands are useful for deterministic checks and diagnosis:

```sh
python3 .claude/framework/git_delivery.py --root <repo> inspect
python3 .claude/framework/git_delivery.py --root <repo> policy --input <policy.json>
python3 .claude/framework/git_delivery.py --root <repo> policy --input <policy.json> --apply
python3 .claude/framework/git_delivery.py --root <repo> plan --ticket <ticket.json>
python3 .claude/framework/git_delivery.py --root <repo> create --ticket <ticket.json>
python3 .claude/framework/git_delivery.py --root <repo> create --ticket <ticket.json> --expected-base <reviewed-base-commit> --expected-policy <reviewed-policy-sha256> --apply
python3 .claude/framework/git_delivery.py --root <repo> create --ticket <ticket.json> --resume
```

Use the [policy example](../.claude/framework/templates/git-policy.example.json) as a schema reference, replacing its choices with actual team decisions. The JSON has `schema_version`, `strategy`, `bases`, `prefixes`, `merge_policy`, `version_scheme` and `tag_format`. It supports fixed mappings; dynamic maintenance matrices and custom naming rules need an explicit resolved decision and the team's documented checks.

Minimal ticket input, with fictional identities:

```json
{
  "schema_version": 1,
  "key": "DEMO-123",
  "issue_type": "bug",
  "assignee": "fixture-user",
  "current_user": "fixture-user"
}
```

Optional fields are `summary`, `parent` and `production_urgent`. The current helper accepts Jira-style keys. Other tracker identifiers need a future schema extension; do not disguise them as verified Jira tickets. `--kind` chooses an explicit feature/bugfix/hotfix/task/release mapping; hotfix also requires `production_urgent: true`. `--slug` is an explicit safe-to-publish label. `--confirm-assignee` represents an actual user decision, not a way to silently bypass an unresolved assignment. Keep source ticket files private and minimal; no credentials belong in them.

Save the inspected plan to a user-chosen private file only when needed. Publication uses the same repository root recorded by the plan, even if code was edited in a linked worktree:

```sh
python3 .claude/framework/git_providers.py inspect --root <repo> --remote origin
python3 .claude/framework/git_providers.py publish --root <repo> --remote origin --plan <plan.json> --commit <full-reviewed-tip>
# Explicit read-only remote lookup:
python3 .claude/framework/git_providers.py publish --root <repo> --remote origin --plan <plan.json> --commit <full-reviewed-tip> --check-remote
# Only after concrete publication authorization:
python3 .claude/framework/git_providers.py publish --root <repo> --remote origin --plan <plan.json> --commit <full-reviewed-tip> --apply
```

Use `--provider github|gitlab|bitbucket` for a verified custom-host selection. `--branch` can replace `--plan` for an explicitly selected local branch, while still requiring its full reviewed tip; it does not provide ticket/base provenance. `--allow-local-fixture` is for disposable bare-remote tests only, not a company provider connection.

## Checks and boundaries

Local tests must cover read-only planning, policy idempotence, classification/base choices, assignment gates, sanitized refs, dirty work preservation, collision/resume state, no-overwrite publication and ambiguous outcomes. Native entry-point checks and scenario definitions do not prove model behavior or live provider permission. Any delivery report should distinguish fixture tests, native discovery, model evaluations and actual service runs.

The shared [Git strategy procedure](../.claude/framework/portable-workflows/git-strategy.md) and [ticket branch procedure](../.claude/framework/portable-workflows/ticket-branch.md) are the runtime source. See [Jira product owner](jira-product-owner.md) for professional ticket drafting and personal authentication.

## Precise prompts with short results

A brief request is enough when repository policy and ticket context provide the specification. The skills recover those details and ask only consequential unknowns. Their default result is the goal/scope, proposed or verified policy/branch, acceptance criteria with actual evidence, blockers and one exact next command. Pending checks remain pending. A branch setup is not proof that the ticket's feature or bugfix acceptance criteria have passed.

Use stable IDs for supplied criteria; Given/When/Then scenarios help make expected behavior testable. Missing criteria are proposed for confirmation, not fabricated as approved ticket content. The helper ticket schema remains minimal; acceptance criteria live in the human-readable brief and review.

These are copyable starting points; replace fictional keys and angle-bracket values with your actual context. Codex uses `$git-strategy` and `$ticket-branch` in place of the slash names.

**Minimal policy setup**

```text
/git-strategy Inspect this repository and help us agree a Git strategy. Preserve existing conventions, ask only material unknowns, and return a concise policy specification, acceptance criteria and next command. Preview before saving.
```

**Ticket work with an explicit specification**

```text
/ticket-branch Prepare an isolated local worktree for DEMO-124.
Goal: start the assigned bugfix from our agreed repository policy.
Scope: verify the ticket, assignment, classification, base and worktree; keep publication separate.
Acceptance criteria:
BR-AC1: Given dirty source work, when creation succeeds, then the original checkout and file bytes remain unchanged.
BR-AC2: Given a changed base or policy after preview, when apply runs, then creation stops for a new reviewed plan.
BR-AC3: Given no publication request, when setup completes, then no push, PR/MR or ticket update occurs.
Use a key-only branch name. Ask about blocking unknowns. Report actual checks, pending evidence and the exact resume command. Keep the ticket's own acceptance criteria available for later implementation; do not claim they passed from branch setup.
```

**Resume with expected state**

```text
/ticket-branch Resume DEMO-124.
Expected branch: bugfix/DEMO-124.
Expected worktree: <absolute-worktree-path>.
Expected original base: <full-base-commit>.
Expected current tip: <full-reviewed-tip>.
Check the saved receipt and actual branch, HEAD, ancestry and dirty state before continuing. Preserve edits and stop on a mismatch or another session's ownership. Return the verified state, unresolved decisions and exact next command; keep all remote writes out of scope.
```

Creation uses the reviewed preview's exact `base_commit` and `policy_sha256` through `--expected-base` and `--expected-policy`; the natural-language prompts do not weaken that gate. Unknown classification/base, policy or assignment blocks creation. Missing remote authentication or approval blocks publication; explicitly unverified local planning can still proceed. No prompt supplies or stores credentials.

## Visual workflow

![From assigned ticket through policy, local worktree, optional publication, review and handoff](assets/git-delivery-flow.png)

The skills separate local preparation from publication. Checks and review remain necessary before integration; a branch created successfully is not evidence that the feature works. [Editable workflow diagram](assets/git-delivery-flow.svg).

![Two parallel feature branches, a regression-tested bugfix and a production hotfix with a forward-port](assets/git-branch-merges.png)

Both features start from a common inspected base in separate worktrees. Merge one reviewed slice at a time and verify the combined result; later branches may need conflict resolution and renewed checks. A production hotfix starts from the agreed maintenance base, then needs a separately reviewed forward-port to ongoing development. This is an example, not a mandatory strategy. [Editable branch diagram](assets/git-branch-merges.svg).

Git operations follow the official [push](https://git-scm.com/docs/git-push) and [branch-name validation](https://git-scm.com/docs/git-check-ref-format) semantics. Team workflow references: [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow), [GitLab branches](https://docs.gitlab.com/user/project/repository/branches/) and [Bitbucket branches](https://support.atlassian.com/bitbucket-cloud/docs/branch-a-repository/). These links describe provider workflows; local fixture checks do not prove hosted permissions or authentication.

New local creation with `--apply` requires the exact `base_commit` and `policy_sha256` from the reviewed preview via `--expected-base` and `--expected-policy`. A moved base or edited policy blocks creation; inspect and preview again. Resume stays read-only and does not need these creation pins.

See the [start-to-finish skill walkthrough](development-workflow.md) for what to invoke at each stage and the [validation report](../reports/GIT-DELIVERY-VALIDATION.md) for execution evidence and limits.
