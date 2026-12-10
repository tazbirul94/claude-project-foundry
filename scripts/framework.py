#!/usr/bin/env python3
"""Local-only framework installer and deterministic gates; Python standard library."""
import argparse, base64, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
VERSION = '0.5.0'
SOURCE = Path(__file__).resolve().parents[1]
MANIFEST = '.claude/framework-manifest.json'
START, END = '<!-- cef:start -->', '<!-- cef:end -->'
PROFILES = ('aspnet-core','go-echo','dotnet-angular','go-vue','react-next','nuxt','java-spring','node-typescript','python-fastapi','database','messaging','platform')
def digest(data): return hashlib.sha256(data).hexdigest()
def read_json(path):
 value=json.loads(path.read_text())
 if not isinstance(value,dict): raise ValueError('expected JSON object: '+str(path))
 return value
def safe(root, rel):
 p = root / rel
 if Path(rel).is_absolute() or '..' in Path(rel).parts: raise ValueError('unsafe relative path')
 for item in [p, *p.parents]:
  if item == root.parent: break
  if item.is_symlink(): raise ValueError('symlink refused: '+str(item))
 if p.exists() and not p.is_file(): raise ValueError('not a regular file: '+str(p))
 return p

def validate_settings_subset(data):
 permissions=data.get('permissions',{})
 if not isinstance(permissions,dict):raise ValueError('permissions must be an object')
 if 'allow' in permissions and (not isinstance(permissions['allow'],list) or not all(isinstance(x,str) for x in permissions['allow'])):raise ValueError('permissions.allow must be a string array')
 hooks=data.get('hooks',{})
 if not isinstance(hooks,dict) or not all(isinstance(event,str) and isinstance(entries,list) and all(isinstance(entry,dict) for entry in entries) for event,entries in hooks.items()):raise ValueError('hooks must map event names to arrays of objects')
 return data

def path_guard_entry():
 return {'matcher':'Read|Edit|Write','hooks':[{'type':'command','command':'python3 "$CLAUDE_PROJECT_DIR/.claude/framework/hooks/protect.py"','timeout':5}]}

def session_start_entry():
 return {'hooks':[{'type':'command','command':'python3 "$CLAUDE_PROJECT_DIR/.claude/framework/hooks/session_start.py"','timeout':5}]}

def atomic(p, data):
 p.parent.mkdir(parents=True, exist_ok=True)
 fd, name = tempfile.mkstemp(dir=p.parent)
 try:
  with os.fdopen(fd, 'wb') as f: f.write(data)
  os.replace(name, p)
 finally:
  if os.path.exists(name): os.unlink(name)

def target_path(raw):
 p=Path(raw).absolute()
 if any(x.is_symlink() for x in [p,*p.parents]): raise ValueError('target has symlink ancestor')
 p=p.resolve()
 if p in (Path.home(),Path('/')) or p.is_relative_to(Path.home()/'.claude') or p.is_relative_to(Path.home()/'.config'/'claude'): raise ValueError('global target refused')
 if not p.is_dir(): raise ValueError('target directory must exist')
 return p

def payload(profiles, hooks, tracked=None):
 def source_bytes(rel):
  if tracked is not None and rel not in tracked:raise ValueError('required source file is not tracked: '+rel)
  return safe(SOURCE,rel).read_bytes()
 result={}
 for folder in ('agents','skills','framework'):
  for p in (SOURCE/'.claude'/folder).rglob('*'):
   rel=p.relative_to(SOURCE).as_posix()
   if p.is_file() and '__pycache__' not in p.parts and not rel.startswith('.claude/framework/profiles/') and p.name not in ('template.json','config.json','automation.json','gates.json','readiness.json','setup-manifest.json','git-policy.json'):
    if tracked is None or rel in tracked:result[rel]=source_bytes(rel)
 for p in (SOURCE/'.agents/skills').rglob('*'):
  rel=p.relative_to(SOURCE).as_posix()
  if p.is_file() and '__pycache__' not in p.parts and (tracked is None or rel in tracked):result[rel]=source_bytes(rel)
 result['.claude/framework/LICENSE.md']=source_bytes('LICENSE.md')
 result['.claude/framework/framework.py']=source_bytes('scripts/framework.py')
 for helper in ('git_delivery','git_providers','jira_tickets','project','design','review','collaboration','worktrees','docs','skill_lab','workspace','bootstrap','serve_docs','foundry','learning'):
  helper_source=SOURCE/f'scripts/{helper}.py'
  if not helper_source.is_file():raise ValueError(helper+' helper missing from source distribution')
  result[f'.claude/framework/{helper}.py']=source_bytes(f'scripts/{helper}.py')
 for name in profiles:
  p=SOURCE/'.claude/framework/profiles'/f'{name}.md'
  if not p.is_file(): raise ValueError('unknown profile: '+name)
  result[f'.claude/framework/profiles/{name}.md']=source_bytes(f'.claude/framework/profiles/{name}.md')
 result['.claude/framework/config.json']=(json.dumps({'version':VERSION,'profiles':profiles,'hooks':hooks,'limits':{'delegation_depth':1,'review_rounds':2,'retries':1},'gates':[]},indent=2)+'\n').encode()
 return result

def install(args):
 if not (SOURCE/'templates/CLAUDE.md').is_file():raise ValueError('install/update require the Foundry source checkout; preserve project customizations and update from that source')
 root=target_path(args.target); mp=safe(root,MANIFEST)
 old=read_json(mp) if mp.exists() else {'version':VERSION,'files':{}}
 args.profiles = args.profiles if args.profiles is not None else old.get('profiles', [])
 args.hooks = args.hooks if args.hooks is not None else old.get('hooks', False)
 desired=payload(args.profiles,args.hooks)
 gp=safe(root,'.gitignore'); gi=gp.read_text() if gp.exists() else ''
 for line in ('.claude/framework-manifest.json','.claude/framework.local.json','.cef-task.json','CLAUDE.local.md','.claude/review-evidence.json','docs/project/skill-lab/artifacts/','docs/project/skill-lab/learning/'):
  if line not in gi.splitlines(): gi+=('' if not gi or gi.endswith('\n') else '\n')+line+'\n'
 desired['.gitignore']=gi.encode()
 block=START+'\n'+(SOURCE/'templates/CLAUDE.md').read_text().strip()+'\n'+END
 cp=safe(root,'CLAUDE.md'); current=cp.read_text() if cp.exists() else ''
 if START in current or END in current:
  if current.count(START)!=1 or current.count(END)!=1 or current.index(END)<current.index(START): raise ValueError('malformed managed block')
  current=current[:current.index(START)]+block+current[current.index(END)+len(END):]
 else: current=current+ ('\n\n' if current else '')+block+'\n'
 desired['CLAUDE.md']=current.encode()
 if args.hooks:
  sp=safe(root,'.claude/settings.json'); settings=validate_settings_subset(read_json(sp)) if sp.exists() else {}
  for event,entry in (('PreToolUse',path_guard_entry()),('SessionStart',session_start_entry())):
   existing=settings.setdefault('hooks',{}).setdefault(event,[])
   if entry not in existing: existing.append(entry)
  desired['.claude/settings.json']=(json.dumps(settings,indent=2)+'\n').encode()
 elif '.claude/settings.json' in old['files']:
  entry=old['files']['.claude/settings.json'];desired['.claude/settings.json']=base64.b64decode(entry['original']) if entry['original'] is not None else None
 plan={}; records={}
 for rel in sorted(set(desired)|set(old['files'])):
  p=safe(root,rel); before=p.read_bytes() if p.exists() else None; rec=old['files'].get(rel)
  if rec and (digest(before) if before is not None else None)!=rec['sha256']: raise ValueError('modified managed file; preserve edits before proceeding: '+rel)
  after=desired.get(rel)
  if rel not in desired: after=base64.b64decode(rec['original']) if rec['original'] is not None else None
  if not rec and before is not None and before!=after and rel not in ('CLAUDE.md','.claude/settings.json','.gitignore'): raise ValueError('unowned file collision: '+rel)
  if rel in desired and after is not None:
   records[rel]={'original':rec['original'] if rec else (base64.b64encode(before).decode() if before is not None else None),'sha256':digest(after)}
  if before!=after: plan[rel]=(before,after)
 manifest=(json.dumps({'version':VERSION,'source_checkout':str(SOURCE.resolve()),'profiles':args.profiles,'hooks':args.hooks,'files':records},indent=2)+'\n').encode()
 if not mp.exists() or mp.read_bytes()!=manifest: plan[MANIFEST]=(mp.read_bytes() if mp.exists() else None,manifest)
 print(json.dumps({'operation':'install/update','dry_run':args.dry_run,'paths':list(plan)},indent=2))
 if not args.dry_run: apply(root,plan)

def apply(root,plan):
 # Preflight all paths before writes. Best-effort rollback on ordinary I/O failures.
 for rel in plan: safe(root,rel)
 done=[]
 try:
  for rel,(before,after) in plan.items():
   p=safe(root,rel)
   if after is None:
    if p.exists(): p.unlink()
   else: atomic(p,after)
   done.append(rel)
 except Exception:
  for rel in reversed(done):
   before=plan[rel][0];p=safe(root,rel)
   if before is None: p.unlink(missing_ok=True)
   else: atomic(p,before)
  raise

def uninstall(args):
 root=target_path(args.target);mp=safe(root,MANIFEST)
 if not mp.exists(): print('not installed');return
 m=read_json(mp);plan={}
 for rel,rec in m['files'].items():
  p=safe(root,rel);before=p.read_bytes() if p.exists() else None
  if (digest(before) if before is not None else None)!=rec['sha256']: raise ValueError('modified managed file; rollback refused: '+rel)
  plan[rel]=(before,base64.b64decode(rec['original']) if rec['original'] is not None else None)
 # Retained local state must remain ignored after removal.
 retained=[rel for rel in ('.claude/framework.local.json','.cef-task.json','CLAUDE.local.md','.claude/review-evidence.json') if safe(root,rel).exists()]
 for rel in ('docs/project/skill-lab/artifacts/','docs/project/skill-lab/learning/'):
  if safe(root,rel+'__ownership_guard__').parent.is_dir():retained.append(rel)
 if retained and '.gitignore' in plan:
  before,restored=plan['.gitignore'];text=(restored or b'').decode()
  for rel in retained:
   if rel not in text.splitlines():text+=('' if not text or text.endswith('\n') else '\n')+rel+'\n'
  plan['.gitignore']=(before,text.encode())
 plan[MANIFEST]=(mp.read_bytes(),None)
 print(json.dumps({'operation':'rollback','dry_run':args.dry_run,'paths':list(plan)},indent=2))
 if not args.dry_run: apply(root,plan)

def doctor(args):
 root=target_path(args.target);issues=[];mp=safe(root,MANIFEST);mode='installed'
 template=safe(root,'.claude/framework/template.json')
 if not mp.exists() and not template.exists(): issues.append('framework not installed and project template missing')
 elif template.exists() and not mp.exists():
  metadata=read_json(template)
  mode=metadata.get('mode')
  if mode not in ('project-template','project-boilerplate') or metadata.get('version')!=VERSION:issues.append('invalid template metadata')
  required=['scripts/bootstrap.py','.claude/framework/bootstrap.py','scripts/workspace.py','.claude/framework/workspace.py','scripts/skill_lab.py','.claude/framework/skill_lab.py','.claude/framework/skill-improvement.md','.claude/framework/dashboard-assets/dashboard.css','.claude/framework/dashboard-assets/dashboard.js','scripts/docs.py','.claude/framework/docs.py','.claude/framework/docs-assets/book.css','.claude/framework/docs-assets/book.js','.claude/framework/testing.md','scripts/collaboration.py','.claude/framework/collaboration.py','.claude/framework/collaboration.md','scripts/review.py','.claude/framework/review.py','.claude/framework/review-pattern.md','.claude/framework/hooks/session_start.py','scripts/design.py','.claude/framework/design.py','.claude/framework/design-options.json','.claude/framework/design-interview.md','.claude/framework/templates/project/design.example.json','scripts/project.py','.claude/framework/project.py','scripts/framework.py','.claude/framework/framework.py','.claude/framework/config.json','.claude/framework/policy.md','.claude/framework/templates/project/adr.md']
  required += [f'.claude/framework/dashboard-assets/{name}' for name in ('assets/overview.svg','assets/delivery.svg','assets/learning.svg','assets/project-structure.svg','assets/git-branch-merges.png','assets/git-delivery-flow.png','assets/development-learning-cycle.png')]
  required += ['scripts/worktrees.py', '.claude/framework/worktrees.py', '.claude/framework/dashboard-assets/workspace.js']
  required += ['scripts/jira_tickets.py','.claude/framework/jira_tickets.py', 'scripts/git_delivery.py', '.claude/framework/git_delivery.py', 'scripts/git_providers.py', '.claude/framework/git_providers.py', '.agents/skills/git-strategy/SKILL.md', '.agents/skills/ticket-branch/SKILL.md']
  required += [f'.claude/skills/{name}/SKILL.md' for name in ('git-strategy','ticket-branch','jira-product-owner','verify','ci-fix','worktree','learn','benchmark','foundry-update','bugfix','qa','orchestrate','work','claude-bootstrap','project-kickoff','design-interview','architecture-design','backend-scaffold','implement-change','codebase-onboarding','project-status','session-handover','iteration-review','resolve-conflicts','unit-testing','integration-testing','load-testing','performance-testing','n8n-workflow-integration','framework-audit')]
  required += [f'.claude/framework/templates/{name}-test-plan.md' for name in ('unit','integration','load','performance')]
  required += [f'.claude/skills/{name}/references/workflow.md' for name in ('git-strategy','ticket-branch','jira-product-owner','verify','ci-fix','worktree','learn','benchmark','foundry-update','bugfix','qa','orchestrate','work','claude-bootstrap','project-kickoff','design-interview','architecture-design','backend-scaffold','implement-change','codebase-onboarding','project-status','session-handover','iteration-review','resolve-conflicts','unit-testing','integration-testing','load-testing','performance-testing','n8n-workflow-integration','framework-audit')]
  required += ['.claude/framework/templates/sequential-handoff.json']
  required += ['scripts/learning.py','.claude/framework/learning.py']
  required += ['scripts/foundry.py','.claude/framework/foundry.py','.claude/framework/prompts.json']
  required += ['.claude/framework/decision-records.md','.claude/framework/templates/n8n-integration-plan.md']
  required += [f'.claude/framework/templates/adr/{name}.md' for name in ('idempotency','concurrency','delivery-recovery','contract-evolution','trust-boundaries')]
  required += [f'.claude/agents/{name}.md' for name in ('eng-planner','eng-reviewer','eng-backend','eng-frontend','eng-tester','eng-qa','eng-bugfix')]
  required += [f'.claude/framework/workflows/{name}.md' for name in ('init','architecture','feature','fix','review','test')]
  if mode=='project-boilerplate':
   required=[rel for rel in required if not rel.startswith('scripts/')]
   required += ['README.md','CHANGELOG.md','STATE.md','ROADMAP.md','docs/engineering/PROVENANCE.json','docs/engineering/README.md']
  for rel in required:
   if not safe(root,rel).exists():issues.append('missing template component: '+rel)
 else:
  m=read_json(mp)
  for rel,rec in m['files'].items():
   p=safe(root,rel)
   if not p.exists() or digest(p.read_bytes())!=rec['sha256']: issues.append('changed/missing: '+rel)
 config=safe(root,'.claude/framework/config.json')
 if config.exists():
  c=read_json(config)
  local=safe(root,'.claude/framework.local.json')
  project_gates(root)
  selected=c.get('profiles')
  if c.get('version')!=VERSION or not isinstance(selected,list) or not all(isinstance(p,str) and p in PROFILES for p in selected) or type(c.get('hooks')) is not bool:issues.append('invalid config')
 project=safe(root,'docs/project/config.json')
 if project.exists():
  selected=read_json(project).get('profiles',[])
  if not isinstance(selected,list) or not all(isinstance(p,str) and p in PROFILES for p in selected):raise ValueError('invalid project profiles')
  for name in selected:
   if not safe(root,f'.claude/framework/profiles/{name}.md').exists():issues.append('selected profile unavailable: '+name)
 for rel in ('.claude/settings.json','.claude/settings.local.json','.mcp.json'):
  p=safe(root,rel)
  if p.exists():
   data=validate_settings_subset(read_json(p))
   if rel.endswith('.mcp.json'):
    if not isinstance(data.get('mcpServers',{}),dict):raise ValueError('mcpServers must be an object')
    if data.get('mcpServers'):issues.append('MCP connections require explicit live verification')
   permissions=data.get('permissions',{})
   if permissions.get('defaultMode')=='bypassPermissions' or permissions.get('allow'):issues.append('review permission grants: '+rel)
   hooks=data.get('hooks',{})
   if hooks: print('INFO: hooks execute local code; inspect '+rel)
 claude=shutil.which('claude')
 if claude:
  v=subprocess.run([claude,'--version'],capture_output=True,text=True,timeout=10);print(v.stdout.strip())
  if not v.stdout.startswith('2.1.332 '):print('WARNING: version differs from tested CLI; revalidate native discovery')
 else: issues.append('claude unavailable')
 print(json.dumps({'status':'FAILED' if issues else 'VERIFIED_LOCAL','issues':issues,'live_mcp':'NOT_TESTED','model_invocation':'NOT_TESTED','mode':mode},indent=2))
 return bool(issues)

def route(args):
 if args.risk=='high' or args.intent in ('architecture','migration','security','incident'): level='deep'
 elif args.small and args.intent in ('fix','discovery','documentation'):level='fast'
 else:level='standard'
 print(json.dumps({'route':level,'intent':args.intent,'workflow':args.intent,'approval':level=='deep','limits':{'delegation_depth':1,'review_rounds':2,'retries':1},'enforcement':'advisory; operator tracks budget/time/tokens'},indent=2))

def validate_gates(c):
 if not isinstance(c,dict) or set(c)!={'gates'} or not isinstance(c['gates'],list): raise ValueError('invalid gate configuration')
 names=set()
 for g in c['gates']:
  if not isinstance(g,dict) or set(g)-{'name','argv','timeout','blocking'} or not isinstance(g.get('name'),str) or not g['name'] or g['name'] in names or not isinstance(g.get('argv'),list) or not g['argv'] or not all(isinstance(s,str) and s for s in g['argv']) or type(g.get('timeout',60)) is not int or not 1<=g.get('timeout',60)<=600 or type(g.get('blocking',True)) is not bool: raise ValueError('invalid gate schema')
  names.add(g['name'])
 return c['gates']


def project_gates(root):
 gates=[]
 for rel in ('.claude/framework/gates.json','.claude/framework.local.json'):
  path=safe(root,rel)
  if path.exists():gates.extend(validate_gates(read_json(path)))
 if len({g['name'] for g in gates})!=len(gates):raise ValueError('duplicate gate name across shared/local configuration')
 return gates

def gate(args):
 root=target_path(args.target);results=[]
 gates=project_gates(root)
 mode=getattr(args,'mode','full');selected=getattr(args,'checks',None);all_gate_names=[g['name'] for g in gates]
 if mode=='full' and selected is not None:raise ValueError('full mode always runs every configured gate; --checks is fast-only')
 if mode=='fast' and gates:
  if not selected or len(set(selected))!=len(selected):raise ValueError('fast mode requires unique explicit --checks gate names')
  unknown=set(selected)-{g['name'] for g in gates}
  if unknown:raise ValueError('unknown gate names: '+', '.join(sorted(unknown)))
  gates=[g for g in gates if g['name'] in selected]
 for g in gates:
  if not args.execute:results.append({'name':g['name'],'status':'NOT_RUN','argv':g['argv']});continue
  try:
   p=subprocess.run(g['argv'],cwd=root,capture_output=True,text=True,timeout=min(max(int(g.get('timeout',60)),1),600));status='PASS' if p.returncode==0 else 'FAIL';code=p.returncode
   # Raw diagnostics remain in stdout; no compression or secret-bearing output persisted.
   print(p.stdout,end='');print(p.stderr,end='',file=sys.stderr)
  except (subprocess.TimeoutExpired,OSError) as ex:status='FAIL';code=None;print(str(ex),file=sys.stderr)
  results.append({'name':g['name'],'status':status,'exit_code':code,'blocking':g.get('blocking',True)})
 print(json.dumps({'gates':results,'mode':mode,'omitted_checks':[name for name in all_gate_names if name not in {g['name'] for g in gates}],'completion_eligible':bool(results) and mode=='full' and args.execute and not any(x.get('blocking',True) and x['status']!='PASS' for x in results),'status':'NOT_CONFIGURED' if not results else ('EXECUTED' if args.execute else 'PLAN'),'limits':'Fast mode is partial feedback, never completion evidence. Full mode covers configured gates only; inspect meaningful test discovery and source freshness.'},indent=2))
 if not results:return 2
 return int(any(x.get('blocking',True) and x['status']!='PASS' for x in results)) if args.execute else 0

def main():
 p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
 for cmd in ('install','update','rollback','uninstall','doctor','gate'):
  s=sub.add_parser(cmd);s.add_argument('--target',default='.');s.set_defaults(func=install if cmd in ('install','update') else uninstall if cmd in ('rollback','uninstall') else doctor if cmd=='doctor' else gate)
  if cmd in ('install','update'):s.add_argument('--profiles',nargs='*',choices=PROFILES,default=None);s.add_argument('--hooks',action=argparse.BooleanOptionalAction,default=None)
  if cmd in ('install','update','rollback','uninstall'):s.add_argument('--dry-run',action='store_true')
  if cmd=='gate':
   s.add_argument('--execute',action='store_true',help='execute reviewed project commands')
   s.add_argument('--mode',choices=('fast','full'),default='full')
   s.add_argument('--checks',nargs='+',help='explicit configured gate names; fast mode only')
 s=sub.add_parser('route');s.add_argument('intent',choices=['init','onboard','plan','design','feature','fix','review','test','security','refactor','release','status','doctor','architecture','migration','api','frontend','performance','upgrade','pr','incident','documentation','discovery']);s.add_argument('--risk',choices=['normal','high'],default='normal');s.add_argument('--small',action='store_true');s.set_defaults(func=route)
 args=p.parse_args()
 try:return args.func(args) or 0
 except (ValueError,OSError,KeyError,TypeError,subprocess.SubprocessError) as ex:print('ERROR: '+str(ex),file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
