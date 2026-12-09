#!/usr/bin/env python3
"""Offline handbook coverage/link/example checks. Never activates native examples."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import re
import struct
import sys
from urllib.parse import unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ('Purpose', 'When to use', 'When not to use', 'Invocation', 'Inputs',
            'What it does', 'Outputs and ownership', 'Questions and decisions',
            'Permissions and side effects', 'Validation and completion',
            'Failure and recovery', 'Example', 'Related components')


def metadata(path: Path) -> dict:
    parts = path.read_text(encoding='utf-8').split('---', 2)
    if len(parts) != 3 or parts[0].strip():
        raise ValueError('missing frontmatter: ' + str(path))
    fields = {}
    for line in parts[1].strip().splitlines():
        key, value = line.split(':', 1);key = key.strip();value = value.strip()
        if key in fields:
            raise ValueError('duplicate frontmatter key: ' + key)
        fields[key] = json.loads(value) if value.startswith('"') else value
    return fields


def without_fences(text: str) -> str:
    return re.sub(r'^```[^\n]*\n.*?^```[^\n]*$', '', text, flags=re.M | re.S)


def anchors(text: str) -> set[str]:
    result, counts = set(), {}
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', without_fences(text), re.M):
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        count = counts.get(slug, 0);counts[slug] = count + 1
        result.add(slug + ('-' + str(count) if count else ''))
    result.update(re.findall(r'\bid=["\']([^"\']+)["\']', text))
    return result


def verify(root: Path) -> dict:
    root = root.resolve()
    errors = []
    index_path = root / 'docs/reference/catalog.json'
    index = json.loads(index_path.read_text(encoding='utf-8'))
    if index.get('schema_version') != 1:
        raise ValueError('unsupported documentation catalog version')
    counts = {}
    for kind, plural in (('skill', 'skills'), ('agent', 'agents')):
        sources = list((root / '.claude' / plural).glob('*/SKILL.md' if kind == 'skill' else '*.md'))
        actual = {metadata(path)['name']: path for path in sources}
        rows = index[plural]
        if len({row['name'] for row in rows}) != len(rows) or {row['name'] for row in rows} != set(actual):
            errors.append(plural + ': documentation inventory differs from actual native files')
        counts[plural] = len(actual)
        for row in rows:
            source = root / row['source'];guide = root / row['guide']
            if row['name'] not in actual or source != actual.get(row['name']):
                errors.append('incorrect source mapping: ' + row['name']);continue
            meta = metadata(source)
            if kind == 'skill':
                if type(row['model_invocation']) is not bool or row['invocation'] != '/' + meta['name'] or row['model_invocation'] != (meta.get('disable-model-invocation') != 'true'):
                    errors.append('skill metadata drift: ' + row['name'])
                hint = meta.get('argument-hint')
                inputs = row.get('inputs')
                if not isinstance(hint, str) or not hint or hint != row.get('argument_hint'):
                    errors.append('skill argument hint drift: ' + row['name'])
                runtime = source.read_text(encoding='utf-8').split('---', 2)[2]
                if not isinstance(inputs, list) or not inputs or any(
                        not isinstance(item, dict) or set(item) != {'name','required','when_omitted'} or
                        any(not isinstance(value,str) or not value.strip() for value in item.values()) for item in inputs):
                    errors.append('invalid skill input contract: ' + row['name'])
                else:
                    contract_lines = ['| ' + item['name'] + ' | ' + item['required'] + ' | ' + item['when_omitted'] + ' |' for item in inputs]
                    if len({item['name'] for item in inputs}) != len(inputs):
                        errors.append('duplicate skill input: ' + row['name'])
                    for line in contract_lines:
                        if line not in runtime:
                            errors.append('runtime input contract drift: ' + row['name'])
                for key in ('minimal_example','full_example','no_arguments'):
                    value = row.get(key)
                    if not isinstance(value,str) or not value.strip() or value not in runtime:
                        errors.append('runtime invocation example/default drift: ' + row['name'] + ':' + key)
                reference = source.parent / 'references/workflow.md'
                if not reference.is_file():
                    errors.append('missing direct skill procedure: ' + row['name'])
                if runtime.count('$ARGUMENTS') != 1:
                    errors.append('skill invocation binding drift: ' + row['name'])
            elif row['tools'] != [item.strip() for item in meta['tools'].split(',')] or row['model'] != meta['model']:
                errors.append('agent metadata drift: ' + row['name'])
            if not guide.is_file():
                errors.append('missing component guide: ' + row['guide']);continue
            text = guide.read_text(encoding='utf-8')
            if kind == 'skill':
                if isinstance(inputs, list) and all(isinstance(item,dict) and set(item)=={'name','required','when_omitted'} and all(isinstance(v,str) for v in item.values()) for item in inputs):
                    for item in inputs:
                        line = '| ' + item['name'] + ' | ' + item['required'] + ' | ' + item['when_omitted'] + ' |'
                        if line not in text:errors.append('documented input contract drift: ' + row['name'])
                for key in ('minimal_example','full_example','no_arguments'):
                    if not isinstance(row.get(key),str) or row[key] not in text:
                        errors.append('documented invocation example/default drift: ' + row['name'] + ':' + key)
            for section in SECTIONS:
                if '## ' + section + '\n' not in text:
                    errors.append(f'{row["guide"]}: missing section {section}')
    scenarios = json.loads((root / 'evaluation/skill-authoring-cases.json').read_text(encoding='utf-8'))
    cases = scenarios.get('cases')
    skill_names = {row['name'] for row in index['skills']}
    if scenarios.get('schema_version') != 1 or not isinstance(cases,list) or any(
            not isinstance(case,dict) or set(case) != {'id','skill','request','expected'} or
            any(not isinstance(value,str) or not value.strip() for value in case.values()) for case in (cases if isinstance(cases,list) else [])):
        errors.append('invalid semantic scenario fixtures');cases = []
    if len({case['id'] for case in cases}) != len(cases) or any(case['skill'] not in skill_names for case in cases):
        errors.append('semantic scenario identity/skill drift')
    for name in skill_names:
        if sum(case['skill'] == name for case in cases) < 3:
            errors.append('missing semantic scenarios: ' + name)
    for relative in index['required_pages'] + index['assets']:
        if not (root / relative).is_file():errors.append('missing handbook artifact: ' + relative)
    links_checked = 0
    for path in [root / 'README.md', *(root / 'docs').rglob('*.md')]:
        text = without_fences(path.read_text(encoding='utf-8'))
        for value in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', text):
            if re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:', value):continue
            target, _, fragment = value.partition('#')
            target = unquote(target)
            resolved = (root / target.lstrip('/') if target.startswith('/') else path.parent / target).resolve() if target else path
            if not resolved.is_relative_to(root):
                errors.append(f'{path.relative_to(root)}: nonportable link outside project {value}');continue
            if not resolved.exists():errors.append(f'{path.relative_to(root)}: missing link {value}')
            elif fragment and resolved.suffix == '.md' and unquote(fragment) not in anchors(resolved.read_text(encoding='utf-8')):
                errors.append(f'{path.relative_to(root)}: missing anchor {value}')
            links_checked += 1
    svg = root / 'docs/assets/project-structure.svg'
    if svg.exists():
        tree = ET.parse(svg).getroot()
        allowed = {
            'svg': {'width','height','viewBox','role','aria-labelledby'},
            'title': {'id'}, 'desc': {'id'}, 'defs': set(),
            'marker': {'id','viewBox','refX','refY','markerWidth','markerHeight','orient'},
            'path': {'d','fill'},
            'rect': {'x','y','width','height','rx','fill','stroke','stroke-width'},
            'g': {'font-family','fill'},
            'text': {'x','y','font-size','font-weight','fill','letter-spacing','font-family','text-anchor'},
            'line': {'x1','y1','x2','y2','stroke','stroke-width'},
            'circle': {'cx','cy','r','fill'}, 'polygon': {'points','fill'},
        }
        for element in tree.iter():
            namespace, tag = element.tag[1:].split('}', 1) if element.tag.startswith('{') else ('', element.tag)
            if (namespace != 'http://www.w3.org/2000/svg' or tag not in allowed
                    or set(element.attrib) - allowed.get(tag, set())
                    or any(re.search(r'url\s*\(|javascript:|data:', value, re.I) for value in element.attrib.values())):
                errors.append('structure SVG contains active/external content or unsupported generated vocabulary')
        text = svg.read_text(encoding='utf-8')
        if f'{counts["skills"]} skill definitions' not in text:
            errors.append('structure SVG skill count drift')
        png = root / 'docs/assets/project-structure.png'
        if png.exists():
            data = png.read_bytes()
            if data[:8] != b'\x89PNG\r\n\x1a\n' or len(data) < 24:
                errors.append('structure preview is not a PNG header')
            elif struct.unpack('>II', data[16:24]) != (int(tree.attrib['width']), int(tree.attrib['height'])):
                errors.append('structure PNG dimensions differ from SVG; check crop/aspect ratio')
    # Execute only the reviewed local read-only inspector on explicitly synthetic records.
    design_path = root / 'scripts/design.py'
    spec = importlib.util.spec_from_file_location('foundry_documentation_design', design_path)
    design = importlib.util.module_from_spec(spec);spec.loader.exec_module(design)
    for relative in index['examples']:
        record = design.inspect(root, relative)
        if record['pending']:
            errors.append(relative + ': example design remains pending: ' + ', '.join(item['id'] for item in record['pending']))
        if record['application_correctness'] != 'NOT_VERIFIED' or record['semantic_design_review'] != 'NOT_VERIFIED':
            errors.append(relative + ': example incorrectly claims semantic/application verification')
    active = json.loads((root / '.claude/settings.json').read_text(encoding='utf-8'))
    if active != {'hooks': {'SessionStart': [design.engine.session_start_entry()], 'PreToolUse': [design.engine.path_guard_entry()]}}:
        errors.append('source template hook settings differ from canonical reviewed entries')
    for example in index['native_examples']:
        relative = example['path']
        try:
            value = json.loads((root / relative).read_text(encoding='utf-8'))
        except (ValueError, OSError) as error:
            errors.append(relative + ': invalid native example JSON: ' + str(error));continue
        expected = {
            'empty-settings': {},
            'empty-mcp': {'mcpServers': {}},
            'path-guard-settings': {'hooks': {'PreToolUse': [design.engine.path_guard_entry()]}},
        }
        if example['kind'] not in expected or value != expected[example['kind']]:
            errors.append(relative + ': inactive native example differs from its declared/canonical shape')
    return {'status': 'FAIL' if errors else 'PASS', 'components': counts,
            'links_checked': links_checked, 'design_examples_checked': len(index['examples']), 'native_examples_checked': len(index['native_examples']), 'semantic_scenario_fixtures_linted': len(cases), 'semantic_scenarios_executed': False,
            'errors': errors, 'limits': 'offline structural/source-alignment checks only; no native activation, network, model calls or app tests'}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        result = verify(args.root)
    except (ValueError, KeyError, TypeError, OSError, ET.ParseError, struct.error) as error:
        result = {'status': 'FAIL', 'errors': [str(error)], 'limits': 'documentation checks aborted; no success claim'}
    print(json.dumps(result, indent=2))
    return int(result['status'] != 'PASS')


if __name__ == '__main__':
    sys.exit(main())
