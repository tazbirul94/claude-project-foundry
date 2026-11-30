# Troubleshooting
- Collision or modified managed file: inspect Git diff, export edits, restore known installed bytes after review, then retry dry-run. No force flag exists.
- Missing skill: restart a trusted Claude session at the target root; inspect `.claude/skills/eng-*/SKILL.md` and use native component validation. Do not assume arbitrary profile folders are discovered.
- Doctor failure: address the actual file/config/version result. A version warning requires requalification, not an automatic update.
- Empty gates: configure actual target commands in `.claude/framework.local.json`; empty config cannot prove completion.
- Hook blocked: use a sanitized fixture and human review; do not disable safeguards to read credentials automatically. Hook command assumes python3 and POSIX shell; Windows is unqualified.
- Missing MCP: default disabled is intentional. Doctor does not test connectivity. Review the integration catalog before approval.
- Stale task evidence: compare revision and working tree, rerun relevant checks.
- Interrupted installer: inspect manifest and Git diff; atomic individual writes do not guarantee crash-atomic multi-file installation.
