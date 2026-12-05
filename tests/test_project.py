import contextlib
import io
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
module_spec = importlib.util.spec_from_file_location('project', ROOT / 'scripts/project.py')
project = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(project)


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        shutil.copytree(ROOT / '.claude', self.root / '.claude',
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        (self.root / 'scripts').mkdir()
        for name in ('framework.py', 'project.py', 'design.py'):
            shutil.copyfile(ROOT / 'scripts' / name, self.root / 'scripts' / name)
        for name in ('STATE.md', 'ROADMAP.md'):
            shutil.copyfile(ROOT / '.claude/framework/templates/project' / (name + '.seed.md'), self.root / name)
        self.spec = {'name': 'Clinic', 'description': 'Booking for a small clinic.',
                     'profiles': ['go-vue'], 'stack': {}}
        self.write_spec()

    def write_spec(self):
        (self.root / 'project-request.json').write_text(json.dumps(self.spec))

    def snapshot(self):
        return {p.relative_to(self.root).as_posix(): p.read_bytes()
                for p in self.root.rglob('*') if p.is_file() and '__pycache__' not in p.parts}

    def cli(self, *args, expected=0, script=None):
        command = [sys.executable, str(script or ROOT / 'scripts/project.py'),
                   *args, '--target', str(self.root)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def test_preview_is_read_only(self):
        before = self.snapshot()
        self.cli('init', '--spec', 'project-request.json')
        self.assertEqual(before, self.snapshot())

    def test_apply_and_repeat_are_idempotent(self):
        self.cli('init', '--spec', 'project-request.json', '--apply')
        before = self.snapshot()
        result = self.cli('init', '--spec', 'project-request.json', '--apply')
        self.assertEqual(json.loads(result.stdout)['paths'], [])
        self.assertEqual(before, self.snapshot())
        self.assertIn('PLANNING', (self.root / 'STATE.md').read_text())
        self.assertFalse((self.root / '.claude/framework.local.json').exists())

    def test_partial_existing_project_stops_before_writes(self):
        path = self.root / 'docs/project/architecture.md'
        path.parent.mkdir(parents=True)
        path.write_text('Our existing architecture must survive.')
        before = self.snapshot()
        self.cli('init', '--spec', 'project-request.json', '--apply', expected=1)
        self.assertEqual(before, self.snapshot())

    def test_user_edited_state_is_preserved(self):
        (self.root / 'STATE.md').write_text('User project work and decisions.')
        before = self.snapshot()
        self.cli('init', '--spec', 'project-request.json', '--apply', expected=1)
        self.assertEqual(before, self.snapshot())

    def test_malformed_spec_and_missing_profile_do_not_write(self):
        invalid = [dict(self.spec, name=''), dict(self.spec, name='bad\nname'),
                   dict(self.spec, unknown='x'), dict(self.spec, profiles=['unknown']),
                   dict(self.spec, profiles=['go-vue', 'go-vue']),
                   dict(self.spec, stack=['go']), dict(self.spec, schema_version=True)]
        for spec in invalid:
            (self.root / 'project-request.json').write_text(json.dumps(spec))
            before = self.snapshot()
            self.cli('init', '--spec', 'project-request.json', '--apply', expected=1)
            self.assertEqual(before, self.snapshot())
        self.write_spec()
        (self.root / '.claude/framework/profiles/go-vue.md').unlink()
        self.cli('init', '--spec', 'project-request.json', '--apply', expected=1)

    def test_spec_escape_and_symlink_refused(self):
        self.cli('init', '--spec', '../project-request.json', '--apply', expected=1)
        (self.root / 'linked-request.json').symlink_to(self.root / 'project-request.json')
        self.cli('init', '--spec', 'linked-request.json', '--apply', expected=1)

    def test_generated_planning_docs_do_not_pass_readiness(self):
        self.cli('init', '--spec', 'project-request.json', '--apply')
        result = self.cli('check', expected=2)
        record = json.loads(result.stdout)
        self.assertEqual(record['status'], 'PLANNING_INCOMPLETE')
        self.assertEqual(record['application_correctness'], 'NOT_VERIFIED')

    def test_document_structure_is_not_semantic_acceptance(self):
        self.cli('init', '--spec', 'project-request.json', '--apply')
        for name in project.DOCUMENTS:
            (self.root / 'docs/project' / name).write_text('Inspected application design details. ' * 4)
        result = self.cli('check')
        self.assertEqual(json.loads(result.stdout)['semantic_architecture_review'], 'NOT_VERIFIED')

    def test_canonical_examples_are_valid(self):
        for name in ('spec.example.json', 'config.example.json'):
            data = json.loads((ROOT / '.claude/framework/templates/project' / name).read_text())
            validated = project.validate_spec(data, self.root)
            self.assertEqual(validated['name'], data['name'])

    def test_output_directory_symlink_refused_without_writes(self):
        with tempfile.TemporaryDirectory() as td:
            outside = Path(td).resolve()
            (self.root / 'docs').mkdir()
            (self.root / 'docs/project').symlink_to(outside, target_is_directory=True)
            before = self.snapshot()
            self.cli('init', '--spec', 'project-request.json', '--apply', expected=1)
            self.assertEqual(before, self.snapshot())
            self.assertEqual(list(outside.iterdir()), [])

    def test_additional_project_metadata_is_preserved(self):
        self.cli('init', '--spec', 'project-request.json', '--apply')
        path = self.root / 'docs/project/config.json'
        data = json.loads(path.read_text());data['architecture_status'] = 'proposed'
        path.write_text(json.dumps(data));before = path.read_bytes()
        for name in project.DOCUMENTS:
            (self.root / 'docs/project' / name).write_text('Inspected application design details. ' * 4)
        self.cli('check')
        self.assertEqual(before, path.read_bytes())

    def test_failure_after_state_replacement_restores_pristine_bytes(self):
        from argparse import Namespace
        before = self.snapshot()
        original = project.engine.atomic
        def fail(path, data):
            if path.name == 'ROADMAP.md':
                raise OSError('injected failure after STATE replacement')
            return original(path, data)
        with patch.object(project.engine, 'atomic', side_effect=fail), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(OSError):
                project.initialize(Namespace(target=str(self.root), spec='project-request.json', apply=True))
        self.assertEqual(before, self.snapshot())

    def test_write_failure_restores_state_and_created_files(self):
        from argparse import Namespace
        before = self.snapshot()
        original = project.engine.atomic
        def fail(path, data):
            if path.name == 'principles.md':
                raise OSError('injected write failure')
            return original(path, data)
        with patch.object(project.engine, 'atomic', side_effect=fail), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(OSError):
                project.initialize(Namespace(target=str(self.root), spec='project-request.json', apply=True))
        self.assertEqual(before, self.snapshot())

    def test_clone_helper_and_optional_installer(self):
        self.cli('init', '--spec', 'project-request.json', script=self.root / '.claude/framework/project.py')
        with tempfile.TemporaryDirectory() as td:
            target = Path(td).resolve()
            installed = subprocess.run([sys.executable, str(ROOT / 'scripts/framework.py'),
                                       'install', '--target', str(target), '--profiles', 'go-vue'],
                                      capture_output=True, text=True)
            self.assertEqual(installed.returncode, 0, installed.stderr)
            shutil.copyfile(self.root / 'project-request.json', target / 'project-request.json')
            result = subprocess.run([sys.executable, str(target / '.claude/framework/project.py'),
                                     'init', '--spec', 'project-request.json', '--apply', '--target', str(target)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((target / 'docs/project/config.json').exists())


if __name__ == '__main__':
    unittest.main()
