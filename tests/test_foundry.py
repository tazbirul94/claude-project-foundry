"""Exercise the portable entry point against real disposable application directories."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FoundryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.target = Path(temp.name).resolve() / 'repository with spaces'
        self.target.mkdir()

    def cli(self, *args, code=0, script=None):
        result = subprocess.run([sys.executable, str(script or ROOT / 'scripts/foundry.py'), *args],
                                cwd=self.target, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_setup_preview_existing_repo_and_local_prompts(self):
        app = self.target / 'app.py';app.write_text('keep = True\n')
        instructions = self.target / 'CLAUDE.md';instructions.write_text('Preserve service conventions.\n')
        self.cli('setup', '--target', str(self.target))
        self.assertEqual(set(p.name for p in self.target.iterdir()), {'app.py', 'CLAUDE.md'})
        self.cli('setup', '--target', str(self.target), '--apply')
        self.assertEqual(app.read_text(), 'keep = True\n')
        self.assertIn('Preserve service conventions.', instructions.read_text())
        self.assertFalse((self.target / '.claude/settings.json').exists())
        helper = self.target / '.claude/framework/foundry.py'
        self.assertIn('Acceptance criteria:', self.cli('prompt', 'implement', script=helper))
        self.cli('setup', '--target', str(self.target), code=1)

    def test_updates_and_removal_preview_and_collision_refusal(self):
        self.cli('update', '--target', str(self.target), code=1)
        self.cli('remove', '--target', str(self.target), code=1)
        self.cli('setup', '--target', str(self.target), '--apply')
        skill = self.target / '.claude/skills/implement-change/SKILL.md'
        original = skill.read_bytes()
        custom = self.target / '.claude/skills/team-local/SKILL.md'
        custom.parent.mkdir();custom.write_text('Team-owned instructions.\n')
        self.cli('update', '--target', str(self.target))
        self.assertEqual(skill.read_bytes(), original)
        skill.write_bytes(original + b'\nLocal customization\n')
        self.cli('update', '--target', str(self.target), '--apply', code=1)
        self.assertTrue(skill.read_bytes().endswith(b'Local customization\n'))
        skill.write_bytes(original)
        self.cli('update', '--target', str(self.target), '--apply')
        self.cli('remove', '--target', str(self.target))
        self.assertTrue(skill.exists())
        self.cli('remove', '--target', str(self.target), '--apply')
        self.assertFalse(skill.exists())
        self.assertEqual(custom.read_text(), 'Team-owned instructions.\n')

    def test_update_preserves_hooks_and_profiles(self):
        self.cli('setup', '--target', str(self.target), '--hooks', '--profiles', 'python-fastapi', '--apply')
        settings = self.target / '.claude/settings.json'
        before = settings.read_bytes()
        self.cli('update', '--target', str(self.target), '--apply')
        self.assertEqual(settings.read_bytes(), before)
        config = json.loads((self.target / '.claude/framework/config.json').read_text())
        self.assertEqual(config['profiles'], ['python-fastapi'])
        self.assertTrue(config['hooks'])

    def test_prompts_need_no_install_or_model_and_library_is_current(self):
        self.assertIn('improve-skill:', self.cli('prompt'))
        self.assertIn('UNVERIFIED', self.cli('prompt', 'implement'))
        self.cli('prompt', 'unknown', code=2)
        self.assertEqual(self.cli('prompt', 'all'), (ROOT / 'docs/prompt-library.md').read_text())
        self.assertEqual(list(self.target.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
