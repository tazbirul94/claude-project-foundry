#!/usr/bin/env python3
"""Generate two A4-ratio SVG cheat sheets with handwritten-style margin notes.

Optional --png uses the installed macOS sips renderer, never an installer.
"""
from html import escape
from pathlib import Path
import argparse
import shutil
import struct
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/cheatsheets'
INK, MUTED, BLUE = '#192D46', '#52667F', '#275DA8'
HAND = "Bradley Hand, Chalkboard, cursive"

class Sheet:
    def __init__(self, number, title, subtitle):
        self.parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1980" viewBox="0 0 1400 1980" role="img" aria-labelledby="title desc" xml:space="preserve">
<title id="title">Claude Code engineering workflow cheat sheet {number}: {escape(title)}</title>
<desc id="desc">Concise technical reference with exact monospace snippets, handwritten-style notes and notebook lines. Examples are not activated by this document.</desc>
<rect width="1400" height="1980" fill="#FAF9F4"/>
''']
        for y in range(174, 1910, 34):
            self.parts.append(f'<line x1="58" y1="{y}" x2="1342" y2="{y}" stroke="#E3E9EF" stroke-width="1"/>')
        self.parts.append('<line x1="68" y1="170" x2="68" y2="1906" stroke="#E9C0BE" stroke-width="2"/>')
        self.text(80, 65, 'CLAUDE PROJECT FOUNDRY / ENGINEERING WORKFLOW FIELD NOTES', 15, MUTED, weight='700')
        self.text(80, 125, title, 44, INK, weight='700')
        self.text(80, 164, subtitle, 21, MUTED)
        self.text(1320, 65, f'{number} / 2', 17, BLUE, anchor='end')
        self.text(80, 1932, 'Official Claude references checked 2026-12-01; CLI 2.1.332. Live workflow execution remains unverified.', 13, MUTED)
        self.text(1320, 1960, 'Handwritten-style annotations; editable source + copy/paste text in engineering-workflow.md', 13, MUTED, anchor='end')

    def text(self, x, y, value, size=21, color=INK, family='Arial, Helvetica, sans-serif', weight='400', anchor='start', rotate=0):
        transform = f' transform="rotate({rotate} {x} {y})"' if rotate else ''
        self.parts.append(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}"{transform}>{escape(value)}</text>')

    def card(self, x, y, w, h, title):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#FFFFFF" stroke="#CAD5E0" stroke-width="2"/>')
        self.text(x+24, y+43, title, 27, INK, weight='700')

    def note(self, x, y, value, rotate=-2, size=27):
        self.text(x, y, value, size, BLUE, HAND, rotate=rotate)

    def code(self, x, y, w, lines, size=19, spacing=27):
        h = len(lines)*spacing + 28
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#192D46"/>')
        for i, line in enumerate(lines):
            indent = len(line) - len(line.lstrip(' '))
            self.text(x+17+indent*size*0.602, y+26+i*spacing, line.lstrip(' '), size, '#F2F6FB', 'Menlo, Consolas, monospace')
        return h

    def arrow(self, x1, y1, x2, y2):
        self.parts.append(f'<path d="M{x1},{y1} Q{x1+25},{y2} {x2},{y2}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round"/>')
        self.parts.append(f'<path d="M{x2-8},{y2-5} L{x2},{y2} L{x2-8},{y2+5}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')

    def save(self, stem):
        path = OUT / (stem + '.svg')
        path.write_text('\n'.join(self.parts) + '\n</svg>\n')
        return path


def workflow():
    p = Sheet(1, 'Use Claude for engineering work', 'Set scope. Pick the right mechanism. Require evidence before the next slice.')
    p.card(80, 210, 1240, 340, '1  Start with a clear task contract')
    p.code(104, 278, 1192, [
        'Goal: implement [behavior] inside [boundary].',
        'Inspect: [files/contracts + installed versions].',
        'Done: [observable acceptance + failure cases].',
        'Verify: [existing build/test commands].',
        'Return: diff, actual exits, risks and next step.',
        'Ask before new deps, credentials or destructive work.',
    ], spacing=29)
    p.note(825, 522, 'Write the failure case too!', size=27)
    p.card(80, 590, 1240, 390, '2  Choose the right mechanism')
    rows = [('CLAUDE.md', 'Essential purpose, commands and boundaries. Keep it short.'),
            ('Skill', 'A repeatable task + acceptance checklist; invoke with /name.'),
            ('Agent', 'Separate planning/review role with scoped inputs and tools.'),
            ('Rule', 'A stable convention for selected paths, not a whole workflow.'),
            ('Hook', 'A deterministic event check. Register it in native settings.'),
            ('Settings', 'Actual tool/model/hook configuration. Prose is not enforcement.'),
            ('MCP', 'A needed integration, with reviewed source, scope and auth.')]
    for i, (name, detail) in enumerate(rows):
        y = 677 + i*40
        p.text(106, y, name, 21, BLUE, weight='700')
        p.text(310, y, detail, 21)
    p.card(80, 1020, 1240, 370, '3  Lead one reviewable slice')
    steps = ['1. Inspect requirements, actual versions and the source revision.',
             '2. Plan the smallest slice; write only consequential ADRs.',
             '3. Implement with one writer/owner per file.',
             '4. Run real checks. Capture actual exits and relevant diagnostics.',
             '5. Ask a read-only reviewer to inspect code, contracts and evidence.',
             '6. Fix, recheck, update STATE.md, then choose the next action.']
    for i, text in enumerate(steps):p.text(106, 1104+i*37, text, 22)
    p.note(802, 1358, 'Evidence > confidence', size=28)
    p.card(80, 1430, 1240, 230, '4  Ask the design questions that matter')
    p.text(106, 1510, 'Layering and DDD are separate choices; they can coexist.', 22)
    p.text(106, 1547, 'CRUD first when suitable. CQRS, events and sagas need their own reasons.', 22)
    p.text(106, 1584, 'Respect validation + dummy/schema choices. Missing schema is not a dummy fallback.', 22)
    p.note(900, 1634, 'Do not tick every pattern.', size=25)
    p.card(80, 1700, 1240, 170, 'Foundry shortcuts')
    for i, text in enumerate([
        '/project-kickoff   /design-interview   /architecture-design',
        '/backend-scaffold   /implement-change   /codebase-onboarding',
        '/project-status   /framework-audit',
    ]):p.text(106, 1780+i*30, text, 19, BLUE, 'Menlo, Consolas, monospace')
    return p.save('engineering-workflow')


def setup():
    p = Sheet(2, 'Prepare agents, skills and hooks', 'Teaching snippets only. Adapt existing owners; do not activate examples blindly.')
    p.card(80, 210, 600, 620, '1  A read-only reviewer')
    p.text(104, 286, '.claude/agents/eng-reviewer.md', 17, MUTED, 'Menlo, Consolas, monospace')
    agent = (OUT / 'snippets/reviewer-agent.md').read_text().splitlines()
    p.code(104, 315, 552, agent, size=19, spacing=28)
    p.note(104, 660, 'Reviewer reads.', size=29)
    p.note(104, 700, 'Main conversation runs tests.', size=27)
    p.text(104, 752, 'Ask: "Use eng-reviewer on this diff,', 20)
    p.text(104, 783, 'contract and actual check output."', 20)
    p.card(720, 210, 600, 620, '2  A focused skill')
    p.text(744, 286, '.claude/skills/contract-check/SKILL.md', 17, MUTED, 'Menlo, Consolas, monospace')
    skill = (OUT / 'snippets/contract-check.SKILL.md').read_text().splitlines()
    p.code(744, 315, 552, skill, size=19, spacing=28)
    p.note(744, 660, 'Make "done" testable.', size=29)
    p.text(744, 713, 'true = explicit /contract-check', 21)
    p.text(744, 746, 'false/omitted = model may select it.', 21)
    p.text(744, 783, 'Invocation control is not a tool grant.', 20)
    p.card(80, 875, 1240, 620, '3  Register a hook - a script folder alone runs nothing')
    p.text(104, 950, 'Inspect the existing guard, then merge this entry into .claude/settings.json only if wanted.', 21)
    hook = (OUT / 'snippets/path-guard.settings.json').read_text().splitlines()
    p.code(104, 979, 1192, hook, size=18, spacing=22)
    p.note(104, 1460, 'Merge the entry. Do not overwrite settings.', size=28)
    p.card(80, 1535, 1240, 335, '4  Your sign-off is about observed evidence')
    items = ['PreToolUse receives JSON; this guard uses exit 2 to block selected path calls.',
             'Coverage: Read/Edit/Write paths only - not Bash, aliases or every secret.',
             'Use native permissions and appropriate isolation separately; do not bypass them.',
             'No Bash in the reviewer tools means it did not rerun your tests.',
             'Inspect the diff, address findings, recheck changes and record the next action.',
             'Empty gates, deferred tests and a valid design file are not a working application.']
    for i, text in enumerate(items):p.text(106, 1614+i*38, text, 21)
    p.note(932, 1844, 'Review != execution', size=26)
    return p.save('engineering-setup')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--png', action='store_true', help='render PNGs with installed macOS ImageIO/sips')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    paths = [workflow(), setup()]
    for path in paths:
        print(path)
        if args.png:
            if not shutil.which('sips'):raise SystemExit('sips unavailable; SVGs generated, no PNG renderer installed')
            target = path.with_suffix('.png')
            subprocess.run(['sips','-s','format','png',str(path),'--out',str(target)], check=True, capture_output=True)
            if struct.unpack('>II', target.read_bytes()[16:24]) != (1400,1980):
                raise SystemExit('PNG dimensions differ from SVG; inspect crop/aspect before delivery')
            print(target)

if __name__ == '__main__':
    main()
