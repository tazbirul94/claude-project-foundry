#!/usr/bin/env python3
"""Prepare project-local automation choices and report readiness. No install or command execution."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

SPEC=importlib.util.spec_from_file_location('workspace_engine',Path(__file__).with_name('framework.py'))
engine=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(engine)
CONFIG='.claude/framework/automation.json'
GATES='.claude/framework/gates.json'
MANIFEST='.claude/framework/setup-manifest.json'
PRESETS={'solo':{'handoff':'when needed','review':'significant changes'},'team':{'handoff':'before shared-file work and at handoff','review':'significant changes and merge requests'}}

def encoded(obj):return (json.dumps(obj,indent=2)+'\n').encode()
def read(root,rel):
    p=engine.safe(root,rel)
    if p.stat().st_size>100_000:raise ValueError('configuration too large: '+rel)
    return p.read_bytes()
def load(root,rel):return json.loads(read(root,rel))
def validate_config(value):
    if not isinstance(value,dict) or set(value)!={'schema_version','project_mode','preset','guidance_profiles','execution'} or type(value['schema_version']) is not int or value['schema_version']!=1:raise ValueError('invalid automation configuration')
    if value['project_mode'] not in ('new','existing') or value['preset'] not in PRESETS or value['execution']!='explicit':raise ValueError('invalid automation mode/preset/execution')
    profiles=value['guidance_profiles']
    if not isinstance(profiles,list) or not all(isinstance(p,str) and p in engine.PROFILES for p in profiles) or len(set(profiles))!=len(profiles):raise ValueError('invalid guidance profiles')
    return value

def owned(root):
    path=engine.safe(root,MANIFEST)
    if not path.exists():return None
    value=load(root,MANIFEST)
    if not isinstance(value,dict) or set(value)!={'schema_version','files'} or type(value['schema_version']) is not int or value['schema_version']!=1 or not isinstance(value['files'],dict) or set(value['files'])!={CONFIG,GATES}:raise ValueError('invalid setup ownership manifest')
    for rel,digest in value['files'].items():
        if hashlib.sha256(read(root,rel)).hexdigest()!=digest:raise ValueError('setup file changed; preserve/reconcile manually: '+rel)
    return value

def configure(root,mode,preset,profiles,checks_file=None,apply=False):
    config=validate_config({'schema_version':1,'project_mode':mode,'preset':preset,'guidance_profiles':profiles,'execution':'explicit'})
    for name in profiles:
        if not engine.safe(root,f'.claude/framework/profiles/{name}.md').is_file():raise ValueError('guidance profile not available: '+name)
    old=owned(root)
    if old is None and any(engine.safe(root,rel).exists() for rel in (CONFIG,GATES)):raise ValueError('unowned setup configuration exists; preserve/review it manually')
    gates=load(root,checks_file) if checks_file else load(root,GATES) if old else {'gates':[]}
    engine.validate_gates(gates)
    # Validate combined names before writing: local additions may not replace shared gates silently.
    local=engine.safe(root,'.claude/framework.local.json')
    local_gates=engine.validate_gates(load(root,'.claude/framework.local.json')) if local.exists() else []
    names=[g['name'] for g in gates['gates']+local_gates]
    if len(set(names))!=len(names):raise ValueError('duplicate gate name across shared/local configuration')
    files={CONFIG:encoded(config),GATES:encoded(gates)}
    files[MANIFEST]=encoded({'schema_version':1,'files':{rel:hashlib.sha256(data).hexdigest() for rel,data in files.items()}})
    plan={rel:((read(root,rel) if engine.safe(root,rel).exists() else None),data) for rel,data in files.items()}
    result={'operation':'configure','applied':apply,'configuration':config,'workflow':PRESETS[preset],'paths':list(files),'checks':'CONFIGURED_NOT_RUN' if gates['gates'] or local_gates else 'NOT_CONFIGURED','gates':gates['gates']+local_gates,'next_prompt':'/project-kickoff <actual product goal>' if mode=='new' else '/codebase-onboarding <existing code scope>','limits':'Guidance selection is not confirmed product architecture. No hook/permission changes, installation, model or check execution.'}
    if apply:engine.apply(root,plan)
    return result

def rollback(root,apply=False):
    value=owned(root)
    if value is None:raise ValueError('no setup manifest; nothing owned to roll back')
    plan={rel:(read(root,rel),None) for rel in (*value['files'],MANIFEST)}
    if apply:engine.apply(root,plan)
    return {'operation':'rollback-setup','applied':apply,'paths':list(plan),'limits':'Only unchanged setup-owned automation/check configuration is removed. Native assets, project records and personal configuration are preserved.'}

def status(root):
    config=load(root,CONFIG) if engine.safe(root,CONFIG).exists() else None
    if config is not None:validate_config(config)
    gates=engine.project_gates(root)
    skills=sorted(p.parent.name for p in (root/'.claude/skills').glob('*/SKILL.md'))
    agents=sorted(p.stem for p in (root/'.claude/agents').glob('*.md'))
    settings=load(root,'.claude/settings.json') if engine.safe(root,'.claude/settings.json').exists() else {}
    engine.validate_settings_subset(settings)
    hooks=settings.get('hooks',{})
    ready=[]
    def item(name,value,detail):ready.append({'name':name,'status':value,'detail':detail})
    item('Workspace setup','CONFIGURED' if config else 'PENDING','Project-local choices only; no application decisions inferred.')
    item('Native skills','PRESENT' if skills else 'MISSING',skills)
    item('Read-only agents','PRESENT' if agents else 'MISSING',agents)
    item('Native hook registrations','PRESENT_NOT_LIVE_VERIFIED' if hooks else 'NOT_REGISTERED',sorted(hooks))
    item('Application checks','CONFIGURED_NOT_RUN' if gates else 'NOT_CONFIGURED',[g['name'] for g in gates])
    item('Application records','PRESENT_NOT_REVIEWED' if engine.safe(root,'docs/project/config.json').exists() else 'PENDING','Records/architecture require the appropriate kickoff or onboarding workflow.')
    item('Skill behavior','NOT_MEASURED_BY_READINESS','Use skill_lab.py scan; readiness never infers evaluation success.')
    return {'status':'INSPECTED_LOCAL','configuration':config,'readiness':ready,'next_prompt':'/codebase-onboarding <existing code scope>' if config and config['project_mode']=='existing' else '/project-kickoff <actual product goal>' if not engine.safe(root,'docs/project/config.json').exists() else '/project-status','limits':'Presence/configuration is not native activation, application success or production readiness.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',default='.')
    sub=p.add_subparsers(dest='command',required=True)
    c=sub.add_parser('configure');c.add_argument('--mode',choices=('new','existing'),required=True);c.add_argument('--preset',choices=tuple(PRESETS),default='solo');c.add_argument('--profiles',nargs='*',choices=engine.PROFILES,default=[]);c.add_argument('--checks-file');c.add_argument('--apply',action='store_true')
    sub.add_parser('status');c=sub.add_parser('rollback');c.add_argument('--apply',action='store_true')
    args=p.parse_args()
    try:
        root=engine.target_path(args.root)
        result=configure(root,args.mode,args.preset,args.profiles,args.checks_file,args.apply) if args.command=='configure' else status(root) if args.command=='status' else rollback(root,args.apply)
        print(json.dumps(result,indent=2));return 0
    except (ValueError,OSError,KeyError,TypeError) as exc:print('ERROR: '+str(exc),file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
