#!/usr/bin/env python3
"""Serve generated handbook/dashboard files on loopback; no project writes or execution."""
import argparse
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit


def default_root():
    script=Path(__file__).resolve()
    return script.parents[2] if script.parent.name=='framework' and script.parent.parent.name=='.claude' else script.parents[1]


class DocumentationHandler(SimpleHTTPRequestHandler):
    def __init__(self,*args,root,**kwargs):
        self.root=Path(root)
        super().__init__(*args,directory=str(self.root),**kwargs)

    def send_head(self):
        path=unquote(urlsplit(self.path).path)
        if path in ('/','/index.html','/docs/','/docs/index.html'):
            destination='/docs/skill-dashboard/index.html' if path in ('/','/index.html') else '/docs/site/index.html'
            if self.command=='HEAD':
                path=destination
            else:
                self.send_response(302)
                self.send_header('Location',destination)
                self.send_header('Content-Length','0')
                self.end_headers()
                return None
        if path=='/docs/site/':path+="index.html"
        if path=='/docs/skill-dashboard/':path+="index.html"
        if '\\' in path or '\x00' in path or '..' in path.split('/') or not path.startswith(('/docs/site/','/docs/skill-dashboard/')):
            self.send_error(404,'Generated documentation only')
            return None
        target=self.root/path.lstrip('/')
        # Only regular generated files; no directory listings or symlink traversal.
        for p in (target,*target.parents):
            if p==self.root.parent:break
            if p.is_symlink():
                self.send_error(404,'Symlink refused')
                return None
        if not target.is_file():
            self.send_error(404,'Generated file not found')
            return None
        try:
            stream=target.open('rb')
            info=os.fstat(stream.fileno())
        except OSError:
            self.send_error(404,'Generated file not found')
            return None
        self.send_response(200)
        self.send_header('Content-Type',self.guess_type(str(target)))
        self.send_header('Content-Length',str(info.st_size))
        self.send_header('Last-Modified',self.date_time_string(info.st_mtime))
        self.end_headers()
        return stream


def make_server(root,port):
    root=Path(root).resolve()
    if not (root/'docs/site/index.html').is_file():
        raise ValueError('Handbook missing under '+str(root)+'; build it with scripts/docs.py or .claude/framework/docs.py first.')
    return ThreadingHTTPServer(('127.0.0.1',port),partial(DocumentationHandler,root=root))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=default_root(),help='project root; defaults to this helper\'s project, independent of shell cwd')
    p.add_argument('--port',type=int,default=8000)
    a=p.parse_args()
    try:
        with make_server(a.root,a.port) as server:
            print('Open dashboard: http://127.0.0.1:'+str(server.server_port)+'/',flush=True)
            print('Handbook: http://127.0.0.1:'+str(server.server_port)+'/docs/index.html',flush=True)
            print('Dashboard: http://127.0.0.1:'+str(server.server_port)+'/docs/skill-dashboard/index.html',flush=True)
            server.serve_forever()
    except KeyboardInterrupt:return 0
    except (OSError,ValueError) as exc:p.error(str(exc))

if __name__=='__main__':main()
