# Skill names in 0.4.0

The names now describe the work performed. Native skill identity is the frontmatter name and matching directory. There are no duplicate compatibility aliases.

| Previous command | Current command |
|---|---|
| /eng-start | /project-kickoff |
| /eng-architecture | /architecture-design |
| /eng-work | /implement-change |
| /eng-onboard | /codebase-onboarding |
| /eng-status | /project-status |
| /eng-audit | /framework-audit |

New: `/design-interview` for staged choice questions and `/backend-scaffold` for an actual backend slice from confirmed design/data/validation choices. Existing read-only eng-planner and eng-reviewer **agents** retain their names; they are not skills.

For template clones, merge the rename changes deliberately and restart Claude so the session sees the new native paths. Update personal prompts/bookmarks to the new names. Preserve application decisions and state. No global installation is needed.

For optional managed installations, the existing dry-run/update mechanism removes obsolete **owned** skill files and installs the new ones. Modified managed files still block before writes; unowned application files are preserved. No force migration or global aliases are provided. A regression covers restoration/removal of an owned old-name skill during update.

Old dated review/evidence snapshots retain their historical command names. They do not describe the current native inventory. Existing projects are not automatically re-interviewed for unrelated fixes; new or materially changed backend/architecture choices use the interview before dependent generation.
