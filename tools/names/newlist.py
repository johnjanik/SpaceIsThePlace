#!/usr/bin/env python3
"""newlist.py   write work/new_sections.md: what the finished batches have added, so that later ones link to it and define nothing twice."""

import json
from validate import *

out = [
    '# Added by the finished batches',
    '',
    'Link to these and map names to them. `show.py <ID>` prints the text once it is published, `preview.py <batch> --merged` prints it before.',
    '',
    '## New sections',
    '',
]
rng = ['', '## General definitions (Range lines)', '']
for f in sorted((D / 'batches').glob('A??.second.json')):
    b = f.name[:3]
    d = json.load(open(file(b), encoding='utf8'))
    m = merged(d, json.load(open(f, encoding='utf8')))
    for n in m['new']:
        out.append(
            f"- [{n['id']}]({n['page']}.md#{n['id'].lower()}) · {n['row']} {strip(ROW[n['row']][0])[:60]} · {n['model']} · {n['scope']} ({b})"
        )
    rng.append(
        f"- {b}: "
        + ' · '.join(
            (e['at'] + ' ' + (ROW[ROWOF(e['at'])][0][:50] if ROWOF(e['at'])[0] != 'T' else '')).strip() for e in m['edits'] if 'range' in e
        )
    )
    for n in m.get('notes', []):
        rng.append(f"  - note on {', '.join(n.get('refs',[]))}: {n.get('text')}")
(WORK / 'new_sections.md').write_text('\n'.join(out + rng) + '\n', encoding='utf8')
print(len(out) - 6, 'new sections')
