#!/usr/bin/env python3
"""Package only manifest-owned generated dashboard/handbook assets for Pages."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / '.cloudflare-dist'
MARKER = '.foundry-static-build'


def build():
    if OUTPUT.is_symlink() or (OUTPUT.exists() and not (OUTPUT / MARKER).is_file()):
        raise ValueError('Refusing to replace unowned or symlink build directory')
    subprocess.run([sys.executable, str(ROOT / 'scripts/docs.py'), '--root', str(ROOT)], check=True)
    subprocess.run([sys.executable, str(ROOT / '.claude/framework/skill_lab.py'), 'check'], cwd=ROOT, check=True)
    files = {}
    for folder, generator in (('docs/site', 'foundry-docs'), ('docs/skill-dashboard', 'foundry-skill-lab')):
        manifest = json.loads((ROOT / folder / 'manifest.json').read_text())
        if manifest.get('generator') != generator:
            raise ValueError('Unexpected generated asset manifest: ' + folder)
        for name, digest in manifest['files'].items():
            path = PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or not name.startswith(folder + '/'):
                raise ValueError('Invalid generated asset path')
            source = ROOT / name
            if any(p.is_symlink() for p in (source, *source.parents)):
                raise ValueError('Symlink generated asset refused')
            data = source.read_bytes()
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError('Generated asset changed: ' + name)
            files[name] = data
    with tempfile.TemporaryDirectory(prefix='foundry-pages-') as temporary:
        staged = Path(temporary) / 'site'
        staged.mkdir()
        for name, data in files.items():
            destination = staged / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
        (staged / '_redirects').write_text('/ /docs/skill-dashboard/ 302\n/docs/ /docs/site/ 302\n/docs/index.html /docs/site/ 302\n')
        (staged / 'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/docs/skill-dashboard/"><title>Engineering dashboard</title><p><a href="/docs/skill-dashboard/">Open the dashboard</a></p></html>\n')
        (staged / '404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Page not found</title><h1>Page not found</h1><p><a href="/">Back to dashboard</a></p></html>\n')
        (staged / '_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
        (staged / MARKER).write_text('Owned by scripts/build_cloudflare.py\n')
        if OUTPUT.exists():
            shutil.rmtree(OUTPUT)
        shutil.copytree(staged, OUTPUT)
    print(json.dumps({'output': str(OUTPUT), 'assets': len(files), 'scope': 'generated documentation only'}))


if __name__ == '__main__':
    build()
