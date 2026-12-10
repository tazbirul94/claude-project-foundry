import contextlib, importlib.util, io, json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('framework',ROOT/'scripts/framework.py');fw=importlib.util.module_from_spec(spec);spec.loader.exec_module(fw)
class FrameworkTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name).resolve();self.addCleanup(self.tmp.cleanup)
  fake=tempfile.TemporaryDirectory();self.addCleanup(fake.cleanup)
  bin_dir=Path(fake.name)/'bin';bin_dir.mkdir()
  if os.name=='nt':
   claude=bin_dir/'claude.bat';claude.write_text('@echo 2.1.332 test\n')
  else:
   claude=bin_dir/'claude';claude.write_text('#!/bin/sh\necho "2.1.332 test"\n');claude.chmod(0o755)
  old_path=os.environ.get('PATH','');os.environ['PATH']=str(bin_dir)+os.pathsep+old_path
  self.addCleanup(os.environ.__setitem__,'PATH',old_path)
 def cli(self,*args,code=0):
  p=subprocess.run([sys.executable,str(ROOT/'scripts/framework.py'),*args,'--target',str(self.root)],capture_output=True,text=True)
  self.assertEqual(p.returncode,code,p.stdout+p.stderr);return p
 def install(self,*args):return self.cli('install',*args)
 def snapshot(self):return {p.relative_to(self.root).as_posix():p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
 def test_disabled_integrations(self):
  self.install();self.assertFalse((self.root/'.claude/settings.json').exists());self.assertFalse((self.root/'.mcp.json').exists());self.assertFalse(json.loads((self.root/'.claude/framework/config.json').read_text())['hooks'])
 def copy_template(self):
  shutil.copytree(ROOT/'.claude',self.root/'.claude',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
  shutil.copytree(ROOT/'.agents',self.root/'.agents',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
  shutil.copytree(ROOT/'scripts',self.root/'scripts',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 def test_template_doctor_and_helper(self):
  self.copy_template();self.cli('doctor')
  p=subprocess.run([sys.executable,str(self.root/'.claude/framework/framework.py'),'doctor','--target',str(self.root)],capture_output=True,text=True)
  self.assertEqual(p.returncode,0,p.stderr);self.assertIn('project-template',p.stdout)
 def test_template_doctor_missing_components(self):
  self.copy_template()
  for rel in ('.claude/skills/bugfix/SKILL.md','.claude/skills/qa/SKILL.md','.claude/skills/orchestrate/SKILL.md','.claude/agents/eng-qa.md','.claude/framework/templates/sequential-handoff.json','.claude/skills/work/SKILL.md','.claude/framework/prompts.json','scripts/foundry.py','.claude/skills/implement-change/SKILL.md','.claude/skills/architecture-design/SKILL.md','.claude/agents/eng-planner.md','.claude/framework/config.json','.claude/framework/policy.md'):
   p=self.root/rel;data=p.read_bytes();p.unlink();self.cli('doctor',code=1);p.write_bytes(data)
 def test_template_project_profile_validation(self):
  self.copy_template();p=self.root/'docs/project/config.json';p.parent.mkdir(parents=True);p.write_text('{"profiles":["go-vue"]}');self.cli('doctor')
  p.write_text('{"profiles":"go-vue"}');self.cli('doctor',code=1)
 def test_installer_excludes_template_marker_and_unselected_profiles(self):
  self.install('--profiles','go-vue');self.assertFalse((self.root/'.claude/framework/template.json').exists());self.assertEqual([p.stem for p in (self.root/'.claude/framework/profiles').glob('*.md')],['go-vue'])
 def test_update_removes_owned_renamed_skills(self):
  self.install();manifest=self.root/fw.MANIFEST;data=json.loads(manifest.read_text())
  legacy='.claude/skills/eng-start/SKILL.md';path=self.root/legacy;path.parent.mkdir(parents=True);path.write_bytes(b'old owned kickoff')
  data['version']='0.3.0';data['files'][legacy]={'original':None,'sha256':fw.digest(path.read_bytes())};manifest.write_text(json.dumps(data))
  self.cli('update');self.assertFalse(path.exists());self.assertTrue((self.root/'.claude/skills/project-kickoff/SKILL.md').exists())
 def test_private_instructions_ignored_and_preserved_after_uninstall(self):
  subprocess.run(['git','init','-q',str(self.root)],check=True)
  local=self.root/'CLAUDE.local.md';local.write_text('Personal nonsecret preference.');before=local.read_bytes()
  self.install();p=subprocess.run(['git','check-ignore','CLAUDE.local.md'],cwd=self.root,capture_output=True,text=True);self.assertEqual(p.returncode,0)
  self.cli('uninstall');self.assertEqual(local.read_bytes(),before)
  p=subprocess.run(['git','check-ignore','CLAUDE.local.md'],cwd=self.root,capture_output=True,text=True);self.assertEqual(p.returncode,0)
 def test_dry_run_no_writes(self):
  self.install('--dry-run','--hooks');self.assertEqual(self.snapshot(),{})
 def test_merge_idempotency_rollback(self):
  (self.root/'CLAUDE.md').write_text('User instructions\n');(self.root/'.claude').mkdir();(self.root/'.claude/settings.json').write_text('{"env":{"TEST":"local-only"},"hooks":{"Stop":[]}}')
  (self.root/'.gitignore').write_text('node_modules/\n');before=self.snapshot()
  self.install('--hooks','--profiles','go-vue');after=self.snapshot();self.install();self.assertEqual(after,self.snapshot())
  settings=json.loads((self.root/'.claude/settings.json').read_text());self.assertEqual(settings['env'],{'TEST':'local-only'});self.assertIn('Stop',settings['hooks'])
  self.cli('rollback');self.assertEqual(before,self.snapshot());self.cli('uninstall')
 def test_update_preserves_selections(self):
  self.install('--hooks','--profiles','go-vue');self.cli('update');m=json.loads((self.root/fw.MANIFEST).read_text());self.assertEqual(m['profiles'],['go-vue']);self.assertTrue(m['hooks'])
 def test_remove_selection_and_hooks(self):
  self.install('--hooks','--profiles','go-vue');self.cli('update','--no-hooks','--profiles');self.assertFalse((self.root/'.claude/settings.json').exists());self.assertFalse((self.root/'.claude/framework/profiles/go-vue.md').exists());self.cli('rollback');self.assertEqual(self.snapshot(),{})
 def test_local_configuration_survives(self):
  self.install();p=self.root/'.claude/framework.local.json';p.write_text('{"gates":[]}');self.cli('update');self.cli('uninstall');self.assertEqual(p.read_text(),'{"gates":[]}');self.assertIn('.claude/framework.local.json',(self.root/'.gitignore').read_text())
 def test_private_learning_data_survives_uninstall_and_stays_ignored(self):
  subprocess.run(['git','init','-q',str(self.root)],check=True)
  self.install()
  paths=['docs/project/skill-lab/artifacts/private.txt','docs/project/skill-lab/learning/uses/private.json']
  for rel in paths:
   path=self.root/rel;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b'Private local fixture')
  self.cli('uninstall')
  for rel in paths:self.assertEqual((self.root/rel).read_bytes(),b'Private local fixture')
  result=subprocess.run(['git','check-ignore',*paths],cwd=self.root,capture_output=True,text=True)
  self.assertEqual(result.returncode,0);self.assertEqual(len(result.stdout.splitlines()),2)
 def test_owned_edit_blocks_all_writes(self):
  self.install();p=self.root/'.claude/agents/eng-reviewer.md';p.write_text('user edit');before=self.snapshot();self.cli('update',code=1);self.cli('uninstall',code=1);self.assertEqual(before,self.snapshot())
 def test_collision_preflight(self):
  p=self.root/'.claude/agents/eng-reviewer.md';p.parent.mkdir(parents=True);p.write_text('user');before=self.snapshot();self.cli('install',code=1);self.assertEqual(before,self.snapshot())
 def test_malformed_block(self):
  (self.root/'CLAUDE.md').write_text(fw.START);self.cli('install',code=1);self.assertEqual(len(self.snapshot()),1)
 def test_symlink_refused(self):
  other=self.root/'outside';other.mkdir();(self.root/'.claude').symlink_to(other,target_is_directory=True);self.cli('install',code=1);self.assertEqual(list(other.iterdir()),[])
 def test_global_refused(self):
  with patch.object(fw.Path,'home',return_value=self.root):
   for p in [self.root,self.root/'.claude',self.root/'.claude/projects',self.root/'.config/claude']:
    with self.assertRaises(ValueError):fw.target_path(p)
 def test_backup_ignored_by_git(self):
  subprocess.run(['git','init','-q',str(self.root)],check=True);self.install()
  p=subprocess.run(['git','check-ignore',fw.MANIFEST,'.claude/framework.local.json'],cwd=self.root,capture_output=True,text=True);self.assertEqual(p.returncode,0);self.assertEqual(len(p.stdout.splitlines()),2)
 def test_ordinary_write_failure_restores_files(self):
  a=self.root/'a';a.write_bytes(b'old');original=fw.atomic
  def fail(p,data):
   if p.name=='b':raise OSError('injected')
   original(p,data)
  with patch.object(fw,'atomic',side_effect=fail):
   with self.assertRaises(OSError):fw.apply(self.root,{'a':(b'old',b'new'),'b':(None,b'new')})
  self.assertEqual(a.read_bytes(),b'old');self.assertFalse((self.root/'b').exists())
 def config(self,gates):
  p=self.root/'.claude/framework.local.json';p.parent.mkdir(exist_ok=True);p.write_text(json.dumps({'gates':gates}))
 def test_gate_empty_blocks(self):self.cli('gate','--execute',code=2)
 def test_gate_pass_fail_advisory_timeout_missing(self):
  for argv,blocking,timeout,expected in [([sys.executable,'-c','print("raw diagnostics")'],True,5,0),([sys.executable,'-c','raise SystemExit(4)'],True,5,1),([sys.executable,'-c','raise SystemExit(4)'],False,5,0),([sys.executable,'-c','import time;time.sleep(2)'],True,1,1),(['cef-nonexistent-command'],True,5,1)]:
   self.config([{'name':'check','argv':argv,'timeout':timeout,'blocking':blocking}]);self.cli('gate','--execute',code=expected)
 def test_gate_prevalidation_executes_nothing(self):
  marker=self.root/'executed';self.config([{'name':'first','argv':[sys.executable,'-c',f'open({str(marker)!r},"w").close()']},{'name':'bad','argv':['echo'],'blocking':'false'}]);self.cli('gate','--execute',code=1);self.assertFalse(marker.exists())
 def test_gate_dry_plan(self):
  self.config([{'name':'not-executed','argv':['nonexistent']}]);self.cli('gate')
 def test_strict_gate_schema(self):
  for v in [{'gates':[{'name':'x','argv':['echo'],'timeout':True}]},{'gates':[{'name':'x','argv':['echo'],'timeout':0}]},{'gates':[{'name':'x','argv':[]}]},{'gates':[],'unknown':1}]:
   with self.assertRaises(ValueError):fw.validate_gates(v)
 def test_routes(self):
  from argparse import Namespace
  for intent,risk,small,expected in [('fix','normal',True,'fast'),('feature','normal',False,'standard'),('migration','normal',False,'deep'),('fix','high',True,'deep')]:
   out=io.StringIO()
   with contextlib.redirect_stdout(out):fw.route(Namespace(intent=intent,risk=risk,small=small))
   self.assertEqual(json.loads(out.getvalue())['route'],expected)
 def test_doctor_nested_settings_types(self):
  self.install()
  for value in ({'permissions':[]},{'permissions':{'allow':'Bash'}},{'hooks':[]},{'hooks':{'PreToolUse':[1]}},{'hooks':{'PreToolUse':'invalid'}}):
   (self.root/'.claude/settings.json').write_text(json.dumps(value));p=self.cli('doctor',code=1);self.assertNotIn('Traceback',p.stderr)
 def test_hook_install_refuses_invalid_existing_hook_types(self):
  (self.root/'.claude').mkdir();(self.root/'.claude/settings.json').write_text('{"hooks":{"PreToolUse":{}}}');before=self.snapshot();self.cli('install','--hooks',code=1);self.assertEqual(before,self.snapshot())
 def test_doctor_wrong_json_type(self):
  self.install();(self.root/'.claude/settings.json').write_text('[]');self.cli('doctor',code=1)
 def test_doctor_integrity(self):
  self.install();self.cli('doctor');(self.root/'.claude/agents/eng-planner.md').unlink();self.cli('doctor',code=1)
 def test_hook_paths_and_malformed(self):
  script=ROOT/'.claude/framework/hooks/protect.py'
  for event,code in [({'tool_name':'Read','tool_input':{'file_path':'/project/.env'}},2),({'tool_name':'Write','tool_input':{'file_path':'/project/.env.example'}},0),({'tool_name':'Edit','tool_input':{'file_path':'/home/a/.ssh/key'}},2),({'tool_name':'Read','tool_input':{'file_path':'/project/code.py'}},0),({'tool_name':'Bash','tool_input':{'command':'cat .env'}},0),({'tool_name':'Read','tool_input':{}},2)]:
   p=subprocess.run([sys.executable,str(script)],input=json.dumps(event),text=True,capture_output=True,timeout=2);self.assertEqual(p.returncode,code,p.stderr)
  p=subprocess.run([sys.executable,str(script)],input='not JSON',text=True,capture_output=True,timeout=2);self.assertEqual(p.returncode,2)
if __name__=='__main__':unittest.main()
