#!/usr/bin/env python3
"""Bind the R12 reading key to the route, card wording and scoped evidence."""
import json
from fractions import Fraction
from chart_packet import check, data, root

page = 'docs/review/charts/r-12.md'
records = {r['id']: r for r in json.loads((data / 'entities/records.json').read_text())['records']}
nodes = json.loads((data / 'routes/prime-to-adele.json').read_text())['nodes']
claims = {c['id']: c for c in map(json.loads, (data / 'claims/claims.jsonl').read_text().splitlines())}
keys = {r['key'] for r in map(json.loads, (data / 'review/crosswalk.jsonl').read_text().splitlines())}
predicates = dict(S='structure', Sy='symmetry', D='dimension', C='classification', R='realization')


def verify(stream):
    seen = set()
    for line in (root / page).read_text().splitlines():
        if not line.startswith('| A'):
            continue
        ref, parents, _, *numbers = map(str.strip, line.strip('|').split('|'))
        check(set(parents.split(', ')) <= keys, ref + ' source components')
        check(nodes[ref.lower()]['ref'] == ref and ref not in seen, ref + ' route')
        seen.add(ref)
        for key, number in zip(predicates, numbers, strict=True):
            cid = 'CLM-' + number
            c = stream[cid]
            check(c['subject']['ref'] == ref and c['predicate'] == predicates[key], cid + ' cell')
            if ref == 'A08' and key == 'D':
                check(number == '0112' and c['value'] == '1', cid + ' existing dimension')
                continue
            check(c['source'] == page + '#' + ref.lower(), cid + ' source')
            check(c['value'] == records[ref]['principles'][key]['text'], cid + ' wording')
            if ref == 'A10':
                check(c['domain'] == dict(primeClass='odd', orientation='arithmetic'), cid + ' scope')
            witness = {('A05', 'D'): 'CLM-0170', ('A07', 'Sy'): 'CLM-0171',
                       ('A09', 'R'): 'CLM-0172', ('A10', 'R'): 'CLM-0114'}.get((ref, key))
            if witness:
                check(witness in c['dependsOn'], cid + ' witness')
    check(seen == set('A02 A03 A04 A05 A07 A08 A09 A10'.split()), 'R12 roster')


verify(claims)
for number, change in [('0372', dict(dependsOn=['CLM-0171'])),
                       ('0376', dict(dependsOn=['CLM-0170'])),
                       ('0389', dict(domain=dict(prime=2, orientation='arithmetic')))]:
    cid = 'CLM-' + number
    try:
        verify({**claims, cid: {**claims[cid], **change}})
    except SystemExit as error:
        check(cid in str(error), cid + ' failed elsewhere')
    else:
        raise SystemExit(cid + ' broken copy passed')


# Rational local samples supported at 2 and 3. Keep the finite unit factors.
def normalize(real, at2, at3):
    factor = Fraction(1 if real > 0 else -1)
    for prime, local in ((2, at2), (3, at3)):
        check(local != 0, 'nonunit at a finite place')
        for n, sign in ((local.numerator, -1), (local.denominator, 1)):
            while n % prime == 0:
                n //= prime
                factor *= Fraction(prime)**sign
    return (real * factor, at2 * factor, at3 * factor)


for scale in [Fraction(1), Fraction(-3, 2), Fraction(4, 9)]:
    check(normalize(-6*scale, 2*scale, scale/3) == (9, -3, Fraction(-1, 2)), 'A04 representative')
check(normalize(-6, 10, Fraction(1, 3))[0:2] == (9, -15), 'A04 same norm, distinct unit')
print('OK: R12 route, principles, witnesses, domains and normalization')
