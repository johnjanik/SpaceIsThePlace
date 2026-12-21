#!/usr/bin/env python3
"""Check the model forms in Joyce math/0406011 (1),(2) and Pilot 7 coverage."""
import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import comb
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'
ledger = root / 'docs/COVERAGE_MATRIX.md'
start, end = '<!-- pilot-07 -->', '<!-- /pilot-07 -->'


def check(condition, label):
    if not condition:
        raise ValueError(label)


def read(path):
    return path.read_text(encoding='utf8')


def stream(path, key):
    rows = [json.loads(s) for s in read(data / path).splitlines() if s.strip()]
    result = {r[key]: r for r in rows}
    check(len(rows) == len(result), path)
    return result


def rank(columns):
    """Independent columns, with one normalized pivot per basis vector."""
    pivots = {}
    for column in columns:
        v = list(map(Fraction, column))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = [x/v[i] for x in v]
                break
            v = [x-v[i]*y for x, y in zip(v, pivots[i])]
    return len(pivots)


def orbit(n, degree, terms):
    # The infinitesimal action sends e^i to e^j and extends as a derivation.
    indices = range(1, n+1)
    basis = list(combinations(indices, degree))
    check(all(tuple(map(int, str(abs(t)))) in basis for t in terms), 'model form indices')
    columns = {}
    for i in indices:
        for j in indices:
            v = [0]*len(basis)
            for term in terms:
                wedge = list(map(int, str(abs(term))))
                if i not in wedge or (j != i and j in wedge):
                    continue
                wedge[wedge.index(i)] = j
                sign = (-1)**sum(a > b for a, b in combinations(wedge, 2))
                v[basis.index(tuple(sorted(wedge)))] += sign if term > 0 else -sign
            columns[i,j] = v
    gl = rank(columns.values())
    so = rank([a-b for a,b in zip(columns[i,j], columns[j,i])]
              for i,j in combinations(indices, 2))
    check(n*n-gl == comb(n,2)-so, f'stabilizer in SO({n})')
    return gl, so, n*n-gl, len(basis)-gl


def report():
    phi = [123,145,167,246,-257,-347,-356]
    omega = [1234,1256,1278,1357,-1368,-1458,-1467,-2358,-2367,-2457,2468,3456,3478,5678]
    g2 = orbit(7, 3, phi)
    spin = orbit(8, 4, omega)
    check(g2 == (35,7,14,0), ('G2 orbit', g2))
    check(spin == (43,7,21,27), ('Spin(7) orbit', spin))
    check(spin[2] == comb(7,2), 'double cover')
    cross = stream('review/crosswalk.jsonl', 'key')
    claims = stream('claims/claims.jsonl', 'id')
    records = {r['id']: r for r in json.loads(read(data / 'entities/records.json'))['records']}
    edges = json.loads(read(data / 'relations/edges.json'))['edges']
    check([(e['a'],e['b']) for e in edges if e['id'] == 'holonomy'] == [('H01','H02')], 'holonomy endpoints')
    models = {}
    for row in read(root / 'docs/DIMENSIONS.md').splitlines():
        if row.startswith('| H0'):
            parts = [p.strip() for p in row.split('|')]
            rid = parts[1]
            models[rid] = parts[3]
            for parent in parts[2].split():
                maps = [m for c in cross.values() if c['parent'] == parent for m in c['maps']]
                check(any(m['type']=='review' and m['to']=='docs/DIMENSIONS.md · '+rid for m in maps), parent+' '+rid)
                if rid in records:
                    check(any(m['type']=='record' and m['to']==rid for m in maps), parent+' live '+rid)
    check(set(models) == {'H01','H02','H03','H04'} and set(models).intersection(records) == set(models), 'Pilot 7 roster')
    for parent, keys in [('Q02-009',['group','positive','torsion-free']), ('Q02-010',['group','admissible','torsion-free'])]:
        for key in keys:
            check(parent+'#'+key in cross, parent+' '+key)

    def claim(n):
        return claims[f'CLM-{n:04d}']

    def cell(n):
        return f"{n:04d} {claim(n)['editStatus']}"

    for n in range(136,159):
        c = claim(n)
        sub = c['subject']
        expected = 'H01' if n <= 142 or n >= 157 else 'H02' if n <= 148 else 'holonomy'
        check(sub['ref'] == expected and sub['type'] == ('edge' if expected == 'holonomy' else 'record'), c['id'])
        if expected == 'H02':
            check(c.get('domain', {}).get('holonomy') == 'full-G2' and 'full holonomy' in c['hypotheses'], c['id']+' scope')
    for n, lane, value in [(137,'LN-D01',g2[2]), (138,'LN-SY01',14), (144,'LN-D01',7),
                            (145,'LN-SY01',0), (146,'LN-SY04',g2[2]), (147,'LN-C01','b³(M)')]:
        c = claim(n)
        check(c['subject'].get('lane') == lane and c['value'] == str(value), c['id'])
        if n <= 145:
            check(records[c['subject']['ref']]['measurements'][lane] == value, c['id']+' fixture')
    check(claim(147)['domain']['quotient']=='Diff0', 'CLM-0147 quotient')
    check('full holonomy' in records['H02']['text'], 'H02 exactness')
    for n, stage in enumerate(['positive','positive','parallel','compact-parallel'],149):
        check(claim(n)['domain']['stage']==stage, claim(n)['id'])
    for n, action, value in [(157,'GL7',g2[0]),(158,'SO7',g2[1])]:
        check(claim(n)['domain']['action']==action and claim(n)['value']==str(value), claim(n)['id'])
    cases = {}
    for n in range(153,157):
        c = claim(n)
        cases[c['domain']['example'], c['predicate']] = n
    for example, hol, iso in [('flat-T7',0,7),('full-G2',14,0)]:
        for predicate, value in [('holonomy-dimension',hol),('isometry-dimension',iso)]:
            n = cases[example,predicate]
            check(claim(n)['value']==str(value), claim(n)['id']+' '+example)
    lines = [start, '### [Pilot 7 · Lie groups and special holonomy](review/PILOT_07.md)', '',
             'MSC2020 follows [Dimensions](DIMENSIONS.md#7-symmetry-versus-holonomy). '
             'Numbers identify [claims](../data/claims/claims.jsonl). H02 and H04 require compactness and full holonomy.', '',
             '| ID | MSC2020 | Structure | Symmetry | Dimension | Classification | Realization |',
             '|---|---|---|---|---|---|---|']
    columns = {'H01': [[136],[138],[137,157,158],[139,141],[140,142]],
               'H02': [[143],[145,146],[144],[147],[148]],
               'H03': [[235],[236],[237,240,241],[238,242],[239,243]],
               'H04': [[244],[245,246],[247],[248,249],[250]]}
    for n in range(235,251):
        rid = 'H03' if n < 244 else 'H04'
        c = claim(n)
        check(c['subject']['ref'] == rid, c['id'])
        if rid == 'H04':
            check(c['domain']['holonomy'] == 'full-Spin7' and 'full holonomy' in c['hypotheses'], c['id'])
    for n, value in [(236,spin[2]),(237,spin[2]),(245,0),(246,spin[2]),(247,8)]:
        c = claim(n)
        sub = c['subject']
        check(c['value'] == str(value) and records[sub['ref']]['measurements'][sub['lane']] == value, c['id'])
    for n, action, value in [(240,'GL8',spin[0]),(241,'SO8',spin[1])]:
        check(claim(n)['domain']['action'] == action and claim(n)['value'] == str(value), claim(n)['id'])
    check(claim(249)['domain']['quotient'] == 'Diff0' and
          claim(249)['value'] == '1+b⁴₋(N)', 'H04 moduli')
    for n in (242, 243):
        c = claim(n)
        check(c['editStatus'] == 'blocked' and c['subject']['lane'] not in records['H03']['measurements'],
              c['id']+' cannot be rendered as a measured value')
    for rid in sorted(models):
        fields = [', '.join(map(cell, col)) for col in columns[rid]]
        lines.append(f'| [{rid}](review/PILOT_07.md#{rid.lower()}) | {models[rid]} | '+' | '.join(fields)+' |')
    lines += ['', '**Holonomy relation** · '+', '.join(cell(n) for n in range(149,153))+'.','',
              '| Edge example | Holonomy dimension | Isometry dimension |','|---|---|---|']
    for example in ('flat-T7','full-G2'):
        ns = [cases[example,k] for k in ('holonomy-dimension','isometry-dimension')]
        lines.append('| '+example+' | '+' | '.join(claim(n)['value']+' · '+cell(n) for n in ns)+' |')
    return '\n'.join(lines+[end])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    text = read(ledger)
    check(text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end), 'Pilot 7 markers')
    updated = text[:text.index(start)] + report() + text[text.index(end)+len(end):]
    if args.write:
        ledger.write_text(updated, encoding='utf8')
    else:
        check(updated == text, 'stale Pilot 7 matrix, rerun with --write')
    print('OK: G2 and Spin(7) stabilizers, form orbits, holonomy scopes and Pilot 7 matrix')
