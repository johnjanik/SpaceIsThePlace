#!/usr/bin/env python3
"""preview.py A01 [--merged]   print the edited and the new sections as they will stand in the pages."""

import sys
from validate import *

b = sys.argv[1]
d = json.load(open(file(b), encoding='utf8'))
if '--merged' in sys.argv:
    d = merged(d, json.load(open(file(b, True), encoding='utf8')))
S, G = apply(d)
for k in dict.fromkeys(e['at'] for e in d['edits'] if e['at'] in SEC):
    print(S[k])
    print('-----')
for i, e in enumerate(d['edits']):
    if e['at'].startswith('page:'):
        print(e['at'], '\n', e['new'], '\n-----')
for n in d.get('new', []):
    print(f"[{n['page']}]\n" + render(n))
    print('-----')
if P:
    print('PROBLEMS:', '\n'.join(P))
