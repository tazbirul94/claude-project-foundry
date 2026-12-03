#!/usr/bin/env python3
"""Claude bootstrap discovery, mode planning and local evidence validation. Never invokes a model or installs tools."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

SPEC=importlib.util.spec_from_file_location('bootstrap_engine',Path(__file__).with_name('framework.py'))
engine=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(engine)
MODES=('default','init','plan','review','feedback','improve','evaluate','maintain','upgrade','rollback','doctor','status')
BLOCKED={'.git','node_modules','.venv','venv','__pycache__','bin','obj','.next','dist','build','.env','credentials.json','secrets.json','settings.local.json','CLAUDE.local.md','framework.local.json'}
ARTIFACTS='docs/project/bootstrap'

def encode(value):return (json.dumps(value,sort_keys=True,indent=2)+'\n').encode()
def sha(data):return hashlib.sha256(data).hexdigest()
def read(root,rel):
 p=engine.safe(root,rel)
 if any(part in BLOCKED or part.startswith('.env.') for part in Path(rel).parts):raise ValueError('private/ignored evidence path refused')
 if p.stat().st_size>2_000_000:raise ValueError('evidence too large')
 return p.read_bytes()
def revision(root):
 try:
  result=subprocess.run(['git','-c','core.fsmonitor=false','--no-optional-locks','rev-parse','--verify','HEAD'],cwd=root,capture_output=True,text=True,timeout=10)
  return result.stdout.strip() if result.returncode==0 else 'UNBORN_OR_NO_GIT'
 except (OSError,subprocess.SubprocessError):return 'UNAVAILABLE'
def dispatch(text):
 words=text.strip().split();mode=words.pop(0) if words else 'default'
 if mode not in MODES:raise ValueError('unknown mode; choose '+', '.join(MODES))
 scope='diff' if mode=='review' else None
 if mode=='review' and words and words[0] in ('full','diff'):scope=words.pop(0)
 owners={'default':'workspace.py status; scoped setup and review','init':'workspace.py configure; project-kickoff or codebase-onboarding','plan':'read-only discovery and proposed phases','review':'iteration-review; review.py','feedback':'validated local findings/feedback; no active lesson changes','improve':'framework-audit improvement; skill_lab.py','evaluate':'skill_lab.py prepare-eval/import-eval; approved execution process','maintain':'proposal-only deduplication/retention and lesson review','upgrade':'reviewed source installer update --dry-run; preserve customization','rollback':'identify setup/installer/candidate ownership before rollback preview','doctor':'framework.py doctor; workspace.py status','status':'workspace.py status; project-status'}
 return {'mode':mode,'scope':scope,'request':' '.join(words),'owner':owners[mode],'read_only':mode in ('plan','doctor','status'),'automatic_execution':False,'limits':{'delegation_depth':1,'review_rounds':2,'candidates_per_baseline':2}}
def native_names(root,folder,pattern,skill=False):
 result=[]
 for p in (root/'.claude'/folder).glob(pattern):
  engine.safe(root,p.relative_to(root).as_posix())
  result.append(p.parent.name if skill else p.stem)
 return sorted(result)
def discover(root):
 files=[];truncated=False
 for folder,dirs,names in os.walk(root,followlinks=False):
  dirs[:]=sorted(d for d in dirs if d not in BLOCKED and not d.startswith('.') and not (Path(folder)/d).is_symlink())
  for name in sorted(names):
   p=Path(folder)/name
   if name in BLOCKED or name.startswith('.env') or p.is_symlink():continue
   files.append(p.relative_to(root).as_posix())
   if len(files)>=5000:truncated=True;break
  if truncated:break
 manifests=[f for f in files if Path(f).name in ('package.json','pyproject.toml','go.mod','pom.xml','build.gradle','Cargo.toml','Dockerfile') or f.endswith(('.csproj','.sln'))]
 languages=sorted({{'.py':'Python','.go':'Go','.java':'Java','.cs':'.NET/C#','.js':'JavaScript','.ts':'TypeScript','.tsx':'TypeScript/React'}.get(Path(f).suffix) for f in files}-{None})
 return {'repository_id':sha(str(root).encode()),'revision':revision(root),'inventory_status':'TRUNCATED' if truncated else 'BOUNDED_LOCAL','files_seen':len(files),'manifests':manifests,'languages_inferred':languages,'skills':native_names(root,'skills','*/SKILL.md',True),'agents':native_names(root,'agents','*.md'),'integrations':{'superpowers':'NOT_VERIFIED; inspect installed capability before use','gsd':'NOT_VERIFIED; identity/version must be disambiguated'},'limits':'File-name discovery is not architecture/dependency validation. No private/global configuration content read, package execution, installation or model call.'}
def validate_findings(root,report):
 if not isinstance(report,dict) or set(report)!={'schema_version','repository_id','revision','findings'} or type(report['schema_version']) is not int or report['schema_version']!=1:raise ValueError('invalid report envelope')
 if report['repository_id']!=sha(str(root).encode()) or report['revision']!=revision(root):raise ValueError('repository/revision mismatch')
 if not isinstance(report['findings'],list) or len(report['findings'])>1000:raise ValueError('invalid findings collection')
 ids=set();required={'id','category','severity','file','start_line','end_line','source_sha256','evidence','explanation','execution_path','reproduction','counterevidence','recommendation','status','verification','human_review_required','agent','agent_version'}
 for f in report['findings']:
  if not isinstance(f,dict) or set(f)!=required:raise ValueError('invalid finding fields')
  if not all(isinstance(f[k],str) and f[k].strip() for k in required-{'start_line','end_line','human_review_required'}):raise ValueError('nonempty finding text required')
  if f['id'] in ids:raise ValueError('duplicate finding ID')
  ids.add(f['id'])
  if f['status'] not in ('CONFIRMED','REJECTED','UNCERTAIN','DUPLICATE','OUT_OF_SCOPE') or f['severity'] not in ('critical','high','medium','low','info') or type(f['human_review_required']) is not bool:raise ValueError('invalid finding classification')
  raw=read(root,f['file']);lines=raw.decode().splitlines()
  if sha(raw)!=f['source_sha256']:raise ValueError('finding source changed')
  if type(f['start_line']) is not int or type(f['end_line']) is not int or not 1<=f['start_line']<=f['end_line']<=len(lines):raise ValueError('invalid finding line span')
  if f['evidence'].strip() not in '\n'.join(lines[f['start_line']-1:f['end_line']]):raise ValueError('evidence not in stated source span')
 return {'status':'STRUCTURE_AND_SOURCE_CHECKED','findings':len(ids),'ids':sorted(ids),'limits':'Source hashes/spans are checked. Defect correctness, independent verification and supplied agent attribution are not authenticated.'}
def feedback(root,report_file,feedback_file,apply):
 report=json.loads(read(root,report_file));validate_findings(root,report)
 value=json.loads(read(root,feedback_file));keys={'finding_id','finding_sha256','revision','kind','reason','reviewer'}
 if not isinstance(value,dict) or set(value)!=keys or not all(isinstance(v,str) and v.strip() for v in value.values()):raise ValueError('invalid feedback')
 finding=next((f for f in report['findings'] if f['id']==value['finding_id']),None)
 if finding is None or value['finding_sha256']!=sha(encode(finding)) or value['revision']!=report['revision']:raise ValueError('feedback is not bound to this finding/revision')
 if value['kind'] not in ('true_positive','false_positive','incorrect_severity','duplicate','missing_context','incorrect_recommendation','false_negative','uncertain','accepted_recommendation'):raise ValueError('invalid feedback kind')
 record={'schema_version':1,'feedback':value,'verification':'PENDING_INDEPENDENT_REVIEW','active_lesson':False};rel=f'{ARTIFACTS}/feedback/{sha(encode(record))[:20]}.json';p=engine.safe(root,rel);data=encode(record)
 if p.exists() and p.read_bytes()!=data:raise ValueError('existing feedback artifact differs')
 if apply and not p.exists():engine.apply(root,{rel:(None,data)})
 return {'path':rel,'applied':apply,**record,'limits':'Developer feedback is not verified truth or a precision/recall dataset. No instruction/lesson/policy promotion.'}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',default='.')
 s=p.add_subparsers(dest='command',required=True);s.add_parser('discover');c=s.add_parser('dispatch');c.add_argument('invocation',nargs='?',default='')
 c=s.add_parser('validate-findings');c.add_argument('--report',required=True)
 c=s.add_parser('feedback');c.add_argument('--report',required=True);c.add_argument('--file',required=True);c.add_argument('--apply',action='store_true')
 a=p.parse_args()
 try:
  root=engine.target_path(a.root)
  result=discover(root) if a.command=='discover' else dispatch(a.invocation) if a.command=='dispatch' else validate_findings(root,json.loads(read(root,a.report))) if a.command=='validate-findings' else feedback(root,a.report,a.file,a.apply)
  print(json.dumps(result,indent=2));return 0
 except (ValueError,OSError,KeyError,TypeError,UnicodeError) as e:print('ERROR: '+str(e),file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
