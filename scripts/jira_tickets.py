#!/usr/bin/env python3
"""Validate and render professional EN/DE Jira drafts locally. No credentials or network calls."""
import argparse
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urlsplit

KINDS={'epic','story','bug','task','subtask'}
COMMON={'id','kind','summary','context','outcome','in_scope','out_of_scope','acceptance_criteria','verification',
        'dependencies','assumptions','risks','parent','existing_parent','priority','assignee','labels','components','due_date'}
SPECIFIC={'epic':{'business_value','success_metrics'},'story':{'user_story'},
          'bug':{'reproduction_steps','expected','actual','environment','severity'},
          'task':{'deliverables'},'subtask':{'deliverables'}}
WORDS={
 'en':{'epic':'Epic','story':'Story','bug':'Bug','task':'Task','subtask':'Sub-task','context':'Context',
       'outcome':'Expected outcome','in_scope':'In scope','out_of_scope':'Out of scope','acceptance_criteria':'Acceptance criteria',
       'verification':'Verification / test plan','dependencies':'Dependencies','assumptions':'Assumptions / open decisions',
       'risks':'Risks','business_value':'Business value','success_metrics':'Success measures','user_story':'User story',
       'reproduction_steps':'Steps to reproduce','expected':'Expected behavior','actual':'Actual behavior','environment':'Environment',
       'severity':'Severity','deliverables':'Deliverables','priority':'Priority','assignee':'Assignee','labels':'Labels',
       'components':'Components','due_date':'Due date','parent':'Parent'},
 'de':{'epic':'Epic','story':'User Story','bug':'Fehler','task':'Aufgabe','subtask':'Unteraufgabe','context':'Kontext',
       'outcome':'Erwartetes Ergebnis','in_scope':'Im Umfang','out_of_scope':'Nicht im Umfang','acceptance_criteria':'Akzeptanzkriterien',
       'verification':'Verifikation / Testplan','dependencies':'Abhängigkeiten','assumptions':'Annahmen / offene Entscheidungen',
       'risks':'Risiken','business_value':'Geschäftlicher Nutzen','success_metrics':'Erfolgskriterien','user_story':'User Story',
       'reproduction_steps':'Schritte zur Reproduktion','expected':'Erwartetes Verhalten','actual':'Tatsächliches Verhalten',
       'environment':'Umgebung','severity':'Schweregrad','deliverables':'Lieferergebnisse','priority':'Priorität',
       'assignee':'Zuständige Person','labels':'Labels','components':'Komponenten','due_date':'Fälligkeitsdatum','parent':'Übergeordnetes Ticket'}}


def text(value, field):
    if not isinstance(value,str) or not value.strip() or len(value)>12000 or '\x00' in value:
        raise ValueError('nonempty bounded text required: '+field)
    if re.search(r'(?i)Bearer\s+\S+|(?:password|api[_-]?key|api[_-]?token|authorization|secret)\s*[:=]\s*\S+',value):
        raise ValueError('possible credential in draft; remove it from '+field)
    return value.strip()


def strings(value, field, required=False):
    if not isinstance(value,list) or len(value)>100 or (required and not value):
        raise ValueError('a bounded text list is required: '+field)
    return [text(x,field) for x in value]


def validate(value):
    if not isinstance(value,dict) or set(value)!={'schema_version','language','site','project_key','items'} or type(value.get('schema_version')) is not int or value.get('schema_version')!=1:
        raise ValueError('invalid draft envelope; credentials do not belong in drafts')
    if value['language'] not in WORDS:raise ValueError('choose language en or de explicitly')
    site=urlsplit(text(value['site'],'site'))
    if site.scheme!='https' or not site.hostname or site.username or site.password or site.query or site.fragment or site.path not in ('','/'):
        raise ValueError('site must be an HTTPS origin without credentials or URL parameters')
    if not re.fullmatch(r'[A-Z][A-Z0-9_]*',str(value['project_key'])):raise ValueError('invalid project key')
    if not isinstance(value['items'],list) or not 1<=len(value['items'])<=100:raise ValueError('provide 1..100 draft items')
    items={}
    for item in value['items']:
        if not isinstance(item,dict) or item.get('kind') not in KINDS:raise ValueError('unsupported draft kind')
        kind=item['kind']
        if set(item)-(COMMON|SPECIFIC[kind]):raise ValueError('unexpected item fields; use verified remote metadata separately')
        identifier=item.get('id','')
        if not isinstance(identifier,str) or not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,63}',identifier) or identifier in items:
            raise ValueError('draft ids must be unique safe local identifiers')
        for field in ('summary','context','outcome'):text(item.get(field),field)
        if len(item['summary'])>255:raise ValueError('summary exceeds 255 characters')
        for field in ('in_scope','acceptance_criteria','verification'):strings(item.get(field),field,True)
        for field in ('out_of_scope','dependencies','assumptions','risks','labels','components'):
            if field in item:strings(item[field],field)
        for field in ('priority','assignee','due_date'):
            if field in item:text(item[field],field)
        if item.get('parent') is not None and item.get('existing_parent') is not None:raise ValueError('choose one parent source')
        if item.get('parent') is not None:text(item['parent'],'parent')
        if item.get('existing_parent') is not None:
            parent=item['existing_parent']
            if not isinstance(parent,dict) or set(parent)!={'key','kind'} or parent['kind'] not in KINDS:
                raise ValueError('existing parent needs a verified key and kind')
            if not isinstance(parent['key'],str) or not re.fullmatch(r'[A-Z][A-Z0-9_]*-[1-9][0-9]*',parent['key']):raise ValueError('invalid parent key')
        if kind=='epic':
            text(item.get('business_value'),'business_value');strings(item.get('success_metrics'),'success_metrics',True)
        elif kind=='story':
            story=item.get('user_story')
            if not isinstance(story,dict) or set(story)!={'role','need','benefit'}:raise ValueError('story requires role, need and benefit')
            for k,v in story.items():text(v,'user_story.'+k)
        elif kind=='bug':
            strings(item.get('reproduction_steps'),'reproduction_steps',True)
            for field in ('expected','actual','environment','severity'):text(item.get(field),field)
        else:strings(item.get('deliverables'),'deliverables',True)
        items[identifier]=item
    ordered=[];visiting=set();done=set()
    def visit(identifier):
        if identifier in visiting:raise ValueError('cyclic draft hierarchy')
        if identifier in done:return
        visiting.add(identifier);item=items[identifier];parent=item.get('parent')
        if parent is not None:
            if parent not in items:raise ValueError('unknown draft parent')
            visit(parent);parent_kind=items[parent]['kind'];parent_key_project=value['project_key']
        elif item.get('existing_parent'):
            parent_kind=item['existing_parent']['kind'];parent_key_project=item['existing_parent']['key'].rsplit('-',1)[0]
        else:parent_kind=None;parent_key_project=None
        if item['kind']=='epic' and parent_kind is not None:raise ValueError('epic parent requires a separately verified custom hierarchy')
        if item['kind']=='subtask':
            if parent_kind not in ('story','bug','task'):raise ValueError('subtask requires a story, bug or task parent')
            if parent_key_project!=value['project_key']:raise ValueError('subtask must use its parent project')
        elif parent_kind is not None and parent_kind!='epic':raise ValueError('standard-level items require an epic parent or none')
        visiting.remove(identifier);done.add(identifier);ordered.append(item)
    for identifier in items:visit(identifier)
    return ordered


def render(value):
    ordered=validate(value);labels=WORDS[value['language']]
    title='Jira draft — review before publishing' if value['language']=='en' else 'Jira-Entwurf — vor der Veröffentlichung prüfen'
    parts=['# '+title,'',value['site']+' / '+value['project_key']]
    for item in ordered:
        parts += ['', '## '+labels[item['kind']]+': '+item['summary'], '', '`'+item['id']+'`']
        parent=item.get('parent') or (item.get('existing_parent') or {}).get('key')
        if parent:parts += ['', '**'+labels['parent']+':** '+parent]
        fields=['context','outcome','business_value','success_metrics','user_story','in_scope','out_of_scope',
                'reproduction_steps','expected','actual','environment','severity','deliverables','acceptance_criteria',
                'verification','dependencies','assumptions','risks','priority','assignee','labels','components','due_date']
        for field in fields:
            if field not in item:continue
            v=item[field]
            parts += ['', '### '+labels[field], '']
            if field=='user_story':
                parts.append(('As a {role}, I want {need}, so that {benefit}.' if value['language']=='en' else
                              'Als {role} möchte ich {need}, damit {benefit}.').format(**v))
            elif isinstance(v,list):
                parts += [('AC'+str(i)+': ' if field=='acceptance_criteria' else '- ')+line for i,line in enumerate(v,1)]
            else:parts.append(v)
    return '\n'.join(parts)+'\n'


def preferences_path():
    if sys.platform=='darwin':base=Path.home()/'Library/Application Support/Claude Project Foundry'
    elif os.name=='nt':base=Path(os.environ.get('APPDATA',str(Path.home()/'AppData/Roaming')))/'ClaudeProjectFoundry'
    else:base=Path(os.environ.get('XDG_CONFIG_HOME',str(Path.home()/'.config')))/'claude-project-foundry'
    return base/'jira-preferences.json'


def preference_file(path=None):
    path=Path(path) if path is not None else preferences_path()
    if any(p.is_symlink() for p in (path,*path.parents)):raise ValueError('symlink refused in user preference path')
    return path


def read_preferences(path=None):
    path=preference_file(path)
    if not path.exists():return None
    if not path.is_file() or path.stat().st_size>4096:raise ValueError('unsafe preference file')
    data=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data,dict) or set(data)!={'schema_version','language'} or (type(data['schema_version']) is not int or data['schema_version']!=1) or data['language'] not in WORDS:
        raise ValueError('invalid user language preferences')
    return data['language']


def remember_language(language,path=None):
    if language not in WORDS:raise ValueError('choose en or de')
    path=preference_file(path)
    if path.exists():read_preferences(path)
    path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    fd,name=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as stream:
            stream.write(json.dumps({'schema_version':1,'language':language},indent=2)+'\n')
        os.replace(name,path)
    finally:
        if os.path.exists(name):os.unlink(name)
    return language


def forget_language(path=None):
    path=preference_file(path)
    if path.exists():
        read_preferences(path);path.unlink()


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    commands=p.add_subparsers(dest='command',required=True)
    for name in ('check','render'):
        command=commands.add_parser(name);command.add_argument('--input',type=Path,required=True)
    command=commands.add_parser('preferences',help='read or explicitly remember/forget user language only')
    action=command.add_mutually_exclusive_group()
    action.add_argument('--remember',choices=('en','de'));action.add_argument('--forget',action='store_true')
    args=p.parse_args(argv)
    try:
        if args.command=='preferences':
            if args.remember:remember_language(args.remember)
            elif args.forget:forget_language()
            print(json.dumps({'language':read_preferences(),'scope':'current OS user only','credentials_stored':False}));return 0
        if args.input.is_symlink() or args.input.stat().st_size>1000000:raise ValueError('unsafe or oversized draft input')
        value=json.loads(args.input.read_text(encoding='utf-8'));ordered=validate(value)
        if args.command=='check':print(json.dumps({'status':'VALID_LOCAL_DRAFT','items':len(ordered),'creation_order':[i['id'] for i in ordered],
                                                 'limits':'No Jira connection, credential or remote schema validation; no issues created.'},indent=2))
        else:print(render(value),end='')
        return 0
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print('ERROR: '+str(exc),file=sys.stderr);return 1


if __name__=='__main__':sys.exit(main())
