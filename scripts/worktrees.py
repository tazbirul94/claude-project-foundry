#!/usr/bin/env python3
"""Preview/create linked Git worktrees and verify session targets; never switches the caller's cwd."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


def git(root, *args, allowed=(0,)):
    result = subprocess.run(['git', '-c', 'core.fsmonitor=false', *args], cwd=root,
                            env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'),
                            capture_output=True, timeout=60)
    if result.returncode not in allowed:
        raise ValueError(result.stderr.decode(errors='replace').strip() or 'Git command failed')
    return result


def root_path(raw):
    path = Path(raw).absolute()
    if any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('repository has symlink ancestor; use its physical path')
    path = path.resolve()
    actual = Path(os.fsdecode(git(path, 'rev-parse', '--show-toplevel').stdout).strip()).resolve()
    if actual != path:
        raise ValueError('target must be the Git worktree root')
    return path


def inventory(root):
    rows = []
    row = {}
    for field in git(root, 'worktree', 'list', '--porcelain', '-z').stdout.split(b'\0'):
        if not field:
            if row:
                rows.append(row)
                row = {}
            continue
        key, _, value = os.fsdecode(field).partition(' ')
        row[key] = value if value else True
    if row:
        rows.append(row)
    return rows


def source_state(root):
    result = git(root, 'rev-parse', '--verify', 'HEAD^{commit}', allowed=(0, 128))
    head = result.stdout.decode('ascii').strip() if result.returncode == 0 else None
    dirty = bool(git(root, 'status', '--porcelain=v1', '-z', '--untracked-files=normal').stdout)
    return {'head': head, 'dirty': dirty,
            'uncommitted_changes': 'remain in the original worktree; not copied or stashed'}


def enter(root, raw):
    target = root_path(raw)
    row = next((r for r in inventory(root) if Path(r['worktree']).resolve() == target), None)
    if not row:
        raise ValueError('target is not a registered worktree of this repository')
    if 'prunable' in row or 'locked' in row:
        raise ValueError('target is locked or prunable; inspect ownership before entering')
    return {'status': 'TARGET_VERIFIED', 'path': str(target), 'branch': row.get('branch'),
            'source': source_state(target), 'session_switched': False,
            'next_action': 'Use a supported session directory switch or bind every subsequent tool to this path. Verify cwd, branch and HEAD before editing. Open a separate session if tool scope cannot change.',
            'limits': 'Verification is not a session lock. Do not reuse a checkout owned by another active session.'}


def create(root, branch, base=None, path=None, existing=False, apply=False):
    if not branch or branch.startswith('-') or git(root, 'check-ref-format', 'refs/heads/'+branch, allowed=(0, 1)).returncode:
        raise ValueError('invalid local branch name')
    if existing and base is not None:
        raise ValueError('--base applies only to a new branch')
    rows = inventory(root)
    ref = 'refs/heads/'+branch
    if any(r.get('branch') == ref for r in rows):
        raise ValueError('branch is already checked out; select a distinct branch or explicitly enter its worktree after confirming session ownership')
    exists = git(root, 'show-ref', '--verify', '--quiet', ref, allowed=(0, 1)).returncode == 0
    if exists != existing:
        raise ValueError('existing branch requires --existing' if exists else '--existing requires an existing local branch')
    main = Path(rows[0]['worktree']).resolve()
    target = Path(path).absolute() if path else main.parent/(main.name+'.worktrees')/branch.replace('/', '--')
    if any(p.is_symlink() for p in (target, *target.parents)):
        raise ValueError('destination has symlink ancestor')
    target = target.resolve()
    for row in rows:
        checkout = Path(row['worktree']).resolve()
        if target.is_relative_to(checkout) or checkout.is_relative_to(target):
            raise ValueError('destination must be separate from every registered worktree')
    if target.exists():
        raise ValueError('destination already exists; choose an unused path')
    for parent in target.parents:
        if parent.exists() and not parent.is_dir():
            raise ValueError('destination parent is not a directory')
    state = source_state(root)
    start = ref if existing else (base or 'HEAD')
    if start.startswith('-'):
        raise ValueError('base cannot be a Git option')
    commit = git(root, 'rev-parse', '--verify', '--end-of-options', start+'^{commit}').stdout.decode('ascii').strip()
    # Pin a new branch to inspected committed bytes, independent of later ref movement.
    args = ['worktree', 'add'] + ([] if existing else ['-b', branch]) + [str(target), branch if existing else commit]
    result = {'status': 'PREVIEW', 'path': str(target), 'branch': ref, 'base_commit': commit,
              'source': state, 'argv': ['git', *args], 'session_switched': False,
              'limits': 'Committed files only. No fetch, dependency install, secret/local-state copy, stash, commit, push or session lock. Existing Git hooks and filters may execute during checkout; use a trusted repository.'}
    if apply:
        git(root, *args)
        verified = enter(root, target)
        result.update(status='CREATED', head=verified['source']['head'])
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', default='.', help='existing repository worktree root')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('list')
    command = commands.add_parser('create')
    command.add_argument('--branch', required=True)
    command.add_argument('--base')
    command.add_argument('--path')
    command.add_argument('--existing', action='store_true')
    command.add_argument('--apply', action='store_true')
    command = commands.add_parser('enter')
    command.add_argument('--path', required=True)
    args = parser.parse_args(argv)
    try:
        root = root_path(args.target)
        if args.command == 'list':
            result = {'status': 'INVENTORY', 'worktrees': inventory(root), 'source': source_state(root)}
        elif args.command == 'enter':
            result = enter(root, args.path)
        else:
            result = create(root, args.branch, args.base, args.path, args.existing, args.apply)
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print('ERROR: '+str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
