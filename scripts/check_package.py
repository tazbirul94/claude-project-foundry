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
        # A managed installation can generate the same integrated workspace.
        assert (existing/'.claude/framework/dashboard-assets/workspace.js').is_file()
        (existing/'README.md').write_text('# Fixture project\n\n## Acceptance criteria\n\nPreserve company instructions.\n')
        for script, args in (('skill_lab.py', ['--root', str(existing), 'scan', '--apply']),
                             ('docs.py', ['--root', str(existing)])):
            subprocess.run([str(python), str(existing/'.claude/framework'/script), *args],
                           cwd=existing, check=True, capture_output=True, text=True)
        public = (existing/'docs/site/assets/handbook.js').read_text()
        assert 'Fixture project' in public and 'schema_version' in public
        assert 'workspace.js' in (existing/'docs/skill-dashboard/index.html').read_text()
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
        # Exercise the shipped ticket-to-worktree-to-remote path, entirely locally.
        for name in ('git-strategy', 'ticket-branch'):
            assert (existing/f'.claude/skills/{name}/SKILL.md').is_file()
            assert (existing/f'.agents/skills/{name}/SKILL.md').is_file()
        delivery = existing/'.claude/framework/git_delivery.py'
        providers = existing/'.claude/framework/git_providers.py'
        def helper(script, *args):
            value = subprocess.run([str(python), str(script), *args], cwd=existing,
                                   check=True, capture_output=True, text=True)
            return json.loads(value.stdout)
        example = existing/'.claude/framework/templates/git-policy.example.json'
        before = helper(delivery, '--root', str(existing), 'policy', '--input', str(example))
        assert before['status'] == 'PREVIEW'
        helper(delivery, '--root', str(existing), 'policy', '--input', str(example), '--apply')
        assert helper(delivery, '--root', str(existing), 'policy', '--input', str(example), '--apply')['status'] == 'CURRENT'
        ticket = root/'ticket.json'
        ticket.write_text(json.dumps({'schema_version':1, 'key':'DEMO-123', 'issue_type':'story',
                                      'assignee':'fixture-user', 'current_user':'fixture-user'}))
        plan = helper(delivery, '--root', str(existing), 'plan', '--ticket', str(ticket))
        created = helper(delivery, '--root', str(existing), 'create', '--ticket', str(ticket),
                         '--expected-base', plan['base_commit'], '--expected-policy', plan['policy_sha256'], '--apply')
        assert created['status'] == 'CREATED'
        resumed = helper(delivery, '--root', str(existing), 'create', '--ticket', str(ticket), '--resume')
        assert resumed['status'] == 'RESUMED' and resumed['head_commit'] == plan['base_commit']
        bare = root/'remote.git'
        subprocess.run(['git', 'init', '--bare', str(bare)], check=True, capture_output=True)
        subprocess.run(['git', 'remote', 'add', 'origin', str(bare)], cwd=existing, check=True, capture_output=True)
        saved_plan = root/'plan.json';saved_plan.write_text(json.dumps(plan))
        selection = ['--root', str(existing), '--remote', 'origin', '--plan', str(saved_plan),
                     '--commit', created['head_commit'], '--allow-local-fixture']
        assert helper(providers, 'publish', *selection)['status'] == 'PREVIEW'
        assert helper(providers, 'publish', *selection, '--apply')['status'] == 'PUBLISHED_VERIFIED'
        assert helper(providers, 'publish', *selection, '--apply')['status'] == 'ALREADY_PUBLISHED'
        run('remove', '--apply', cwd=existing)
        assert readiness.exists(), 'user-owned readiness configuration removed'
        assert (existing/'.claude/framework/git-policy.json').exists(), 'user-owned Git policy removed'
        assert (existing/'keep.txt').read_text() == 'keep'
        assert (existing/'CLAUDE.md').read_bytes() == b'# Existing instructions\n'
        assert not (existing/'.claude/skills/work/SKILL.md').exists()
    return {'status': 'PASS', 'wheel': wheel.name,
            'checks': ['console entry point', 'preview is read-only', 'profile preflight',
                       'new and existing project installation', 'Jira Claude/Codex payload and standalone draft checks',
                       'profile update', 'hooks default off',
                       'modified-file protection', 'standalone worktree helper and private-file exclusion',
                       'configured readiness and user-owned config retention', 'fast/full CLI gate execution',
                       'ticket policy/plan/create/resume and create-only bare-remote publication',
                       'installed unified dashboard and public guide generation',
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
