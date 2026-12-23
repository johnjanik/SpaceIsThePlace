"""R07: the draft registration of the nodal and the cuspidal cubic, and the three ET05 relations that need them.

Everything is exact arithmetic over ℚ, ℚ[t] or 𝔽ₚ. The last part applies the
draft to a scratch copy of the repository. Nothing here writes live data."""
from copy import deepcopy
from fractions import Fraction as Q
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
    root_of = lambda m: round(m ** (1 / n)) ** n == m
    return r > 0 and root_of(r.numerator) and root_of(r.denominator)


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
    check(stabilizer(*short(row['limit'])) == n, f"{row['equation']}: the base change has the order of the automorphism group")
    line = f"| {row['equation']} | t = s{'⁰¹²³⁴⁵⁶'[n]} | {row['limitEquation']} | μ{'₀₁₂₃₄₅₆'[n]} |"
    check(line in text, 'missing in the table: ' + line)

legendre = [poly(c) for c in draft['families']['legendre']['coefficients']]
c4, c6, disc = invariants(legendre)
check(disc == mul([16], [0, 0, 1], [1, -2, 1]) and common(c4, disc) == [1], 'every Legendre fiber is stable')
check(order(disc) == 2 and order(c4) == 0, 'the minimal regular model at t = 0 has type I₂')
for m in (2, 3):
    pulled = [Q(0)] * (order(disc) * m) + [Q(1)]
    check(order(pulled) == 2 * m and not stable(necklace(2 * m), ['node']), 'base change lengthens the necklace')
check(kind(fiber(legendre, 0)) == 'nodal' and same(fiber(legendre, 0), (-1, 0, 0)) and not same(fiber(legendre, 0), NODE),
      'the fiber at t = 0 is the twist by −1')


# --- the three relations --------------------------------------------------------
def scaled(a, b):
    return [[], [Q(0)] * 4 + [Q(a)], [Q(0)] * 6 + [Q(b)]]


SAMPLES = [(-1, 0), (0, 1), (1, 1), (-2, 3), (Q(1, 2), Q(-5, 7))]


def relation(e):
    """Raise if the witness family does not show what the relation says."""
    [etype] = e['etypes']
    ambient, witness = etype['params']['family'], draft['families'][etype['params']['witness']]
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


def rejected(name, edge, change, why):
    broken = deepcopy(next(e for e in draft['relations'] if e['id'] == edge))
    change(broken)
    try:
        relation(broken)
    except ValueError as e:
        check(why in str(e), f'{name} failed for another reason: {e}')
    else:
        raise SystemExit(f'Chart evidence: {name} passed')


for e in draft['relations']:
    relation(e)
rejected('cusp as a stable boundary point', 'nodalboundary', lambda e: e.update(a='E08'), 'the special fiber is not E08')
rejected('cusp in a stable family', 'nodalboundary', lambda e: e['etypes'][0]['params'].update(witness='tangents'), 'is not stable')
rejected('cusp limit among stable curves', 'cusplimit',
         lambda e: e['etypes'][0]['params'].update(family='stable pointed curves of genus one over ℚ'), 'E08 is not a stable curve')
rejected('reversed specialization', 'nodetocusp', lambda e: e.update(a='E08', b='E07'), 'the general fiber is not E08')
rejected('smooth family for the nodal cubic', 'nodetocusp', lambda e: e['etypes'][0]['params'].update(witness='scaling'), 'the general fiber is not E07')
rejected('nodal family for an elliptic curve', 'cusplimit', lambda e: e['etypes'][0]['params'].update(witness='tangents'), 'the general fiber is not E01')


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
    edit('entities/records.json', lambda v: v['records'].extend(d['records']))
    edit('relations/edges.json', lambda v: v['edges'].extend(d['relations']))
    edit('views/scaffold.json', lambda v: v['placed'].extend(d['placed']))
    append('claims/claims.jsonl', [{'id': f'CLM-{first + i:04}', **{k: v for k, v in c.items() if k != 'key'}} for i, c in enumerate(d['claims'])])
    append('review/crosswalk.jsonl', [
        {'key': f"{c['parent']}#{c['to'].lower()}", 'parent': c['parent'], 'spelling': 'singular varieties', 'locator': page.name,
         'maps': [{'type': 'record', 'to': c['to'], 'rel': c['rel']}], 'resolution': 'partial', 'reason': 'One curve.', 'proposer': d['proposer']}
        for c in d['crosswalk']])
    append('decisions/log.jsonl', [{**d['decision'], 'date': '2026-12-24', 'status': 'proposed', 'reviewer': None}])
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
print(f"R07 cubics: {len(draft['records'])} records, {len(draft['relations'])} relations and {len(draft['claims'])} claims drafted. {lines} lines tested. Nothing registered.")
