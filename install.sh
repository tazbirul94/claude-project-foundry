#!/usr/bin/env bash
# One-time project-local setup. Daily work uses Claude slash commands.
set -euo pipefail
FOUNDRY_SCRIPT_ROOT="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if ! command -v python3 >/dev/null 2>&1; then
  echo "Foundry requires Python 3.10+ as its internal runtime. Install it, then retry setup." >&2
  exit 1
fi
if ! python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)'; then
  echo "Foundry requires Python 3.10+ as its internal runtime." >&2
  exit 1
fi
exec python3 "$FOUNDRY_SCRIPT_ROOT/scripts/foundry.py" setup "$@"
