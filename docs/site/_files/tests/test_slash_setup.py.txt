"""One-time wrappers and installed slash asset/update-source metadata contracts."""
from pathlib import Path
import base64
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SlashSetupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        self.target = Path(temp.name).resolve() / 'existing application'
        self.target.mkdir();(self.target / 'app.py').write_bytes(b'existing = True\n')

    def cli(self, *args, script=None, code=0):
        result = subprocess.run([sys.executable, str(script or ROOT / 'scripts/foundry.py'), *args],
                                cwd=self.target, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    @unittest.skipUnless(shutil.which('bash'), 'Bash is unavailable')
    def test_bash_wrapper_previews_and_installs_new_slash_skills(self):
        command = [shutil.which('bash'), (ROOT / 'install.sh').as_posix(), '--target', self.target.as_posix()]
        preview = subprocess.run(command, cwd=self.target, capture_output=True, text=True)
        self.assertEqual(preview.returncode, 0, preview.stderr)
        self.assertFalse((self.target / '.claude').exists())
        applied = subprocess.run(command + ['--apply'], cwd=self.target, capture_output=True, text=True)
        self.assertEqual(applied.returncode, 0, applied.stderr)
        self.check_installed()

    @unittest.skipUnless(shutil.which('pwsh'), 'PowerShell is unavailable')
    def test_powershell_wrapper_preserves_application_and_installs_slash_skills(self):
        result = subprocess.run([shutil.which('pwsh'), '-NoProfile', '-File', str(ROOT / 'install.ps1'),
                                 '-Target', str(self.target), '-Apply'], cwd=self.target,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.check_installed()

    def check_installed(self):
        for name in ('learn', 'benchmark', 'foundry-update'):
            for relative in ('SKILL.md', 'references/workflow.md', 'evals/evals.json'):
                path = Path('.claude/skills') / name / relative
                self.assertEqual((self.target / path).read_bytes(), (ROOT / path).read_bytes())
        self.assertEqual((self.target / 'app.py').read_bytes(), b'existing = True\n')
        self.assertFalse((self.target / '.claude/settings.json').exists())

    def test_remembered_source_is_private_and_query_never_exposes_original_backups(self):
        private = b'PRIVATE_BACKUP_FIXTURE\n'
        (self.target / 'CLAUDE.md').write_bytes(private)
        self.cli('setup', '--target', str(self.target), '--apply')
        helper = self.target / '.claude/framework/foundry.py'
        output = self.cli('source', script=helper)
        metadata = json.loads(output)
        self.assertEqual(metadata['distribution'], 'managed')
        self.assertEqual(metadata['source_checkout'], str(ROOT.resolve()))
        self.assertNotIn(private.decode().strip(), output)
        self.assertNotIn(base64.b64encode(private).decode(), output)
        self.assertNotIn('files', metadata)
        subprocess.run(['git', 'init', '-q', str(self.target)], check=True)
        result = subprocess.run(['git', 'check-ignore', '.claude/framework-manifest.json'],
                                cwd=self.target, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)

    def test_legacy_manifest_can_update_and_remember_source_without_ownership_reset(self):
        self.cli('setup', '--target', str(self.target), '--apply')
        path = self.target / '.claude/framework-manifest.json'
        manifest = json.loads(path.read_text());manifest.pop('source_checkout')
        original = manifest['files']['CLAUDE.md']['original'];path.write_text(json.dumps(manifest))
        helper = self.target / '.claude/framework/foundry.py'
        self.assertIsNone(json.loads(self.cli('source', script=helper))['source_checkout'])
        self.cli('update', '--target', str(self.target), '--apply')
        updated = json.loads(path.read_text())
        self.assertEqual(updated['source_checkout'], str(ROOT.resolve()))
        self.assertEqual(updated['files']['CLAUDE.md']['original'], original)

    def test_source_query_does_not_claim_unmanaged_ownership_or_initialize_product(self):
        metadata = json.loads(self.cli('source', '--target', str(self.target)))
        self.assertEqual(metadata['distribution'], 'not-managed')
        self.assertIsNone(metadata['source_checkout'])
        self.assertFalse((self.target / '.claude').exists())

    def test_custom_slash_skill_collision_aborts_without_application_changes(self):
        path = self.target / '.claude/skills/learn/SKILL.md'
        path.parent.mkdir(parents=True);path.write_bytes(b'Team-owned custom skill\n')
        before = {p.relative_to(self.target):p.read_bytes() for p in self.target.rglob('*') if p.is_file()}
        self.cli('setup', '--target', str(self.target), '--apply', code=1)
        self.assertEqual(before, {p.relative_to(self.target):p.read_bytes() for p in self.target.rglob('*') if p.is_file()})


if __name__ == '__main__':
    unittest.main()
