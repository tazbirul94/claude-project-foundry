# Claude Code engineering workflow cheat sheet
[Handbook](../README.md) · [Workflow sheet: PNG](engineering-workflow.png) / [editable SVG](engineering-workflow.svg) · [Setup sheet: PNG](engineering-setup.png) / [editable SVG](engineering-setup.svg)

For developers, reviewers, architects, QA, platform engineers and anyone working with this template.

Two compact A4-ratio visual sheets with **handwritten-style** margin notes. Code uses a normal monospace font so it remains exact/readable. PNGs preserve the locally rendered handwriting appearance; editable SVGs use font fallbacks on other systems. Examples are inactive and are not live-model test results.

## 1. Give a clear task contract
```text
Goal: implement [behavior] inside [boundary].
Inspect: [files/contracts + installed versions].
Done: [observable acceptance + failure cases].
Verify: [existing build/test commands].
Return: diff, actual exits, risks and next step.
Ask before new deps, credentials or destructive work.
```
**Margin note:** Small slice, clear owner, real failure case.

## 2. Pick the mechanism
| Need | Use |
|---|---|
| Essential purpose/commands/boundaries | Short CLAUDE.md |
| Repeatable task and acceptance checklist | Skill at .claude/skills/name/SKILL.md |
| Separate planning/review responsibility | Agent at .claude/agents/name.md |
| Stable convention for selected paths | Optional .claude/rules/*.md with paths frontmatter |
| Deterministic check at a native event | Hook script registered in settings |
| Tool access/model/hook configuration | Native settings; prose is not enforcement |
| A genuinely needed integration | Scoped, reviewed MCP connection |

## 3. Lead the loop
Inspect requirements/versions/revision → plan the smallest slice → implement with one writer per file → run actual checks → independent read-only review → fix/recheck/update state. Ask before restricted actions; no automatic publication follows a green check.

**Margin notes:** Evidence beats confidence. A reviewer without Bash did not rerun tests. Agent agreement is not execution evidence.

For design, ask only material unknowns: layering and domain modeling; CRUD/CQRS; events; distributed participants/saga; validation; dummy versus real/schema models. Do not select every pattern. Use `/design-interview` for options and saved confirmations.

## 4. Prepare the reviewer
Adapt the existing Foundry file `.claude/agents/eng-reviewer.md`; avoid a duplicate reviewer with the same name. The following is a minimal teaching excerpt, not a command that overwrites the richer existing definition:

```yaml
---
name: eng-reviewer
description: Review a diff for correctness.
tools: Read, Grep, Glob
model: inherit
---
Read actual code, contract and test evidence.
Report severity, file, evidence, fix and gaps.
No edits, shell commands or delegation.
```

Request: “Use eng-reviewer on this diff, its real contract and supplied test output. Trace authorization and failure cases.” The main conversation runs actual tests; the reviewer inspects evidence. Tool limits are not an OS sandbox.

## 5. Prepare a skill
Optional teaching example: place a needed distinct task at `.claude/skills/contract-check/SKILL.md`. Do not add it if an existing owner already covers the work. This teaching excerpt is outside the fourteen-skill runtime inventory.

```yaml
---
name: contract-check
description: "Checks APIs when contracts change."
argument-hint: "<change> [schema path]"
disable-model-invocation: true
---
Request: $ARGUMENTS
Require a change; ask if missing.
Schema path is optional; inspect repo.
Check real callers/schema and tests.
Return findings and actual evidence.
```

After deliberate setup, invoke `/contract-check <scoped API change>`. `true` makes invocation explicit; omitted/false permits model selection by description. Neither setting grants new tools. argument-hint displays expected input; it does not validate it. The change is required, the schema path optional, and missing required information must trigger a question. See [the full authoring standard](../best-practices/skills.md) and [argument reference](../skill-usage.md) for complete skills.

## 6. Register a hook; a folder alone runs nothing
The inactive [settings snippet](snippets/path-guard.settings.json) matches Foundry's existing optional guard. Inspect `.claude/framework/hooks/protect.py`, then merge the reviewed entry into project settings only when wanted; never overwrite existing settings with a sample.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read|Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/framework/hooks/protect.py\"",
            "timeout": 5
          }
        ]
      }
    ]
  }
}
```

This path guard reads native JSON and uses exit 2 to block selected path calls. Coverage is Read/Edit/Write, **not Bash**, aliases, every secret or every tool. Use native permissions/appropriate isolation separately; actual native dispatch remains unqualified here. Test the script's allowed/blocked/malformed cases before opting in.

## 7. Your sign-off
Inspect actual diff and contract; identify real commands/exits; address significant findings; recheck changed source; record risks/omissions/next action. Empty gates, deferred tests and a structurally valid design are not a working application. Do not bypass permissions for convenience.

Foundry shortcuts: `/project-kickoff`, `/design-interview`, `/architecture-design`, `/backend-scaffold`, `/implement-change`, `/codebase-onboarding`, `/project-status`, `/framework-audit`.

**References:** [Agents](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills), [hooks](https://code.claude.com/docs/en/hooks), [permissions](https://code.claude.com/docs/en/permissions), checked 2026-12-01 with installed CLI 2.1.332. [Full local skill guides](../reference/skills/README.md) and [configuration reference](../reference/configuration.md) provide the longer explanations. No live model or generated application run is claimed.
