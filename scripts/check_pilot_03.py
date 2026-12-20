#!/usr/bin/env python3
"""Reproduce Pilot 3 examples and refresh only its marked matrix block."""
import argparse
from itertools import product
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
ledger = root / 'docs/COVERAGE_MATRIX.md'
start, end = '<!-- pilot-03 -->', '<!-- /pilot-03 -->'


def check(ok, label):
    if not ok:
        raise ValueError(label)


def examples():
    # z = 0 and u = 1. Enumerate all topologies on a three-point test set.
    opens = {0, 2, 3}
    order = {(x, y) for x, y in product(range(2), repeat=2)
             if all(not (a & (1 << x)) or a & (1 << y) for a in opens)}
    check(order == {(0, 0), (0, 1), (1, 1)}, 'S01 specialization')
    count = 0
    for mask in range(256):
        top = {i for i in range(8) if mask & (1 << i)}
        if not {0, 7} <= top or any((a | b) not in top or (a & b) not in top
                                   for a, b in product(top, repeat=2)):
            continue
        count += 1
        classified = []
        for f in product(range(2), repeat=3):
            pre = {a: sum(1 << i for i, v in enumerate(f) if a & (1 << v)) for a in opens}
            if set(pre.values()) <= top:
                classified.append(pre[2])
        check(sorted(classified) == sorted(top), ('S01 opens', top))
    check(count == 29, 'test topologies')
    # Exact phase exponents of U^a V^b U^c V^d, in units of theta.
    def mul(x, y):
        a, b, p = x
        c, d, q = y
        return a+c, b+d, p+q-b*c
    u, v, inv = (1, 0, 0), (0, 1, 0), (0, -1, 0)
    check(mul(mul(v, u), inv) == (1, 0, -1), 'R04 orientation')
    check(mul(mul(inv, u), v) == (1, 0, 1), 'R04 inverse')
    for x, y, z in product([(a, b, 0) for a, b in product(range(-1, 2), repeat=2)], repeat=3):
        check(mul(mul(x, y), z) == mul(x, mul(y, z)), 'R04 associativity')
    for k in range(1, 17):
        shell = [a*a+b*b for a, b in product(range(-k, k+1), repeat=2) if max(abs(a), abs(b)) == k]
        check((len(shell), min(shell), max(shell)) == (8*k, k*k, 2*k*k), ('R04 shell', k))


def stream(path):
    return [json.loads(line) for line in (root / 'data' / path).read_text(encoding='utf8').splitlines() if line]


def report():
    cross = {r['key']: r for r in stream('review/crosswalk.jsonl')}
    claims = {r['id']: r for r in stream('claims/claims.jsonl')}
    records = {r['id'] for r in json.loads((root / 'data/entities/records.json').read_text())['records']}
    models = {p[1].strip(): p[3].strip() for line in (root / 'docs/FOUNDATIONS.md').read_text().splitlines()
              if line.startswith('| ') and len(p := line.split('|')) == 10}
    links = {'S01': 'O02-012#sierpinski', 'R01': 'X05-023#rotation-orbits',
             'S02': 'O15-003#actions', 'R02': 'O15-003#actions',
             'S03': 'O15-007#stacks', 'R03': 'O15-007#stacks',
             'S04': 'O19-013#r04', 'R04': 'O19-013#r04'}
    check(records.intersection(links) == {'R04'}, 'Pilot 3 live roster changed, review packet and table')
    lines = [start, '### [Pilot 3 · Two quotient experiments](review/PILOT_03.md)', '',
             'Review IDs use the MSC2020 tags in [Foundations](FOUNDATIONS.md#3-two-quotient-experiments). '
             'Only R04 has a live record. The other seven have mathematical reviews pending registration.', '',
             '| Model | MSC2020 | Component | Scope |', '|---|---|---|---|']
    for rid, key in links.items():
        maps = cross[key]['maps']
        check(any(m['type'] == 'review' and m['to'] == 'docs/FOUNDATIONS.md · '+rid for m in maps), key+' '+rid)
        if rid in records:
            check(any(m['type'] == 'record' and m['to'] == rid for m in maps), rid)
        scope = 'Live' if rid in records else 'Review only'
        lines.append(f'| [{rid}](review/PILOT_03.md#{rid.lower()}) | {models[rid]} | `{key}` | {scope} |')
    lines += ['', '| ID | Structure | Symmetry | Dimension | Classification | Realization |', '|---|---|---|---|---|---|']
    cells = [[] for _ in range(5)]
    for i, (col, pred, lane) in enumerate([
            (0, 'structure', None), (1, 'symmetry', 'LN-SY01'), (2, 'dimension', 'LN-D08'),
            (3, 'classification', None), (4, 'realization', None), (3, 'moduli-dimension', 'LN-C01'),
            (4, 'realization-breadth', 'LN-R01'), (1, 'automorphism-dimension', 'LN-SY01')], 29):
        cid = f'CLM-{i:04d}'
        c = claims[cid]
        sub = c['subject']
        check((sub['type'], sub['ref'], sub.get('lane'), c['predicate']) == ('record', 'R04', lane, pred), cid)
        if i == 31:
            check(c['value'] == '2', cid)
        cells[col].append(cid[4:]+' '+c['editStatus'])
    lines += ['| R04 | '+' | '.join(', '.join(c) for c in cells)+' |', '',
              'Numbers refer to [claims](../data/claims/claims.jsonl). The torus subgroup and the full automorphism object have separate claims.', end]
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    examples()
    text = ledger.read_text(encoding='utf8')
    check(text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end), 'Pilot 3 markers')
    updated = text[:text.index(start)] + report() + text[text.index(end)+len(end):]
    if args.write:
        ledger.write_text(updated, encoding='utf8')
    else:
        check(text == updated, 'stale Pilot 3 table, rerun with --write')
    print('OK: S01 specialization and 29 topologies, R04 phases and shells, eight models and claims')
