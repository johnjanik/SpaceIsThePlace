#!/usr/bin/env python3
"""Check first pilot examples and produce the review block of the coverage ledger."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import log
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'
matrix = root / 'docs/COVERAGE_MATRIX.md'
text = matrix.read_text(encoding='utf-8')


def read_lines(name):
    return [json.loads(s) for s in (data / name).read_text(encoding='utf-8').splitlines() if s.strip()]


def check(ok, context):
    if not ok:
        raise ValueError(context)


def pull(f, values):
    return tuple(values[i] for i in f)


def examples():
    # All maps between nonempty sets of sizes <= 3, on indicator functions.
    for n, m in product(range(1, 4), repeat=2):
        basis = [tuple(int(i == j) for j in range(m)) for i in range(m)]
        for f in product(range(m), repeat=n):
            images = [pull(f, e) for e in basis]
            check(all(sum(col) == 1 for col in zip(*images)), ('unit', f))
            check(tuple(col.index(1) for col in zip(*images)) == f, ('dual', f))
            for g in product(range(2), repeat=m):
                check(pull(pull(f, g), (0, 1)) == pull(f, pull(g, (0, 1))), ('composition', f, g))
    fixed, swap = (0, 1), (1, 0)
    maps = list(product(range(2), repeat=2))
    check(not any(pull(fixed, f) == pull(f, swap) for f in maps), 'F03 descent')
    check(sum(pull(swap, f) == pull(f, swap) for f in maps) == 2, 'F03 symmetry')
    # Prefix cylinders and separated intervals. No inference from finite counts to dimension.
    for base in (3, 4):
        for k in range(1, 9):
            length = Fraction(1, base ** k)
            starts = [sum(Fraction((base-1)*bit, base**i) for i, bit in enumerate(bits, 1))
                      for bits in product((0, 1), repeat=k)]
            check(len(starts) == 2**k and starts[0] == 0 and starts[-1]+length == 1, (base, k))
            check(all(a + length < b for a, b in zip(starts, starts[1:])), ('gap', base, k))
    check(log(2)/log(4) == 0.5 and round(log(2)/log(3), 4) == 0.6309, 'C02 display')


def report():
    rows = {c[1].strip(): c[2].strip() for line in text.splitlines()
            if line.startswith('| ') and len(c := line.split('|')) >= 4}
    cross = read_lines('review/crosswalk.jsonl')
    claims = read_lines('claims/claims.jsonl')
    links = set()
    for x in cross:
        check(x['spelling'] in rows.get(x['parent'], ''), x['key'])
        for m in x['maps']:
            if m['type'] == 'record':
                links.add(m['to'])
            else:
                path = m['to'].split(' · ')[0].split('#')[0]
                check((root / path).is_file(), (x['key'], path))
    pilots = ['F01', 'F02', 'F03', 'C01', 'C02']
    check(set(pilots) <= links, 'pilot mapping missing')
    by_id = {c['id']: c for c in claims}
    for num, ref, lane, val in [(3, 'F01', 'LN-D06', '0'), (14, 'F03', 'LN-D03', '0'),
                                (19, 'C01', 'LN-D06', '0'), (25, 'C02', 'LN-D07', 'log(2)/log(3)'),
                                (26, 'C02', 'LN-D06', '0')]:
        cid = f'CLM-{num:04d}'
        c = by_id[cid]
        check(c['subject'] == dict(type='record', ref=ref, lane=lane) and c['value'] == val, cid)
    headers = ['Structure', 'Symmetry', 'Dimension', 'Classification', 'Realization']
    lines = ['<!-- first-pilots -->', '### [First two pilot packets](review/PILOTS_01_02.md)', '',
             'Each cell lists [claim numbers](../data/claims/claims.jsonl) and their editorial states. '
             'A ready assertion does not finalize a record. MSC2020 codes follow [Foundations](FOUNDATIONS.md).', '',
             '| ID | MSC2020 | ' + ' | '.join(headers) + ' |', '|---|---|---|---|---|---|---|']
    foundation = (root / 'docs/FOUNDATIONS.md').read_text(encoding='utf-8').splitlines()
    totals = Counter()
    for ref in pilots:
        codes = next(l.split('|')[3].strip() for l in foundation if l.startswith('| '+ref+' |'))
        cells = {h.lower(): [] for h in headers}
        for c in claims:
            if c['subject']['type'] != 'record' or c['subject']['ref'] != ref:
                continue
            kind = c['predicate']
            if kind in ('cardinality', 'spectral-dimension'):
                kind = 'dimension'
            if kind not in cells:
                continue
            cells[kind].append(c['id'][4:] + ' ' + c['editStatus'])
            totals[c['editStatus']] += 1
        check(all(cells.values()), ref)
        lines.append('| '+ref+' | '+codes+' | '+' | '.join(', '.join(v) for v in cells.values())+' |')
    lines.extend(['', 'Pilot cells · ' + ' · '.join(f'{n} {s}' for s, n in sorted(totals.items())) +
                  '. Presentation review remains open.', '', '<!-- /first-pilots -->'])
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true', help='regenerate the marked pilot table')
    args = parser.parse_args()
    examples()
    block = report()
    start = text.index('<!-- first-pilots -->')
    end = text.index('<!-- /first-pilots -->', start) + len('<!-- /first-pilots -->')
    updated = text[:start] + block + text[end:]
    if args.write:
        matrix.write_text(updated, encoding='utf-8')
    else:
        check(updated == text, 'stale coverage matrix, rerun with --write')
    print('OK: finite maps, descent, Cantor intervals, component spellings, typed claims and pilot matrix')
