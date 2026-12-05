#!/usr/bin/env python3
"""Read-only guided design questions and choice/schema checks; no design is auto-selected."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
from pathlib import Path
import sys

_spec = importlib.util.spec_from_file_location('foundry_engine', Path(__file__).with_name('framework.py'))
engine = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(engine)
SECTIONS = ('foundation', 'structure', 'behavior', 'data', 'backend', 'delivery')
DETAILS = {'schema_path', 'schema_sha256', 'backend_other', 'frontend_other', 'module_architecture_custom',
           'database_other', 'authentication_other', 'event_transport_other',
           'saga_participants', 'read_model_plan', 'notes'}


def catalog(root: Path) -> list[dict]:
    value = engine.read_json(engine.safe(root, '.claude/framework/design-options.json'))
    if type(value.get('schema_version')) is not int or value['schema_version'] != 1:
        raise ValueError('unsupported design catalog schema')
    questions = value.get('questions')
    if not isinstance(questions, list) or not questions:
        raise ValueError('design catalog must contain questions')
    ids = set()
    for question in questions:
        if (not isinstance(question, dict) or not isinstance(question.get('id'), str)
                or question['id'] in ids or question.get('section') not in SECTIONS
                or not isinstance(question.get('question'), str)
                or not isinstance(question.get('options'), list) or not question['options']):
            raise ValueError('invalid design question')
        ids.add(question['id'])
        options = question['options']
        if not all(isinstance(item, dict) and all(isinstance(item.get(key), str) and item[key]
                   for key in ('value', 'label', 'tradeoff')) for item in options):
            raise ValueError('invalid design options')
        if len({item['value'] for item in options}) != len(options):
            raise ValueError('duplicate design option value')
    for question in questions:
        condition = question.get('when', {})
        if not isinstance(condition, dict) or any(
                key not in ids or not isinstance(values, list) or not all(isinstance(x, str) for x in values)
                for key, values in condition.items()):
            raise ValueError('invalid design question condition')
    by_id = {question['id']: question for question in questions}
    for question in questions:
        for key, values in question.get('when', {}).items():
            supported = {item['value'] for item in by_id[key]['options']}
            if not values or not set(values) <= supported:
                raise ValueError('unsupported option in design condition')
    visited, visiting = set(), set()
    def visit(key):
        if key in visiting:
            raise ValueError('cyclic design question conditions')
        if key in visited:
            return
        visiting.add(key)
        for dependency in by_id[key].get('when', {}):
            visit(dependency)
        visiting.remove(key)
        visited.add(key)
    for key in by_id:
        visit(key)
    return questions


def inspect(root: Path, relative: str) -> dict:
    questions = catalog(root)
    path = engine.safe(root, relative)
    value = engine.read_json(path) if path.exists() else {}
    if set(value) - {'schema_version', 'choices', 'confirmed', 'confirmed_details', 'details'}:
        raise ValueError('unsupported design answer fields')
    if type(value.get('schema_version', 1)) is not int or value.get('schema_version', 1) != 1:
        raise ValueError('unsupported design answers schema')
    choices, confirmed, details = value.get('choices', {}), value.get('confirmed', {}), value.get('details', {})
    by_id = {question['id']: question for question in questions}
    if not isinstance(choices, dict) or set(choices) - set(by_id):
        raise ValueError('unknown design choice id')
    for key, answer in choices.items():
        if not isinstance(answer, str) or answer not in {item['value'] for item in by_id[key]['options']}:
            raise ValueError('unsupported option for ' + key)
    if (not isinstance(confirmed, dict) or set(confirmed) - set(choices)
            or not all(isinstance(answer, str) and answer == choices[key] for key, answer in confirmed.items())):
        raise ValueError('confirmed must map each choice id to its current option value; changed answers need new confirmation')
    if (not isinstance(details, dict) or set(details) - DETAILS
            or not all(isinstance(item, str) for item in details.values())):
        raise ValueError('unsupported design detail fields/types')
    confirmed_details = value.get('confirmed_details', {})
    if (not isinstance(confirmed_details, dict) or set(confirmed_details) - (DETAILS - {'notes', 'schema_sha256'})
            or not all(isinstance(answer, str) and answer == details.get(key) for key, answer in confirmed_details.items())):
        raise ValueError('confirmed_details must bind each acknowledged detail to its current text; changed details need new confirmation')
    pending, active = [], []
    def require_detail(key, reason):
        if not details.get(key, '').strip():
            pending.append({'id': key, 'reason': reason})
        elif key not in confirmed_details:
            pending.append({'id': key, 'reason': 'detail text not confirmed'})
    for question in questions:
        conditions = question.get('when', {})
        applicable = all(choices.get(key) in allowed for key, allowed in conditions.items())
        if (question['id'] in choices and conditions and all(key in choices for key in conditions)
                and not applicable):
            raise ValueError('inapplicable/stale conditional choice: ' + question['id'])
        if applicable:
            active.append(question)
            if question['id'] not in choices or question['id'] not in confirmed:
                pending.append({'id': question['id'], 'reason': 'unanswered' if question['id'] not in choices else 'not confirmed'})
    if choices.get('saga') == 'choreographed' and choices.get('communication') == 'synchronous':
        raise ValueError('choreographed saga needs event communication; resolve the contradictory choices')
    for key, answer in choices.items():
        if answer in ('other', 'custom'):
            detail = key + '_' + answer
            require_detail(detail, 'describe the custom choice')
    if choices.get('saga') in ('orchestrated', 'choreographed'):
        require_detail('saga_participants', 'name participants and failure/compensation boundaries')
    if choices.get('read_write') == 'cqrs-projections':
        require_detail('read_model_plan', 'describe projection storage, synchronization and rebuild semantics')
    schema_evidence = None
    if choices.get('model_source') == 'schema':
        relative_schema = details.get('schema_path', '').strip()
        require_detail('schema_path', 'supply a repository-local schema file; no dummy fallback')
        if relative_schema:
            schema = engine.safe(root, relative_schema)
            if not schema.exists():
                pending.append({'id': 'schema_path', 'reason': 'schema file not found; dependent generation must wait'})
            else:
                if schema.suffix.lower() not in ('.sql', '.json', '.yaml', '.yml', '.prisma', '.dbml', '.md'):
                    raise ValueError('use a sanitized schema artifact, not a credential/configuration file')
                if schema.name in ('.env', 'credentials.json'):
                    raise ValueError('credential-like files are not schema artifacts')
                digest = hashlib.sha256(schema.read_bytes()).hexdigest()
                expected = details.get('schema_sha256', '')
                if expected and not re.fullmatch(r'[0-9a-f]{64}', expected):
                    raise ValueError('schema_sha256 must be a lowercase SHA-256 digest')
                if expected != digest:
                    pending.append({'id': 'schema_sha256', 'reason': 'inspect and pin the current schema; absent/changed digest blocks dependent generation'})
                schema_evidence = {'path': relative_schema, 'sha256': digest, 'pinned': expected == digest,
                                   'compatibility': 'NOT_VERIFIED; artifact hash binding is not semantic review, never executed'}
    return {'status': 'AWAITING_ANSWERS' if pending else 'CHOICES_RECORDED',
            'pending': pending, 'active_questions': active, 'choices': choices,
            'confirmed': confirmed, 'confirmed_details': confirmed_details, 'confirmation_scope': 'self-reported value-bound records, not proof of actual user interaction', 'schema_evidence': schema_evidence,
            'omissions': {key: choices[key] for key in ('validation', 'authentication', 'tests')
                          if choices.get(key) in ('none', 'defer')},
            'semantic_design_review': 'NOT_VERIFIED', 'application_correctness': 'NOT_VERIFIED'}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('interview', 'check'):
        command = commands.add_parser(name)
        command.add_argument('--target', default='.')
        command.add_argument('--answers', default='docs/project/design.json', help='scoped JSON path; this tool never writes it')
        command.add_argument('--section', choices=SECTIONS)
    args = parser.parse_args()
    try:
        record = inspect(engine.target_path(args.target), args.answers)
        active = record.pop('active_questions')
        if args.command == 'interview':
            ids = {item['id'] for item in record['pending']}
            record['questions'] = [question for question in active if question['id'] in ids
                                   and (not args.section or question['section'] == args.section)]
            record['interaction'] = 'ask at most three questions at a time; no automatic defaults or confirmations'
        print(json.dumps(record, indent=2))
        return 2 if args.command == 'check' and record['pending'] else 0
    except (ValueError, OSError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
