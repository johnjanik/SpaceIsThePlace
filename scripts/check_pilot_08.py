#!/usr/bin/env python3
"""Adelic crown regression examples and Pilot 8 evidence matrix."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'
matrix = root / 'docs/COVERAGE_MATRIX.md'
start, end = '<!-- pilot-08 -->', '<!-- /pilot-08 -->'


def check(ok, label):
    if not ok:
        raise SystemExit(f'Pilot 8 failure: {label}')


def read(path):
    return path.read_text(encoding='utf-8')


def examples():
    # A positive rational scale fixes x_p modulo finite units iff its
    # reduced numerator and denominator have no prime factors away from p.
    for p in (2, 3, 5, 7):
        def away(n):
            while n % p == 0:
                n //= p
            return n

        powers = {Fraction(p)**k for k in range(-6, 7)}
        for a in range(1, 65):
            for b in range(1, 65):
                r = Fraction(a, b)
                u = 1 / r
                sector = away(u.numerator) == away(u.denominator) == 1
                check(sector == (r in powers), f'A07 {p} {r}')
                if r == p:
                    check(sector and u != 1, f'A05 versus A07 {p}')

    # Q(i), then a different character whose generator detects reversal.
    check([1j**p / 1j for p in (3, 5)] == [-1, 1], 'quadratic returns')
    check((1 + (-1)) / 2 == 0, 'inertia projector at 2')
    chi = {pow(2, k, 5): 1j**k for k in range(4)}
    check((chi[2], chi[pow(2, -1, 5)]) == (1j, -1j), 'generator direction')


def report():
    def load(path):
        return json.loads(read(data / path))

    def rows(path):
        return map(json.loads, read(data / path).splitlines())

    claims = {c['id']: c for c in rows('claims/claims.jsonl')}
    cross = {r['key']: r for r in rows('review/crosswalk.jsonl')}
    models = {r[1]: r[3] for line in read(root / 'docs/ARITHMETIC.md').splitlines()
              if line.startswith('| A') for r in [[s.strip() for s in line.split('|')]]}

    def claim(n):
        return claims[f'CLM-{n:04}']

    blocked = {166, 167, 168, 173, 174, 183, 184, 185, 187, 188}
    for n in range(159, 189):
        c = claim(n)
        status = ('unknown' if n in (166, 167, 168, 188) else
                  'conjectural' if n in blocked else 'established')
        check(c['mathStatus'] == status and
              c['editStatus'] == ('blocked' if n in blocked else 'reviewer-ready'), c['id'])
    for i in range(1, 7):
        key = f'Q11-{i:03}#ma10'
        check(any(m['to'] == 'MA10' for m in cross[key]['maps']), key)
    for n, space, value in [(170, 'A05', '{1}'), (171, 'A07', 'p^ℤ')]:
        c = claim(n)
        check(c['subject']['ref'] == c['domain']['quotient'] == space and
              c['value'] == value, space + ' stabilizer')
    check(claim(182)['domain']['quotient'] == 'A07' and
          claim(182)['value'] == claim(113)['value'] == 'log p', 'gl1flow period')
    check(claim(172)['domain']['prime'] == 3 and claim(172)['value'] == 'No', 'A09')
    check(claim(188)['subject']['lane'] == 'LN-SY01' and
          'lane' not in claim(165)['subject'], 'A05 symmetry')
    route = load('routes/prime-to-adele.json')
    links = ['a02 a03', 'a03 a04', 'a02 a05', 'a05 a07', 'a07 a08', 'a08 a09',
             'a09 a10', 'a10 z20', 'dg11 a12', 'z20 a12']
    check(len(route['links']) == len(links), 'route size')
    for i, pair in enumerate(links):
        link = route['links'][i]
        check([link['a'], link['b']] == pair.split() and
              bool(link.get('dashed')) == (i >= 7), pair)
    steps = route['steps']
    ids = [175, 176, 177, 178, 179, 121, 122, 123, 180]
    check(len(steps) == len(ids), 'steps')
    for i, n in enumerate(ids):
        step = steps[i]
        check(claim(n)['subject'] == {'type': 'route-step', 'ref': i} and
              step['back'] and (not i or (step['link'] == i-1 and
              step['nodes'][:2] == links[i-1].split())), f'step {i}')
    check('strictly finer' in steps[1]['back'] and 'all nonunits' in steps[1]['forgot'], 'A03')
    check('closed' in steps[3]['forgot'] and 'orbits are dense' not in steps[3]['forgot'], 'A05')
    check('arithmetic Frobenius' in steps[7]['text'] and
          'zero inertia invariants' in steps[7]['text'], 'A10 orientation and inertia')
    check('DG17' in steps[8]['text'] and 'No inverse' in steps[8]['back'], 'A12 comparison')

    lines = [start, '### [Pilot 8 · The adelic crown](review/PILOT_08.md)', '',
             'MSC2020 follows [Arithmetic](ARITHMETIC.md#8-which-quotient-carries-the-period). '
             'Numbers identify [claims](../data/claims/claims.jsonl). Human review pending.', '',
             '| Record | MSC2020 | Reviewer-ready | Blocked |', '|---|---|---|---|']
    for i in range(1, 13):
        rid = f'A{i:02}'
        check(any(m['to'] == 'docs/ARITHMETIC.md · '+rid
                  for row in cross.values() for m in row['maps']), rid)
        group = [c for c in claims.values() if c['subject']['type'] == 'record'
                 and c['subject']['ref'] == rid]
        cells = [', '.join(c['id'][4:] for c in group if c['editStatus'] == s) or '—'
                 for s in ('reviewer-ready', 'blocked')]
        if i in (1, 6, 11):
            check(not group, rid)
            cells[0] = 'Review only'
        else:
            check(group, rid)
        lines.append(f'| {rid} | {models[rid]} | '+' | '.join(cells)+' |')
    lines += ['', 'Route steps 0–8 in order · '+', '.join(f'{n:04}' for n in ids)+
              '. MA10 common refinement 0173 remains blocked.', '',
              '| Chart | Edge | Support | Scope |', '|---|---|---|---|']
    for name, expected in [('absolute', {'gl1flow': [181, 182], 'toGestalt': [183],
                                         'gestaltSh': [184], 'f1Sh': [185], 'periods': [186]}),
                           ('global', {'gestalt': [187]})]:
        chart = load(f'charts/{name}.json')
        edges = {e['id']: e for e in chart['edges']}
        if name == 'absolute':
            check(all(chart['worlds'][w]['ghost'] for w in ('gestalt', 'shtukaZ')), 'ghosts')
            check(set(edges) == set(expected), 'absolute inventory')
        for key, ns in expected.items():
            edge = edges[key]
            refs = edge['support']['refs']
            check(set(refs) == {claim(n)['id'] for n in ns} and
                  edge['dashed'] == (key != 'gl1flow'), key)
            scope = {'gl1flow': 'Established action', 'periods': 'Established gap'}.get(
                key, 'Conjectural · blocked')
            lines.append(f'| {name} | {key} | '+', '.join(r[4:] for r in refs)+f' | {scope} |')
    return '\n'.join(lines + [end])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    examples()
    old = read(matrix)
    check(old.count(start) == old.count(end) == 1, 'matrix markers')
    new = old[:old.index(start)] + report() + old[old.index(end)+len(end):]
    if args.write:
        matrix.write_text(new, encoding='utf-8')
    else:
        check(old == new, 'stale matrix')
    print('OK: A01–A12, scaling, transport, route, chart evidence and Pilot 8 matrix')
