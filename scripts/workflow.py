#!/usr/bin/env python3
"""Local checkpoint/verification driver for an agent-led autonomous project workflow."""
import argparse
from contextlib import contextmanager
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('workflow_engine', BASE/'framework.py')
engine = importlib.util.module_from_spec(spec); spec.loader.exec_module(engine)
spec = importlib.util.spec_from_file_location('workflow_worktrees', BASE/'worktrees.py')
wt = importlib.util.module_from_spec(spec); spec.loader.exec_module(wt)


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2)+'\n').encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def safe_text(value):
    if not isinstance(value, str) or not value.strip() or len(value)>4000:
        raise ValueError('provide a nonempty sanitized summary of at most 4000 characters')
    if re.search(r'(?i)(?:password|secret|token|api[_-]?key)\s*[:=]\s*\S+|Bearer\s+\S+|sk-[A-Za-z0-9]{16,}', value):
        raise ValueError('possible secret in task/evidence; provide a sanitized summary')
    return value.strip()


def private(name):
    parts = Path(name).parts
    return (any(p in ('.ssh','.aws','.gnupg','node_modules','.venv','__pycache__') for p in parts)
            or Path(name).name in ('.env','credentials','id_rsa','id_ed25519','settings.local.json',
                                   'framework-manifest.json','framework.local.json','review-evidence.json')
            or (Path(name).name.startswith('.env.') and Path(name).name not in ('.env.example','.env.sample')))


def snapshot(root):
    branch = wt.git(root,'symbolic-ref','--quiet','--short','HEAD',allowed=(0,1)).stdout.decode().strip()
    head = wt.source_state(root)['head']
    if not head:
        raise ValueError('a committed base is required')
    names = wt.git(root,'ls-files','--cached','--others','--exclude-standard','-z').stdout.split(b'\0')
    files = {}; total = 0
    for raw in sorted(set(names)):
        if not raw: continue
        name = os.fsdecode(raw)
        if private(name):
            # Private contents are not read. Changed tracked private files block a reliable resume.
            if wt.git(root,'ls-files','--error-unmatch','--',name,allowed=(0,1)).returncode==0 and wt.git(root,'status','--porcelain=v1','--',name).stdout:
                raise ValueError('tracked private path changed; reconcile outside the workflow without exposing contents')
            continue
        path = root/name
        if path.is_symlink():
            files[name] = 'symlink:'+os.readlink(path)
        elif path.is_file():
            # Never follow a symlink ancestor into private/outside content.
            if any(p.is_symlink() for p in path.parents): raise ValueError('symlink ancestor in source')
            total += path.stat().st_size
            if path.stat().st_size>15_000_000 or total>150_000_000:
                raise ValueError('source snapshot too large; scope/ignore build artifacts first')
            files[name] = digest(path.read_bytes())
        elif path.is_dir():
            raise ValueError('submodule/directory entry needs explicit qualification')
        else:
            files[name] = 'DELETED'
    index = wt.git(root,'ls-files','--stage','-z').stdout
    return {'branch':branch or None,'head':head,'tree':digest(encoded(files)),'index':digest(index)}


def gates(root):
    values = engine.project_gates(root)
    for gate in values:
        safe_text(' '.join(gate['argv']))
        if any(re.fullmatch(r'(?i)--?(token|password|secret|api[-_]key)', arg) for arg in gate['argv']):
            raise ValueError('credential-bearing gate arguments require explicit reconciliation')
    return values, digest(encoded(values))


def inspect(root, task=None, acceptance=None, runtime='claude'):
    task=safe_text(task) if task is not None else None
    acceptance=[safe_text(x) for x in (acceptance or [])]
    manifests = []
    for name in ('pyproject.toml','package.json','go.mod','Cargo.toml','pom.xml','build.gradle','Makefile'):
        if (root/name).is_file() and not (root/name).is_symlink(): manifests.append(name)
    manifests += [p.name for p in root.glob('*.sln') if p.is_file()]
    configured, config_sha = gates(root)
    skills = {}
    for runtime_dir in ('.claude','.agents'):
        skills[runtime_dir] = sorted(p.parent.name for p in (root/runtime_dir/'skills').glob('*/SKILL.md'))
    return {'status':'PLAN','source':snapshot(root),'task':task,'acceptance':acceptance or [],
            'manifests':manifests,'configured_checks':[{'name':g['name'],'executable':g['argv'][0],
                                                     'blocking':g.get('blocking',True)} for g in configured],
            'gate_config_sha256':config_sha,'runtime':runtime,'available_skills':skills,
            'sequence':['inspect','select','implement small slices','targeted then full checks','review','at most two repairs','handoff'],
            'needs_input':([] if task else ['task'])+([] if acceptance else ['acceptance criteria'])+
                          ([] if configured else ['reviewed build/test gates; no fabricated default']),
            'limits':'Plan writes nothing. Manifest/skill presence is not installed-tool or native invocation proof. Hooks remain unchanged; no scaffold, install, agent, secret or remote action is launched.'}


def state_dir(root, identifier):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,63}',identifier): raise ValueError('invalid run id')
    gitdir = Path(os.fsdecode(wt.git(root,'rev-parse','--absolute-git-dir').stdout).strip()).resolve()
    path = gitdir/'foundry-workflow'/'runs'/identifier
    if any(p.is_symlink() for p in (path,*path.parents)): raise ValueError('symlink in run storage')
    return path


@contextmanager
def locked(path):
    path.mkdir(parents=True,exist_ok=True)
    lock = path/'lock'
    try:
        descriptor = os.open(lock, os.O_CREAT|os.O_EXCL|os.O_WRONLY, 0o600)
    except FileExistsError:
        raise ValueError('run is already being written; inspect interrupted/active owner before recovery')
    os.close(descriptor)
    try: yield
    finally: lock.unlink()


def load(path):
    file = path/'state.json'
    if file.is_symlink() or not file.is_file() or file.stat().st_size>200000:
        raise ValueError('missing or unsafe run state')
    data = json.loads(file.read_text())
    if data.get('schema_version')!=1: raise ValueError('unsupported run state')
    return data


def write(path, data):
    engine.atomic(path/'state.json',encoded(data))


def identity(root, data):
    current = snapshot(root)
    if current['branch']!=data['checkpoint']['branch'] or current['head']!=data['checkpoint']['head']:
        raise ValueError('branch/HEAD differs from checkpoint; inspect before starting a new/reconciled run')
    return current


def start(root, args):
    task = safe_text(args.task or ('Prepare existing project' if args.command=='setup' else ''))
    acceptance = [safe_text(x) for x in (args.acceptance or (['Configured baseline checks pass'] if args.command=='setup' else []))]
    if not acceptance: raise ValueError('acceptance criteria required before implementation')
    if args.execute and args.command!='setup':raise ValueError('use verify explicitly during implementation')
    plan = inspect(root,task,acceptance,args.runtime)
    plan['mode']=args.command
    if args.command=='setup':plan['sequence']=['inspect','select','prepare existing conventions','verify baseline','review','handoff']
    if not args.apply: return plan,0
    if not plan['source']['branch']: raise ValueError('a named task branch is required')
    path = state_dir(root,args.id)
    with locked(path):
        if (path/'state.json').exists():
            data = load(path)
            if data['task']!=task or data['acceptance']!=acceptance or data['mode']!=args.command:
                raise ValueError('run id already belongs to another request')
            if snapshot(root)!=data['checkpoint']: raise ValueError('existing run changed; use resume/checkpoint deliberately')
            return {'status':'UNCHANGED','run':data,'resume_command':resume_command(root,args.id)},2 if data['blockers'] else 0
        data = {'schema_version':1,'id':args.id,'mode':args.command,'runtime':args.runtime,'base_commit':plan['source']['head'],
                'task':task,'acceptance':acceptance,'completed_stages':['inspect'], 'checks':[], 'blockers':[],
                'repair_rounds':0,'repair_pending':False,'checkpoint':plan['source'],'gate_config_sha256':plan['gate_config_sha256'],
                'selected_capabilities':[],'review':None,'next_stage':'select'}
        write(path,data)
    if args.execute:
        if args.command!='setup': raise ValueError('use verify explicitly during implementation')
        checkpoint(root,args.id,'select','Existing conventions and configured baseline selected',[])
        checkpoint(root,args.id,'setup','Existing project retained; no scaffold or hook change required',[])
        return verify(root,args.id,'full',None,True)
    return {'status':'STARTED','run':data,'resume_command':resume_command(root,args.id)},0


def checkpoint(root, identifier, stage, summary, capabilities):
    summary = safe_text(summary)
    path = state_dir(root,identifier)
    with locked(path):
        data = load(path); current = identity(root,data)
        predecessor = 'inspect' if stage=='select' else 'select'
        if stage=='select' and data.get('repair_pending'):raise ValueError('checkpoint the actual repair, not another selection')
        if predecessor not in data['completed_stages']: raise ValueError('complete preceding stage first')
        if data['next_stage']=='blocked':raise ValueError('repair limit reached; preserve evidence and escalate')
        if stage in ('implement','setup') and data.get('repair_pending'):
            if data['repair_rounds']>=2:raise ValueError('repair limit reached; preserve evidence and escalate')
            data['repair_rounds']+=1;data['repair_pending']=False
        if stage not in ('select','implement','setup'): raise ValueError('unsupported checkpoint stage')
        if stage=='setup' and data['mode']!='setup': raise ValueError('setup checkpoint requires setup mode')
        if stage=='implement' and data['mode']!='implement': raise ValueError('implementation checkpoint requires implement mode')
        data['completed_stages']=[s for s in data['completed_stages'] if s not in ('verify','review','handoff')]
        data['checks']=[];data['review']=None
        data['checkpoint']=current;data['gate_config_sha256']=gates(root)[1]
        if stage not in data['completed_stages']:data['completed_stages'].append(stage)
        data['selected_capabilities']=[safe_text(x) for x in capabilities] or data['selected_capabilities']
        data['last_summary']=summary;data['blockers']=[];data['next_stage']='implement' if stage=='select' and data['mode']=='implement' else 'setup' if stage=='select' else 'verify'
        write(path,data)
    return {'status':'CHECKPOINTED','run':data},0


def verify(root, identifier, mode, selected, execute):
    path = state_dir(root,identifier)
    with locked(path) if execute else readonly():
        data = load(path); current = identity(root,data)
        if execute and data['next_stage']=='blocked':raise ValueError('repair limit reached; preserve evidence and escalate')
        if current!=data['checkpoint']: raise ValueError('source changed; checkpoint the implemented slice first')
        required = 'setup' if data['mode']=='setup' else 'implement'
        if required not in data['completed_stages']: raise ValueError('checkpoint the prepared/implemented slice first')
        configured, config_sha = gates(root)
        if mode=='full' and selected: raise ValueError('full mode cannot omit checks')
        if mode=='fast' and (not selected or set(selected)-{g['name'] for g in configured}): raise ValueError('fast mode requires actual configured check names')
        chosen = [g for g in configured if mode=='full' or g['name'] in selected]
        if not execute:return {'status':'PLAN','mode':mode,'checks':[g['name'] for g in chosen]},0
        results=[]
        for gate in chosen:
            try:
                p=subprocess.run(gate['argv'],cwd=root,capture_output=True,timeout=gate.get('timeout',60))
                result={'name':gate['name'],'exit_code':p.returncode,'status':'PASS' if p.returncode==0 else 'FAIL',
                        'output_sha256':digest(p.stdout+p.stderr),'blocking':gate.get('blocking',True)}
            except (OSError,subprocess.TimeoutExpired):
                result={'name':gate['name'],'exit_code':None,'status':'FAIL','blocking':gate.get('blocking',True)}
            results.append(result)
        after=snapshot(root)
        changed = after!=current or gates(root)[1]!=config_sha
        passed=bool(results) and not changed and all(r['status']=='PASS' or not r['blocking'] for r in results)
        data['completed_stages']=[s for s in data['completed_stages'] if s not in ('verify','review','handoff')]
        data['review']=None;data['checks']=results;data['last_check_mode']=mode
        data['blockers']=['source/config changed during verification'] if changed else [] if passed else ['verification failed' if results else 'checks NOT_CONFIGURED']
        # Do not silently adopt files changed by a check: resume must flag the mismatch.
        data['gate_config_sha256']=config_sha
        if mode=='full' and passed:data['completed_stages'].append('verify')
        data['repair_pending']=not passed and bool(results)
        data['next_stage']='review' if mode=='full' and passed else 'verify' if passed else 'blocked' if data['repair_rounds']>=2 and results else required
        write(path,data)
    return {'status':'PASS' if passed else 'BLOCKED','mode':mode,'run':data,'raw_output':'not persisted or printed; inspect safe diagnostics separately'},0 if passed else 2


@contextmanager
def readonly():
    yield


def review(root, identifier, findings, summary):
    path = state_dir(root,identifier)
    with locked(path):
        data=load(path)
        if snapshot(root)!=data['checkpoint'] or gates(root)[1]!=data['gate_config_sha256']:
            raise ValueError('review source/config does not match verified checkpoint')
        if 'verify' not in data['completed_stages']:raise ValueError('full verification required before review closure')
        if data['review'] is not None:raise ValueError('review already recorded; do not overwrite or reset its findings')
        data['review']={'findings':findings,'summary':safe_text(summary),'provenance':'agent-supplied review; not authenticated or independently executed by this helper'}
        if findings:
            if data['repair_rounds']>=2:
                data['blockers']=['repair limit reached; unresolved review findings'];data['next_stage']='blocked'
            else:
                data['repair_pending']=True;data['blockers']=['confirmed review findings require repair'];data['next_stage']='implement' if data['mode']=='implement' else 'setup'
        else:
            data['completed_stages'].append('review');data['blockers']=[];data['next_stage']='handoff'
        write(path,data)
    return {'status':'BLOCKED' if findings else 'REVIEW_RECORDED','run':data},2 if findings else 0


def resume_command(root, identifier):
    args=[sys.executable,str(Path(__file__).resolve()),'--target',str(root),'resume','--id',identifier]
    return subprocess.list2cmdline(args) if os.name=='nt' else shlex.join(args)


def resume(root, identifier):
    data=load(state_dir(root,identifier))
    match=snapshot(root)==data['checkpoint'] and gates(root)[1]==data['gate_config_sha256']
    return {'status':'RESUMABLE' if match else 'STALE','run':data,'resume_command':resume_command(root,identifier),
            'next_action':data['next_stage'] if match else 'Inspect differences; do not reset/stash or silently adopt them'},0 if match else 2


def handoff(root, identifier):
    path=state_dir(root,identifier)
    with locked(path):
        data=load(path)
        if snapshot(root)!=data['checkpoint'] or gates(root)[1]!=data['gate_config_sha256']:raise ValueError('stale checkpoint; cannot produce current-source handoff')
        outcome='VERIFIED_LOCAL' if 'review' in data['completed_stages'] and not data['blockers'] else 'INCOMPLETE'
        if outcome=='VERIFIED_LOCAL':
            if 'handoff' not in data['completed_stages']:data['completed_stages'].append('handoff')
            data['next_stage']='complete'
        text='# Workflow handoff\n\n'+json.dumps({k:data[k] for k in ('id','base_commit','task','acceptance','checkpoint','completed_stages','checks','blockers','review','repair_rounds','next_stage')},indent=2)+'\n\nOutcome: '+outcome+'\n\nResume: '+resume_command(root,identifier)+'\n'
        engine.atomic(path/'handoff.md',text.encode())
        write(path,data)
    return {'status':outcome,'handoff':str(path/'handoff.md'),'state_path':str(path/'state.json'),'resume_command':resume_command(root,identifier)},0 if outcome=='VERIFIED_LOCAL' else 2


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--target',default='.')
    subs=p.add_subparsers(dest='command',required=True)
    for name in ('plan','setup','implement'):
        c=subs.add_parser(name);c.add_argument('--id',default='current');c.add_argument('--task');c.add_argument('--acceptance',action='append');c.add_argument('--runtime',choices=('claude','codex'),default='claude')
        if name!='plan':c.add_argument('--apply',action='store_true');c.add_argument('--execute',action='store_true')
    for name in ('resume','checkpoint','verify','review','handoff'):
        c=subs.add_parser(name);c.add_argument('--id',required=True)
        if name=='checkpoint':c.add_argument('--stage',choices=('select','setup','implement'),required=True);c.add_argument('--summary',required=True);c.add_argument('--capability',action='append',default=[])
        if name=='verify':c.add_argument('--mode',choices=('fast','full'),default='full');c.add_argument('--checks',nargs='+');c.add_argument('--execute',action='store_true')
        if name=='review':c.add_argument('--findings',type=int,required=True);c.add_argument('--summary',required=True)
    args=p.parse_args(argv)
    try:
        root=wt.root_path(args.target)
        if args.command=='plan':result,code=inspect(root,args.task,args.acceptance,args.runtime),0
        elif args.command in ('setup','implement'):result,code=start(root,args)
        elif args.command=='checkpoint':result,code=checkpoint(root,args.id,args.stage,args.summary,args.capability)
        elif args.command=='verify':result,code=verify(root,args.id,args.mode,args.checks,args.execute)
        elif args.command=='review':
            if args.findings<0:raise ValueError('findings must be nonnegative')
            result,code=review(root,args.id,args.findings,args.summary)
        elif args.command=='resume':result,code=resume(root,args.id)
        else:result,code=handoff(root,args.id)
        print(json.dumps(result,indent=2));return code
    except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as exc:
        print('ERROR: '+str(exc),file=sys.stderr);return 1


if __name__=='__main__':
    sys.exit(main())
