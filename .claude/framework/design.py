#!/usr/bin/env python3
"""Template entry point for the read-only design questionnaire."""
from pathlib import Path
import runpy
if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).resolve().parents[2] / 'scripts/design.py'), run_name='__main__')
