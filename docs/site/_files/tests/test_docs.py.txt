import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
module_spec = importlib.util.spec_from_file_location('check_docs', ROOT / 'scripts/check_docs.py')
docs = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(docs)


class DocumentationRegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve() / 'foundry'
        self.root.mkdir()
        # Copy framework inputs only, not a future application's source/dependencies
        # or its ignored personal/native configuration.
        ignored = shutil.ignore_patterns('__pycache__', '*.pyc', '.env', '.env.*',
                                         'CLAUDE.local.md', 'settings.local.json',
                                         'framework.local.json', 'framework-manifest.json')
        for relative in ('.claude/skills', '.claude/agents', '.claude/framework', 'docs',
                         'scripts', 'reports', 'integrations', 'evaluation', 'examples',
                         'profiles', 'templates', 'governance', 'validation', 'orchestration'):
            if (ROOT / relative).is_dir():
                shutil.copytree(ROOT / relative, self.root / relative, ignore=ignored)
        for name in ('README.md', 'CONTRIBUTING.md', 'STATE.md', 'ROADMAP.md', 'LICENSE.md', 'SECURITY.md', 'THIRD_PARTY_NOTICES.md'):
            shutil.copyfile(ROOT / name, self.root / name)

        shutil.copyfile(ROOT / '.claude/settings.json', self.root / '.claude/settings.json')

    def test_argument_hint_drift_is_detected(self):
        path = self.root / '.claude/skills/unit-testing/SKILL.md'
        path.write_text(path.read_text(encoding='utf-8').replace('argument-hint:', 'other-hint:'), encoding='utf-8')
        self.assertIn('skill argument hint drift: unit-testing', docs.verify(self.root)['errors'])

    def test_runtime_requirement_cannot_silently_become_optional(self):
        path = self.root / '.claude/skills/unit-testing/SKILL.md'
        path.write_text(path.read_text(encoding='utf-8').replace('| Required before assertions |', '| Optional |'), encoding='utf-8')
        self.assertIn('runtime input contract drift: unit-testing', docs.verify(self.root)['errors'])

    def test_manual_requirement_cannot_drift_from_runtime(self):
        path = self.root / 'docs/reference/skills/unit-testing.md'
        path.write_text(path.read_text(encoding='utf-8').replace('| Required before assertions |', '| Optional |'), encoding='utf-8')
        self.assertIn('documented input contract drift: unit-testing', docs.verify(self.root)['errors'])

    def test_omission_behavior_drift_is_detected(self):
        path = self.root / 'docs/reference/skills/project-status.md'
        row = next(item for item in json.loads((self.root / 'docs/reference/catalog.json').read_text(encoding='utf-8'))['skills'] if item['name'] == 'project-status')
        path.write_text(path.read_text(encoding='utf-8').replace(row['no_arguments'], 'Unspecified default.'), encoding='utf-8')
        self.assertIn('documented invocation example/default drift: project-status:no_arguments', docs.verify(self.root)['errors'])

    def test_missing_direct_procedure_is_reported(self):
        (self.root / '.claude/skills/unit-testing/references/workflow.md').unlink()
        self.assertIn('missing direct skill procedure: unit-testing', docs.verify(self.root)['errors'])

    def test_missing_full_argument_binding_is_detected(self):
        path = self.root / '.claude/skills/unit-testing/SKILL.md'
        path.write_text(path.read_text(encoding='utf-8').replace('$ARGUMENTS', 'unbound request'), encoding='utf-8')
        self.assertIn('skill invocation binding drift: unit-testing', docs.verify(self.root)['errors'])

    def test_quoted_metadata_keeps_colons_and_escapes(self):
        path = self.root / '.claude/skills/unit-testing/SKILL.md'
        text = path.read_text(encoding='utf-8').splitlines()
        value = 'Creates tests: handles "quoted" context.'
        text = ['description: ' + json.dumps(value) if line.startswith('description:') else line for line in text]
        path.write_text('\n'.join(text) + '\n', encoding='utf-8')
        self.assertEqual(docs.metadata(path)['description'], value)

    def test_missing_semantic_fixtures_are_not_counted_as_executed(self):
        path = self.root / 'evaluation/skill-authoring-cases.json'
        value = json.loads(path.read_text(encoding='utf-8'));value['cases'] = [case for case in value['cases'] if case['skill'] != 'unit-testing']
        path.write_text(json.dumps(value), encoding='utf-8')
        result = docs.verify(self.root)
        self.assertIn('missing semantic scenarios: unit-testing', result['errors'])
        self.assertIs(result['semantic_scenarios_executed'], False)

    def test_source_hook_drift_is_reported(self):
        (self.root / '.claude/settings.json').write_text('{}', encoding='utf-8')
        self.assertIn('source template hook settings differ from canonical reviewed entries', docs.verify(self.root)['errors'])

    def test_missing_skill_manual_is_reported(self):
        (self.root / 'docs/reference/skills/backend-scaffold.md').unlink()
        result = docs.verify(self.root)
        self.assertEqual(result['status'], 'FAIL')
        self.assertTrue(any('missing component guide' in error for error in result['errors']))

    def test_native_invocation_metadata_drift_is_reported(self):
        path = self.root / 'docs/reference/catalog.json'
        value = json.loads(path.read_text(encoding='utf-8'))
        entry = next(item for item in value['skills'] if item['name'] == 'framework-audit')
        entry['model_invocation'] = True
        path.write_text(json.dumps(value), encoding='utf-8')
        result = docs.verify(self.root)
        self.assertTrue(any('skill metadata drift: framework-audit' in error for error in result['errors']))

    def test_changed_example_schema_pin_is_not_treated_as_complete(self):
        path = self.root / 'docs/examples/schema/clinic.sql'
        path.write_bytes(path.read_bytes() + b'-- changed documentation schema\n')
        result = docs.verify(self.root)
        self.assertTrue(any('example design remains pending' in error and 'schema_sha256' in error
                            for error in result['errors']))

    def test_svg_css_urls_and_animations_are_rejected(self):
        path = self.root / 'docs/assets/project-structure.svg'
        original = path.read_text(encoding='utf-8')
        for extra in ('<rect x="1" y="1" width="1" height="1" style="fill:url(https://example.invalid/a)"/>',
                      '<rect x="1" y="1" width="1" height="1" fill="url(https://example.invalid/a)"/>',
                      '<animate attributeName="fill" values="red;blue" dur="1s"/>',
                      '<set attributeName="fill" to="red"/>'):
            path.write_text(original.replace('</svg>', extra + '</svg>'), encoding='utf-8')
            result = docs.verify(self.root)
            self.assertTrue(any('SVG contains active/external content' in error for error in result['errors']))

    def test_native_example_hook_drift_is_reported(self):
        path = self.root / 'docs/examples/native/settings.path-guard.json'
        value = json.loads(path.read_text(encoding='utf-8'));value['hooks']['PreToolUse'][0]['hooks'][0]['timeout'] = 300
        path.write_text(json.dumps(value), encoding='utf-8')
        result = docs.verify(self.root)
        self.assertTrue(any('native example differs' in error for error in result['errors']))

    def test_invalid_native_json_is_reported_without_activation(self):
        path = self.root / 'docs/examples/native/settings.empty.json'
        path.write_text('{invalid', encoding='utf-8')
        result = docs.verify(self.root)
        self.assertTrue(any('invalid native example JSON' in error for error in result['errors']))

    def test_active_svg_content_is_rejected_without_rendering_it(self):
        path = self.root / 'docs/assets/project-structure.svg'
        value = path.read_text(encoding='utf-8').replace('</svg>', '<script>not executed</script></svg>')
        path.write_text(value, encoding='utf-8')
        result = docs.verify(self.root)
        self.assertTrue(any('SVG contains active/external content' in error for error in result['errors']))


if __name__ == '__main__':
    unittest.main()
