#!/usr/bin/env python3
"""Probe native plugin inventory without loading a plugin or invoking a model.

The installed validator does not validate these markdown frontmatter fields;
negative-control evidence is recorded so a successful exit is not overclaimed.
"""
from pathlib import Path
import json,shutil,subprocess,tempfile,sys
ROOT=Path(__file__).resolve().parents[1]
def run():
 with tempfile.TemporaryDirectory() as td:
  p=Path(td).resolve()
  for name in ('skills','agents'):shutil.copytree(ROOT/'.claude'/name,p/name)
  (p/'.claude-plugin').mkdir();(p/'.claude-plugin/plugin.json').write_text(json.dumps({'name':'cef-validation-only','version':(ROOT/'VERSION').read_text().strip(),'author':{'name':'Local validation fixture'},'description':'Temporary inventory probe; never installed.'}))
  (p/'README.md').write_text((ROOT/'README.md').read_text())
  def probe():
   cmd=['claude','plugin','validate',str(p),'--strict','--json'];r=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
   return {'command':cmd,'exit_code':r.returncode,'output':json.loads(r.stdout),'stderr':r.stderr}
  positive=probe()
  (p/'skills/implement-change/SKILL.md').write_text('---\nname: !!bad!!!\ndescription: 123\nunknown-bad-field: true\n---\nx\n')
  negative=probe()
  inventory=positive['output'].get('provides') or {}
  result={'positive':positive,'negative_control':negative,'limitation':'Native validator enumerates component paths but does not reject malformed skill metadata on tested CLI. Markdown fields are documentation-checked + restricted static-validator checked only. Live discovery/invocation remains UNVERIFIED.'}
  print(json.dumps(result,indent=2))
  return int(positive['exit_code']!=0 or len(inventory.get('skills',[]))!=len(list((ROOT/'.claude/skills').glob('*/SKILL.md'))) or len(inventory.get('agents',[]))!=len(list((ROOT/'.claude/agents').glob('*.md'))))
if __name__=='__main__':sys.exit(run())
