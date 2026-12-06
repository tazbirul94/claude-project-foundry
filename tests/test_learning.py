"""Synthetic local lifecycle fixtures; these tests do not measure real skill quality."""
from pathlib import Path
import copy
import importlib.util
import json
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('learning', ROOT / 'scripts/learning.py')
learning = importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(learning)
lab = learning.lab


class LearningTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve();self.counter = 0
        shutil.copytree(ROOT / '.claude', self.root / '.claude', ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        self.put('.claude/skills/unit-testing/evals/evals.json', lab.seed(self.root, 'unit-testing'))

    def put(self, path, data):
        target = self.root / path;target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data if isinstance(data, bytes) else lab.encode(data));return path

    def use(self, skill='unit-testing', **overrides):
        self.counter += 1
        artifact = self.put(f'{lab.BASE}/artifacts/use-{self.counter}.txt', b'Synthetic fixture, not real project or model evidence.')
        data = learning.prepare(self.root, skill)
        data.update(kind='observed', outcome='failed', category='instruction_gap',
                    summary='Synthetic instruction-gap fixture for local validation only.', reviewer='fixture',
                    evidence=[{'path': artifact, 'sha256': lab.sha((self.root / artifact).read_bytes())}],
                    checks=[{'argv': ['fixture-check'], 'status': 'FAIL', 'exit_code': 1}])
        data.update(overrides)
        source = self.put(f'{lab.BASE}/artifacts/use-{self.counter}.json', data)
        return data, source

    def begin(self, skill=None, **options):
        return learning.begin(self.root, skill, 'fixture', 'Reviewed synthetic instruction-gap applicability.', **options)['cycle']

    def close(self, cycle, decision='retained', **options):
        return learning.close(self.root, cycle['id'], decision, 'fixture', 'Reviewed synthetic cycle decision only.', **options)

    def pair(self):
        original = (self.root / '.claude/skills/unit-testing/SKILL.md').read_bytes()
        path = self.put(f'{lab.BASE}/artifacts/candidate.md', original + b'\nPreserve the actual failure evidence for review.\n')
        proposal = lab.propose(self.root, 'unit-testing', path, 'Synthetic regression candidate, not a measured improvement.')
        identities = []
        for candidate in (None, proposal['id']):
            record = lab.prepare_eval(self.root, 'unit-testing', candidate)
            artifact = self.put(f'{lab.BASE}/artifacts/eval-{candidate or "baseline"}.txt', b'Synthetic model-run fixture used only by unit tests.')
            record.update(kind='observed', model='fixture', settings_sha256='a'*64,
                          cache_condition='cold', evaluator='fixture', tokens=90 if candidate else 100,
                          latency_seconds=1.0 if candidate else 1.5)
            for i, case in enumerate(record['cases']):
                case.update(passed=bool(candidate) or i > 0, evidence=artifact,
                            evidence_sha256=lab.sha((self.root / artifact).read_bytes()))
            path = self.put(f'{lab.BASE}/artifacts/record-{candidate or "baseline"}.json', record)
            identities.append(lab.import_eval(self.root, path)['id'])
        return proposal['id'], *identities

    def test_prepare_is_ungraded_and_record_preview_does_not_create_history(self):
        with self.assertRaises(ValueError):
            learning.record(self.root, self.put('pending.json', learning.prepare(self.root, 'unit-testing')), True)
        _, source = self.use()
        result = learning.record(self.root, source)
        self.assertFalse((self.root / learning.BASE).exists())
        first = learning.record(self.root, source, True)
        self.assertEqual(first['id'], result['id'])
        learning.record(self.root, source, True)
        self.assertEqual(len(learning.uses(self.root)), 1)

    def test_queue_excludes_synthetic_environment_and_application_failures(self):
        for overrides in ({'kind': 'synthetic'}, {'category': 'environment'}, {'category': 'application_defect'},
                          {'category': 'unknown'}, {'outcome': 'blocked'}):
            _, source = self.use(**overrides);learning.record(self.root, source, True)
        self.assertEqual(learning.queue(self.root)['pending'], [])
        _, source = self.use();learning.record(self.root, source, True)
        self.assertEqual(len(learning.queue(self.root)['pending']), 1)

    def test_one_active_cycle_and_consumed_uses_do_not_loop(self):
        _, source = self.use();learning.record(self.root, source, True)
        cycle = self.begin(apply=True)
        with self.assertRaisesRegex(ValueError, 'active'):
            self.begin(apply=True)
        self.close(cycle, apply=True)
        self.assertIsNone(learning.queue(self.root)['active'])
        self.assertEqual(learning.queue(self.root)['pending'], [])
        self.assertIn('NOT_RUN', learning.report(self.root))

    def test_revision_and_measurement_validation(self):
        data, _ = self.use()
        for key, value in (('project_revision', 'wrong'), ('skill_sha256', 'f'*64),
                           ('metrics', {'tokens': True, 'latency_seconds': None, 'cost_usd': None}),
                           ('metrics', {'tokens': None, 'latency_seconds': float('nan'), 'cost_usd': None}),
                           ('outcome', 'passed')):
            changed = copy.deepcopy(data);changed[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                learning.record(self.root, self.put('invalid.json', changed), True)
        self.assertEqual(learning.uses(self.root), [])

    def test_old_skill_observation_requires_reviewed_rebase(self):
        _, source = self.use();learning.record(self.root, source, True)
        path = self.root / '.claude/skills/unit-testing/SKILL.md';path.write_bytes(path.read_bytes() + b'\nChanged\n')
        with self.assertRaisesRegex(ValueError, 'allow-stale'):
            self.begin(apply=True)
        cycle = self.begin(allow_stale=True, apply=True)
        self.assertEqual(cycle['baseline_sha256'], lab.inspect(self.root, 'unit-testing')['skill_sha256'])

    def test_missing_and_changed_use_evidence_block_acceptance_but_allow_blocked_exit(self):
        for missing in ('record', 'artifact'):
            with self.subTest(missing=missing):
                data, source = self.use();event = learning.record(self.root, source, True)
                cycle = self.begin(apply=True)
                path = (self.root / event['path']) if missing == 'record' else (self.root / data['evidence'][0]['path'])
                path.unlink()
                with self.assertRaisesRegex(ValueError, 'evidence'):
                    self.close(cycle, apply=True)
                result = self.close(cycle, decision='blocked', apply=True)
                self.assertTrue(result['outcome']['evidence_issues'])
                self.assertIsNone(learning.queue(self.root)['active'])

    def test_active_skill_removal_can_close_blocked_without_wedging_queue(self):
        _, source = self.use();learning.record(self.root, source, True);cycle = self.begin(apply=True)
        (self.root / '.claude/skills/unit-testing/SKILL.md').unlink()
        result = self.close(cycle, decision='blocked', apply=True)
        self.assertIsNone(result['outcome']['current_sha256'])
        self.assertIsNone(learning.queue(self.root)['active'])

    def test_promotion_requires_actual_reviewed_lab_promotion_and_pair(self):
        _, source = self.use();learning.record(self.root, source, True);cycle = self.begin(apply=True)
        candidate, baseline, improved = self.pair()
        options = dict(candidate=candidate, baseline_eval=baseline, candidate_eval=improved)
        with self.assertRaises((ValueError, OSError)):
            self.close(cycle, decision='promoted', apply=True, **options)
        lab.promote(self.root, candidate, baseline, improved, 'fixture', True)
        result = self.close(cycle, decision='promoted', apply=True, **options)
        self.assertEqual(result['outcome']['benchmark_status'], 'PAIRED_OBSERVED')
        self.assertEqual(result['outcome']['comparison']['metrics']['tokens']['delta'], -10)
        self.assertIn('PAIRED_OBSERVED', learning.report(self.root))
        artifact = lab.load(self.root, f'{lab.BASE}/evaluations/{improved}.json')['record']['cases'][0]['evidence']
        (self.root / artifact).write_bytes(b'changed evidence')
        report = learning.report(self.root)
        self.assertIn('INVALID_OR_STALE', report)
        self.assertNotIn('| PAIRED_OBSERVED |', report)

    def test_closed_benchmark_becomes_stale_after_rollback(self):
        _, source = self.use();learning.record(self.root, source, True);cycle = self.begin(apply=True)
        candidate, baseline, improved = self.pair()
        lab.promote(self.root, candidate, baseline, improved, 'fixture', True)
        self.close(cycle, decision='promoted', candidate=candidate, baseline_eval=baseline,
                   candidate_eval=improved, apply=True)
        lab.rollback(self.root, candidate, True)
        report = learning.report(self.root)
        self.assertIn('INVALID_OR_STALE', report)
        self.assertIn('active skill changed since cycle closure', report)

    def test_missing_or_changed_artifacts_and_traversal_are_rejected(self):
        data, _ = self.use()
        for path in ('../outside.txt', lab.BASE + '/artifacts/../../outside.txt'):
            altered = copy.deepcopy(data);altered['evidence'][0]['path'] = path
            with self.assertRaises((ValueError, OSError)):
                learning.record(self.root, self.put('invalid.json', altered), True)
        (self.root / data['evidence'][0]['path']).write_bytes(b'changed')
        with self.assertRaises(ValueError):
            learning.record(self.root, self.put('invalid.json', data), True)


if __name__ == '__main__':
    unittest.main()
