"""Review-only ET10 application and exact short Weierstrass pullbacks."""
from copy import deepcopy
from fractions import Fraction as Q
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError('duplicate role')
    return dict(pairs)


def load(path):
    return json.loads((ROOT / path).read_text(), object_pairs_hook=unique)


def require(condition, why):
    if not condition:
        raise ValueError(why)


# Fixed signature of this review packet. A live registry would bind variables.
signature = [
    ('universal', 'ET10.universal-family', dict(classifier='E04', problem='pointed-elliptic'),
     'U/M', 'tautological-section'),
    ('classify', 'ET10.classifying-map', dict(base='SpecQ', classifier='E04', family='E01'),
     'f', 'CLM-0077'),
    ('restrict', 'ET09.base-change', dict(legs=['f', 'U/M']), 'P/S', 'chart-lift'),
    ('identify', 'ET04.sameness-witness', dict(source='E01', target='P/S', notion='SN02'),
     'alpha', 'pointed-scaling'),
    ('square', 'ET12.cartesian', dict(map='f', projection='U/M', family='E01',
                                     pullback='P/S', comparison='alpha'),
     'square-2-cell', 'induced-by-lift')
]


def delta(a, b):
    return -16*(4*a**3 + 27*b**2)


def cubic(a, b):
    # Coefficients indexed by homogeneous exponents of X, Y, Z.
    require(delta(a, b) != 0, 'singular')
    return {(0, 2, 1): 1, (3, 0, 0): -1, (1, 0, 2): -a, (0, 0, 3): -b}


def verify(source, lift, origin, scale, extension=False):
    # Represent u = scale or scale*sqrt(2). Only even powers of u occur
    # after substituting X'=u²X, Y'=u³Y, Z'=Z into the cubic.
    require(scale != 0, 'nonunit')
    u2 = Q(scale)**2 * (2 if extension else 1)
    require(origin == [0, 1, 0], 'section')
    original, pulled = cubic(*source), cubic(*lift)
    for (i, j, k), coeff in pulled.items():
        require(j % 2 == 0 and i+j+k == 3, 'unexpected monomial')
        require(coeff*u2**(i+3*j//2) == u2**3 * original[i, j, k], 'cubic')
    require(delta(*lift) == u2**6 * delta(*source), 'discriminant')
    # The diagonal map fixes the section projectively and its inverse
    # uses 1/u, or sqrt(2)/(2*scale) for the quadratic witness.
    inverse = Q(1, scale) / (2 if extension else 1)
    require(scale * inverse * (2 if extension else 1) == 1, 'inverse')
    return inverse


def validate(packet):
    require(set(packet) == {'edge', 'scope', 'steps', 'example'} and packet['edge'] == 'classif', 'edge')
    require(packet['scope'] == dict(base='SpecQ', classifier='E04', family='E01',
                                    problem='pointed-elliptic'), 'scope')
    require(len(packet['steps']) == len(signature), 'arity')
    for step, (name, kind, roles, out, witness) in zip(packet['steps'], signature):
        require(step == dict(id=name, type=kind, roles=roles, out=out, witness=witness), name)
    ex = packet['example']
    require(set(ex) == {'source','lift','scale','origin'} and
            all(type(ex[k]) is list and len(ex[k]) == size and all(type(v) is int for v in ex[k])
                for k, size in [('source', 2), ('lift', 2), ('origin', 3)])
            and type(ex['scale']) is int, 'coordinates')
    require(ex['source'] == [-1, 0], 'pilot binding')
    inv = verify(**ex)
    verify(ex['lift'], ex['source'], ex['origin'], inv)


def reject(why, function, *args):
    try:
        function(*args)
    except ValueError as exc:
        require(str(exc) == why, 'wrong rejection '+str(exc))
        return
    raise ValueError('accepted '+why)


def extend_and_compare(a, b, scale):
    """Compare the two coefficient substitutions in Q[r]/(r²-2)."""
    def mul(x, y):
        return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])

    def power(x, n):
        product = (1, 0)
        for _ in range(n):
            product = mul(product, x)
        return product

    lifted = (a*scale**4, b*scale**6)
    first = {m: (c, 0) for m, c in cubic(*lifted).items()}
    second = {(0, 2, 1): (1, 0), (3, 0, 0): (-1, 0),
              (1, 0, 2): mul((-a, 0), power((scale, 0), 4)),
              (0, 0, 3): mul((-b, 0), power((scale, 0), 6))}
    require(first == second, 'extension square')
    require(power((0, 1), 4) == (4, 0), 'twist witness')
    return power((scale, 0), 3)


def main():
    packet = load('docs/review/classif.json')
    types = {f['id']+'.'+s for f in load('data/entities/edgetypes.json')['families']
             for s in f['subtypes']}
    require(all(row[1] in types for row in signature), 'registry')
    require({'E01', 'E04'} <= {r['id'] for r in load('data/entities/records.json')['records']}, 'bindings')
    require(any(e['id'] == 'classif' and (e['a'], e['b']) == ('E04','E01')
                for e in load('data/relations/edges.json')['edges']), 'navigation')
    claims = {c['id']: c for c in map(json.loads, (ROOT/'data/claims/claims.jsonl').read_text().splitlines())}
    c = claims['CLM-0077']
    require(c['subject'] == dict(type='edge', ref='classif') and c['predicate'] == 'classifying-point'
            and c['mathStatus'] == 'established' and c['editStatus'] in ('reviewer-ready','accepted'),
            'classifying direction')
    validate(packet)
    reject('duplicate role', unique, [('base','SpecQ'), ('base','SpecQ')])
    for i, step in enumerate(packet['steps']):
        step['roles'] = dict(reversed(list(step['roles'].items())))
        validate(packet)
        bad = deepcopy(packet)
        del bad['steps'][i]['witness']
        reject(step['id'], validate, bad)
    for i, key, value in [(1, 'base', 'E04'), (2, 'legs', ['U/M','f']),
                          (3, 'notion', 'SN12'), (4, 'comparison', 'f')]:
        bad = deepcopy(packet)
        bad['steps'][i]['roles'][key] = value
        reject(signature[i][0], validate, bad)
    for key, value, why in [('origin',[0,0,1],'section'), ('lift',[-4,0],'cubic'),
                            ('lift',[0,0],'singular'), ('scale',0,'nonunit'), ('scale',True,'coordinates')]:
        bad = deepcopy(packet)
        bad['example'][key] = value
        reject(why, validate, bad)

    E, twist, O = (-1, 0), (-4, 0), [0, 1, 0]
    verify((1, 1), (16, 64), O, 2)
    reject('cubic', verify, (1, 1), (16, 16), O, 2)
    for sign in (1, -1):
        verify(E, E, O, sign)
    # The two automorphisms act differently on the Y coordinate.
    require(extend_and_compare(*E, 1) != extend_and_compare(*E, -1), 'inertia')
    extend_and_compare(*E, 2)
    extend_and_compare(1, 1, 2)
    def j(a, b):
        return Q(-1728*64*a**3, delta(a, b))
    require(j(*E) == j(*twist) == 1728, 'coarse collision')
    inverse = verify(E, twist, O, 1, True)
    verify(twist, E, O, inverse, True)
    # Extend the rational witness to Q(sqrt(2)), then compose with sqrt(2).
    verify(E, (-16, 0), O, 2)
    verify((-16, 0), (-64, 0), O, 1, True)
    verify(E, (-64, 0), O, 2, True)
    print('R05 classif: five steps, pointed cubic pullback, inverse, quadratic extension and twist')


if __name__ == '__main__':
    main()
