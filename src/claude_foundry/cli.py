"""Install project-local workflows, then work through Claude slash commands."""
import argparse
from pathlib import Path
import subprocess
import sys


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', action='version', version='%(prog)s 0.5.0')
    commands = parser.add_subparsers(dest='command', required=True)
    init = commands.add_parser('init', help='initialize a new directory or existing project')
    init.add_argument('path', nargs='?', help='new or existing project directory')
    init.add_argument('--here', action='store_true', help='use the current directory')
    init.add_argument('--apply', action='store_true', help='write files; otherwise preview only')
    init.add_argument('--profiles', nargs='*')
    init.add_argument('--hooks', action=argparse.BooleanOptionalAction, default=None)
    for name in ('update', 'remove', 'doctor', 'status', 'source'):
        command = commands.add_parser(name)
        command.add_argument('--target', default='.')
        if name in ('update', 'remove'):
            command.add_argument('--apply', action='store_true')
        if name == 'update':
            command.add_argument('--profiles', nargs='*')
            command.add_argument('--hooks', action=argparse.BooleanOptionalAction, default=None)
    command = commands.add_parser('verify', help='preview or execute configured fast/full checks')
    command.add_argument('--target', default='.')
    command.add_argument('--mode', choices=('fast', 'full'), default='full')
    command.add_argument('--checks', nargs='+')
    command.add_argument('--execute', action='store_true')
    args = parser.parse_args(argv)
    runtime = Path(__file__).resolve().parent / '_payload' / 'scripts' / 'foundry.py'
    if not runtime.is_file():
        parser.error('bundled runtime missing; install the built package rather than editable mode')
    if args.command in ('init', 'update') and args.profiles is not None:
        available = {p.stem for p in (runtime.parents[1]/'.claude/framework/profiles').glob('*.md')}
        unknown = set(args.profiles) - available
        if unknown:
            parser.error('unknown profiles: ' + ', '.join(sorted(unknown)))
    if args.command == 'init':
        if bool(args.path) == args.here:
            parser.error('choose a project path or --here')
        target = Path.cwd() if args.here else Path(args.path).absolute()
        # Validate before creating directories, including preview and symlink ancestry.
        if any(p.is_symlink() for p in (target, *target.parents)):
            parser.error('target has symlink ancestor')
        resolved = target.resolve()
        if resolved in (Path.home(), Path('/')) or any(
            resolved.is_relative_to(p) for p in (Path.home()/'.claude', Path.home()/'.config/claude')
        ):
            parser.error('global target refused')
        if target.exists() and not target.is_dir():
            parser.error('target is not a directory')
        if not target.exists():
            if not args.apply:
                print(f'Preview only: would create {target} and install Foundry (hooks off by default). Repeat with --apply.')
                return 0
            try:
                target.mkdir(parents=True)
            except OSError as exc:
                parser.error('cannot create project directory: ' + str(exc))
        command = ['setup', '--target', str(target)]
    else:
        command = [args.command, '--target', args.target]
    if args.command in ('init', 'update'):
        if args.profiles is not None:
            command += ['--profiles', *args.profiles]
        if args.hooks is not None:
            command += ['--hooks' if args.hooks else '--no-hooks']
    if args.command == 'verify':
        command += ['--mode', args.mode]
        if args.checks is not None:
            command += ['--checks', *args.checks]
        if args.execute:
            command.append('--execute')
    if getattr(args, 'apply', False):
        command.append('--apply')
    return subprocess.run([sys.executable, str(runtime), *command], check=False).returncode
