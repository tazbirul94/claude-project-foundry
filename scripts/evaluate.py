#!/usr/bin/env python3
"""Summarize approved benchmark records; does not invoke models or claim savings."""
import argparse,json,math,re,statistics,sys
from pathlib import Path
METRICS=('input_tokens','output_tokens','cache_read_tokens','cache_write_tokens','cost_usd','latency_seconds','tool_calls','agent_calls','retries','rework','human_interventions','unsupported_claims')
def summarize(records):
 if not records: raise ValueError('no records')
 groups={}; condition=None
 for r in records:
  required={'arm','task_id','revision','model','settings_sha256','cache_condition','repetition','accepted','acceptance_evidence',*METRICS}
  if set(r)!=required: raise ValueError('record keys do not match schema')
  for key in ('arm','task_id','revision','model','settings_sha256','cache_condition'):
   if not isinstance(r[key],str) or not r[key].strip():raise ValueError('nonempty provenance string required: '+key)
  if not re.fullmatch(r'[0-9a-f]{64}',r['settings_sha256']):raise ValueError('settings_sha256 requires lowercase SHA-256 digest')
  if type(r['accepted']) is not bool or not isinstance(r['acceptance_evidence'],str) or not r['acceptance_evidence']:raise ValueError('acceptance evidence required')
  comparison=(r['revision'],r['model'],r['cache_condition'])
  if condition is None:condition=comparison
  if comparison!=condition:raise ValueError('mixed revision/model/cache conditions')
  if type(r['repetition']) is not int or r['repetition']<1:raise ValueError('invalid repetition')
  for key in METRICS:
   v=r[key]
   if v is not None and key not in ('cost_usd','latency_seconds') and type(v) is not int:raise ValueError('integer count required: '+key)
   if v is not None and (type(v) not in (int,float) or not math.isfinite(v) or v<0):raise ValueError('invalid metric: '+key)
  groups.setdefault(r['arm'],[]).append(r)
 tasksets=[{(r['task_id'],r['repetition']) for r in rows} for rows in groups.values()]
 if any(s!=tasksets[0] for s in tasksets):raise ValueError('unmatched task/repetition sets')
 out={}
 for arm,rows in groups.items():
  if len({r['settings_sha256'] for r in rows})!=1:raise ValueError('settings changed within arm')
  if len({(r['task_id'],r['repetition']) for r in rows})!=len(rows):raise ValueError('duplicate task run')
  out[arm]={'runs':len(rows),'acceptance_rate':sum(r['accepted'] for r in rows)/len(rows),'metrics':{key:({'mean':statistics.mean(r[key] for r in rows),'measured_runs':len(rows)} if all(r[key] is not None for r in rows) else {'status':'NOT_MEASURED','measured_runs':sum(r[key] is not None for r in rows)}) for key in METRICS}}
 return {'conditions':condition,'arms':out,'evidence_status':'USER_SUPPLIED; acceptance and provenance require independent review','savings':'NOT_COMPUTED; correctness and comparability must be reviewed first'}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('records',type=Path);args=p.parse_args()
 try:print(json.dumps(summarize([json.loads(s) for s in args.records.read_text().splitlines() if s.strip()]),indent=2))
 except (ValueError,TypeError,KeyError) as ex:print(str(ex),file=sys.stderr);sys.exit(1)
