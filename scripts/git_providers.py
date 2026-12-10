#!/usr/bin/env python3
"""Inspect Git hosting metadata and create a reviewed remote branch, never overwrite one.

Uses the user's existing Git transport/credential facilities, not provider tokens or APIs.
Preview is offline; --check-remote reads the server; --apply can create one remote ref.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit

PROVIDERS = {'github.com': 'github', 'gitlab.com': 'gitlab', 'bitbucket.org': 'bitbucket'}
KINDS = {'github', 'gitlab', 'bitbucket'}
HASH = re.compile(r'(?:[a-f0-9]{40}|[a-f0-9]{64})\Z')
class ProviderError(ValueError):
    """An actionable message containing no untrusted configuration or transport output."""


REMOTE = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,99}\Z')


def run_git(root, *args, timeout=30, network=False, allow_local=False):
    """Never include raw Git output in errors: hooks/transports can echo credentials."""
    command = ['git', '-c', 'core.fsmonitor=false', '-c', 'credential.interactive=false']
    if network:
        command += ['-c', 'protocol.allow=never', '-c', 'protocol.https.allow=always',
                    '-c', 'protocol.ssh.allow=always', '-c', 'push.followTags=false',
                    '-c', 'remote.pushDefault=', '-c', 'push.recurseSubmodules=no']
        if allow_local:
            command += ['-c', 'protocol.file.allow=always']
    return subprocess.run(command + list(args), cwd=root, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout,
                          env=dict(os.environ, GIT_TERMINAL_PROMPT='0', GIT_OPTIONAL_LOCKS='0'))


def root_path(raw):
    path = Path(raw).resolve()
    result = run_git(path, 'rev-parse', '--show-toplevel')
    if result.returncode or Path(os.fsdecode(result.stdout).strip()).resolve() != path:
        raise ProviderError('root must be an existing Git worktree root')
    return path


def parse_remote(url, provider=None, allow_local=False):
    """Recognize common Git URLs, refusing credentials and executable transports."""
    if provider is not None and provider not in KINDS:
        raise ProviderError('unsupported provider; choose github, gitlab or bitbucket')
    if not isinstance(url, str) or not url or len(url) > 2048 or any(ord(c) < 33 for c in url):
        raise ProviderError('unsafe remote URL')
    if allow_local and (url.startswith('file://') or Path(url).is_absolute()):
        parsed = urlsplit(url) if url.startswith('file://') else None
        if parsed and (parsed.netloc or parsed.query or parsed.fragment):
            raise ProviderError('local fixture requires a local file path without URL parameters')
        return {'provider': 'local-fixture', 'host': None, 'repository': None,
                'transport': 'file', 'live_provider_verified': False}
    if '://' in url:
        parsed = urlsplit(url)
        if parsed.scheme not in ('https', 'ssh') or parsed.query or parsed.fragment or parsed.password:
            raise ProviderError('only credential-free HTTPS or SSH remotes are supported')
        if parsed.scheme == 'https' and parsed.username:
            raise ProviderError('embedded HTTPS credentials are refused; use personal credential storage')
        if parsed.username and not re.fullmatch(r'[A-Za-z0-9_.-]+', parsed.username):
            raise ProviderError('unsafe SSH username')
        host = parsed.hostname
        # Accessing port also rejects malformed port values without printing the URL.
        try:
            port = parsed.port
        except ValueError:
            raise ProviderError('invalid remote port') from None
        if port is not None and not 1 <= port <= 65535:
            raise ProviderError('invalid remote port')
        repository = parsed.path.lstrip('/')
        transport = parsed.scheme
    else:
        match = re.fullmatch(r'(?:[A-Za-z0-9_.-]+@)?([A-Za-z0-9][A-Za-z0-9.-]*):(.+)', url)
        if not match:
            raise ProviderError('remote must use a supported HTTPS or SSH URL')
        host, repository = match.groups()
        transport = 'ssh'
    if not host or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9.-]*', host):
        raise ProviderError('invalid remote host')
    if (not re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+', repository)
            or any(part in ('.', '..') for part in repository.split('/'))):
        raise ProviderError('remote must identify a safe owner/project repository path')
    detected = PROVIDERS.get(host.lower())
    if detected and provider and detected != provider:
        raise ProviderError('explicit provider conflicts with the known remote host')
    selected = detected or provider
    if not selected:
        raise ProviderError('unknown hosting site; specify --provider after verifying its identity')
    return {'provider': selected, 'host': host.lower(),
            'repository': repository.removesuffix('.git'), 'transport': transport,
            'live_provider_verified': False}


def remote_config(root, remote='origin', provider=None, allow_local=False):
    if not isinstance(remote, str) or not REMOTE.fullmatch(remote):
        raise ProviderError('remote must be a configured remote name, not a URL or option')
    listed = run_git(root, 'remote')
    if listed.returncode or remote not in listed.stdout.decode().splitlines():
        raise ProviderError('selected remote is not configured')
    resolved = run_git(root, 'remote', 'get-url', '--push', '--all', remote)
    if resolved.returncode:
        raise ProviderError('cannot resolve selected remote push destination')
    urls = resolved.stdout.decode('utf-8', errors='strict').splitlines()
    if len(urls) != 1:
        raise ProviderError('exactly one push destination is required; inspect remote configuration')
    # get-url expands pushInsteadOf/insteadOf. Inspect the effective destination, then
    # use that same URL for ls-remote and push so differing fetch URLs cannot mislead us.
    metadata = parse_remote(urls[0], provider, allow_local)
    rewrites = run_git(root, 'config', '--null', '--get-regexp', r'^url\..*\.(insteadof|pushinsteadof)$')
    if rewrites.returncode not in (0, 1):
        raise ProviderError('cannot inspect URL rewrite configuration')
    for entry in rewrites.stdout.split(b'\0'):
        if not entry:
            continue
        _, separator, prefix = entry.partition(b'\n')
        if separator and urls[0].startswith(prefix.decode('utf-8')):
            raise ProviderError('effective push URL matches another rewrite; use an unambiguous canonical destination')
    return urls[0], metadata


def inspect(root, remote='origin', provider=None, allow_local=False):
    root = root_path(root)
    _, metadata = remote_config(root, remote, provider, allow_local)
    return {'status': 'OFFLINE_METADATA', 'remote': remote, **metadata,
            'authentication': 'UNKNOWN; no connection attempted',
            'capabilities': {'git_branch_create': 'requires permitted existing Git credentials and server access',
                             'pull_merge_request': 'not implemented by this helper',
                             'mcp': 'discover actual connected tools separately; no provider API mapping assumed'},
            'side_effects': 'No network, credential reads, branch creation or configuration changes.'}


def load_plan(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 65536:
        raise ProviderError('plan must be a bounded regular JSON file')
    try:
        value = json.loads(path.read_text(encoding='utf-8'))
    except (ValueError, UnicodeError):
        raise ProviderError('invalid plan JSON') from None
    return validate_plan(value)


def validate_plan(value):
    if not isinstance(value, dict) or type(value.get('schema_version')) is not int or value['schema_version'] != 1:
        raise ProviderError('unsupported plan schema')
    for key in ('repository', 'branch', 'base_commit', 'ticket'):
        if not isinstance(value.get(key), str) or not value[key]:
            raise ProviderError('plan needs repository, branch, base_commit and ticket')
    if not HASH.fullmatch(value['base_commit']) or not re.fullmatch(r'[A-Z][A-Z0-9_]*-[1-9][0-9]*', value['ticket']):
        raise ProviderError('invalid plan base commit or ticket key')
    return value


def local_branch(root, branch, commit, plan=None):
    if (not isinstance(branch, str) or not branch or len(branch) > 240
            or branch.startswith('-') or branch.startswith('refs/')):
        raise ProviderError('a short local branch name is required')
    valid = run_git(root, 'check-ref-format', '--branch', branch)
    if valid.returncode:
        raise ProviderError('invalid branch name')
    if not isinstance(commit, str) or not HASH.fullmatch(commit):
        raise ProviderError('provide the full reviewed branch-tip commit hash')
    tip = run_git(root, 'rev-parse', '--verify', '--end-of-options', 'refs/heads/' + branch + '^{commit}')
    if tip.returncode or tip.stdout.decode().strip() != commit:
        raise ProviderError('local branch does not match the reviewed commit; inspect and reapprove its tip')
    if plan:
        validate_plan(plan)
        if Path(plan['repository']).resolve() != root or plan['branch'] != branch:
            raise ProviderError('plan repository/branch does not match the selected local target')
        ancestry = run_git(root, 'merge-base', '--is-ancestor', plan['base_commit'], commit)
        if ancestry.returncode:
            raise ProviderError('reviewed commit no longer descends from the recorded plan base')
    return 'refs/heads/' + branch


def remote_tip(root, url, ref, allow_local=False):
    try:
        result = run_git(root, 'ls-remote', '--exit-code', '--heads', '--', url, ref,
                         network=True, allow_local=allow_local)
    except subprocess.TimeoutExpired:
        raise ProviderError('remote inspection timed out; authentication/access and branch state remain unknown') from None
    if result.returncode == 2:
        return None
    if result.returncode:
        raise ProviderError('remote inspection failed; check personal authentication, network and repository permissions')
    lines = result.stdout.decode('ascii').splitlines()
    if len(lines) != 1:
        raise ProviderError('remote returned an ambiguous branch result')
    digest, _, name = lines[0].partition('\t')
    if name != ref or not HASH.fullmatch(digest):
        raise ProviderError('remote returned an invalid branch result')
    return digest


def publish(root, branch, commit, remote='origin', provider=None, plan=None,
            check_remote=False, apply=False, allow_local=False):
    """Create exactly one absent remote ref; applying is a caller-authorized external write."""
    root = root_path(root)
    ref = local_branch(root, branch, commit, plan)
    url, metadata = remote_config(root, remote, provider, allow_local)
    result = {'schema_version': 1, 'status': 'PREVIEW', 'remote': remote,
              'branch': branch, 'commit': commit, **metadata,
              'remote_state': 'NOT_CHECKED', 'external_write': False, 'external_write_attempted': False,
              'limits': 'Existing user Git authentication only. No PR/MR, ticket, tag, status or protection changes. '
                        'Trusted Git hooks/credential helpers/transports may execute; preview does not invoke them.'}
    if plan:
        result['ticket'] = plan['ticket']
        result['base_commit'] = plan['base_commit']
    if not (check_remote or apply):
        return result
    actual = remote_tip(root, url, ref, allow_local)
    result.update(remote_state='ABSENT' if actual is None else 'EXISTS', git_remote_access_verified=True)
    if actual == commit:
        return dict(result, status='ALREADY_PUBLISHED', remote_commit=actual)
    if actual is not None:
        raise ProviderError('remote branch exists at a different commit; no update or overwrite was attempted')
    if not apply:
        return result
    # Revalidate immediately before transmission. Empty expected ref is a create-only
    # compare-and-swap lease: despite the flag name it cannot overwrite an existing ref.
    local_branch(root, branch, commit, plan)
    uncertain = False
    try:
        pushed = run_git(root, 'push', '--porcelain', '--recurse-submodules=no', '--force-with-lease=' + ref + ':',
                         '--', url, commit + ':' + ref, network=True, allow_local=allow_local)
        uncertain = pushed.returncode != 0
    except subprocess.TimeoutExpired:
        uncertain = True
    try:
        actual = remote_tip(root, url, ref, allow_local)
    except ValueError:
        return dict(result, status='UNCONFIRMED', external_write=None, external_write_attempted=True,
                    recovery='A write was attempted; inspect the exact remote branch before retrying. Do not retry blindly.')
    if actual == commit:
        return dict(result, status='PUBLISHED_VERIFIED', remote_state='EXISTS',
                    remote_commit=actual, external_write=True, external_write_attempted=True, recovered_after_error=uncertain)
    return dict(result, status='UNCONFIRMED' if uncertain else 'VERIFY_FAILED', external_write=None, external_write_attempted=True,
                recovery='Remote tip was not confirmed. Inspect before retrying; no automatic retry or rollback was performed.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('inspect', 'publish'):
        command = sub.add_parser(name)
        command.add_argument('--root', type=Path, default=Path.cwd())
        command.add_argument('--remote', default='origin')
        command.add_argument('--provider', choices=sorted(KINDS))
        command.add_argument('--allow-local-fixture', action='store_true', help='allow local bare remotes only for disposable tests')
        if name == 'publish':
            selection = command.add_mutually_exclusive_group(required=True)
            selection.add_argument('--plan', type=Path)
            selection.add_argument('--branch')
            command.add_argument('--commit', required=True, help='full reviewed local branch-tip hash')
            command.add_argument('--check-remote', action='store_true', help='read-only network branch lookup')
            command.add_argument('--apply', action='store_true', help='create one absent remote branch after concrete authorization')
    args = parser.parse_args(argv)
    try:
        if args.command == 'inspect':
            value = inspect(args.root, args.remote, args.provider, args.allow_local_fixture)
        else:
            plan = load_plan(args.plan) if args.plan else None
            value = publish(args.root, plan['branch'] if plan else args.branch, args.commit,
                            args.remote, args.provider, plan, args.check_remote, args.apply,
                            args.allow_local_fixture)
        print(json.dumps(value, indent=2))
        return 1 if value['status'] in ('UNCONFIRMED', 'VERIFY_FAILED') else 0
    except ProviderError as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 1
    except (OSError, ValueError, UnicodeError, subprocess.TimeoutExpired):
        # Unexpected parse/process details can include URLs or config. Keep them private.
        print('ERROR: invalid input or Git unavailable/timed out; inspect safe local configuration and retry the read-only preview.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
