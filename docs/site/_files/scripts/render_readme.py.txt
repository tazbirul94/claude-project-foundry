#!/usr/bin/env python3
"""Generate local, editable README diagrams. No network, external fonts or model calls."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/assets/readme'
INK = '#173C4C'
TEXT = '#425D6B'
TEAL = '#087C73'
BLUE = '#17699E'
AMBER = '#A45D20'
LINE = '#CFDEE5'
FONT = 'Avenir Next, Segoe UI, Arial, sans-serif'
MONO = 'Menlo, Consolas, monospace'


def start(title, description, height):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{height}" viewBox="0 0 1280 {height}" role="img" aria-labelledby="title description">',
            '<title id="title">' + escape(title) + '</title>',
            '<desc id="description">' + escape(description) + '</desc>',
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="' + BLUE + '"/></marker><marker id="repair" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="' + AMBER + '"/></marker></defs>',
            f'<rect width="1280" height="{height}" fill="#F7FAFC"/>']


def text(parts, x, y, value, size=20, color=INK, weight=400, font=FONT):
    parts.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>')


def rect(parts, x, y, width, height, fill='#FFFFFF', stroke=LINE, radius=8):
    parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>')


def arrow(parts, points, repair=False):
    color = AMBER if repair else BLUE
    marker = 'repair' if repair else 'arrow'
    parts.append(f'<path d="{points}" fill="none" stroke="{color}" stroke-width="2.5" marker-end="url(#{marker})"/>')


def write(name, parts):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text('\n'.join([*parts, '</svg>']) + '\n', encoding='utf-8')


def overview():
    p = start('Claude Project Foundry: install once, work through slash commands',
              'A short task in Claude connects project instructions, local skills and scoped agents to reviewable changes and actual evidence.', 520)
    p.append(f'<rect width="1280" height="6" fill="{TEAL}"/>')
    text(p, 64, 69, 'Claude Project Foundry', 23, TEAL, 600)
    text(p, 64, 150, 'From a short task', 50, INK, 650)
    text(p, 64, 211, 'to a reviewable change.', 50, INK, 650)
    text(p, 64, 265, 'Install once. Use Claude inside your project.', 22, TEXT)
    rect(p, 64, 312, 650, 144, INK, INK)
    text(p, 88, 347, 'Example request in Claude Code', 17, '#BCD5DF')
    text(p, 88, 391, '/work Add tenant-scoped CSV export.', 23, '#FFFFFF', font=MONO)
    text(p, 88, 430, 'Existing conventions. Scoped work. Real check evidence.', 18, '#D4E5EB')
    rect(p, 766, 64, 450, 392)
    text(p, 794, 111, 'Your repository', 27, INK, 600)
    p.append(f'<path d="M794 133 H1188" stroke="{LINE}" stroke-width="1"/>')
    rows = [('CLAUDE.md', 'Purpose, conventions and boundaries'),
            ('.claude/skills/', 'Task workflows and slash commands'),
            ('.claude/agents/', 'Scoped engineering specialists'),
            ('Review evidence', 'Actual checks and human decisions')]
    for i, (name, detail) in enumerate(rows):
        y = 172 + i * 75
        text(p, 794, y, name, 22, INK, 500, MONO if i < 3 else FONT)
        text(p, 794, y + 28, detail, 18, TEXT)
    text(p, 64, 492, 'New or existing projects', 17, TEXT)
    text(p, 766, 492, 'Project-local skills. Human-reviewed delivery.', 17, TEXT)
    write('overview.svg', p)


def delivery():
    p = start('Sequential agent delivery with bounded repair and human review',
              'Backend, frontend, tester, QA, independent reviewer and human run in sequence. Supported QA or reviewer findings go to bugfix, then back through tester and QA. At most two total repair/review rounds.', 500)
    text(p, 48, 57, 'Delivery, one agent at a time', 33, INK, 650)
    text(p, 48, 96, 'Use /orchestrate for work that benefits from separate specialist contexts.', 21, TEXT)
    stages = [('Backend', ['APIs, domain', 'and data']), ('Frontend', ['UI and', 'integration']),
              ('Tester', ['Automated', 'coverage']), ('QA', ['Acceptance', 'journeys']),
              ('Reviewer', ['Correctness', 'and risks']), ('Human', ['Accept or request', 'changes'])]
    for i, (name, detail) in enumerate(stages):
        x = 48 + i * 196
        rect(p, x, 156, 168, 104, '#EEF7F6' if i == 5 else '#FFFFFF')
        text(p, x + 17, 194, name, 24, TEAL if i == 5 else INK, 600)
        for j, line in enumerate(detail):text(p, x + 17, 226 + j * 23, line, 16, TEXT)
        if i < 5:arrow(p, f'M{x + 168} 208 H{x + 191}')
    rect(p, 636, 340, 168, 104, '#FFF5EB', '#E4C9AD')
    text(p, 653, 378, 'Bugfix', 24, AMBER, 600)
    text(p, 653, 409, 'Root cause + repair', 16, TEXT)
    text(p, 653, 432, 'Regression check', 16, TEXT)
    arrow(p, 'M720 260 V335', True)
    arrow(p, 'M916 260 V392 H809', True)
    arrow(p, 'M636 392 H524 V265', True)
    text(p, 750, 305, 'Supported defects', 18, AMBER, 500)
    text(p, 943, 347, 'Same repair budget', 17, AMBER)
    text(p, 48, 481, 'At most two repair/review rounds. Skip inapplicable roles with a reason. Human approval stays explicit.', 18, TEXT)
    write('delivery.svg', p)


def learning():
    p = start('Project-driven skill learning and sequential benchmarks',
              'Actual project use produces reviewed evidence. One skill is benchmarked against frozen matched conditions, reviewed for an update, and its report refreshed before the next cycle. No measured improvement is assumed.', 370)
    text(p, 48, 57, 'Improve from evidence, one skill at a time', 33, INK, 650)
    text(p, 48, 96, '/learn coordinates the cycle; /benchmark handles actual measurements.', 21, TEXT)
    stages = [('Actual use', ['Task outcomes', 'Raw check evidence']),
              ('Review the gap', ['Instruction issue?', 'Preserve unknowns']),
              ('Benchmark', ['Matched conditions', 'One arm at a time']),
              ('Review update', ['Proven improvement', 'No prior regressions']),
              ('Refresh', ['Current report', 'Then the next skill'])]
    for i, (name, detail) in enumerate(stages):
        x = 48 + i * 244
        rect(p, x, 151, 208, 122)
        text(p, x + 17, 189, name, 23, INK, 600)
        for j, line in enumerate(detail):text(p, x + 17, 224 + j * 26, line, 17, TEXT)
        if i < 4:arrow(p, f'M{x + 208} 211 H{x + 239}')
    text(p, 48, 333, 'One active learning cycle. Unexecuted work stays NOT_RUN. Private evidence stays local.', 19, TEXT)
    write('learning.svg', p)


if __name__ == '__main__':
    overview();delivery();learning()
    print(OUT)
