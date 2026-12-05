import importlib.util, unittest
from pathlib import Path
s=importlib.util.spec_from_file_location('evaluate',Path(__file__).resolve().parents[1]/'scripts/evaluate.py');e=importlib.util.module_from_spec(s);s.loader.exec_module(e)
class EvaluationTests(unittest.TestCase):
 def row(self,arm='core'):
  return dict(arm=arm,task_id='fix',revision='abc',model='approved-model',settings_sha256='a'*64,cache_condition='cold',repetition=1,accepted=True,acceptance_evidence='local/test-output.txt',**{k:None for k in e.METRICS})
 def test_missing_not_zero(self):self.assertEqual(e.summarize([self.row()])['arms']['core']['metrics']['cost_usd']['status'],'NOT_MEASURED')
 def test_mismatch_refused(self):
  a=self.row();b=self.row('baseline');b['revision']='different'
  with self.assertRaises(ValueError):e.summarize([a,b])
 def test_duplicate_refused(self):
  with self.assertRaises(ValueError):e.summarize([self.row(),self.row()])
 def test_unequal_tasks_refused(self):
  a=self.row();b=self.row('baseline');b['task_id']='other'
  with self.assertRaises(ValueError):e.summarize([a,b])
 def test_acceptance_requires_evidence(self):
  a=self.row();a['acceptance_evidence']=''
  with self.assertRaises(ValueError):e.summarize([a])

 def test_nonfinite_metric_refused(self):
  a=self.row();a['cost_usd']=float('nan')
  with self.assertRaises(ValueError):e.summarize([a])

 def test_invalid_provenance(self):
  for key in ('arm','task_id','revision','model','settings_sha256','cache_condition'):
   a=self.row();a[key]=None
   with self.assertRaises(ValueError):e.summarize([a])
 def test_fractional_counts(self):
  a=self.row();a['unsupported_claims']=0.5
  with self.assertRaises(ValueError):e.summarize([a])
