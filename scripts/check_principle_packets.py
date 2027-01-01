"""Check the five columns against the actual cards and their supporting claims."""
import json
from chart_packet import check, data, root

records = {r['id']: r for r in json.loads((data/'entities/records.json').read_text())['records']}
claims = {c['id']: c for c in map(json.loads, (data/'claims/claims.jsonl').read_text().splitlines())}
keys = dict(S='structure', Sy='symmetry', D='dimension', C='classification', R='realization')


def verify(packet, roster):
    path = f'docs/review/charts/r-{packet}.md'
    seen = []
    own = set()
    for line in (root/path).read_text().splitlines():
        if not line.startswith('| ') or line.startswith('| ID '):
            continue
        rid, *cells = map(str.strip, line.strip('|').split('|'))
        seen.append(rid)
        for key, suffix in zip(keys, cells, strict=True):
            cid = 'CLM-' + suffix
            c = claims[cid]
            check(c['subject']['type'] == 'record' and c['subject']['ref'] == rid
                  and c['predicate'] == keys[key], cid + ' wrong cell')
            text = records[rid]['principles'][key]['text']
            check(text.strip(), rid + ' missing card text')
            if c['source'].startswith(path+'#'):
                own.add(cid)
                check(c['source'] == path+'#'+rid.lower() and text == c['value'], cid + ' card drift')
                if key == 'D':
                    check(c['domain']['measure'] and 'lane' not in c['subject'], cid + ' dimension scope')
    check(seen == roster.split(), path + ' roster')
    check(own == {i for i, c in claims.items() if c['source'].startswith(path+'#')}, path + ' missing rows')


verify(13, 'M03 M04 M05 M06 M07 M08 M09')
check(set(claims['CLM-0408']['dependsOn']) == {'CLM-0215', 'CLM-0216'}, 'both inertia cases')
check(claims['CLM-0398']['domain'] == dict(primeClass='odd', orientation='arithmetic'), 'M05 Frobenius scope')

verify(14, 'E02 E03 E04 E05 E06 h1E fE LEs')
for p, ids in [(3, ('0320', '0322')), (5, ('0321', '0323'))]:
    for a, suffix in zip((1, 4), ids):
        points = 1 + sum((y*y - x**3 + a*x) % p == 0 for x in range(p) for y in range(p))
        check(p + 1 - points == int(claims['CLM-'+suffix]['value']), 'CLM-'+suffix+' trace')
check({'CLM-0321', 'CLM-0323'} <= set(claims['CLM-0421']['dependsOn'])
      and claims['CLM-0421']['domain']['prime'] == 5
      and '−2 and +2' in claims['CLM-0421']['value'], 'CLM-0421 ordered fifth coefficients')

verify(15, 'B01 H02 Z20 DG11')
check(records['B01']['principleParks']['D'] and 'defaultDimLane' not in records['B01'],
      'B01 has no family CW floor')
check(records['H02']['principleParks']['C'] and claims['CLM-0428']['domain'] ==
      dict(quotient='Diff₀', holonomy='full G₂'), 'H02 quotient and scope')
for i in range(429, 432):
    c = claims[f'CLM-{i:04}']
    check(c['domain']['legs'] == 1 and c['domain']['convention'] == 'untwisted', c['id'])
check('CLM-0297' in claims['CLM-0431']['dependsOn'], 'Z20 order witness')
for i in range(432, 437):
    check(claims[f'CLM-{i:04}']['domain']['model'] == 'pointed monoid', 'DG11 model')


# In the free pointed line a generator maps to zero or to a single monomial.
# Coefficients are in increasing degree. Test an endomorphism and a translation.
def lifts(coefficients):
    return not any(coefficients) or (coefficients.count(1) == 1 and all(a in (0, 1) for a in coefficients))


check(lifts([0]) and lifts([0, 0, 1]) and not lifts([1, 1]) and not lifts([0, 2]), 'DG11 lifts')

verify(16, 'A12 MA10')
for rid, first in [('A12', 437), ('MA10', 442)]:
    r = records[rid]
    check(r['status'] == 'ghost' and not r.get('measurements'), rid + ' proposal promoted')
    for offset, key in enumerate(keys):
        c = claims[f'CLM-{first+offset:04}']
        check(c['subject']['ref'] == rid and c['predicate'] == keys[key]
              and c['editStatus'] == 'blocked' and c['mathStatus'] == 'conjectural'
              and all(claims[d]['editStatus'] != 'blocked' for d in c['dependsOn'])
              and c['reason'] == r['principleParks'][key],
              c['id'] + ' lost its blocker')


# F4 = F2[a]/(a²+a+1). Low bit = constant coefficient. A row acts on a line
# with rank zero exactly when it kills a representative of that line.
def product(x, y):
    return (x if y & 1 else 0) ^ (((x << 1) ^ (7 if x & 2 else 0)) if y & 2 else 0)


def rank(row, v):
    return int(product(row[0], v[0]) != product(row[1], v[1]))


lines = [(1, x) for x in range(4)] + [(0, 1)]
rows = [(x, y) for x in range(4) for y in range(4)]
descend = [v for v in lines if all(rank(t, v) == rank(tuple(product(x, x) for x in t), v)
                                   for t in rows)]
check(descend == [(1, 0), (1, 1), (0, 1)], 'MA18 prime-field line test')
check(rank((2, 1), (1, 2)) == 0 and rank((3, 1), (1, 2)) == 1, 'MA18 counterexample')

# In F9 = F3[i], i³ = -i. A change of basis by i intertwines the two
# scalar comparisons, but no nonzero element of F3 does so.
check(1j == -(1j**3) and all((a + a**3) % 3 for a in (1, 2)), 'descent at 3')
# Average the C2 action in characteristic zero to compute invariant rank.
def invariant_rank(sign):
    return (1 + sign) // 2


check(invariant_rank(-1)**2 == 0 and invariant_rank((-1)**2) == 1, 'inertia at 2')

parked = {f'CLM-{n:04}' for n in range(437, 447)}
check(not any(parked.intersection(c['dependsOn']) for c in claims.values()),
      'a claim depends on an unconstructed R16 object')
