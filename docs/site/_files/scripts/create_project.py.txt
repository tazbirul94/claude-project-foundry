#!/usr/bin/env python3
"""Preview/create a clean project boilerplate in an existing empty directory; no Git mutations, network or installation actions."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode=True
_spec=importlib.util.spec_from_file_location('foundry_engine',Path(__file__).with_name('framework.py'))
engine=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(engine)
SOURCE=Path(__file__).resolve().parents[1]
_docs_spec=importlib.util.spec_from_file_location('foundry_docs',Path(__file__).with_name('docs.py'))
docs=importlib.util.module_from_spec(_docs_spec);_docs_spec.loader.exec_module(docs)


def encoded(value):
    return (json.dumps(value,indent=2,ensure_ascii=False)+'\n').encode()


def source_inventory():
    env=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
    def git(*args):
        return subprocess.run(['git','-c','core.fsmonitor=false',*args],cwd=SOURCE,env=env,capture_output=True,check=True,timeout=15).stdout
    top=Path(os.fsdecode(git('rev-parse','--show-toplevel')).strip()).resolve()
    if top!=SOURCE:raise ValueError('run the generator from a Foundry Git source checkout')
    tracked={os.fsdecode(x) for x in git('ls-files','--cached','-z').split(b'\0') if x}
    return tracked,git('rev-parse','HEAD').decode().strip(),bool(git('status','--porcelain=v1','--untracked-files=normal'))


def build(name, profiles, hooks):
    if not name or len(name)>120 or not any(c.isalnum() for c in name) or not all(c.isalnum() or c in ' ._-' for c in name):
        raise ValueError('name must be 1..120 letters/digits/spaces or ._-')
    if len(set(profiles))!=len(profiles) or any(x not in engine.PROFILES for x in profiles):
        raise ValueError('profiles must be unique supported guidance profiles')
    tracked,revision,dirty=source_inventory()
    def read(rel):
        if rel not in tracked:raise ValueError('required source file is not tracked: '+rel)
        return engine.safe(SOURCE,rel).read_bytes()
    files=engine.payload(profiles,hooks,tracked=tracked)
    config=json.loads(files['.claude/framework/config.json']);config['profiles']=[]
    files['.claude/framework/config.json']=encoded(config)
    files['.claude/framework/template.json']=encoded({'mode':'project-boilerplate','version':engine.VERSION,'project_config':'docs/project/config.json','available_profiles':profiles})
    if hooks:
        files['.claude/settings.json']=encoded({'hooks':{'SessionStart':[engine.session_start_entry()],'PreToolUse':[engine.path_guard_entry()]}})
    claude=read('templates/CLAUDE.md').decode().replace('# Claude Project Foundry','# Application engineering instructions',1)
    claude=claude.replace('Framework build history is under docs/framework/, not project state.','Framework origin is in docs/engineering/PROVENANCE.json; this state belongs to the application.')
    files['CLAUDE.md']=claude.encode()
    files['AGENTS.md']=read('templates/AGENTS.md')
    for doc in ('STATE.md','ROADMAP.md'):
        seed=read(f'.claude/framework/templates/project/{doc}.seed.md').decode()
        seed=seed.replace('This clone is a template','This workspace is a template')
        seed=seed.replace('Framework construction history: docs/framework/BUILD-STATE.md. It is not application progress.','Framework origin: docs/engineering/PROVENANCE.json. Source history is not application progress.')
        seed=seed.replace('Framework build roadmap is archived at docs/framework/BUILD-ROADMAP.md.','Framework origin is recorded in docs/engineering/PROVENANCE.json.')
        files[doc]=seed.encode()
        files[f'.claude/framework/templates/project/{doc}.seed.md']=seed.encode()
    files['.gitignore']=read('.gitignore')
    files['.gitattributes']=read('.gitattributes')
    for license_name in ('LICENSE','LICENSE.md','LICENSE.txt','NOTICE'):
        if license_name in tracked:files[license_name]=read(license_name)
    files['CHANGELOG.md']=b'# Changelog\n\n## Unreleased\n\nApplication implementation has not started. Record actual application changes here.\n'
    hook_note='SessionStart guidance and a narrow Read/Edit/Write guard are registered. Inspect their code/settings before workspace trust.' if hooks else 'No project hooks are registered. Native skills and agents are available without hooks.'
    files['README.md']=f'''# {name}

A fresh application workspace based on Claude Project Foundry. No backend stack, business source or accepted architecture has been generated.

## Start
Requires Claude Code and Python 3.10+ as its internal runtime. Open Claude here; routine work uses slash commands rather than helper files:
```sh
claude
```
Then describe the product, users, constraints and first acceptance criteria:
```text
/work Describe the application to build and its first usable slice.
```
That line is a prompt template, not actual product requirements. Required skill inputs can come from the conversation; missing material choices must be asked. {hook_note}

## Engineering workflow
[Workspace setup and daily workflow](docs/engineering/automation.md) · [Open the styled handbook](docs/site/index.html) · [Skill usage and input contracts](docs/engineering/README.md) · [Project records](docs/project/README.md)

```text
/bugfix Describe the broken behavior.
/qa Check the current change against its acceptance criteria.
/learn
/benchmark status
/claude-bootstrap doctor
```
Claude handles internal helpers, evidence and reports. Ask it to refresh the handbook after documentation changes. Open docs/site/index.html locally; no server or package install is needed.

Doctor checks local framework structure, not application correctness. Empty application gates remain NOT_CONFIGURED; Claude must inspect real project commands before configuring reviewed shared or personal checks. Source-bound review requires local Git history; resolve that through the actual requested workflow rather than invent evidence. No application CI, build or test result is preconfigured or claimed.

This README/CHANGELOG and root STATE/ROADMAP belong to your application. Framework maintenance history and its regression suite are not copied. This workspace has not been Git-initialized, connected to a remote, installed or published. Source revision/content provenance is recorded in docs/engineering/PROVENANCE.json. Manage future changes through your project's Git workflow; review upstream changes separately, never blindly overwrite project files.
'''.encode()
    files['docs/project/README.md']=b'''# Application records
Use project-kickoff to capture the actual product brief, confirmed choices, architecture and consequential ADRs. STATE/ROADMAP remain pristine until that step. No product decisions or application success are supplied by the boilerplate. Use codebase-onboarding instead when adopting existing source; preserve its decisions.
'''
    catalog=json.loads(read('docs/reference/catalog.json'))
    expected={Path(rel).parent.name for rel in files if rel.startswith('.claude/skills/') and rel.endswith('/SKILL.md')}
    actual=[entry['name'] for entry in catalog['skills']]
    if len(actual)!=len(set(actual)) or set(actual)!=expected:raise ValueError('source skill catalog and tracked native assets differ')
    rows=['# Skill usage and arguments','','Use /skill-name followed by ordinary task text. <value> denotes required information and [value] optional context; do not type brackets. Native argument-hint is guidance, not validation. Conditional inputs must be resolved before their action; a missing approval is never inferred from silence.','','| Skill | Usage |','|---|---|']
    for entry in catalog['skills']:
        skill=entry['name']
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',skill):raise ValueError('invalid skill catalog name')
        source=f'.claude/skills/{skill}/SKILL.md'
        if source not in files:raise ValueError('missing tracked skill: '+skill)
        rows.append(f'| [/{skill}](skills/{skill}.md) | {entry["argument_hint"]} |')
        table='| Input | Requirement | If omitted |\n|---|---|---|\n'+'\n'.join('| '+i['name']+' | '+i['required']+' | '+i['when_omitted']+' |' for i in entry['inputs'])
        files[f'docs/engineering/skills/{skill}.md']=(f'# /{skill}\n\n[Skill index](../README.md) · [Native instructions](../../../{source})\n\n## Inputs\n'+table+'\n\n**No arguments:** '+entry['no_arguments']+'\n\n## Examples\n```text\n'+entry['minimal_example']+'\n'+entry['full_example']+'\n```\n\nRequired information may come from inspected context. These are natural-language requests, not CLI flags. Inspect the linked native instructions for workflow, output, boundaries and direct procedures. Native invocation and semantic quality require actual verification; no results are supplied by this guide.\n').encode()
    rows += ['', '## Skill evaluation dashboard','Run `python3 .claude/framework/skill_lab.py scan --apply` and open `docs/skill-dashboard/index.html`. It inventories the actual local skills and separates structural inspection from imported observed evaluation results. Use `/framework-audit improvement SKILL_NAME` for the bounded candidate workflow. No model evaluation or automatic promotion is started by scanning. See [the skill lab procedure](../../.claude/framework/skill-improvement.md) and [result envelope](../../.claude/framework/templates/skill-evaluation.example.json) before importing results.','','## Available guidance',', '.join(profiles) if profiles else 'No stack profiles included.','Profiles are guidance, not installed stacks or confirmed architecture. All project selections start empty. Load only relevant profiles; add omitted guidance from the reviewed Foundry source when needed.','','## Evidence and updates','Application checks start NOT_CONFIGURED. Use the existing focused testing/review/collaboration skills; n8n integration needs verified target contracts and authorization before remote actions. No external MCP server/plugin is installed.','This distribution is application-owned, not a managed installation: uninstall/update commands are not an upgrade path. Review upstream changes from a separate Foundry source checkout and merge selected changes through project review. Git history, private/local settings, framework reports/research/tests and CI are not copied.','Provenance is in PROVENANCE.json. Content hashes are reference evidence, not signed attestations or an instruction to revert intentional customization.']
    rows += ['', '## Workspace setup and license','[Automation runbook](automation.md) explains new/existing setup, solo/team presets, shared gates and explicit execution. [Framework MIT license](../../.claude/framework/LICENSE.md) covers included Foundry assets; choose your application license separately.']
    files['docs/engineering/README.md']=('\n'.join(rows)+'\n').encode()
    files['docs/engineering/writing-docs.md']=files['.claude/framework/templates/documentation-guide.md']
    files['docs/engineering/automation.md']=files['.claude/framework/templates/automation-handbook.md']
    files.update(docs.bundle(files))
    # Closure checks apply only to Markdown links, not plain historical source pointers.
    for rel,data in files.items():
        if not rel.endswith('.md'):continue
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',data.decode()):
            if '://' in target or target.startswith('#'):continue
            target=target.split('#',1)[0]
            normalized=os.path.normpath(str(Path(rel).parent/target)).replace(os.sep,'/')
            if normalized.startswith('../') or normalized not in files:raise ValueError(f'exported link has no artifact: {rel}: {target}')
    files['docs/engineering/PROVENANCE.json']=encoded({'schema_version':1,'framework':'Claude Project Foundry','framework_version':engine.VERSION,'source_revision':revision,'source_worktree_dirty':dirty,'source_url':'https://github.com/tazbirul94/claude-project-foundry','available_profiles':profiles,'hooks_registered':hooks,'files_sha256':{rel:hashlib.sha256(data).hexdigest() for rel,data in sorted(files.items())},'limits':'Derived from working-tree bytes of tracked canonical source; no Git history/secrets/local settings copied. Not a signed attestation or application verification.'})
    return files


def create(args):
    root=engine.target_path(args.target)
    if any(root.iterdir()):raise ValueError('target must be empty; existing project/files refused')
    profiles=list(engine.PROFILES) if args.profiles is None else args.profiles
    files=build(args.name.strip(),profiles,args.hooks)
    for rel in files:engine.safe(root,rel)
    print(json.dumps({'operation':'create-boilerplate','mode':'apply' if args.apply else 'preview','target':str(root),'project':args.name.strip(),'file_count':len(files),'paths':sorted(files),'available_profiles':profiles,'application_checks':'NOT_CONFIGURED','architecture':'NOT_DECIDED'},indent=2))
    if args.apply:
        if any(root.iterdir()):raise ValueError('target changed; refuse existing content')
        engine.apply(root,{rel:(None,data) for rel,data in files.items()})
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--target',required=True,help='existing empty directory; never overwritten')
    p.add_argument('--name',required=True,help='application display name; not a product specification')
    p.add_argument('--profiles',nargs='*',choices=engine.PROFILES,default=None,help='available guidance only; default all, empty list includes none')
    p.add_argument('--hooks',action=argparse.BooleanOptionalAction,default=True,help='register source-template SessionStart/path guard; default enabled')
    p.add_argument('--apply',action='store_true',help='write the previewed boilerplate; default preview only')
    args=p.parse_args()
    try:return create(args)
    except (ValueError,OSError,KeyError,TypeError,subprocess.SubprocessError) as exc:
        print('ERROR: '+str(exc),file=sys.stderr);return 1


if __name__=='__main__':sys.exit(main())
