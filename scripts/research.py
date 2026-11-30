"""Read-only research refresh. Requires network + curl; never installs upstream code."""
from pathlib import Path
import concurrent.futures, datetime, json, subprocess
ROOT = Path(__file__).resolve().parents[1]
E = ROOT / 'reports/evidence'
REPOS = ['gsd-build/get-shit-done','obra/superpowers','bmad-code-org/BMAD-METHOD','github/spec-kit','Fission-AI/OpenSpec','ruvnet/claude-flow','affaan-m/everything-claude-code','rtk-ai/rtk','JuliusBrussee/caveman','tohmsc/caveman-mode','open-gsd/gsd-core','oraios/serena','upstash/context7','github/github-mcp-server','microsoft/playwright-mcp','modelcontextprotocol/servers']
def fetch(url):
 return subprocess.run(['curl','--fail','--silent','--show-error','--location','--max-time','30',url],capture_output=True,check=True).stdout
def repo(name):
 out={'requested_repository':name,'verified_date':datetime.datetime.now(datetime.timezone.utc).date().isoformat()}
 try:
  m=json.loads(fetch('https://api.github.com/repos/'+name)); c=json.loads(fetch('https://api.github.com/repos/'+name+'/commits/'+m['default_branch']))
  out.update(url=m['html_url'],sha=c['sha'],commit_date=c['commit']['committer']['date'],license=(m.get('license') or {}).get('spdx_id'),archived=m['archived'],pushed_at=m['pushed_at'],description=m['description'])
  for file in ['README.md','package.json','pyproject.toml','Cargo.toml']:
   try:
    body=fetch(f'https://raw.githubusercontent.com/{m["full_name"]}/{c["sha"]}/{file}')
    p=E/'upstream'/name.replace('/','--')/file;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(body)
   except subprocess.CalledProcessError: pass
 except Exception as ex:out['error']=str(ex)
 return out
def doc(name):
 try:
  body=fetch('https://code.claude.com/docs/en/'+name+'.md');(E/('official-'+name+'.md')).write_bytes(body);return {'page':name,'bytes':len(body)}
 except Exception as ex:return {'page':name,'error':str(ex)}
if __name__=='__main__':
 E.mkdir(parents=True,exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
  results=list(pool.map(repo,REPOS));(E/'upstream-lock.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results,indent=2))
  docs=list(pool.map(doc,['skills','sub-agents','hooks','settings','settings-reference','permissions','agent-teams','mcp','plugins','plugin-marketplaces','memory','model-config','costs']));(E/'official-fetch.json').write_text(json.dumps(docs,indent=2)+'\n');print(docs)
