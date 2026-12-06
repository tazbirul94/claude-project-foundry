#!/usr/bin/env python3
"""Project-local skill observations and one-at-a-time learning cycles; no model, Git-write or test execution."""
import argparse
import importlib.util
import json
import math
from pathlib import Path
import re
import subprocess
import sys

SPEC = importlib.util.spec_from_file_location('learning_lab', Path(__file__).with_name('skill_lab.py'))
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)
BASE = lab.BASE + '/learning'
ID = re.compile(r'[0-9a-f]{20}')


def require(value, message):
    lab.require(value, message)


def text(value, name, minimum=1):
    require(isinstance(value, str) and minimum <= len(value.strip()) <= 2000, name + ': detail required')


def revision(root):
    try:
        result = subprocess.run(['git', 'rev-parse', '--verify', 'HEAD'], cwd=root,
                                capture_output=True, text=True, timeout=10)
        return result.stdout.strip() if result.returncode == 0 else 'UNVERSIONED'
    except (OSError, subprocess.TimeoutExpired):
        return 'UNVERSIONED'


def prepare(root, skill):
    return {'schema_version': 1, 'kind': 'synthetic', 'skill': skill,
            'skill_sha256': lab.inspect(root, skill)['skill_sha256'], 'project_revision': revision(root),
            'outcome': 'unverified', 'category': 'unknown', 'summary': None, 'reviewer': None,
            'evidence': [], 'checks': [], 'metrics': {'tokens': None, 'latency_seconds': None, 'cost_usd': None}}


def validate_use(root, data, current=False):
    fields = {'schema_version', 'kind', 'skill', 'skill_sha256', 'project_revision', 'outcome',
              'category', 'summary', 'reviewer', 'evidence', 'checks', 'metrics'}
    require(isinstance(data, dict) and set(data) == fields and type(data['schema_version']) is int
            and data['schema_version'] == 1, 'invalid project-use record')
    lab.name_check(data['skill'])
    require(data['kind'] in ('observed', 'synthetic'), 'invalid use kind')
    require(isinstance(data['skill_sha256'], str) and lab.DIGEST.fullmatch(data['skill_sha256']), 'invalid skill digest')
    require(data['outcome'] in ('passed', 'failed', 'blocked', 'unverified'), 'invalid outcome')
    require(data['category'] in ('instruction_gap', 'application_defect', 'environment', 'unknown'), 'invalid category')
    text(data['summary'], 'summary', 12);text(data['reviewer'], 'reviewer');text(data['project_revision'], 'project revision')
    require(isinstance(data['evidence'], list) and 1 <= len(data['evidence']) <= 20, 'reviewed evidence required')
    for item in data['evidence']:
        require(isinstance(item, dict) and set(item) == {'path', 'sha256'}, 'invalid evidence item')
        path = item['path']
        require(isinstance(path, str) and path.startswith(lab.BASE + '/artifacts/'), 'evidence must be a reviewed local lab artifact')
        require(isinstance(item['sha256'], str) and lab.DIGEST.fullmatch(item['sha256']), 'invalid evidence digest')
        content = lab.read(root, path)
        require(content and lab.sha(content) == item['sha256'], 'missing or changed usage evidence: ' + path)
    require(isinstance(data['checks'], list) and len(data['checks']) <= 100, 'invalid check list')
    for check in data['checks']:
        require(isinstance(check, dict) and set(check) == {'argv', 'exit_code', 'status'}, 'invalid check item')
        require(isinstance(check['argv'], list) and check['argv'] and
                all(isinstance(arg, str) and arg for arg in check['argv']), 'invalid check argv')
        code = check['exit_code'];status = check['status']
        require(status in ('PASS', 'FAIL', 'NOT_RUN') and
                (status == 'NOT_RUN' and code is None or status == 'PASS' and type(code) is int and code == 0
                 or status == 'FAIL' and (code is None or type(code) is int and code != 0)), 'inconsistent check status/exit')
    if data['outcome'] == 'passed':
        require(all(check['status'] == 'PASS' for check in data['checks']), 'passed use cannot hide failed/unrun checks')
    metrics = data['metrics']
    require(isinstance(metrics, dict) and set(metrics) == {'tokens', 'latency_seconds', 'cost_usd'}, 'invalid usage metrics')
    for key, value in metrics.items():
        require(value is None or type(value) in (int, float) and math.isfinite(value) and value >= 0
                and (key != 'tokens' or type(value) is int), 'invalid metric: ' + key)
    if current:
        require(data['skill_sha256'] == lab.inspect(root, data['skill'])['skill_sha256'], 'usage skill revision is stale')
        require(data['project_revision'] == revision(root), 'project revision changed before recording')
    return data


def record(root, source, apply=False):
    data = validate_use(root, lab.load(root, source), current=True)
    identity = lab.sha(lab.encode(data))[:20]
    path = f'{BASE}/uses/{identity}.json'
    if apply:
        target = lab.engine.safe(root, path)
        if target.exists():
            stored = lab.load(root, path);lab.validate_envelope(stored)
            require(stored['id'] == identity and stored['record'] == data, 'usage identity changed')
        else:
            lab.write(root, {path: lab.encode({'id': identity, 'at': lab.now(), 'record': data})})
    return {'operation': 'record-use', 'applied': apply, 'id': identity, 'path': path,
            'limits': 'Local supplied observation, not an authenticated run or a paired benchmark.'}


def uses(root):
    result = []
    for path in sorted((root / BASE / 'uses').glob('*.json')):
        data = lab.load(root, path.relative_to(root).as_posix())
        lab.validate_envelope(data)
        require(set(data) == {'id', 'at', 'record'} and ID.fullmatch(path.stem) and data['id'] == path.stem
                and lab.sha(lab.encode(data['record']))[:20] == path.stem, 'usage record identity changed')
        try:
            validate_use(root, data['record'])
            result.append({**data, 'valid': True})
        except (ValueError, OSError, TypeError, KeyError) as error:
            result.append({**data, 'valid': False, 'invalid_reason': str(error)})
    return result


def cycles(root):
    result = []
    for path in sorted((root / BASE / 'cycles').glob('*/cycle.json')):
        relative = path.relative_to(root).as_posix()
        data = lab.load(root, relative)
        require(isinstance(data, dict) and set(data) == {'id', 'at', 'skill', 'baseline_sha256',
                'suite_sha256', 'use_ids', 'reviewer', 'reason', 'allow_stale'}, 'invalid learning cycle')
        identity = {key: value for key, value in data.items() if key != 'id'}
        require(ID.fullmatch(path.parent.name) and data['id'] == path.parent.name
                and lab.sha(lab.encode(identity))[:20] == data['id'], 'learning cycle identity changed')
        outcome_path = relative.replace('cycle.json', 'outcome.json')
        outcome = lab.load(root, outcome_path) if lab.engine.safe(root, outcome_path).exists() else None
        if outcome is not None:
            require(outcome.get('cycle_id') == data['id'] and outcome.get('decision') in
                    ('retained', 'blocked', 'promoted'), 'invalid cycle outcome')
        result.append({**data, 'outcome': outcome})
    return result


def queue(root):
    history = cycles(root)
    active = [cycle for cycle in history if cycle['outcome'] is None]
    require(len(active) <= 1, 'multiple active cycles; reconcile before continuing')
    consumed = {identity for cycle in history for identity in cycle['use_ids']}
    grouped = {};diagnostics = []
    for event in uses(root):
        data = event['record']
        if not event['valid']:
            diagnostics.append({'id': event['id'], 'status': 'INVALID', 'reason': event['invalid_reason']});continue
        if event['id'] in consumed:
            continue
        if data['kind'] != 'observed' or data['outcome'] != 'failed' or data['category'] != 'instruction_gap':
            diagnostics.append({'id': event['id'], 'status': 'NOT_ELIGIBLE', 'reason': 'Needs observed failure classified as instruction_gap after review.'});continue
        try:
            current = lab.inspect(root, data['skill'])['skill_sha256']
        except (ValueError, OSError) as error:
            diagnostics.append({'id': event['id'], 'status': 'INVALID', 'reason': str(error)});continue
        row = grouped.setdefault(data['skill'], {'skill': data['skill'], 'use_ids': [], 'stale_use_ids': []})
        row['use_ids'].append(event['id'])
        if current != data['skill_sha256']:
            row['stale_use_ids'].append(event['id'])
    pending = sorted(grouped.values(), key=lambda row: (-len(row['use_ids']), row['skill']))
    return {'active': active[0] if active else None, 'pending': pending, 'diagnostics': diagnostics,
            'limits': 'One active cycle in a trusted, single-writer checkout; no interprocess lock or model execution.'}


def begin(root, skill, reviewer, reason, allow_stale=False, apply=False):
    text(reviewer, 'reviewer');text(reason, 'reason', 12)
    state = queue(root)
    require(state['active'] is None, 'finish the active skill cycle before starting another')
    row = next((row for row in state['pending'] if skill is None or row['skill'] == skill), None)
    require(row is not None, 'no reviewed instruction-gap observation is queued')
    require(allow_stale or not row['stale_use_ids'], 'older skill observations require explicit --allow-stale after applicability review')
    suite_digest, _ = lab.suite(root, row['skill'])
    data = {'at': lab.now(), 'skill': row['skill'], 'baseline_sha256': lab.inspect(root, row['skill'])['skill_sha256'],
            'suite_sha256': suite_digest, 'use_ids': row['use_ids'], 'reviewer': reviewer,
            'reason': reason, 'allow_stale': allow_stale}
    identity = lab.sha(lab.encode(data))[:20];data = {'id': identity, **data}
    if apply:
        lab.write(root, {f'{BASE}/cycles/{identity}/cycle.json': lab.encode(data)})
    return {'operation': 'begin', 'applied': apply, 'cycle': data,
            'next_action': 'Use existing skill_lab propose/prepare-eval/import-eval/compare; one skill at a time.'}


def close(root, identity, decision, reviewer, reason, candidate=None, baseline_eval=None, candidate_eval=None, apply=False):
    require(isinstance(identity, str) and ID.fullmatch(identity), 'invalid cycle ID')
    text(reviewer, 'reviewer');text(reason, 'reason', 12)
    require(decision in ('retained', 'blocked', 'promoted'), 'invalid cycle decision')
    state = queue(root);cycle = state['active']
    require(cycle is not None and cycle['id'] == identity, 'requested cycle is not active')
    events = {event['id']: event for event in uses(root)}
    evidence_issues = [{'id': use_id, 'reason': 'usage record missing' if use_id not in events
                        else events[use_id].get('invalid_reason', 'invalid usage')}
                       for use_id in cycle['use_ids'] if use_id not in events or not events[use_id]['valid']]
    require(decision == 'blocked' or not evidence_issues, 'cycle usage evidence missing or changed')
    try:
        current = lab.inspect(root, cycle['skill'])['skill_sha256']
    except (ValueError, OSError) as error:
        require(decision == 'blocked', 'cycle skill is missing or invalid')
        current = None;evidence_issues.append({'id': cycle['skill'], 'reason': str(error)})
    comparison = None;promotion = None
    pair = (candidate, baseline_eval, candidate_eval)
    require(all(pair) or not any(pair), 'supply candidate and both evaluation IDs together')
    require(not evidence_issues or not any(pair), 'blocked evidence loss cannot carry benchmark results')
    if decision == 'promoted':
        require(all(pair), 'promoted closure requires actual promotion and paired evaluation IDs')
        proposal, _, _ = lab.candidate(root, candidate)
        promotion = lab.load(root, f'{lab.BASE}/promotions/{candidate}.json')
        require(proposal['skill'] == cycle['skill'] and proposal['base_sha256'] == cycle['baseline_sha256']
                and current == proposal['candidate_sha256'] and promotion.get('id') == candidate
                and promotion.get('baseline_evaluation') == baseline_eval
                and promotion.get('candidate_evaluation') == candidate_eval
                and promotion.get('result', {}).get('eligible') is True, 'promotion does not match this cycle/current skill')
        entries = {event['id']: event for event in lab.records(root)}
        a, b = entries.get(baseline_eval), entries.get(candidate_eval)
        require(a and b and a['valid'] and b['valid'] and a['kind'] == b['kind'] == 'observed', 'promotion evidence is missing, synthetic or stale')
        require(a['record']['skill_sha256'] == cycle['baseline_sha256']
                and b['record']['skill_sha256'] == current and a['record']['suite_sha256'] == b['record']['suite_sha256'] == cycle['suite_sha256'], 'promotion revision/suite mismatch')
        comparison = lab.compare(root, candidate, baseline_eval, candidate_eval, allow_promoted=True)
        require(comparison['eligible'], 'current paired evidence no longer supports promotion')
    elif all(pair):
        require(current == cycle['baseline_sha256'], 'baseline changed; do not report retained benchmarks')
        proposal, _, _ = lab.candidate(root, candidate)
        require(proposal['skill'] == cycle['skill'] and proposal['base_sha256'] == current
                and lab.suite(root, cycle['skill'])[0] == cycle['suite_sha256'], 'cycle candidate/suite changed')
        comparison = lab.compare(root, candidate, baseline_eval, candidate_eval)
    if decision == 'retained':
        require(current == cycle['baseline_sha256'], 'retained decision requires unchanged baseline; otherwise close blocked')
    outcome = {'cycle_id': identity, 'at': lab.now(), 'decision': decision, 'reviewer': reviewer, 'reason': reason,
               'current_sha256': current, 'evidence_issues': evidence_issues, 'candidate': candidate, 'baseline_evaluation': baseline_eval,
               'candidate_evaluation': candidate_eval, 'benchmark_status': 'PAIRED_OBSERVED' if comparison else 'NOT_RUN',
               'comparison': comparison, 'limits': 'Reviewed supplied local evidence, not authenticated grading or cross-project generalization.'}
    if apply:
        lab.write(root, {f'{BASE}/cycles/{identity}/outcome.json': lab.encode(outcome)})
    return {'operation': 'close', 'applied': apply, 'outcome': outcome,
            'next_action': 'Refresh dashboard/report; then process the next queued skill.'}


def benchmark_history(root, cycle):
    outcome = cycle['outcome']
    if outcome is None or outcome.get('comparison') is None:
        return {'status': 'NOT_RUN', 'comparison': None}
    try:
        require(lab.inspect(root, cycle['skill'])['skill_sha256'] == outcome['current_sha256'], 'active skill changed since cycle closure')
        proposal, _, _ = lab.candidate(root, outcome['candidate'])
        require(proposal['skill'] == cycle['skill'] and proposal['base_sha256'] == cycle['baseline_sha256']
                and lab.suite(root, cycle['skill'])[0] == cycle['suite_sha256'], 'cycle candidate/suite changed')
        result = lab.compare(root, outcome['candidate'], outcome['baseline_evaluation'],
                             outcome['candidate_evaluation'], allow_promoted=True)
        require(lab.encode(result) == lab.encode(outcome['comparison']), 'stored benchmark comparison changed')
        return {'status': 'PAIRED_OBSERVED', 'comparison': result}
    except (ValueError, OSError, TypeError, KeyError) as error:
        return {'status': 'INVALID_OR_STALE', 'comparison': None, 'reason': str(error)}


def report(root):
    state = queue(root);history = cycles(root);events = uses(root)
    lines = ['# Project-driven skill learning', '',
             f'Usage records: {len(events)}; pending skills: {len(state["pending"])}; closed cycles: {sum(c["outcome"] is not None for c in history)}.', '',
             'Usage outcomes/metrics are observations, not paired benchmarks. Missing measurements remain null.', '',
             '## Active cycle', '', json.dumps(state['active'], indent=2), '',
             '## Queue and diagnostics', '', '```json', json.dumps({'pending': state['pending'], 'diagnostics': state['diagnostics']}, indent=2), '```', '',
             '## Sequential benchmark history', '',
             '| Skill | Decision | Benchmark | Baseline score | Candidate score | Tokens delta | Latency delta |',
             '|---|---|---|---|---|---|---|']
    for cycle in sorted(history, key=lambda row: (row['at'], row['id'])):
        outcome = cycle['outcome']
        if outcome is None:
            continue
        benchmark = benchmark_history(root, cycle)
        comparison = benchmark['comparison'] or {};metrics = comparison.get('metrics', {})
        values = [cycle['skill'], outcome['decision'], benchmark['status'], comparison.get('baseline_score'),
                  comparison.get('candidate_score'), metrics.get('tokens', {}).get('delta'), metrics.get('latency_seconds', {}).get('delta')]
        lines.append('| ' + ' | '.join('NOT_MEASURED' if value is None else str(value) for value in values) + ' |')
        if benchmark.get('reason'):
            lines.extend(['', 'Benchmark ' + cycle['id'] + ': ' + benchmark['reason'], ''])
        if outcome.get('evidence_issues'):
            lines.extend(['', 'Blocked evidence: ' + json.dumps(outcome['evidence_issues']), ''])
    lines.extend(['', 'Local identities/results are editable and self-reported. No model, test, promotion, commit or publication is run by this report.'])
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__);parser.add_argument('--root', default='.')
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser('prepare');command.add_argument('--skill', required=True)
    command = commands.add_parser('record');command.add_argument('--file', required=True);command.add_argument('--apply', action='store_true')
    commands.add_parser('queue');commands.add_parser('report');commands.add_parser('refresh')
    command = commands.add_parser('begin');command.add_argument('--skill');command.add_argument('--reviewer', required=True)
    command.add_argument('--reason', required=True);command.add_argument('--allow-stale', action='store_true');command.add_argument('--apply', action='store_true')
    command = commands.add_parser('close');command.add_argument('--id', required=True)
    command.add_argument('--decision', choices=('retained', 'blocked', 'promoted'), required=True)
    command.add_argument('--reviewer', required=True);command.add_argument('--reason', required=True)
    command.add_argument('--candidate');command.add_argument('--baseline-eval');command.add_argument('--candidate-eval');command.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        root = lab.engine.target_path(args.root)
        if args.command == 'prepare':result = prepare(root, args.skill)
        elif args.command == 'record':result = record(root, args.file, args.apply)
        elif args.command == 'queue':result = queue(root)
        elif args.command == 'report':print(report(root), end='');return 0
        elif args.command == 'begin':result = begin(root, args.skill, args.reviewer, args.reason, args.allow_stale, args.apply)
        elif args.command == 'close':result = close(root, args.id, args.decision, args.reviewer, args.reason, args.candidate, args.baseline_eval, args.candidate_eval, args.apply)
        else:
            lab.render(root, lab.collect(root));result = lab.check_dashboard(root)
        print(json.dumps(result, indent=2));return 0
    except (ValueError, OSError, TypeError, KeyError, UnicodeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr);return 1


if __name__ == '__main__':
    sys.exit(main())
