"""R05 review fixtures. No runtime authorization."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'
doc = (root/'docs/review/charts/r-05.md').read_text()
edges = {e['id']: e for e in json.loads((data/'relations/edges.json').read_text())['edges']}
types = {t['id']+'.'+s for t in json.loads((data/'entities/edgetypes.json').read_text())['families']
         for s in t['subtypes']}
claims = {int(c['id'][4:]): c for c in map(json.loads, (data/'claims/claims.jsonl').read_text().splitlines())}


def check(ok, label):
    if not ok:
        raise SystemExit('R05 '+label)


def signature(row):
    name, display, steps, slots, result, scope, ids = row
    roles = [tuple(x.split('=')) for x in slots.split()]
    check(len(dict(roles)) == len(roles), name+' duplicate')
    return display, steps.split(), dict(roles), result, scope, list(map(int, ids.split()))


expected = {}
expected['classif'] = signature(['classif', 'E04→E01', 'ET10.classifying-map', 'base=SpecQ family=E01 classifier=E04', 'SpecQ→E04', 'pointed/Q', '77 333 334 335 336'])
expected['analytify'] = signature(['analytify', 'E01→E02', 'ET09.base-change ET03.apply-functor', 'change=E01,Q→C analytic=EC', 'E02', 'pointed/C', '76'])
expected['intmodel'] = signature(['intmodel', 'E01→E03', 'ET07.choose-model ET09.generic-fiber-of ET04.sameness-witness', 'curve=E01 model=E03 pullback=E03,SpecQ comparison=generic,E01', 'generic≅E01', 'SN02/Q', '75'])
expected['mapstack'] = signature(['mapstack', 'B03→B04', 'ET07.mapping-object ET12.natural-transformation', 'mapping=X,B03 tests=T comparison=Map(T),B04(T)', 'B04', 'genus2/k', '49 50'])
expected['holonomy'] = signature(['holonomy', 'H01→H02', 'ET08.reduces-structure ET06.measurement', 'reduction=H02,φ,H01 connection=Levi-Civita frame=adapted', 'Hol⊆G2', 'parallel/R', '149 150 151 152 153 154 155 156'])
expected['flowglue'] = signature(['flowglue', 'M04→A08', 'ET06.realization-value ET07.glue ET09.lies-over', 'source=M04 coefficient=M05 return=Frob3 base=A08 projection=A10,A08', 'A10', 'arithmetic/p3/ℓ5', '115 119 120 123'])


def valid(row):
    name = row[0]
    display, steps, roles, result, scope, ids = signature(row)
    edge = edges[name]
    return (signature(row) == expected[name] and display == edge['a']+'→'+edge['b']
            and set(steps) <= types and all(claims[i]['editStatus'] != 'blocked' for i in ids)
            and any(claims[i]['subject'] == dict(type='edge', ref=name) for i in ids))


rows = [list(map(str.strip, l.split('|')[1:-1])) for l in doc.splitlines() if l.startswith('| ')]
check(set(edges) == set(expected), 'relation inventory')
check({r[0] for r in rows if r[0].startswith('SN')} ==
      {n['id'] for n in json.loads((data/'entities/sameness.json').read_text())['notions']}, 'SN inventory')
for name in edges:
    row, = [r for r in rows if r[0] == name]
    check(valid(row), name)
    reordered = row.copy()
    reordered[3] = ' '.join(reversed(row[3].split()))
    check(valid(reordered), name+' named order')
    for i, bad in [(1, '→'.join(reversed(row[1].split('→')))), (2, 'ET99.unknown'),
                   (3, ' '.join(row[3].split()[:-1])), (4, row[1].split('→')[0]),
                   (5, 'arithmetic/p7/ℓ5'), (6, ' '.join(row[6].split()[1:]))]:
        broken = row.copy()
        broken[i] = bad
        check(not valid(broken), name+' mutation '+str(i))
    for token in row[3].split():
        key, value = token.split('=')
        if ',' in value:
            swap = row.copy()
            swap[3] = row[3].replace(token, key+'='+','.join(reversed(value.split(','))))
            check(not valid(swap), name+' tuple order')


def evidence(certs, scope, prop):
    signs = {sign for domain, predicate, sign in certs if (domain, predicate) == (scope, prop)}
    return {frozenset(): 'unknown', frozenset([True]): 'yes',
            frozenset([False]): 'no'}.get(frozenset(signs), 'conflict')


def recover(certs, scope):
    return all(evidence(certs, scope, p) == 'yes' for p in ('same-image', 'preserves', 'reflects'))


scope = ('F', 'SN02', 'SN12', 'Q', 'covariant')
facts = [(scope, p, True) for p in ('same-image', 'preserves', 'reflects')]
check(recover(facts, scope) and not recover(facts[:-1], scope), 'completeness')
for i in range(len(scope)):
    other = scope[:i]+('other',)+scope[i+1:]
    check(not recover(facts[:-1]+[(other, 'reflects', True)], scope), 'scope mismatch')
conflict = facts+[(scope, 'reflects', False)]
check(evidence(conflict, scope, 'reflects') == 'conflict' and
      not recover(conflict, scope) and not recover(conflict[::-1], scope), 'quarantine')
# On Q-lines an intertwiner is a scalar x with (1 - (-1))x = 0.
scalars = {-1, 0, 1}
intertwiners = {x for x in scalars if x == -x}
check(intertwiners == {0} and 1 in scalars - intertwiners, "unit/sign Hom")
forget = [(scope, "faithful", True), (scope, "conservative", True),
          (scope, "full", False), (scope, "reflects", False)]
check(not recover(facts[:-1]+forget, scope), "faithfulness cannot identify objects")
objects, arrows = {"*": "*"}, {0: "id", 1: "id"}
check(len(set(objects.values())) == len(objects) and len(set(arrows.values())) < len(arrows),
      "BC2 endomorphism collapse")
check(claims[300]['editStatus'] == 'blocked' and
      claims[301]['domain']['endpoints'] == 'principal-W' and
      'CLM-0301' not in claims[300]['dependsOn'], 'W/global barrier')


def reopen(seed):
    """Compute the review impact without changing decisions in the ledger."""
    affected = {seed}
    while True:
        consumers = {row['id'] for row in claims.values()
                     if affected.intersection(row.get('dependsOn', []))}
        if consumers <= affected:
            return affected
        affected.update(consumers)


impact = reopen('CLM-0119')
check({'CLM-0120', 'CLM-0258'} <= impact and 'CLM-0301' not in impact,
      'return action must reopen indirect consumers')
check('CLM-0306' in reopen('CLM-0305'), 'eigenobject depends on GLC')
check('CLM-0300' not in reopen('CLM-0301'), 'no indirect W/global dependency')


def composable(output, required):
    # Fixture ports bind identity, kind, base, coefficients and variance together.
    return (output == required and output[1] in {'pointed-curve', 'representation'}
            and all(output) and len(output) == 5)


curve = ('EC', 'pointed-curve', 'C', 'C', 'covariant')
check(composable(curve, curve), 'analytic intermediate')
for i, replacement in enumerate(('E01', 'representation', 'Q', 'Q', 'contravariant')):
    check(not composable(curve, curve[:i]+(replacement,)+curve[i+1:]), 'port mismatch')
unknown = ('EC', 'unknown', *curve[2:])
check(not composable(unknown, unknown), 'unknown ambient family')
check(claims[120]['domain'] == {'primeClass': 'odd'} and claims[123]['domain']['prime'] == 3,
      'flowglue specialization')
print('R05: six signatures, twelve notions, typed slots, conflicts and downstream impact')
