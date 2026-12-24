"""R07: the draft registration of the nodal and the cuspidal cubic, and the three ET05 relations that need them.

Everything is exact arithmetic over ℚ, ℚ[t] or 𝔽ₚ. The applications go through
the checker of the R05 contract. The last part applies the draft to a scratch
copy of the repository, or compares it with the live data once E07 is
registered. Nothing here writes live data."""
from contextlib import redirect_stdout
from copy import deepcopy
from fractions import Fraction as Q
from io import StringIO
from itertools import product
import json
from math import gcd, isqrt
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from chart_packet import check, root
with redirect_stdout(StringIO()):
    import check_application_contract as contract

draft = json.loads((root / 'docs/review/r07-cubics.json').read_text(encoding='utf-8'))
page = root / draft['decision']['evidence']
text = page.read_text(encoding='utf-8')


ids = [r['id'] for r in draft['records']]
check(ids == draft['decision']['successors'] == draft['placed'] == list(draft['register']) == list(draft['equations']), 'the draft lists different IDs')
check(draft['status'] == 'proposed' and draft['reviewer'] is None, 'a draft carries no signature')
headings = {h.lower().replace(' ', '-') for h in re.findall(r'(?m)^## (.+)$', text)}
for c in draft['claims']:
    where, anchor = c['source'].split(' · ')[0].split('#')
    check(root / where == page and anchor in headings, f"{c['key']} points to no section")
    check(c['subject']['ref'] in ids + [e['id'] for e in draft['relations']], f"{c['key']} has no subject here")


# Polynomials over ℚ in one parameter, lowest degree first.
def poly(p):
    p = [Q(c) for c in p]
    while p and not p[-1]:
        p.pop()
    return p


def add(p, q, k=1):
    n = max(len(p), len(q))
    return poly([(p[i] if i < len(p) else 0) + k * (q[i] if i < len(q) else 0) for i in range(n)])


def mul(*factors):
    out = [Q(1)]
    for q in factors:
        new = [Q(0)] * (len(out) + len(q))
        for i, a in enumerate(out):
            for j, b in enumerate(q):
                new[i + j] += a * b
        out = poly(new)
    return out


def at(p, t):
    return sum((c * Q(t) ** i for i, c in enumerate(p)), Q(0))


def order(p):
    """Order of vanishing at zero. None for the zero polynomial."""
    return next((i for i, c in enumerate(p) if c), None)


def common(p, q):
    """Monic greatest common divisor."""
    while q:
        r = p
        while len(r) >= len(q):
            r = add(r, mul([Q(0)] * (len(r) - len(q)) + [r[-1] / q[-1]], q), -1)
        p, q = q, r
    return [c / p[-1] for c in p]


def invariants(curve):
    """c₄, c₆ and Δ of y² = x³ + a₂x² + a₄x + a₆. Two independent formulas for Δ must agree."""
    a2, a4, a6 = map(poly, curve)
    b2, b4, b6 = mul([4], a2), mul([2], a4), mul([4], a6)
    b8 = add(mul([4], a2, a6), mul(a4, a4), -1)
    c4 = add(mul(b2, b2), mul([24], b4), -1)
    c6 = add(add(mul([36], b2, b4), mul(b2, b2, b2), -1), mul([216], b6), -1)
    disc = add(add(add(mul([9], b2, b4, b6), mul(b2, b2, b8), -1), mul([8], b4, b4, b4), -1), mul([27], b6, b6), -1)
    check(mul([1728], disc) == add(mul(c4, c4, c4), mul(c6, c6), -1), 'the two discriminant formulas differ')
    return c4, c6, disc


def number(curve):
    return [[c] for c in curve]


def fiber(curve, t):
    return [at(poly(c), t) for c in curve]


def kind(curve):
    c4, _, disc = (at(p, 0) for p in invariants(number(curve)))
    return 'smooth' if disc else 'nodal' if c4 else 'cuspidal'


def square(x):
    return x > 0 and isqrt(x.numerator) ** 2 == x.numerator and isqrt(x.denominator) ** 2 == x.denominator


def power(m, n):
    """Is the integer m > 0 an n-th power? Bisection, no floats."""
    low, high = 1, 1 << (m.bit_length() // n + 1)
    while low < high:
        mid = (low + high) // 2
        low, high = (mid + 1, high) if mid ** n < m else (low, mid)
    return low ** n == m


def same(p, q):
    """Pointed isomorphism over ℚ: (c₄, c₆) agree up to (u⁴, u⁶) with u rational."""
    (a, b, _), (c, d, _) = (tuple(at(x, 0) for x in invariants(number(k))) for k in (p, q))
    if (not a, not b) != (not c, not d):
        return False
    if not a and not b:
        return True
    if a and b:
        r = (d / b) / (c / a)
        return r * r == c / a and square(r)
    n, r = (4, c / a) if a else (6, d / b)
    return r > 0 and power(r.numerator, n) and power(r.denominator, n)


def value(equation, **numbers):
    """The right side of a printed equation y² = …, evaluated exactly."""
    side = equation.split('=', 1)[1].replace(' ', '').translate(str.maketrans('−·', '-*'))
    side = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹]', lambda m: '**' + str('⁰¹²³⁴⁵⁶⁷⁸⁹'.index(m[0])), side)
    return eval(re.sub(r'(?<=[a-z0-9)])(?=[a-z(])', '*', side), {'__builtins__': {}}, {k: Q(v) for k, v in numbers.items()})


def prints(equation, curve, letter='t', **numbers):
    """Degree at most 3 in x and 7 in the parameter, so 4 times 8 points decide."""
    return all(value(equation, x=x, **{letter: t}, **numbers) == x ** 3 + sum(at(poly(c), t) * x ** i for i, c in zip((2, 1, 0), curve))
               for x in map(Q, range(4)) for t in map(Q, range(8)))


for r in draft['records']:
    equation, curve = r['name'].split('cubic ')[1], number(draft['equations'][r['id']])
    check(prints(equation, curve) and f"Plane cubic {equation} over ℚ marked at infinity" in draft['register'][r['id']], f"{r['id']}: the printed equation")
    check(f"{r['id']} is {equation}." in text, f"{r['id']}: the equation on the page")

NODE, CUSP = draft['equations']['E07'], draft['equations']['E08']
check(kind(NODE) == 'nodal' and kind(CUSP) == 'cuspidal', 'the two singular cubics')

# --- the two curves ---------------------------------------------------------
# Lines through the singular point parametrize the smooth points by m = y/x.
node = lambda m: (m * m - 1, m * (m * m - 1))
cusp = lambda m: (m * m, m ** 3)
for m in map(Q, range(-5, 6)):
    x, y = node(m)
    check(y * y == x ** 3 + x ** 2 and (x == y == 0) == (abs(m) == 1), 'nodal parametrization')
    x, y = cusp(m)
    check(y * y == x ** 3, 'cuspidal parametrization')


def third(curve, p, q):
    slope = (q[1] - p[1]) / (q[0] - p[0])
    x = slope ** 2 - curve[0] - p[0] - q[0]
    return x, p[1] + slope * (x - p[0])


lines = 0
for m, n in product(map(Q, (-4, -3, -2, 2, 3, 5, Q(1, 2), Q(1, 3))), repeat=2):
    p, q = node(m), node(n)
    if p[0] != q[0]:
        r = third(NODE, p, q)
        if r[0]:
            u = [(y - x) / (y + x) for x, y in (p, q, r)]
            check(u[0] * u[1] * u[2] == 1, 'smooth points of the nodal cubic form 𝔾_m')
            lines += 1
    p, q = cusp(m), cusp(n)
    if p[0] != q[0]:
        r = third(CUSP, p, q)
        if r[0]:
            check(sum(x / y for x, y in (p, q, r)) == 0, 'smooth points of the cuspidal cubic form 𝔾_a')
            lines += 1
check(lines > 50, 'too few lines tested')


def smooth_points(curve, p):
    a2, a4, a6 = curve
    f = lambda x: (x ** 3 + a2 * x * x + a4 * x + a6) % p
    affine = sum((y * y - f(x)) % p == 0 for x in range(p) for y in range(p))
    singular = sum(f(x) == 0 and (3 * x * x + 2 * a2 * x + a4) % p == 0 for x in range(p))
    return affine - singular + 1


for p in (5, 7, 11, 13):
    squares = {x * x % p for x in range(1, p)}
    for d in range(1, p):
        check(smooth_points((d, 0, 0), p) == (p - 1 if d in squares else p + 1), f'nodal cubic with d = {d} over 𝔽_{p}')
    check(smooth_points((0, 0, 0), p) == p, f'cuspidal cubic over 𝔽_{p}')

# Square classes separate the nodal cubics over ℚ, and no cuspidal one is new.
for d, e in product((1, 2, 3, -1, 4, Q(9, 4), 12), repeat=2):
    check(same((d, 0, 0), (e, 0, 0)) == square(Q(d) / Q(e)), f'nodal cubics {d} and {e}')
check(not same(NODE, CUSP) and same((0, 0, 0), CUSP), 'nodal and cuspidal cubic')
check(not same((0, -1, 0), (0, -4, 0)) and same((0, -1, 0), (0, -16, 0)), 'quartic twist of j = 1728')

# --- dimensions, each one computed ------------------------------------------
short = lambda curve: [at(invariants(number(curve))[0], 0) / -48, at(invariants(number(curve))[1], 0) / -864]
pairs = {'smooth': (Q(-1), Q(0)), 'nodal': tuple(short(NODE)), 'cuspidal': tuple(short(CUSP))}
check(pairs['nodal'] == (Q(-1, 3), Q(2, 27)), 'short equation of the nodal cubic')


def stabilizer(a, b, q=13):
    """Points of the stabilizer over 𝔽₁₃, which contains the twelfth roots of unity."""
    a, b = (int(Q(v).numerator * pow(Q(v).denominator, -1, q)) for v in (a, b))
    return sum((u ** 4 * a - a) % q == 0 and (u ** 6 * b - b) % q == 0 for u in range(1, q))


check([stabilizer(*pairs[k]) for k in pairs] == [4, 2, 12] and stabilizer(0, 1) == 6 and stabilizer(1, 1) == 2, 'stabilizers')
rows = {}
for name, (a, b) in pairs.items():
    orbit = 1 if (4 * a, 6 * b) != (0, 0) else 0           # rank of the map from the Lie algebra to the plane
    deformations, automorphisms = 2 - orbit, 1 - orbit      # its cokernel and its kernel
    rows[name] = [1, 2, orbit, automorphisms, orbit - 1, f'{deformations} − {automorphisms}']
group = {'smooth': 'μ₄', 'nodal': 'μ₂', 'cuspidal': '𝔾_m'}
coarse = {'smooth': 'j = 1728', 'nodal': 'j = ∞', 'cuspidal': 'none'}
for name, (a, b) in pairs.items():
    c4, _, disc = (at(p, 0) for p in invariants([[0], [a], [b]]))
    j = f'j = {c4 ** 3 / disc}' if disc else 'j = ∞' if c4 else 'none'
    check(j == coarse[name], f'{name} has {j}')
    curve, plane, orbit, fixing, point, virtual = rows[name]
    sign = str(point).replace('-', '−')
    line = f'{curve} | {plane} | {orbit} | {fixing}, group {group[name]} | {sign} | {coarse[name]} | {virtual} = 1 |'
    check(re.search(r'(?m)^\| ' + name + r'[^|]*\| ' + re.escape(line) + '$', text), f'dimension row {name}: {line}')


# --- stable curves ------------------------------------------------------------
def stable(components, singularities=()):
    """components: (genus of the normalization, number of node branches and marked points on it)."""
    return set(singularities) <= {'node'} and all(2 * g - 2 + n > 0 for g, n in components)


def necklace(n):
    """Fiber of type Iₙ with one marked point: n lines in a circle."""
    return [(0, 3)] + [(0, 2)] * (n - 1)


check(stable([(1, 1)]) and stable([(0, 3)], ['node']), 'smooth and nodal pointed cubics are stable')
check(not stable([(0, 2)], ['cusp']), 'a cuspidal cubic passed as stable')
check(not stable([(1, 0)]) and [stable(necklace(n), ['node']) for n in (1, 2, 3, 4)] == [True, False, False, False],
      'necklaces of lines')


def limit_power(curve):
    """Least n such that the curve over ℚ((t)) has a stable limit after t = sⁿ."""
    c4, c6, _ = invariants(curve)
    v = min(Q(order(c), k) for c, k in ((c4, 4), (c6, 6)) if c)
    return v.denominator


for row in draft['limits']:
    curve, n = [poly(c) for c in row['coefficients']], row['power']
    check(kind(fiber(curve, 0)) == 'cuspidal' and limit_power(curve) == n, f"{row['equation']} needs t = sⁿ with n = {limit_power(curve)}")
    # t = sⁿ, x = s²X and y = s³Y turn the coefficient c·tᵏ of index 2i into c·s^(nk−2i). All exponents vanish here.
    for i, c in enumerate(curve, 1):
        check(not c or (not any(c[:-1]) and n * (len(c) - 1) == 2 * i), f"{row['equation']} does not become constant")
    check([c[-1] if c else 0 for c in curve] == row['limit'] and kind(row['limit']) != 'cuspidal', f"limit of {row['equation']}")
    check(prints(row['equation'], row['coefficients']) and prints(row['limitEquation'], number(row['limit'])), f"{row['equation']}: the printed equations")
    group = stabilizer(*short(row['limit']))
    check(group % n == 0, f"{row['equation']}: the least power divides the order of the automorphism group")
    line = f"| {row['equation']} | t = s{'⁰¹²³⁴⁵⁶'[n]} | {row['limitEquation']} | μ{'₀₁₂₃₄₅₆'[group]} |"
    check(line in text, 'missing in the table: ' + line)

legendre = [poly(c) for c in draft['families']['legendre']['coefficients']]
c4, c6, disc = invariants(legendre)
check(disc == mul([16], [0, 0, 1], [1, -2, 1]) and common(c4, disc) == [1], 'every Legendre fiber is stable')
check(order(disc) == 2 and order(c4) == 0, 'the minimal regular model at t = 0 has type I₂')


def components(curve, special, m):
    """Components of the minimal regular model over ℚ and over ℂ, at t = special after t = special + sᵐ.

    The k-th blow-up at the node x₀ puts x = x₀ + sᵏX, y = sᵏY. Its fiber is Y² = q₂X² + q₁X + q₀:
    two lines for q₂X², rational when q₂ is a square, and in the last step a smooth conic."""
    a, b, c = fiber(curve, special)
    node = (9 * c - a * b) / (2 * (a * a - 3 * b))
    parameter, (a2, a4, a6) = add([special], [0] * m + [1]), curve
    pull = lambda p: poly([]) if not p else add(mul(pull(p[1:]), parameter), p[:1])
    f0 = add(add([node ** 3], mul([node ** 2], pull(a2))), add(mul([node], pull(a4)), pull(a6)))
    f1 = add(add([3 * node ** 2], mul([2 * node], pull(a2))), pull(a4))
    coefficient = lambda p, i: p[i] if i < len(p) else Q(0)
    rational, geometric, k, q2 = 1, 1, 1, 3 * node + a
    while (q := (coefficient(f1, k), coefficient(f0, 2 * k))) == (0, 0):
        rational, geometric, k = rational + (2 if square(q2) else 1), geometric + 2, k + 1
    check(q[0] ** 2 != 4 * q2 * q[1], 'the last blow-up is a smooth conic')
    return rational + 1, geometric + 1


for m in (1, 2, 3, 4):
    check(components(legendre, 1, m) == (2 * m, 2 * m), f'2m components at t = 1 for m = {m}')
    check(components(legendre, 0, m) == (m + 1, 2 * m), f'm + 1 components over ℚ and 2m over ℂ at t = 0 for m = {m}')
    check(not stable(necklace(components(legendre, 1, m)[1]), ['node']), 'a longer necklace is not stable')
check(kind(fiber(legendre, 0)) == 'nodal' and same(fiber(legendre, 0), (-1, 0, 0)) and not same(fiber(legendre, 0), NODE),
      'the fiber at t = 0 is the twist by −1')


# --- the three relations --------------------------------------------------------
def scaled(a, b):
    return [[], [Q(0)] * 4 + [Q(a)], [Q(0)] * 6 + [Q(b)]]


SAMPLES = [(-1, 0), (0, 1), (1, 1), (-2, 3), (Q(1, 2), Q(-5, 7))]


for name, f in draft['families'].items():
    curves = [(scaled(a, b), dict(a=a, b=b)) for a, b in SAMPLES] if f['general'] else [(f['coefficients'], {})]
    check(all(prints(f['equation'], c, f['parameter'], **n) for c, n in curves), f'{name}: the printed equation')


def witness_text(name):
    f = draft['families'][name]
    return f"{f['equation']} at {f['parameter']} = {f['at']}"


WITNESS = {witness_text(name): f for name, f in draft['families'].items()}
AMBIENT = {'boundary-stratum-of': 'stable pointed curves of genus one over ℚ',
           'specializes-to': 'Weierstrass curves [𝔸²/𝔾_m] over ℚ, weights 4 and 6'}


def relation(e):
    """Raise if the witness family does not show what the relation says."""
    [etype] = e['etypes']
    ambient, witness = etype['params']['family'], WITNESS.get(etype['params'].get('witness'))
    if witness is None:
        raise ValueError(f"{e['id']}: unknown witness family")
    curves = [(scaled(a, b), (0, a, b)) for a, b in SAMPLES] if witness['general'] else [([poly(c) for c in witness['coefficients']], None)]
    for curve, member in curves:
        c4, _, disc = invariants(curve)
        special = fiber(curve, witness['at'])
        samples = [t for t in map(Q, (2, 3, -2, Q(1, 2), 5)) if t != witness['at']]
        if etype['subtype'] == 'boundary-stratum-of':
            if 'stable' not in ambient or (common(c4, disc) if disc else c4) != [1]:
                raise ValueError(f"{e['id']}: a fiber of the family is not stable")
            if kind(special) != 'nodal' or not same(special, draft['equations'][e['a']]):
                raise ValueError(f"{e['id']}: the special fiber is not {e['a']}")
            if any(kind(fiber(curve, t)) != 'smooth' for t in samples if t not in (0, 1)):
                raise ValueError(f"{e['id']}: the general fiber is not smooth")
            if e['b'] != 'E04':
                raise ValueError(f"{e['id']}: smooth fibers belong to E04, not to {e['b']}")
        elif etype['subtype'] == 'specializes-to':
            if 'stable' in ambient:
                raise ValueError(f"{e['id']}: E08 is not a stable curve")
            general = member if witness['general'] == e['a'] else draft['equations'].get(e['a'])
            if general is None or any(not same(fiber(curve, t), general) for t in samples):
                raise ValueError(f"{e['id']}: the general fiber is not {e['a']}")
            if e['b'] not in draft['equations'] or not same(special, draft['equations'][e['b']]):
                raise ValueError(f"{e['id']}: the special fiber is not {e['b']}")
        else:
            raise ValueError(f"{e['id']}: no test for {etype['subtype']}")
    if ambient != AMBIENT[etype['subtype']]:
        raise ValueError(f"{e['id']}: base, marking or weights of the ambient family")
    if e['card']['dir'] != f"{e['a']} → {e['b']}" or f"| {e['a']} → {e['b']} | ET05.{etype['subtype']} in" not in text:
        raise ValueError(f"{e['id']}: the direction on the card or on the page")


def dimensions(d):
    """The curve has dimension 1. The dimension of its point in the stack belongs to another space."""
    for r in d['records']:
        if r['measurements'] != {'LN-D03': 1} or r['defaultDimLane'] != 'LN-D03':
            raise ValueError(f"{r['id']}: the dimension of another space")
    for c in d['claims']:
        if c['predicate'] == 'dimension' and (c['subject'].get('lane'), c['value']) != ('LN-D03', '1'):
            raise ValueError(f"{c['key']}: the dimension of another space")


def rejected(name, edge, change, why):
    broken = deepcopy(next(e for e in draft['relations'] if e['id'] == edge) if edge else draft)
    change(broken)
    try:
        (relation if edge else dimensions)(broken)
    except ValueError as e:
        check(why in str(e), f'{name} failed for another reason: {e}')
    else:
        raise SystemExit(f'Chart evidence: {name} passed')


for e in draft['relations']:
    relation(e)
dimensions(draft)
rejected('a missing base', 'nodalboundary', lambda e: e['etypes'][0]['params'].update(family='stable pointed curves of genus one'), 'base, marking')
rejected('a missing marking', 'nodalboundary', lambda e: e['etypes'][0]['params'].update(family='stable curves of genus one over ℚ'), 'base, marking')
rejected('another open part', 'nodalboundary', lambda e: e.update(b='B04'), 'smooth fibers belong to E04')
rejected('the dimension −1 of the point of E08', None, lambda d: d['records'][1].update(measurements={'LN-D03': -1}), 'another space')
rejected('the stack lane for E08', None, lambda d: d['records'][1].update(measurements={'LN-D05': -1}, defaultDimLane='LN-D05'), 'another space')
rejected('cusp as a stable boundary point', 'nodalboundary', lambda e: e.update(a='E08'), 'the special fiber is not E08')
rejected('cusp in a stable family', 'nodalboundary', lambda e: e['etypes'][0]['params'].update(witness=witness_text('tangents')), 'is not stable')
rejected('cusp limit among stable curves', 'cusplimit',
         lambda e: e['etypes'][0]['params'].update(family='stable pointed curves of genus one over ℚ'), 'E08 is not a stable curve')
rejected('reversed specialization', 'nodetocusp', lambda e: e.update(a='E08', b='E07'), 'the general fiber is not E08')
rejected('smooth family for the nodal cubic', 'nodetocusp', lambda e: e['etypes'][0]['params'].update(witness=witness_text('scaling')), 'the general fiber is not E07')
rejected('nodal family for an elliptic curve', 'cusplimit', lambda e: e['etypes'][0]['params'].update(witness=witness_text('tangents')), 'the general fiber is not E01')


# --- applications in the proposed R05 format --------------------------------------
number_of = {c['key']: f'CLM-{first:04}' for first, c in enumerate(draft['claims'], 1 + max(int(i[4:]) for i in contract.claims))}


def numbered(value, key):
    return [number_of.get(v, v) for v in value[key]]


contract.records.update(ids)
contract.edges.update({e['id']: e for e in draft['relations']})
contract.signatures.update(draft['signatures'])
contract.claims.update({number_of[c['key']]: {**c, 'id': number_of[c['key']], 'dependsOn': numbered(c, 'dependsOn')} for c in draft['claims']})
FIBER = {'general': 'ET09.generic-fiber-of', 'special': 'ET09.special-fiber-of'}


def application(a):
    """The rules of the contract, and two more for ET05: both comparisons start at a fiber of the one family,
    and they end at the two curves of the relation."""
    a = deepcopy(a)
    for step in a['steps']:
        step['witness'] = numbered(step, 'witness')
    contract.validate(a)
    made, [last] = {s['out']: s for s in a['steps']}, [s for s in a['steps'] if s['type'].startswith('ET05')]
    edge = contract.edges[a['edge']]
    if (last['type'], last['family']) != (f"ET05.{edge['etypes'][0]['subtype']}", edge['etypes'][0]['params']['family']):
        raise ValueError(f"{a['id']}: the last step differs from the type of the relation")
    curve = {'special': 'E08', 'general': edge['a']} if 'general' in last['roles'] else {'special': edge['a']}
    for role, end in curve.items():
        compare = made[last['roles'][role]]['roles']
        fiber = made[compare['from']]
        if fiber['type'] != FIBER[role] or fiber['roles']['pullback'][0] != last['roles']['total']:
            raise ValueError(f"{a['id']}: {role} does not start at the {role} fiber of the family")
        source = made.get(compare['to'], {'roles': {'change': [compare['to']]}})['roles']['change'][0]
        if source != end:
            raise ValueError(f"{a['id']}: {role} ends at {source}")
    witness = next(f for text_, f in WITNESS.items() if text_ == edge['etypes'][0]['params']['witness'])
    if not a['terms'][last['roles']['total']]['supplied'].startswith(witness['equation'] + ' over the '):
        raise ValueError(f"{a['id']}: another family")


def refused(name, app, change, why):
    broken = deepcopy(next(a for a in draft['applications'] if a['id'] == app))
    change(broken, {s['id']: s for s in broken['steps']})
    try:
        application(broken)
    except ValueError as e:
        check(why in str(e), f'{name} failed for another reason: {e}')
    else:
        raise SystemExit(f'Chart evidence: {name} passed')


check([a['edge'] for a in draft['applications']] == [e['id'] for e in draft['relations']], 'one application for each relation')
used = {contract.key(s) for a in draft['applications'] for s in a['steps']}
check(used == set(draft['signatures']) and used <= set(contract.signatures), 'unused or missing signature')
for a in draft['applications']:
    application(a)
refused('an ET05 step without its family', 'cusplimit/scaling', lambda a, s: s['specialize'].pop('family'), 'names no family')
refused('another ambient family', 'cusplimit/scaling', lambda a, s: s['specialize'].update(family='stable curves'), 'differs from the type')
refused('exchanged fibers', 'cusplimit/scaling', lambda a, s: s['specialize']['roles'].update(general='ρ', special='γ'), 'base ℚ')
refused('the special fiber twice', 'nodetocusp/tangents', lambda a, s: (s['generic'].update(type='ET09.special-fiber-of'), a['terms']['W_η'].update(base='ℚ')), 'mixes bases')
refused('a second family', 'cusplimit/scaling', lambda a, s: (a['terms'].update(V=dict(a['terms']['W'])), s['special']['roles'].update(pullback=['V', 'o'])),
        'does not start at the special fiber')
refused('another equation', 'cusplimit/scaling', lambda a, s: a['terms']['W'].update(supplied='y² = x³ + s over the s-line'), 'another family')
refused('the cusp on the stable boundary', 'nodalboundary/legendre', lambda a, s: s['identify']['roles'].update(to='E08'), "['E07'] is never used")
refused('the starting curve as its own limit', 'cusplimit/scaling', lambda a, s: s['identify']['roles'].update(to='E01'), "['E08'] is never used")
refused('a claim about the other relation', 'cusplimit/scaling', lambda a, s: s['special'].update(witness=['node-to-cusp']), 'about nodetocusp')


# --- applied to a scratch copy ----------------------------------------------------
def apply(folder, change=lambda d: None):
    d = deepcopy(draft)
    change(d)
    data = folder / 'data'

    def edit(name, f):
        path = data / name
        value = json.loads(path.read_text(encoding='utf-8'))
        f(value)
        path.write_text(json.dumps(value, ensure_ascii=False, indent=1), encoding='utf-8')

    def append(name, new):
        with open(data / name, 'a', encoding='utf-8') as out:
            out.writelines(json.dumps(v, ensure_ascii=False) + '\n' for v in new)

    live = [json.loads(line) for line in (data / 'claims/claims.jsonl').read_text(encoding='utf-8').splitlines()]
    first = 1 + max(int(c['id'][4:]) for c in live)
    number_of = {c['key']: f'CLM-{first + i:04}' for i, c in enumerate(d['claims'])}
    events = (data / 'decisions/log.jsonl').read_text(encoding='utf-8').splitlines()
    edit('entities/records.json', lambda v: v['records'].extend(d['records']))
    edit('relations/edges.json', lambda v: (v['edges'].extend(d['relations']), v.update(schemaVersion='0.1.2')))
    edit('views/scaffold.json', lambda v: v['placed'].extend(d['placed']))
    append('claims/claims.jsonl', [{'id': number_of[c['key']], **{k: v for k, v in c.items() if k != 'key'},
                                    'dependsOn': [number_of.get(k, k) for k in c['dependsOn']]} for c in d['claims']])
    path = data / 'review/crosswalk.jsonl'
    rows = [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines()]
    [row] = [r for r in rows if r['key'] == d['crosswalk']['key']]
    row.update(maps=row['maps'] + d['crosswalk']['add'], reason=d['crosswalk']['reason'], proposer=d['proposer'])
    path.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    append('decisions/log.jsonl', [{**d['decision'], 'event': f'DEC-{len(events):04}', 'date': '2026-12-24', 'status': 'proposed', 'reviewer': None}])
    path = folder / 'docs/DIMENSIONS.md'
    lines = path.read_text(encoding='utf-8').splitlines(keepends=True)
    last = max(i for i, line in enumerate(lines) if re.match(r'\| E\d\d \|', line))
    lines[last + 1:last + 1] = [line + '\n' for line in d['register'].values()]
    path.write_text(''.join(lines), encoding='utf-8')
    path = folder / 'docs/COVERAGE_MATRIX.md'
    matrix = path.read_text(encoding='utf-8')
    cells = {}
    for name, line in d['register'].items():
        _, rows, codes = [f.strip() for f in line.strip('|').split('|')][:3]
        for row in rows.split():
            cells.setdefault(row, []).append(f'[{name}](DIMENSIONS.md) {codes} · ')
    for row, new in cells.items():
        matrix, n = re.subn(rf'(?m)^(\| {row} \|.*\| 🔍 )', lambda m: m.group(1) + ''.join(new), matrix)
        check(n == 1, f'matrix row {row}')
    path.write_text(matrix, encoding='utf-8')


def run(folder, script):
    r = subprocess.run([sys.executable, str(folder / 'scripts' / script)], capture_output=True, text=True)
    return '' if r.returncode == 0 else r.stdout + r.stderr or script


def scratch(change=lambda d: None, scripts=('check_data.py',)):
    folder = Path(tempfile.mkdtemp())
    try:
        for name in ('data', 'docs', 'scripts'):
            shutil.copytree(root / name, folder / name, ignore=shutil.ignore_patterns('__pycache__'))
        apply(folder, change)
        for script in ('build_review_view.py', 'build_evidence_view.py', 'build_bundle.py'):
            said = run(folder, script)
            if said:
                return said
        return ''.join(run(folder, s) for s in scripts)
    finally:
        shutil.rmtree(folder)


def live(name):
    return json.loads((root / 'data' / name).read_text(encoding='utf-8'))


registered = {r['id']: r for r in live('entities/records.json')['records'] if r['id'] in ids}
if registered:
    check(registered == {r['id']: r for r in draft['records']}, 'the live records differ from the draft')
    published = {e['id']: e for e in live('relations/edges.json')['edges'] if e['id'] in {x['id'] for x in draft['relations']}}
    check(all((e['a'], e['b']) == (published[e['id']]['a'], published[e['id']]['b']) for e in draft['relations'] if e['id'] in published), 'a live relation differs from the draft')
else:
    said = scratch(scripts=('check_data.py', 'check_coverage.py'))
    check(not said, 'the draft does not validate: ' + said[-600:])
    for name, change, expected in [
        ('ET05 without its ambient family', lambda d: d['relations'][0]['etypes'][0]['params'].pop('family'), 'nodalboundary'),
        ('relations before registration', lambda d: (d['records'].clear(), d['placed'].clear()), 'E07'),
        ('a subtype outside the registry', lambda d: d['relations'][1]['etypes'][0].update(subtype='collapses-to'), 'cusplimit'),
        ('a claim about a missing relation', lambda d: d['relations'].pop(2), 'nodetocusp'),
    ]:
        said = scratch(change)
        check(expected in said, f'{name} was accepted')
print(f"R07 cubics: {len(draft['records'])} records, {len(draft['relations'])} relations and {len(draft['claims'])} claims drafted. {len(draft['applications'])} applications. {lines} lines tested. {'Registered' if registered else 'Nothing registered'}.")
