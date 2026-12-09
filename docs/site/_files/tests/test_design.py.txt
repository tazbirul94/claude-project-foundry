import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
module_spec = importlib.util.spec_from_file_location('design', ROOT / 'scripts/design.py')
design = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(design)


class DesignTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        shutil.copytree(ROOT / '.claude', self.root / '.claude',
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        (self.root / 'scripts').mkdir()
        for name in ('framework.py', 'project.py', 'design.py'):
            shutil.copyfile(ROOT / 'scripts' / name, self.root / 'scripts' / name)
        self.path = self.root / 'docs/project/design.json'
        self.path.parent.mkdir(parents=True)
        self.choices = {
            'project_type': 'backend', 'backend': 'go-echo', 'deployment': 'monolith',
            'module_architecture': 'layered', 'domain_model': 'crud', 'read_write': 'crud',
            'communication': 'synchronous', 'transaction_boundary': 'local',
            'database': 'in-memory', 'model_source': 'dummy',
            'validation': 'request-and-domain', 'api': 'rest',
            'authentication': 'none', 'tests': 'unit-integration', 'delivery_strategy': 'vertical',
        }

    def write(self, choices=None, confirmed=None, details=None):
        chosen = self.choices.copy() if choices is None else choices
        self.path.write_text(json.dumps({'schema_version': 1, 'choices': chosen,
                                        'confirmed': chosen.copy() if confirmed is None else confirmed,
                                        'details': details or {}, 'confirmed_details': {key: value for key, value in (details or {}).items() if key not in ('notes','schema_sha256')}}))

    def cli(self, *args, expected=0, script=None):
        result = subprocess.run([sys.executable, str(script or ROOT / 'scripts/design.py'),
                                 *args, '--target', str(self.root)], capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        return json.loads(result.stdout) if result.stdout else None

    def test_empty_interview_is_read_only_and_conditional(self):
        result = self.cli('interview', '--section', 'foundation')
        self.assertEqual({q['id'] for q in result['questions']}, {'project_type', 'backend'})
        self.assertFalse(self.path.exists())
        self.assertEqual(result['confirmed'], {})
        self.assertNotIn('saga', {item['id'] for item in result['pending']})

    def test_confirmed_basic_choices_pass_without_success_claim(self):
        self.write();before = self.path.read_bytes()
        result = self.cli('check')
        self.assertEqual(result['status'], 'CHOICES_RECORDED')
        self.assertEqual(result['application_correctness'], 'NOT_VERIFIED')
        self.assertEqual(before, self.path.read_bytes())

    def test_unconfirmed_choices_remain_pending(self):
        self.write(confirmed={})
        result = self.cli('check', expected=2)
        self.assertTrue(all(item['reason'] == 'not confirmed' for item in result['pending']))

    def test_layering_ddd_cqrs_and_events_are_independent_axes(self):
        self.choices.update(domain_model='ddd', read_write='cqrs-shared', communication='event-driven',
                            event_transport='in-process')
        self.write();result = self.cli('check')
        self.assertEqual(result['choices']['module_architecture'], 'layered')
        self.assertNotIn('saga', result['choices'])

    def test_changed_answer_cannot_reuse_old_confirmation(self):
        self.write();value=json.loads(self.path.read_text());value['choices']['backend']='aspnet-core'
        self.path.write_text(json.dumps(value));self.cli('check', expected=1)

    def test_changed_custom_backend_cannot_reuse_old_detail_confirmation(self):
        self.choices['backend']='other';self.write(details={'backend_other':'Rust/Axum'})
        self.cli('check')
        value=json.loads(self.path.read_text());value['details']['backend_other']='Ruby/Rails'
        self.path.write_text(json.dumps(value));self.cli('check',expected=1)

    def test_custom_detail_present_but_unconfirmed_is_pending(self):
        self.choices['backend']='other';self.write(details={'backend_other':'Rust/Axum'})
        value=json.loads(self.path.read_text());value['confirmed_details']={}
        self.path.write_text(json.dumps(value));result=self.cli('check',expected=2)
        self.assertIn('backend_other',{item['id'] for item in result['pending']})

    def test_no_persistence_still_supports_dummy_models_or_explicit_none(self):
        self.choices.update(database='none',model_source='dummy');self.write();self.cli('check')
        self.choices['model_source']='none';self.write();self.cli('check')

    def test_schema_change_invalidates_pinned_artifact(self):
        self.choices.update(database='postgresql',model_source='schema')
        schema=self.root/'docs/schema.sql';schema.write_text('CREATE TABLE Example (id integer);')
        digest=hashlib.sha256(schema.read_bytes()).hexdigest()
        self.write(details={'schema_path':'docs/schema.sql','schema_sha256':digest});self.cli('check')
        schema.write_text('CREATE TABLE Changed (id integer);')
        result=self.cli('check',expected=2)
        self.assertIn('schema_sha256',{item['id'] for item in result['pending']})
        self.assertFalse(result['schema_evidence']['pinned'])

    def test_present_but_unpinned_schema_remains_pending(self):
        self.choices.update(database='postgresql',model_source='schema')
        (self.root/'docs/schema.sql').write_text('CREATE TABLE Example (id integer);')
        self.write(details={'schema_path':'docs/schema.sql'});self.cli('check',expected=2)

    def test_fullstack_requires_frontend(self):
        self.choices['project_type'] = 'full-stack';self.write()
        result = self.cli('check', expected=2)
        self.assertIn('frontend', {item['id'] for item in result['pending']})

    def test_conditional_choices_become_stale(self):
        self.choices['saga'] = 'orchestrated';self.write()
        self.cli('check', expected=1)

    def test_distributed_saga_requires_participants(self):
        self.choices.update(transaction_boundary='distributed', saga='orchestrated');self.write()
        result = self.cli('check', expected=2)
        self.assertIn('saga_participants', {item['id'] for item in result['pending']})
        self.write(details={'saga_participants': 'Booking and external payment; compensate reservation on charge failure.'})
        self.cli('check')

    def test_choreography_conflicts_with_sync_only(self):
        self.choices.update(transaction_boundary='distributed', saga='choreographed')
        self.write(details={'saga_participants': 'Service A and B'})
        self.cli('check', expected=1)

    def test_event_transport_and_read_projection_plan_required(self):
        self.choices.update(communication='event-driven', read_write='cqrs-projections');self.write()
        result = self.cli('check', expected=2)
        self.assertTrue({'event_transport', 'read_model_plan'} <= {item['id'] for item in result['pending']})

    def test_supplied_schema_missing_never_falls_back_to_dummy(self):
        self.choices.update(database='postgresql', model_source='schema');self.write()
        result = self.cli('check', expected=2)
        self.assertIn('schema_path', {item['id'] for item in result['pending']})
        self.assertEqual(result['choices']['model_source'], 'schema')
        self.write(details={'schema_path': 'docs/absent.sql'});self.cli('check', expected=2)

    def test_schema_is_hashed_but_never_executed_or_certified(self):
        self.choices.update(database='postgresql', model_source='schema')
        schema = self.root / 'docs/schema.sql'
        body = b'CREATE TABLE Example (id integer primary key); -- untrusted SQL, never execute\n'
        schema.write_bytes(body);self.write(details={'schema_path': 'docs/schema.sql', 'schema_sha256': hashlib.sha256(body).hexdigest()})
        result = self.cli('check')
        self.assertEqual(result['schema_evidence']['sha256'], hashlib.sha256(body).hexdigest())
        self.assertIn('NOT_VERIFIED', result['schema_evidence']['compatibility'])
        self.assertEqual(schema.read_bytes(), body)

    def test_schema_escape_and_symlink_are_refused(self):
        self.choices.update(database='postgresql', model_source='schema')
        self.write(details={'schema_path': '../schema.sql'});self.cli('check', expected=1)
        schema = self.root / 'docs/schema.sql';schema.write_text('safe fixture')
        (self.root / 'docs/link.sql').symlink_to(schema)
        self.write(details={'schema_path': 'docs/link.sql'});self.cli('check', expected=1)

    def test_custom_stack_requires_description(self):
        self.choices['backend'] = 'other';self.write()
        self.cli('check', expected=2)
        self.write(details={'backend_other': 'Rust/Axum; contracts not yet inspected.'});self.cli('check')

    def test_no_validation_and_deferred_tests_are_explicit_omissions(self):
        self.choices.update(validation='none', tests='defer');self.write()
        result = self.cli('check')
        self.assertEqual(result['omissions']['validation'], 'none')
        self.assertEqual(result['omissions']['tests'], 'defer')
        self.assertEqual(result['semantic_design_review'], 'NOT_VERIFIED')

    def test_malformed_answers_rejected(self):
        for value in ([], {'schema_version': True}, {'choices': {'invalid': 'x'}},
                      {'choices': {'backend': 'nonexistent'}}, {'confirmed': ['backend']},
                      {'details': {'schema_path': []}}):
            self.path.write_text(json.dumps(value));self.cli('check', expected=1)

    def test_catalog_cycles_and_invalid_condition_values_rejected(self):
        path = self.root / '.claude/framework/design-options.json'
        original = json.loads(path.read_text())
        modified = json.loads(path.read_text())
        modified['questions'][0]['when'] = {'project_type': ['backend']}
        path.write_text(json.dumps(modified));self.cli('check', expected=1)
        modified = original
        modified['questions'][0]['when'] = {'backend': ['invented-option']}
        path.write_text(json.dumps(modified));self.cli('check', expected=1)

    def test_template_helper_and_installed_helper(self):
        self.write();self.cli('check', script=self.root / '.claude/framework/design.py')
        with tempfile.TemporaryDirectory() as td:
            target = Path(td).resolve()
            install = subprocess.run([sys.executable, str(ROOT / 'scripts/framework.py'), 'install',
                                      '--target', str(target), '--profiles', 'go-echo'], capture_output=True, text=True)
            self.assertEqual(install.returncode, 0, install.stderr)
            answers = target / 'docs/project/design.json';answers.parent.mkdir(parents=True)
            answers.write_bytes(self.path.read_bytes())
            result = subprocess.run([sys.executable, str(target / '.claude/framework/design.py'), 'check',
                                     '--target', str(target)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_project_check_reports_pending_design(self):
        self.write(confirmed={})
        (self.root / 'docs/project/config.json').write_text(json.dumps({'name': 'Fixture', 'description': 'Design test', 'profiles': []}))
        for name in ('brief.md', 'architecture.md', 'principles.md'):
            (self.root / 'docs/project' / name).write_text('Application design evidence. ' * 6)
        for name in ('STATE.md', 'ROADMAP.md'):
            (self.root / name).write_text('Project fixture state')
        result = subprocess.run([sys.executable, str(ROOT / 'scripts/project.py'), 'check', '--target', str(self.root)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(json.loads(result.stdout)['design_choices'], 'AWAITING_ANSWERS')


if __name__ == '__main__':
    unittest.main()
