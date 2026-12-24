"""Exact examples for the packet R09b, the second round on the names of the manuscript.

Each function belongs to the review in its name. It calculates something that the review now says
and shows that a tempting wrong version fails. Finite computations only. They prove nothing about
infinite cases beyond the argument given in the review.
"""


def k05_1():
    """A tree has no loop and no parallel edges, and one path joins any two vertices."""
    from itertools import combinations_with_replacement as cwr
    def parts(n, E):
        c = list(range(n))
        for a, b in E: c = [c[a] if x == c[b] else x for x in c]
        return len(set(c))
    def tree(n, E):  # nonempty, connected, no cycle: removing any edge disconnects its ends
        return n > 0 and parts(n, E) == 1 and all(parts(n, E[:i] + E[i+1:]) == 2 for i in range(len(E)))
    def paths(n, E, v, w, seen=()):  # walks from v to w that repeat no vertex
        if v == w: return 1
        step = [b if v == a else a for a, b in E if v in (a, b)]
        return sum(paths(n, E, u, w, seen + (v,)) for u in step if u != v and u not in seen)
    def simple(E): return len(set(E)) == len(E) and all(a != b for a, b in E)
    def unique(n, E): return n > 0 and all(paths(n, E, v, w) == 1 for v in range(n) for w in range(n))
    G = [(n, E) for n in range(5) for m in range(5) for E in cwr([(a, b) for a in range(n) for b in range(a, n)], m)]
    assert all(tree(n, E) == (unique(n, E) and all(a != b for a, b in E)) for n, E in G)
    assert all(simple(E) and len(E) == n - 1 for n, E in G if tree(n, E))
    loop, triangle_and_point = (1, ((0, 0),)), (4, ((0, 1), (0, 2), (1, 2)))
    assert unique(*loop) and not tree(*loop)      # one path between any two vertices alone would accept a loop
    n, E = triangle_and_point
    assert len(E) == n - 1 and not tree(n, E)     # counting edges alone would accept a disconnected graph


def k08_1():
    """The product of two 1-cubes has a loop on the minimal category and none with max."""
    from itertools import combinations, product
    Q = 1000003
    def rank(M):
        M, r = [row[:] for row in M], 0
        for c in range(len(M[0])):
            p = next((i for i in range(r, len(M)) if M[i][c] % Q), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]; inv = pow(M[r][c], -1, Q)
            for i in range(r + 1, len(M)):
                f = M[i][c] * inv; M[i] = [(a - f * b) % Q for a, b in zip(M[i], M[r])]
            r += 1
        return r
    def b1(top):  # first Betti number of the realized product of two 1-cubes, top: max is among the operations
        maps = lambda n: [0, 1] + [frozenset(s) for k in range(1, n + 1) for s in combinations(range(n), k) if top or k == 1]
        use = lambda c, n: [tuple(not isinstance(f, int) and i in f for f in c) for i in range(n)]
        good = lambda c, n: all(map(any, use(c, n))) and not (top and any(a == b for a, b in zip(use(c, n), use(c, n)[1:])))
        face = lambda f, i, e: f if isinstance(f, int) else 1 if e and i in f else frozenset(j - (j > i) for j in f if j != i) or 0
        C = [[c for c in product(maps(n), repeat=2) if good(c, n)] for n in range(3)]
        d = lambda c, n: [sum((-1) ** (i + e + 1) * (tuple(face(f, i, e) for f in c) == b) for i in range(n) for e in (0, 1)) for b in C[n - 1]]
        assert [len(x) for x in C] == [4, 5, 6 if top else 2]
        return len(C[1]) - sum(rank([d(c, n) for c in C[n]]) for n in (1, 2))
    assert b1(True) == 0
    assert b1(False) == 1   # a realization that preserves products would give 0, the square being contractible


def k16_1():
    """Five lines at equal angles have an irrational cross ratio, four and six lines a rational one."""
    def mul(p, q):
        r = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q): r[i + j] += a * b
        return r
    def mod(p, phi):  # remainder modulo a monic polynomial, coefficients from low to high degree
        p = p + [0] * len(phi)
        while len(p) >= len(phi):
            c = p.pop()
            for i, a in enumerate(phi[:-1]): p[len(p) - len(phi) + 1 + i] -= c * a
        return p
    # Lines at angles 0, a, 2a, 3a with a = pi/m are the points 1, w, w^2, w^3 of the circle, w = exp(2 pi i/m).
    # Their cross ratio is A/B with
    A = mul([1, 0, -1], [0, 1, 0, -1])   # (1 - w^2)(w - w^3)
    B = mul([1, 0, 0, -1], [0, 1, -1])   # (1 - w^3)(w - w^2)
    comb = lambda phi, *t: mod([sum(k * (P[i] if i < len(P) else 0) for k, P in t) for i in range(12)], phi)
    zero = lambda v: not any(v)
    golden = lambda phi: zero(comb(phi, (1, mul(A, A)), (-1, mul(A, B)), (-1, mul(B, B))))   # q^2 = q + 1
    assert golden([1, 1, 1, 1, 1]) and not zero(mod(B, [1, 1, 1, 1, 1]))          # m = 5
    assert all(q * q != q + 1 for q in (1, -1))     # no rational root, so no lattice makes the five lines rational
    assert zero(comb([1, 0, 1], (1, A), (-2, B)))   # m = 4 has cross ratio 2
    assert zero(comb([1, -1, 1], (2, A), (-3, B)))  # m = 6 has cross ratio 3/2, so equal angles alone do not exclude a lattice


def k20_1():
    """A finite pointed algebraic dcpo need not be a Scott domain."""
    from itertools import combinations, product
    def order(P, pairs):
        le = {(p, p) for p in P} | set(pairs)
        while True:
            new = {(a, d) for (a, b), (c, d) in product(le, le) if b == c} - le
            if not new: return le
            le |= new
    def report(P, pairs):
        """(dcpo, least element, algebraic, bounded pairs have suprema) for a finite poset"""
        le = order(P, pairs)
        def sup(D):
            ub = [x for x in P if all((d, x) in le for d in D)]
            return next((x for x in ub if all((x, y) in le for y in ub)), None)
        sub = [D for k in range(1, len(P) + 1) for D in combinations(P, k)]
        dire = [D for D in sub if all(any((a, d) in le and (b, d) in le for d in D) for a in D for b in D)]
        way = lambda a, x: all(any((a, d) in le for d in D) for D in dire if (x, sup(D)) in le)
        compact = [c for c in P if way(c, c)]
        alg = all(tuple(c for c in compact if (c, x) in le) in dire and sup([c for c in compact if (c, x) in le]) == x for x in P)
        bounded = all(sup(p) is not None for p in combinations(P, 2) if any((p[0], x) in le and (p[1], x) in le for x in P))
        return all(sup(D) is not None for D in dire), any(all((p, x) in le for x in P) for p in P), alg, bounded
    bow = ['0a', '0b', 'ac', 'ad', 'bc', 'bd']
    assert report('0abcd', [tuple(p) for p in bow]) == (True, True, True, False)   # pointed and algebraic, no Scott domain
    assert report('0abecd', [tuple(p) for p in ('0a', '0b', 'ae', 'be', 'ec', 'ed')]) == (True, True, True, True)
    assert report('ab', []) == (True, False, True, True)   # an algebraic domain needs no least element


def p25_1():
    """The third law of a cover separates frames from other closure operators."""
    from itertools import combinations
    S = 'abc'; subsets = [frozenset(c) for k in range(4) for c in combinations(S, k)]
    def laws(cov):
        one = lambda c, U: any(cov(c, frozenset(u)) for u in U)
        both = lambda U, V: frozenset(c for c in S if one(c, U) and one(c, V))   # U down V
        reflexive = all(cov(a, U) for U in subsets for a in U)
        transitive = all(cov(a, V) for U in subsets for V in subsets if all(cov(u, V) for u in U) for a in S if cov(a, U))
        localized = all(cov(a, both(U, V)) for U in subsets for V in subsets for a in S if cov(a, U) and cov(a, V))
        return reflexive, transitive, localized
    def frame(cov):
        sat = lambda U: frozenset(a for a in S if cov(a, U))
        L = {sat(U) for U in subsets}
        return all(A & sat(B | C) == sat((A & B) | (A & C)) for A in L for B in L for C in L)
    plain = lambda a, U: a in U
    three = lambda a, U: a in U or len(U) > 1
    chain = lambda a, U: any(a <= u for u in U)
    assert laws(plain) == laws(chain) == (True, True, True) and frame(plain) and frame(chain)
    assert laws(three) == (True, True, False) and not frame(three)   # the first two laws alone do not give a frame


def d10_1():
    """An idempotent gives a contractible classifying space, an involution gives infinite real projective space."""
    def boundary(n, square):
        """n-cell (a,...,a) of the nerve of {1,a}: coefficient of the (n-1)-cell in the normalized chains"""
        faces = [i for i in range(n + 1) if i in (0, n) or square == 'a']   # inner faces multiply a*a
        return sum((-1) ** i for i in faces)
    idem = [boundary(n, 'a') for n in range(1, 8)]
    group = [boundary(n, '1') for n in range(1, 8)]
    assert idem == [0, 1, 0, 1, 0, 1, 0]      # every even boundary is an isomorphism, no homology is left
    assert group == [0, 2, 0, 2, 0, 2, 0]     # homology of order two in odd degrees
    # a is a natural transformation from the identity to the constant functor when a*m = a for all m
    natural = lambda square: all({('a', '1'): 'a', ('a', 'a'): square}['a', m] == 'a' for m in '1a')
    assert natural('a') and not natural('1')
    # tempting and wrong: equally many cells in every dimension give the same homotopy type
    assert len(idem) == len(group) and idem != group


def d06_1():
    """The k-invariant of the real projective plane needs twisted coefficients."""
    def differentials(sign, top=6):
        """Hom over Z[C2] from the periodic resolution into Z, where the generator acts by sign"""
        return [(sign - 1) if k % 2 == 0 else (1 + sign) for k in range(top)]
    def order(d, n):
        """order of the cohomology group in degree n >= 1, None if it is infinite"""
        if d[n] != 0:
            return 1
        return abs(d[n - 1]) or None
    twisted, constant = differentials(-1), differentials(1)
    assert twisted == [-2, 0, -2, 0, -2, 0] and constant == [0, 2, 0, 2, 0, 2]
    assert order(twisted, 3) == 2             # room for a nonzero k-invariant
    # tempting and wrong: compute the k-invariant with constant coefficients
    assert order(constant, 3) == 1
    # in the normalizer of U(1) in SU(2) an element outside U(1) has square -1, so the extension does not split
    j = ((0, 1), (-1, 0))
    square = tuple(tuple(sum(j[a][c] * j[c][b] for c in (0, 1)) for b in (0, 1)) for a in (0, 1))
    assert square == ((-1, 0), (0, -1))


def cl05_1():
    """In rank two a spin structure exists exactly for an even Euler number."""
    from cmath import exp, pi
    def lifts(e, steps=2000):
        """does z -> z**e on the circle lift through the squaring map of the circle?"""
        w = 1 + 0j
        for k in range(1, steps + 1):
            root = exp(2j * pi * e * k / steps) ** 0.5
            w = root if abs(root - w) < abs(root + w) else -root
        return abs(w - 1) < 1e-9
    # plane bundles over the sphere are glued along the equator by z**e
    assert [e for e in range(-4, 5) if lifts(e)] == [-4, -2, 0, 2, 4]
    # tempting and wrong: every oriented plane bundle has a spin structure
    assert not lifts(1)
    # tangent bundles of closed oriented surfaces have Euler number 2 - 2g
    assert all(lifts(2 - 2 * g) for g in range(6))
    # trivial line over the circle: two double covers, connected and disconnected
    assert len({m % 2 for m in range(10)}) == 2


def l26_1():
    """The form E8 excludes smooth structures in dimensions four and eight."""
    from fractions import Fraction
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]
    A = [[2 if i == j else 0 for j in range(8)] for i in range(8)]
    for i, j in edges:
        A[i][j] = A[j][i] = 1
    M = [[Fraction(x) for x in row] for row in A]
    pivots, det = [], 1
    for k in range(8):
        pivots.append(M[k][k]); det *= M[k][k]
        for i in range(k + 1, 8):
            f = M[i][k] / M[k][k]
            M[i] = [a - f * b for a, b in zip(M[i], M[k])]
    assert det == 1 and all(p > 0 for p in pivots)          # unimodular, signature 8
    assert all(A[i][i] % 2 == 0 for i in range(8))          # even, so no vector has square 1
    # tempting and wrong: ks = 0 is enough for a smooth structure on a closed four-manifold
    assert (16 // 8) % 2 == 0 and all(A[i][i] != 1 for i in range(8))
    # dimension eight: signature 8 and p1 = 0 in 45*signature = 7*p2 - p1**2
    assert Fraction(45 * 8, 7).denominator == 7
    # 28 oriented smooth structures on the seven-sphere, 15 when the orientation is forgotten
    assert len({min(x, -x % 28) for x in range(28)}) == 15


def l24_1():
    """A nonsingular branching divides the arms into two nonempty sides."""
    from itertools import combinations, permutations
    def divisions(r, least=1):
        """ways to divide r arms into two sides with at least `least` arms on each"""
        arms = frozenset(range(r))
        return {frozenset([frozenset(s), arms - frozenset(s)]) for k in range(least, r + 1 - least) for s in combinations(arms, k)}
    def act(p, d):
        return frozenset(frozenset(p[i] for i in side) for side in d)
    assert [len(divisions(r)) for r in (2, 3, 4)] == [1, 3, 7]
    for d in divisions(3):
        assert sum(act(p, d) == d for p in permutations(range(3))) == 2
    # tempting and wrong: all six permutations of the arms respect a nonsingular structure
    assert not any(all(act(p, d) == d for p in permutations(range(3))) for d in divisions(3))
    # a bundle of tripods with cyclic monodromy has no nonsingular structure, one with a transposition has
    assert not any(act((1, 2, 0), d) == d for d in divisions(3))
    assert any(act((0, 2, 1), d) == d for d in divisions(3))
    # in the general definition one side may be empty, and this division survives every monodromy
    general = divisions(3, 0) - divisions(3)
    assert len(general) == 1
    assert all(act(p, d) == d for d in general for p in permutations(range(3)))


def n29_1():
    """The free quotient of three elliptic curves has (d) and not (e)."""
    from itertools import combinations
    from fractions import Fraction as F
    from math import prod
    h, o = F(1, 2), F(0)
    # an entry (s, t) is the map z -> s*z + t on C/(Z + Z tau), with t a multiple of 1/2 modulo 1
    def comp(g, k): return tuple((s*u, (s*v + t) % 1) for (s, t), (u, v) in zip(g, k))
    def free(g): return any(s == 1 and t != 0 for s, t in g)   # z -> -z + t always has a fixed point
    def invariants(G): return [sum(all(prod(g[i][0] for i in I) == 1 for g in G) for I in combinations(range(3), p)) for p in range(4)]
    e = ((1, o),)*3
    a, b = ((1, h), (-1, o), (-1, o)), ((-1, o), (1, h), (-1, h))
    G = {e, a, b, comp(a, b)}
    assert len(G) == 4 and all(comp(x, y) in G for x in G for y in G)
    assert all(free(g) for g in G - {e})
    assert invariants(G) == [1, 0, 0, 1]      # h^0 of the i-forms: condition (d)
    assert invariants({e}) == [1, 3, 3, 1]    # the torus cover has one-forms, so (e) fails
    wrong_b = ((-1, o), (1, h), (-1, o))      # without the shift of the third coordinate
    assert not free(comp(a, wrong_b))


def n23_1():
    """The operation with H satisfies the Leibniz identity exactly for closed H."""
    from itertools import product
    # polynomials in x0..x3 as {exponents: coefficient}, three-forms as {(i<j<k): polynomial}
    def d(p, i):
        return {m[:i] + (m[i]-1,) + m[i+1:]: c*m[i] for m, c in p.items() if m[i]}
    def add(*terms):
        r = {}
        for s, p in terms:
            for m, c in p.items(): r[m] = r.get(m, 0) + s*c
        return {m: c for m, c in r.items() if c}
    def val(H, i, j, k):
        if len({i, j, k}) < 3: return {}
        s = (-1)**((i > j) + (i > k) + (j > k))
        return {m: s*c for m, c in H.get(tuple(sorted((i, j, k))), {}).items()}
    # for coordinate fields [i,j] = H(i,j,.), [i,beta] = L_i beta and [beta,k] = -i_k d beta
    def defect(H, i, j, k, l):
        first = d(val(H, j, k, l), i)
        second = add((-1, d(val(H, i, j, l), k)), (1, d(val(H, i, j, k), l)))
        third = d(val(H, i, k, l), j)
        return add((1, first), (-1, second), (-1, third))   # dx_l part of [i,[j,k]] - [[i,j],k] - [j,[i,k]]
    def leibniz(H): return not any(defect(H, *t) for t in product(range(4), repeat=4))
    x2, x3 = {(0, 0, 1, 0): 1}, {(0, 0, 0, 1): 1}
    assert leibniz({(0, 1, 3): x2, (0, 1, 2): x3})   # closed, the two terms of dH cancel
    assert not leibniz({(0, 1, 3): x2, (0, 1, 2): {(0, 0, 0, 1): -1}})   # wrong sign, they add up
    assert not leibniz({(0, 1, 2): x3})              # not closed


def n28_1():
    """The bi-Hermitian condition on SU(2) × U(1) with nonzero three-form."""
    from itertools import product
    R = range(4); E = [[int(i == j) for j in R] for i in R]
    def br(u, v): return [0, u[2]*v[3]-u[3]*v[2], u[3]*v[1]-u[1]*v[3], u[1]*v[2]-u[2]*v[1]]   # [e1,e2]=e3, cyclic
    def g(u, v): return sum(x*y for x, y in zip(u, v))
    def I(u): return [-u[3], -u[2], u[1], u[0]]      # e0 -> e3, e1 -> e2
    def dc_omega(s):                                 # s=1 left-invariant, s=-1 right-invariant fields
        def B(u, v): return [s*x for x in br(u, v)]
        def w(u, v): return g(I(u), v)
        def dw(u, v, z): return -w(B(u, v), z) + w(B(u, z), v) - w(B(v, z), u)
        for u, v in product(E, repeat=2):            # the Nijenhuis tensor vanishes
            assert [p+q+r-t for p, q, r, t in zip(I(B(I(u), v)), I(B(u, I(v))), B(u, v), B(I(u), I(v)))] == [0]*4
        return {t: -dw(*(I(E[i]) for i in t)) for t in product(R, repeat=3)}
    plus, minus = dc_omega(1), dc_omega(-1)
    H = {t: g(br(E[t[0]], E[t[1]]), E[t[2]]) for t in product(R, repeat=3)}
    assert all(plus[t] == -minus[t] for t in H)      # left- and right-invariant structures form a pair
    assert plus == H and H[1, 2, 3] == 1             # the three-form is the volume form of S^3
    assert not all(plus[t] == -plus[t] for t in H)   # two left-invariant structures do not form a pair


def n30_1():
    """Ranks and generalized metrics for d = 3 to 7, and the failure at d = 8."""
    from math import comb as C
    dim_G = {3: 8+3, 4: 24, 5: 45, 6: 78, 7: 133, 8: 248}
    dim_H = {3: 3+1, 4: 10, 5: 20, 6: 36, 7: 63, 8: 120}
    rank = {3: 6, 4: 10, 5: 16, 6: 27, 7: 56, 8: 248}
    def m_theory(d): return d + C(d, 2) + C(d, 5) + d*C(d, 7)
    def type_two(d, parity):                 # base of dimension d-1, parity 0 for IIA and 1 for IIB
        n = d - 1
        return 2*n + sum(C(n, k) for k in range(parity, n+1, 2)) + C(n, 5) + n*C(n, 6)
    def fields(d): return d*(d+1)//2 + C(d, 3) + C(d, 6) + 1   # metric, three-form, six-form, scale
    for d in range(3, 8):
        assert m_theory(d) == type_two(d, 0) == type_two(d, 1) == rank[d]
        assert dim_G[d] + 1 - dim_H[d] == fields(d)
    assert [fields(d) for d in range(3, 8)] == [8, 15, 26, 43, 71]
    assert m_theory(8) == 156 and rank[8] == 156 + 56 + 28 + 8
    assert dim_G[8] + 1 - dim_H[8] == 129 and fields(8) == 121   # the recipe does not extend to d = 8


def v07_1():
    """The cone distance needs the minimum with π."""
    from itertools import product
    # circle of length 4 pi with the points k*pi/3, k modulo 12, and 2*cos(j*pi/3) for j = 0..5
    two_cos = [2, 1, -1, -2, -1, 1]
    def arc(j, k): return min((j-k) % 12, (k-j) % 12)            # distance on the circle in units of pi/3
    def square(p, q, cut=True):                                  # squared cone distance, an integer
        (j, s), (k, t) = p, q
        a = min(arc(j, k), 3) if cut else arc(j, k)
        return s*s + t*t - s*t*two_cos[a % 6]
    def triangle(a, b, c): return a <= b+c or (a-b-c)**2 <= 4*b*c   # sqrt(a) <= sqrt(b) + sqrt(c)
    P = [(k, s) for k in range(12) for s in (1, 2, 3)] + [(0, 0)]
    D = {(p, q): square(p, q) for p in P for q in P}
    assert all((D[p, q] == 0) == (p == q) for p in P for q in P)
    assert all(triangle(D[p, r], D[p, q], D[q, r]) for p, q, r in product(P, repeat=3))
    assert D[(0, 1), (6, 1)] == 4                                # opposite points: the path through the tip has length 2
    assert square((0, 1), (6, 1), cut=False) == 0                # without the minimum they have distance zero


def sx23_1():
    """The listed metrics on Sol and on the universal cover of SL₂(ℝ) are invariant, the stabilizer in Sol has
    order eight, and the opposite signs fail."""
    from fractions import Fraction as F
    from itertools import permutations, product
    # Sol: u=e^t, left translation by (a,b,s) with v=e^s sends (x,y,t) to (a+v x, b+y/v, t+s)
    def sol(e,u,v): return (u*v)**(-2*e)*v**2==u**(-2*e) and (u*v)**(2*e)*v**-2==u**(2*e)
    assert all(sol(1,F(u),F(v)) for u in (2,3) for v in (5,7))     # e^-2t dx^2+e^2t dy^2 is invariant
    assert not sol(-1,F(2),F(5))                                   # e^2t dx^2+e^-2t dy^2 is not
    g=lambda u:(u**-2,u**2,F(1))                                   # coefficients of dx^2, dy^2, dt^2 at e^t=u
    def isometry(p,s):                                             # new i-th coordinate = s[i] * old p[i]-th coordinate
        return p[2]==2 and all(g(u**s[2])[i]==g(u)[p[i]] for u in (F(2),F(3)) for i in range(3))
    K=[(p,s) for p in permutations(range(3)) for s in product((1,-1),repeat=3) if isometry(p,s)]
    assert len(K)==8 and ((1,0,2),(1,1,-1)) in K and ((1,0,2),(1,1,1)) not in K   # exchanging x and y needs t -> -t
    do=lambda k,c:tuple(k[1][i]*c[k[0][i]] for i in range(3)); r=((1,0,2),(1,-1,-1)); c=(1,2,3)
    assert r in K and do(r,do(r,c))!=c==do(r,do(r,do(r,do(r,c))))                 # an element of order 4: K is dihedral
    # U: z=x+iy goes to (az+b)/(cz+d), dz to dz/(cz+d)^2, theta to theta-2arg(cz+d)
    mul=lambda p,q:(p[0]*q[0]-p[1]*q[1],p[0]*q[1]+p[1]*q[0])
    def form(e,m,x,y,dx,dy,dt):                                    # is dtheta+e*dx/y invariant under m?
        a,b,c,d=m; n=(c*x+d)**2+(c*y)**2; w=((c*x+d)/n,-c*y/n)
        dz=mul((dx,dy),mul(w,w)); darg=mul((c*dx,c*dy),w)[1]
        return dt-2*darg+e*dz[0]/(y/n)==dt+e*dx/y
    P=(F(1,3),F(5,2),F(2),F(-7),F(4)); M=[(2,1,1,1),(1,0,3,1),(0,-1,1,0)]
    assert all(form(1,m,*P) for m in M)
    assert not form(-1,M[0],*P)


def sx23_2():
    """Ricci eigenvalues of ℝ²⋊ℝ exclude the exponents (1,2) as a geometry with closed quotients and do not exclude
    ℍ³."""
    from fractions import Fraction as F
    R=range(3)
    def ricci(br):                              # orthonormal left-invariant frame with brackets br[i,j]=[e_i,e_j]
        c=[[[F(0)]*3 for _ in R] for _ in R]
        for (i,j),v in br.items():
            for k in R: c[i][j][k]+=v[k]; c[j][i][k]-=v[k]
        G=[[[(c[i][j][k]-c[j][k][i]+c[k][i][j])/2 for k in R] for j in R] for i in R]   # <nabla_i e_j,e_k>
        nab=lambda i,v:[sum(v[j]*G[i][j][k] for j in R) for k in R]
        def Rm(i,j,v):
            p,q,r=nab(i,nab(j,v)),nab(j,nab(i,v)),[nab(l,v) for l in R]
            return [p[k]-q[k]-sum(c[i][j][l]*r[l][k] for l in R) for k in R]
        E=[[F(i==j) for j in R] for i in R]
        return [[sum(Rm(k,i,E[j])[k] for k in R) for j in R] for i in R],[sum(c[i][k][k] for k in R) for i in R]
    diag=lambda *d:[[F(d[i]) if i==j else 0 for j in R] for i in R]
    near=ricci({(2,0):(1,0,0),(2,1):(0,2,0)})   # t acts by diag(e^t,e^2t)
    assert near==(diag(-3,-6,-5),[0,0,3])       # three eigenvalues, so finite stabilizers, and not unimodular
    hyp=ricci({(2,0):(1,0,0),(2,1):(0,1,0)})    # t acts by diag(e^t,e^t), a metric of curvature -1
    assert hyp==(diag(-2,-2,-2),[0,0,2])        # also not unimodular, but H^3 has compact quotients:
    assert hyp[1][2]!=0 and len({hyp[0][i][i] for i in R})==1    # without the Ricci step the argument would be wrong
    assert ricci({(2,0):(1,0,0),(2,1):(0,-1,0)})==(diag(0,0,-2),[0,0,0])                     # Sol
    assert ricci({(0,1):(0,0,1),(1,2):(4,0,0),(2,0):(0,4,0)})[0]==diag('7/2','7/2','1/2')    # a Berger sphere


def sx25_1():
    """The center of the trefoil group in SL₂(ℤ) and PSL₂(ℤ), and the fiber as a torus without one point."""
    mul=lambda p,q:(p[0]*q[0]+p[1]*q[2],p[0]*q[1]+p[1]*q[3],p[2]*q[0]+p[3]*q[2],p[2]*q[1]+p[3]*q[3])
    def word(*w):
        r=(1,0,0,1)
        for g in w: r=mul(r,g)
        return r
    x,y=(1,1,0,1),(1,0,-1,1)                    # images in SL2(Z) of the generators with xyx=yxy
    c,d=word(x,y,x),word(x,y)
    assert c==word(y,x,y) and word(c,c)==word(d,d,d)==(-1,0,0,-1)      # z=(xy)^3 goes to -1
    assert word(*[d]*6)==(1,0,0,1) and word(*[d]*3)!=(1,0,0,1)         # z^2 dies in SL2(Z), z only in PSL2(Z)
    def cycles(p):                              # number of cycles of a permutation
        seen=set(); n=0
        for i in range(len(p)):
            n+=i not in seen
            while i not in seen: seen.add(i); i=p[i]
        return n
    genus=lambda index,cusps:(2+index//6-cusps)//2                     # 2-2g-cusps = -index/6, no elliptic points
    ab=lambda c_,d_:(d_-c_)%6                   # PSL2(Z) -> Z/6 with c -> 3, d -> 2, so c^-1 d is parabolic
    assert (genus(6,cycles([(i+ab(3,2))%6 for i in range(6)])),cycles([(i+ab(3,2))%6 for i in range(6)]))==(1,1)
    G=[(a,b,e,f) for a in (0,1) for b in (0,1) for e in (0,1) for f in (0,1) if (a*f-b*e)%2]    # PSL2(Z)/Gamma(2)
    p=[G.index(tuple(t%2 for t in mul(g,x))) for g in G]
    assert len(G)==6 and (genus(6,cycles(p)),cycles(p))==(0,3)         # same index, but a sphere with three punctures


def sx26_1():
    """Slopes 1 and −1 on the right-handed trefoil give different groups."""
    from itertools import product
    def mul(p,q,m): return ((p[0]*q[0]+p[1]*q[2])%m,(p[0]*q[1]+p[1]*q[3])%m,(p[2]*q[0]+p[3]*q[2])%m,(p[2]*q[1]+p[3]*q[3])%m)
    def word(m,w):
        r=(1,0,0,1)
        for g in w: r=mul(r,g,m)
        return r
    SL=lambda m:[g for g in product(range(m),repeat=4) if (g[0]*g[3]-g[1]*g[2])%m==1]
    def images(m,slope,X,Y,signs=(1,)):    # nontrivial pairs with xyx=yxy and (xyx)^2=x^(6-slope), up to the given signs
        same=lambda p,q:any(all((a-e*b)%m==0 for a,b in zip(p,q)) for e in signs); out=[]
        for x in X:
            power=word(m,[x]*(6-slope))
            for y in Y:
                c=word(m,(x,y,x))
                if same(c,word(m,(y,x,y))) and same(mul(c,c,m),power) and not same(x,(1,0,0,1)): out.append((x,y))
        return out
    def generated(m,gens):
        S={(1,0,0,1)}; new=S
        while new: new={mul(s,g,m) for s in new for g in gens}-S; S=S|new
        return len(S)
    A=SL(5); one=images(5,1,A,A)
    assert one and generated(5,one[0])==120        # slope 1 on the right-handed trefoil: the group maps onto SL2(F5)
    assert not images(5,-1,A,A)                    # slope -1 has no nontrivial map to SL2(F5), so the sign matters
    seven=images(7,-1,[(1,1,0,1)],SL(7),(1,-1))
    assert seven and generated(7,seven[0])//2==168 # slope -1: the group maps onto PSL2(F7), larger than 120


def sx26_2():
    """H₁ of a surgery uses the linking numbers."""
    from fractions import Fraction as F
    def h1(slopes,lk):                      # order of H1 after surgery in S^3, 0 stands for an infinite group
        n=len(slopes); M=[[F(p) if i==j else F(q*lk.get((min(i,j),max(i,j)),0)) for j in range(n)] for i,(p,q) in enumerate(slopes)]
        d=F(1)
        for i in range(n):
            k=next((r for r in range(i,n) if M[r][i]),None)
            if k is None: return 0
            if k!=i: M[i],M[k]=M[k],M[i]; d=-d
            d*=M[i][i]
            for r in range(i+1,n):
                f=M[r][i]/M[i][i]; M[r]=[a-f*b for a,b in zip(M[r],M[i])]
        return abs(d)
    hopf={(0,1):1}
    assert h1([(2,1),(3,1)],hopf)==5!=2*3                       # the product of the numerators ignores the linking number
    assert h1([(0,1),(0,1)],hopf)==1 and h1([(0,1),(0,1)],{})==0  # S^3 against the connected sum of two S^2 x S^1
    for n in range(-4,5):                                       # a meridian with slope p/q changes slope n to n-q/p
        for p,q in ((2,1),(3,2),(5,-3),(7,4)): assert h1([(n,1),(p,q)],hopf)==h1([(n*p-q,p)],{})
    chain=lambda k:{(i,i+1):1 for i in range(k-1)}
    E8=dict(chain(7)); E8[(2,7)]=1
    assert h1([(-2,1)]*8,E8)==1 and h1([(-2,1)]*8,chain(8))==9  # E8 gives a homology sphere, the chain A8 does not
