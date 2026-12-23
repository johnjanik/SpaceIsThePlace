#!/usr/bin/env python3
"""Exercise Pilot 5 and reproduce its coverage block. No application data writes."""
import argparse
import importlib.util
import json
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'
ledger = root / 'docs/COVERAGE_MATRIX.md'
start, end = '<!-- pilot-05 -->', '<!-- /pilot-05 -->'
_spec = importlib.util.spec_from_file_location('newforms', root / 'scripts/newforms.py')
newforms = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(newforms)


def check(condition, name):
    if not condition:
        raise ValueError(name)


def read(path):
    return path.read_text(encoding='utf8')


def stream(path, key):
    rows = [json.loads(s) for s in read(data / path).splitlines() if s.strip()]
    result = {r[key]: r for r in rows}
    check(len(rows) == len(result), path)
    return result


def example(a, p):
    # Only the two short Weierstrass examples with b = 0 in the review.
    if (-64*a**3) % p == 0:
        raise ValueError('singular equation')
    counts = [sum((y*y-x**3-a*x) % p == 0 for y in range(p)) for x in range(p)]
    trace = p+1-(sum(counts)+1)
    return counts, (1, -trace, p)


def examples():
    for a in (-1, -4):
        try:
            example(a, 2)
        except ValueError as err:
            check(str(err) == 'singular equation', 'bad reduction guard')
        else:
            raise ValueError('p=2 accepted')
        check(example(a, 3) == ([1, 1, 1], (1, 0, 3)), 'trace collision at 3')
    check(example(-1, 5) == ([1, 1, 2, 2, 1], (1, 2, 5)), 'LI02')
    check(example(-4, 5) == ([1, 0, 1, 1, 0], (1, -2, 5)), 'twist at 5')
    # det(1-T F^{-1}) reverses coefficients and divides by det F in rank two.
    def reverse(poly):
        return tuple(Fraction(x, poly[-1]) for x in reversed(poly))
    good = example(-1, 5)[1]
    check(reverse(good) == (1, Fraction(2, 5), Fraction(1, 5)), 'Frobenius orientation')
    check(reverse(reverse(good)) == good, 'dual and inverse cancel')


def modular_side():
    """The newforms of the two worked curves, found without counting, against the counts at every good prime to 97."""
    f = newforms.newform({4: 2, 8: 2}, 32, 100)
    g = newforms.newform({8: 8, 4: -2, 16: -2}, 64, 100, (32, f))
    check([newforms.conductor(a) for a in (-1, -4)] == [(32, {2: 'III'}), (64, {2: 'I2*'})], 'conductors')
    check(newforms.conductor(4)[0] == 32, 'conductor of the isogenous curve')
    check([newforms.dimension(n) for n in (16, 32, 64)] == [0, 1, 3], 'dimensions at levels 16, 32 and 64')
    for p in (p for p in range(3, 100) if all(p % d for d in range(2, p))):
        check([-example(a, p)[1][1] for a in (-1, -4)] == [f[p], g[p]], f'counts and newforms at {p}')
        # Martin and Ono list y² = x³ + 4x at conductor 32. It is 2-isogenous to y² = x³ − x, so the counts agree.
        check(example(4, p)[1] == example(-1, p)[1], f'isogenous curves at {p}')
        # Their Theorem 3: p = (2n+1)² + 4m² with n, m ≥ 0 when p ≡ 1 mod 4, and both coefficients are 0 when p ≡ 3.
        published = [((-1)**(n+m)*(4*n+2), (-1)**n*(4*n+2)) for n in range(p) for m in range(p) if (2*n+1)**2+4*m*m == p]
        check((published or [(0, 0)]) == [(f[p], g[p])] and bool(published) == (p % 4 == 1), f'published formula at {p}')
    for parts, n, older in (({4: 2, 8: 2}, 64, (32, f)), ({8: 8, 4: -2, 16: -2}, 32, None), ({8: 3}, 64, (32, f))):
        try:
            newforms.newform(parts, n, 17, older)
        except ValueError:
            continue
        raise ValueError(f'{parts} passed as the newform of level {n}')
    return [(newforms.eta_text(q), newforms.series(x[:18])) for q, x in (({4: 2, 8: 2}, f), ({8: 8, 4: -2, 16: -2}, g))]


def report():
    cross = stream('review/crosswalk.jsonl', 'key')
    claims = stream('claims/claims.jsonl', 'id')
    records = {r['id']: r for r in json.loads(read(data / 'entities/records.json'))['records']}
    models = {}
    for line in read(root / 'docs/DIMENSIONS.md').splitlines():
        if line.startswith('| E0'):
            fields = [f.strip() for f in line.split('|')]
            rid = fields[1]
            models[rid] = fields[3]
            for parent in fields[2].split():
                check(any(m['type'] == 'review' and m['to'] == 'docs/DIMENSIONS.md · '+rid
                          for r in cross.values() if r['parent'] == parent for m in r['maps']), parent+' '+rid)
    check(records['E05']['kind'] == 'manifestation record', 'E05 manifestation record')
    for rid in ['E01', 'E02', 'E03', 'E04', 'E05', 'E06', 'h1E', 'fE', 'LEs']:
        check(records[rid]['status'] == ('registered' if rid in models else 'intake'), rid)
        check(any(m['type'] == 'record' and m['to'] == rid for r in cross.values() for m in r['maps']), rid)

    def claim(n):
        return claims[f'CLM-{n:04d}']

    check(claim(222)['value'] == '2' and 'one-dimensional' in claim(223)['value']
          and 'ℂ' in claim(224)['value'], 'E05 rank, filtration and comparison')
    check('no live record' not in claim(59).get('reason', ''), 'CLM-0059 obsolete blocker')

    def cell(n):
        return f"{n:04d} {claim(n)['editStatus']}"

    for n, rid, lane, value in [
            (55,'E01','LN-SY01',0), (56,'E01','LN-D03',1), (57,'E01','LN-C01',1),
            (61,'E02','LN-D02',1), (62,'E02','LN-D01',2),
            (64,'E03','LN-D03',2), (65,'E03','LN-D04',1), (67,'E04','LN-D05',1),
            (71,'E06','LN-SY03',4), (82,'E01','LN-SY02',2), (90,'E04','LN-SY01',0)]:
        c = claim(n)
        check(c['subject'] == dict(type='record', ref=rid, lane=lane) and c['value'] == str(value), c['id'])
        if n in (55, 56, 57, 61, 62, 64, 67):
            check(records[rid]['measurements'][lane] == value, rid+' '+lane)
    check('Non-CM' in claim(71)['hypotheses'], 'CLM-0071 non-CM scope')
    check('1728' in claim(82)['hypotheses'] and 'excluding' in claim(82)['hypotheses'], 'CLM-0082 scope')
    for n in (63, 70):
        check(claim(n)['value'] == '2' and 'lane' not in claim(n)['subject'], f'rank {n}')
    check('Geometric Frobenius' in claim(79)['hypotheses'] and 'p ≠ ℓ' in claim(79)['hypotheses'], 'CLM-0079 direction')
    edges = {e['id']: (e['a'], e['b']) for e in json.loads(read(data / 'relations/edges.json'))['edges']}
    for n, name, a, b in [(75,'intmodel','E01','E03'), (76,'analytify','E01','E02'), (77,'classif','E04','E01')]:
        check(edges[name] == (a, b) and claim(n)['subject'] == dict(type='edge', ref=name), name)
    # The two worked curves are examples of E01, so every claim carries its own equation.
    curves = {-1: 'y² = x³ − x', -4: 'y² = x³ − 4x'}
    pair = ', '.join(curves.values())
    twist = [(316, 'pointed-isomorphism', dict(pair=pair, base='ℚ'), 'not isomorphic'),
             (317, 'pointed-isomorphism', dict(pair=pair, base='ℚ(√2)'), 'isomorphic by u = √2')]
    for i, (a, eq) in enumerate(curves.items()):
        twist += [(318+i, 'j-invariant', dict(example=eq), '1728'),
                  (324+i, 'equation-reduction', dict(example=eq, prime=2), 'singular'),
                  (326+i, 'complex-multiplication', dict(example=eq), 'ℤ[i]')]
        for k, p in enumerate((3, 5)):
            counts, poly = example(a, p)
            twist.append((320+2*i+k, 'frobenius-trace', dict(example=eq, prime=p), str(-poly[1])))
            check(f"{sum(counts)+1} points, by x: {', '.join(map(str, counts))}" in claim(320+2*i+k)['hypotheses'], f'{eq} count at {p}')
    for n, predicate, domain, value in twist:
        c = claim(n)
        check((c['subject'], c['predicate'], c.get('domain'), c['value']) == (dict(type='record', ref='E01'), predicate, domain, value), c['id'])
    forms = []
    for i, (eq, level, (eta, q)) in enumerate(zip(curves.values(), ('32', '64'), modular_side())):
        for n, rid, predicate, value in ((329+i, 'E01', 'conductor', level), (331+i, 'fE', 'newform', eta)):
            c = claim(n)
            check((c['subject'], c['predicate'], c.get('domain'), c['value']) == (dict(type='record', ref=rid), predicate, dict(example=eq), value), c['id'])
            forms.append(n)
        check(f'Expansion: {q}' in claim(331+i)['hypotheses'] and f'CLM-{329+i:04d}' in claim(331+i)['dependsOn'], f'{eq} newform')
    check({'CLM-0079', 'CLM-0080'} <= set(claim(81)['dependsOn']), 'CLM-0081 rests on modularity')
    check(claim(328)['subject'] == dict(type='record', ref='LEs') and 'CLM-0081' in claim(328)['dependsOn'], 'CLM-0328 rests on the theorem')
    chart = json.loads(read(data / 'charts/global.json'))
    route = chart['identities']['h1e']
    for world, rid in [('mot','h1E'), ('gal','E06'), ('auto','fE'), ('lfun','LEs')]:
        check(route['dots'][world]['ref'] == rid, 'h1e '+world)
    check(route['dots']['dyn'] is None, 'review new dynamical comparison')
    paths = {e['id']: (e['from'], e['to']) for e in chart['edges']}
    actual = {e['over']: (e['a'], e['b']) for e in route['edges']}
    for n, name, a, b in [(78,'etale','mot','gal'), (79,'modularity','gal','auto'),
                          (80,'explicit','auto','lfun'), (81,'hasseweil','mot','lfun')]:
        check(paths[name] == actual[name] == (a, b), 'h1e '+name)
        check(claim(n)['subject'] == dict(type='chart-edge', ref=name, chart='global'), name)
    lines = [start, '### [Pilot 5 · Elliptic curve](review/PILOT_05.md)', '',
             'Claim numbers refer to the [review stream](../data/claims/claims.jsonl). '
             'MSC2020 codes come from [Dimensions](DIMENSIONS.md#5-one-elliptic-curve-across-bases). '
             'Rank and geometric dimension are separate measurements.', '',
             '| ID | MSC2020 | Structure | Symmetry | Dimension or rank | Classification | Realization |',
             '|---|---|---|---|---|---|---|']
    cells = {'E01': [[54],[55,82],[56,87],[57],[58,59]], 'E02': [[60],[83],[61,62,63],[84],[76]],
             'E03': [[88],[85],[64,65],[89],[75]], 'E04': [[66],[90],[67],[68],[91,77]],
             'E05': [[220],[221],[222],[223],[224]], 'E06': [[69],[71],[70],[92],[86]]}
    for rid, columns in cells.items():
        for col in columns:
            for n in col:
                if n not in (75, 76, 77):
                    check(claim(n)['subject']['ref'] == rid, f'{rid} {n}')
        values = [', '.join(map(cell, col)) or ('Claims pending' if rid in records else 'Review only') for col in columns]
        lines.append(f'| [{rid}](review/PILOT_05.md#{rid.lower()}) | {models[rid]} | '+' | '.join(values)+' |')
    intake = []
    for n, rid in [(72,'h1E'), (73,'fE'), (74,'LEs')]:
        check(claim(n)['subject']['ref'] == rid, rid)
        intake.append(rid+' '+cell(n))
    lines += ['', '**Intake** · '+', '.join(intake)+'. See [MA12](OBJECTS_22_MOTIVES.md#ma12) and [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) for MSC scope.', '',
              f'**Two worked curves of E01** · {pair} · '+', '.join(cell(n) for n in sorted(t[0] for t in twist))+'.', '',
              '**Conductors and newforms of the two curves** · '+', '.join(cell(n) for n in sorted(forms))+'.', '',
              '**Global chart, h1e only** · '+', '.join(claim(n)['subject']['ref']+' '+cell(n) for n in range(78,82))+', continuation '+cell(328)+'.', end]
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    examples()
    text = read(ledger)
    check(text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end), 'Pilot 5 markers')
    updated = text[:text.index(start)] + report() + text[text.index(end)+len(end):]
    if args.write:
        ledger.write_text(updated, encoding='utf8')
    else:
        check(updated == text, 'stale Pilot 5 matrix, rerun with --write')
    print('OK: elliptic dimensions, ranks, twists, Frobenius, conductors, newforms, three relations, four chart comparisons and Pilot 5 matrix')
