#!/usr/bin/env python3
"""delta.py A03 [A04 ...]   print only what a finished batch adds or changes: Range lines, edits old -> new, new sections, verdicts on names that stay open, points, implications and notes. wdiff.py prints the second reader's remarks."""

import sys, json
from validate import *

for b in sys.argv[1:]:
    a = json.load(open(file(b), encoding='utf8'))
    f = file(b, True)
    s = json.load(open(f, encoding='utf8')) if f.exists() else {}
    d = merged(copy.deepcopy(a), s) if s else a
    print(f'##################### {b}' + ('' if s else '  (first author only)'))
    for e in d['edits']:
        g = re.search(r'· ([OQX]\d\d-\d{3}) ·', SEC[e['at']][1]) if e['at'] in SEC else None
        head = f"{e['at']} {g[1] if g else ''} {strip(ROW[g[1]][0])[:60] if g else ''}"
        if 'range' in e:
            print(f'\n### {head}\n**Range.** {e["range"]}')
        else:
            print(
                f"\n~~~ {head} · {e.get('kind','')}\n  OLD {e.get('old')}\n  NEW {e.get('new')}\n  WHY {e.get('why','')} {e.get('source','')}"
            )
    for n in d.get('new', []):
        print(f"\n[{n['page']}]\n" + render(n))
    print('\n--- names that stay open')
    for x in d['names']:
        if x['status'] != 'resolved':
            print(' ', x.get('key') or x.get('name'), x['status'], x.get('how'), '·', x.get('reason'))
    print('--- resolved:', sum(x['status'] == 'resolved' for x in d['names']), 'of', len(d['names']))
    for p in ('points', 'implications', 'notes'):
        if d.get(p):
            print(f'--- {p}')
            print(json.dumps(d[p], ensure_ascii=False, indent=0)[:6000])
    if s:
        print('--- keys of the second file', {k: (len(v) if hasattr(v, '__len__') else v) for k, v in s.items()})
