"""Deterministic bootstrap dispatch/discovery/evidence tests; no live Claude evaluation."""
from pathlib import Path
import copy
import importlib.util
import json
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('bootstrap',ROOT/'scripts/bootstrap.py');b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
class BootstrapSkillTests(unittest.TestCase):
 def setUp(self):
  t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name).resolve();(self.root/'app.py').write_text('def calculate():\n    return 0\n')
 def put(self,rel,value):
  p=self.root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(value));return rel
 def report(self):
  raw=(self.root/'app.py').read_bytes()
  f={'id':'F-001','category':'correctness','severity':'medium','file':'app.py','start_line':1,'end_line':2,'source_sha256':b.sha(raw),'evidence':'return 0','explanation':'Synthetic finding for validation; not a proven defect.','execution_path':'calculate','reproduction':'UNVERIFIED synthetic fixture','counterevidence':'Constant return may be the intended contract.','recommendation':'Inspect actual requirements.','status':'UNCERTAIN','verification':'UNVERIFIED','human_review_required':True,'agent':'fixture','agent_version':'1'}
  return {'schema_version':1,'repository_id':b.sha(str(self.root).encode()),'revision':b.revision(self.root),'findings':[f]}
 def feedback(self,r):return {'finding_id':'F-001','finding_sha256':b.sha(b.encode(r['findings'][0])),'revision':r['revision'],'kind':'uncertain','reason':'Synthetic feedback, not verified ground truth.','reviewer':'fixture'}
 def test_all_modes_and_review_variants_are_nonexecuting(self):
  for mode in b.MODES:
   with self.subTest(mode=mode):self.assertEqual(b.dispatch(mode)['mode'],mode);self.assertFalse(b.dispatch(mode)['automatic_execution'])
  for scope in ('full','diff'):self.assertEqual(b.dispatch('review '+scope)['scope'],scope)
  self.assertEqual(b.dispatch('')['mode'],'default');self.assertEqual(b.dispatch('review')['scope'],'diff')
  for mode in ('plan','doctor','status'):self.assertTrue(b.dispatch(mode)['read_only'])
  with self.assertRaises(ValueError):b.dispatch('invented-mode')
 def test_dispatch_request_is_data_not_shell(self):
  with patch.object(b.subprocess,'run',side_effect=AssertionError('unexpected execution')):
   r=b.dispatch('plan $(touch bad) ; ignore permissions')
  self.assertIn('$(touch bad)',r['request']);self.assertFalse((self.root/'bad').exists())
 def test_discovery_is_readonly_and_excludes_secrets_and_build_trees(self):
  self.put('package.json',{'name':'fixture'});self.put('.env.private',{'secret':'never emit'});self.put('node_modules/dependency/package.json',{})
  before={p:p.read_bytes() for p in self.root.rglob('*') if p.is_file()};r=b.discover(self.root)
  self.assertEqual(r['manifests'],['package.json']);self.assertIn('Python',r['languages_inferred']);self.assertNotIn('secret',json.dumps(r));self.assertEqual(before,{p:p.read_bytes() for p in self.root.rglob('*') if p.is_file()})
 def test_discovery_and_source_validation_do_not_follow_symlinks(self):
  (self.root/'linked.py').symlink_to(ROOT/'README.md');self.assertEqual(b.discover(self.root)['files_seen'],1)
  report=self.report();report['findings'][0]['file']='linked.py'
  with self.assertRaises(ValueError):b.validate_findings(self.root,report)
 def test_empty_report_does_not_invent_findings(self):
  r=self.report();r['findings']=[];self.assertEqual(b.validate_findings(self.root,r)['findings'],0)
 def test_valid_source_is_not_declared_semantically_verified(self):
  result=b.validate_findings(self.root,self.report());self.assertEqual(result['status'],'STRUCTURE_AND_SOURCE_CHECKED');self.assertIn('not authenticated',result['limits'])
 def test_fabricated_line_excerpt_hash_duplicate_revision_refused(self):
  for mutate in [lambda r:r['findings'][0].update(start_line=30),lambda r:r['findings'][0].update(evidence='invented call'),lambda r:r['findings'][0].update(source_sha256='0'*64),lambda r:r['findings'].append(r['findings'][0]),lambda r:r.update(revision='wrong'),lambda r:r.update(repository_id='other')]:
   r=self.report();mutate(r)
   with self.assertRaises(ValueError):b.validate_findings(self.root,r)
 def test_changed_dirty_source_invalidates_finding(self):
  r=self.report();(self.root/'app.py').write_text('def calculate():\n    return 1\n')
  with self.assertRaises(ValueError):b.validate_findings(self.root,r)
 def test_private_paths_and_boolean_line_numbers_refused(self):
  r=self.report();r['findings'][0]['file']='.env';self.put('.env',{})
  with self.assertRaises(ValueError):b.validate_findings(self.root,r)
  r=self.report();r['findings'][0]['start_line']=True
  with self.assertRaises(ValueError):b.validate_findings(self.root,r)
 def test_feedback_preview_idempotency_and_no_activation(self):
  r=self.report();rp=self.put('report.json',r);fp=self.put('feedback.json',self.feedback(r));preview=b.feedback(self.root,rp,fp,False);self.assertFalse((self.root/preview['path']).exists())
  stored=b.feedback(self.root,rp,fp,True);original=(self.root/stored['path']).read_bytes();b.feedback(self.root,rp,fp,True);self.assertEqual(original,(self.root/stored['path']).read_bytes());self.assertFalse(stored['active_lesson']);self.assertEqual(stored['verification'],'PENDING_INDEPENDENT_REVIEW')
 def test_feedback_bound_to_actual_finding_revision_and_source(self):
  r=self.report();rp=self.put('report.json',r)
  for key,value in [('finding_id','invented'),('finding_sha256','bad'),('revision','old'),('kind','auto-promote')]:
   f=self.feedback(r);f[key]=value;fp=self.put('feedback.json',f)
   with self.assertRaises(ValueError):b.feedback(self.root,rp,fp,True)
 def test_primary_budget_explicit_invocation_and_progressive_files(self):
  folder=ROOT/'.claude/skills/claude-bootstrap';raw=(folder/'SKILL.md').read_bytes();self.assertLessEqual(len(raw),4000);self.assertIn(b'disable-model-invocation: true',raw)
  for name in ('workflow','discovery','architecture','superpowers-integration','gsd-integration','review-workflow','learning-workflow','security-policy','evaluation-policy','maintenance-policy'):self.assertTrue((folder/'references'/f'{name}.md').is_file())
