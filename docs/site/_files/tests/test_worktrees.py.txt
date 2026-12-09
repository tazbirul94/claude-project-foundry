"""Real Git tests for branch/path isolation and read-only session-target verification."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('worktrees', Path(__file__).resolve().parents[1]/'scripts/worktrees.py')
wt = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(wt)


class Worktrees(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.repo = self.base/'repo'
        self.repo.mkdir()
        self.git('init', '-b', 'main')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        (self.repo/'file.txt').write_text('committed\n')
        self.git('add', 'file.txt')
        self.git('-c', 'commit.gpgsign=false', 'commit', '-m', 'fixture')

    def git(self, *args):
        return subprocess.run(['git', *args], cwd=self.repo, check=True, capture_output=True).stdout

    def test_preview_creates_neither_branch_nor_directory(self):
        before = self.git('for-each-ref')
        plan = wt.create(self.repo, 'feature/export')
        self.assertEqual(plan['status'], 'PREVIEW')
        self.assertFalse(Path(plan['path']).exists())
        self.assertEqual(before, self.git('for-each-ref'))
        self.assertEqual(len(wt.inventory(self.repo)), 1)

    def test_create_preserves_dirty_source_and_verifies_new_branch(self):
        (self.repo/'file.txt').write_text('current edits\n')
        (self.repo/'private.txt').write_text('untracked')
        created = wt.create(self.repo, 'bugfix/auth', apply=True)
        target = Path(created['path'])
        self.assertTrue(created['source']['dirty'])
        self.assertEqual((self.repo/'file.txt').read_text(), 'current edits\n')
        self.assertEqual((target/'file.txt').read_text(), 'committed\n')
        self.assertFalse((target/'private.txt').exists())
        entered = wt.enter(self.repo, target)
        self.assertEqual(entered['branch'], 'refs/heads/bugfix/auth')
        self.assertFalse(entered['session_switched'])
        self.assertEqual(self.git('branch', '--show-current').strip(), b'main')

    def test_busy_branch_refused_and_existing_branch_requires_explicit_mode(self):
        with self.assertRaisesRegex(ValueError, 'already checked out'):
            wt.create(self.repo, 'main', existing=True, apply=True)
        self.git('branch', 'feature/existing')
        with self.assertRaisesRegex(ValueError, 'requires --existing'):
            wt.create(self.repo, 'feature/existing', apply=True)
        result = wt.create(self.repo, 'feature/existing', existing=True, apply=True)
        self.assertEqual(wt.enter(self.repo, result['path'])['branch'], 'refs/heads/feature/existing')

    def test_existing_mode_rejects_missing_branch_or_base(self):
        with self.assertRaises(ValueError):
            wt.create(self.repo, 'missing', existing=True)
        with self.assertRaises(ValueError):
            wt.create(self.repo, 'existing', existing=True, base='main')

    def test_bad_branch_or_base_does_not_create_target(self):
        target = self.base/'unused'
        for branch, base in (('--force', None), ('bad..branch', None), ('good', '--help'), ('good', 'not-a-ref')):
            with self.assertRaises(ValueError):
                wt.create(self.repo, branch, base=base, path=target, apply=True)
        self.assertFalse(target.exists())
        self.assertEqual(len(wt.inventory(self.repo)), 1)

    def test_existing_or_nested_destination_preserved(self):
        existing = self.base/'occupied'
        existing.mkdir()
        (existing/'keep').write_text('keep')
        for path in (existing, self.repo/'nested', self.base):
            with self.assertRaises(ValueError):
                wt.create(self.repo, 'feature/reject', path=path, apply=True)
        self.assertEqual((existing/'keep').read_text(), 'keep')
        self.assertFalse((self.repo/'nested').exists())

    def test_other_repository_cannot_be_entered(self):
        other = self.base/'other'
        other.mkdir()
        subprocess.run(['git', 'init', '-b', 'main'], cwd=other, check=True, capture_output=True)
        with self.assertRaisesRegex(ValueError, 'not a registered worktree'):
            wt.enter(self.repo, other)

    def test_locked_worktree_not_silently_reused(self):
        created = wt.create(self.repo, 'feature/locked', apply=True)
        self.git('worktree', 'lock', created['path'])
        with self.assertRaisesRegex(ValueError, 'locked or prunable'):
            wt.enter(self.repo, created['path'])

    def test_creation_from_linked_worktree_uses_same_sibling_container(self):
        first = wt.create(self.repo, 'feature/one', apply=True)
        second = wt.create(Path(first['path']), 'modernization/runtime', apply=True)
        self.assertEqual(Path(first['path']).parent, Path(second['path']).parent)
        self.assertEqual(len(wt.inventory(self.repo)), 3)

    def test_path_with_spaces_and_shell_characters_is_literal(self):
        path = self.base/'space and $literal'
        result = wt.create(self.repo, 'feature/literal', path=path, apply=True)
        self.assertEqual(Path(result['path']), path)
        self.assertTrue((path/'file.txt').is_file())

    def test_unborn_repository_lists_but_cannot_create_without_a_base(self):
        unborn = self.base/'unborn'
        unborn.mkdir()
        subprocess.run(['git', 'init', '-b', 'main'], cwd=unborn, check=True, capture_output=True)
        self.assertIsNone(wt.source_state(unborn)['head'])
        self.assertEqual(len(wt.inventory(unborn)), 1)
        with self.assertRaises(ValueError):
            wt.create(unborn, 'feature/no-base', apply=True)
        self.assertFalse((self.base/'unborn.worktrees').exists())

    def readiness_config(self, value):
        path = self.repo/'.claude/framework/readiness.json'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(__import__('json').dumps(value))

    def test_readiness_absent_is_not_configured_and_does_not_write(self):
        result = wt.readiness(self.repo)
        self.assertEqual(result['status'], 'NOT_CONFIGURED')
        self.assertFalse((self.repo/'.claude').exists())

    def test_readiness_checks_presence_without_disclosing_secret_values(self):
        import json
        import os
        from unittest.mock import patch
        (self.repo/'dependencies').mkdir()
        self.readiness_config({'files':['file.txt'],'directories':['dependencies'],
                               'environment':['FOUNDRY_FIXTURE_SECRET'],'tools':['git']})
        with patch.dict(os.environ, {'FOUNDRY_FIXTURE_SECRET':'do-not-disclose'}):
            result = wt.readiness(self.repo)
        self.assertEqual(result['status'], 'READY')
        self.assertNotIn('do-not-disclose', json.dumps(result))

    def test_readiness_reports_missing_prerequisites(self):
        self.readiness_config({'files':['missing.env'],'directories':['missing-deps'],
                               'tools':['foundry-fixture-nonexistent-executable']})
        result = wt.readiness(self.repo)
        self.assertEqual(result['status'], 'NOT_READY')
        self.assertTrue(all(c['status']=='MISSING_OR_UNAVAILABLE' for c in result['checks']))
        self.assertFalse((self.repo/'missing-deps').exists())

    def test_readiness_detects_an_occupied_port_without_running_a_service(self):
        import socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
                server.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            server.bind(('127.0.0.1', 0))
            server.listen(1)
            self.readiness_config({'ports':[server.getsockname()[1]]})
            result = wt.readiness(self.repo)
        self.assertEqual(result['status'], 'NOT_READY')
        self.assertEqual(result['checks'][0]['kind'], 'ports')

    def test_readiness_rejects_bad_schema_and_traversal(self):
        for value in ({}, {'ports':[True]}, {'ports':[0]}, {'files':['../outside']},
                      {'tools':['python -c evil']}, {'environment':['bad=name']}, {'extra':[]}, {'ports':[80,80]}):
            with self.assertRaises(ValueError):
                wt.validate_readiness(self.repo, value)
