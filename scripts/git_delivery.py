#!/usr/bin/env python3
"""Plan ticket-driven Git work and create isolated local worktrees; no network calls."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import sys

KINDS = ('feature', 'bugfix', 'hotfix', 'task', 'release')
POLICY = '.claude/framework/git-policy.json'
STRATEGIES = ('trunk-based', 'github-flow', 'gitflow', 'custom')
TYPE_KINDS = {'story': 'feature', 'feature': 'feature', 'bug': 'bugfix', 'bugfix': 'bugfix',
              'task': 'task', 'subtask': 'task', 'release': 'release'}


def worktrees():
    # Source and installed helpers share this directory. Import the implementation directly.
    source = Path(__file__).with_name('worktrees.py')
    spec = importlib.util.spec_from_file_location('foundry_delivery_worktrees', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


WT = worktrees()


def bounded(value, field, limit=500):
    if not isinstance(value, str) or not value.strip() or len(value) > limit or any(ord(c) < 32 for c in value):
        raise ValueError('invalid bounded text: ' + field)
    if re.search(r'(?i)Bearer\s+\S+|(?:password|api[_-]?key|api[_-]?token|authorization|secret)\s*[:=]\s*\S+', value):
        raise ValueError('possible credential; remove it from ' + field)
    return value.strip()


def safe_path(path):
    path = Path(path).absolute()
    if any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('symlink refused; use the physical path')
    return path


def load_json(path):
    path = safe_path(path)
    if not path.is_file() or path.stat().st_size > 100000:
        raise ValueError('JSON input must be a regular file under 100KB')
    return json.loads(path.read_text(encoding='utf-8'))


def validate_policy(value):
    fields = {'schema_version', 'strategy', 'bases', 'prefixes', 'merge_policy', 'version_scheme', 'tag_format'}
    if not isinstance(value, dict) or set(value) != fields or type(value['schema_version']) is not int or value['schema_version'] != 1:
        raise ValueError('policy must use the documented schema_version 1 fields')
    if value['strategy'] not in STRATEGIES:
        raise ValueError('choose an explicit supported strategy or custom')
    for field in ('bases', 'prefixes'):
        if not isinstance(value[field], dict) or set(value[field]) != set(KINDS):
            raise ValueError(field + ' must specify feature, bugfix, hotfix, task and release')
        for kind, raw in value[field].items():
            ref = bounded(raw, field + '.' + kind, 100)
            if ref != raw or ref.startswith('-') or re.search(r'[\s~^:?*\[\\]', ref) or '@{' in ref:
                raise ValueError('unsafe ' + field + ' ref')
            if field == 'bases' and ref.startswith('refs/') and not ref.startswith(('refs/heads/', 'refs/remotes/')):
                raise ValueError('bases must name local or remote-tracking branches, not tags or other refs')
            if field == 'prefixes' and not re.fullmatch(r'[a-z][a-z0-9-]*(?:/[a-z][a-z0-9-]*)*', ref):
                raise ValueError('prefixes require lowercase slash-separated name segments')
    for field in ('merge_policy', 'version_scheme', 'tag_format'):
        bounded(value[field], field, 200)
    if value['tag_format'].count('{version}') != 1:
        raise ValueError('tag_format must include exactly one {version} placeholder')
    return value


def policy_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def policy(root, value, apply=False):
    root = WT.root_path(root)
    validate_policy(value)
    path = safe_path(root / POLICY)
    # Validate selected base syntax without requiring every release branch to exist yet.
    for prefix in value['prefixes'].values():
        WT.git(root, 'check-ref-format', '--branch', prefix + '/DEMO-1')
    for base in value['bases'].values():
        WT.git(root, 'check-ref-format', '--branch', base)
    result = {'status': 'PREVIEW', 'path': str(path), 'policy': value,
              'side_effects': 'Only the repo-local policy file when --apply is given; no refs, settings, tags or releases.'}
    if path.exists():
        existing = validate_policy(load_json(path))
        if existing != value:
            raise ValueError('existing Git policy differs; review and edit it explicitly rather than overwrite it')
        result['status'] = 'CURRENT'
    elif apply:
        path.parent.mkdir(parents=True, exist_ok=True)
        # Exclusive creation preserves a policy created by another writer in the meantime.
        with path.open('x', encoding='utf-8') as stream:
            stream.write(json.dumps(value, indent=2) + '\n')
        result['status'] = 'CREATED'
    return result


def inspect(root):
    root = WT.root_path(root)
    policy_path = safe_path(root / POLICY)
    head = WT.source_state(root)
    names = WT.git(root, 'for-each-ref', '--count=100', '--format=%(refname)', 'refs/heads', 'refs/remotes').stdout.decode().splitlines()
    tags = WT.git(root, 'tag', '--list', '--sort=-version:refname').stdout.decode().splitlines()[:30]
    default = WT.git(root, 'symbolic-ref', '--quiet', 'refs/remotes/origin/HEAD', allowed=(0, 1, 128))
    evidence = ['CONTRIBUTING.md', 'AGENTS.md', 'CLAUDE.md', 'README.md', 'pyproject.toml',
                'package.json', '.releaserc', '.releaserc.json', 'release.config.js',
                '.github/workflows', '.gitlab-ci.yml', 'bitbucket-pipelines.yml']
    return {'status': 'INSPECTED', 'repository': str(root), 'source': head, 'refs': names, 'tags': tags,
            'origin_default_ref': default.stdout.decode().strip() or None,
            'policy': validate_policy(load_json(policy_path)) if policy_path.exists() else None,
            'evidence_paths': [p for p in evidence if (root / p).exists()],
            'branch_protections': 'UNKNOWN: local Git cannot verify provider protections',
            'limits': 'Local read-only inventory; no fetch, remote authentication or provider-policy inspection.'}


def validate_ticket(value):
    required = {'schema_version', 'key', 'issue_type'}
    allowed = required | {'summary', 'assignee', 'current_user', 'production_urgent', 'parent'}
    if not isinstance(value, dict) or not required <= set(value) or set(value) - allowed:
        raise ValueError('ticket must use the documented schema fields')
    if type(value['schema_version']) is not int or value['schema_version'] != 1:
        raise ValueError('unsupported ticket schema_version')
    if not isinstance(value['key'], str) or not re.fullmatch(r'[A-Z][A-Z0-9_]*-[1-9][0-9]*', value['key']):
        raise ValueError('ticket key must be a bounded Jira-style key')
    if len(value['key']) > 50:
        raise ValueError('ticket key is too long')
    bounded(value['issue_type'], 'issue_type', 80)
    for field in ('summary', 'assignee', 'current_user', 'parent'):
        if value.get(field) is not None:
            bounded(value[field], field)
    if 'production_urgent' in value and type(value['production_urgent']) is not bool:
        raise ValueError('production_urgent must be an explicit boolean')
    return value


def resolve_base(root, configured):
    # Never use Git's DWIM resolution: a same-name tag may otherwise win over a branch.
    candidates = [configured] if configured.startswith('refs/') else [
        'refs/heads/' + configured, 'refs/remotes/' + configured]
    present = [ref for ref in candidates if WT.git(root, 'show-ref', '--verify', '--quiet', ref,
                                                 allowed=(0, 1)).returncode == 0]
    if len(present) != 1:
        raise ValueError('base branch missing or ambiguous; configure an explicit refs/heads/ or refs/remotes/ branch')
    ref = present[0]
    commit = WT.git(root, 'rev-parse', '--verify', '--end-of-options', ref + '^{commit}').stdout.decode().strip()
    return ref, commit


def plan(root, ticket, kind=None, slug=None, confirm_assignee=False):
    root = WT.root_path(root)
    ticket = validate_ticket(ticket)
    settings = validate_policy(load_json(root / POLICY))
    kind = kind or TYPE_KINDS.get(ticket['issue_type'].lower())
    if kind not in KINDS:
        raise ValueError('custom issue type needs an explicit --kind mapping')
    if kind == 'hotfix' and ticket.get('production_urgent') is not True:
        raise ValueError('hotfix requires an explicit production_urgent true decision and configured production base')
    prefix = settings['prefixes'][kind]
    branch = prefix + '/' + ticket['key']
    if slug is not None:
        # Summaries are never used automatically: the explicit label must be safe to publish.
        raw = bounded(slug, 'slug', 200).lower()
        cleaned = re.sub(r'[^a-z0-9]+', '-', raw).strip('-')[:48].rstrip('-')
        if not cleaned:
            raise ValueError('slug must contain ASCII letters or numbers')
        branch += '-' + cleaned
    if len(branch) > 160:
        raise ValueError('branch name exceeds 160 characters')
    WT.git(root, 'check-ref-format', '--branch', branch)
    base_ref, commit = resolve_base(root, settings['bases'][kind])
    assignee_ok = bool(ticket.get('assignee') and ticket.get('current_user') and ticket['assignee'] == ticket['current_user'])
    blockers = [] if assignee_ok or confirm_assignee else ['Confirm the ticket assignee/ownership before local creation with --confirm-assignee.']
    state = WT.source_state(root)
    return {'schema_version': 1, 'status': 'PREVIEW', 'repository': str(root), 'ticket': ticket['key'],
            'kind': kind, 'branch': branch, 'base_ref': base_ref, 'base_commit': commit,
            'policy_sha256': policy_digest(settings), 'source_dirty': state['dirty'], 'blockers': blockers,
            'ticket_metadata_verified': False,
            'limits': 'Input is user-supplied metadata, not proof of live MCP verification. No fetch, refs, worktrees, remote writes or session switch.'}


def receipt_path(root, branch):
    common = WT.git(root, 'rev-parse', '--git-common-dir').stdout.decode().strip()
    common = Path(common) if Path(common).is_absolute() else root / common
    directory = safe_path(safe_path(common).resolve() / 'foundry-git-delivery')
    return directory / (hashlib.sha256(branch.encode()).hexdigest() + '.json')


def check_receipt(root, proposed, record, target=None):
    fields = {'schema_version', 'repository', 'ticket', 'kind', 'branch', 'base_ref', 'base_commit', 'policy_sha256', 'path'}
    if not isinstance(record, dict) or set(record) != fields or type(record['schema_version']) is not int or record['schema_version'] != 1:
        raise ValueError('invalid local branch receipt')
    for key in ('repository', 'ticket', 'kind', 'branch', 'base_ref', 'policy_sha256'):
        if record[key] != proposed[key]:
            raise ValueError('branch receipt differs from the requested ticket, repository or policy')
    if not isinstance(record['base_commit'], str) or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', record['base_commit']):
        raise ValueError('invalid receipt base commit')
    path = safe_path(record['path']).resolve()
    if target is not None and safe_path(target).resolve() != path:
        raise ValueError('requested path differs from recorded worktree')
    entered = WT.enter(root, path)
    if entered['branch'] != 'refs/heads/' + proposed['branch']:
        raise ValueError('recorded worktree branch changed; inspect it before resuming')
    head = entered['source']['head']
    ancestor = WT.git(root, 'merge-base', '--is-ancestor', record['base_commit'], head, allowed=(0, 1))
    if ancestor.returncode:
        raise ValueError('branch no longer descends from the recorded base commit')
    ref_head = WT.git(root, 'rev-parse', '--verify', '--end-of-options', 'refs/heads/' + proposed['branch'] + '^{commit}').stdout.decode().strip()
    if ref_head != head:
        raise ValueError('worktree HEAD does not match the recorded branch ref')
    return entered


def create(root, ticket, kind=None, slug=None, confirm_assignee=False, path=None, apply=False, resume=False,
           expected_base=None, expected_policy=None):
    root = WT.root_path(root)
    proposed = plan(root, ticket, kind, slug, confirm_assignee)
    receipt = receipt_path(root, proposed['branch'])
    if receipt.exists():
        if not resume:
            raise ValueError('a receipt already exists; inspect session ownership then use --resume')
        record = load_json(receipt)
        entered = check_receipt(root, proposed, record, path)
        return {**proposed, 'status': 'RESUMED', 'base_commit': record['base_commit'], 'path': entered['path'],
                'head_commit': entered['source']['head'], 'worktree_dirty': entered['source']['dirty'],
                'session_switched': False, 'receipt': str(receipt),
                'next_action': 'Bind tools to this verified path or open a separate session there. No checkout or caller cwd change occurred.'}
    if resume:
        raise ValueError('no matching receipt; do not adopt an unrelated existing branch or worktree')
    if apply and (expected_base is None or expected_policy is None):
        raise ValueError('new creation --apply requires --expected-base and --expected-policy from the reviewed preview')
    if expected_base is not None and expected_base != proposed['base_commit']:
        raise ValueError('base moved since preview; review a new plan before creation')
    if expected_policy is not None and expected_policy != proposed['policy_sha256']:
        raise ValueError('Git policy changed since preview; review a new plan before creation')
    if proposed['blockers'] and apply:
        raise ValueError(proposed['blockers'][0])
    created = WT.create(root, proposed['branch'], base=proposed['base_commit'], path=path, apply=apply)
    result = {**proposed, 'status': created['status'], 'path': created['path'], 'session_switched': False,
              'next_action': 'Bind every subsequent tool to this worktree path after creation; the helper cannot switch the caller session.',
              'limits': created['limits'] + ' Receipts live in Git metadata, not checkpoints containing ticket prose or credentials.'}
    if apply:
        record = {key: proposed[key] for key in ('schema_version', 'repository', 'ticket', 'kind', 'branch', 'base_ref', 'base_commit', 'policy_sha256')}
        record['path'] = created['path']
        receipt.parent.mkdir(parents=True, exist_ok=True)
        try:
            with receipt.open('x', encoding='utf-8') as stream:
                stream.write(json.dumps(record, indent=2) + '\n')
        except OSError as exc:
            raise ValueError('worktree was created but receipt could not be saved; inspect the worktree before any retry') from exc
        result.update(head_commit=created['head'], receipt=str(receipt))
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('inspect')
    command = commands.add_parser('policy')
    command.add_argument('--input', type=Path, required=True)
    command.add_argument('--apply', action='store_true')
    for name in ('plan', 'create'):
        command = commands.add_parser(name)
        command.add_argument('--ticket', type=Path, required=True)
        command.add_argument('--kind', choices=KINDS)
        command.add_argument('--slug')
        command.add_argument('--confirm-assignee', action='store_true')
        if name == 'create':
            command.add_argument('--path', type=Path)
            command.add_argument('--apply', action='store_true')
            command.add_argument('--resume', action='store_true')
            command.add_argument('--expected-base', help='reviewed preview base_commit; required for a new --apply')
            command.add_argument('--expected-policy', help='reviewed preview policy_sha256; required for a new --apply')
    args = parser.parse_args(argv)
    try:
        if args.command == 'inspect':
            result = inspect(args.root)
        elif args.command == 'policy':
            result = policy(args.root, load_json(args.input), args.apply)
        else:
            kwargs = {'kind': args.kind, 'slug': args.slug, 'confirm_assignee': args.confirm_assignee}
            if args.command == 'create':
                kwargs.update(path=args.path, apply=args.apply, resume=args.resume,
                              expected_base=args.expected_base, expected_policy=args.expected_policy)
            result = (plan if args.command == 'plan' else create)(args.root, load_json(args.ticket), **kwargs)
        if args.command == 'create':
            resume_argv = [sys.executable, str(Path(__file__).resolve()), '--root', result['repository'],
                           'create', '--ticket', str(args.ticket.resolve()), '--resume']
            for flag, value in (('--kind', args.kind), ('--slug', args.slug)):
                if value is not None:
                    resume_argv.extend([flag, value])
            if args.confirm_assignee:
                resume_argv.append('--confirm-assignee')
            result['resume_argv'] = resume_argv
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
