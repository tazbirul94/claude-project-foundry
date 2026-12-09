"""CLI boundary checks; the existing installer suite covers ownership semantics."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('tool_cli', Path(__file__).resolve().parents[1]/'src/claude_foundry/cli.py')
cli = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cli)


class ToolCLI(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        module = self.root/'cli.py'
        runtime = self.root/'_payload/scripts/foundry.py'
        runtime.parent.mkdir(parents=True)
        runtime.write_text('')
        self.patch = patch.object(cli, '__file__', str(module))
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def test_new_preview_has_no_filesystem_effect(self):
        target = self.root/'new'
        with patch.object(cli.subprocess, 'run') as run:
            self.assertEqual(cli.main(['init', str(target)]), 0)
        self.assertFalse(target.exists())
        run.assert_not_called()

    def test_apply_delegates_to_existing_installer(self):
        target = self.root/'new'
        with patch.object(cli.subprocess, 'run') as run:
            run.return_value.returncode = 0
            self.assertEqual(cli.main(['init', str(target), '--apply']), 0)
        self.assertTrue(target.is_dir())
        self.assertEqual(run.call_args.args[0][-4:], ['setup', '--target', str(target), '--apply'])

    def test_ambiguous_target_rejected(self):
        with self.assertRaises(SystemExit):
            cli.main(['init', str(self.root), '--here'])

    def test_update_failure_propagates(self):
        with patch.object(cli.subprocess, 'run') as run:
            run.return_value.returncode = 1
            self.assertEqual(cli.main(['update']), 1)
            self.assertNotIn('--apply', run.call_args.args[0])

    def test_global_target_rejected_before_creation(self):
        with self.assertRaises(SystemExit):
            cli.main(['init', str(Path.home()), '--apply'])

    def test_unknown_profile_rejected_without_new_directory(self):
        target = self.root/'new'
        with self.assertRaises(SystemExit):
            cli.main(['init', str(target), '--profiles', 'typo', '--apply'])
        self.assertFalse(target.exists())

    def test_update_forwards_explicit_profile_and_hook_selection(self):
        profiles = self.root/'_payload/.claude/framework/profiles'
        profiles.mkdir(parents=True)
        (profiles/'go-echo.md').write_text('profile')
        with patch.object(cli.subprocess, 'run') as run:
            run.return_value.returncode = 0
            self.assertEqual(cli.main(['update', '--profiles', 'go-echo', '--no-hooks', '--apply']), 0)
        self.assertEqual(run.call_args.args[0][-4:], ['--profiles', 'go-echo', '--no-hooks', '--apply'])

    def test_verify_forwards_mode_selection_and_execution(self):
        with patch.object(cli.subprocess, 'run') as run:
            run.return_value.returncode = 1
            self.assertEqual(cli.main(['verify', '--mode', 'fast', '--checks', 'unit', '--execute']), 1)
        self.assertEqual(run.call_args.args[0][-5:], ['--mode', 'fast', '--checks', 'unit', '--execute'])
