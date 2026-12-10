"""Renderer safety, local routing and generated-output ownership; no browsers/network."""
from pathlib import Path
import importlib.util
import json
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('foundry_docs',ROOT/'scripts/docs.py')
docs=importlib.util.module_from_spec(spec);spec.loader.exec_module(docs)


class DocumentationSiteTests(unittest.TestCase):
    def fixture(self,body=b'# Example\n\nLocal handbook.'):
        return {'README.md':body,docs.ASSETS+'book.css':b'body{color:black}',docs.ASSETS+'book.js':b'/* local */'}

    def test_private_learning_and_raw_artifacts_cannot_enter_the_handbook(self):
        for prefix in ('docs/project/skill-lab/artifacts/', 'docs/project/skill-lab/learning/'):
            with self.subTest(prefix=prefix):
                files = self.fixture(('# Example\n\n[private](' + prefix + 'private.md)').encode())
                files[prefix + 'private.md'] = b'# Private project transcript'
                self.assertFalse(docs.allowed(prefix + 'private.md'))
                with self.assertRaisesRegex(ValueError, 'unsafe documentation link'):
                    docs.bundle(files)
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            secret = root / 'docs/project/skill-lab/learning/private.json'
            secret.parent.mkdir(parents=True);secret.write_text('{"private":true}')
            (root / 'README.md').write_text('# Public guide')
            self.assertNotIn(secret.relative_to(root).as_posix(), docs.read_tree(root))

    def test_workspace_data_uses_rendered_public_pages_and_same_routes(self):
        files=self.fixture(b'# Public guide\n\n[Next](docs/next.md)\n\n<script>unsafe()</script>')
        files['docs/next.md']=b'# Next guide\n\n## Acceptance criteria\n\nA concrete result.'
        files['.claude/framework/dashboard-assets/workspace.js']=b'/* workspace available */'
        files['docs/project/skill-lab/learning/private.md']=b'PRIVATE_TRANSCRIPT'
        output=docs.bundle(files)
        raw=output['docs/site/assets/handbook.js'].decode()
        data=json.loads(raw.removeprefix('window.FOUNDRY_HANDBOOK = ').removesuffix(';\n'))
        self.assertEqual({page['route'] for page in data['pages']},{'index.html','next.html'})
        self.assertNotIn('PRIVATE_TRANSCRIPT',raw)
        self.assertNotIn('<script>',raw)
        self.assertIn('data-workspace="./../skill-dashboard/index.html"',output['docs/site/next.html'].decode())
        self.assertIn('data-page-route="next.html"',output['docs/site/next.html'].decode())
        self.assertEqual(next(p for p in data['pages'] if p['route']=='next.html')['toc'],[['acceptance-criteria','Acceptance criteria']])

    def test_raw_html_and_dangerous_urls_are_not_executable(self):
        rendered,_=docs.markdown('# Example\n\n<script>alert(1)</script> [bad](javascript:alert)\n\n![remote](https://example.invalid/a.png)',lambda u,image=False: None if image or u.startswith('javascript:') else u)
        self.assertIn('&lt;script&gt;',rendered)
        self.assertNotIn('<script>',rendered);self.assertNotIn('href="javascript:',rendered);self.assertNotIn('<img',rendered)

    def test_code_preserves_indentation_and_is_not_link_parsed(self):
        rendered,_=docs.markdown('```python\n  print("<tag>")\n[not a link](bad)\n```',lambda *_:self.fail('code was interpreted as a link'))
        self.assertIn('  print(&quot;&lt;tag&gt;&quot;)',rendered)
        self.assertIn('[not a link](bad)',rendered);self.assertIn('aria-label="Copy code"',rendered)

    def test_tables_keep_pipes_inside_code_and_escaped_cells(self):
        rendered,_=docs.markdown('| Key | Value |\n|---|---|\n| `a|b` | x\\|y |',lambda u,_=False:u)
        self.assertEqual(rendered.count('<td>'),2)
        self.assertIn('<code>a|b</code>',rendered);self.assertIn('x|y',rendered)

    def test_admonitions_and_linear_diagram_have_semantic_output(self):
        rendered,_=docs.markdown('> [!IMPORTANT]\n> Required first.\n\n```mermaid\nflowchart LR\nA[Brief] --> B[Decision]\nB[Decision] --> C[Check]\n```',lambda u,_=False:u)
        self.assertIn('class="callout"',rendered);self.assertIn('class="workflow-chain"',rendered);self.assertEqual(rendered.count('<li>'),3)
        other,_=docs.markdown('```mermaid\nflowchart LR\nA[Brief] --> B[Decision]\nA[Brief] --> C[Check]\n```',lambda u,_=False:u)
        self.assertNotIn('workflow-chain',other);self.assertIn('<pre>',other)

    def test_duplicate_heading_anchors_are_unique(self):
        rendered,toc=docs.markdown('# Page\n\n## Inputs\n\nOne\n\n## Inputs\n\nTwo',lambda u,_=False:u)
        self.assertEqual([x[0] for x in toc],['inputs','inputs-1'])
        self.assertIn('id="inputs-1"',rendered)

    def test_dashboard_return_links_resolve_from_nested_pages(self):
        import posixpath
        import re
        files=self.fixture(b'# Example\n\n[Nested](docs/topic/deep.md)')
        files['docs/topic/deep.md']=b'# Nested page'
        result=docs.bundle(files)
        for path,body in result.items():
            if not path.endswith('.html'):
                continue
            links=re.findall(r'class="dashboard-return [^"]+" href="([^"]+)"',body.decode())
            self.assertEqual(len(links),2)
            for link in links:
                self.assertEqual(posixpath.normpath(posixpath.join(posixpath.dirname(path),link)),
                                 'docs/skill-dashboard/index.html')

    def test_local_links_and_attachments_are_bundled_without_remote_assets(self):
        files=self.fixture(b'# Example\n\n[Guide](docs/guide.md) ![picture](docs/pic.png) [Remote](https://example.invalid/)')
        files['docs/guide.md']=b'# Guide\n\n[Contract](contract.json)';files['docs/contract.json']=b'{"a":1}';files['docs/pic.png']=b'fixture'
        result=docs.bundle(files)
        self.assertIn('docs/site/guide.html',result)
        self.assertIn('docs/site/_files/docs/contract.json.txt',result)
        self.assertIn('docs/site/_files/docs/pic.png',result)
        self.assertIn(b'connect-src',result['docs/site/index.html'])
        self.assertIn(b'https://example.invalid/',result['docs/site/index.html'])

    def test_missing_traversal_and_private_targets_are_rejected(self):
        for target in ['missing.md','../escape.md','CLAUDE.local.md']:
            with self.subTest(target=target),self.assertRaises(ValueError):
                docs.bundle(self.fixture(('# Example\n\n[Link]('+target+')').encode()))

    def test_owned_rebuild_check_and_unowned_collision(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve();result=docs.bundle(self.fixture())
            docs.write(root,result);docs.write(root,result,True)
            (root/'docs/site/index.html').write_text('user edit')
            with self.assertRaisesRegex(ValueError,'was edited'):docs.write(root,result)
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve();p=root/'docs/site/index.html';p.parent.mkdir(parents=True);p.write_text('unrelated')
            with self.assertRaisesRegex(ValueError,'collision'):docs.write(root,result)
            self.assertEqual(p.read_text(),'unrelated')

    def test_output_symlink_and_forged_manifest_paths_are_refused(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve();outside=root/'outside';outside.mkdir();(root/'docs').mkdir();(root/'docs/site').symlink_to(outside,target_is_directory=True)
            with self.assertRaisesRegex(ValueError,'symlink'):docs.write(root,docs.bundle(self.fixture()))
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve();p=root/'docs/site/manifest.json';p.parent.mkdir(parents=True)
            p.write_text(json.dumps({'generator':'foundry-docs','schema_version':1,'files':{'../escape':'bad'}}))
            with self.assertRaisesRegex(ValueError,'invalid managed'):docs.write(root,docs.bundle(self.fixture()))

    def test_rebuild_detects_stale_markdown(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve();docs.write(root,docs.bundle(self.fixture()))
            with self.assertRaisesRegex(ValueError,'stale'):docs.write(root,docs.bundle(self.fixture(b'# Changed')),True)


if __name__=='__main__':unittest.main()
