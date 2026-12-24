"""wdiff.py A07   what the second reader changed in the author's text, as word differences"""

import sys, json, copy, difflib, re, itertools
from validate import *

b = sys.argv[1]


def text(d):
    out = []
    for e in d['edits']:
        out += [f"### {e['at']} {e.get('kind','range')} OLD {str(e.get('old'))[:50]}"] + (e.get('range') or e.get('new') or '').split('\n')
        out += [f'{f.upper()} {e.get(f)}' for f in ('why', 'witness', 'source')]
    for n in d.get('new', []):
        out += [f"[{n['page']}]"] + render(n).split('\n')
    for x in d['names']:
        out.append('NAME ' + json.dumps(x, ensure_ascii=False))
    for p in ('implications', 'notes'):
        out += [p + ' ' + json.dumps(x, ensure_ascii=False) for x in d.get(p, [])]
    for k, v in (d.get('points') or {}).items():
        out.append('POINT ' + k + ' ' + json.dumps(v, ensure_ascii=False))
    return [l for l in out if l.strip()]


a = json.load(open(file(b), encoding='utf8'))
s = json.load(open(file(b, True), encoding='utf8'))
A = text(a)
B = text(merged(copy.deepcopy(a), s))


def words(x, y):
    X = re.findall(r'\S+\s*', x)
    Y = re.findall(r'\S+\s*', y)
    sm = difflib.SequenceMatcher(None, X, Y, autojunk=False)
    o = ''
    for t, i, j, k, l in sm.get_opcodes():
        if t == 'equal':
            e = ''.join(X[i:j])
            o += e if len(e) < 150 else e[:70] + ' … ' + e[-70:]
        else:
            o += '[-' + ''.join(X[i:j]).strip() + '-]{+' + ''.join(Y[k:l]).strip() + '+} '
    return o


for t, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if t == 'equal':
        continue
    for x, y in itertools.zip_longest(A[i:j], B[k:l], fillvalue=''):
        print('*', words(x, y), '\n')
for q in ('disputes', 'errors', 'added', 'tests'):
    if s.get(q):
        print(q.upper(), json.dumps(s[q], ensure_ascii=False, indent=0)[:3500])
