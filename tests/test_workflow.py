"""End-to-end helper tests in disposable real-Git Python project fixtures."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest

SPEC=importlib.util.spec_from_file_location('workflow',Path(__file__).resolve().parents[1]/'scripts/workflow.py')
w=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(w)


class Workflow(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name).resolve()
        (self.root/'.gitignore').write_text('__pycache__/\n.env\n')
        (self.root/'calc.py').write_text('def add(a,b):\n    return a-b\n')
        (self.root/'test_calc.py').write_text('import unittest\nfrom calc import add\nclass Test(unittest.TestCase):\n    def test_add(self): self.assertEqual(add(2,3),5)\n')
        config=self.root/'.claude/framework/gates.json';config.parent.mkdir(parents=True)
        config.write_text(json.dumps({'gates':[{'name':'unit','argv':[sys.executable,'-B','-m','unittest','discover']}]}))
        for args in (['init','-b','main'],['add','.'],['-c','user.name=Fixture','-c','user.email=fixture@example.invalid','-c','commit.gpgsign=false','commit','-m','fixture']):
            subprocess.run(['git',*args],cwd=self.root,check=True,capture_output=True)

    def start(self, mode='implement', execute=False, apply=True):
        args=SimpleNamespace(command=mode,id='fixture',task='Add integers correctly',acceptance=['add(2,3) returns 5'],runtime='codex',execute=execute,apply=apply)
        return w.start(self.root,args)

    def prepared(self):
        self.start();w.checkpoint(self.root,'fixture','select','Existing Python unit checks selected',['unit-testing'])
        w.checkpoint(self.root,'fixture','implement','Current slice inspected before regression',['unit-testing'])

    def fix(self):
        (self.root/'calc.py').write_text('def add(a,b):\n    return a+b\n')
        w.checkpoint(self.root,'fixture','implement','Implemented addition regression fix',[])

    def test_plan_is_read_only_and_missing_inputs_visible(self):
        before=set(self.root.rglob('*'))
        plan=w.inspect(self.root)
        self.assertIn('task',plan['needs_input'])
        self.assertEqual(before,set(self.root.rglob('*')))
        self.assertFalse((self.root/'.git/foundry-workflow').exists())

    def test_setup_idempotent_and_failed_baseline_visible(self):
        result,code=self.start('setup',execute=True)
        self.assertEqual(code,2)
        self.assertEqual(result['run']['checks'][0]['status'],'FAIL')
        files=set(self.root.rglob('*'))
        result,code=self.start('setup',execute=True)
        self.assertEqual(result['status'],'UNCHANGED')
        self.assertEqual(code,2)
        self.assertEqual(files,set(self.root.rglob('*')))
        self.assertNotIn('verify',result['run']['completed_stages'])

    def test_implementation_failed_gate_fix_review_handoff_resume(self):
        self.prepared()
        result,code=w.verify(self.root,'fixture','full',None,True)
        self.assertEqual(code,2)
        self.assertEqual(result['run']['checks'][0]['exit_code'],1)
        self.fix()
        fast,code=w.verify(self.root,'fixture','fast',['unit'],True)
        self.assertEqual(code,0);self.assertNotIn('verify',fast['run']['completed_stages'])
        full,code=w.verify(self.root,'fixture','full',None,True)
        self.assertEqual(code,0)
        w.review(self.root,'fixture',0,'Actual diff and passing regression inspected')
        result,code=w.handoff(self.root,'fixture')
        self.assertEqual(code,0);self.assertEqual(result['status'],'VERIFIED_LOCAL')
        self.assertIn('resume',Path(result['handoff']).read_text())
        self.assertIn('checkpoint',Path(result['handoff']).read_text())
        self.assertIn('main',Path(result['handoff']).read_text())
        self.assertEqual(w.resume(self.root,'fixture')[0]['status'],'RESUMABLE')
        self.assertEqual(w.handoff(self.root,'fixture')[1],0)

    def test_resume_rejects_source_branch_and_config_changes(self):
        self.prepared()
        (self.root/'calc.py').write_text('changed')
        self.assertEqual(w.resume(self.root,'fixture')[0]['status'],'STALE')
        (self.root/'calc.py').write_text('def add(a,b):\n    return a-b\n')
        subprocess.run(['git','switch','-c','other'],cwd=self.root,check=True,capture_output=True)
        self.assertEqual(w.resume(self.root,'fixture')[0]['status'],'STALE')

    def test_two_repair_rounds_cannot_be_reset_by_checkpoint(self):
        self.prepared();self.fix()
        for expected in (1,2):
            w.verify(self.root,'fixture','full',None,True)
            result,_=w.review(self.root,'fixture',1,'Confirmed supported finding remains')
            self.assertEqual(result['run']['repair_rounds'],expected-1)
            w.checkpoint(self.root,'fixture','implement','A scoped repair was inspected',[])
        w.verify(self.root,'fixture','full',None,True)
        result,_=w.review(self.root,'fixture',1,'Still unresolved after two repairs')
        self.assertEqual(result['run']['next_stage'],'blocked')
        with self.assertRaises(ValueError):w.checkpoint(self.root,'fixture','implement','try again',[])
        self.assertEqual(w.handoff(self.root,'fixture')[0]['status'],'INCOMPLETE')

    def test_checkpoint_invalidates_old_verification_and_review(self):
        self.prepared();self.fix();w.verify(self.root,'fixture','full',None,True)
        (self.root/'calc.py').write_text('def add(a,b):\n    return 99\n')
        w.checkpoint(self.root,'fixture','select','Reconsidered slice',[])
        data=w.load(w.state_dir(self.root,'fixture'))
        self.assertNotIn('verify',data['completed_stages'])
        with self.assertRaises(ValueError):w.review(self.root,'fixture',0,'Not valid evidence')

    def test_no_raw_diagnostics_or_secret_values_persisted(self):
        self.prepared()
        config=self.root/'.claude/framework/gates.json'
        config.write_text(json.dumps({'gates':[{'name':'unit','argv':[sys.executable,'-c',"print('sensitive-fixture-output');raise SystemExit(1)"]}]}))
        w.checkpoint(self.root,'fixture','implement','Scoped setup captured',[])
        result,_=w.verify(self.root,'fixture','full',None,True)
        state=(w.state_dir(self.root,'fixture')/'state.json').read_text()
        self.assertNotIn('sensitive-fixture-output',state)
        self.assertIn('output_sha256',state)
        with self.assertRaises(ValueError):w.safe_text('token=do-not-record')

    def test_full_verification_detects_check_writes(self):
        self.prepared()
        config=self.root/'.claude/framework/gates.json'
        config.write_text(json.dumps({'gates':[{'name':'mutator','argv':[sys.executable,'-c',"from pathlib import Path;Path('calc.py').write_text('changed')"]}]}))
        w.checkpoint(self.root,'fixture','implement','Command inspected for fixture',[])
        result,code=w.verify(self.root,'fixture','full',None,True)
        self.assertEqual(code,2)
        self.assertIn('source/config changed during verification',result['run']['blockers'])
        self.assertEqual(w.resume(self.root,'fixture')[0]['status'],'STALE')

    def test_passing_setup_is_idempotent(self):
        (self.root/'calc.py').write_text('def add(a,b):\n    return a+b\n')
        result,code=self.start('setup',execute=True)
        self.assertEqual(code,0)
        before=set(self.root.rglob('*'))
        result,code=self.start('setup',execute=True)
        self.assertEqual(code,0)
        self.assertEqual(result['status'],'UNCHANGED')
        self.assertEqual(before,set(self.root.rglob('*')))

    def test_failed_checks_also_consume_the_two_repair_rounds(self):
        self.prepared()
        for _ in range(2):
            w.verify(self.root,'fixture','full',None,True)
            w.checkpoint(self.root,'fixture','implement','A repair attempt was inspected',[])
        result,code=w.verify(self.root,'fixture','full',None,True)
        self.assertEqual(code,2)
        self.assertEqual(result['run']['next_stage'],'blocked')
        with self.assertRaises(ValueError):w.checkpoint(self.root,'fixture','implement','try again',[])
        with self.assertRaises(ValueError):w.verify(self.root,'fixture','full',None,True)

    def test_managed_install_preserves_agents_bytes_and_ships_both_entries(self):
        import contextlib,io
        original=b'# Existing team instructions\r\nKeep this convention.\r\n'
        (self.root/'AGENTS.md').write_bytes(original)
        args=SimpleNamespace(target=str(self.root),profiles=None,hooks=False,dry_run=False)
        with contextlib.redirect_stdout(io.StringIO()):w.engine.install(args)
        self.assertTrue((self.root/'AGENTS.md').read_bytes().startswith(original))
        for runtime in ('.agents','.claude'):
            self.assertTrue((self.root/runtime/'skills/autonomous-project/SKILL.md').exists())
        command=[sys.executable,str(self.root/'.claude/framework/workflow.py'),'--target',str(self.root),'plan']
        result=subprocess.run(command,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'],'PLAN')
        with contextlib.redirect_stdout(io.StringIO()):w.engine.install(args)
        self.assertEqual((self.root/'AGENTS.md').read_text().count('<!-- cef:start -->'),1)
        with contextlib.redirect_stdout(io.StringIO()):w.engine.uninstall(args)
        self.assertEqual((self.root/'AGENTS.md').read_bytes(),original)

    def test_modified_managed_agents_refuses_update(self):
        import contextlib,io
        args=SimpleNamespace(target=str(self.root),profiles=None,hooks=False,dry_run=False)
        with contextlib.redirect_stdout(io.StringIO()):w.engine.install(args)
        agents=self.root/'AGENTS.md';agents.write_text(agents.read_text()+'\nLocal edit\n')
        with contextlib.redirect_stdout(io.StringIO()),self.assertRaises(ValueError):w.engine.install(args)
        self.assertTrue(agents.read_text().endswith('Local edit\n'))

    def test_run_storage_is_separate_per_linked_worktree(self):
        with tempfile.TemporaryDirectory() as raw:
            linked=Path(raw).resolve()/'linked'
            subprocess.run(['git','worktree','add','-b','linked-task',str(linked)],cwd=self.root,check=True,capture_output=True)
            self.start()
            args=SimpleNamespace(command='implement',id='fixture',task='Different linked task',acceptance=['Linked branch preserved'],runtime='claude',execute=False,apply=True)
            w.start(linked,args)
            first=w.state_dir(self.root,'fixture');second=w.state_dir(linked,'fixture')
            self.assertNotEqual(first,second)
            self.assertEqual(w.load(first)['task'],'Add integers correctly')
            self.assertEqual(w.load(second)['task'],'Different linked task')

    def test_plan_rejects_secret_bearing_text_before_output(self):
        with self.assertRaises(ValueError):w.inspect(self.root,'token=do-not-log',['normal criterion'])
        self.assertFalse((self.root/'.git/foundry-workflow').exists())
