#!/usr/bin/env python3
"""Deterministic source checks, not a substitute for native or semantic validation."""
from pathlib import Path
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1]
def validate():
 errors=[]; counts={};names=set()
 for kind,pattern,allowed in [('skill','.claude/skills/*/SKILL.md',{'name','description','argument-hint','disable-model-invocation'}),('agent','.claude/agents/*.md',{'name','description','tools','model'})]:
  paths=list(ROOT.glob(pattern));counts[kind]=len(paths)
  expected={'git-strategy','ticket-branch','jira-product-owner','verify','ci-fix','worktree','learn','benchmark','foundry-update','bugfix','qa','orchestrate','work','claude-bootstrap','project-kickoff','design-interview','architecture-design','backend-scaffold','implement-change','codebase-onboarding','project-status','session-handover','iteration-review','resolve-conflicts','unit-testing','integration-testing','load-testing','performance-testing','n8n-workflow-integration','framework-audit'} if kind=='skill' else {'eng-planner','eng-reviewer','eng-backend','eng-frontend','eng-tester','eng-qa','eng-bugfix'}
  actual={p.parent.name if kind=='skill' else p.stem for p in paths}
  if actual!=expected:errors.append(f'{kind}: missing or unexpected component names')
  for p in paths:
   text=p.read_text(encoding='utf-8');parts=text.split('---',2)
   if len(parts)!=3 or parts[0].strip():errors.append(f'{p}: missing frontmatter');continue
   fields={}
   for line in parts[1].strip().splitlines():
    if ':' not in line:errors.append(f'{p}: invalid supported metadata line');continue
    key,value=line.split(':',1)
    if key in fields:errors.append(f'{p}: duplicate key')
    value=value.strip()
    if value.startswith('"'):
     try:value=json.loads(value)
     except ValueError:errors.append(f'{p}: invalid quoted metadata');value=''
    fields[key]=value
   if set(fields)-allowed or not fields.get('name') or not fields.get('description'):errors.append(f'{p}: invalid supported metadata')
   name=fields.get('name','')
   if kind=='skill':
    if not isinstance(name,str) or len(name)>64 or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) or name in ('synced','anthropic-skills'):errors.append(f'{p}: invalid skill name')
    description=fields.get('description','')
    if not isinstance(description,str) or not 1<=len(description)<=1024 or any(x in description for x in ('<','>')):errors.append(f'{p}: invalid skill description')
    if not isinstance(fields.get('argument-hint'),str) or not fields['argument-hint'].strip():errors.append(f'{p}: argument hint missing')
    if parts[2].count('$ARGUMENTS')!=1:errors.append(f'{p}: expected one full invocation binding')
    if len(parts[2].splitlines())>=500:errors.append(f'{p}: body exceeds authoring line recommendation')
    for heading in ('When to use','Inputs','Workflow','Output','Examples','Boundaries','References'):
     if '## '+heading+'\n' not in parts[2]:errors.append(f'{p}: missing project authoring section {heading}')
   if name in names:errors.append(f'{p}: duplicate name')
   names.add(name)
   if kind=='skill' and (fields.get('disable-model-invocation')!=('true' if name in ('framework-audit','claude-bootstrap') else 'false') or name!=p.parent.name):errors.append(f'{p}: skill contract')
   agent_tools='Read, Grep, Glob, Edit, Write, Bash' if name in ('eng-backend','eng-frontend','eng-tester','eng-bugfix') else 'Read, Grep, Glob, Bash' if name=='eng-qa' else 'Read, Grep, Glob'
   if kind=='agent' and (fields.get('tools')!=agent_tools or fields.get('model')!='inherit' or name!=p.stem):errors.append(f'{p}: agent contract')
   if len(text.encode())>4000:errors.append(f'{p}: context byte budget exceeded')
 if len((ROOT/'templates/CLAUDE.md').read_bytes())>1800:errors.append('generated CLAUDE byte budget exceeded')
 for p in ROOT.rglob('*.md'):
  if '.git' in p.parts or 'evidence' in p.parts:continue
  for url in re.findall(r'\[[^\]]+\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
   if '://' in url or url.startswith('#'):continue
   dest=p.parent/url.split('#')[0]
   if not dest.exists():errors.append(f'{p.relative_to(ROOT)}: missing link {url}')
 for p in list((ROOT/'.claude').rglob('*.json'))+list((ROOT/'integrations').rglob('*.json')):
  try:json.loads(p.read_text(encoding='utf-8'))
  except ValueError:errors.append(f'{p}: invalid JSON')
 # This fixture is intentionally broken and must not be used as evidence of suite failure.
 for name in ('init','onboard','feature','fix','refactor','architecture','migration','api','frontend','security','performance','upgrade','pr','release','incident','documentation'):
  p=ROOT/f'.claude/framework/workflows/{name}.md'
  if not p.exists():errors.append('missing workflow '+name)
  elif any(term not in p.read_text(encoding='utf-8') for term in ('Entry:','Artifacts:','Dependencies:','Gates:','Approval:','Recovery:','Completion:')):errors.append('incomplete workflow '+name)
 print(json.dumps({'status':'FAILED' if errors else 'PASS','counts':counts,'errors':errors,'limits':'static supported-subset checks; native validator and semantic review separate'},indent=2))
 return bool(errors)
if __name__=='__main__':sys.exit(validate())
