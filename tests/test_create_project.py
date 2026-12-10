"""Exercise clean boilerplate export, privacy boundaries and standalone onboarding."""
from pathlib import Path
import contextlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('create_project',ROOT/'scripts/create_project.py')
factory=importlib.util.module_from_spec(spec);spec.loader.exec_module(factory)


class BoilerplateTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        self.root=Path(temp.name).resolve()

    def cli(self,*args,code=0):
        p=subprocess.run([sys.executable,str(ROOT/'scripts/create_project.py'),'--target',str(self.root),'--name','Booking API',*args],capture_output=True,text=True)
        self.assertEqual(p.returncode,code,p.stdout+p.stderr)
        return p

    def test_preview_writes_nothing(self):
        p=self.cli();self.assertEqual(list(self.root.iterdir()),[])
        self.assertEqual(json.loads(p.stdout)['mode'],'preview')

    def test_clean_export_has_application_state_not_framework_history(self):
        self.cli('--apply')
        self.assertTrue((self.root/'.claude/skills/n8n-workflow-integration/SKILL.md').is_file())
        self.assertTrue((self.root/'.claude/skills/session-handover/SKILL.md').is_file())
        self.assertTrue((self.root/'.claude/skills/session-handover/references/workflow.md').is_file())
        self.assertTrue((self.root/'docs/site/index.html').is_file())
        self.assertTrue((self.root/'.claude/framework/skill_lab.py').is_file())
        self.assertTrue((self.root/'.claude/framework/dashboard-assets/dashboard.js').is_file())
        self.assertTrue((self.root/'.claude/framework/dashboard-assets/assets/learning.svg').is_file())
        self.assertEqual((self.root/'.claude/framework/LICENSE.md').read_bytes(),(ROOT/'LICENSE.md').read_bytes())
        self.assertTrue((self.root/'.claude/framework/workspace.py').is_file())
        catalog=json.loads((ROOT/'docs/reference/catalog.json').read_text())
        self.assertEqual({p.stem for p in (self.root/'.claude/agents').glob('*.md')}, {row['name'] for row in catalog['agents']})
        self.assertTrue((self.root/'.claude/framework/templates/sequential-handoff.json').is_file())
        self.assertTrue((self.root/'.claude/framework/learning.py').is_file())
        learning_run=subprocess.run([sys.executable,str(self.root/'.claude/framework/learning.py'),'queue'],cwd=self.root,capture_output=True,text=True)
        self.assertEqual(learning_run.returncode,0,learning_run.stderr)
        self.assertEqual(json.loads(learning_run.stdout)['pending'],[])
        self.assertTrue((self.root/'docs/engineering/automation.md').is_file())
        self.assertFalse((self.root/'.claude/framework/automation.json').exists())
        self.assertFalse((self.root/'docs/project/skill-lab').exists())
        self.assertFalse((self.root/'docs/skill-dashboard').exists())
        self.assertEqual((self.root/'STATE.md').read_bytes(),(self.root/'.claude/framework/templates/project/STATE.md.seed.md').read_bytes())
        self.assertIn('# Booking API',(self.root/'README.md').read_text())
        self.assertNotIn('docs/framework/',(self.root/'STATE.md').read_text()+(self.root/'ROADMAP.md').read_text())
        self.assertNotIn('Source-template SessionStart',(self.root/'CHANGELOG.md').read_text())
        for name in ['scripts','tests','reports','instructions','evaluation','.git','.github','docs/framework','.claude/settings.local.json','.claude/framework.local.json','.claude/framework-manifest.json','CLAUDE.local.md']:
            self.assertFalse((self.root/name).exists(),name)
        self.assertEqual(json.loads((self.root/'.claude/framework/config.json').read_text())['profiles'],[])

    def test_long_name_does_not_expand_startup_context(self):
        self.cli('--name','界'*120,'--apply')
        self.assertLessEqual(len((self.root/'CLAUDE.md').read_bytes()),1800)

    def test_existing_content_and_second_run_refused(self):
        (self.root/'user.txt').write_text('keep')
        self.cli('--apply',code=1);self.assertEqual((self.root/'user.txt').read_text(),'keep')
        (self.root/'user.txt').unlink();self.cli('--apply')
        before={p.relative_to(self.root).as_posix():p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.cli('--apply',code=1)
        self.assertEqual(before,{p.relative_to(self.root).as_posix():p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_profiles_are_available_guidance_not_project_choices(self):
        self.cli('--profiles','go-echo','messaging','--no-hooks','--apply')
        self.assertEqual(sorted(p.stem for p in (self.root/'.claude/framework/profiles').glob('*.md')),['go-echo','messaging'])
        self.assertFalse((self.root/'.claude/settings.json').exists())
        self.assertFalse(json.loads((self.root/'.claude/framework/config.json').read_text())['hooks'])
        self.assertFalse((self.root/'docs/project/config.json').exists())

    def test_provenance_matches_bytes(self):
        import hashlib
        self.cli('--apply')
        record=json.loads((self.root/'docs/engineering/PROVENANCE.json').read_text())
        for relative,digest in record['files_sha256'].items():
            self.assertEqual(hashlib.sha256((self.root/relative).read_bytes()).hexdigest(),digest)
        self.assertEqual(record['framework_version'],factory.engine.VERSION)

    def test_standalone_doctor_and_project_initializer(self):
        self.cli('--apply')
        spec=importlib.util.spec_from_file_location('boilerplate_engine',self.root/'.claude/framework/framework.py')
        engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
        with patch.object(engine.shutil,'which',return_value=None),contextlib.redirect_stdout(io.StringIO()) as out:
            result=engine.doctor(type('Args',(),{'target':str(self.root)})())
        data=json.loads(out.getvalue()[out.getvalue().index('{'):]);self.assertEqual(result,True)
        self.assertEqual(data['mode'],'project-boilerplate');self.assertEqual(data['issues'],['claude unavailable'])
        doc_check=subprocess.run([sys.executable,str(self.root/'.claude/framework/docs.py'),'--root',str(self.root),'--check'],capture_output=True,text=True)
        self.assertEqual(doc_check.returncode,0,doc_check.stdout+doc_check.stderr)
        lab_run=subprocess.run([sys.executable,str(self.root/'.claude/framework/skill_lab.py'),'--root',str(self.root),'scan','--apply'],capture_output=True,text=True)
        self.assertEqual(lab_run.returncode,0,lab_run.stdout+lab_run.stderr)
        lab_data=json.loads(lab_run.stdout);self.assertEqual({row['name'] for row in lab_data['skills']}, {p.parent.name for p in (ROOT/'.claude/skills').glob('*/SKILL.md')})
        self.assertTrue(all(r['behavior'] is None for r in lab_data['skills']))
        self.assertTrue((self.root/'docs/skill-dashboard/index.html').is_file())
        workspace_run=subprocess.run([sys.executable,str(self.root/'.claude/framework/workspace.py'),'--root',str(self.root),'configure','--mode','new','--preset','team','--apply'],capture_output=True,text=True)
        self.assertEqual(workspace_run.returncode,0,workspace_run.stdout+workspace_run.stderr)
        status_run=subprocess.run([sys.executable,str(self.root/'.claude/framework/workspace.py'),'--root',str(self.root),'status'],capture_output=True,text=True)
        self.assertEqual(status_run.returncode,0,status_run.stdout+status_run.stderr)
        self.assertEqual(json.loads(status_run.stdout)['configuration']['preset'],'team')
        request=self.root/'docs/project-request.json'
        request.write_text(json.dumps({'schema_version':1,'name':'Booking API','description':'Team booking workflow','profiles':['go-echo'],'stack':{}}))
        p=subprocess.run([sys.executable,str(self.root/'.claude/framework/project.py'),'init','--spec','docs/project-request.json','--target',str(self.root),'--apply'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
        self.assertTrue((self.root/'docs/project/config.json').exists())
        self.assertIn('foundry:pending',(self.root/'docs/project/architecture.md').read_text())

    def test_untracked_private_source_is_not_exported(self):
        # Use a disposable source copy so the test never adds private data to the real checkout.
        source=self.root/'source';source.mkdir();target=self.root/'target';target.mkdir()
        for relative in ['.claude','scripts','templates','docs/reference']:
            shutil.copytree(ROOT/relative,source/relative,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        for name in ('automation.json','gates.json','setup-manifest.json'):
            (source/'.claude/framework'/name).write_text('{"private_source_choice":true}')
        for name in ['.gitignore','.gitattributes','LICENSE.md']:shutil.copyfile(ROOT/name,source/name)
        env=dict(os.environ,GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL=os.devnull)
        subprocess.run(['git','init','-q',str(source)],check=True,env=env)
        subprocess.run(['git','-C',str(source),'add','--','.'],check=True,env=env)
        subprocess.run(['git','-C',str(source),'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','-c','commit.gpgsign=false','-c','core.hooksPath='+os.devnull,'commit','-qm','fixture'],check=True,capture_output=True,env=env)
        private=source/'.claude/framework/private-notes.txt';private.write_text('must not export')
        # The fixture module still reads this task's reviewed engine code, with only source roots redirected.
        with patch.object(factory,'SOURCE',source),patch.object(factory.engine,'SOURCE',source):
            files=factory.build('Example',[],False)
        self.assertNotIn('.claude/framework/private-notes.txt',files)
        for name in ('automation.json','gates.json','setup-manifest.json'):
            self.assertNotIn('.claude/framework/'+name,files)

    def test_symlink_and_invalid_name_refused(self):
        link=self.root/'link';link.symlink_to(self.root,target_is_directory=True)
        p=subprocess.run([sys.executable,str(ROOT/'scripts/create_project.py'),'--target',str(link),'--name','Example','--apply'],capture_output=True,text=True)
        self.assertEqual(p.returncode,1);self.assertIn('symlink',p.stderr)
        p=subprocess.run([sys.executable,str(ROOT/'scripts/create_project.py'),'--target',str(self.root),'--name','bad\nname','--apply'],capture_output=True,text=True)
        self.assertEqual(p.returncode,1)

    def test_write_failure_rolls_back_created_files(self):
        files={'a.txt':b'first','nested/b.txt':b'second'}
        original=factory.engine.atomic
        def fail_second(path,data):
            if path.name=='b.txt':raise OSError('fixture write failure')
            return original(path,data)
        with patch.object(factory.engine,'atomic',side_effect=fail_second),self.assertRaises(OSError):
            factory.engine.apply(self.root,{k:(None,v) for k,v in files.items()})
        self.assertEqual([p for p in self.root.rglob('*') if p.is_file()],[])


if __name__=='__main__':unittest.main()
