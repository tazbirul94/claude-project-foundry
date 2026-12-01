#!/usr/bin/env python3
"""Read-only startup reminder; no installation, network, or project writes."""
import json
from pathlib import Path


def context(root):
    initialized = (root / "docs/project/config.json").is_file()
    if initialized:
        action = "Read STATE.md and the relevant project decisions; resume the user's scoped task."
    else:
        action = ("For a new application request use project-kickoff and ask for the product, users, "
                  "constraints and first acceptance criteria. Use design-interview in small batches: "
                  "vertical versus horizontal delivery, deployment, module architecture, domain model, "
                  "CQRS/events/sagas when justified, stack, validation, entity/schema source, auth and tests. "
                  "Never silently choose or confirm answers. Framework maintenance requests must not initialize a product.")
    return ("Claude Project Foundry is available as project-local native skills and agents. " + action +
            " After significant implementation use iteration-review for security, evidence, local MR review "
            "and consequential ADR changes. Bound review rounds to two; unresolved findings block completion. "
            "No global installation or permission grants have occurred. Read only relevant skill/workflow context.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[3]
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context(root)}}))
