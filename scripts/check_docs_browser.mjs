#!/usr/bin/env node
// Optional local-browser QA: built-in Node modules + an already-installed Chrome. Never installs/deploys.
import {spawn} from 'node:child_process';
import {mkdtemp, mkdir, writeFile, rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {resolve, join} from 'node:path';
import {pathToFileURL} from 'node:url';
const [entryArg='docs/site/index.html', evidenceArg='reports/evidence/docs-browser', chromeArg='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']=process.argv.slice(2);
const entry=resolve(entryArg), evidence=resolve(evidenceArg), profile=await mkdtemp(join(tmpdir(),'foundry-docs-browser-'));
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
async function ready(){for(let i=0;i<80;i++){if(await evaluate("document.readyState === 'complete' && document.body.classList.contains('js-ready')"))return;await new Promise(r=>setTimeout(r,80));}throw Error('Document or local script did not load');}
function assert(value,message){if(!value)throw Error(message);}
const checks=[];
try{
 const version=await call('Browser.getVersion',{},null);
 const target=await call('Target.createTarget',{url:'about:blank'},null);session=(await call('Target.attachToTarget',{targetId:target.targetId,flatten:true},null)).sessionId;
 await call('Page.enable');await call('Runtime.enable');
 await call('Emulation.setDeviceMetricsOverride',{width:1440,height:1100,deviceScaleFactor:1,mobile:false});
 await call('Page.navigate',{url:pathToFileURL(entry).href});await ready();
 assert(await evaluate("document.querySelectorAll('h1').length===1 && document.querySelectorAll('.nav-group a').length>=15 && (!document.querySelector('.workflow-chain') || document.querySelectorAll('.workflow-chain li').length===6)"),'Desktop heading/workflow structure');checks.push('Desktop heading/navigation rendered; six-step workflow verified when present');
 assert(await evaluate('document.documentElement.scrollWidth <= innerWidth'),'Desktop overflow');checks.push('No document-level desktop overflow');
 assert(await evaluate("document.querySelector('.topbar-return').getAttribute('href')==='./../skill-dashboard/index.html' && document.querySelectorAll('.dashboard-return').length===2"),'Dashboard return links');
 checks.push('Header and sidebar expose a dashboard return link');
 let shot=await call('Page.captureScreenshot',{format:'png'});await writeFile(join(evidence,'desktop.png'),Buffer.from(shot.data,'base64'));
 await evaluate("document.getElementById('search').value='idempotency';document.getElementById('search').dispatchEvent(new Event('input',{bubbles:true}))");
 assert(await evaluate("!document.getElementById('search-results').hidden && document.querySelectorAll('#search-results a').length>0"),'Search results');checks.push('Local search finds idempotency documentation');
 const unitGuide=await evaluate("document.querySelector('.nav-group a[href$=\"unit-testing.html\"]').href");
 await call('Page.navigate',{url:unitGuide});await ready();
 assert(await evaluate("document.querySelector('article').textContent.includes('Required before assertions') && document.querySelector('article').textContent.includes('Optional')"),'Skill input contracts');checks.push('Skill required/optional contracts visible');
 assert(await evaluate("document.querySelector('.topbar-return').href.endsWith('/docs/skill-dashboard/index.html')"),'Nested page dashboard return target');
 await evaluate("Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async text=>{window.__copied=text;}}});document.querySelector('.copy').click();new Promise(r=>setTimeout(r,30))");
 assert(await evaluate("window.__copied.startsWith('/unit-testing') && document.querySelector('.copy').textContent==='Copied'"),'Copy handler');checks.push('Copy handler preserves command text (clipboard API stubbed; OS clipboard not asserted)');
 await evaluate("Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw Error('fixture permission denied')}}});document.querySelector('.copy').click();new Promise(r=>setTimeout(r,30))");
 assert(await evaluate("window.getSelection().toString().startsWith('/unit-testing') && document.querySelector('.copy').textContent==='Selected'"),'Manual copy fallback');checks.push('Clipboard denial selects exact code and reports manual-copy instructions');
 await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});await call('Page.navigate',{url:pathToFileURL(entry).href});await ready();
 assert(await evaluate("getComputedStyle(document.getElementById('sidebar')).display==='none'"),'Mobile collapsed nav');
 await evaluate("document.getElementById('menu').click()");
 assert(await evaluate("document.getElementById('menu').getAttribute('aria-expanded')==='true' && getComputedStyle(document.getElementById('sidebar')).display!=='none'"),'Mobile menu');
 await evaluate("document.getElementById('menu').click()");
 assert(await evaluate('document.documentElement.scrollWidth <= innerWidth'),'Mobile overflow');checks.push('390px mobile menu opens/closes without document overflow');
 assert(await evaluate("document.querySelector('.topbar-return').getBoundingClientRect().width>0 && document.querySelector('.topbar-return').getBoundingClientRect().right<=innerWidth"),'Mobile dashboard return visibility');
 checks.push('Dashboard return remains visible on mobile without opening the menu');
 shot=await call('Page.captureScreenshot',{format:'png'});await writeFile(join(evidence,'mobile.png'),Buffer.from(shot.data,'base64'));
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'/',code:'Slash',text:'/'});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'/',code:'Slash'});
 assert(await evaluate("document.activeElement.id==='search'"),'Keyboard search shortcut');checks.push('Keyboard / shortcut focuses search');
 assert(exceptions.length===0,'Browser runtime exception');
 const result={status:'PASS',browser:version.product,checks,exceptions,limits:'Local headless DOM/interaction checks and screenshots; not a full accessibility audit, OS clipboard verification, hosted deployment or live Claude behavior.'};
 await writeFile(join(evidence,'checks.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
}catch(error){console.error(error.stack);process.exitCode=1;}
finally{try{await call('Browser.close',{},null);}catch{}browser.kill();for(const {timer} of pending.values())clearTimeout(timer);await new Promise(r=>setTimeout(r,300));await rm(profile,{recursive:true,force:true});}
