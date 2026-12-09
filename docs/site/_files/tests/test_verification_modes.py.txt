"""Meaningful gate selection and nonexecution tests against temporary projects."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest

SPEC = importlib.util.spec_from_file_location('verification_engine', Path(__file__).resolve().parents[1]/'scripts/framework.py')
engine = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(engine)


class VerificationModes(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        config = self.root/'.claude/framework/gates.json'
        config.parent.mkdir(parents=True)
        gates = [{'name':'unit', 'argv':[sys.executable, '-c', "from pathlib import Path; Path('unit-ran').touch()"]},
                 {'name':'integration', 'argv':[sys.executable, '-c', "from pathlib import Path; Path('integration-ran').touch(); raise SystemExit(1)"]}]
        config.write_text(json.dumps({'gates':gates}))

    def run_gates(self, mode='full', checks=None, execute=True):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = engine.gate(SimpleNamespace(target=str(self.root), mode=mode, checks=checks, execute=execute))
        return code, json.loads(out.getvalue())

    def test_fast_runs_only_explicit_checks_and_cannot_qualify_completion(self):
        code, result = self.run_gates('fast', ['unit'])
        self.assertEqual(code, 0)
        self.assertTrue((self.root/'unit-ran').exists())
        self.assertFalse((self.root/'integration-ran').exists())
        self.assertFalse(result['completion_eligible'])
        self.assertEqual(result['omitted_checks'], ['integration'])

    def test_full_runs_all_and_blocks_on_required_failure(self):
        code, result = self.run_gates()
        self.assertEqual(code, 1)
        self.assertTrue((self.root/'unit-ran').exists())
        self.assertTrue((self.root/'integration-ran').exists())
        self.assertFalse(result['completion_eligible'])

    def test_full_pass_requires_actual_execution(self):
        path = self.root/'.claude/framework/gates.json'
        path.write_text(json.dumps({'gates':[{'name':'unit','argv':[sys.executable,'-c','pass']}]}))
        _, preview = self.run_gates(execute=False)
        self.assertFalse(preview['completion_eligible'])
        code, result = self.run_gates()
        self.assertEqual(code, 0)
        self.assertTrue(result['completion_eligible'])

    def test_invalid_selection_never_executes(self):
        for mode, checks in [('full',['unit']), ('fast',None), ('fast',['typo']), ('fast',['unit','unit'])]:
            with self.assertRaises(ValueError):
                self.run_gates(mode, checks)
        self.assertFalse((self.root/'unit-ran').exists())
        self.assertFalse((self.root/'integration-ran').exists())

    def test_fast_preview_does_not_run_commands(self):
        code, result = self.run_gates('fast',['unit'],execute=False)
        self.assertEqual(code, 0)
        self.assertEqual(result['gates'][0]['status'], 'NOT_RUN')
        self.assertFalse((self.root/'unit-ran').exists())

    def test_empty_configuration_cannot_pass(self):
        (self.root/'.claude/framework/gates.json').write_text('{"gates":[]}')
        code, result = self.run_gates()
        self.assertEqual(code, 2)
        self.assertEqual(result['status'], 'NOT_CONFIGURED')
        self.assertFalse(result['completion_eligible'])

    def test_fast_without_configuration_reports_missing_setup(self):
        (self.root/'.claude/framework/gates.json').write_text('{"gates":[]}')
        code, result = self.run_gates('fast',['unit'])
        self.assertEqual(code, 2)
        self.assertEqual(result['status'], 'NOT_CONFIGURED')
        self.assertFalse(result['completion_eligible'])
