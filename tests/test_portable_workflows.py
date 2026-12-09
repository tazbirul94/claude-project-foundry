"""Cross-runtime entry/reference integrity and harmless existing-review smoke checks."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PortableWorkflows(unittest.TestCase):
    def test_native_entries_have_supported_metadata_and_common_source(self):
        for name in ('unified-review', 'handoff', 'autonomous-project'):
            shared = ROOT/f'.claude/framework/portable-workflows/{name}.md'
            self.assertTrue(shared.is_file())
            for runtime in ('.agents', '.claude'):
                path = ROOT/runtime/'skills'/name/'SKILL.md'
                text = path.read_text()
                header, body = text.split('---', 2)[1:]
                fields = dict(line.split(':', 1) for line in header.strip().splitlines())
                self.assertEqual(fields['name'].strip(), name)
                self.assertTrue(json.loads(fields['description'].strip()))
                allowed = {'name','description'} if runtime == '.agents' else {'name','description','argument-hint','disable-model-invocation'}
                self.assertEqual(set(fields), allowed)
                targets = [(path.parent/ref).resolve() for ref in re.findall(r'\]\(([^)]+)\)', body)]
                self.assertIn(shared.resolve(), targets)
                self.assertTrue(all(target.is_file() for target in targets))

    def test_existing_handoff_uses_common_source_without_a_second_full_procedure(self):
        path = ROOT/'.claude/skills/session-handover/references/workflow.md'
        targets = [(path.parent/ref).resolve() for ref in re.findall(r'\]\(([^)]+)\)', path.read_text())]
        self.assertIn((ROOT/'.claude/framework/portable-workflows/handoff.md').resolve(), targets)

    def test_shared_instruction_import_resolves(self):
        text = (ROOT/'CLAUDE.md').read_text()
        self.assertEqual(text.count('@AGENTS.md'), 1)
        self.assertTrue((ROOT/'AGENTS.md').is_file())

    def test_existing_review_prepare_preview_is_harmless(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw).resolve()
            subprocess.run(['git','init','-b','main'],cwd=root,check=True,capture_output=True)
            (root/'file.txt').write_text('fixture')
            subprocess.run(['git','add','.'],cwd=root,check=True,capture_output=True)
            subprocess.run(['git','-c','user.name=Fixture','-c','user.email=fixture@example.invalid',
                            '-c','commit.gpgsign=false','commit','-m','fixture'],cwd=root,check=True,capture_output=True)
            result = subprocess.run([sys.executable,str(ROOT/'scripts/review.py'),'--target',str(root),
                                     'prepare','--id','portable-smoke'],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertFalse((root/'docs').exists())
            self.assertEqual((root/'file.txt').read_text(),'fixture')
