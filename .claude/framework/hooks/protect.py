#!/usr/bin/env python3
"""Optional PreToolUse path guard. Not a sandbox or shell parser."""
import json, sys
from pathlib import PurePath
try:
    event=json.load(sys.stdin)
    if event.get('tool_name') not in ('Read','Edit','Write'): sys.exit(0)
    value=event.get('tool_input',{}).get('file_path')
    if not isinstance(value,str): raise ValueError('missing file_path')
    p=PurePath(value)
    blocked=any(x in ('.ssh','.aws','.gnupg') for x in p.parts) or p.name in ('.env','credentials','id_rsa','id_ed25519') or p.name.startswith('.env.') and p.name not in ('.env.example','.env.sample')
    if blocked:
        print('Protected credential path. Use a sanitized fixture or obtain explicit human review.',file=sys.stderr)
        sys.exit(2)
except (ValueError,TypeError,AttributeError):
    print('Invalid path-guard input; refusing tool call.',file=sys.stderr)
    sys.exit(2)
