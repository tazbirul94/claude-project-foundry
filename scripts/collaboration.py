#!/usr/bin/env python3
"""Read-only Git conflict inventory. Never fetches, edits, stages or continues operations."""
from pathlib import Path
import argparse
import importlib.util
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location('foundry_engine', Path(__file__).with_name('framework.py'))
engine = importlib.util.module_from_spec(_spec);_spec.loader.exec_module(engine)


def git(root, *args, allowed=(0,)):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0')
    p = subprocess.run(['git', '-c', 'core.fsmonitor=false', *args], cwd=root,
                       env=env, capture_output=True, timeout=15)
    if p.returncode not in allowed:
        raise ValueError('Git inspection failed: ' + p.stderr.decode(errors='replace').strip())
    return p


def inspect(root):
    top = Path(os.fsdecode(git(root, 'rev-parse', '--show-toplevel').stdout).strip()).resolve()
    if top != root:
        raise ValueError('target must be the Git worktree root')
    operations = []
    for name, marker in (('rebase', 'rebase-merge'), ('rebase', 'rebase-apply'),
                         ('merge', 'MERGE_HEAD'), ('cherry-pick', 'CHERRY_PICK_HEAD'), ('revert', 'REVERT_HEAD')):
        path = Path(os.fsdecode(git(root, 'rev-parse', '--git-path', marker).stdout).strip())
        if not path.is_absolute():
            path = root / path
        if path.exists() and name not in operations:
            operations.append(name)
    conflicts = {}
    for record in git(root, 'ls-files', '--unmerged', '-z').stdout.split(b'\0'):
        if not record:
            continue
        metadata, raw_path = record.split(b'\t', 1)
        mode, oid, stage = metadata.decode('ascii').split()
        path = os.fsdecode(raw_path)
        conflicts.setdefault(path, []).append({'stage': int(stage), 'object': oid, 'mode': mode})
    dirty = bool(git(root, 'status', '--porcelain=v1', '-z', '--untracked-files=normal').stdout)
    branch = git(root, 'symbolic-ref', '--quiet', '--short', 'HEAD', allowed=(0, 1))
    head = git(root, 'rev-parse', '--verify', 'HEAD', allowed=(0, 128))
    return {'status': 'CONFLICTS' if conflicts else 'OPERATION_IN_PROGRESS' if operations else 'LOCAL_CHANGES' if dirty else 'CLEAN',
            'branch': os.fsdecode(branch.stdout).strip() or None,
            'head': head.stdout.decode('ascii').strip() if head.returncode == 0 else None,
            'operations': operations, 'dirty': dirty,
            'conflicts': [{'path': path, 'stages': stages} for path, stages in sorted(conflicts.items())],
            'ready_for_new_integration': not dirty and not operations,
            'limits': 'Local inventory only; no remote freshness, ownership, semantic resolution or test verification. Stage side meanings depend on operation.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--target', default='.')
    p.add_argument('command', choices=['status'])
    args = p.parse_args()
    try:
        result = inspect(engine.target_path(args.target))
        print(json.dumps(result, indent=2))
        return 2 if result['conflicts'] or result['operations'] else 0
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
