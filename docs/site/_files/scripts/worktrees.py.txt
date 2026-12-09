#!/usr/bin/env python3
"""Preview/create linked Git worktrees and verify session targets; never switches the caller's cwd."""
import argparse
import json
import os
import re
import shutil
import socket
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


def relative_path(root, value):
    if (not isinstance(value, str) or not value or '\\' in value or ':' in value
            or Path(value).is_absolute() or '..' in Path(value).parts or value == '.'):
        raise ValueError('readiness paths must be project-relative without traversal')
    path = root/value
    if any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('readiness path has a symlink ancestor')
    return path


def validate_readiness(root, value):
    keys = {'tools', 'files', 'directories', 'environment', 'ports'}
    if not isinstance(value, dict) or set(value)-keys:
        raise ValueError('invalid readiness configuration keys')
    for key, items in value.items():
        if not isinstance(items, list) or len(items)>100:
            raise ValueError('readiness fields must be bounded arrays')
        if key == 'ports':
            if any(type(x) is not int or not 1<=x<=65535 for x in items):
                raise ValueError('ports must be integers from 1 to 65535')
        else:
            if any(not isinstance(x, str) or not x or len(x)>500 for x in items):
                raise ValueError('readiness fields require nonempty strings')
            if key in ('files', 'directories'):
                for item in items:
                    relative_path(root, item)
            elif key == 'environment' and any(not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', x) for x in items):
                raise ValueError('invalid environment variable name')
            elif key == 'tools' and any(not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.+-]*', x) for x in items):
                raise ValueError('tools must be executable names, not commands or paths')
        if len(set(items)) != len(items):
            raise ValueError('duplicate readiness check')
    if not any(value.values()):
        raise ValueError('at least one readiness check is required')
    return value


def readiness(root):
    state = source_state(root)
    config = relative_path(root, '.claude/framework/readiness.json')
    result = {'status': 'NOT_CONFIGURED', 'path': str(root), 'source': state, 'checks': [],
              'limits': 'Presence checks only; no project commands or installs. Prerequisite contents and environment values are never emitted. Environment presence uses this helper process, not automatic .env loading. Ports are momentary IPv4 loopback bind checks, not reservations. No service connectivity or application verification.'}
    if not config.exists():
        return result
    if config.stat().st_size>64000:
        raise ValueError('readiness configuration is too large')
    value = validate_readiness(root, json.loads(config.read_text(encoding='utf-8')))
    for kind in ('tools', 'files', 'directories', 'environment', 'ports'):
        for item in value.get(kind, []):
            if kind == 'tools':
                passed = shutil.which(item) is not None
            elif kind in ('files', 'directories'):
                path = relative_path(root, item)
                passed = path.is_file() if kind == 'files' else path.is_dir()
            elif kind == 'environment':
                passed = bool(os.environ.get(item))
            else:
                try:
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
                        if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
                            probe.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
                        probe.bind(('127.0.0.1', item))
                    passed = True
                except OSError:
                    passed = False
            result['checks'].append({'kind': kind, 'name': item, 'status': 'PASS' if passed else 'MISSING_OR_UNAVAILABLE'})
    result['status'] = 'READY' if all(c['status']=='PASS' for c in result['checks']) else 'NOT_READY'
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', default='.', help='existing repository worktree root')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('list')
    commands.add_parser('ready', help='inspect configured tools, local prerequisites and ports without executing commands')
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
        elif args.command == 'ready':
            result = readiness(root)
        elif args.command == 'enter':
            result = enter(root, args.path)
        else:
            result = create(root, args.branch, args.base, args.path, args.existing, args.apply)
        print(json.dumps(result, indent=2))
        return 2 if result['status'] in ('NOT_CONFIGURED', 'NOT_READY') else 0
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print('ERROR: '+str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
