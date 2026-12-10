"""Disposable Git policy, ticket planning, worktree isolation and receipt recovery tests."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('git_delivery', ROOT / 'scripts/git_delivery.py')
delivery = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(delivery)


class GitDelivery(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.repo = self.base / 'repo'
        self.repo.mkdir()
        self.git('init', '-b', 'main')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.git('config', 'core.hooksPath', str(self.base / 'no-hooks'))
        (self.repo / 'file.txt').write_text('committed\n')
        self.git('add', 'file.txt')
        self.git('-c', 'commit.gpgsign=false', 'commit', '-m', 'fixture')
        self.settings = json.loads((ROOT / '.claude/framework/templates/git-policy.example.json').read_text())
        self.ticket = {'schema_version': 1, 'key': 'DEMO-123', 'issue_type': 'story',
                       'summary': 'Private company request never copied to branch',
                       'assignee': 'user-one', 'current_user': 'user-one'}

    def git(self, *args, cwd=None):
        return subprocess.run(['git', *args], cwd=cwd or self.repo, capture_output=True, check=True).stdout

    def configure(self):
        return delivery.policy(self.repo, self.settings, apply=True)

    def create(self, ticket, **kwargs):
        if kwargs.get('apply') and not kwargs.get('resume'):
            preview = delivery.plan(self.repo, ticket, **{k: kwargs[k] for k in ('kind', 'slug', 'confirm_assignee') if k in kwargs})
            kwargs.setdefault('expected_base', preview['base_commit'])
            kwargs.setdefault('expected_policy', preview['policy_sha256'])
        return delivery.create(self.repo, ticket, **kwargs)

    def test_inventory_and_policy_preview_are_read_only(self):
        before = self.git('status', '--porcelain=v1')
        result = delivery.inspect(self.repo)
        self.assertIsNone(result['policy'])
        self.assertIn('UNKNOWN', result['branch_protections'])
        self.assertEqual(delivery.policy(self.repo, self.settings)['status'], 'PREVIEW')
        self.assertFalse((self.repo / '.claude').exists())
        self.assertEqual(before, self.git('status', '--porcelain=v1'))

    def test_policy_apply_is_idempotent_and_preserves_conflicting_policy(self):
        self.assertEqual(self.configure()['status'], 'CREATED')
        path = self.repo / delivery.POLICY
        original = path.read_bytes()
        self.assertEqual(delivery.policy(self.repo, self.settings, apply=True)['status'], 'CURRENT')
        changed = copy.deepcopy(self.settings)
        changed['merge_policy'] = 'merge commit'
        with self.assertRaisesRegex(ValueError, 'existing Git policy differs'):
            delivery.policy(self.repo, changed, apply=True)
        self.assertEqual(original, path.read_bytes())

    def test_policy_rejects_unsafe_refs_unknown_fields_and_missing_decisions(self):
        for field, value in (('bases', {'feature': '--upload-pack=bad'}), ('prefixes', {'feature': 'bad..name'})):
            changed = copy.deepcopy(self.settings)
            changed[field].update(value)
            with self.assertRaises(ValueError):
                delivery.policy(self.repo, changed, apply=True)
        changed = copy.deepcopy(self.settings)
        changed['token'] = 'not-allowed'
        with self.assertRaises(ValueError):
            delivery.policy(self.repo, changed, apply=True)
        changed = copy.deepcopy(self.settings)
        changed['tag_format'] = 'guess-a-tag'
        with self.assertRaises(ValueError):
            delivery.policy(self.repo, changed, apply=True)
        self.assertFalse((self.repo / '.claude').exists())

    def test_ticket_type_maps_and_plan_does_not_create_refs(self):
        self.configure()
        before = self.git('for-each-ref')
        for issue_type, kind in [('story', 'feature'), ('feature', 'feature'), ('bug', 'bugfix'),
                                 ('task', 'task'), ('subtask', 'task'), ('release', 'release')]:
            ticket = dict(self.ticket, issue_type=issue_type)
            result = delivery.plan(self.repo, ticket)
            self.assertEqual(result['kind'], kind)
            self.assertEqual(result['branch'], kind + '/DEMO-123')
            self.assertFalse(result['ticket_metadata_verified'])
            self.assertNotIn(self.ticket['summary'], json.dumps(result))
        self.assertEqual(before, self.git('for-each-ref'))
        self.assertEqual(len(delivery.WT.inventory(self.repo)), 1)

    def test_base_resolution_uses_branch_not_same_name_tag_and_rejects_ambiguous_tracking(self):
        self.configure()
        original = self.git('rev-parse', 'HEAD').decode().strip()
        self.git('tag', 'main')
        (self.repo / 'next.txt').write_text('advanced main')
        self.git('add', 'next.txt')
        self.git('-c', 'commit.gpgsign=false', 'commit', '-m', 'advance main')
        expected = self.git('rev-parse', 'refs/heads/main').decode().strip()
        result = delivery.plan(self.repo, self.ticket)
        self.assertNotEqual(original, expected)
        self.assertEqual(result['base_ref'], 'refs/heads/main')
        self.assertEqual(result['base_commit'], expected)
        self.git('update-ref', 'refs/remotes/main', original)
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            delivery.plan(self.repo, self.ticket)
        self.settings['bases']['feature'] = 'refs/heads/main'
        (self.repo / delivery.POLICY).write_text(json.dumps(self.settings))
        self.assertEqual(delivery.plan(self.repo, self.ticket)['base_commit'], expected)
        self.settings['bases']['feature'] = 'refs/remotes/main'
        (self.repo / delivery.POLICY).write_text(json.dumps(self.settings))
        self.assertEqual(delivery.plan(self.repo, self.ticket)['base_commit'], original)

    def test_hotfix_is_explicit_and_uses_configured_production_base(self):
        self.git('branch', 'production')
        self.settings['bases']['hotfix'] = 'production'
        self.configure()
        with self.assertRaisesRegex(ValueError, 'production_urgent'):
            delivery.plan(self.repo, dict(self.ticket, issue_type='bug'), kind='hotfix')
        result = delivery.plan(self.repo, dict(self.ticket, production_urgent=True), kind='hotfix')
        self.assertEqual(result['base_ref'], 'refs/heads/production')
        self.assertEqual(result['kind'], 'hotfix')
        self.assertEqual(delivery.plan(self.repo, dict(self.ticket, issue_type='bug', production_urgent=True))['kind'], 'bugfix')

    def test_assignee_mismatch_and_unknown_identity_need_confirmation(self):
        self.configure()
        for ticket in (dict(self.ticket, current_user='someone-else'),
                       {'schema_version': 1, 'key': 'DEMO-123', 'issue_type': 'story'}):
            self.assertTrue(delivery.plan(self.repo, ticket)['blockers'])
            with self.assertRaisesRegex(ValueError, 'assignee'):
                self.create(ticket, apply=True)
        created = self.create(dict(self.ticket, current_user='someone-else'),
                                  confirm_assignee=True, apply=True)
        self.assertEqual(created['status'], 'CREATED')

    def test_explicit_slug_sanitizes_untrusted_text_without_shell_execution(self):
        self.configure()
        result = delivery.plan(self.repo, self.ticket, slug='Invoice export; $(touch INJECTED) ../ @{}')
        self.assertEqual(result['branch'], 'feature/DEMO-123-invoice-export-touch-injected')
        self.assertFalse((self.repo / 'INJECTED').exists())
        self.git('check-ref-format', '--branch', result['branch'])
        for ticket in (dict(self.ticket, key='--help'), dict(self.ticket, key='DEMO-1; touch INJECTED'),
                       dict(self.ticket, issue_type='API_TOKEN=private')):
            with self.assertRaises(ValueError):
                delivery.plan(self.repo, ticket)

    def test_custom_issue_type_requires_explicit_kind(self):
        self.configure()
        ticket = dict(self.ticket, issue_type='Customer change')
        with self.assertRaisesRegex(ValueError, 'explicit --kind'):
            delivery.plan(self.repo, ticket)
        self.assertEqual(delivery.plan(self.repo, ticket, kind='task')['branch'], 'task/DEMO-123')

    def test_missing_base_stops_before_writing(self):
        self.settings['bases']['feature'] = 'missing-release'
        self.configure()
        before = self.git('for-each-ref')
        with self.assertRaises(ValueError):
            self.create(self.ticket, apply=True)
        self.assertEqual(before, self.git('for-each-ref'))
        self.assertEqual(len(delivery.WT.inventory(self.repo)), 1)

    def test_preview_then_create_preserves_dirty_work_and_records_minimum_state(self):
        self.configure()
        (self.repo / 'file.txt').write_text('uncommitted source edits\n')
        (self.repo / 'private.txt').write_text('private source data')
        preview = self.create(self.ticket)
        self.assertFalse(Path(preview['path']).exists())
        created = self.create(self.ticket, apply=True)
        self.assertEqual(created['status'], 'CREATED')
        self.assertTrue(created['source_dirty'])
        self.assertFalse(created['session_switched'])
        path = Path(created['path'])
        self.assertEqual((path / 'file.txt').read_text(), 'committed\n')
        self.assertEqual((self.repo / 'file.txt').read_text(), 'uncommitted source edits\n')
        self.assertFalse((path / 'private.txt').exists())
        self.assertEqual(self.git('branch', '--show-current').strip(), b'main')
        record = json.loads(Path(created['receipt']).read_text())
        self.assertEqual(record['ticket'], 'DEMO-123')
        self.assertNotIn('summary', record)
        self.assertNotIn('assignee', record)
        self.assertNotIn(self.ticket['summary'], Path(created['receipt']).read_text())

    def test_resume_requires_receipt_and_explicit_session_ownership(self):
        self.configure()
        created = self.create(self.ticket, apply=True)
        with self.assertRaisesRegex(ValueError, '--resume'):
            self.create(self.ticket, apply=True)
        resumed = self.create(self.ticket, resume=True)
        self.assertEqual(resumed['status'], 'RESUMED')
        self.assertEqual(resumed['path'], created['path'])
        self.assertEqual(len(delivery.WT.inventory(self.repo)), 2)
        with self.assertRaisesRegex(ValueError, 'differs from recorded'):
            self.create(self.ticket, path=self.base / 'another', resume=True)
        with self.assertRaisesRegex(ValueError, 'no matching receipt'):
            self.create(dict(self.ticket, key='DEMO-999'), resume=True)

    def test_unrelated_branch_collision_is_never_adopted(self):
        self.configure()
        self.git('branch', 'feature/DEMO-123')
        with self.assertRaisesRegex(ValueError, 'requires --existing'):
            self.create(self.ticket, apply=True)
        with self.assertRaisesRegex(ValueError, 'no matching receipt'):
            self.create(self.ticket, resume=True)
        self.assertEqual(len(delivery.WT.inventory(self.repo)), 1)

    def test_resume_allows_verified_descendants_but_refuses_changed_branch_or_policy(self):
        self.configure()
        created = self.create(self.ticket, apply=True)
        target = Path(created['path'])
        (target / 'new.txt').write_text('feature implementation')
        self.git('add', 'new.txt', cwd=target)
        self.git('-c', 'commit.gpgsign=false', 'commit', '-m', 'implementation', cwd=target)
        resumed = self.create(self.ticket, resume=True)
        self.assertEqual(resumed['head_commit'], self.git('rev-parse', 'HEAD', cwd=target).decode().strip())
        self.git('checkout', '-b', 'unrelated', cwd=target)
        with self.assertRaisesRegex(ValueError, 'branch changed'):
            self.create(self.ticket, resume=True)
        self.git('checkout', created['branch'], cwd=target)
        settings = copy.deepcopy(self.settings)
        settings['merge_policy'] = 'merge commit'
        (self.repo / delivery.POLICY).write_text(json.dumps(settings))
        with self.assertRaisesRegex(ValueError, 'policy'):
            self.create(self.ticket, resume=True)

    def test_creation_requires_reviewed_pins_and_refuses_moved_base_or_policy(self):
        self.configure()
        preview = delivery.create(self.repo, self.ticket)
        with self.assertRaisesRegex(ValueError, 'requires --expected-base'):
            delivery.create(self.repo, self.ticket, apply=True)
        (self.repo / 'next.txt').write_text('base moved')
        self.git('add', 'next.txt')
        self.git('-c', 'commit.gpgsign=false', 'commit', '-m', 'new base')
        with self.assertRaisesRegex(ValueError, 'base moved'):
            delivery.create(self.repo, self.ticket, apply=True, expected_base=preview['base_commit'],
                            expected_policy=preview['policy_sha256'])
        preview = delivery.create(self.repo, self.ticket)
        changed = copy.deepcopy(self.settings)
        changed['merge_policy'] = 'merge commit'
        (self.repo / delivery.POLICY).write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError, 'policy changed'):
            delivery.create(self.repo, self.ticket, apply=True, expected_base=preview['base_commit'],
                            expected_policy=preview['policy_sha256'])
        self.assertEqual(len(delivery.WT.inventory(self.repo)), 1)

    def test_symlink_policy_is_refused(self):
        self.configure()
        path = self.repo / delivery.POLICY
        target = self.base / 'original-policy.json'
        path.rename(target)
        try:
            path.symlink_to(target)
        except OSError:
            self.skipTest('symlinks unavailable')
        with self.assertRaisesRegex(ValueError, 'symlink'):
            delivery.plan(self.repo, self.ticket)

    def test_cli_inspect_policy_plan_and_create_preview(self):
        policy_input = self.base / 'policy.json'
        ticket_input = self.base / 'ticket.json'
        policy_input.write_text(json.dumps(self.settings))
        ticket_input.write_text(json.dumps(self.ticket))
        def cli(*args):
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/git_delivery.py'), '--root', str(self.repo), *args],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)
        self.assertEqual(cli('inspect')['status'], 'INSPECTED')
        self.assertEqual(cli('policy', '--input', str(policy_input))['status'], 'PREVIEW')
        self.assertEqual(cli('policy', '--input', str(policy_input), '--apply')['status'], 'CREATED')
        self.assertEqual(cli('plan', '--ticket', str(ticket_input))['branch'], 'feature/DEMO-123')
        self.assertEqual(cli('create', '--ticket', str(ticket_input))['status'], 'PREVIEW')
        self.assertEqual(len(delivery.WT.inventory(self.repo)), 1)


if __name__ == '__main__':
    unittest.main()
