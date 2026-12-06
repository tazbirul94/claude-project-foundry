#!/usr/bin/env python3
"""Local source-bound gate receipts and explicit, self-reported semantic review records."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import importlib.util
_engine_spec = importlib.util.spec_from_file_location("foundry_engine", Path(__file__).with_name("framework.py"))
framework = importlib.util.module_from_spec(_engine_spec)
_engine_spec.loader.exec_module(framework)

RECEIPT = '.claude/review-evidence.json'
REVIEWS = 'docs/project/reviews/'


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2) + '\n').encode()


def snapshot(root):
    """Git-visible regular file bytes, including untracked/nonignored; exclude journal only.

    Ignored files, Git metadata and review records are explicitly outside coverage.
    Config bytes are covered separately because gate configuration is ignored.
    """
    result = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                            cwd=root, capture_output=True, check=True)
    files = {}
    for raw in sorted(set(result.stdout.split(b'\0')) - {b''}):
        name = raw.decode('utf-8', errors='strict')
        if name.startswith(REVIEWS) or name == RECEIPT:
            continue
        path = framework.safe(root, name)
        files[name] = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else 'DELETED'
    head = subprocess.run(['git', 'rev-parse', '--verify', 'HEAD'], cwd=root, capture_output=True)
    return {'head': head.stdout.decode().strip() if head.returncode == 0 else 'UNBORN',
            'files_sha256': hashlib.sha256(encoded(files)).hexdigest(), 'file_count': len(files)}


def config(root):
    gates = framework.project_gates(root)
    data = {'gates': gates}
    return gates, hashlib.sha256(encoded(data)).hexdigest()


def record_path(root, identifier):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,63}', identifier):
        raise ValueError('id must be 1..64 lowercase letters, digits or hyphens')
    return framework.safe(root, REVIEWS + identifier + '.json')


def prepare(root, args):
    path = record_path(root, args.id)
    data = {'schema_version': 1, 'id': args.id, 'source': snapshot(root),
            'scope': 'PENDING', 'acceptance_evidence': 'PENDING',
            'security_evidence': 'PENDING', 'claim_evidence': 'PENDING',
            'adr_impact': 'PENDING', 'independent_review': 'UNVERIFIED',
            'review_evidence': 'PENDING', 'rounds': 0, 'blockers': [], 'lessons': []}
    print(encoded(data).decode(), end='')
    if args.apply:
        if path.exists():
            raise ValueError('review exists; preserve and edit it, or use a new id')
        framework.atomic(path, encoded(data))
    return 0


def run(root, args):
    gates, digest = config(root)
    if not args.execute:
        print(json.dumps({'status': 'PLAN', 'gates': gates}, indent=2))
        return 0
    before = snapshot(root)
    results = []
    for gate in gates:
        try:
            p = subprocess.run(gate['argv'], cwd=root, capture_output=True,
                               timeout=gate.get('timeout', 60))
            sys.stdout.buffer.write(p.stdout);sys.stdout.buffer.flush()
            sys.stderr.buffer.write(p.stderr);sys.stderr.buffer.flush()
            result = {'name': gate['name'], 'exit_code': p.returncode,
                      'status': 'PASS' if p.returncode == 0 else 'FAIL',
                      'stdout_sha256': hashlib.sha256(p.stdout).hexdigest(),
                      'stderr_sha256': hashlib.sha256(p.stderr).hexdigest()}
        except (OSError, subprocess.TimeoutExpired) as exc:
            print(str(exc), file=sys.stderr)
            result = {'name': gate['name'], 'status': 'FAIL', 'exit_code': None}
        result['blocking'] = gate.get('blocking', True)
        results.append(result)
    after = snapshot(root)
    _, final_digest = config(root)
    passed = bool(results) and any(x['blocking'] for x in results) and all(
        x['status'] == 'PASS' for x in results if x['blocking'])
    passed = passed and before == after and digest == final_digest
    receipt = {'schema_version': 1, 'source': before, 'config_sha256': digest,
               'status': 'PASS' if passed else 'FAILED_OR_CHANGED', 'gates': results,
               'limits': 'Editable local receipt, not signed attestation. Ignored files and review records excluded.'}
    framework.atomic(framework.safe(root, RECEIPT), encoded(receipt))
    print(json.dumps({'receipt': RECEIPT, 'status': receipt['status']}, indent=2))
    return 0 if passed else 1


def assessment(root, args):
    data = framework.read_json(record_path(root, args.id))
    receipt_path = framework.safe(root, RECEIPT)
    receipt = framework.read_json(receipt_path) if receipt_path.exists() else {}
    current = snapshot(root)
    _, digest = config(root)
    issues = []
    for key in ('scope', 'acceptance_evidence', 'security_evidence', 'claim_evidence', 'adr_impact', 'review_evidence'):
        value = data.get(key)
        if not isinstance(value, str) or len(value.strip()) < 12 or 'PENDING' in value:
            issues.append(key + ': evidence/detail required')
    if data.get('schema_version') != 1 or data.get('id') != args.id:
        issues.append('review schema/id mismatch')
    if data.get('source') != current:
        issues.append('review source is stale; inspect/re-review changed source before updating it')
    if receipt.get('source') != current or receipt.get('config_sha256') != digest or receipt.get('status') != 'PASS':
        issues.append('passing current-source gate receipt required')
    if data.get('independent_review') != 'REVIEWED':
        issues.append('independent review is UNVERIFIED')
    if type(data.get('rounds')) is not int or not 1 <= data['rounds'] <= 2:
        issues.append('review rounds must be 1..2; escalate further work')
    if data.get('blockers') != []:
        issues.append('unresolved or malformed blockers')
    lessons = data.get('lessons')
    if not isinstance(lessons, list) or len(lessons) > 3 or any(
            not isinstance(x, dict) or set(x) != {'finding', 'change', 'revalidation'} or
            any(not isinstance(v, str) or len(v.strip()) < 12 for v in x.values()) for x in lessons):
        issues.append('lessons: at most three finding/change/revalidation objects with evidence')
    return data, receipt, current, issues


def check(root, args):
    _, _, _, issues = assessment(root, args)
    print(json.dumps({'status': 'BLOCKED' if issues else 'STRUCTURE_CHECKED', 'issues': issues,
                     'limits': 'Semantic evidence and reviewer identity are self-reported; inspect the linked artifacts.'}, indent=2))
    return 2 if issues else 0


def report(root, args):
    """Export evidence to stdout only; never modify the source snapshot or approve a merge."""
    data, receipt, current, issues = assessment(root, args)
    status = 'BLOCKED' if issues else 'STRUCTURE_CHECKED'
    lines = [f'# Human review packet: {args.id}', '', f'Status: {status}',
             'Human decision: REQUIRED (not recorded by this command).', '',
             'Local records are editable and self-reported. Verify reviewer identity, linked evidence and CI.',
             'Ignored files and review journals are outside the source fingerprint.', '',
             '## Current source', '', '```json', encoded(current).decode().strip(), '```', '',
             '## Structural blockers', '']
    lines.extend(['- ' + issue for issue in issues] or ['None detected; this is not semantic approval.'])
    for key in ('scope', 'acceptance_evidence', 'security_evidence', 'claim_evidence',
                'adr_impact', 'independent_review', 'review_evidence', 'rounds', 'blockers', 'lessons'):
        lines.extend(['', '## ' + key.replace('_', ' ').capitalize(), '',
                      '```json', json.dumps(data.get(key), ensure_ascii=True, indent=2), '```'])
    lines.extend(['', '## Gate receipt', '', '```json',
                  encoded(receipt).decode().strip(), '```', '',
                  'Inspect raw diagnostics separately; hashes alone do not explain failures.'])
    print('\n'.join(lines))
    return 2 if issues else 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--target', default='.')
    commands = p.add_subparsers(dest='command', required=True)
    s = commands.add_parser('prepare');s.add_argument('--id', required=True);s.add_argument('--apply', action='store_true')
    s = commands.add_parser('run');s.add_argument('--execute', action='store_true')
    s = commands.add_parser('check');s.add_argument('--id', required=True)
    s = commands.add_parser('report');s.add_argument('--id', required=True)
    args = p.parse_args()
    try:
        return globals()[args.command](framework.target_path(args.target), args)
    except (ValueError, OSError, TypeError, KeyError, subprocess.SubprocessError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
