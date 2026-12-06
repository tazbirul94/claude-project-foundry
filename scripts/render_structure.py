#!/usr/bin/env python3
"""Generate the editable static handbook SVG. No network or third-party renderer."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / 'docs/reference/catalog.json').read_text())
SKILL_COUNT = len(CATALOG['skills'])
SELECTABLE_COUNT = sum(row['model_invocation'] for row in CATALOG['skills'])
ROWS = [
    (['CLAUDE.md'], 'Essential project guidance', 'NATIVE', '#147A60', [
        'Project purpose, essential commands and boundaries.',
        'Short shared context; human handbook stays on demand.',
        'Optional personal notes add context; they do not grant permissions.']),
    (['.claude/skills/'], 'Task-specific skills', 'NATIVE', '#147A60', [
        f'{SKILL_COUNT} skill definitions for everyday work and specialist tasks.',
        f'{SELECTABLE_COUNT} model-selectable; two framework entry points are explicit-only.',
        'Metadata discovery is not proof of live invocation.']),
    (['.claude/agents/'], 'Scoped engineering roles', 'NATIVE', '#147A60', [
        'Planner/reviewer read only; opted-in delivery roles use scoped tools.',
        'One role at a time for sequential delivery; no nested delegation.',
        'Separate work context is not a filesystem sandbox.']),
    (['.claude/framework/'], 'Helpers, policy and reference data', 'EXPLICIT', '#245CB3', [
        'Run helpers/read selected policy, workflows and profiles explicitly.',
        'Questionnaire, value-bound confirmations and schema-content pins.',
        'Foundry data/code is not a native auto-discovery directory.']),
    (['docs/project/', 'STATE.md + ROADMAP.md'], 'Your application records', 'EXPLICIT', '#245CB3', [
        'Actual brief, architecture, principles, design answers and ADRs.',
        'STATE.md and ROADMAP.md track the product and next action.',
        'Framework build progress is not application success.']),
    (['docs/ + reports/'], 'Human guidance and evidence', 'ON DEMAND', '#245CB3', [
        'Handbook, skill guides, examples and recorded check results.',
        'Read the relevant page; do not preload the whole archive.',
        'Framework tests do not prove the application builds or works.']),
    (['.claude/settings*.json', '.claude/rules/ + .mcp.json'], 'Native settings and optional integrations', 'OPTIONAL', '#A86B0A', [
        'Inactive examples live outside native paths under docs/examples.',
        'SessionStart + path guard registered; rules and MCP remain off.',
        'Hook execution needs registration; a folder alone runs nothing.']),
]

def generate() -> str:
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="1560" viewBox="0 0 1360 1560" role="img" aria-labelledby="title description">
<title id="title">Claude Project Foundry: project structure explained</title>
<desc id="description">Folder-to-responsibility diagram distinguishing native project definitions, explicitly read Foundry helpers and records, on-demand human documentation, and registered settings and optional rules/MCP. Native eligibility does not establish live model execution. Hooks need event registration.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#A2B0C1"/></marker></defs>
<rect width="1360" height="1560" fill="#F6F8FC"/>
<rect x="0" y="0" width="1360" height="9" fill="#245CB3"/>
<g font-family="Arial, Helvetica, sans-serif" fill="#172B46">
<text x="64" y="76" font-size="42" font-weight="700">Claude Project Foundry</text>
<text x="64" y="117" font-size="25" fill="#4C5F78">Project structure, explained</text>
<circle cx="74" cy="158" r="7" fill="#147A60"/><text x="91" y="164" font-size="16">Native definition paths</text>
<circle cx="367" cy="158" r="7" fill="#245CB3"/><text x="384" y="164" font-size="16">Read or run explicitly</text>
<circle cx="654" cy="158" r="7" fill="#A86B0A"/><text x="671" y="164" font-size="16">Rules and MCP are optional</text>
<line x1="64" y1="190" x2="1296" y2="190" stroke="#D4DDE8"/>
<text x="64" y="216" font-size="13" font-weight="700" letter-spacing="1.5" fill="#60728B">PROJECT ROOT</text>
<line x1="76" y1="293" x2="76" y2="1181" stroke="#BBC9DA" stroke-width="2"/>
''']
    for i, (paths, title, badge, color, lines) in enumerate(ROWS):
        y = 230 + i * 148
        middle = y + 63
        parts += [f'<line x1="76" y1="{middle}" x2="100" y2="{middle}" stroke="#BBC9DA" stroke-width="2"/>',
                  f'<circle cx="76" cy="{middle}" r="7" fill="{color}"/>',
                  f'<line x1="468" y1="{middle}" x2="578" y2="{middle}" stroke="#A2B0C1" stroke-width="2"/>', f'<polygon points="578,{middle} 568,{middle-5} 568,{middle+5}" fill="#A2B0C1"/>']
        for j, path in enumerate(paths):
            baseline = middle + 7 if len(paths) == 1 else middle - 7 + j * 28
            parts.append(f'<text x="112" y="{baseline}" font-family="Menlo, Consolas, monospace" font-size="18" font-weight="600">{escape(path)}</text>')
        parts += [f'<rect x="600" y="{y}" width="696" height="126" rx="13" fill="#FFFFFF" stroke="#D4DDE8"/>',
                  f'<rect x="600" y="{y}" width="5" height="126" rx="2" fill="{color}"/>',
                  f'<text x="624" y="{y+32}" font-size="23" font-weight="700">{escape(title)}</text>',
                  f'<text x="1272" y="{y+29}" text-anchor="end" font-size="11" font-weight="700" letter-spacing="0.7" fill="{color}">{badge}</text>']
        for j, text in enumerate(lines):
            parts.append(f'<text x="624" y="{y+59+j*23}" font-size="16" fill="#425671">{escape(text)}</text>')
    parts += ['''<rect x="64" y="1288" width="1232" height="198" rx="15" fill="#172B46"/>
<text x="90" y="1323" font-size="14" font-weight="700" letter-spacing="1.4" fill="#95C4FF">READ THIS MAP CORRECTLY</text>
<text x="90" y="1359" font-size="18" fill="#FFFFFF">Personal instruction context is not a deterministic settings override.</text>
<text x="90" y="1390" font-size="18" fill="#FFFFFF">Skills and agents are native mechanisms; Foundry helper folders are explicitly used.</text>
<text x="90" y="1421" font-size="18" fill="#FFFFFF">Inherited user or organization settings may still apply. No new grants are implied here.</text>
<text x="90" y="1452" font-size="18" fill="#FFFFFF">Start at docs/README.md. Actual application checks and native live behavior are separate.</text>
<text x="64" y="1527" font-size="14" fill="#60728B">Native references checked 2026-12-01. Editable SVG; no social graphic is treated as an authority.</text>
</g></svg>''']
    return '\n'.join(parts) + '\n'

if __name__ == '__main__':
    path = ROOT / 'docs/assets/project-structure.svg'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(generate())
    print(path)
