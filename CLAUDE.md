# Framework source repository
This repository builds a reusable project-local Claude Code framework; it is not an application.
Runtime payload is under runtime/, installer under scripts/, selectable guidance under profiles/.
Read STATE.md to resume. Do not load research snapshots into routine task context.
Verify: `python3 -m unittest discover -s tests -v` and `python3 scripts/validate.py`.
No global changes, third-party execution, model calls, credentials or paid services without approval.
