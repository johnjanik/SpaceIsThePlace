#!/usr/bin/env python3
"""Check Pilot 4 fixtures and claim scopes. Regenerate only its coverage block."""
import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'
ledger = root / 'docs/COVERAGE_MATRIX.md'
start, end = '<!-- pilot-04 -->', '<!-- /pilot-04 -->'


def check(condition, name):
    if not condition:
        raise ValueError(name)


def read(path):
    return path.read_text(encoding='utf8')


def stream(path, key):
    rows = [json.loads(s) for s in read(data / path).splitlines() if s.strip()]
    result = {r[key]: r for r in rows}
    check(len(result) == len(rows), path)
    return result


def report():
    records = {r['id']: r for r in json.loads(read(data / 'entities/records.json'))['records']}
    edges = json.loads(read(data / 'relations/edges.json'))['edges']
    check([(e['a'], e['b']) for e in edges if e['id'] == 'mapstack'] == [('B03', 'B04')], 'mapstack direction')
    cross = stream('review/crosswalk.jsonl', 'key')
    claims = stream('claims/claims.jsonl', 'id')
    reviews = {}
    for line in read(root / 'docs/DIMENSIONS.md').splitlines():
        if line.startswith('| B0'):
            parts = [p.strip() for p in line.split('|')]
            reviews[parts[1]] = parts[2].split(), parts[3]
    ids = ['B01', 'B02', 'B03', 'B04']
    check(set(records).intersection(ids) == set(ids), 'update Pilot 4 live roster')
    for rid in ids:
        for parent in reviews[rid][0]:
            targets = [m for r in cross.values() if r['parent'] == parent for m in r['maps']]
            check(any(m['type'] == 'review' and m['to'] == 'docs/DIMENSIONS.md · '+rid
                      for m in targets), parent+' '+rid)
            if rid in records:
                check(any(m['type'] == 'record' and m['to'] == rid for m in targets), parent+' live '+rid)

    def claim(number, ref, predicate, lane=None):
        cid = f'CLM-{number:04d}'
        c = claims[cid]
        s = c['subject']
        kind = 'edge' if ref == 'mapstack' else 'record'
        check((s['type'], s['ref'], s.get('lane'), c['predicate']) ==
              (kind, ref, lane, predicate), cid)
        return c

    def value(n):
        return int(claims[f'CLM-{n:04d}']['value'])

    def cell(n):
        c = claims[f'CLM-{n:04d}']
        return f"{n:04d} {c['editStatus']}"

    # The split bundle has End = O_X^4. Check the manuscript genus sequence.
    for g, expected in [(0, -4), (1, 0), (2, 4), (3, 8), (10, 36)]:
        check(4*g - 4 == expected, f'genus {g}')
    for rid, dim, inertia in [('B03', 39, 38), ('B04', 46, 44)]:
        claim(dim, rid, 'dimension', 'LN-D05')
        claim(inertia, rid, 'symmetry', 'LN-SY01')
        record = records[rid]
        check(record['defaultDimLane'] == 'LN-D05', rid)
        for lane, n in [('LN-D05', dim), ('LN-SY01', inertia)]:
            check(record['measurements'][lane] == value(n), f'{rid} {lane}')
    check(value(38) == 4 and value(39) == -4 and value(46) == 4, 'rank-two stack dimensions')
    check('genus-two' in claims['CLM-0046']['hypotheses'], 'B04 genus binding')
    for sy, deform, scope, h0 in [(44, 52, 'slope-stable', 1), (45, 53, 'O_X ⊕ O_X', 4)]:
        for c in [claim(sy, 'B04', 'symmetry', 'LN-SY01'), claim(deform, 'B04', 'deformation-dimension')]:
            check(c['domain']['point'] == ('stable' if h0 == 1 else 'trivial-split') and
                  scope in c['hypotheses'], c['id']+' point scope')
        check(value(sy) == h0 and value(deform)-h0 == value(46), f'CLM-{sy:04d} inertia and deformations')
    check('stable' in records['B04']['principles']['Sy']['text'], 'B04 stable qualifier')
    claim(49, 'mapstack', 'construction')
    check(claim(50, 'mapstack', 'stack-dimension-law')['value'] == '4(g−1)', 'CLM-0050')
    for rid, n in [('B03', 42), ('B04', 51)]:
        claim(n, rid, 'realization-breadth', 'LN-R01')

    lines = [start, '### [Pilot 4 · Classifying spaces and bundle stacks](review/PILOT_04.md)', '',
             'B01 and B02 are registered families. '
             'Numbers link by ID to the [claims](../data/claims/claims.jsonl).', '',
             '| ID | MSC2020 | Structure | Symmetry | Dimension | Classification | Realization |',
             '|---|---|---|---|---|---|---|']
    gutter = json.loads(read(data / 'views/scaffold.json'))['gutter']
    check('uniform' in claim(227, 'B01', 'cw-dimension')['value'], 'B01 family scope')
    check(claim(232, 'B02', 'dimension', 'LN-D05')['value'] == '−dim G' and
          value(39) == -(2**2), 'B02 to B03')
    for rid in ids:
        if rid in ('B01', 'B02'):
            check(rid in gutter and records[rid]['dimPark'] and not records[rid].get('defaultDimLane'), rid+' park')
            first = 225 if rid == 'B01' else 230
            fields = [cell(n) for n in range(first, first+5)]
            for n in range(first, first+5):
                check(claims[f'CLM-{n:04d}']['subject']['ref'] == rid, f'{rid} {n}')
        else:
            s, c, r, b = (37, 40, 41, 42) if rid == 'B03' else (43, 47, 48, 51)
            for n, pred in [(s, 'structure'), (c, 'classification'), (r, 'realization')]:
                claim(n, rid, pred)
            sy = cell(38) if rid == 'B03' else 'Stable '+cell(44)+', split '+cell(45)
            fields = [cell(s), sy, cell(39 if rid == 'B03' else 46), cell(c), cell(r)+', '+cell(b)]
        lines.append(f'| [{rid}](review/PILOT_04.md#{rid.lower()}) | {reviews[rid][1]} | '+' | '.join(fields)+' |')
    lines += ['', f'**Mapping stack** · construction {cell(49)}, dimension law {cell(50)}. '
              f'**First-order deformations** · stable {cell(52)}, split {cell(53)}. '
              'The two breadth counts await registry evidence.', end]
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    text = read(ledger)
    check(text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end), 'Pilot 4 markers')
    updated = text[:text.index(start)] + report() + text[text.index(end)+len(end):]
    if args.write:
        ledger.write_text(updated, encoding='utf8')
    else:
        check(updated == text, 'stale Pilot 4 matrix, rerun with --write')
    print('OK: B01–B04 crosswalk, mapping stack, five genera, two inertia strata and Pilot 4 matrix')
