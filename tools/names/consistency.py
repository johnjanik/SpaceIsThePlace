#!/usr/bin/env python3
"""consistency.py [n]   clusters of reviews that define the same manuscript name, or the same word in different rows, in the present text. With n: write n dossiers to work/consistency/."""

import json, re, sys, collections
from plan import ROOT as R, WORK

n = int(sys.argv[1]) if len(sys.argv) > 1 else 0
SEC = {}
for p in sorted((R / 'docs').glob('*.md')):
    if re.match(r'(OBJECTS|CLASSIFIERS|SUPPLEMENTAL|FAMILIES)_', p.name):
        for part in p.read_text(encoding='utf8').split('\n## ')[1:]:
            k = part.split('\n')[0].strip()
            if re.fullmatch(r'[A-Z]{1,2}\d\d', k):
                SEC[k] = (p.stem, '## ' + part.rstrip() + '\n')
rows = [json.loads(l) for l in open(R / 'data/review/crosswalk.jsonl', encoding='utf8')]


def ident(m):
    return m['to'].split('#')[-1].upper() if '#' in m['to'] else m['to'].split(' · ')[-1]


def norm(s):
    s = re.sub(r'\\(mathrm|mathcal|mathbb|text|operatorname|mathbf)\s*', '', s)
    s = re.sub(r'[\\${}~]', '', s).replace('--', ' ').replace('-', ' ').lower()
    s = re.sub(r'\([^)]*\)', '', s)
    s = re.sub(r'\b(the|a|an|of|and|or|general)\b', ' ', s)
    w = [re.sub(r'(ies)$', 'y', x) if x.endswith('ies') else re.sub(r'(?<=[a-z]{3})s$', '', x) for x in s.split()]
    return ' '.join(w)


defs = {r['key']: sorted({ident(m) for m in r['maps'] if m['rel'] == 'defines' and ident(m) in SEC}) for r in rows}
why = collections.defaultdict(list)  # pair of sections -> names
for r in rows:
    d = [x for x in defs[r['key']] if not re.fullmatch(r'T\d\d', x)]
    for i, a in enumerate(d):
        for b in d[i + 1 :]:
            why[(a, b)].append(r['key'])
words = collections.defaultdict(list)
for r in rows:
    words[norm(r['spelling'])].append(r)
for w, rs in words.items():
    if len(rs) < 2 or len(w) < 4:
        continue
    for i, r in enumerate(rs):
        for s in rs[i + 1 :]:
            for a in defs[r['key']]:
                for b in defs[s['key']]:
                    if a != b and not re.fullmatch(r'T\d\d', a) and not re.fullmatch(r'T\d\d', b):
                        x, y = sorted((a, b))
                        why[(x, y)].append(f'word “{w}”: {r["key"]} and {s["key"]}')
up = {}


def find(x):
    while up.setdefault(x, x) != x:
        x = up[x]
    return x


for a, b in why:
    up[find(a)] = find(b)
cl = collections.defaultdict(set)
for a, b in why:
    cl[find(a)] |= {a, b}
cl = sorted(cl.values(), key=len, reverse=True)
print(
    len(why),
    'pairs,',
    len(cl),
    'clusters, sizes',
    [len(c) for c in cl][:20],
    'sections',
    len(set().union(*cl)),
    'characters',
    sum(len(SEC[k][1]) for c in cl for k in c),
)
if n:
    out = WORK / 'consistency'
    out.mkdir(exist_ok=True)
    bins = [[0, []] for _ in range(n)]
    for c in sorted(cl, key=lambda c: -sum(len(SEC[k][1]) for k in c)):
        b = min(bins, key=lambda b: b[0])
        b[0] += sum(len(SEC[k][1]) for k in c)
        b[1].append(c)
    for i, (size, cs) in enumerate(bins, 1):
        t = [f'# Consistency dossier {i}', '']
        for c in cs:
            t += (
                [f'# Cluster {" · ".join(sorted(c))}', '', 'Defined together: ']
                + [f'- {a} and {b}: {"; ".join(dict.fromkeys(why[(a,b)]))}' for a, b in sorted(why) if a in c]
                + ['']
            )
            t += [f'<!-- docs/{SEC[k][0]}.md -->\n{SEC[k][1]}' for k in sorted(c)]
        (out / f'C{i}.md').write_text('\n'.join(t), encoding='utf8')
        print(f'C{i}', size, len(cs))
