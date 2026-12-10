#!/usr/bin/env python3
"""Source-checkout forwarder; installed projects receive the standalone helper."""
from pathlib import Path
import runpy

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).resolve().parents[2] / 'scripts/git_providers.py'), run_name='__main__')
