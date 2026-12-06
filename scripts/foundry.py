#!/usr/bin/env python3
"""Local Foundry entry point. Preview setup/update/remove, check a repo, or print standalone prompts."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CATALOG = BASE.parent / '.claude/framework/prompts.json'
if not CATALOG.is_file():
    CATALOG = BASE / 'prompts.json'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('setup', 'update', 'remove', 'doctor'):
        command = commands.add_parser(name)
        command.add_argument('--target', default='.', help='existing repository or empty directory')
        if name != 'doctor':
            command.add_argument('--apply', action='store_true', help='apply the previewed changes')
        if name in ('setup', 'update'):
            command.add_argument('--profiles', nargs='*', default=None)
            command.add_argument('--hooks', action=argparse.BooleanOptionalAction, default=None)
    command = commands.add_parser('prompt', help='print a prompt without installing Foundry or calling a model')
    command.add_argument('name', nargs='?', default='list')
    args = parser.parse_args(argv)
    try:
        if args.command == 'prompt':
            catalog = json.loads(CATALOG.read_text(encoding='utf-8'))
            if args.name == 'list':
                for name, item in catalog.items():
                    print(f'{name}: {item["title"]}')
            elif args.name == 'all':
                print('# Copy-and-paste prompt library\n')
                print('Replace angle-bracket fields before use. These prompts work without Foundry installation or slash commands. They need no Python when copied from this page.\n')
                print('Generated from `.claude/framework/prompts.json` with `python3 scripts/foundry.py prompt all`.\n')
                for name, item in catalog.items():
                    print(f'## {item["title"]} (`{name}`)\n\n```text\n{item["prompt"]}\n```\n')
            elif args.name in catalog:
                print(catalog[args.name]['prompt'])
            else:
                parser.error('unknown prompt; use prompt list')
            return 0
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
        return subprocess.run(command, check=False).returncode
    except (OSError, ValueError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
