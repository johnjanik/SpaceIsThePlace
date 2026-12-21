#!/usr/bin/env python3
"""Reproduce the quadratic Artin pilot's witnesses and marked coverage block."""
import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'
ledger = root / 'docs/COVERAGE_MATRIX.md'
start, end = '<!-- pilot-06 -->', '<!-- /pilot-06 -->'


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def read(path):
    return path.read_text(encoding='utf8')


def stream(path, key):
    rows = [json.loads(s) for s in read(data / path).splitlines() if s.strip()]
    result = {r[key]: r for r in rows}
    check(len(rows) == len(result), path)
    return result


def chi(n):
    return (0, 1, 0, -1)[n % 4]


def examples():
    # Twice the two projectors. Their squares are twice themselves.
    plus, minus = ((1, 1), (1, 1)), ((1, -1), (-1, 1))
    for a, b in product((plus, minus), repeat=2):
        for i, j in product(range(2), repeat=2):
            check(sum(a[i][k]*b[k][j] for k in range(2)) == (2*a[i][j] if a == b else 0), 'M03 projector')
    fixed = lambda c: Fraction(1+c, 2)
    check(fixed(-1) == 0 and fixed((-1)**2) == 1, 'M05 inertia before tensor')
    # Coefficients in ascending order. Det(1-T F) on the sign and permutation invariants.
    for p, sign, full in [(2, (1,), (1,-1)), (3, (1,1), (1,0,-1)), (5, (1,-1), (1,-2,1))]:
        denominator = (1,) if p == 2 else (1, -chi(p))
        check(denominator == sign, f'M09 at {p}')
        check(tuple(x-y for x,y in zip(sign+(0,), (0,)+sign)) == full, f'M03 at {p}')
    # Expand all prime powers through a fixed bound. Compare with the Dirichlet series.
    bound = 256
    terms = [0]*(bound+1)
    terms[1] = 1
    for p in range(3, bound+1, 2):
        if any(p % d == 0 for d in range(2, p)):
            continue
        # Frobenius on i via the quadratic algebra, independent of the character table.
        a, b = 1, 0
        for _ in range(p):
            a, b = -b, a
        check(a == 0 and b == chi(p), f'Frobenius at {p}')
        for n in range(1, bound//p+1):
            terms[n*p] += b*terms[n]
    check(terms == [chi(n) for n in range(bound+1)], 'M08 Euler coefficients')
    # On diagonal rationals the odd finite part cancels the 2-adic and real signs.
    for x, y in product(range(-20, 21), range(1, 15)):
        if x == 0:
            continue
        q = Fraction(x, y)
        u, v = q.numerator, q.denominator
        while u % 2 == 0:
            u //= 2
        while v % 2 == 0:
            v //= 2
        local2 = chi(u * pow(v, -1, 4))
        check((1 if x > 0 else -1)*local2*terms[abs(u)]*terms[v] == 1, f'M07 diagonal {q}')
    # At 3 and 5 compare Hom dimensions before and after restriction on both simples.
    for p in (3, 5):
        images = {1: 1, -1: chi(p)}
        for a, b in product(images, repeat=2):
            expected = int(a == b) if p == 3 else 1
            check(int(images[a] == images[b]) == expected, f'flow Hom at {p}')
    fourth = {pow(2, k, 5): 1j**k for k in range(4)}
    check(fourth[2] == 1j and fourth[pow(2, -1, 5)] == -1j, 'AC04 direction')


def report():
    cross = stream('review/crosswalk.jsonl', 'key')
    claims = stream('claims/claims.jsonl', 'id')
    records = {r['id']: r for r in json.loads(read(data / 'entities/records.json'))['records']}
    group = ['M04', 'M05', 'M07', 'M08']
    models = {}
    for line in read(root / 'docs/ARITHMETIC.md').splitlines():
        if line.startswith('| M0') or line.startswith(('| A08 ', '| A09 ', '| A10 ')):
            parts = [v.strip() for v in line.split('|')]
            rid = parts[1]
            models[rid] = parts[3]
            for parent in parts[2].split():
                check(any(m['type'] == 'review' and m['to'] == 'docs/ARITHMETIC.md · '+rid
                          for x in cross.values() if x['parent'] == parent for m in x['maps']), rid+' '+parent)
    check(set(models) == {f'M0{i}' for i in range(1,10)} | {'A08','A09','A10'}, 'Pilot 6 roster')
    check(set(models) & set(records) == set(models), 'revisit live mappings')

    def claim(n):
        return claims[f'CLM-{n:04d}']

    def cell(n):
        return f"{n:04d} {claim(n)['editStatus']}"

    for lo, hi, rid in [(93,100,'M04'),(101,105,'M05'),(106,107,'M07'),(108,111,'M08'),
                        (112,112,'A08'),(113,113,'A09'),(114,114,'A10')]:
        for n in range(lo, hi+1):
            sub = claim(n)['subject']
            check((sub['type'], sub['ref']) == ('record', rid), claim(n)['id'])
    for n, lane, value in [(95,'LN-D03','0'),(96,'LN-SY01','1'),(103,'LN-SY03','0'),(112,'LN-D01','1')]:
        c = claim(n)
        check(c['subject']['lane'] == lane and c['value'] == value, c['id'])
    check('M01' in claim(95)['hypotheses'] and claim(95)['predicate'] == 'source-placement', 'M04 floor owner')
    check(claim(105)['value'] == '0' and claim(110)['value'] == '1' and 'inertia' in claim(110)['hypotheses'], 'M09 at 2')
    check('Odd prime' in claim(114)['hypotheses'] and 'arithmetic' in claim(114)['hypotheses'], 'A10 scope')
    for rid in ('M01','M02','M03','M06','M09'):
        check(any(m['type'] == 'record' and m['to'] == rid for row in cross.values()
                  for m in row['maps']), rid+' direct mapping')
    for rid, dim, sy in [('M01',192,190), ('M02',198,196), ('M03',203,202)]:
        card = records[rid]
        for n in (dim, sy):
            lane = claim(n)['subject']['lane']
            check(card['measurements'][lane] == int(claim(n)['value']), claim(n)['id'])
        check(card['defaultDimLane'] == claim(dim)['subject']['lane'], rid+' floor')
    check(claim(203)['predicate'] == 'source-placement' and claim(203)['dependsOn'] == ['CLM-0192'],
          'M03 source')
    check(claim(202)['value'] == '2' and claim(204)['value'] == '2' and
          claim(206)['domain']['classifier'] == 'coarse-multiplicities', 'M03 symmetry, rank and classifier')
    check(chi(1) != chi(3) and claim(210)['value'] == '4', 'M06 conductor')
    for rank, factor, pilot, scope, value in [(215,217,109,{'primeClass':'odd'},'1'),
                                             (216,218,110,{'prime':2},'0')]:
        check(claim(rank)['domain'] == claim(factor)['domain'] == scope and
              claim(rank)['value'] == value and claim(factor)['value'] == claim(pilot)['value'],
              claim(factor)['id']+' M09 scope')
    chart = json.loads(read(data / 'charts/global.json'))
    instance = chart['identities']['m04']
    for world, ref in zip(['mot','gal','auto','lfun','dyn'], group+['A10']):
        check(instance['dots'][world]['ref'] == ref, 'm04 '+world)
    edges = {e['id']: (e['from'], e['to']) for e in chart['edges']}
    paths = {e['over']: (e['a'], e['b']) for e in instance['edges']}
    for n, name, a, b in [(115,'etale','mot','gal'), (116,'modularity','gal','auto'),
                          (117,'explicit','auto','lfun'), (118,'hasseweil','mot','lfun'), (119,'flow','gal','dyn')]:
        check(paths[name] == edges[name] == (a,b), name)
        check(claim(n)['subject'] == dict(type='chart-edge', ref=name, chart='global'), claim(n)['id'])
    graph = json.loads(read(data / 'relations/edges.json'))['edges']
    check([(e['a'],e['b']) for e in graph if e['id']=='flowglue'] == [('M04','A08')], 'flowglue base')
    check(claim(120)['subject'] == dict(type='edge',ref='flowglue') and 'A10' in claim(120)['value'], 'flowglue output')
    route = json.loads(read(data / 'routes/prime-to-adele.json'))
    for i, target in enumerate(['a08','a09','a10'], 5):
        link = route['links'][route['steps'][i]['link']]
        check(link['b'] == target and route['nodes'][target]['ref'] == target.upper(), target)
        check(claim(116+i)['subject'] == dict(type='route-step',ref=i), f'route {i}')
    check(route['links'][route['steps'][8]['link']]['dashed'], 'absolute comparison gap')
    props = ['faithful-on','full-on','fully-faithful-on','essentially-injective-on',
             'essentially-surjective-on','conservative-on']
    # Follow the chart links and select by domain, independent of claim order and ID ranges.
    refs = {e['id']: e.get('support', {}).get('refs', []) for e in chart['edges']}
    for n in (78,79,80,81,115,116,117,118,119):
        c = claim(n)
        check(c['id'] in refs[c['subject']['ref']] and
              c['domain']['identity'] == ('h1e' if n < 100 else 'm04'), c['id'])
    for n in (104,107,109,114,119,120):
        check(claim(n)['domain']['primeClass'] == 'odd', claim(n)['id'])
    for n in (105,110,123):
        check(claim(n)['domain']['prime'] == (3 if n == 123 else 2), claim(n)['id'])
    scoped = {}
    for ref in refs['flow']:
        c = claims[ref]
        if c['predicate'] not in props or c['domain']['identity'] != 'm04':
            continue
        key = (c['domain']['prime'], c['predicate'])
        check(key not in scoped, ref)
        scoped[key] = c
    for p, values in [(3,[1,1,1,1,0,1]), (5,[1,0,0,0,0,1])]:
        for pred, val in zip(props, values):
            check((p, pred) in scoped, f'missing flow {pred} at {p}')
            c = scoped[p, pred]
            check(c['subject'] == claim(119)['subject'] and c['value'] == str(bool(val)).lower(), c['id'])
    lines = [start, '### [Pilot 6 · Quadratic Artin motive](review/PILOT_06.md)', '',
             'MSC2020 from [Arithmetic](ARITHMETIC.md#6-the-quadratic-test). Numbers identify [claims](../data/claims/claims.jsonl). '
             'M03 and M04 use M01 for source placement. A dash means no separate claim in this batch.', '',
             '| ID | MSC2020 | Structure | Symmetry | Dimension or rank | Classification | Realization |',
             '|---|---|---|---|---|---|---|']
    columns = {'M04': [[93],[96],[94,95],[97,98],[99,100]], 'M05': [[101],[102,103],[105],[],[104,115]],
               'M07': [[106],[],[],[116],[107,117]], 'M08': [[108],[],[],[111],[109,110,118]]}
    columns.update({'M01': [[189],[190,191],[192],[193],[194]],
                    'M02': [[195],[196,197],[198],[199],[200]],
                    'M03': [[201],[202],[203,204],[205,206],[207]],
                    'M06': [[208],[209],[210],[211],[212]],
                    'M09': [[213],[214],[215,216],[217,218],[219]]})
    for rid, row in sorted(columns.items()):
        for ns in row:
            for n in ns:
                if claim(n)["subject"]["type"] == "record":
                    check(claim(n)['subject']['ref'] == rid, claim(n)['id'])
        fields = [', '.join(map(cell, ns)) or '—' for ns in row]
        lines.append(f'| [{rid}](review/PILOT_06.md#{rid.lower()}) | {models[rid]} | '+' | '.join(fields)+' |')
    lines += ['', '**Orbit and transport** · '+', '.join(cell(n) for n in [112,113,114,119,120,121,122,123])+'.','',
              '| Property on rational C₂ representations | p = 3 | p = 5 |','|---|---|---|']
    for pred in props:
        parts = [c['value']+' · '+c['id'][4:]+' '+c['editStatus'] for c in (scoped[p, pred] for p in (3,5))]
        lines.append('| '+pred+' | '+' | '.join(parts)+' |')
    lines += ['', '#### Global chart evidence · Pilots 5 and 6', '',
              'Claim IDs grouped by chart identity. References include negative assertions and do not imply acceptance.', '',
              '| Edge | h1e | m04 |', '|---|---|---|']
    for edge, targets in refs.items():
        if not any(claims[r].get('domain', {}).get('identity') in ('h1e', 'm04') for r in targets):
            continue
        cells = [', '.join(ref[4:] for ref in targets if claims[ref].get('domain', {}).get('identity') == name)
                 or '—' for name in ('h1e', 'm04')]
        lines.append('| '+edge+' | '+' | '.join(cells)+' |')
    return '\n'.join(lines+[end])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    examples()
    text = read(ledger)
    check(text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end), 'Pilot 6 markers')
    updated = text[:text.index(start)] + report() + text[text.index(end)+len(end):]
    if args.write:
        ledger.write_text(updated, encoding='utf8')
    else:
        check(updated == text, 'stale Pilot 6 matrix, rerun with --write')
    print('OK: M01–M09, Euler coefficients through 256, reciprocity examples, transport and Pilot 6 matrix')
