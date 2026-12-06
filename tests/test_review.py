"""Actual gate execution and stale-source failures in isolated Git repositories."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
ROOT = Path(__file__).resolve().parents[1]


class ReviewTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        (self.root / '.claude').mkdir()
        (self.root / '.gitignore').write_text('.claude/framework.local.json\n.claude/review-evidence.json\n__pycache__/\n')
        (self.root / 'app.py').write_text('value = 1\n')
        self.gates([{'name':'check','argv':[sys.executable,'-c','assert 1 + 1 == 2']}])

    def cli(self, *args, code=0):
        p = subprocess.run([sys.executable, str(ROOT / 'scripts/review.py'), '--target', str(self.root), *args], capture_output=True, text=True)
        self.assertEqual(p.returncode, code, p.stdout + p.stderr)
        return p.stdout

    def gates(self, gates):
        (self.root / '.claude/framework.local.json').write_text(json.dumps({'gates':gates}))

    def prepare(self):
        self.cli('prepare','--id','slice-1','--apply')
        path = self.root / 'docs/project/reviews/slice-1.json'
        d = json.loads(path.read_text())
        for k in ('scope','acceptance_evidence','security_evidence','claim_evidence','adr_impact','review_evidence'):
            d[k] = 'Synthetic test evidence only; no real semantic reviewer.'
        d['independent_review'] = 'REVIEWED';d['rounds'] = 1
        path.write_text(json.dumps(d));return path

    def test_preview_pending_and_collision(self):
        self.cli('prepare','--id','slice-1')
        self.assertFalse((self.root / 'docs').exists())
        self.cli('prepare','--id','slice-1','--apply')
        self.cli('check','--id','slice-1',code=2)
        self.cli('prepare','--id','slice-1','--apply',code=1)

    def test_execution_source_and_config_binding(self):
        self.prepare();self.cli('run','--execute')
        self.assertIn('STRUCTURE_CHECKED',self.cli('check','--id','slice-1'))
        (self.root / 'app.py').write_text('value = 2\n')
        self.assertIn('stale',self.cli('check','--id','slice-1',code=2))
        (self.root / 'app.py').write_text('value = 1\n')
        self.gates([{'name':'changed','argv':[sys.executable,'-c','pass']}])
        self.cli('check','--id','slice-1',code=2)

    def test_report_exports_without_writing_or_approving(self):
        self.prepare();self.cli('run','--execute')
        before = {str(p.relative_to(self.root)): p.read_bytes()
                  for p in self.root.rglob('*') if p.is_file()}
        output = self.cli('report','--id','slice-1')
        self.assertIn('Status: STRUCTURE_CHECKED', output)
        self.assertIn('Human decision: REQUIRED', output)
        self.assertIn('Synthetic test evidence', output)
        self.assertIn('stdout_sha256', output)
        self.assertEqual(before, {str(p.relative_to(self.root)): p.read_bytes()
                                for p in self.root.rglob('*') if p.is_file()})
        (self.root / 'app.py').write_text('value = 7\n')
        output = self.cli('report','--id','slice-1',code=2)
        self.assertIn('Status: BLOCKED', output)
        self.assertIn('stale', output)

    def test_report_pending_and_missing_receipt_are_blocked(self):
        self.cli('prepare','--id','slice-1','--apply')
        output = self.cli('report','--id','slice-1',code=2)
        self.assertIn('independent review is UNVERIFIED', output)
        self.assertIn('passing current-source gate receipt required', output)

    def test_no_blocking_success_without_real_checks(self):
        for gates in ([],[{'name':'bad','argv':[sys.executable,'-c','raise SystemExit(4)']}],
                      [{'name':'info','argv':[sys.executable,'-c','pass'],'blocking':False}]):
            with self.subTest(gates=gates):
                self.gates(gates);self.cli('run','--execute',code=1)

    def test_invalid_batch_does_not_execute(self):
        self.gates([{'name':'one','argv':[sys.executable,'-c',"open('executed','w').close()"]},{'name':'bad','argv':'invalid'}])
        self.cli('run','--execute',code=1)
        self.assertFalse((self.root / 'executed').exists())

    def test_source_mutation_during_checks_fails(self):
        self.gates([{'name':'mutate','argv':[sys.executable,'-c',"open('app.py','w').write('changed')"]}])
        self.cli('run','--execute',code=1)

    def test_timeout(self):
        self.gates([{'name':'slow','argv':[sys.executable,'-c','import time; time.sleep(3)'],'timeout':1}])
        self.cli('run','--execute',code=1)
        receipt=json.loads((self.root / '.claude/review-evidence.json').read_text())
        self.assertEqual(receipt['gates'][0]['status'],'FAIL')

    def test_review_limits_and_unavailable_reviewer(self):
        path=self.prepare();self.cli('run','--execute');original=json.loads(path.read_text())
        for key,value in (('rounds',3),('independent_review','UNVERIFIED'),('lessons',[{}]*4),('blockers',['open'])):
            d=dict(original);d[key]=value;path.write_text(json.dumps(d))
            self.cli('check','--id','slice-1',code=2)

    def test_unsafe_paths_refused(self):
        self.cli('prepare','--id','../escape','--apply',code=1)
        (self.root / 'link.py').symlink_to(self.root / 'app.py')
        self.cli('run','--execute',code=1)

    def test_hook_packet_is_readonly(self):
        before=set(ROOT.rglob('docs/project/*'))
        p=subprocess.run([sys.executable,str(ROOT / '.claude/framework/hooks/session_start.py')],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(p.stdout)['hookSpecificOutput']['hookEventName'],'SessionStart')
        self.assertEqual(before,set(ROOT.rglob('docs/project/*')))

    def test_runnable_sample_with_installed_native_assets(self):
        subprocess.run([sys.executable,str(ROOT / 'scripts/framework.py'),'install','--target',str(self.root),'--hooks'],check=True,capture_output=True)
        shutil.copyfile(ROOT / 'examples/sample-project/work_items.py',self.root / 'work_items.py')
        shutil.copytree(ROOT / 'examples/sample-project/tests',self.root / 'sample_tests',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        self.gates([{'name':'sample-domain','argv':[sys.executable,'-m','unittest','discover','-s','sample_tests','-v']}])
        self.cli('prepare','--id','sample-slice','--apply')
        self.assertIn('PASS',self.cli('run','--execute'))
        receipt=json.loads((self.root / '.claude/review-evidence.json').read_text())
        self.assertEqual(receipt['gates'][0]['exit_code'],0)
        self.assertIn('independent review is UNVERIFIED',self.cli('check','--id','sample-slice',code=2))

    def test_installed_helper_and_hooks_rollback(self):
        subprocess.run([sys.executable,str(ROOT / 'scripts/framework.py'),'install','--target',str(self.root),'--hooks'],check=True,capture_output=True)
        settings=json.loads((self.root / '.claude/settings.json').read_text())
        self.assertEqual(set(settings['hooks']),{'SessionStart','PreToolUse'})
        p=subprocess.run([sys.executable,str(self.root / '.claude/framework/review.py'),'--target',str(self.root),'run'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        subprocess.run([sys.executable,str(ROOT / 'scripts/framework.py'),'uninstall','--target',str(self.root)],check=True,capture_output=True)
        self.assertFalse((self.root / '.claude/settings.json').exists())
        self.assertTrue((self.root / 'app.py').exists())


if __name__ == '__main__':
    unittest.main()
