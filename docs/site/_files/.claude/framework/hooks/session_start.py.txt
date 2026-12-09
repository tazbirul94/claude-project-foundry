#!/usr/bin/env python3
"""Read-only startup reminder; no installation, network, or project writes."""
import json
from pathlib import Path


def context(root):
    initialized = (root / "docs/project/config.json").is_file()
    workspace = root / ".claude/framework/automation.json"
    mode = None
    if workspace.exists():
        try:
            if any(p.is_symlink() for p in (workspace, workspace.parent, workspace.parent.parent)) or workspace.stat().st_size > 16000:
                raise ValueError("unsafe setup path")
            value = json.loads(workspace.read_text())
            mode = value.get("project_mode") if isinstance(value, dict) else None
        except (ValueError, OSError):
            mode = None
    if initialized:
        action = "Read STATE.md and the relevant project decisions; resume the user's scoped task."
    elif mode == "existing":
        action = "This workspace is configured for existing code. Use codebase-onboarding to inspect it and preserve its established decisions; do not initialize over it."
    elif mode == "new":
        action = "Use /work with the product and first usable outcome; project-kickoff resolves material choices before generation."
    else:
        action = ("Use /work with the user's task and inspect relevant existing source first. "
                  "Missing Foundry records do not imply a new product or require initialization. "
                  "A bare /work resumes only a clear current task; otherwise ask one concise outcome question.")
    setup = (" Workspace choices are available through python3 .claude/framework/workspace.py status. "
             "Shared application checks are planned explicitly; none run at startup. ")
    return (setup + "Claude Project Foundry is available as project-local native skills and agents. " + action +
            " After significant implementation use iteration-review for security, evidence, local MR review "
            "and consequential ADR changes. Bound review rounds to two; unresolved findings block completion. "
            "No global installation or permission grants have occurred. Read only relevant skill/workflow context.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[3]
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context(root)}}))
