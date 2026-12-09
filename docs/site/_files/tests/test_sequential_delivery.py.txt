"""Exercise distribution, ownership and offline entry points for sequential delivery."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ('bugfix', 'qa', 'orchestrate')
ROLES = ('eng-backend', 'eng-frontend', 'eng-tester', 'eng-qa', 'eng-bugfix')


class SequentialDeliveryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        self.target = Path(temp.name).resolve() / 'existing application'
        self.target.mkdir()
        (self.target / 'app.py').write_text('existing_app = True\n')

    def cli(self, *args, code=0, script=None):
        result = subprocess.run([sys.executable, str(script or ROOT / 'scripts/foundry.py'), *args],
                                cwd=self.target, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_setup_ships_all_roles_skills_and_handoffs_without_running_agents(self):
        self.cli('setup', '--target', str(self.target))
        self.assertFalse((self.target / '.claude').exists())
        self.cli('setup', '--target', str(self.target), '--apply')
        for name in SKILLS:
            for relative in ('SKILL.md', 'references/workflow.md', 'evals/evals.json'):
                path = Path('.claude/skills') / name / relative
                self.assertEqual((self.target / path).read_bytes(), (ROOT / path).read_bytes())
        for name in ROLES:
            path = Path('.claude/agents') / (name + '.md')
            self.assertEqual((self.target / path).read_bytes(), (ROOT / path).read_bytes())
        handoff = self.target / '.claude/framework/templates/sequential-handoff.json'
        self.assertEqual(json.loads(handoff.read_text())['status'], 'UNVERIFIED')
        self.assertFalse((self.target / 'docs/project/reviews').exists())
        self.assertFalse((self.target / '.claude/settings.json').exists())
        self.assertEqual((self.target / 'app.py').read_text(), 'existing_app = True\n')

    def test_custom_qa_agent_collision_refuses_before_writing(self):
        path = self.target / '.claude/agents/eng-qa.md'
        path.parent.mkdir(parents=True);path.write_text('Team-owned QA role.\n')
        before = {p.relative_to(self.target):p.read_bytes() for p in self.target.rglob('*') if p.is_file()}
        self.cli('setup', '--target', str(self.target), '--apply', code=1)
        self.assertEqual(before, {p.relative_to(self.target):p.read_bytes() for p in self.target.rglob('*') if p.is_file()})

    def test_installed_prompts_reference_actual_role_definitions_and_do_not_execute(self):
        self.cli('setup', '--target', str(self.target), '--apply')
        helper = self.target / '.claude/framework/foundry.py'
        task = 'Fix CSV export; $(touch unexpected) stays task data.'
        for name in SKILLS:
            output = self.cli('prompt', name, '--task', task, script=helper)
            self.assertIn(task, output)
            self.assertNotIn('{{task}}', output)
            if name == 'orchestrate':
                for role in (*ROLES, 'eng-reviewer'):
                    self.assertIn(role, output)
                    self.assertTrue((self.target / '.claude/agents' / (role + '.md')).is_file())
        self.assertFalse((self.target / 'unexpected').exists())
        self.assertFalse((self.target / 'docs/project/reviews').exists())

    def test_role_edits_block_update_and_removal_preserving_project_work(self):
        self.cli('setup', '--target', str(self.target), '--apply')
        path = self.target / '.claude/agents/eng-bugfix.md';original = path.read_bytes()
        path.write_bytes(original + b'\nTeam customization\n')
        self.cli('update', '--target', str(self.target), '--apply', code=1)
        self.cli('remove', '--target', str(self.target), '--apply', code=1)
        self.assertTrue(path.read_bytes().endswith(b'Team customization\n'))
        path.write_bytes(original)
        self.cli('remove', '--target', str(self.target), '--apply')
        self.assertFalse(path.exists())
        self.assertEqual((self.target / 'app.py').read_text(), 'existing_app = True\n')


if __name__ == '__main__':
    unittest.main()
