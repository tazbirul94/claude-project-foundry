from pathlib import Path
import importlib.util
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('serve_docs',ROOT/'scripts/serve_docs.py');docs=importlib.util.module_from_spec(s);s.loader.exec_module(docs)

class PreviewTests(unittest.TestCase):
 def setUp(self):
  t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name).resolve()
  for rel,data in [('docs/site/index.html','<h1>Handbook</h1>'),('docs/site/assets/book.css','body{}'),('docs/skill-dashboard/index.html','<h1>Dashboard</h1>'),('.env','private')]:
   p=self.root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data)
  self.server=docs.make_server(self.root,0);self.addCleanup(self.server.server_close)
  thread=threading.Thread(target=self.server.serve_forever,daemon=True);thread.start();self.addCleanup(self.server.shutdown)
  self.base='http://127.0.0.1:'+str(self.server.server_port)
 def get(self,path):return urllib.request.urlopen(self.base+path,timeout=3)
 def test_requested_alias_and_root_redirect_to_working_book(self):
  for path in ('/docs/index.html','/docs/'):
   with self.get(path) as r:self.assertTrue(r.url.endswith('/docs/site/index.html'));self.assertIn(b'Handbook',r.read())
 def test_root_opens_dashboard(self):
  for path in ('/','/index.html'):
   with self.get(path) as r:self.assertTrue(r.url.endswith('/docs/skill-dashboard/index.html'));self.assertIn(b'Dashboard',r.read())
 def test_assets_and_dashboard_and_head(self):
  for path in ('/docs/site/assets/book.css','/docs/skill-dashboard/index.html'):
   with self.get(path) as r:self.assertEqual(r.status,200)
  with urllib.request.urlopen(urllib.request.Request(self.base+'/docs/index.html',method='HEAD'),timeout=3) as r:self.assertEqual(r.status,200);self.assertEqual(r.read(),b'')
 def test_private_paths_traversal_and_listings_are_not_served(self):
  (self.root/'docs/site/leak.txt').symlink_to(self.root/'.env')
  for path in ('/.env','/README.md','/docs/site/assets/','/docs/site/%2e%2e/%2e%2e/.env','/docs/site/leak.txt'):
   with self.assertRaises(urllib.error.HTTPError) as ctx:self.get(path)
   self.assertEqual(ctx.exception.code,404);ctx.exception.close()
 def test_missing_book_and_source_default_root(self):
  self.assertEqual(docs.default_root(),ROOT)
  with self.assertRaises(ValueError):docs.make_server(self.root/'missing',0)
