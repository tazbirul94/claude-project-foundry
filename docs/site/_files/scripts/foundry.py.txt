#!/usr/bin/env python3
"""Use Foundry locally: preview setup/update/remove, inspect readiness, or compose a task prompt."""
import argparse
import json
import importlib.util
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CATALOG = BASE.parent / '.claude/framework/prompts.json'
if not CATALOG.is_file():
    CATALOG = BASE / 'prompts.json'


def load_prompts(path=CATALOG):
    """Reject incomplete catalogs rather than print broken task instructions."""
    catalog = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(catalog, dict) or not catalog or 'work' not in catalog:
        raise ValueError('prompt catalog must include the everyday work prompt')
    for name, item in catalog.items():
        if (not isinstance(item, dict) or set(item) != {'title', 'prompt', 'default_task', 'example'}
                or any(not isinstance(value, str) or not value.strip() for value in item.values())
                or item['prompt'].count('{{task}}') != 1):
            raise ValueError('invalid prompt catalog entry: ' + name)
    return catalog


def compose(item, task=None, criteria=None, constraints=None):
    for name, value in (('task', task), ('criteria', criteria), ('constraints', constraints)):
        if value is not None and not value.strip():
            raise ValueError(name + ' cannot be empty')
    if task is None and (criteria is not None or constraints is not None):
        raise ValueError('--criteria and --constraints require --task')
    result = item['prompt'].replace('{{task}}', item['default_task'] if task is None else task)
    for title, value in (('Acceptance criteria', criteria), ('Constraints', constraints)):
        if value is not None:
            result += '\n\n' + title + ':\n' + value
    return result


def prompt_library(catalog):
    parts = ['# Copy-and-paste prompt library',
             'Start with **work**: replace only the task line, or paste it with the task already in your conversation. Specialist prompts are optional. No Foundry installation or Python is needed to copy these prompts.',
             'Generated from `.claude/framework/prompts.json` with `python3 scripts/foundry.py prompt all`. To fill a task locally: `python3 scripts/foundry.py prompt --task "Fix expired-session handling"`. This only prints text; it never invokes a model.']
    for name, item in catalog.items():
        parts.extend([f'## {item["title"]} (`{name}`)',
                      'Example task: ' + item['example'],
                      '```text\n' + compose(item) + '\n```'])
    return '\n\n'.join(parts) + '\n'


def source_info(target):
    """Expose update metadata only; never print original-file backups from the manifest."""
    spec = importlib.util.spec_from_file_location('foundry_source_engine', BASE / 'framework.py')
    engine = importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
    root = engine.target_path(target)
    path = engine.safe(root, engine.MANIFEST)
    if path.exists():
        data = engine.read_json(path)
        hint = data.get('source_checkout')
        if hint is not None and (not isinstance(hint, str) or not hint.strip()):
            raise ValueError('invalid source checkout hint')
        return {'distribution': 'managed', 'version': data.get('version'),
                'source_checkout': hint, 'update_mode': 'ownership-aware update from reviewed source'}
    marker = engine.safe(root, '.claude/framework/template.json')
    if marker.exists():
        mode = engine.read_json(marker).get('mode')
        return {'distribution': mode, 'source_checkout': str(root) if mode == 'project-template' else None,
                'update_mode': 'reviewed Git changes; do not fabricate managed ownership'}
    return {'distribution': 'not-managed', 'source_checkout': None,
            'update_mode': 'inspect existing assets and reconcile ownership before setup/update'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('setup', 'update', 'remove', 'doctor', 'status', 'source'):
        command = commands.add_parser(name)
        command.add_argument('--target', default='.', help='existing repository or empty directory')
        if name in ('setup', 'update', 'remove'):
            command.add_argument('--apply', action='store_true', help='apply the previewed changes')
        if name in ('setup', 'update'):
            command.add_argument('--profiles', nargs='*', default=None)
            command.add_argument('--hooks', action=argparse.BooleanOptionalAction, default=None)
    command = commands.add_parser('verify', help='preview or run configured fast/full gates')
    command.add_argument('--target', default='.')
    command.add_argument('--mode', choices=('fast', 'full'), default='full')
    command.add_argument('--checks', nargs='+')
    command.add_argument('--execute', action='store_true')
    command = commands.add_parser('prompt', help='print a reusable prompt; defaults to everyday work')
    command.add_argument('name', nargs='?', default='work', help='work, list, all, or a specialist name')
    command.add_argument('--task', help='fill the task verbatim; never evaluated as code')
    command.add_argument('--criteria', help='optional observable acceptance criteria')
    command.add_argument('--constraints', help='optional compatibility, architecture or security constraints')
    args = parser.parse_args(argv)
    try:
        if args.command == 'verify':
            command = [sys.executable, str(BASE / 'framework.py'), 'gate', '--target', args.target, '--mode', args.mode]
            if args.checks is not None:
                command.extend(['--checks', *args.checks])
            if args.execute:
                command.append('--execute')
            return subprocess.run(command, check=False).returncode
        if args.command == 'prompt':
            catalog = load_prompts()
            if args.name in ('list', 'all'):
                if any(value is not None for value in (args.task, args.criteria, args.constraints)):
                    raise ValueError('task options apply to one prompt, not list/all')
                if args.name == 'all':
                    print(prompt_library(catalog), end='')
                else:
                    for name, item in catalog.items():
                        print(f'{name}: {item["title"]}')
            elif args.name in catalog:
                print(compose(catalog[args.name], args.task, args.criteria, args.constraints))
            else:
                parser.error('unknown prompt; use prompt list')
            return 0
        if args.command == 'source':
            print(json.dumps(source_info(args.target), indent=2));return 0
        if args.command == 'status':
            return subprocess.run([sys.executable, str(BASE / 'workspace.py'), '--root', args.target,
                                   'status'], check=False).returncode
        target = Path(args.target).absolute()
        manifest = target / '.claude/framework-manifest.json'
        if args.command == 'setup' and manifest.exists():
            raise ValueError('Foundry is already managed here; use update to preserve selections')
        if args.command in ('update', 'remove') and not manifest.is_file():
            raise ValueError('no managed installation; use setup for a new target, or reconcile template-owned files manually')
        operation = {'setup': 'install', 'remove': 'uninstall'}.get(args.command, args.command)
        command = [sys.executable, str(BASE / 'framework.py'), operation, '--target', args.target]
        if args.command != 'doctor' and not args.apply:
            command.append('--dry-run')
        if args.command in ('setup', 'update'):
            if args.profiles is not None:
                command.extend(['--profiles', *args.profiles])
            if args.hooks is not None:
                command.append('--hooks' if args.hooks else '--no-hooks')
            elif args.command == 'setup':
                command.append('--no-hooks')
        result = subprocess.run(command, check=False).returncode
        if result == 0 and args.command in ('setup', 'update'):
            if args.apply:
                print('\nReady: open Claude in ' + str(target) + ' and use /work <your task>.')
                print('Inspect readiness: python3 .claude/framework/foundry.py status')
            else:
                print('\nPreview only. Inspect the paths, then repeat with --apply to write.')
        return result
    except (OSError, ValueError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
