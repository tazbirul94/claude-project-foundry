"""Local skill scoring and evidence lifecycle; synthetic fixtures do not establish Claude quality."""
from pathlib import Path
import copy
import importlib.util
import json
import shutil
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('skill_lab',ROOT/'scripts/skill_lab.py');lab=importlib.util.module_from_spec(spec);spec.loader.exec_module(lab)

class SkillLabTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup);self.root=Path(temp.name).resolve();self.name='unit-testing'
        shutil.copytree(ROOT/'.claude',self.root/'.claude',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        self.rel='.claude/skills/unit-testing/SKILL.md';self.original=(self.root/self.rel).read_bytes()
    def put(self,rel,value):
        p=self.root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(value if isinstance(value,bytes) else lab.encode(value));return rel
    def suite(self):
        obj=lab.seed(self.root,self.name)
        self.put('.claude/skills/unit-testing/evals/evals.json',obj)
    def proposed(self,suffix='Handle invalid behavior with inspected contracts.'):
        rel=self.put(lab.BASE+'/artifacts/candidate.md',self.original+b'\n'+suffix.encode()+b'\n')
        return lab.propose(self.root,self.name,rel,'Fix a concrete regression')
    def record(self,digest=None,passes=None,kind='observed'):
        sd,expected=lab.suite(self.root,self.name)
        artifact=self.put(lab.BASE+'/artifacts/output.txt',b'Synthetic local test artifact, not a model run.')
        assertions=list(expected);passes=passes if passes is not None else [False]+[True]*(len(assertions)-1)
        return {'schema_version':1,'kind':kind,'skill':self.name,'skill_sha256':digest or lab.inspect(self.root,self.name)['skill_sha256'],'suite_sha256':sd,'model':'synthetic-test-model','settings_sha256':'a'*64,'cache_condition':'cold','evaluator':'synthetic-test-fixture','tokens':None,'latency_seconds':None,'cases':[{'case_id':cid,'repetition':1,'assertion':a,'passed':passed,'evidence':artifact,'evidence_sha256':lab.sha((self.root/artifact).read_bytes())} for (cid,a),passed in zip(assertions,passes)]}
    def imported(self,record):
        rel=self.put(lab.BASE+'/artifacts/record.json',record);return lab.import_eval(self.root,rel)['id']
    def pair(self):
        self.suite();p=self.proposed();a=self.imported(self.record());b=self.imported(self.record(p['candidate_sha256'],[True]*4));return p,a,b
    def test_inventory_means_structure_not_behavior(self):
        row=lab.inspect(self.root,self.name);self.assertEqual(row['structural_score'],80);self.assertIsNone(row['behavior']);self.assertFalse(row['checks'][-1]['passed'])
    def test_fingerprint_covers_procedure_resources(self):
        before=lab.inspect(self.root,self.name)['skill_sha256'];p=self.root/'.claude/skills/unit-testing/references/workflow.md';p.write_text(p.read_text()+'\nChanged\n');self.assertNotEqual(before,lab.inspect(self.root,self.name)['skill_sha256'])
    def test_seed_does_not_overwrite_existing_suite(self):
        self.suite();rel='.claude/skills/unit-testing/evals/evals.json'
        with self.assertRaises(ValueError):lab.write(self.root,{rel:b'{}'})
    def test_partial_duplicate_unknown_nonboolean_rejected(self):
        self.suite();record=self.record()
        for mutate in [lambda r:r['cases'].pop(),lambda r:r['cases'].append(r['cases'][0]),lambda r:r['cases'][0].update(assertion='unknown'),lambda r:r['cases'][0].update(passed='false')]:
            obj=copy.deepcopy(record);mutate(obj)
            with self.assertRaises(ValueError):lab.validate_record(self.root,obj)
    def test_metrics_and_digest_validation(self):
        self.suite()
        for key,value in [('tokens',True),('tokens',0.5),('latency_seconds',float('nan')),('settings_sha256','bad')]:
            obj=self.record();obj[key]=value
            with self.assertRaises(ValueError):lab.validate_record(self.root,obj)
    def test_evidence_paths_changed_hash_and_symlinks_refused(self):
        self.suite();obj=self.record();obj['cases'][0]['evidence']='../outside'
        with self.assertRaises(ValueError):lab.validate_record(self.root,obj)
        obj=self.record();self.put(obj['cases'][0]['evidence'],b'changed')
        with self.assertRaises(ValueError):lab.validate_record(self.root,obj)
        obj=self.record();path=self.root/obj['cases'][0]['evidence'];path.unlink();path.symlink_to(ROOT/'README.md')
        with self.assertRaises(ValueError):lab.validate_record(self.root,obj)
    def test_import_idempotent_and_unknown_revision_refused(self):
        self.suite();r=self.record();a=self.imported(r);self.assertEqual(a,self.imported(r));self.assertEqual(len(list((self.root/lab.BASE/'evaluations').glob('*.json'))),1)
        r['skill_sha256']='f'*64
        with self.assertRaises(ValueError):self.imported(r)
    def test_synthetic_never_becomes_current_behavior(self):
        self.suite();self.imported(self.record(kind='synthetic'));row=next(r for r in lab.collect(self.root)['skills'] if r['name']==self.name);self.assertIsNone(row['behavior']);self.assertEqual(row['evaluations'][0]['kind'],'synthetic')
    def test_observed_requires_exact_current_revision(self):
        self.suite();self.imported(self.record());row=next(r for r in lab.collect(self.root)['skills'] if r['name']==self.name);self.assertEqual(row['behavior']['score'],75)
        self.put(self.rel,self.original+b'\nChanged\n');row=next(r for r in lab.collect(self.root)['skills'] if r['name']==self.name);self.assertIsNone(row['behavior']);self.assertTrue(row['evaluations'][0]['stale'])
    def test_changed_suite_and_evidence_show_invalid_not_perfect(self):
        self.suite();r=self.record();self.imported(r);self.put(r['cases'][0]['evidence'],b'changed')
        row=next(r for r in lab.collect(self.root)['skills'] if r['name']==self.name);self.assertIsNone(row['behavior']);self.assertFalse(row['evaluations'][0]['valid'])
        self.suite();p=self.root/'.claude/skills/unit-testing/evals/evals.json';p.write_text(p.read_text()+'\n');self.assertIsNone(next(r for r in lab.collect(self.root)['skills'] if r['name']==self.name)['behavior'])
    def test_candidate_draft_preserves_active_and_two_candidate_limit(self):
        a=self.proposed();self.assertEqual((self.root/self.rel).read_bytes(),self.original);self.proposed('Handle a separate inspected regression.')
        self.assertEqual(a['id'],self.proposed()['id'])
        with self.assertRaises(ValueError):self.proposed('Third distinct candidate.')
    def test_candidate_invalid_metadata_or_oversize_refused(self):
        for content in [b'no metadata',self.original+b'x'*5000]:
            rel=self.put(lab.BASE+'/artifacts/candidate.md',content)
            with self.assertRaises(ValueError):lab.propose(self.root,self.name,rel,'bad candidate')
    def test_candidate_tampering_and_stale_resources_refused(self):
        p,a,b=self.pair();self.put(f'{lab.BASE}/candidates/{p["id"]}/SKILL.md',b'tampered')
        with self.assertRaises(ValueError):lab.compare(self.root,p['id'],a,b)
    def test_ties_regressions_and_synthetic_cannot_promote(self):
        self.suite();p=self.proposed();a=self.imported(self.record());tie=self.imported(self.record(p['candidate_sha256']));self.assertFalse(lab.compare(self.root,p['id'],a,tie)['eligible'])
        # Equal total can still hide a regression; every previously passing assertion is protected.
        bad=self.imported(self.record(p['candidate_sha256'],[True,False,True,True]));self.assertTrue(lab.compare(self.root,p['id'],a,bad)['regressions'])
        synthetic=self.imported(self.record(p['candidate_sha256'],[True]*4,'synthetic'))
        with self.assertRaises(ValueError):lab.compare(self.root,p['id'],a,synthetic)
    def test_condition_mismatch_and_changed_resources_block_comparison(self):
        p,a,b=self.pair();r=self.record(p['candidate_sha256'],[True]*4);r['model']='different';other=self.imported(r)
        with self.assertRaises(ValueError):lab.compare(self.root,p['id'],a,other)
        self.put('.claude/skills/unit-testing/references/new.md',b'new')
        with self.assertRaises(ValueError):lab.compare(self.root,p['id'],a,b)
    def test_preview_promote_rollback_and_changed_tree_refusal(self):
        p,a,b=self.pair();self.assertTrue(lab.compare(self.root,p['id'],a,b)['eligible']);lab.promote(self.root,p['id'],a,b,'Local reviewer',False);self.assertEqual((self.root/self.rel).read_bytes(),self.original)
        lab.promote(self.root,p['id'],a,b,'Local reviewer',True);self.assertNotEqual((self.root/self.rel).read_bytes(),self.original);lab.rollback(self.root,p['id'],False);lab.rollback(self.root,p['id'],True);self.assertEqual((self.root/self.rel).read_bytes(),self.original)
    def test_rollback_rejects_post_promotion_resource_changes(self):
        p,a,b=self.pair();lab.promote(self.root,p['id'],a,b,'Reviewer',True);self.put('.claude/skills/unit-testing/references/changed.md',b'new')
        with self.assertRaises(ValueError):lab.rollback(self.root,p['id'],True)
    def test_manifest_collision_modified_output_and_symlink_refused(self):
        data=lab.collect(self.root);lab.render(self.root,data);lab.render(self.root,data)
        self.put(lab.SITE+'/index.html',b'custom')
        with self.assertRaises(ValueError):lab.render(self.root,data)
    def test_render_json_escapes_injection_and_no_network_api(self):
        data=lab.collect(self.root);data['skills'][0]['description']='</script><img src=x onerror=alert(1)>'
        lab.render(self.root,data);raw=(self.root/lab.SITE/'data.js').read_text();self.assertNotIn('</script>',raw);self.assertIn('\\u003c',raw)
        js=(self.root/lab.SITE/'dashboard.js').read_text();self.assertNotIn('innerHTML',js);self.assertNotIn('fetch(',js)
    def test_writer_rolls_back_ordinary_failure(self):
        self.suite();p,a,b=self.pair();original_atomic=lab.engine.atomic
        def fail(root,after):
            if root.name.endswith('.json') and root.parent.name=='promotions':raise OSError('simulated disk error')
            return original_atomic(root,after)
        with patch.object(lab.engine,'atomic',side_effect=fail):
            with self.assertRaises(OSError):lab.promote(self.root,p['id'],a,b,'Reviewer',True)
        self.assertEqual((self.root/self.rel).read_bytes(),self.original)

    def test_hash_identity_and_blank_reviewer_cannot_promote(self):
        p,a,b=self.pair()
        with self.assertRaises(ValueError):lab.promote(self.root,p['id'],a,b,'   ',True)
        path=self.root/f'{lab.BASE}/evaluations/{b}.json';obj=json.loads(path.read_text());obj['record']['model']='tampered';path.write_bytes(lab.encode(obj))
        with self.assertRaises(ValueError):lab.compare(self.root,p['id'],a,b)
    def test_history_is_chronological_not_hash_filename_order(self):
        for name,at,score in [('a','2026-12-02T03:00:00+00:00',80),('z','2026-12-02T01:00:00+00:00',65)]:
            self.put(f'{lab.BASE}/scans/{name}.json',{'at':at,'skills':[{'name':self.name,'skill_sha256':'a'*64,'structural_score':score}]})
        row=next(r for r in lab.collect(self.root)['skills'] if r['name']==self.name)
        self.assertEqual([x['score'] for x in row['history']],[65,80])
    def test_new_unowned_dashboard_collision_preserved(self):
        rel=self.put(lab.SITE+'/index.html',b'user file')
        with self.assertRaises(ValueError):lab.render(self.root,lab.collect(self.root))
        self.assertEqual((self.root/rel).read_bytes(),b'user file')

    def test_dashboard_check_detects_stale_skills_and_assets_without_writes(self):
        lab.render(self.root,lab.collect(self.root));before={p:p.read_bytes() for p in (self.root/lab.SITE).glob('*')}
        self.assertEqual(lab.check_dashboard(self.root)['status'],'CURRENT');self.assertEqual(before,{p:p.read_bytes() for p in (self.root/lab.SITE).glob('*')})
        self.put(self.rel,self.original+b'\nChanged\n')
        with self.assertRaises(ValueError):lab.check_dashboard(self.root)
        self.put(self.rel,self.original);p=self.root/'.claude/framework/dashboard-assets/dashboard.js';p.write_text(p.read_text()+'\n// changed\n')
        with self.assertRaises(ValueError):lab.check_dashboard(self.root)
