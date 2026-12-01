"""Exercise genuine Git conflicts and linked worktrees in isolated local repositories."""
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile
import unittest
ROOT = Path(__file__).resolve().parents[1]


class CollaborationTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        self.base=Path(temp.name).resolve();self.root=self.base/'repo';self.root.mkdir()
        self.env=dict(os.environ,GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL=os.devnull,
                      GIT_AUTHOR_NAME='Fixture',GIT_AUTHOR_EMAIL='fixture@example.invalid',
                      GIT_COMMITTER_NAME='Fixture',GIT_COMMITTER_EMAIL='fixture@example.invalid',GIT_EDITOR='true')
        self.git('init','-q','-b','primary')
        (self.root/'file.txt').write_text('base\n')
        self.git('add','--','file.txt');self.git('commit','-qm','base')

    def git(self,*args,code=0,cwd=None):
        p=subprocess.run(['git',*args],cwd=cwd or self.root,env=self.env,capture_output=True,text=True)
        self.assertEqual(p.returncode,code,p.stdout+p.stderr);return p

    def cli(self,root=None,code=0,script=None):
        p=subprocess.run([sys.executable,str(script or ROOT/'scripts/collaboration.py'),'--target',str(root or self.root),'status'],env=self.env,capture_output=True,text=True)
        self.assertEqual(p.returncode,code,p.stdout+p.stderr)
        return json.loads(p.stdout) if p.stdout else p.stderr

    def conflict(self,operation='merge',name='file.txt'):
        if name!='file.txt':
            self.git('mv','file.txt',name);self.git('commit','-qm','rename fixture')
        self.git('switch','-qc','other')
        (self.root/name).write_text('other intent\n');self.git('add','--',name);self.git('commit','-qm','other')
        self.git('switch','-q','primary')
        (self.root/name).write_text('primary intent\n');self.git('add','--',name);self.git('commit','-qm','primary')
        self.git(operation,'other',code=1)

    def test_clean_and_dirty_are_distinct(self):
        self.assertTrue(self.cli()['ready_for_new_integration'])
        (self.root/'new.txt').write_text('untracked work')
        data=self.cli();self.assertEqual(data['status'],'LOCAL_CHANGES');self.assertFalse(data['ready_for_new_integration'])

    def test_merge_conflicts_are_readonly_and_paths_are_not_shell_text(self):
        name='space name.txt' if os.name == 'nt' else 'space and\ttab.txt';self.conflict(name=name)
        paths=[self.root/name,self.root/'.git/index',self.root/'.git/HEAD',self.root/'.git/MERGE_HEAD']
        before={str(p):p.read_bytes() for p in paths}
        data=self.cli(code=2)
        self.assertEqual(data['operations'],['merge'])
        self.assertEqual(data['conflicts'][0]['path'],name)
        self.assertEqual([x['stage'] for x in data['conflicts'][0]['stages']],[1,2,3])
        self.assertEqual(before,{str(p):p.read_bytes() for p in paths})

    def test_rebase_operation_is_identified(self):
        self.conflict('rebase');data=self.cli(code=2)
        self.assertEqual(data['operations'],['rebase']);self.assertIsNone(data['branch'])

    def test_cherry_pick_operation_is_identified(self):
        self.conflict('cherry-pick')
        self.assertEqual(self.cli(code=2)['operations'],['cherry-pick'])

    def test_staged_resolution_does_not_finish_merge(self):
        self.conflict();(self.root/'file.txt').write_text('both supported intents\n');self.git('add','--','file.txt')
        data=self.cli(code=2)
        self.assertEqual(data['status'],'OPERATION_IN_PROGRESS');self.assertEqual(data['conflicts'],[])

    def test_modify_delete_has_missing_stage(self):
        self.git('switch','-qc','other');self.git('rm','file.txt');self.git('commit','-qm','remove')
        self.git('switch','-q','primary');(self.root/'file.txt').write_text('changed\n')
        self.git('add','--','file.txt');self.git('commit','-qm','modify');self.git('merge','other',code=1)
        self.assertEqual([x['stage'] for x in self.cli(code=2)['conflicts'][0]['stages']],[1,2])

    def test_linked_worktree_metadata_and_branch_are_correct(self):
        target=self.base/'parallel'
        self.git('worktree','add','-q','-b','parallel',str(target),'HEAD')
        data=self.cli(root=target);self.assertEqual(data['branch'],'parallel');self.assertEqual(data['status'],'CLEAN')

    def test_unborn_repository_and_nonrepo(self):
        target=self.base/'unborn';target.mkdir();self.git('init','-q',str(target))
        self.assertIsNone(self.cli(root=target)['head'])
        other=self.base/'nonrepo';other.mkdir();self.assertIn('ERROR',self.cli(root=other,code=1))

    def test_subdirectory_target_is_refused(self):
        child=self.root/'nested';child.mkdir();self.assertIn('worktree root',self.cli(root=child,code=1))

    def test_installed_helper_detects_conflict_without_writing(self):
        p=subprocess.run([sys.executable,str(ROOT/'scripts/framework.py'),'install','--target',str(self.root)],env=self.env,capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.git('add','--','.');self.git('commit','-qm','install local framework')
        self.conflict()
        before={p.relative_to(self.root).as_posix():p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.cli(code=2,script=self.root/'.claude/framework/collaboration.py')
        after={p.relative_to(self.root).as_posix():p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before,after)


if __name__=='__main__':
    unittest.main()
