#!/usr/bin/env python3
"""Template entry point; optional installer replaces this with the standalone engine."""
from pathlib import Path
import runpy
if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).resolve().parents[2] / 'scripts/framework.py'), run_name='__main__')
