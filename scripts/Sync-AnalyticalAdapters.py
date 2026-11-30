"""Generate/check repository-local discovery adapters; never edit global settings."""
from pathlib import Path
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--check', action='store_true', help='Check without writing files.')
args = parser.parse_args()
sources = sorted((ROOT / 'skills').glob('*/SKILL.md'))
if len(sources) != 10:
    raise SystemExit(f'Expected ten canonical procedures; found {len(sources)}')
pending = []
for source in sources:
    text = source.read_text(encoding='utf-8')
    name = re.search(r'^name: (.+)$', text, re.M).group(1)
    description = re.search(r'^description: (.+)$', text, re.M).group(1)
    for relative_root in ('.agents/skills', '.claude/skills'):
        target = ROOT / relative_root / ('ait-' + name) / 'SKILL.md'
        body = (
            f'---\nname: ait-{name}\n'
            f'description: {json.dumps("AITradeIntel project procedure. " + description)}\n---\n\n'
            '# AITradeIntel procedure\n\n'
            'At project entry, read AGENTS.md, README.md, tasks/STATUS.md and skills/README.md from the repository root. '
            'Read [shared conventions](../../../skills/references/analytical-conventions.md) '
            'and [the operating guide](../../../workflows/OPERATIONS.md), then read and apply '
            f'[the authoritative procedure](../../../skills/{name}/SKILL.md). '
            'Resolve its references relative to that canonical file, not this adapter. '
            'Complete its required knowledge readings before answering; a canonical-file read alone is not completion. '
            'For a curriculum lesson, follow its required Read references; Stretch references stay optional. '
            'State any required source not opened and keep source compliance partial if one is missing. '
            'For a current event/calendar, the curriculum and historical examples are not primary verification. '
            'In an offline check, leave current facts unverified and use explicitly hypothetical numerical examples. '
            'Follow AGENTS.md. This adapter grants no extra tools, spending, delegation or trading permissions.\n'
        )
        existing = target.read_text(encoding='utf-8') if target.exists() else None
        if existing == body:
            continue
        pending.append(str(target.relative_to(ROOT)))
        if args.check:
            continue
        if existing is not None and '# AITradeIntel procedure' not in existing:
            raise SystemExit(f'Refusing to overwrite an unrecognized adapter: {target}')
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body, encoding='utf-8', newline='\n')
if args.check and pending:
    raise SystemExit('Adapters pending refresh:\n' + '\n'.join(pending))
print(f'{"Checked" if args.check else "Generated"} 20 project adapters; canonical bodies remain in skills/.')
