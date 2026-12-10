"""Disposable Git publication fixtures; no network, provider account or token required."""
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('git_providers', ROOT / 'scripts/git_providers.py')
g = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(g)


class GitProviders(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name).resolve()
        self.root = self.directory / 'source'
        self.root.mkdir()
        self.bare = self.directory / 'remote.git'
        self.git('init', '-b', 'main')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.git('config', 'commit.gpgsign', 'false')
        (self.root / 'file.txt').write_text('base\n')
        self.git('add', 'file.txt')
        self.git('commit', '-qm', 'base')
        self.base = self.git('rev-parse', 'HEAD').strip()
        self.branch = 'feature/DEMO-123'
        self.git('branch', self.branch)
        subprocess.run(['git', 'init', '--bare', str(self.bare)], check=True, capture_output=True)
        self.git('remote', 'add', 'origin', str(self.bare))
        self.plan = {'schema_version': 1, 'repository': str(self.root), 'branch': self.branch,
                     'base_commit': self.base, 'ticket': 'DEMO-123'}

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.root, stderr=subprocess.PIPE).decode()

    def publish(self, **kwargs):
        return g.publish(self.root, self.branch, self.base, plan=self.plan, allow_local=True, **kwargs)

    def test_provider_urls_and_custom_host(self):
        for url, provider in [('https://github.com/acme/project.git', 'github'),
                              ('git@gitlab.com:acme/team/project.git', 'gitlab'),
                              ('ssh://git@bitbucket.org/acme/project.git', 'bitbucket')]:
            self.assertEqual(g.parse_remote(url)['provider'], provider)
        self.assertEqual(g.parse_remote('ssh://git@git.company.example:7999/acme/project.git', 'bitbucket')['provider'], 'bitbucket')
        with self.assertRaises(ValueError):
            g.parse_remote('https://git.company.example/acme/project')
        with self.assertRaises(ValueError):
            g.parse_remote('https://github.com/acme/project', 'gitlab')

    def test_credential_and_command_transport_urls_are_refused(self):
        for url in ('https://alice:private-token@github.com/acme/repo',
                    'https://private-token@github.com/acme/repo',
                    'https://github.com/acme/repo?token=private',
                    'ext::sh -c dangerous', 'git@github.com:acme/$(touch-file)',
                    'ssh://git@-bad.example/acme/repo', 'https://github.com/acme/../repo'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                g.parse_remote(url)
        with self.assertRaises(ValueError):
            g.parse_remote(str(self.bare))
        self.assertEqual(g.parse_remote(str(self.bare), allow_local=True)['provider'], 'local-fixture')

    def test_offline_preview_does_not_contact_remote_or_change_tree(self):
        before = self.git('status', '--porcelain')
        with mock.patch.object(g, 'remote_tip', side_effect=AssertionError('unexpected network')):
            result = self.publish()
            self.assertEqual(result['status'], 'PREVIEW')
            self.assertFalse(result['external_write'])
            metadata = g.inspect(self.root, allow_local=True)
            self.assertIn('UNKNOWN', metadata['authentication'])
        self.assertEqual(self.git('status', '--porcelain'), before)
        self.assertIsNone(g.remote_tip(self.root, str(self.bare), 'refs/heads/' + self.branch, True))

    def test_publish_is_create_only_idempotent_and_preserves_dirty_work(self):
        (self.root / 'file.txt').write_text('private uncommitted changes\n')
        before = self.git('status', '--porcelain')
        result = self.publish(apply=True)
        self.assertEqual(result['status'], 'PUBLISHED_VERIFIED')
        self.assertEqual(result['remote_commit'], self.base)
        self.assertEqual(self.publish(apply=True)['status'], 'ALREADY_PUBLISHED')
        self.assertEqual(self.git('status', '--porcelain'), before)
        self.assertEqual((self.root / 'file.txt').read_text(), 'private uncommitted changes\n')
        self.assertEqual(self.git('branch', '--show-current').strip(), 'main')

    def test_conflicting_existing_remote_branch_is_never_updated(self):
        self.publish(apply=True)
        (self.root / 'file.txt').write_text('new content\n')
        self.git('commit', '-qam', 'next')
        tip = self.git('rev-parse', 'HEAD').strip()
        self.git('branch', '-f', self.branch, tip)
        with self.assertRaises(ValueError):
            g.publish(self.root, self.branch, tip, plan=self.plan, apply=True, allow_local=True)
        self.assertEqual(g.remote_tip(self.root, str(self.bare), 'refs/heads/' + self.branch, True), self.base)

    def test_stale_reviewed_tip_and_foreign_plan_refused_before_network(self):
        (self.root / 'file.txt').write_text('next\n')
        self.git('commit', '-qam', 'next')
        new = self.git('rev-parse', 'HEAD').strip()
        with mock.patch.object(g, 'remote_tip', side_effect=AssertionError('unexpected network')):
            with self.assertRaises(ValueError):
                g.publish(self.root, self.branch, new, apply=True, allow_local=True)
            foreign = dict(self.plan, repository=str(self.bare))
            with self.assertRaises(ValueError):
                g.publish(self.root, self.branch, self.base, plan=foreign, apply=True, allow_local=True)

    def test_multiple_push_destinations_and_credential_rewrites_refused(self):
        self.git('remote', 'set-url', '--add', '--push', 'origin', str(self.bare))
        self.git('remote', 'set-url', '--add', '--push', 'origin', 'https://github.com/acme/other')
        with self.assertRaises(ValueError):
            self.publish()
        self.git('config', '--unset-all', 'remote.origin.pushurl')
        self.git('config', 'remote.origin.url', 'https://github.com/acme/repo')
        self.git('config', 'url.https://private-token@github.com/.insteadOf', 'https://github.com/')
        with self.assertRaises(ValueError):
            g.inspect(self.root)

    def test_chained_effective_url_rewrite_is_refused_before_network(self):
        self.git('config', 'remote.origin.url', 'https://github.com/acme/repo')
        self.git('config', 'url.https://gitlab.com/team/.insteadOf', 'https://github.com/')
        self.git('config', 'url.https://bitbucket.org/other/.insteadOf', 'https://gitlab.com/')
        with mock.patch.object(g, 'remote_tip', side_effect=AssertionError('unexpected network')):
            with self.assertRaises(ValueError):
                g.inspect(self.root)

    def test_create_only_lease_rejects_racing_existing_remote_ref(self):
        (self.root / 'file.txt').write_text('different remote\n')
        self.git('commit', '-qam', 'different remote')
        different = self.git('rev-parse', 'HEAD').strip()
        original = g.run_git
        pushed = []
        def race(root, *args, **kwargs):
            if args[0] == 'push':
                pushed.append(args)
                subprocess.run(['git', '--git-dir', str(self.bare), 'fetch', str(self.root),
                                different + ':refs/heads/' + self.branch], check=True, capture_output=True)
            return original(root, *args, **kwargs)
        with mock.patch.object(g, 'run_git', side_effect=race):
            result = self.publish(apply=True)
        self.assertEqual(result['status'], 'UNCONFIRMED')
        self.assertEqual(g.remote_tip(self.root, str(self.bare), 'refs/heads/' + self.branch, True), different)
        self.assertEqual(sum('--force-with-lease=refs/heads/' + self.branch + ':' in args for args in pushed), 1)

    def test_timeout_checks_server_once_and_never_blindly_retries(self):
        original = g.run_git
        pushes = []
        def timeout(root, *args, **kwargs):
            if args[0] == 'push':
                pushes.append(args)
                original(root, *args, **kwargs)
                raise subprocess.TimeoutExpired(['git', 'push'], 30)
            return original(root, *args, **kwargs)
        with mock.patch.object(g, 'run_git', side_effect=timeout):
            result = self.publish(apply=True)
        self.assertEqual(result['status'], 'PUBLISHED_VERIFIED')
        self.assertTrue(result['recovered_after_error'])
        self.assertEqual(len(pushes), 1)
        self.assertIn('--recurse-submodules=no', pushes[0])

    def test_missing_auth_is_visible_without_transport_output_or_push(self):
        original = g.run_git
        def refused(root, *args, **kwargs):
            if args[0] == 'ls-remote':
                return subprocess.CompletedProcess(args, 128, b'', b'expired token private-token')
            if args[0] == 'push':
                self.fail('auth failure must not push')
            return original(root, *args, **kwargs)
        with mock.patch.object(g, 'run_git', side_effect=refused):
            with self.assertRaisesRegex(g.ProviderError, 'authentication') as found:
                self.publish(apply=True)
        self.assertNotIn('private-token', str(found.exception))

    def test_uncertain_write_and_unavailable_readback_remain_unconfirmed(self):
        original = g.run_git
        lookups = []
        pushes = []
        def unavailable(root, *args, **kwargs):
            if args[0] == 'ls-remote':
                lookups.append(args)
                if len(lookups) > 1:
                    return subprocess.CompletedProcess(args, 128, b'', b'private transport failure')
            if args[0] == 'push':
                pushes.append(args)
                raise subprocess.TimeoutExpired(['git', 'push'], 30)
            return original(root, *args, **kwargs)
        with mock.patch.object(g, 'run_git', side_effect=unavailable):
            result = self.publish(apply=True)
        self.assertEqual(result['status'], 'UNCONFIRMED')
        self.assertIsNone(result['external_write'])
        self.assertTrue(result['external_write_attempted'])
        self.assertEqual(len(pushes), 1)

    def test_cli_failure_does_not_echo_credential_url(self):
        self.git('config', 'remote.origin.url', 'https://alice:private-token@github.com/acme/repo')
        result = subprocess.run(['python3', str(ROOT / 'scripts/git_providers.py'), 'inspect', '--root', str(self.root)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertNotIn('private-token', result.stdout + result.stderr)
        self.assertNotIn('alice', result.stdout + result.stderr)

    def test_plan_input_requires_identity_and_commit(self):
        path = self.directory / 'plan.json'
        path.write_text(json.dumps(self.plan))
        self.assertEqual(g.load_plan(path), self.plan)
        path.write_text(json.dumps(dict(self.plan, schema_version=True)))
        with self.assertRaises(ValueError):
            g.load_plan(path)


if __name__ == '__main__':
    unittest.main()
