/* One local workspace for tools and generated public documentation. No fetch or model calls. */
(() => {
 'use strict';
 const data=window.FOUNDRY_HANDBOOK;
 const pages=new Map((data?.pages||[]).map(page=>[page.route,page]));
 const groups=data?.groups||[];
 const panel=document.getElementById('guide-detail'),list=document.getElementById('guide-list');
 const search=document.getElementById('guide-search'),categories=document.getElementById('guide-categories');
 const nav=document.getElementById('dashboard-nav'),rail=document.querySelector('.rail'),toggle=document.querySelector('.menu-toggle');
 const site=new URL('../site/',location.href),app=new URL('index.html',location.href);
 const byPath=new Map([...pages.values()].map(page=>[new URL(page.route,site).pathname,page.route]));
 const make=(tag,text,cls)=>{const node=document.createElement(tag);if(text!==undefined)node.textContent=text;if(cls)node.className=cls;return node;};
 let routing=false,activePage=null;
 const routeFor=(route,section='')=>'handbook/'+encodeURIComponent(route)+(section?'?section='+encodeURIComponent(section):'');
 function closeMenu(){rail.classList.remove('menu-open');toggle.setAttribute('aria-expanded','false');}
 function selectNav(hash){
  for(const a of nav.querySelectorAll('a')){const active=a.hash==='#'+hash;if(active){a.setAttribute('aria-current','page');for(let p=a.parentElement;p&&p!==nav;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;}else a.removeAttribute('aria-current');}
 }
 function updateHash(hash,push=true){if(location.hash==='#'+hash)return;try{history[push?'pushState':'replaceState'](null,'','#'+hash);}catch{location.hash=hash;}}
 function groupFor(route){return groups.find(group=>group.routes.includes(route))||{label:'Related guidance',routes:[route,...pages.keys()].slice(0,20)};}
 function renderList(rows,current){
  list.replaceChildren();
  for(const page of rows){const button=make('button');button.type='button';button.dataset.document=page.route;button.setAttribute('aria-pressed',String(page.route===current));button.append(make('span','Guide','guide-kind'),make('strong',page.title));button.onclick=()=>go(routeFor(page.route),true,true);list.append(button);}
  if(!rows.length)list.append(make('p','No guide found. Try a topic or skill name.','empty-guides'));
 }
 function rewriteLink(raw,page,image=false){
  const url=new URL(raw,new URL(page.route,site));
  if(byPath.has(url.pathname)&&url.protocol===site.protocol&&url.host===site.host)return {href:'#'+routeFor(byPath.get(url.pathname),decodeURIComponent(url.hash.slice(1))),route:byPath.get(url.pathname),section:decodeURIComponent(url.hash.slice(1))};
  if(url.pathname===app.pathname&&url.protocol===app.protocol&&url.host===app.host)return {href:url.hash||'#guide'};
  if(url.protocol===site.protocol&&url.host===site.host&&url.pathname.startsWith(site.pathname))return {href:url.href};
  if(!image&&['https:','http:','mailto:'].includes(url.protocol))return {href:url.href,external:true};
  return null;
 }
 // Public Markdown is escaped by the builder. Keep a second narrow DOM allowlist
 // at this integration boundary so a generated data file cannot add active markup.
 const tags=new Set(['P','H1','H2','H3','H4','H5','H6','STRONG','EM','CODE','PRE','DIV','SPAN','OL','UL','LI','A','IMG','TABLE','THEAD','TBODY','TR','TH','TD','ASIDE','BLOCKQUOTE','HR','BUTTON','BR']);
 function safeNode(source,page){
  if(source.nodeType===Node.TEXT_NODE)return document.createTextNode(source.textContent);
  if(source.nodeType!==Node.ELEMENT_NODE||!tags.has(source.tagName))return document.createDocumentFragment();
  const node=document.createElement(source.tagName.toLowerCase());
  for(const name of ['class','title','alt','scope','aria-label'])if(source.hasAttribute(name))node.setAttribute(name,source.getAttribute(name));
  if(source.id)node.id='hb-'+source.id;
  if(source.tagName==='BUTTON'){node.type='button';if(!source.classList.contains('copy'))node.disabled=true;}
  if(source.tagName==='IMG'){
   const link=rewriteLink(source.getAttribute('src')||'',page,true);if(!link)return document.createDocumentFragment();node.src=link.href;node.loading='lazy';
  }
  if(source.tagName==='A'){
   const link=rewriteLink(source.getAttribute('href')||'',page);if(link){node.href=link.href;if(link.external){node.target='_blank';node.rel='noopener noreferrer';}}
  }
  for(const child of source.childNodes)node.append(safeNode(child,page));return node;
 }
 function addContents(host,page){
  if(!page.toc?.length)return;
  const contents=make('details',undefined,'page-contents');contents.append(make('summary','On this page'));const links=make('nav');links.setAttribute('aria-label','On this page');
  for(const [anchor,title] of page.toc){const a=make('a',title);a.href='#'+routeFor(page.route,anchor);links.append(a);}contents.append(links);host.append(contents);
 }
 function showPage(route,section='',focus=false){
  const page=pages.get(route);document.body.classList.add('reading-guide');activePage=route;
  search.placeholder='Search all guides and reference pages';categories.hidden=true;
  panel.replaceChildren();panel.tabIndex=-1;
  const group=groupFor(route);panel.append(make('p','Workspace / '+group.label,'guide-kind'),make('h2',page?.title||'Guide unavailable'));
  if(!page){panel.append(make('p','Regenerate the local documentation to make this guide available. Your tools and prompts remain accessible from Work.'));renderList([...pages.values()].slice(0,20),null);return;}
  renderList(group.routes.map(r=>pages.get(r)).filter(Boolean),route);addContents(panel,page);
  const body=make('div',undefined,'handbook-body');
  const parsed=new DOMParser().parseFromString(page.body,'text/html');
  for(const child of parsed.body.childNodes){if(child.nodeType===Node.ELEMENT_NODE&&child.tagName==='H1')continue;body.append(safeNode(child,page));}
  panel.append(body);
  const footer=make('div',undefined,'guide-page-actions');const overview=make('button','All tools & prompts');overview.type='button';overview.onclick=()=>go('guide');footer.append(overview);
  const raw=make('a','Markdown source');raw.href=new URL('_sources/'+route+'.txt',site).href;footer.append(raw);panel.append(footer);
  document.getElementById('guide-status').textContent=group.label+' · '+group.routes.length+' guides';
  selectNav(routeFor(route));closeMenu();
  if(section){const heading=document.getElementById('hb-'+section);if(heading){heading.tabIndex=-1;heading.focus({preventScroll:true});heading.scrollIntoView({block:'start'});}}
  else if(focus){panel.focus({preventScroll:true});panel.scrollIntoView({block:'start'});}
 }
 function go(hash,push=true,focus=false){
  routing=true;
  try{
   const aliases={'git-delivery':routeFor('git-delivery.html'),'learning-workflow':routeFor('project-learning.html'),'documentation':routeFor(data?.home||'index.html')};
   hash=aliases[hash]||hash;updateHash(hash,push);
   if(hash.startsWith('handbook/')){
    const [encoded,anchor='']=hash.slice(9).split('?section=');showPage(decodeURIComponent(encoded),decodeURIComponent(anchor),focus);
   }else{
    activePage=null;document.body.classList.remove('reading-guide');categories.hidden=false;search.placeholder='Search tasks, tools and prompts';
    if(hash==='maintenance'||hash.startsWith('skill=')){document.getElementById('maintenance').open=true;document.getElementById('maintenance').scrollIntoView();}
    else{window.dispatchEvent(new CustomEvent('foundry:navigate',{detail:{id:hash,category:hash==='skills'?'Skills':'All'}}));if(focus)panel.focus({preventScroll:true});document.getElementById('guide').scrollIntoView({block:'start'});}
    selectNav(hash.startsWith('skill=')?'maintenance':hash);closeMenu();
   }
  }catch{panel.replaceChildren(make('h2','That workspace link is invalid'),make('p','Choose a topic from the navigation to continue.'));}
  finally{routing=false;}
 }
 const guideNav=document.getElementById('workspace-guides');
 if(pages.size){
  const root=make('details',undefined,'workspace-group');root.dataset.navKey='guides';root.append(make('summary','Guides & reference'));
  for(const [index,group] of groups.entries()){
   const section=make('details',undefined,'workspace-subgroup');section.dataset.navKey='guides-'+index;section.append(make('summary',group.label));
   for(const route of group.routes){const page=pages.get(route);if(!page)continue;const a=make('a',page.title);a.href='#'+routeFor(route);section.append(a);}root.append(section);
  }guideNav.append(root);
  const button=make('button','Guides');button.type='button';button.onclick=()=>go('documentation');categories.append(button);
 }
 function restoreNavigation(){
  let saved={};try{saved=JSON.parse(localStorage.getItem('foundry.workspace.navigation')||'{}');}catch{}
  for(const section of nav.querySelectorAll('details[data-nav-key]')){
   if(typeof saved[section.dataset.navKey]==='boolean')section.open=saved[section.dataset.navKey];
   section.addEventListener('toggle',()=>{try{const state={};for(const group of nav.querySelectorAll('details[data-nav-key]'))state[group.dataset.navKey]=group.open;localStorage.setItem('foundry.workspace.navigation',JSON.stringify(state));}catch{}});
  }
 }restoreNavigation();
 nav.addEventListener('click',event=>{const a=event.target.closest('a');if(a?.hash){event.preventDefault();go(a.hash.slice(1),true,matchMedia('(max-width:960px)').matches);}});
 panel.addEventListener('click',event=>{
  const a=event.target.closest('a');if(a&&a.getAttribute('href')?.startsWith('#')){event.preventDefault();go(a.hash.slice(1),true,true);}
  const button=event.target.closest('button.copy');if(button){
   const code=button.closest('.code-block')?.querySelector('pre code');if(!code)return;
   if(navigator.clipboard?.writeText)navigator.clipboard.writeText(code.textContent).then(()=>{button.textContent='Copied';}).catch(()=>selectCode(code,button));else selectCode(code,button);
  }
 });
 function selectCode(code,button){const range=document.createRange();range.selectNodeContents(code);const selected=getSelection();selected.removeAllRanges();selected.addRange(range);button.textContent='Selected';document.getElementById('notice').textContent='Press Control or Command plus C to copy the selected code.';}
 search.addEventListener('input',event=>{
  if(!document.body.classList.contains('reading-guide'))return;
  event.stopImmediatePropagation();const query=search.value.toLowerCase().trim();const rows=[...pages.values()].filter(p=>[p.title,p.text].join(' ').toLowerCase().includes(query)).slice(0,40);renderList(rows,activePage);document.getElementById('guide-status').textContent=rows.length+' matching guides';
 },true);
 document.addEventListener('foundry:guide',event=>{
  activePage=null;categories.hidden=false;search.placeholder='Search tasks, tools and prompts';
  if(!routing){updateHash(event.detail);selectNav(event.detail);}
 });
 toggle.addEventListener('click',()=>{const open=rail.classList.toggle('menu-open');toggle.setAttribute('aria-expanded',String(open));});
 document.addEventListener('keydown',event=>{if(event.key==='Escape'&&rail.classList.contains('menu-open')){closeMenu();toggle.focus();}if(event.key==='/'&&!['INPUT','TEXTAREA'].includes(document.activeElement.tagName)){event.preventDefault();search.focus();}});
 window.addEventListener('hashchange',()=>go(location.hash.slice(1),false));
 if(location.hash)go(location.hash.slice(1),false);else selectNav('guide');
 document.body.classList.add('workspace-ready');
})();
