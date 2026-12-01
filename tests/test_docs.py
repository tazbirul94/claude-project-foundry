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
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('.git', '__pycache__', '*.pyc'))

    def test_missing_skill_manual_is_reported(self):
        (self.root / 'docs/reference/skills/backend-scaffold.md').unlink()
        result = docs.verify(self.root)
        self.assertEqual(result['status'], 'FAIL')
        self.assertTrue(any('missing component guide' in error for error in result['errors']))

    def test_native_invocation_metadata_drift_is_reported(self):
        path = self.root / 'docs/reference/catalog.json'
        value = json.loads(path.read_text())
        entry = next(item for item in value['skills'] if item['name'] == 'framework-audit')
        entry['model_invocation'] = True
        path.write_text(json.dumps(value))
        result = docs.verify(self.root)
        self.assertTrue(any('skill metadata drift: framework-audit' in error for error in result['errors']))

    def test_changed_example_schema_pin_is_not_treated_as_complete(self):
        path = self.root / 'docs/examples/schema/clinic.sql'
        path.write_bytes(path.read_bytes() + b'-- changed documentation schema\n')
        result = docs.verify(self.root)
        self.assertTrue(any('example design remains pending' in error and 'schema_sha256' in error
                            for error in result['errors']))

    def test_active_svg_content_is_rejected_without_rendering_it(self):
        path = self.root / 'docs/assets/project-structure.svg'
        value = path.read_text().replace('</svg>', '<script>not executed</script></svg>')
        path.write_text(value)
        result = docs.verify(self.root)
        self.assertTrue(any('SVG contains active/external content' in error for error in result['errors']))


if __name__ == '__main__':
    unittest.main()
