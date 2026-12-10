#!/usr/bin/env node
// Optional local-browser QA: built-in Node modules + an already-installed Chrome. Never installs/deploys.
import {spawn} from 'node:child_process';
import {mkdtemp, mkdir, writeFile, rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {resolve, join} from 'node:path';
import {pathToFileURL} from 'node:url';
const [entryArg='docs/skill-dashboard/index.html', evidenceArg='reports/evidence/skill-dashboard-browser', chromeArg='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']=process.argv.slice(2);
const entry=resolve(entryArg), evidence=resolve(evidenceArg), profile=await mkdtemp(join(tmpdir(),'foundry-lab-browser-'));
await mkdir(evidence,{recursive:true});
const browser=spawn(chromeArg,['--headless=new','--remote-debugging-pipe','--no-first-run','--disable-sync','--disable-background-networking','--disable-component-update','--disable-default-apps','--no-default-browser-check','--user-data-dir='+profile],{stdio:['ignore','pipe','pipe','pipe','pipe']});
let counter=0,buffer='',session,exceptions=[];const pending=new Map();
browser.on('error',error=>{for(const {reject} of pending.values())reject(error);pending.clear();});
browser.stdio[4].on('data',chunk=>{
 buffer+=chunk.toString();let end;
 while((end=buffer.indexOf('\0'))>=0){const raw=buffer.slice(0,end);buffer=buffer.slice(end+1);if(!raw)continue;const message=JSON.parse(raw);
  if(message.method==='Runtime.exceptionThrown')exceptions.push(message.params.exceptionDetails.text);
  if(message.id&&pending.has(message.id)){const {resolve,reject,timer}=pending.get(message.id);clearTimeout(timer);pending.delete(message.id);message.error?reject(Error(JSON.stringify(message.error))):resolve(message.result);}
 }
});
function call(method,params={},sessionId=session){return new Promise((resolve,reject)=>{const id=++counter;const timer=setTimeout(()=>{pending.delete(id);reject(Error('CDP timeout: '+method));},15000);pending.set(id,{resolve,reject,timer});browser.stdio[3].write(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})})+'\0');});}
async function evaluate(expression){const result=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(result.exceptionDetails)throw Error(result.exceptionDetails.exception?.description||result.exceptionDetails.text);return result.result.value;}
async function ready(){for(let i=0;i<80;i++){if(await evaluate("document.readyState === 'complete' && document.body.classList.contains('workspace-ready')"))return;await new Promise(r=>setTimeout(r,80));}throw Error('Document or local script did not load');}
function assert(value,message){if(!value)throw Error(message);}
const checks=[];
try{
 const version=await call('Browser.getVersion',{},null);
 const target=await call('Target.createTarget',{url:'about:blank'},null);session=(await call('Target.attachToTarget',{targetId:target.targetId,flatten:true},null)).sessionId;
 await call('Page.enable');await call('Runtime.enable');
 const entryURL=/^https?:/.test(entryArg)?new URL(entryArg).href:pathToFileURL(entry).href;
 if(/^https?:/.test(entryArg)&&!['localhost','127.0.0.1','[::1]'].includes(new URL(entryURL).hostname))throw Error('Browser QA accepts only local workspace servers.');
 for(const width of [320,390,768,1024,1440]){
  await call('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:width<600});
  await call('Page.navigate',{url:entryURL});await ready();
  assert(await evaluate("document.documentElement.scrollWidth<=innerWidth && !document.getElementById('maintenance').open"),'Initial responsive workspace '+width);
  assert(await evaluate("window.FOUNDRY_HANDBOOK.pages.length>10 && document.querySelectorAll('.workspace-group').length>=3"),'Shared documentation and clustered navigation');
  await evaluate("document.querySelector('#dashboard-nav a[href=\"#git-delivery\"]').click()");
  assert(await evaluate("document.body.classList.contains('reading-guide') && document.querySelector('#guide-detail h2').textContent.includes('Git') && location.pathname.endsWith('/skill-dashboard/index.html') && document.querySelector('.handbook-body')"),'Git guide stays in dashboard '+width);
  assert(await evaluate('document.documentElement.scrollWidth<=innerWidth'),'Guide responsive layout '+width);
  if(width===390||width===1440){const shot=await call('Page.captureScreenshot',{format:'png'});await writeFile(join(evidence,'guide-'+width+'.png'),Buffer.from(shot.data,'base64'));}
  await evaluate("document.querySelector('#guide-search').value='acceptance criteria';document.querySelector('#guide-search').dispatchEvent(new Event('input'))");
  assert(await evaluate("document.querySelectorAll('#guide-list [data-document]').length>0 && document.body.classList.contains('reading-guide')"),'Document search preserves unified pane');
  await evaluate("document.querySelector('#dashboard-nav a[href=\"#skills\"]').click()");
  assert(await evaluate("!document.body.classList.contains('reading-guide') && document.querySelector('#guide-categories').hidden===false && [...document.querySelectorAll('#guide-list [data-recipe]')].some(b=>b.dataset.recipe==='ticket-branch')"),'Return to native skills '+width);
  await evaluate("document.querySelector('#guide-list [data-recipe=\"ticket-branch\"]').click();document.querySelector('#guide-detail a').click()");
  for(let i=0;i<30;i++){if(await evaluate("document.body.classList.contains('reading-guide')"))break;await new Promise(r=>setTimeout(r,20));}
  assert(await evaluate("document.body.classList.contains('reading-guide') && location.pathname.endsWith('/skill-dashboard/index.html') && document.querySelector('#guide-detail h2').textContent.includes('ticket-branch')"),'Detailed skill instructions integrated '+width);
  if(width<=960){
   await evaluate("document.querySelector('.menu-toggle').click()");assert(await evaluate("document.querySelector('.menu-toggle').getAttribute('aria-expanded')==='true'"),'Mobile menu expands');
   await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape'});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape'});
   assert(await evaluate("document.querySelector('.menu-toggle').getAttribute('aria-expanded')==='false'"),'Escape closes mobile menu');
  }
  await evaluate("document.querySelector('#dashboard-nav a[href=\"#development-workflow\"]').click();scrollTo(0,0)");
  assert(await evaluate('document.documentElement.scrollWidth<=innerWidth'),'Native workflow responsive '+width);
  if(width===390||width===1440){const shot=await call('Page.captureScreenshot',{format:'png'});await writeFile(join(evidence,'workspace-'+width+'.png'),Buffer.from(shot.data,'base64'));}
  checks.push(width+'px: tools, inline guides, search, detailed skill instructions, mobile controls and no horizontal page overflow');
 }
 // Unselected navigation clusters remember an explicit expansion choice.
 await evaluate("document.querySelector('[data-nav-key=improve]').open=true");
 await new Promise(r=>setTimeout(r,40));await call('Page.reload');await ready();
 assert(await evaluate("document.querySelector('[data-nav-key=improve]').open"),'Navigation expansion preference');checks.push('Collapsible navigation preserves the user expansion choice when storage is available');
 // An old reader bookmark must enter the same workspace and preserve its section.
 const oldURL=new URL('../site/reference/skills/work.html#inputs',entryURL).href;
 await call('Page.navigate',{url:oldURL});
 for(let i=0;i<100;i++){if(await evaluate("location.pathname.endsWith('/skill-dashboard/index.html') && location.hash.includes('reference%2Fskills%2Fwork.html') && document.getElementById('hb-inputs')!==null"))break;await new Promise(r=>setTimeout(r,40));}
 await ready();
 assert(await evaluate("location.pathname.endsWith('/skill-dashboard/index.html') && location.hash.includes('reference%2Fskills%2Fwork.html') && document.getElementById('hb-inputs')!==null"),'Legacy page/anchor integration: '+JSON.stringify(await evaluate("({url:location.href,workspace:document.body.dataset.workspace,heading:document.querySelector('#guide-detail h2')?.textContent})")));checks.push('Existing handbook bookmarks enter the same shell and preserve section anchors');
 const before=await evaluate('location.hash');
 await evaluate("document.querySelector('#dashboard-nav a[href=\"#git-delivery\"]').click()");
 await evaluate('history.back()');
 for(let i=0;i<40;i++){if(await evaluate('location.hash')===before)break;await new Promise(r=>setTimeout(r,20));}
 assert(await evaluate('location.hash')===before,'Browser back preserves page selection');checks.push('Back navigation restores selected guide');
 // The generated bundle is a content boundary: active markup is never imported.
 await evaluate("window.FOUNDRY_HANDBOOK.pages.find(p=>p.route==='git-delivery.html').body='<script>window.injected=true</script><img src=x onerror=\"window.injected=true\"><iframe srcdoc=\"bad\"></iframe><a href=\"javascript:window.injected=true\">bad</a>'+window.FOUNDRY_HANDBOOK.pages.find(p=>p.route==='git-delivery.html').body;document.querySelector('#dashboard-nav a[href=\"#git-delivery\"]').click()");
 assert(await evaluate("!window.injected && !document.querySelector('.handbook-body script,.handbook-body iframe,.handbook-body [onerror]') && ![...document.querySelectorAll('.handbook-body a')].some(a=>a.getAttribute('href')?.startsWith('javascript:'))"),'Generated document DOM allowlist');checks.push('Generated content cannot import scripts, frames, event handlers or executable link protocols');
 await evaluate("document.querySelector('#dashboard-nav a[href=\"#guide\"]').click();[...document.querySelectorAll('#guide-categories button')].find(b=>b.textContent==='Hooks').click();document.querySelector('[data-recipe=precompact-hook]').click()");
 assert(await evaluate("document.querySelector('#guide-prompt').value.includes('PreCompact') && document.querySelector('#guide-prompt').value.includes('without registering or enabling')"),'Hook activation boundary remains intact');
 await evaluate("document.querySelector('#dashboard-nav a[href=\"#maintenance\"]').click();document.querySelector('#tab-criteria').focus()");
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'ArrowRight',code:'ArrowRight'});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'ArrowRight',code:'ArrowRight'});
 assert(await evaluate("document.activeElement.id==='tab-evidence'"),'Evaluation keyboard navigation');checks.push('Hook prompts and keyboard evaluation tabs remain usable');
 assert(exceptions.length===0,'Browser runtime exception: '+exceptions.join(', '));
 const result={status:'PASS',browser:version.product,checks,exceptions,limits:'Local Chromium DOM/interaction checks at five widths; not hosted verification, model execution or a complete accessibility audit.'};
 await writeFile(join(evidence,'checks.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
}catch(error){console.error(error.stack);process.exitCode=1;}
finally{try{await call('Browser.close',{},null);}catch{}browser.kill();for(const {timer} of pending.values())clearTimeout(timer);await new Promise(r=>setTimeout(r,300));await rm(profile,{recursive:true,force:true});}
