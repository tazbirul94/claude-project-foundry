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
async function ready(){for(let i=0;i<80;i++){if(await evaluate("document.readyState === 'complete' && document.body.classList.contains('lab-ready')"))return;await new Promise(r=>setTimeout(r,80));}throw Error('Document or local script did not load');}
function assert(value,message){if(!value)throw Error(message);}
const checks=[];
try{
 const version=await call('Browser.getVersion',{},null);
 const target=await call('Target.createTarget',{url:'about:blank'},null);session=(await call('Target.attachToTarget',{targetId:target.targetId,flatten:true},null)).sessionId;
 await call('Page.enable');await call('Runtime.enable');
 await call('Emulation.setDeviceMetricsOverride',{width:1540,height:1100,deviceScaleFactor:1,mobile:false});
 await call('Page.navigate',{url:pathToFileURL(entry).href});await ready();
 assert(await evaluate("document.body.classList.contains('guide-ready') && !document.getElementById('maintenance').open"),'Usage guide is primary');
 assert(await evaluate("document.querySelectorAll('#guide-list button').length===window.SKILL_LAB.skills.length+22 && document.querySelector('#guide-detail h2').textContent==='Start with one task'"),'Usage guide inventory');
 checks.push('Usage dashboard opens on one-task workflow with all specialist skills, hooks, agents and workflows');
 await evaluate("Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='Hooks').click()");
 assert(await evaluate("document.querySelectorAll('#guide-list button').length===6"),'Hook creation and existing hook guides');
 await evaluate("document.querySelector('#guide-list [data-recipe=precompact-hook]').click()");
 assert(await evaluate("document.querySelector('#guide-prompt').value.includes('PreCompact') && document.querySelector('#guide-prompt').value.includes('without registering or enabling') && document.querySelector('#guide-detail a').href==='https://code.claude.com/docs/en/hooks'"),'Pre-compaction hook prompt and activation boundary');
 await evaluate("document.querySelector('#guide-list [data-recipe=checks-hook]').click()");
 assert(await evaluate("document.querySelector('#guide-prompt').value.includes('PostToolUse') && document.querySelector('#guide-prompt').value.includes('advisory')"),'Focused post-edit check prompt');
 await evaluate("Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='All').click()");
 checks.push('Hook creation prompts cover custom hooks, pre-compaction checkpoints, post-edit checks and completion reminders without automatic activation');
 await evaluate("Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='Integrations').click()");
 assert(await evaluate("document.querySelectorAll('#guide-list button').length===3 && document.querySelector('#guide-detail').textContent.includes('https://mcp.atlassian.com/v2/mcp') && document.querySelector('#guide-detail a').href.endsWith('/docs/site/atlassian-mcp.html')"),'Atlassian connection and served setup guide');
 await evaluate("document.querySelector('#guide-list [data-recipe=jira-work]').click()");
 assert(await evaluate("document.querySelector('#guide-prompt').value.includes('Do not comment') && document.querySelector('#guide-prompt').value.includes('Confluence')"),'Jira workflow keeps remote writes separate');
 await evaluate("Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='All').click()");
 checks.push('Atlassian integration guides expose setup, ticket implementation and Confluence review with separate authentication and remote-write boundaries');
 const guideTargets=await evaluate("Array.from(document.querySelectorAll('#guide-list button')).map(button=>{button.click();return document.querySelector('#guide-detail a').href})");
 for(const target of guideTargets){if(target.startsWith('file:'))await import('node:fs/promises').then(fs=>fs.access(new URL(target)));}
 assert(guideTargets.every(target=>!target.includes('/.claude/')),'Guides must use served handbook routes');
 await evaluate("document.querySelector('#guide-list [data-recipe=first-backend]').click()");
 checks.push('All local recipe guide links resolve to generated handbook files instead of blocked source paths');
 await evaluate("document.querySelector('#guide-search').value='associated ticket';document.querySelector('#guide-search').dispatchEvent(new Event('input'))");
 assert(await evaluate("document.querySelector('#guide-prompt').value.includes('GSD') && document.querySelector('#guide-prompt').value.includes('Superpowers') && document.querySelector('#guide-prompt').value.includes('reports/reviews/pr-') && document.querySelector('#guide-prompt').value.includes('Acceptance table:')"),'Ticket-based PR analysis prompt');
 await evaluate("document.querySelector('#guide-search').value='';document.querySelector('#guide-search').dispatchEvent(new Event('input'))");
 checks.push('PR review recipe includes ticket traceability, bounded GSD/Superpowers use and a local report');
 await evaluate("Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='Token savings').click()");
 assert(await evaluate("document.querySelectorAll('#guide-list button').length===4 && document.querySelector('#guide-detail').textContent.includes('No token or cost savings have been measured')"),'Token savings category and evidence limits');
 await evaluate("document.querySelector('#guide-list [data-recipe=rtk]').click()");
 assert(await evaluate("document.querySelector('#guide-prompt').value.includes('without installing') && document.querySelector('#guide-detail a').href==='https://github.com/rtk-ai/rtk'"),'RTK evaluation prompt and source');
 await evaluate("document.querySelector('#guide-list [data-recipe=context7]').click()");
 assert(await evaluate("document.querySelector('#guide-detail').textContent.includes('not an output-compression tool') && document.querySelector('#guide-prompt').value.includes('Do not install')"),'Context7 overhead and setup boundaries');
 await evaluate("Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='All').click()");
 checks.push('Token savings guides distinguish built-in habits, optional plugins, overhead and unmeasured savings');
 await evaluate("document.querySelector('#guide-search').value='session-handover';document.querySelector('#guide-search').dispatchEvent(new Event('input'))");
 assert(await evaluate("document.querySelector('#guide-prompt').value.startsWith('/session-handover') && document.querySelector('#guide-detail').textContent.includes('[focus or next task]')"),'Session handover guide and invocation');
 checks.push('Session handover is searchable and exposes its scoped prompt and invocation hint');
 const visualSkills=['work','implement-change','git-strategy','ticket-branch','codebase-onboarding','project-kickoff','framework-audit','orchestrate','bugfix','iteration-review','learn','benchmark'];
 const visualsLoaded=await evaluate("(async()=>{for(const name of "+JSON.stringify(visualSkills)+"){const search=document.querySelector('#guide-search');search.value=name;search.dispatchEvent(new Event('input'));const visual=document.querySelector('#guide-detail .guide-skill-visual'),image=visual?.querySelector('img'),prompt=document.querySelector('#guide-prompt');if(!image||!prompt)return false;await image.decode();if(!image.naturalWidth||!image.src.includes('/docs/skill-dashboard/assets/')||!(prompt.compareDocumentPosition(visual)&Node.DOCUMENT_POSITION_FOLLOWING))return false;}return true})()");
 assert(visualsLoaded,'Skill diagrams load after their prompts');
 checks.push('Related diagrams load after the prompts for Git delivery, project structure, task delivery and skill learning workflows');
 await evaluate("document.querySelector('#guide-search').value='statusline';document.querySelector('#guide-search').dispatchEvent(new Event('input'))");
 assert(await evaluate("document.querySelector('#guide-prompt').value.startsWith('/statusline') && document.querySelector('#guide-prompt').value.includes('worktree') && document.querySelector('#guide-detail a').href==='https://code.claude.com/docs/en/statusline'"),'Status line setup prompt and official reference');
 checks.push('Status line setup prompt is searchable, copyable and links to official field documentation');
 assert(await evaluate("document.querySelectorAll('#statusline-preview pre').length===3 && document.querySelector('#statusline-preview').textContent.includes('Illustrative values only') && document.querySelector('#guide-prompt').value.includes('Target layout:')"),'Status line visual examples and matching setup prompt');
 await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
 assert(await evaluate('document.documentElement.scrollWidth <= innerWidth'),'Status line preview mobile overflow');
 await call('Emulation.setDeviceMetricsOverride',{width:1540,height:1100,deviceScaleFactor:1,mobile:false});
 checks.push('Wide, narrow and high-context terminal previews render with example labels and no mobile document overflow');
 await evaluate("document.querySelector('#guide-search').value='hook';document.querySelector('#guide-search').dispatchEvent(new Event('input'))");
 assert(await evaluate("document.querySelector('#guide-list').textContent.includes('SessionStart')"),'Hook search');
 await evaluate("document.querySelector('#guide-search').value='';document.querySelector('#guide-search').dispatchEvent(new Event('input'));Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='Agents').click()");
 assert(await evaluate("document.querySelectorAll('#guide-list button').length===2 && document.querySelector('#guide-prompt').value.includes('eng-planner')"),'Agent filter and prompt');
 await evaluate("document.querySelector('#guide-prompt').value='My edited prompt';Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async text=>{window.__copiedPrompt=text}}});document.querySelector('.guide-copy').click()");
 assert(await evaluate("window.__copiedPrompt==='My edited prompt'"),'Copy edited prompt');
 await evaluate("Object.defineProperty(navigator,'clipboard',{configurable:true,value:undefined});document.querySelector('.guide-copy').click()");
 assert(await evaluate("document.querySelector('#guide-status').textContent.includes('Ctrl+C') && document.activeElement.id==='guide-prompt'"),'Manual clipboard fallback');
 await evaluate("document.querySelector('#guide-search').value='zz-no-guide';document.querySelector('#guide-search').dispatchEvent(new Event('input'))");
 assert(await evaluate("document.querySelector('#guide-detail').textContent.includes('No matching guide')"),'Usage empty state');
 await evaluate("document.querySelector('#guide-search').value='';Array.from(document.querySelectorAll('#guide-categories button')).find(b=>b.textContent==='All').click()");
 assert(await evaluate('document.documentElement.scrollWidth <= innerWidth'),'Guide desktop overflow');
 let guideShot=await call('Page.captureScreenshot',{format:'png'});await writeFile(join(evidence,'guide-desktop.png'),Buffer.from(guideShot.data,'base64'));
 await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
 assert(await evaluate('document.documentElement.scrollWidth <= innerWidth'),'Guide mobile overflow');
 guideShot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true});await writeFile(join(evidence,'guide-mobile.png'),Buffer.from(guideShot.data,'base64'));
 checks.push('Guide search, category filtering, editable prompt copying, clipboard fallback, empty state and desktop/mobile layout work');
 await call('Emulation.setDeviceMetricsOverride',{width:1540,height:1100,deviceScaleFactor:1,mobile:false});
 await evaluate("document.getElementById('maintenance').open=true");
 assert(await evaluate("document.querySelectorAll('#skills tr').length===window.SKILL_LAB.skills.length && document.querySelectorAll('#summary .stat').length===4"),'Real inventory count');checks.push('All local skills and four evidence summaries render');
 assert(await evaluate("document.querySelector('#skills').textContent.includes('Not measured') && document.querySelector('#detail').textContent.includes('Evaluation cases defined')"),'Missing behavior not scored');checks.push('Unexecuted behavior stays Not measured; structural rubric is visible');
 assert(await evaluate('document.documentElement.scrollWidth <= innerWidth'),'Desktop overflow');
 let shot=await call('Page.captureScreenshot',{format:'png'});await writeFile(join(evidence,'desktop.png'),Buffer.from(shot.data,'base64'));
 await evaluate("document.querySelector('#search').value='unit-testing';document.querySelector('#search').dispatchEvent(new Event('input',{bubbles:true}))");
 assert(await evaluate("document.querySelectorAll('#skills tr').length===1 && document.querySelector('#detail h2').textContent==='/unit-testing'"),'Search and selection');checks.push('Search filters the actual table and selects matching skill details');
 await evaluate("document.getElementById('tab-evidence').click()");
 assert(await evaluate("document.querySelector('#detail-panel').textContent.includes('No current observed evaluation') && document.querySelector('#detail-panel').textContent.includes('seed --skill unit-testing')"),'Evidence instructions');checks.push('Evidence tab shows missing-result explanation and scoped evaluation setup');
 await evaluate("document.getElementById('tab-improve').click()");
 assert(await evaluate("document.querySelector('#detail-panel').textContent.includes('at most two candidates')"),'Bounded improvement prompt');
 await evaluate("window.__downloads=[];window.__blobs=[];URL.createObjectURL=blob=>{window.__blobs.push(blob);return 'blob:fixture'};URL.revokeObjectURL=()=>{};HTMLAnchorElement.prototype.click=function(){window.__downloads.push(this.download)};document.querySelector('#detail-panel .primary').click();new Promise(r=>setTimeout(r,20))");
 assert(await evaluate("(async()=>window.__downloads[0]==='unit-testing-improvement.md' && (await window.__blobs[0].text()).includes('Baseline skill-tree SHA-256'))()"),'Improvement brief download');checks.push('Improvement brief download contains real selected skill and baseline digest; download API stubbed');
 await evaluate("document.getElementById('export').click()");
 assert(await evaluate("(async()=>window.__downloads[1]==='skill-inventory.json' && JSON.parse(await window.__blobs[1].text()).skills.length===window.SKILL_LAB.skills.length)()"),'Inventory export');checks.push('JSON export contains complete actual inventory; download API stubbed');
 // Synthetic DOM fixtures exercise conditional template/comparison views, never actual repository grades.
 assert(await evaluate("document.querySelector('#next-action').textContent.includes('Define evaluation cases')"),'Actionable next step');checks.push('Selected skill gives a concrete stage and scoped next command');
 await evaluate("window.__row=window.SKILL_LAB.skills.find(r=>r.name==='unit-testing');window.__row.evaluation_template={schema_version:1,kind:'synthetic',model:null,cases:[{passed:null,evidence_sha256:null}]};document.getElementById('tab-evidence').click();document.getElementById('evaluation-template').click()");
 assert(await evaluate("(async()=>window.__downloads[2]==='unit-testing-evaluation-template.json' && JSON.parse(await window.__blobs[2].text()).cases[0].passed===null)()"),'Ungraded template download');checks.push('Evaluation template download preserves null grades (synthetic DOM fixture)');
 await evaluate("window.__row.candidates=[{id:'aaaaaaaaaaaaaaaaaaaa',lifecycle:'draft',stale:false,reason:'Synthetic UI fixture; not an actual model result',structural_score:100,base_sha256:'bbbbbbbbbbbbbbbbbbbb',diff:'- old instruction\\n+ reviewed candidate',comparisons:[{eligible:true,baseline_evaluation:'bbbbbbbbbbbbbbbbbbbb',candidate_evaluation:'cccccccccccccccccccc',baseline_score:50,candidate_score:100,blockers:[],metrics:{tokens:{baseline:100,candidate:120,delta:20},latency_seconds:{baseline:null,candidate:null,delta:null}},assertion_changes:[{case_id:'fixture',repetition:1,assertion:'Synthetic observable assertion',baseline_passed:false,candidate_passed:true,change:'improved'}]}]}];document.getElementById('tab-improve').click();document.querySelector('#detail-panel details').open=true");
 assert(await evaluate("document.querySelector('.comparison').textContent.includes('Ready for human review') && document.querySelector('.comparison').textContent.includes('not measured') && document.querySelector('.assertion-table').textContent.includes('FAILPASS')"),'Comparison detail view');checks.push('Candidate view shows paired assertion changes and missing metrics honestly (synthetic DOM fixture)');
 await evaluate("window.__row.candidates[0].comparisons[0]={eligible:false,baseline_evaluation:'bbbbbbbbbbbbbbbbbbbb',candidate_evaluation:'cccccccccccccccccccc',blockers:['Evaluation conditions differ']};document.getElementById('tab-improve').click();document.querySelector('#detail-panel details').open=true");
 assert(await evaluate("document.querySelector('.comparison').textContent.includes('Comparison blocked') && document.querySelector('.comparison').textContent.includes('Evaluation conditions differ')"),'Blocked comparison view');checks.push('Mismatched comparison explains its blocker (synthetic DOM fixture)');
 await evaluate("window.__row.candidates=[];window.__row.evaluation_template=null;document.querySelector('#search').dispatchEvent(new Event('input'))");
 await evaluate("document.querySelector('#search').value='';document.querySelector('#search').dispatchEvent(new Event('input'));document.querySelector('#filter').value='candidates';document.querySelector('#filter').dispatchEvent(new Event('change'))");
 assert(await evaluate("document.querySelectorAll('#skills tr').length===0 && !document.querySelector('#empty').hidden"),'Empty candidate filter');checks.push('Empty candidate queue provides a clear empty state');
 await evaluate("document.querySelector('#filter').value='unmeasured';document.querySelector('#filter').dispatchEvent(new Event('change'));document.querySelector('#sort').value='score';document.querySelector('#sort').dispatchEvent(new Event('change'))");
 assert(await evaluate("document.querySelectorAll('#skills tr').length===window.SKILL_LAB.skills.length"),'Unmeasured filter and sort');
 await evaluate("document.querySelector('#tab-criteria').focus()");
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'ArrowRight',code:'ArrowRight'});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'ArrowRight',code:'ArrowRight'});
 assert(await evaluate("document.activeElement.id==='tab-evidence' && document.activeElement.getAttribute('aria-selected')==='true'"),'Keyboard tab navigation');checks.push('Arrow keys navigate the skill detail tabs');
 // Render an adversarial data string. It must remain text, never an image/event handler.
 await evaluate("window.SKILL_LAB.skills[0].description='<img src=x onerror=alert(1)>';document.querySelector('#search').dispatchEvent(new Event('input'))");
 assert(await evaluate("document.querySelectorAll('img').length===0 && document.querySelector('#skills').textContent.includes('<img src=x')"),'Text rendering injection');checks.push('Adversarial skill descriptions render as text');
 await call('Page.navigate',{url:pathToFileURL(entry).href});await ready();
 await evaluate("document.getElementById('maintenance').open=true");
 await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
 assert(await evaluate('document.documentElement.scrollWidth <= innerWidth'),'Mobile overflow');
 await evaluate("document.querySelector('#search').value='unit-testing';document.querySelector('#search').dispatchEvent(new Event('input'));document.getElementById('tab-improve').click()");
 assert(await evaluate("document.querySelector('#detail-panel .primary').textContent==='Download improvement brief'"),'Mobile improvement action');checks.push('390px layout has no document overflow; skill selection and improvement action work');
 shot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:true});await writeFile(join(evidence,'mobile.png'),Buffer.from(shot.data,'base64'));
 assert(exceptions.length===0,'Browser runtime exception');
 const result={status:'PASS',browser:version.product,checks,exceptions,limits:'Local headless DOM/interaction checks; download APIs stubbed. Not model evaluation, OS download verification, full accessibility audit or hosted deployment.'};
 await writeFile(join(evidence,'checks.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
}catch(error){console.error(error.stack);process.exitCode=1;}
finally{try{await call('Browser.close',{},null);}catch{}browser.kill();for(const {timer} of pending.values())clearTimeout(timer);await new Promise(r=>setTimeout(r,300));await rm(profile,{recursive:true,force:true});}
