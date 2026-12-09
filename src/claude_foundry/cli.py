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
    args = parser.parse_args(argv)
    runtime = Path(__file__).resolve().parent / '_payload' / 'scripts' / 'foundry.py'
    if not runtime.is_file():
        parser.error('bundled runtime missing; install the built package rather than editable mode')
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
            target.mkdir(parents=True)
        command = ['setup', '--target', str(target)]
        if args.profiles is not None:
            command += ['--profiles', *args.profiles]
        if args.hooks is not None:
            command += ['--hooks' if args.hooks else '--no-hooks']
    else:
        command = [args.command, '--target', args.target]
    if getattr(args, 'apply', False):
        command.append('--apply')
    return subprocess.run([sys.executable, str(runtime), *command], check=False).returncode
