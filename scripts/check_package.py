#!/usr/bin/env python3
"""Exercise a built wheel in an isolated environment, without a source checkout."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import venv


def check(wheel):
    with tempfile.TemporaryDirectory() as raw:
        root = Path(raw).resolve()
        env = root/'env'
        venv.EnvBuilder(with_pip=True).create(env)
        binary = env/('Scripts' if os.name == 'nt' else 'bin')
        python = binary/('python.exe' if os.name == 'nt' else 'python')
        subprocess.run([str(python), '-m', 'pip', 'install', '--no-index', '--no-deps', str(wheel)],
                       check=True, capture_output=True, text=True)
        tool = binary/('claude-foundry.exe' if os.name == 'nt' else 'claude-foundry')

        def run(*args, expected=0, cwd=root):
            result = subprocess.run([str(tool), *args], cwd=cwd, capture_output=True, text=True)
            if result.returncode != expected:
                raise AssertionError(f'{args}: exit {result.returncode}\n{result.stdout}\n{result.stderr}')
            return result.stdout

        run('--version')
        new = root/'new-project'
        run('init', str(new))
        assert not new.exists(), 'preview created target'
        run('init', str(new), '--profiles', 'missing-profile', '--apply', expected=2)
        assert not new.exists(), 'invalid selection created target'
        run('init', str(new), '--profiles', 'python-fastapi', '--apply')
        skill = new/'.claude/skills/work/SKILL.md'
        for relative in ('.agents/skills/jira-product-owner/SKILL.md',
                         '.claude/skills/jira-product-owner/SKILL.md',
                         '.claude/framework/portable-workflows/jira-product-owner.md'):
            assert (new/relative).is_file(), relative
        jira = new/'.claude/framework/jira_tickets.py'
        draft = new/'.claude/framework/templates/jira-draft.example.json'
        checked = subprocess.run([str(python), str(jira), 'check', '--input', str(draft)],
                                 cwd=new, check=True, capture_output=True, text=True)
        assert json.loads(checked.stdout)['status'] == 'VALID_LOCAL_DRAFT'
        subprocess.run([str(python), str(jira), 'render', '--input', str(draft)],
                       cwd=new, check=True, capture_output=True, text=True)
        original = skill.read_bytes()
        assert not (new/'.claude/settings.json').exists(), 'hooks enabled by default'
        assert (new/'.claude/framework/profiles/python-fastapi.md').is_file()
        run('source', '--target', str(new))
        run('update', '--target', str(new), '--profiles', 'go-echo', '--no-hooks')
        assert (new/'.claude/framework/profiles/python-fastapi.md').exists(), 'preview changed profile'
        run('update', '--target', str(new), '--profiles', 'go-echo', '--no-hooks', '--apply')
        assert (new/'.claude/framework/profiles/go-echo.md').exists()
        assert not (new/'.claude/framework/profiles/python-fastapi.md').exists()
        skill.write_bytes(original+b'\nlocal customization\n')
        run('update', '--target', str(new), '--apply', expected=1)
        run('remove', '--target', str(new), '--apply', expected=1)
        skill.write_bytes(original)
        existing = root/'existing-project'
        existing.mkdir()
        (existing/'keep.txt').write_text('keep', encoding='utf-8')
        (existing/'CLAUDE.md').write_bytes(b'# Existing instructions\n')
        run('init', '--here', '--apply', cwd=existing)
        gates = existing/'.claude/framework/gates.json'
        gates.write_text(json.dumps({'gates':[
            {'name':'unit','argv':[str(python),'-c','pass']},
            {'name':'broad','argv':[str(python),'-c','raise SystemExit(1)']}
        ]}))
        fast = json.loads(run('verify', '--mode', 'fast', '--checks', 'unit', '--execute', cwd=existing))
        assert fast['omitted_checks'] == ['broad'] and not fast['completion_eligible']
        run('verify', '--mode', 'full', '--execute', cwd=existing, expected=1)
        readiness = existing/'.claude/framework/readiness.json'
        readiness.write_text(json.dumps({'tools':['git'], 'files':['keep.txt']}))
        # Commit the shared toolkit: ignored ownership/local files must not cross checkouts.
        for args in (['init', '-b', 'main'], ['add', '.'],
                     ['-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                      '-c', 'commit.gpgsign=false', 'commit', '-m', 'fixture']):
            subprocess.run(['git', *args], cwd=existing, check=True, capture_output=True)
        helper = existing/'.claude/framework/worktrees.py'
        created = subprocess.run([str(python), str(helper), 'create', '--branch', 'feature/isolated', '--apply'],
                                 cwd=existing, capture_output=True, text=True, check=True)
        checkout = Path(json.loads(created.stdout)['path'])
        assert (checkout/'.claude/skills/worktree/SKILL.md').is_file()
        assert not (checkout/'.claude/framework-manifest.json').exists()
        subprocess.run([str(python), str(checkout/'.claude/framework/worktrees.py'), 'list'],
                       cwd=checkout, capture_output=True, check=True)
        ready = subprocess.run([str(python), str(checkout/'.claude/framework/worktrees.py'), 'ready'],
                               cwd=checkout, capture_output=True, text=True, check=True)
        assert json.loads(ready.stdout)['status'] == 'READY'
        run('remove', '--apply', cwd=existing)
        assert readiness.exists(), 'user-owned readiness configuration removed'
        assert (existing/'keep.txt').read_text() == 'keep'
        assert (existing/'CLAUDE.md').read_bytes() == b'# Existing instructions\n'
        assert not (existing/'.claude/skills/work/SKILL.md').exists()
    return {'status': 'PASS', 'wheel': wheel.name,
            'checks': ['console entry point', 'preview is read-only', 'profile preflight',
                       'new and existing project installation', 'Jira Claude/Codex payload and standalone draft checks',
                       'profile update', 'hooks default off',
                       'modified-file protection', 'standalone worktree helper and private-file exclusion',
                       'configured readiness and user-owned config retention', 'fast/full CLI gate execution',
                       'removal and original-byte restoration'],
            'limits': 'Local built-package behavior only; no remote Git install, native agents or model calls.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wheel-dir', type=Path, required=True)
    args = parser.parse_args()
    wheels = list(args.wheel_dir.glob('claude_project_foundry-*.whl'))
    if len(wheels) != 1:
        parser.error('expected exactly one Foundry wheel')
    print(json.dumps(check(wheels[0].resolve()), indent=2))


if __name__ == '__main__':
    main()
