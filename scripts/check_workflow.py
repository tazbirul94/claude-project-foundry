#!/usr/bin/env python3
"""Exercise all workflow modes via the real CLI in disposable Git fixtures; no model calls."""
import argparse
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile


def check(helper, runtime):
    with tempfile.TemporaryDirectory() as raw:
        root=Path(raw).resolve()
        (root/'.gitignore').write_text('__pycache__/\n')
        (root/'calc.py').write_text('def add(a,b):\n    return a-b\n')
        original='import unittest\nfrom calc import add\nclass Test(unittest.TestCase):\n    def test_zero(self): self.assertEqual(add(0,0),0)\n'
        (root/'test_calc.py').write_text(original)
        config=root/'.claude/framework/gates.json';config.parent.mkdir(parents=True)
        config.write_text(json.dumps({'gates':[{'name':'unit','argv':[sys.executable,'-B','-m','unittest','discover']}]}))
        for args in (['init','-b','main'],['add','.'],['-c','user.name=Fixture','-c','user.email=fixture@example.invalid','-c','commit.gpgsign=false','commit','-m','fixture']):
            subprocess.run(['git',*args],cwd=root,check=True,capture_output=True)
        def run(*args, expected=0):
            result=subprocess.run([sys.executable,str(helper),'--target',str(root),*args],capture_output=True,text=True)
            if result.returncode!=expected:raise AssertionError(result.stdout+result.stderr)
            return json.loads(result.stdout)
        before=set(root.rglob('*'))
        run('plan','--runtime',runtime)
        assert before==set(root.rglob('*')), 'plan wrote files'
        run('setup','--id','baseline','--runtime',runtime,'--apply','--execute')
        before=set(root.rglob('*'))
        assert run('setup','--id','baseline','--runtime',runtime,'--apply','--execute')['status']=='UNCHANGED'
        assert before==set(root.rglob('*')), 'setup duplicated files'
        run('implement','--id','addition','--task','Implement integer addition','--acceptance','add(2,3) returns 5','--runtime',runtime,'--apply')
        run('checkpoint','--id','addition','--stage','select','--summary','Existing Python tests and actual contract selected')
        (root/'test_calc.py').write_text(original+'    def test_add(self): self.assertEqual(add(2,3),5)\n')
        run('checkpoint','--id','addition','--stage','implement','--summary','Added actual addition regression')
        failed=run('verify','--id','addition','--mode','full','--execute',expected=2)
        assert failed['run']['checks'][0]['exit_code']==1
        assert run('resume','--id','addition')['status']=='RESUMABLE'
        (root/'unrelated.txt').write_text('unrelated drift')
        assert run('resume','--id','addition',expected=2)['status']=='STALE'
        (root/'unrelated.txt').unlink()
        (root/'calc.py').write_text('def add(a,b):\n    return a+b\n')
        run('checkpoint','--id','addition','--stage','implement','--summary','Corrected addition; zero behavior preserved')
        fast=run('verify','--id','addition','--mode','fast','--checks','unit','--execute')
        assert 'verify' not in fast['run']['completed_stages']
        run('verify','--id','addition','--mode','full','--execute')
        # Fixture-specific corroboration, not an independent AI review or a general review algorithm.
        diff=subprocess.run(['git','diff','--','calc.py','test_calc.py'],cwd=root,capture_output=True,text=True,check=True).stdout
        assert 'return a+b' in diff and 'test_add' in diff
        run('review','--id','addition','--findings','0','--summary','Fixture diff and two actual passing assertions corroborated')
        result=run('handoff','--id','addition')
        note=Path(result['handoff']).read_text()
        assert result['status']=='VERIFIED_LOCAL' and 'checkpoint' in note and 'returns 5' in note
        assert run('resume','--id','addition')['run']['next_stage']=='complete'
        if sys.platform!='win32':
            resumed=subprocess.run(shlex.split(result['resume_command']),capture_output=True,text=True,check=True)
            assert json.loads(resumed.stdout)['status']=='RESUMABLE'
    return {'runtime_parameter':runtime,'status':'PASS','checks':['read-only plan','idempotent passing setup','real test/code edits',
            'failed verification gate','stale resume refusal','fast then full checks','corroborated fixture review',
            'handoff and executable resume command'],'native_model_invocation':'NOT_RUN'}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--helper',type=Path,default=Path(__file__).with_name('workflow.py'))
    args=p.parse_args()
    print(json.dumps({'results':[check(args.helper.resolve(),runtime) for runtime in ('claude','codex')],
                      'limits':'Live portable CLI fixtures under both runtime parameters, not native model skill execution.'},indent=2))


if __name__=='__main__':main()
