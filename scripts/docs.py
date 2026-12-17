#!/usr/bin/env python3
"""Build a dependency-free static handbook from local Markdown. No server, network or deployment."""
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote, urlsplit
import argparse
import hashlib
import html
import json
import os
import posixpath
import re
import sys

ASSETS='.claude/framework/docs-assets/'
OUTPUT='docs/site/'
PRIVATE_LAB=('docs/project/skill-lab/artifacts/','docs/project/skill-lab/learning/')
BLOCKED={'.git','node_modules','.venv','__pycache__','CLAUDE.local.md','settings.local.json','framework.local.json','framework-manifest.json','review-evidence.json'}


def allowed(name):
    parts=PurePosixPath(name).parts
    return not any(name==prefix.rstrip('/') or name.startswith(prefix) for prefix in PRIVATE_LAB) and not any(x in BLOCKED or x=='.env' or x.startswith('.env.') for x in parts) and not name.startswith(OUTPUT)


def route(name,home):
    if name==home:return 'index.html'
    if name.startswith('docs/'):value=name[5:]
    elif name.startswith('.claude/'):value='runtime/'+name[8:]
    elif name.startswith('reports/'):value='evidence/'+name[8:]
    else:value='source/'+name
    return str(PurePosixPath(value).with_suffix('.html'))


def cells(line):
    out=[];current='';ticks=False;escaped=False
    for char in line.strip().strip('|'):
        if escaped:current+=char;escaped=False
        elif char=='\\':escaped=True
        elif char=='`':ticks=not ticks;current+=char
        elif char=='|' and not ticks:out.append(current.strip());current=''
        else:current+=char
    out.append(current.strip());return out


def slug(value,seen):
    value=re.sub(r'[^\w\- ]','',value.lower()).replace(' ','-')
    count=seen.get(value,0);seen[value]=count+1
    return value+('-'+str(count) if count else '')


def inline(text,link,depth=0):
    if depth>4:return html.escape(text)
    token=re.compile(r'`([^`]+)`|(!?)\[([^\]]*)\]\(([^)]+)\)')
    def plain(s):
        s=html.escape(s);s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
        return re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<em>\1</em>',s)
    out=[];last=0
    for m in token.finditer(text):
        out.append(plain(text[last:m.start()]))
        if m.group(1) is not None:out.append('<code>'+html.escape(m.group(1))+'</code>')
        else:
            image=m.group(2)=='!';label=m.group(3);url=link(m.group(4),image)
            if not url:out.append(html.escape(label))
            elif image:out.append('<img src="'+html.escape(url,quote=True)+'" alt="'+html.escape(label,quote=True)+'" loading="lazy">')
            else:out.append('<a href="'+html.escape(url,quote=True)+'">'+inline(label,link,depth+1)+'</a>')
        last=m.end()
    out.append(plain(text[last:]));return ''.join(out)


def markdown(text,link):
    lines=text.splitlines();out=[];toc=[];seen={};i=0
    def code(language,content):
        return '<div class="code-block"><div class="code-head"><span>'+html.escape(language or 'Code')+'</span><button class="copy" type="button" aria-label="Copy code">Copy</button></div><pre><code>'+html.escape(content)+'</code></pre></div>'
    while i<len(lines):
        line=lines[i]
        if not line.strip():i+=1;continue
        fence=re.match(r'^\s*```(.*)$',line)
        if fence:
            lang=fence.group(1).strip();i+=1;body=[]
            while i<len(lines) and not re.match(r'^\s*```\s*$',lines[i]):body.append(lines[i]);i+=1
            i+=1
            edges=[re.fullmatch(r'\s*(\w+)\[([^\]]+)\]\s*-->\s*(\w+)\[([^\]]+)\]\s*',x) for x in body[1:] if x.strip()]
            linear=lang=='mermaid' and body and body[0].strip()=='flowchart LR' and edges and all(edges) and all(edges[n].group(3)==edges[n+1].group(1) for n in range(len(edges)-1))
            if linear:
                labels=[edges[0].group(2)]+[edge.group(4) for edge in edges]
                out.append('<ol class="workflow-chain" aria-label="Workflow sequence">'+''.join('<li>'+html.escape(label)+'</li>' for label in labels)+'</ol>')
            else:out.append(code(lang,'\n'.join(body)))
            continue
        heading=re.match(r'^(#{1,6})\s+(.+?)\s*#*$',line)
        if heading:
            level=len(heading.group(1));title=heading.group(2);anchor=slug(title,seen)
            out.append(f'<h{level} id="{html.escape(anchor,quote=True)}">'+inline(title,link)+f'</h{level}>')
            if level==2:toc.append((anchor,re.sub(r'[`*_]','',title)))
            i+=1;continue
        if line.startswith('>'):
            content=[]
            while i<len(lines) and lines[i].startswith('>'):content.append(re.sub(r'^>\s?','',lines[i]));i+=1
            alert=re.match(r'^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]$',content[0])
            if alert:
                kind=alert.group(1).title();cl=' warning' if kind in ('Warning','Caution') else ''
                out.append('<aside class="callout'+cl+'"><strong>'+kind+'</strong><p>'+inline(' '.join(content[1:]),link)+'</p></aside>')
            else:out.append('<blockquote>'+inline(' '.join(content),link)+'</blockquote>')
            continue
        if i+1<len(lines) and '|' in line and all(re.fullmatch(r':?-{3,}:?',x) for x in cells(lines[i+1])):
            headers=cells(line);i+=2;rows=[]
            while i<len(lines) and '|' in lines[i] and lines[i].strip():rows.append(cells(lines[i]));i+=1
            out.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th scope="col">'+inline(x,link)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+inline(x,link)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>');continue
        bullet=re.match(r'^\s*(?:[-*+]\s+|\d+\.\s+)(.*)',line)
        if bullet:
            ordered=bool(re.match(r'^\s*\d+\.',line));tag='ol' if ordered else 'ul';items=[]
            pattern=r'^\s*\d+\.\s+(.*)' if ordered else r'^\s*[-*+]\s+(.*)'
            while i<len(lines):
                item=re.match(pattern,lines[i])
                if not item:break
                items.append('<li>'+inline(item.group(1),link)+'</li>');i+=1
            out.append('<'+tag+'>'+''.join(items)+'</'+tag+'>');continue
        if re.fullmatch(r'\s*[-*_]{3,}\s*',line):out.append('<hr>');i+=1;continue
        paragraph=[line];i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#{1,6}\s|>|```|\s*[-*+]\s|\s*\d+\.\s)',lines[i]) and not (i+1<len(lines) and '|' in lines[i] and re.match(r'^\s*\|?\s*:?-{3,}',lines[i+1])):
            paragraph.append(lines[i]);i+=1
        out.append('<p>'+inline(' '.join(paragraph),link)+'</p>')
    return '\n'.join(out),toc


def groups_for(files,home):
    if 'docs/reference/catalog.json' in files:
        catalog=json.loads(files['docs/reference/catalog.json'])
        return [('Start here',[home,'docs/everyday-work.md','docs/portable-toolkit.md','docs/prompt-library.md','docs/agentic-engineering.md','docs/automation-template.md','docs/boilerplate.md','docs/project-setup.md','docs/skill-usage.md','docs/skill-dashboard.md','docs/project-learning.md','docs/when-to-use-what.md']),('Workflow walkthrough',['docs/development-workflow.md','docs/git-delivery.md']),('Build and decide',['docs/sequential-delivery.md','docs/design-interview.md','docs/adr-guide.md','docs/testing-guide.md','docs/walkthroughs/bootstrap-example.md']),('Skills',[row['guide'] for row in catalog['skills']]),('Configuration',['docs/project-structure.md','docs/reference/native-mechanisms.md','docs/reference/configuration.md','docs/reference/helpers.md','docs/security.md']),('Review and evidence',['docs/verification.md','docs/reference/agents/eng-reviewer.md','docs/reference/agents/eng-planner.md',*[row['guide'] for row in catalog['agents'] if row['name'] not in ('eng-planner','eng-reviewer')],'docs/troubleshooting.md'])]
    skills=sorted(x for x in files if x.startswith('docs/engineering/skills/') and x.endswith('.md'))
    return [('Start here',[home,'docs/engineering/automation.md','docs/engineering/README.md','docs/engineering/writing-docs.md','docs/project/README.md']),('Skills',skills)]


def bundle(files,home=None,brand=None):
    home=home or ('docs/README.md' if 'docs/reference/catalog.json' in files else 'README.md')
    if home not in files:raise ValueError('documentation home missing: '+home)
    brand=brand or ('Claude Project Foundry' if 'docs/reference/catalog.json' in files else files[home].decode().splitlines()[0].lstrip('# '))
    groups=[(label,[x for x in paths if x in files]) for label,paths in groups_for(files,home)]
    output={OUTPUT+'assets/book.css':files[ASSETS+'book.css'],OUTPUT+'assets/book.js':files[ASSETS+'book.js']}
    queue=[p for _,paths in groups for p in paths];pages={};attachments={};pending=set(queue)
    def resolve(current,url):
        parsed=urlsplit(url)
        if parsed.scheme or parsed.netloc:return None
        path=unquote(parsed.path)
        target=posixpath.normpath(posixpath.join(posixpath.dirname(current),path)) if path else current
        if path.startswith('/'):target=path.lstrip('/')
        if target.startswith('../') or (not allowed(target) and target!=OUTPUT+'index.html'):raise ValueError('unsafe documentation link: '+url)
        return target,parsed.fragment
    def make_link(current,url,image=False):
        parsed=urlsplit(url)
        if parsed.scheme or parsed.netloc:
            return url if not image and parsed.scheme in ('http','https','mailto') else None
        target,fragment=resolve(current,url)
        if target=='docs/skill-dashboard/index.html':return quote(posixpath.relpath('../skill-dashboard/index.html',posixpath.dirname(route(current,home)) or '.'),safe='/')
        if target==OUTPUT+'index.html':return quote(posixpath.relpath('index.html',posixpath.dirname(route(current,home)) or '.'),safe='/')
        if target not in files:raise ValueError('documentation target missing: '+current+': '+url)
        if target.endswith('.md') and not image:
            if target not in pending:queue.append(target);pending.add(target)
            destination=route(target,home)
        else:
            suffix=PurePosixPath(target).suffix.lower()
            if image and suffix not in ('.png','.jpg','.jpeg','.svg','.webp','.gif'):return None
            destination='_files/'+target+('' if suffix in ('.png','.jpg','.jpeg','.svg','.webp','.gif','.pdf') else '.txt')
            attachments[OUTPUT+destination]=files[target]
        prefix=posixpath.relpath('.',posixpath.dirname(route(current,home)) or '.')
        return quote(posixpath.normpath(posixpath.join(prefix,destination)),safe='/')+('#'+quote(fragment,safe='-_') if fragment else '')
    while queue:
        name=queue.pop(0)
        if name in pages:continue
        text=files[name].decode('utf-8');rendered,toc=markdown(text,lambda url,image=False:make_link(name,url,image))
        title=next((x.lstrip('# ').strip() for x in text.splitlines() if x.startswith('# ')),PurePosixPath(name).stem)
        pages[name]={'title':title,'body':rendered,'toc':toc,'text':re.sub(r'\s+',' ',re.sub(r'[`#*\[\]()]',' ',text))[:2600]}
    search=[{'title':page['title'],'route':route(name,home),'text':page['text'],'context':name} for name,page in pages.items()]
    # The dashboard consumes the same rendered public pages; no second content source.
    handbook={'schema_version':1,'home':route(home,home),'groups':[
        {'label':label,'routes':[route(path,home) for path in paths]} for label,paths in groups],
        'pages':[{'route':route(name,home),'source':name,'title':page['title'],
                  'body':page['body'],'toc':page['toc'],'text':page['text']} for name,page in pages.items()]}
    output[OUTPUT+'assets/handbook.js']=('window.FOUNDRY_HANDBOOK = '+json.dumps(handbook,ensure_ascii=True).replace('<','\\u003c')+';\n').encode()
    unified='.claude/framework/dashboard-assets/workspace.js' in files

    output[OUTPUT+'assets/search.js']=('window.FOUNDRY_SEARCH = '+json.dumps(search,ensure_ascii=True).replace('<','\\u003c')+';\n').encode()
    for name,page in pages.items():
        dest=route(name,home);prefix=posixpath.relpath('.',posixpath.dirname(dest) or '.')+'/'
        nav=''
        for label,paths in groups:
            nav+='<details class="nav-group" open><summary>'+html.escape(label)+'</summary>'
            for path in paths:
                nav+='<a href="'+quote(prefix+route(path,home),safe='/')+'"'+(' aria-current="page"' if path==name else '')+'>'+html.escape(pages[path]['title'].replace('Claude Project Foundry handbook','Overview'))+'</a>'
            nav+='</details>'
        toc='<strong>On this page</strong>'+''.join('<a href="#'+html.escape(anchor,quote=True)+'">'+html.escape(label)+'</a>' for anchor,label in page['toc'])
        raw='_sources/'+dest+'.txt';output[OUTPUT+raw]=files[name]
        body=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; base-uri 'none'; object-src 'none'; form-action 'none'"><title>{html.escape(page['title'])} | {html.escape(brand)}</title><link rel="stylesheet" href="{prefix}assets/book.css"><script defer src="{prefix}assets/search.js"></script><script defer src="{prefix}assets/book.js"></script></head>
<body data-prefix="{prefix}" data-page-route="{html.escape(dest,quote=True)}" data-workspace="{(prefix+'../skill-dashboard/index.html') if unified else ''}"><a class="skip" href="#content">Skip to content</a><aside class="sidebar" id="sidebar"><a class="brand" href="{prefix}index.html">{html.escape(brand)}<small>Engineering handbook</small></a><a class="dashboard-return sidebar-return" href="{prefix}../skill-dashboard/index.html">Back to dashboard</a><nav aria-label="Documentation">{nav}</nav><div class="nav-footer">Source stays in Markdown.<br>Local checks and live behavior are separate.</div></aside><div class="shell"><header class="topbar"><button class="menu-button" id="menu" aria-controls="sidebar" aria-expanded="false">Menu</button><a class="dashboard-return topbar-return" href="{prefix}../skill-dashboard/index.html">Back to dashboard</a><span class="crumb">{html.escape(page['title'])}</span><div class="search-wrap"><label class="sr-only" for="search">Search the handbook</label><input id="search" type="search" placeholder="Search guides and skills…" autocomplete="off" aria-controls="search-results"><div class="search-results" id="search-results" role="region" aria-label="Search results" hidden></div></div></header><main class="layout"><article id="content" tabindex="-1">{page['body']}<footer class="page-foot"><span>Read the procedure. Verify the outcome.</span><a href="{quote(prefix+raw,safe='/')}">View Markdown source</a></footer></article><aside class="toc" aria-label="On this page">{toc}</aside></main></div><span class="sr-only" id="copy-status" role="status" aria-live="polite"></span><noscript>Search, copy and mobile navigation need JavaScript. All guide content remains readable.</noscript></body></html>'''
        output[OUTPUT+dest]=body.encode()
    output.update(attachments)
    manifest={'generator':'foundry-docs','schema_version':1,'pages':len(pages),'files':{name:hashlib.sha256(data).hexdigest() for name,data in sorted(output.items())}}
    output[OUTPUT+'manifest.json']=(json.dumps(manifest,indent=2)+'\n').encode()
    return output


def read_tree(root):
    files={};total=0
    for folder,dirs,names in os.walk(root,followlinks=False):
        here=Path(folder)
        dirs[:]=sorted(name for name in dirs if name not in BLOCKED and not (name.startswith('.') and name!='.claude') and not (here/name).is_symlink() and (here/name).relative_to(root).as_posix().rstrip('/') != OUTPUT.rstrip('/'))
        for name in sorted(names):
            p=here/name;rel=p.relative_to(root).as_posix()
            if not allowed(rel) or p.is_symlink():continue
            if p.suffix.lower() in ('.md','.json','.png','.svg','.jpg','.jpeg','.webp','.gif','.pdf','.py','.sh','.yml','.yaml','.txt','.sql','.toml','.css','.js','.example'):
                if p.stat().st_size>15_000_000:continue
                data=p.read_bytes();total+=len(data)
                if total>90_000_000:raise ValueError('documentation input too large; scope the source tree')
                files[rel]=data
    return files


def write(root,files,check=False):
    def safe_output(name):
        if not name.startswith(OUTPUT) or '..' in PurePosixPath(name).parts or PurePosixPath(name).is_absolute():raise ValueError('invalid managed documentation path')
        path=root/name
        for ancestor in [path,*path.parents]:
            if ancestor==root.parent:break
            if ancestor.is_symlink():raise ValueError('symlink output refused')
        return path
    manifest_path=safe_output(OUTPUT+'manifest.json')
    old=json.loads(manifest_path.read_text()) if manifest_path.exists() else {'files':{}}
    if not isinstance(old,dict) or not isinstance(old.get('files'),dict) or (manifest_path.exists() and (old.get('generator')!='foundry-docs' or old.get('schema_version')!=1)):raise ValueError('invalid docs manifest')
    for name,digest in old['files'].items():
        if not name.startswith(OUTPUT) or '..' in PurePosixPath(name).parts:raise ValueError('invalid managed documentation path')
        path=safe_output(name)
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('generated documentation was edited; preserve it before rebuilding: '+name)
    for name,data in files.items():
        path=safe_output(name)
        if path.exists() and name not in old['files'] and name!=OUTPUT+'manifest.json' and path.read_bytes()!=data:raise ValueError('unowned documentation collision: '+name)
    changed=[name for name,data in files.items() if not (root/name).is_file() or (root/name).read_bytes()!=data]
    obsolete=[name for name in old['files'] if name not in files and (root/name).exists()]
    if check:
        if changed or obsolete:raise ValueError('generated docs are stale; run the docs builder')
        return
    # Reuse the framework's reviewed per-file atomic/best-effort rollback engine.
    import importlib.util
    sys.dont_write_bytecode=True
    spec=importlib.util.spec_from_file_location('foundry_docs_engine',Path(__file__).with_name('framework.py'))
    engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
    plan={name:((root/name).read_bytes() if (root/name).exists() else None,data) for name,data in files.items() if name in changed}
    for name in obsolete:plan[name]=((root/name).read_bytes(),None)
    engine.apply(root,plan)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',default='.');p.add_argument('--check',action='store_true');args=p.parse_args()
    try:
        root=Path(args.root).absolute()
        if any(x.is_symlink() for x in [root,*root.parents]):raise ValueError('symlink root refused')
        root=root.resolve()
        if root in (Path('/'),Path.home()) or root.is_relative_to(Path.home()/'.claude') or not root.is_dir():raise ValueError('use a project directory, not a global/user configuration root')
        result=bundle(read_tree(root));write(root,result,args.check)
        print(json.dumps({'status':'CURRENT' if args.check else 'BUILT','pages':json.loads(result[OUTPUT+'manifest.json'])['pages'],'path':str(root/OUTPUT/'index.html'),'limits':'Restricted Markdown renderer; raw HTML escaped, no remote assets/deployment; unsupported Mermaid remains source.'},indent=2));return 0
    except (ValueError,OSError,KeyError,TypeError) as exc:print('ERROR: '+str(exc),file=sys.stderr);return 1


if __name__=='__main__':sys.exit(main())
