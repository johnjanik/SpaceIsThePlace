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


def g06_1():
    """Four points: a free group passes, the square grid and the graph of the absolute value fail."""
    from itertools import product
    from math import isqrt
    def gap(d,P):
        "largest difference of the two largest sums over four points, which has to stay below 2*delta"
        best=0
        for x,y,z,w in product(P,repeat=4):
            s=sorted((d(x,y)+d(z,w),d(x,z)+d(y,w),d(x,w)+d(y,z)))
            best=max(best,s[2]-s[1])
        return best
    inv={'a':'A','A':'a','b':'B','B':'b'}
    W=['']+list(inv)+[u+v for u in inv for v in inv if v!=inv[u]]
    def word(u,v):
        k=0
        while k<min(len(u),len(v)) and u[k]==v[k]: k+=1
        return len(u)+len(v)-2*k
    assert gap(word,W)==0                                    # free group, elements only, no geodesics
    grid=lambda u,v:abs(u[0]-v[0])+abs(u[1]-v[1])
    assert [gap(grid,[(0,0),(t,0),(0,t),(t,t)]) for t in (1,5,20)]==[2,10,40]
    # Tempting: every space that is quasi-isometric to the line satisfies the condition.
    plane=lambda u,v:isqrt(10**12*((u[0]-v[0])**2+(u[1]-v[1])**2))   # millionths, rounded down
    g=[gap(plane,[(t,t),(-t,t),(2*t,2*t),(-2*t,2*t)]) for t in (1,10,100)]
    assert g[1]>3*10**6 and g[2]>32*10**6 and not max(g)<=g[0]


def g14_1():
    """Weighted sums of the bracket flag jump for the Martinet and the Grushin fields."""
    from fractions import Fraction as F
    def mul(p,q):
        r=[0]*(len(p)+len(q)-1)
        for i,a in enumerate(p):
            for j,b in enumerate(q): r[i+j]+=a*b
        return r
    def der(p): return [i*a for i,a in enumerate(p)][1:] or [0]
    def sub(p,q): n=max(len(p),len(q)); return [a-b for a,b in zip(p+[0]*(n-len(p)),q+[0]*(n-len(q)))]
    def br(V,W): return [sub(mul(V[0],der(w)),mul(W[0],der(v))) for v,w in zip(V,W)]  # coefficients depend on x only
    def rank(M):
        M=[[F(a) for a in r] for r in M]; k=0
        for c in range(len(M[0])):
            p=next((i for i in range(k,len(M)) if M[i][c]),None)
            if p is None: continue
            M[k],M[p]=M[p],M[k]
            for i in range(k+1,len(M)): f=M[i][c]/M[k][c]; M[i]=[a-f*b for a,b in zip(M[i],M[k])]
            k+=1
        return k
    def total(D,x):
        new=L=D; d=[0]
        while d[-1]<len(D[0]): d.append(rank([[sum(c*x**i for i,c in enumerate(p)) for p in V] for V in L])); new=[br(V,W) for V in D for W in new]; L=L+new
        return sum(i*(d[i]-d[i-1]) for i in range(1,len(d)))
    martinet=[[[1],[0],[0]],[[0],[1],[0,0,1]]]; grushin=[[[1],[0]],[[0],[0,1]]]; heisenberg=[[[1],[0],[0]],[[0],[1],[0,1]]]
    assert [total(martinet,x) for x in (3,0)]==[4,5] and [total(grushin,x) for x in (3,0)]==[2,3]
    assert total(heisenberg,0)==total(heisenberg,3)==4 and not total(martinet,0)==total(martinet,3)  # tempting: one sum for the whole space


def i16_1():
    """The mixture connection has cubic form −C and is flat in the probabilities."""
    from fractions import Fraction as F
    class D:                                   # dual numbers a+b*e, e*e=0, give exact derivatives
        def __init__(s,a,b=0): s.a,s.b=F(a),F(b)
        def __add__(s,o): return D(s.a+o.a,s.b+o.b)
        def __mul__(s,o): return D(s.a*o.a,s.a*o.b+s.b*o.a)
        def inv(s): return D(1/s.a,-s.b/s.a**2)
    def moment(p,idx):                         # E of the product of the scores, laws p0,p1,p2, coordinates p1,p2
        t=D(0)
        for o in range(3):
            f=p[o]
            for i in idx: f=f*(p[o].inv() if o==i else D(-1)*p[0].inv() if o==0 else D(0))
            t=t+f
        return t
    P=[F(1,2),F(1,3),F(1,6)]
    def at(k): return [D(P[0],-1 if k else 0)]+[D(P[i],1 if i==k else 0) for i in (1,2)]
    dg=lambda k,i,j: moment(at(k),(i,j)).b
    C=lambda i,j,k: moment(at(0),(i,j,k)).a
    R=[(i,j,k) for i in (1,2) for j in (1,2) for k in (1,2)]
    def coeff(al,i,j,k): return (dg(i,j,k)+dg(j,i,k)-dg(k,i,j))/2-F(al)*C(i,j,k)/2
    assert all(dg(k,i,j)==-C(i,j,k) for i,j,k in R)
    assert all(coeff(-1,*t)==0 for t in R)      # the mixture connection is flat in the coordinates p1,p2
    assert any(coeff(1,*t)!=0 for t in R) and any(coeff(0,*t)!=0 for t in R)  # tempting: the other sign


def i15_1():
    """A sum of squares of normal variables with weights 1/n² is finite, with weights 1 it is not."""
    from fractions import Fraction as F
    # E exp(-sum g_n^2 w_n) = prod (1+2 w_n)^(-1/2) for independent standard normal g_n.
    def product_of(w,N):
        p=F(1)
        for n in range(1,N+1): p*=1+2*w(n)
        return p
    # Weights 1/n^2: the product stays bounded, so the sum is finite with positive probability.
    P=[product_of(lambda n:F(1,n*n),N) for N in (10,50,200)]
    assert P[0]<P[1]<P[2]<10
    assert sum(F(1,n*n) for n in range(1,201))<2          # mean of the sum over n<=200
    # Tempting: the same law lives on l^2 itself. Weights 1 give 3^N, so E exp(-sum) tends to 0.
    Q=[product_of(lambda n:F(1),N) for N in (10,50,200)]
    assert Q==[3**10,3**50,3**200] and not Q[2]<10**90


def g08_1():
    """Overlapping maps: the equation for s counts words, the attractor has fewer pieces."""
    from fractions import Fraction as F
    # maps x/3, (x+2)/3 and x/9: images of 0 under all words with total ratio 3^-k
    L=[[F(0)]]
    for k in range(1,11):
        L.append([y/3 for y in L[k-1]]+[(y+2)/3 for y in L[k-1]]+([y/9 for y in L[k-2]] if k>1 else []))
    words=[len(l) for l in L]; pieces=[len(set(l)) for l in L]
    assert pieces==[2**k for k in range(11)]                       # growth 2, dimension log 2/log 3
    assert all(words[k]==2*words[k-1]+words[k-2] for k in range(2,11))  # growth 1+sqrt(2), the number s
    # Tempting: the equation for s counts the pieces of the attractor.
    assert (words[10],pieces[10])==(5741,1024) and not words[10]==pieces[10]


def j14_1():
    """The theorem of Desargues fails over the octonions and holds over the quaternions."""
    from fractions import Fraction as F
    def conj(a): return [a[0]]+[-x for x in a[1:]]
    def mul(a,b):  # Cayley-Dickson product, length 4 gives the quaternions and length 8 the octonions
        if len(a)==1: return [a[0]*b[0]]
        h=len(a)//2; p,q,r,s=a[:h],a[h:],b[:h],b[h:]
        return [x-y for x,y in zip(mul(p,r),mul(conj(s),q))]+[x+y for x,y in zip(mul(s,p),mul(q,conj(r)))]
    def sub(a,b): return [x-y for x,y in zip(a,b)]
    def inv(a): n=sum(x*x for x in a); return [x/n for x in conj(a)]
    def slope(P,Q): return mul(sub(P[1],Q[1]),inv(sub(P[0],Q[0])))  # m in y=mx+k
    e=[[F(i==j) for j in range(8)] for i in range(8)]; o=[F(0)]*8
    def pairs(w):  # two triangles on the lines y=0, x=0, y=x, seen from (0,0), sides 12 and 23 parallel
        a=[(e[0],o),(o,e[1]),(e[2],e[2])]; v=mul(e[1],w)
        z=mul(inv(sub(e[0],slope(a[1],a[2]))),v); b=[(w,o),(o,v),(z,z)]
        return [slope(a[i],a[j])==slope(b[i],b[j]) for i,j in ((0,1),(1,2),(0,2))]
    a,b,c=e[1],e[2],e[4]
    assert mul(mul(a,b),c)==[-x for x in mul(a,mul(b,c))]
    assert pairs(e[3])==[True,True,True]    # inside the quaternions the third pair is parallel as well
    assert pairs(e[4])==[True,True,False]   # over the octonions the theorem of Desargues fails
    z=[-x for x in mul(b,c)]; half=[F(1,2)]+[F(0)]*7
    assert slope((e[0],o),(b,b))==mul(half,sub(e[0],b)) and slope((c,o),(z,z))==[F(1,2),0,F(1,2),0,0,0,0,0]


def j01_1():
    """Lines over the field with two elements do not determine affine maps."""
    from itertools import permutations, combinations
    # AG(3,2): points 0..7, addition is xor, the line through a and b is {a,b}
    P=list(permutations(range(8)))
    affine=sum(all(p[a^b^c]==p[a]^p[b]^p[c] for a,b,c in ((0,1,2),(0,1,4),(0,2,4),(1,2,4))) for p in P)
    pairs={frozenset(x) for x in combinations(range(8),2)}
    assert len(P)==40320 and affine==8*7*6*4==1344
    assert all({frozenset((p[a],p[b])) for a,b in pairs}==pairs for p in P[::101])
    # over F_2 lines do not determine the affine maps, parallelism does
    par=lambda p: all(p[a]^p[b]==p[c]^p[d] for a,b,c,d in combinations(range(8),4) if a^b==c^d)
    assert affine!=len(P) and sum(par(p) for p in P)==affine
    # AG(2,3): permutations that fix 0 and keep the twelve lines are exactly the linear ones
    pt=[(x,y) for x in range(3) for y in range(3)]; no={q:i for i,q in enumerate(pt)}
    third=[[no[(-a[0]-b[0])%3,(-a[1]-b[1])%3] for b in pt] for a in pt]
    def keeps(p): return all(p[third[a][b]]==third[p[a]][p[b]] for a,b in combinations(range(9),2))
    lin=sum(keeps((0,)+p) for p in permutations(range(1,9)))
    assert lin==(9-1)*(9-3)==48


def j15_1():
    """Constants of the Crofton and kinematic formulas and of Radon inversion."""
    from fractions import Fraction as F
    from math import comb, factorial as f
    def k(n):  # volume of the unit ball in R^n as (rational, power of pi)
        m=n//2; return (F(1,f(m)),m) if n%2==0 else (F(2**n*f(m),f(n)),m)
    def pr(*a):  # product of (value, exponent)
        q,p=F(1),0
        for (x,y),s in a: q*=F(x)**s; p+=s*y
        return q,p
    N=lambda x:(F(x),0)
    def V(j,n): return pr((N(comb(n,j)),1),(k(n),1),(k(n-j),-1))  # intrinsic volume of the unit ball
    def c(j,p,r,n): return pr((N(f(p)*f(r)),1),(k(p),1),(k(r),1),(N(f(j)*f(n)),-1),(k(j),-1),(k(n),-1))
    for n in range(1,9):
        for m in range(n+1):  # measure of the motions g for which rB meets g(sB): coefficient of r^m s^(n-m)
            assert pr((c(0,m,n-m,n),1),(V(m,n),1),(V(n-m,n),1))==pr((N(comb(n,m)),1),(k(n),1))
            for j in range(m+1):  # sections of B by m-planes: V_j(B^m) times the integral of (1-t^2)^(j/2)
                left=pr((V(j,m),1),(k(n-m+j),1),(k(j),-1)); q=n+j-m
                assert left==pr((c(j,q,m,n),1),(V(q,n),1))
    assert pr((V(1,2),1),(V(1,2),1))!=pr((N(2),1),(k(2),1))  # without the constant the formula is false for n=2
    assert c(0,1,1,2)==(2,-1) and c(1,2,2,3)==(F(1,4),1)
    # Radon inversion in R^3 on the unit ball, with the Laplacian p(p+1) r^(p-2) of r^p
    lap=lambda p:p*(p+1); g=F(-1,8)  # the integral over u is 4 pi^2 (1-r^2/3) inside and 8 pi^2/(3r) outside
    assert g*4*F(-1,3)*lap(2)==1 and g*F(8,3)*lap(-1)==0 and 2*g*4*F(-1,3)*lap(2)!=1


def j16_1():
    """Axioms of convex spaces and two examples without cancellation."""
    from fractions import Fraction as F
    ts=[F(i,6) for i in range(7)]; inf=float('inf')
    def line(x,t,y): return t*x+(1-t)*y
    def meet(x,t,y): return x if t==1 else y if t==0 else x*y
    def ext(x,t,y):  # extended real line, -inf absorbs everything and +inf every finite value
        return x if t==1 else y if t==0 else -inf if -inf in (x,y) else inf if inf in (x,y) else t*x+(1-t)*y
    def axioms(m,X,r=lambda s,t:t*(1-s)/(1-s*t)):
        return all(m(x,F(1),y)==x and m(x,t,x)==x and m(x,t,y)==m(y,1-t,x) for x in X for y in X for t in ts) and all(
            m(m(x,s,y),t,z)==m(x,s*t,m(y,r(s,t),z)) for x in X for y in X for z in X for s in ts for t in ts if s*t<1)
    def cancels(m,X): return all(y==z or m(x,t,y)!=m(x,t,z) for x in X for y in X for z in X for t in ts[1:6])
    Q=[F(0),F(1),F(2,7)]; E=[-inf,F(0),F(1),inf]
    assert axioms(line,Q) and cancels(line,Q)
    assert axioms(meet,[0,1]) and not cancels(meet,[0,1])      # a convex space that lies in no vector space
    assert axioms(ext,E) and not cancels(ext,E)
    assert not axioms(line,Q,lambda s,t:t*(1-s))               # the weight without the denominator is wrong
    low=lambda x:int(x==1)                                     # quotient [0,1] -> {0,1} that sends 1 to 1 and the rest to 0
    assert all(low(line(x,t,y))==meet(low(x),t,low(y)) for x in ts for y in ts for t in ts)
    for t in ts[1:6]:                                          # equality for t gives equality for t/(2-t)
        s=1/(2-t); assert s*t==t/(2-t)<t and s*(1-t)==1-s


def j13_1():
    """The equation of unparametrized geodesics and the change of connection."""
    from random import Random
    R=Random(7); D=lambda i,j:int(i==j); I=(0,1)
    def ode(G):  # y''=A+By'+Cy'^2+Dy'^3 for the geodesics of the connection G[k][i][j] on the plane
        return (-G[1][0][0],G[0][0][0]-2*G[1][0][1],2*G[0][0][1]-G[1][1][1],G[0][1][1])
    def change(G,a,c=0):  # c=0: projective change by the one-form a, c=1: the change of a Weyl connection
        return [[[G[k][i][j]+a[i]*D(j,k)+a[j]*D(i,k)-c*D(i,j)*a[k] for j in I] for i in I] for k in I]
    def rnd():
        G=[[[0,0],[0,0]] for _ in I]
        for k in I:
            for i,j in ((0,0),(0,1),(1,1)): G[k][i][j]=G[k][j][i]=R.randint(-9,9)
        return G
    for _ in range(200):
        G,a=rnd(),[R.randint(-9,9),R.randint(1,9)]
        assert ode(change(G,a))==ode(G) and ode(change(G,a,1))!=ode(G)
        # connections with the same equation differ by a one-form
        A=[G[0][0][0]/2,G[1][1][1]/2]; H=change(G,[-x for x in A])
        assert H[0][0][0]==H[1][1][1]==0 and ode(H)==ode(G)
        assert (H[1][0][0],H[1][0][1],H[0][0][1],H[0][1][1])==(-ode(G)[0],-ode(G)[1]/2,ode(G)[2]/2,ode(G)[3])


def sx31_1():
    """Betti numbers and the symplectic form of the Kodaira–Thurston manifold."""
    from fractions import Fraction as F
    from itertools import combinations as C
    def wedge(a, b):
        if set(a) & set(b): return 0, ()
        l = a + b
        return (-1) ** sum(x > y for i, x in enumerate(l) for y in l[i+1:]), tuple(sorted(l))
    def d(m, r):                       # d e3 = -r e1^e2, the other three forms are closed
        if 3 not in m: return {}
        s, w = wedge((1, 2), tuple(x for x in m if x != 3))
        return {w: -r * s * (-1) ** m.index(3)} if s else {}
    def rank(M):
        r = 0
        for c in range(len(M[0]) if M else 0):
            p = next((i for i in range(r, len(M)) if M[i][c]), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]
            for i in range(r + 1, len(M)): M[i] = [x - F(M[i][c]) / M[r][c] * y for x, y in zip(M[i], M[r])]
            r += 1
        return r
    def betti(r):
        B = [list(C((1, 2, 3, 4), p)) for p in range(5)]
        k = [0] + [rank([[d(m, r).get(w, 0) for w in B[p+1]] for m in B[p]]) for p in range(4)] + [0]
        return [len(B[p]) - k[p] - k[p+1] for p in range(5)]
    assert betti(1) == [1, 3, 4, 3, 1] and betti(0) == [1, 4, 6, 4, 1]      # KT, and the torus without the term xy'
    assert not d((1, 4), 1) and not d((2, 3), 1) and d((3, 4), 1)           # dt^dx + dz^dy is closed, e1^e2 + e3^e4 is not


def sx33_1():
    """Hodge numbers of the resolution of E³ modulo ℤ/3 and of its free quotient."""
    from itertools import combinations, product
    def invariant(group, order, p, q):                 # characters of a diagonal group on dz_I ^ dzbar_J
        return sum(all((sum(g[i] for i in I) - sum(g[j] for j in J)) % order == 0 for g in group)
                   for I in combinations(range(3), p) for J in combinations(range(3), q))
    z3 = [(1, 1, 1)]
    h = {(p, q): invariant(z3, 3, p, q) for p, q in product(range(4), repeat=2)}
    assert h[1, 0] == h[2, 0] == h[2, 1] == 0 and h[3, 0] == 1 and h[1, 1] == 9
    fixed = 3 ** 3                                     # |1 - zeta|^2 = 3 fixed points on each factor
    h11, h21 = h[1, 1] + fixed, h[2, 1]
    assert (h11, h21) == (36, 0) and 2 * (h11 - h21) == 72 == (0 - fixed) // 3 + 3 * fixed
    signs = [(0, 1, 1), (1, 1, 0)]                     # two signs at a time: the volume form survives, but so do three (2,1)-forms
    assert invariant(signs, 2, 3, 0) == 1 and invariant(signs, 2, 2, 1) == 3
    pair = [(1, 1, 1), (0, 1, 2)]                      # zeta, and g with exponents 0, 1, 2 and the translation s of order three
    assert all(any((a + k * b) % 3 == 0 for k in range(3)) for a in range(3) for b in (1, 2))     # zeta^a g^b translates one coordinate by b s
    assert (invariant(pair, 3, 1, 1) + fixed // 3, invariant(pair, 3, 2, 1), invariant(pair, 3, 3, 0)) == (12, 0, 1) and 72 // 3 == 2 * 12


def sx34_1():
    """Euler number, 101 parameters and 2875 lines of quintic threefolds."""
    from itertools import product
    from math import comb
    def euler(n, d):                                   # top Chern number of a smooth hypersurface of degree d in P^n
        return d * sum(comb(n + 1, i) * (-d) ** (n - 1 - i) for i in range(n))
    def lines(n, d):                                   # integral of the top Chern class of Sym^d S* over the Grassmannian of lines
        p = {(0, 0): 1}
        for f in [{(1, 0): i, (0, 1): d - i} for i in range(d + 1)] + [{(2, 0): 1, (1, 1): -2, (0, 2): 1}]:
            q = {}
            for (a, b), c in p.items():
                for (e, g), h in f.items(): q[a+e, b+g] = q.get((a+e, b+g), 0) + c * h
            p = q
        return -p[n, n] // 2
    assert euler(4, 5) == -200 and lines(4, 5) == 2875
    jacobian = sum(1 for m in product(range(4), repeat=5) if sum(m) == 5)     # exponents at most three
    assert jacobian == comb(9, 4) - 1 - 24 == 101 and 2 * (1 - jacobian) == -200
    assert euler(3, 5) == 55 and lines(3, 3) == 27                            # a quintic surface is a different object


def sx35_1():
    """Sphere bundles over S⁴ do not give all exotic 7-spheres, Brieskorn spheres do."""
    from fractions import Fraction as F
    from itertools import product
    up = lambda c: min(c % 28, -c % 28)                                       # forget the orientation
    bundles = {h * (h - 1) // 2 % 28 for h in range(56)}
    assert len(bundles - {0}) == 15 and len({up(c) for c in bundles} - {0}) == 10    # 15 of 27 for one orientation, 10 of 14 without
    assert len({s * c % 28 for c in bundles for s in (1, -1)} - {0}) == 19    # both orientations of each bundle
    assert set(range(1, 15)) - {up(c) for c in bundles} == {2, 5, 9, 12}      # so the bundles miss four types
    def signature(a):
        s = [sum(F(j, x) for j, x in zip(t, a)) % 2 for t in product(*[range(1, x) for x in a])]
        return sum(1 if 0 < x < 1 else -1 for x in s)
    found = [signature((2, 2, 2, 3, 6 * k - 1)) for k in range(1, 5)]
    assert found == [8, 16, 24, 32]
    assert {up(k) for k in range(1, 29)} == set(range(15))                    # the equations reach every type
    mu = lambda h: F(4 * (2 * h - 1) ** 2 - 4, 896)                           # (p1^2 - 4 sigma)/896 of the disk bundle
    assert all(28 * mu(h) == F(h * (h - 1), 2) for h in range(-9, 9)) and mu(2) % 1 != 0 == mu(8) % 1


def sx36_1():
    """The mass formula counts the 24 Niemeier lattices."""
    from fractions import Fraction as F
    from math import comb, factorial as f, prod
    import re
    E = {6: 51840, 7: 2903040, 8: 696729600}
    def weyl(t, n): return f(n + 1) if t == 'A' else 2 ** (n - 1) * f(n) if t == 'D' else E[n]
    N = """D24:1 D16E8:1 E8^3:6 A24:2 D12^2:2 A17E7:2 D10E7^2:2 A15D9:2 D8^3:6 A12^2:4 A11D7E6:2 E6^4:48 A9^2D6:4 D6^4:24 A8^3:12
    A7^2D5^2:8 A6^4:24 A5^4D4:48 D4^6:2160 A4^6:240 A3^8:2688 A2^12:190080 A1^24:244823040""".split()
    total = F(1, 8315553613086720000)                                         # the Leech lattice
    for name in N:
        roots, g = name.split(':'); order, rank = int(g), 0
        for t, n, m in re.findall(r'([ADE])(\d+)(?:\^(\d+))?', roots):
            order *= weyl(t, int(n)) ** int(m or 1); rank += int(n) * int(m or 1)
        assert rank == 24
        total += F(1, order)
    B = [F(1)]
    for n in range(1, 24): B.append(-sum(comb(n + 1, k) * B[k] for k in range(n)) / (n + 1))
    mass = abs(B[12]) / 24 * prod(abs(B[2 * j]) / (4 * j) for j in range(1, 12))
    assert len(N) + 1 == 24 and total == mass
    assert total - F(1, 8315553613086720000) != mass                          # without the Leech lattice the list is not complete


def sx32_1():
    """The commutator in the normal form of primary Kodaira surfaces."""
    def conj(a): return (a[0], -a[1])
    def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    def add(*t): return tuple(map(sum, zip(*t)))
    def neg(a): return (-a[0], -a[1])
    def g(alpha, twist):                               # (z1, z2) -> (z1 + alpha, z2 + twist(alpha) z1), Gaussian integers
        return lambda z: (add(z[0], alpha), add(z[1], mul(twist(alpha), z[0])))
    def commutator(a, b, twist, z):                    # difference of the two compositions in the second coordinate
        p, q = g(a, twist)(g(b, twist)(z)), g(b, twist)(g(a, twist)(z))
        assert p[0] == q[0]
        return add(p[1], neg(q[1]))
    points = [((x, y), (0, 0)) for x in range(-2, 3) for y in range(-2, 3)]
    one, i = (1, 0), (0, 1)
    assert {commutator(one, i, conj, z) for z in points} == {(0, 2)}                  # the translation by 2i, so c is not zero
    assert {commutator(one, i, lambda a: a, z) for z in points} == {(0, 0)}           # without the bar the group is abelian: a torus
    assert {commutator((1, 0), (0, n), conj, points[0]) for n in (1, 2, 3)} == {(0, 2), (0, 4), (0, 6)}   # torsion grows with n


def y31_1():
    """Lengths and points of small Artinian rings, and two rings with the same data."""
    from itertools import product
    def study(R, add, mul):                       # length of the ring and number of its maximal ideals
        R = list(R)
        I = {frozenset(add(mul(r, a), mul(s, b)) for r in R for s in R) for a in R for b in R}
        top = max(I, key=len); memo = {}
        def height(i):
            if i not in memo: memo[i] = max([1 + height(j) for j in I if j < i], default=0)
            return memo[i]
        maximal = [i for i in I if i != top and not any(i < j < top for j in I)]
        return height(top), len(maximal)
    def Z(n): return range(n), lambda a, b: (a + b) % n, lambda a, b: a * b % n
    def dual(p):                                  # F_p[e] with e*e = 0
        return (product(range(p), repeat=2), lambda a, b: ((a[0] + b[0]) % p, (a[1] + b[1]) % p),
                lambda a, b: (a[0] * b[0] % p, (a[0] * b[1] + a[1] * b[0]) % p))
    assert study(*Z(12)) == (3, 2) and study(*Z(8)) == (3, 1) and study(*Z(30)) == (3, 3)
    assert study(*Z(4)) == study(*dual(2)) == (2, 1)
    # tempting but wrong: points, residue fields and lengths determine the ring
    two = {"Z/4": (1 + 1) % 4 == 0, "dual": dual(2)[1]((1, 0), (1, 0)) == (0, 0)}
    assert two["Z/4"] != two["dual"]


def y06_1():
    """Tangent vectors of the groups given by x to the n = 1 and x to the p = 0."""
    def power(x, n, p):                           # x = a + b*e over F_p with e*e = 0
        r = (1, 0)
        for _ in range(n): r = (r[0] * x[0] % p, (r[0] * x[1] + r[1] * x[0]) % p)
        return r
    for p in (2, 3, 5, 7):
        D = [(a, b) for a in range(p) for b in range(p)]
        def tangent(n): return [x for x in D if x[0] == 1 and power(x, n, p) == (1, 0)]
        def points(n): return [a for a in range(p) if pow(a, n, p) == 1]
        assert len(tangent(p + 1)) == 1 and len(tangent(1)) == 1       # smooth of dimension 0
        assert len(tangent(p)) == p                                    # mu_p: one tangent direction in dimension 0
        alpha = [x for x in D if power(x, p, p) == (0, 0)]
        assert len(alpha) == p and all(x[0] == 0 for x in alpha)       # the same for alpha_p
        # tempting but wrong: points in fields determine the group scheme
        assert points(p) == points(1) == [1] and len(tangent(p)) != len(tangent(1))


def y16_1():
    """Pfaffian, minors of size three and the codimension for alternating matrices of size four."""
    from itertools import product, combinations
    def det(M):
        if len(M) == 1: return M[0][0]
        return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))
    def alt(v):
        a, b, c, d, e, f = v
        return [[0, a, b, c], [-a, 0, d, e], [-b, -d, 0, f], [-c, -e, -f, 0]]
    def pf(v): return v[0] * v[5] - v[1] * v[4] + v[2] * v[3]
    def minors(v, k):
        M, S = alt(v), list(combinations(range(4), k))
        return [det([[M[i][j] for j in J] for i in I]) for I in S for J in S]
    for v in product((0, 1, 2), (0, 1), (-1, 1), (0, 3), (1, 2), (0, 1)):
        assert det(alt(v)) == pf(v) ** 2
        assert sorted(map(abs, minors(v, 3))) == sorted(abs(pf(v) * x) for r in alt(v) for x in r)
    v = (2, 0, 0, 0, 0, 2)                        # entries t with t*t*t = 0 in Z/8, t = 2
    assert all(m % 8 == 0 for m in minors(v, 3)) and pf(v) % 8 != 0   # the two ideals differ
    for q in (2, 3):
        n = sum(pf(v) % q == 0 for v in product(range(q), repeat=6))
        assert n == q ** 5 + q ** 3 - q ** 2      # codimension (4-2)(4-2-1)/2 = 1
        assert n != q ** 2 and n > 2 * q ** 3     # tempting but wrong: (4-2)(4-2) = 4 as for a general matrix


def y30_1():
    """The two Schubert surfaces of Sp4: equal point counts, different tangent spaces."""
    from itertools import product
    def form(u, v, q): return (u[0] * v[3] + u[1] * v[2] - u[2] * v[1] - u[3] * v[0]) % q
    for q in (2, 3):
        V = list(product(range(q), repeat=4)); L = set()
        for u in V:
            for v in V:
                if form(u, v, q) == 0:
                    S = frozenset(tuple((a * x + b * y) % q for x, y in zip(u, v)) for a in range(q) for b in range(q))
                    if len(S) == q * q: L.add(S)
        F2 = {v for v in V if v[2] == v[3] == 0}
        surface = [S for S in L if len(S & F2) > 1]
        lines = lambda W: (sum(1 for v in V if W(v)) - 1) // (q - 1)
        assert len(L) == lines(lambda v: True) == 1 + q + q ** 2 + q ** 3
        assert len(surface) == lines(lambda v: v[3] == 0) == 1 + q + q ** 2
        # tangent vectors at F2: symmetric matrices e*(a,b;b,c) with e*e = 0 and determinant zero
        cone = [(a, b, c) for a, b, c in product(range(0, q * q, q), repeat=3) if (a * c - b * b) % (q * q) == 0]
        plane = [t for t in product(range(q), repeat=2)]
        assert len(cone) == q ** 3 and len(plane) == q ** 2      # singular point against smooth point
        # tempting but wrong: equal cell dimensions give isomorphic varieties
        assert len(cone) != len(plane)


def zd26_1():
    """Virtual dimension from equations: tangent and obstruction spaces jump, their difference does not."""
    def rank(M):
        M, r = [list(map(int, x)) for x in M], 0
        for c in range(len(M[0])):
            p = next((i for i in range(r, len(M)) if M[i][c]), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]
            for i in range(r + 1, len(M)): M[i] = [M[i][j] * M[r][c] - M[r][j] * M[i][c] for j in range(len(M[0]))]
            r += 1
        return r
    def spaces(J): return len(J[0]) - rank(J), len(J) - rank(J)          # dim T, dim Ob for a Jacobian matrix J
    data = {y: spaces([[0, 0], [y, 0]]) for y in range(-3, 4)}           # x*x = x*y = 0 at the points (0, y)
    assert data[0] == (2, 2) and all(data[y] == (1, 1) for y in data if y)
    assert {t - o for t, o in data.values()} == {0}                      # rank 2 - 2 at every point
    assert len({t for t, o in data.values()}) == 2                       # tempting but wrong: use dim T alone
    for r in range(5): assert (lambda s: s[0] - s[1])(spaces([[0]] * r) if r else (1, 0)) == 1 - r   # the line, r zero equations
    def maps(g, n, c1): return (1 - g) * (n - 3) + c1
    assert all(maps(0, n, n + 1) == 2 * (n - 1) for n in range(2, 7))    # lines in projective n-space
    assert maps(2, 4, 0) == -1


def w19_1():
    """Alcoves of B₃ and C₃: the translations are the coroot lattice."""
    from fractions import Fraction as F
    from itertools import product, combinations
    from math import gcd, ceil, floor
    def det(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
    def dot(a, b): return sum(x*y for x, y in zip(a, b))
    def system(n):                                # n=1: B3, n=2: C3
        axes = [tuple(s*n*(i == j) for j in range(3)) for i in range(3) for s in (1, -1)]
        return axes + [v for v in product((-1, 0, 1), repeat=3) if dot(v, v) == 2]
    def covolume(vs):
        g = 0
        for t in combinations(vs, 3): g = gcd(g, int(det(*t)))
        return g
    h = F(1, 2)
    alcove = {1: [(1, 0, 0), (h, h, 0), (h, h, h)], 2: [(h, 0, 0), (h, h, 0), (h, h, h)]}      # and the vertex 0
    vol = {n: abs(det(*alcove[n]))/6 for n in alcove}
    for n in (1, 2):
        R = system(n); coroots = [tuple(F(2*x, dot(a, a)) for x in a) for a in R]
        for a in R:                               # no hyperplane a=m cuts the alcove
            v = [0] + [dot(a, p) for p in alcove[n]]
            assert ceil(max(v)) - floor(min(v)) <= 1
        assert vol[n] == F(covolume(coroots), 48)  # both Weyl groups have order 48
    assert [sum(dot(a, p) % 1 == 0 for a in system(1)) for p in [(0, 0, 0)] + alcove[1]] == [18, 18, 6, 12]
    # tempting but wrong: translations by the root lattice, which gives the volume for C3
    assert vol[1] != F(covolume(system(1)), 48) == vol[2]


def w14_1():
    """Isotropic lines over fields with 4 and 9 elements: valencies in the tree of SU₃."""
    from itertools import product
    mult = {2: lambda a, b: ((a[0]*b[0] + a[1]*b[1]) % 2, (a[0]*b[1] + a[1]*b[0] + a[1]*b[1]) % 2),
            3: lambda a, b: ((a[0]*b[0] - a[1]*b[1]) % 3, (a[0]*b[1] + a[1]*b[0]) % 3)}
    def isotropic_lines(q, n):                    # of the Hermitian form with value N(x1)+...+N(xn)
        K = list(product(range(q), repeat=2)); norm = {}
        for a in K:
            r = (1, 0)
            for _ in range(q + 1): r = mult[q](r, a)
            assert r[1] == 0; norm[a] = r[0]
        zeros = sum(sum(norm[a] for a in v) % q == 0 for v in product(K, repeat=n)) - 1
        assert zeros % (q*q - 1) == 0
        return zeros // (q*q - 1)
    for q in (2, 3):
        valencies = isotropic_lines(q, 3), isotropic_lines(q, 2)
        assert valencies == (q**3 + 1, q + 1)
        # tempting but wrong: every Bruhat-Tits tree is regular, of valency q+1 or q*q+1
        assert valencies[0] not in (q + 1, q*q + 1)


def w21_1():
    """Restricted root multiplicities of SO(n,1), SU(n,1) and Sp(n,1)."""
    from collections import Counter
    def adjoint(w, kind):                         # weights of S on Lie(G) from its weights w on the standard module
        n = len(w)
        pairs = {"SU": [(i, j) for i in range(n) for j in range(n)], "SO": [(i, j) for i in range(n) for j in range(i)],
                 "Sp": [(i, j) for i in range(n) for j in range(i + 1)]}[kind]
        c = Counter(w[i] - w[j] if kind == "SU" else w[i] + w[j] for i, j in pairs)
        if kind == "SU": c[0] -= 1                # trace zero
        return c
    for n in range(2, 8):
        so = adjoint([1] + [0]*(n - 1) + [-1], "SO"); su = adjoint([1] + [0]*(n - 1) + [-1], "SU")
        sp = adjoint([1, 1] + [0]*(2*n - 2) + [-1, -1], "Sp")
        assert (so[1], so[2]) == (n - 1, 0) and so[0] == (n - 1)*(n - 2)//2 + 1
        assert (su[1], su[2]) == (2*n - 2, 1) and su[0] == (n - 1)**2 + 1
        assert (sp[1], sp[2]) == (4*n - 4, 3) and sp[0] == (n - 1)*(2*n - 1) + 4
        for c, d in ((so, 1), (su, 2), (sp, 4)): assert c[1] + c[2] == d*n - 1      # dimension of the sphere G/P
        # tempting but wrong: relative roots are always reduced
        assert sum(su.values()) == (n + 1)**2 - 1 != su[0] + 2*su[1]


def fl16_1():
    """Quotients of dimension 16 by parabolic subgroups of exceptional groups."""
    from itertools import combinations
    def cartan(n, edges):
        A = [[2*(i == j) for j in range(n)] for i in range(n)]
        for i, j, x, y in edges: A[i-1][j-1] = -x; A[j-1][i-1] = -y
        return A
    def positive(A):                              # positive roots in coordinates of the simple roots
        n = len(A); new = {tuple(int(i == j) for j in range(n)) for i in range(n)}; R = set()
        while new:
            R |= new
            new = {tuple(c[j] - (j == i)*sum(A[i][k]*c[k] for k in range(n)) for j in range(n)) for c in new for i in range(n)}
            new = {c for c in new if min(c) >= 0} - R
        return R
    E = lambda n: cartan(n, [(1, 3, 1, 1), (3, 4, 1, 1), (2, 4, 1, 1)] + [(k, k + 1, 1, 1) for k in range(4, n)])
    types = {"G2": cartan(2, [(1, 2, 3, 1)]), "F4": cartan(4, [(1, 2, 1, 1), (2, 3, 1, 2), (3, 4, 1, 1)]), "E6": E(6), "E7": E(7), "E8": E(8)}
    found = []
    for name, A in types.items():
        R, n = positive(A), len(A)
        assert 2*len(R) + n == {"G2": 14, "F4": 52, "E6": 78, "E7": 133, "E8": 248}[name]
        for J in (J for k in range(1, n + 1) for J in combinations(range(n), k)):
            if sum(any(c[j] for j in J) for c in R) == 16: found.append((name, J))
    assert found == [("E6", (0,)), ("E6", (5,))]
    # tempting but wrong: these are all exceptional homogeneous varieties of dimension 16, but F4/Spin9 is affine
    assert 52 - 9*8//2 == 16 and "F4" not in [name for name, J in found]


def w20_1():
    """Neighbors of a self-dual lattice in the building of Sp₄."""
    from itertools import product, combinations
    def geometry(q):                              # points and planes of the symplectic space L/πL over F_q
        pts = [v for v in product(range(q), repeat=4) if any(v) and next(x for x in v if x) == 1]
        def omega(x, y): return (x[0]*y[2] - x[2]*y[0] + x[1]*y[3] - x[3]*y[1]) % q
        def normal(v):
            d = pow(next(x for x in v if x), -1, q); return tuple(d*x % q for x in v)
        planes = {frozenset([x] + [normal(tuple((a*t + b) % q for a, b in zip(x, y))) for t in range(q)]) for x, y in combinations(pts, 2)}
        return pts, planes, [P for P in planes if all(omega(x, y) == 0 for x in P for y in P)]
    for q in (2, 3):
        pts, planes, isotropic = geometry(q)
        assert len(pts) == len(isotropic) == (q + 1)*(q*q + 1)
        assert all(len(P) == q + 1 for P in isotropic) and all(sum(x in P for P in isotropic) == q + 1 for x in pts)
        # tempting but wrong: all planes of L/πL count, as in the building of GL4
        assert len(planes) == (q*q + 1)*(q*q + q + 1) > len(isotropic)


def u22_1():
    """Four Weierstrass equations over ℤ_p: regular and semistable are independent, and a point of order three."""
    from fractions import Fraction as F
    def v(n, p):                                  # p-adic valuation of a nonzero integer
        k = 0
        while n % p == 0: n //= p; k += 1
        return k
    disc = lambda a, c: -16 * c * (4 * a**3 + 27 * c)                 # of y^2 = x^3 + a x^2 + c
    assert disc(3, -4) == disc(-3, 4) == 0 and disc(0, 1) == -432     # x^3+3x^2-4 = (x-1)(x+2)^2 has a double root
    def row(a, c, p):                             # p | c: v(disc), regular, semistable
        return v(disc(a, c), p), c % p**2 != 0, a % p != 0
    for p in (5, 7, 11, 13):
        rows = [row(1, p, p), row(1, p*p, p), row(0, p, p), row(0, p*p, p)]
        assert rows == [(1, True, True), (2, False, True), (2, True, False), (4, False, False)]
        # Ogg: v(disc) = f + m - 1 with conductor exponent f and m components of the regular model
        assert [f + m - 1 for f, m in ((1, 1), (1, 2), (2, 1), (2, 3))] == [r[0] for r in rows]
        # tempting but wrong: a semistable Weierstrass model is regular
        assert any(s and not r for _, r, s in rows)
    def double(P):                                # on y^2 = x^3 + c
        m = F(3 * P[0]**2) / (2 * P[1]); x = m*m - 2 * P[0]
        return x, m * (P[0] - x) - P[1]
    for p in (5, 7, 11):
        P = (F(0), F(p)); assert double(P) == (0, -p)     # 2P = -P, so P has order three
        n = lambda c: sum((y*y - x**3 - c) % p == 0 for x in range(p) for y in range(p))
        assert n(p*p) == p                        # cuspidal fiber of W, while the Neron fiber has 3p points


def u23_1():
    """Degrees of Euclidean lattices: finite index, tensor products and the factor one half."""
    from fractions import Fraction as F
    from itertools import product
    def det(M):
        M = [[F(x) for x in r] for r in M]; d = F(1); n = len(M)
        for i in range(n):
            k = next((r for r in range(i, n) if M[r][i] != 0), None)
            if k is None: return F(0)
            if k != i: M[i], M[k] = M[k], M[i]; d = -d
            d *= M[i][i]
            for r in range(i + 1, n):
                q = M[r][i] / M[i][i]; M[r] = [a - q * b for a, b in zip(M[r], M[i])]
        return d
    mul = lambda A, B: [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    T = lambda A: [list(c) for c in zip(*A)]
    kron = lambda A, B: [[a * b for a in r for b in s] for r in A for s in B]
    g, h = [[2, 1], [1, 3]], [[1, 0, 0], [0, 2, 1], [0, 1, 5]]       # Gram matrices, exp(-2 deg) = det
    S = [[1, 1], [1, -1]]                                              # e1+e2, e1-e2, index 2
    assert det(mul(mul(T(S), g), S)) == det(g) * det(S)**2             # deg drops by log of the index
    assert det(mul(T(S), S)) == 4                                      # degree -log 2 for orthonormal e1, e2
    assert det(kron(g, h)) == det(g)**3 * det(h)**2                    # rk E'.deg E + rk E.deg E'
    # tempting but wrong: degrees add under tensor products, as for line bundles
    assert det(kron(g, h)) != det(g) * det(h)
    isom = [A for A in product((-1, 0, 1), repeat=4) if mul(T([A[:2], A[2:]]), [A[:2], A[2:]]) == [[1, 0], [0, 1]]]
    assert len(isom) == 8                                              # modulo sign: 4 isometries of P^1 over Z


def u21_1():
    """Subgroups of index seven in PSL₂(ℤ): torsion in all, and orders that show noncongruence."""
    from itertools import permutations
    X = range(7); one = tuple(X)
    mul = lambda a, b: tuple(a[b[i]] for i in X)
    def closure(s, step):
        while (t := s | {y for x in s for y in step(x)}) != s: s = t
        return len(s)
    orbit = lambda i, *g: closure({i}, lambda x: [a[x] for a in g])
    group = lambda *g: closure({one}, lambda x: [mul(a, x) for a in g])
    order = lambda N: sum((a*d - b*c) % N == 1 for a in range(N) for b in range(N) for c in range(N) for d in range(N))
    thirds = [b for b in permutations(X) if b != one and mul(b, mul(b, b)) == one]
    halves = [(1, 0, 2, 3, 4, 5, 6), (1, 0, 3, 2, 4, 5, 6), (1, 0, 3, 2, 5, 4, 6)]      # involutions up to conjugation
    types = {}
    for a in halves:
        for b in thirds:
            if orbit(0, a, b) == 7:               # a subgroup of index 7, the stabilizer of a point
                assert any(a[i] == i for i in X)  # it contains a conjugate of the generator of order two
                types.setdefault(frozenset(orbit(i, mul(a, b)) for i in X), []).append((a, b))
    assert set(types) == {frozenset(t) for t in ((7,), (1, 6), (2, 5), (3, 4))}
    # levels 6, 10, 12 by Wohlfahrt: 7 does not divide the order of SL2(Z/N), so these are no congruence groups
    assert [order(N) for N in (6, 10, 12)] == [144, 720, 1152] and all(order(N) % 7 for N in (6, 10, 12))
    # tempting but wrong: no subgroup of index 7 is a congruence group
    assert {group(a, b) for a, b in types[frozenset((7,))]} == {order(7) // 2}      # they come from PSL2(F_7)


def z22_1():
    """Dimension and horizontal directions of the domains of Griffiths, and a Tate twist of weight three to weight
    one."""
    def parts(k, h):                              # h[p] = dim of type (p,k-p) for any integers p; parts of type (-r,r), r >= 1
        out = {}
        for p in h:
            for q in h:
                n = h[p] * h[q] if p != q else h[p] * (h[p] + (1 if k % 2 else -1)) // 2   # Sym^2 or exterior square
                r = k - p - q
                if p <= q and r > 0 and n: out[r] = out.get(r, 0) + n
        return out
    def dims(k, h):
        N = sum(h.values()); G = N * (N + 1) // 2 if k % 2 else N * (N - 1) // 2
        m = h.get(k // 2, 0) if k % 2 == 0 else 0
        V = sum(h[p]**2 for p in h if 2 * p > k) + m * (m - 1) // 2
        P = parts(k, h)
        assert 2 * sum(P.values()) == G - V       # half the real dimension of G(R)/V
        return sum(P.values()), P.get(1, 0)
    H = lambda *n: dict(enumerate(n))             # types with p, q >= 0
    assert parts(3, H(1, 1, 1, 1)) == {1: 2, 2: 1, 3: 1} and dims(3, H(1, 1, 1, 1)) == (4, 2)
    assert all(dims(1, H(g, g)) == (g * (g + 1) // 2,) * 2 for g in range(1, 7))
    assert all(dims(2, H(1, n, 1)) == (n, n) for n in range(0, 21))
    assert all(dims(2, H(2, n, 2)) == (2 * n + 1, 2 * n) for n in range(0, 9))
    # tempting but wrong: in weight one every direction is horizontal. The types (2,-1), (1,0), (0,1), (-1,2)
    # are the twist of weight three by (1,1), with 2 horizontal directions of 4, so p, q >= 0 is needed
    assert dims(1, {p - 1: 1 for p in range(4)}) == dims(3, H(1, 1, 1, 1)) == (4, 2)


def z23_1():
    """When the weakly admissible points of a Grassmannian are all admissible."""
    from math import gcd
    def polygons(n, d):
        """Break points of the concave polygons of degree 0 and rank n on or below min(j,d) - j d/n."""
        out = []
        def go(j, m, slope, br):
            if j == n:
                if m == 0: out.append(br)
                return
            for a in range(1, n - j + 1):
                for e in range(-n * a, n * a + 1):
                    if slope and e * slope[0] >= slope[1] * a: continue
                    J, M = j + a, m + e
                    if n * M <= n * min(J, d) - J * d and (J == n or M > 0): go(J, M, (a, e), br + [(J, M)] * (J < n))
        go(0, 0, None, [])
        return out
    def equal(n, d):                              # every nontrivial bundle has a break point on the bound
        return all(any(n * m == n * min(j, d) - j * d for j, m in br) for br in polygons(n, d) if br)
    for n in range(2, 8):
        for d in range(1, n):
            assert equal(n, d) == (d * (n - d) <= n)
            assert any(polygons(n, d)) == (d * (n - d) >= n)
    assert sorted(polygons(4, 2)) == sorted(polygons(5, 2)) == [[], [(2, 1)]]      # on the bound 1, below the bound 6/5
    # tempting but wrong: a simple isocrystal has no points that fail to be admissible
    assert gcd(5, 2) == 1 and not equal(5, 2)


def dg18_1():
    """The Fano fan is balanced, and the realizability determinant vanishes only in characteristic two."""
    L=[(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
    def e(S): return tuple(1 if i in S else 0 for i in range(7))
    def add(u,v): return tuple(a+b for a,b in zip(u,v))
    def on_ray(v,r):  # v lies in Z r + Z(1,...,1)
        return any(all(v[i]-k*r[i]-t==0 for i in range(7)) for k in range(-9,10) for t in range(-9,10))
    def balanced(lines):
        ok=True
        for l in lines:
            s=(0,)*7
            for p in l: s=add(s,e({p}))
            ok=ok and on_ray(s,e(set(l)))
        for p in range(7):
            s=(0,)*7
            for l in lines:
                if p in l: s=add(s,e(set(l)))
            ok=ok and on_ray(s,e({p}))
        return ok
    assert balanced(L)
    assert not balanced(L[:-1])
    m=[(1,1,0),(1,0,1),(0,1,1)]
    d=m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
    assert d==-2 and d%2==0 and d%3!=0


def dg03_1():
    """Boolean 2×2 matrices form an idempotent semiring with noncommutative multiplication."""
    from itertools import product
    M=[((a,b),(c,d)) for a,b,c,d in product((0,1),repeat=4)]
    add=lambda x,y: tuple(tuple(x[i][j]|y[i][j] for j in range(2)) for i in range(2))
    mul=lambda x,y: tuple(tuple(max(x[i][k]&y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    Z=((0,0),(0,0)); I=((1,0),(0,1))
    for x in M:
        assert add(x,x)==x and mul(x,I)==x==mul(I,x) and mul(x,Z)==Z==mul(Z,x)
        for y in M:
            for z in M:
                assert mul(x,add(y,z))==add(mul(x,y),mul(x,z)) and mul(add(x,y),z)==add(mul(x,z),mul(y,z))
                assert mul(mul(x,y),z)==mul(x,mul(y,z))
    E12=((0,1),(0,0)); E21=((0,0),(1,0))
    assert mul(E12,E21)==((1,0),(0,0)) and mul(E21,E12)==((0,0),(0,1))
    assert not all(mul(x,y)==mul(y,x) for x in M for y in M)


def st25_1():
    """Order of H₁ of Seifert manifolds over the sphere and Euler characteristics of the bases."""
    from fractions import Fraction as F
    from math import prod
    def det(M):
        M=[[F(x) for x in r] for r in M]; n=len(M); d=F(1)
        for i in range(n):
            j=next((r for r in range(i,n) if M[r][i]!=0),None)
            if j is None: return F(0)
            if j!=i: M[i],M[j]=M[j],M[i]; d=-d
            d*=M[i][i]
            for r in range(i+1,n):
                f=M[r][i]/M[i][i]; M[r]=[a-f*b for a,b in zip(M[r],M[i])]
        return d
    def H1(inv):  # base of genus 0: generators c_1..c_r and h
        r=len(inv)
        return abs(det([[a if j==i else 0 for j in range(r)]+[b] for i,(a,b) in enumerate(inv)]+[[1]*r+[0]]))
    e=lambda inv: -sum(F(b,a) for a,b in inv)
    P=((2,1),(3,1),(5,-4))
    assert H1(P)==1 and e(P)==F(-1,30) and H1(P)!=30
    assert H1(((2,1),(3,1),(5,1)))==31
    assert e(((2,1),(3,1),(7,-6)))==F(1,42) and H1(((2,1),(3,1),(7,-6)))==1
    for inv in (P,((2,1),(2,1),(3,-2)),((3,1),(3,1),(3,1)),((2,1),(3,-1))):
        assert H1(inv)==abs(e(inv))*prod(a for a,b in inv)
    chi=lambda o: 2-sum(1-F(1,a) for a in o)
    assert chi((2,3,5))==F(1,30) and chi((2,3,7))==F(-1,42)


def st14_1():
    """Q₈ × C₂ and the central product of Q₈ with C₄ both split over C₂ and are not isomorphic."""
    T={}
    for x in '1ijk': T[('1',x)]=(1,x); T[(x,'1')]=(1,x)
    for a,b,c in (('i','j','k'),('j','k','i'),('k','i','j')):
        T[(a,b)]=(1,c); T[(b,a)]=(-1,c); T[(a,a)]=(-1,'1')
    def qm(x,y):
        s,u=T[(x[1],y[1])]; return (x[0]*y[0]*s,u)
    Q=[(s,u) for s in (1,-1) for u in '1ijk']
    one=(1,'1')
    D=[(q,c) for q in Q for c in (0,1)]
    dm=lambda x,y:(qm(x[0],y[0]),(x[1]+y[1])%2)
    def norm(q,k):  # (q,k) ~ (-q,k+2) in the central product with C4
        k%=4
        return (q,k) if k<2 else ((-q[0],q[1]),k-2)
    C=[(q,k) for q in Q for k in (0,1)]
    cm=lambda x,y: norm(qm(x[0],y[0]),x[1]+y[1])
    assert all(cm(x,y) in C for x in C for y in C)
    inv=lambda G,m:[g for g in G if g!=(one,0) and m(g,g)==(one,0)]
    assert len(inv(D,dm))==3 and len(inv(C,cm))==7
    assert any(g[1]==1 for g in inv(D,dm)) and any(g[1]==1 for g in inv(C,cm))


def dg19_1():
    """Λ-maps from ℤ[t] to ℤ×ℤ outnumber the monoid maps, and t ↦ −t is no Λ-endomorphism."""
    from itertools import product
    lam=[(a,b) for a in range(-3,4) for b in range(-3,4) if all((a**p,b**p)==(a,b) for p in (2,3,5,7))]
    img={'0':(0,0),'1':(1,1),'e':(1,0)}  # t -> 0, 1 or e in N={0,1,e}, with e=(1,0) in Z x Z
    assert len(lam)==4 and len(img)==3 and (0,1) in lam and (0,1) not in img.values()
    def sq(a):
        r=[0]*(2*len(a)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(a): r[i+j]+=x*y
        return r
    def sub2(a):
        r=[0]*(2*len(a)-1)
        for i,x in enumerate(a): r[2*i]=x
        return r
    sols=[a for a in product(range(-2,3),repeat=3) if sq(list(a))==sub2(list(a))]
    assert sorted(sols)==sorted([(0,0,0),(1,0,0),(0,1,0),(0,0,1)])
    assert (0,-1,0) not in sols


def dc10_1():
    """Adding a null sequence of real numbers in pairs returns the sequence."""
    from fractions import Fraction as F
    def seq(K): return [F(1, 2**k) for k in range(K) for _ in range(2**k)]        # 2^k terms 2^-k for k < K
    def pairs(s): return [s[i] + s[i + 1] for i in range(0, len(s), 2)]
    for K in range(2, 11):
        s = seq(K)
        assert pairs(s[1:]) == seq(K - 1)                   # the terms after the first, added in pairs
        assert sum(s) - sum(seq(K - 1)) == 1                # so a sum that allows pairing has S = 1 + S
        assert set(s[2**(K - 1) - 1:]) == {F(1, 2**(K - 1))}    # the terms tend to 0
    assert sum(seq(10)) == 10                               # the partial sums are unbounded
    # tempting wrong versions: pairs from the first term on, and a summable sequence
    assert pairs(seq(5)[:-1])[:4] != seq(4)[:4]
    g = [F(1, 2**k) for k in range(13)]
    assert pairs(g[1:])[:3] != g[:3] and abs(sum(g) - 2) < F(1, 1000)


def dc20_1():
    """The loci of modules solid over T and over its inverse cover, one of them alone does not."""
    N = 8                                                   # power series in U and V, cut off at degree N in each
    def mul(p, q):
        r = {}
        for (a, b), x in p.items():
            for (c, d), y in q.items():
                if a + c < N and b + d < N: r[a + c, b + d] = r.get((a + c, b + d), 0) + x * y
        return {m: c for m, c in r.items() if c}
    one = {(0, 0): 1}
    geometric = {(n, n): 1 for n in range(N)}
    assert mul({(0, 0): 1, (1, 1): -1}, geometric) == one   # 1 - UV is a unit, so the product of the algebras is 0
    # tempting wrong version: the locus for T taken twice. The relation is V - W in Z[[V,W]]
    def diagonal(p):                                        # the ring map to Z[[V]] with W = V
        r = {}
        for (a, b), x in p.items(): r[a + b] = r.get(a + b, 0) + x
        return {n: c for n, c in r.items() if c}
    assert diagonal(one) == {0: 1} and diagonal({(1, 0): 1, (0, 1): -1}) == {}     # V - W goes to 0 and is no unit


def zd27_1():
    """The endomorphism algebra of a resolution of Z/2 and the sign in its differential."""
    delta = {-1: 2}                                         # C is Z --2--> Z in degrees -1 and 0
    def d(f, n, sign=True):                                 # f of degree n, stored as {i: number} for C^i to C^(i+n)
        s = -(-1) ** abs(n) if sign else -1
        g = {i: delta.get(i + n, 0) * f.get(i, 0) + s * f.get(i + 1, 0) * delta.get(i, 0)
             for i in (-1, 0) if i + n + 1 in (-1, 0)}
        return {i: x for i, x in g.items() if x}
    R = range(-6, 7)
    assert d({0: 1}, -1) == {-1: 2, 0: 2} and d({-1: 5, 0: 3}, 0) == {-1: 4}
    assert all(d(d({0: h}, -1), 0) == {} for h in R)        # d squared is 0
    assert [h for h in R if d({0: h}, -1) == {}] == [0]     # cohomology 0 in degree -1
    cocycles = [(a, b) for a in R for b in R if d({-1: a, 0: b}, 0) == {}]
    bounds = [d({0: h}, -1) for h in R]
    bounds = {(x.get(-1, 0), x.get(0, 0)) for x in bounds}
    assert cocycles == [(a, a) for a in R]
    assert all((z in bounds) == (z[0] % 2 == 0) for z in cocycles)                 # Z/2 in degree 0
    assert {d({-1: a, 0: b}, 0).get(-1, 0) for a in R for b in R} == set(range(-24, 25, 2))   # Z/2 in degree 1
    # tempting wrong version: the commutator with delta without the sign
    assert d(d({0: 1}, -1, False), 0, False) == {-1: -8}


def sx42_1():
    """Fibered categories against homotopy lifting, and the Euler numbers of an elliptic fibration."""
    def fibered(E, B, p):                                   # monotone map p of ordered sets of integers, seen as categories
        def cartesian(x, e): return x <= e and all(y <= x for y in E if y <= e and p[y] <= p[x])
        return all(any(p[x] == b and cartesian(x, e) for x in E) for e in E for b in B if b <= p[e])
    assert fibered([0], [0, 1], {0: 0})                     # a point at the start of an interval, no Serre fibration
    assert not fibered([1], [0, 1], {1: 1})                 # no arrow over 0 -> 1 ends at 1
    assert fibered([0, 1, 2, 3], [0, 1], {0: 0, 1: 0, 2: 1, 3: 1})
    for n in range(1, 30):                                  # lifts for the triangle 0 <= y <= x <= 1
        x = [(n * t * t + 3) % 17 / 16 for t in range(12)]
        y0 = x[0] / 2
        y = [min(y0, v) for v in x]
        assert y[0] == y0 and all(0 <= b <= a for a, b in zip(x, y))
    sphere, torus, nodal_cubic = 2, 0, 2 - 1
    assert (sphere - 12) * torus + 12 * nodal_cubic == 3 + 9    # the plane blown up in nine points
    # tempting wrong version: all fibers equal, as over a path-connected base for a Serre fibration
    assert sphere * torus != 3 + 9


def sx40_1():
    """The sheaf condition on finite sets for all functions and for constant functions."""
    from itertools import product, combinations
    def subsets(T): return [c for r in range(len(T) + 1) for c in combinations(T, r)]
    def functions(T): return [dict(zip(T, v)) for v in product((0, 1), repeat=len(T))]
    def constant(T): return [f for f in functions(T) if len(set(f.values())) <= 1]
    def restrict(f, U): return {t: f[t] for t in U}
    def sheaf(F, S):
        for T in subsets(S):
            for U in subsets(T):
                for V in subsets(T):
                    if set(U) | set(V) != set(T): continue
                    meet = [t for t in U if t in V]
                    glued = [(f, g) for f in F(U) for g in F(V) if restrict(f, meet) == restrict(g, meet)]
                    given = [(restrict(h, U), restrict(h, V)) for h in F(T)]
                    if len(glued) != len(given) or any(x not in given for x in glued): return False
        return True
    assert sheaf(functions, (0, 1, 2))
    # tempting wrong version: constant functions are preserved by restriction and do not glue
    assert not sheaf(constant, (0, 1))
    assert (len(functions((0, 1))), len(constant((0, 1)))) == (4, 2)


def md23_1():
    """Orbits of t·(x,y) = (tx,t⁻¹y) over 𝔽_q: q+2 classes, q points of the good moduli space, q classes on the
    part x ≠ 0."""
    for q in (2, 3, 5, 7, 11):
        orbits = {frozenset((t * x % q, pow(t, -1, q) * y % q) for t in range(1, q)) for x in range(q) for y in range(q)}
        value = lambda o: {x * y % q for x, y in o}
        assert all(len(value(o)) == 1 for o in orbits)  # c = xy is invariant
        assert len(orbits) == q + 2 and len({min(value(o)) for o in orbits}) == q
        null = [o for o in orbits if value(o) == {0}]
        assert len(null) == 3 and frozenset({(0, 0)}) in null
        fine = [o for o in orbits if all(x for x, y in o)]
        assert len(fine) == q and len({min(value(o)) for o in fine}) == q  # on x != 0 classes and points agree
        assert len(orbits) != q  # a good moduli space does not have the isomorphism classes as points


def cl23_1():
    """Covers of degree n of a circle: classes, automorphism groups and the weighted count."""
    from fractions import Fraction
    from itertools import permutations
    mul = lambda a, b: tuple(a[i] for i in b)
    inv = lambda a: tuple(sorted(range(len(a)), key=a.__getitem__))
    partitions = {1: 1, 2: 2, 3: 3, 4: 5}
    for n, p in partitions.items():
        G = list(permutations(range(n)))
        classes = {frozenset(mul(mul(h, g), inv(h)) for h in G) for g in G}
        aut = [sum(mul(h, min(c)) == mul(min(c), h) for h in G) for c in classes]
        assert len(classes) == p and sum(Fraction(1, a) for a in aut) == 1
        if n == 2:
            assert sorted(aut) == [2, 2]  # two double covers, each with two automorphisms
            assert len(classes) != 1  # a space with one point per class over a point would give one class


def cl18_1():
    """A gauge that removes t dx has degree j in x at tʲ, whatever the constants of integration, so none lies in
    k[[t]][x]."""
    from fractions import Fraction
    from itertools import product
    def gauge(constants):  # u = sum of u_j(x) t^j with u' + t u = 0 and u_0 = 1, so u_j' = -u_(j-1)
        u = [[Fraction(1)]]
        for c in constants:
            u.append([Fraction(c)] + [-a / (i + 1) for i, a in enumerate(u[-1])])
        return u
    def residue(u, order):  # terms t^a x^b of u' + t u with a < order
        out = {}
        for a, p in enumerate(u):
            for b, c in enumerate(p):
                for key, v in (((a, b - 1), b * c), ((a + 1, b), c)):
                    out[key] = out.get(key, 0) + v
        return {k for k, v in out.items() if v and k[0] < order}
    for n in range(1, 7):
        for constants in product((0, 1, -2), repeat=n - 1):
            u = gauge(constants)
            assert not residue(u, n)  # d + t dx is trivial over k[t]/(t^n)
            assert residue(u, n + 1)  # the same polynomial fails one order further
            assert [len(p) - 1 for p in u] == list(range(n)) and all(p[-1] for p in u)  # degree j at t^j


def md24_1():
    """Charge one for SU(n) on the round S⁴: virtual dimension 4n−n²+1, but five deformations for every n."""
    from collections import Counter
    from fractions import Fraction
    def spins(n):  # adjoint of SU(n) restricted to SU(2) in the first two coordinates
        w = [1, -1] + [0] * (n - 2)
        c = Counter(a - b for a in w for b in w)
        c[0] -= 1  # trace
        return {j: c[j] - c[j + 2] for j in (2, 1, 0) if c[j] - c[j + 2]}
    index = lambda j: 2 * Fraction(j * (j + 1) * (j + 2), 6) - (j + 1)  # h1 - h0 for the representation of dimension j+1
    assert [index(j) for j in (0, 1, 2)] == [-1, 0, 5]
    for n in range(2, 9):
        m = spins(n)
        assert sum(k * (j + 1) for j, k in m.items()) == n * n - 1
        s = sum(k * index(j) for j, k in m.items())
        h0 = m.get(0, 0)
        assert s == 4 * n - (n * n - 1) and h0 == (n - 2) ** 2 and s + h0 == 5
        assert (s == 5) == (n == 2)  # the virtual dimension is the true one only for SU(2)


def md25_1():
    """φ∧φ = 0 on an abelian surface: commuting pairs have four invariants, all pairs five."""
    from itertools import product
    q = 3
    M = list(product(range(q), repeat=4))
    def mul(a, b):
        return ((a[0] * b[0] + a[1] * b[2]) % q, (a[0] * b[1] + a[1] * b[3]) % q, (a[2] * b[0] + a[3] * b[2]) % q, (a[2] * b[1] + a[3] * b[3]) % q)
    tr = lambda a: (a[0] + a[3]) % q
    det = lambda a: (a[0] * a[3] - a[1] * a[2]) % q
    inv = lambda a, b: (tr(a), det(a), tr(b), det(b), tr(mul(a, b)))
    every, commuting = set(), set()
    count = 0
    for a in M:
        for b in M:
            every.add(inv(a, b))
            if mul(a, b) == mul(b, a):
                count += 1
                commuting.add(inv(a, b))
    assert count == q ** 6 + q ** 5 - q ** 3
    assert len(commuting) == q ** 4  # four parameters with the condition
    assert len(every) == q ** 5  # five without it


def am18_1():
    """The curves of Γ₁(13) and Γ₀(13) have genus 2 and 0."""
    from fractions import Fraction as F
    from math import gcd
    N = 13
    def curve(units):                      # units u with (x,y) ~ u(x,y)
        cls = lambda p: min(tuple(u*c % N for c in p) for u in units)
        X = {cls((x, y)) for x in range(N) for y in range(N) if gcd(gcd(x, y), N) == 1}
        S = lambda p: cls((p[1], -p[0]))
        T = lambda p: cls((p[0], p[0]+p[1]))
        e2, e3 = sum(S(p) == p for p in X), sum(S(T(p)) == p for p in X)
        seen, cusps = set(), 0
        for p in X:
            cusps += p not in seen
            while p not in seen:
                seen.add(p); p = T(p)
        return len(X), e2, e3, cusps, 1+F(len(X), 12)-F(e2, 4)-F(e3, 3)-F(cusps, 2)
    assert curve([1, N-1]) == (84, 0, 0, 12, 2)               # points up to sign
    assert curve(range(1, N)) == (14, 2, 2, 2, 0)             # cyclic subgroups
    assert curve([1])[0] == 168 and curve([1])[4] == 3 != 2   # P and -P not identified


def am19_1():
    """Totally positive units modulo squares, principal polarizations and the Euler number for ℚ(√5)."""
    from fractions import Fraction as F
    from math import isqrt
    def unit(D):                            # smallest unit (t+u√D)/2 > 1 and its norm
        u = 1
        while True:
            for s in (-1, 1):
                t = isqrt(max(D*u*u+4*s, 0))
                if t > 0 and t*t == D*u*u+4*s: return t, u, s
            u += 1
    index = lambda D: 1 if unit(D)[2] == -1 else 2      # GL2+(O) modulo SL2(O) and scalars
    assert index(5) == 1 and index(12) == 2
    # the generator 1/√D of the inverse different has negative norm: a totally positive one needs a unit of norm -1
    principal = lambda D: unit(D)[2] == -1
    assert principal(5) and not principal(12)           # wrong: principal polarizations for every F
    sigma = lambda n: sum(d for d in range(1, n+1) if n % d == 0)
    zeta = lambda D: F(1, 60)*sum(sigma((D-b*b)//4) for b in range(-D, D+1) if b*b < D and (b-D) % 2 == 0)
    assert zeta(5) == F(1, 30) and zeta(12) == F(1, 6)
    e = 2*zeta(5) + 2*F(1, 2) + 2*F(2, 3)
    assert e + 2*F(4, 5) == 4 and e.denominator != 1    # wrong: no fixed points of order 5


def sc15_1():
    """The explicit formula for the character of order four modulo 5."""
    from cmath import exp, log, pi
    chi = [0, 1, 1j, -1j, -1]                                    # modulo 5, chi(2) = i, odd
    def hurwitz(s, a, N=40):                                     # Euler-Maclaurin
        x = N+a
        return (sum((n+a)**-s for n in range(N)) + x**(1-s)/(s-1) + x**-s/2
                + s*x**(-s-1)/12 - s*(s+1)*(s+2)*x**(-s-3)/720)
    zeros = [-16.99590394, -14.11546427, -11.28289644, -9.44293113, -4.13290371,
             6.1835782, 8.45722917, 12.67494642, 14.82502557]
    assert max(abs(sum(chi[a]*hurwitz(.5+1j*t, a/5) for a in range(1, 5))) for t in zeros) < 1e-6
    def psi(z):                                                  # digamma function
        r = 0
        while z.real < 10: r -= 1/z; z += 1
        return r+log(z)-1/(2*z)-1/(12*z*z)+1/(120*z**4)
    h = lambda u: exp(-(u-.7)**2/(2*.35**2)).real                # Gaussian, center 0.7, width 0.35
    H = lambda t: .35*(2*pi)**.5*exp(.7j*t-(.35*t)**2/2)         # H(1/2+it)
    def primes(c):                                               # sum over prime powers n = p^m
        pairs = [(p**m, p) for p in (2, 3, 7, 11, 13, 17, 19, 23, 29) for m in range(1, 6)]
        return sum(log(p)*n**-.5*(c[n % 5]*h(log(n).real)+c[n % 5].conjugate()*h(-log(n).real)) for n, p in pairs)
    g = lambda t: (psi(.75+.5j*t)+psi(.75-.5j*t))/2-log(pi)
    right = h(0)*log(5)+sum(H(k/50)*g(k/50) for k in range(-1000, 1001))/100/pi
    gap = lambda value: abs(sum(map(H, zeros))-value)
    assert gap(right-primes(chi)) < 1e-5
    assert gap(right-primes([complex(c).conjugate() for c in chi])) > .3        # wrong: character inverted
    assert gap(right-h(0)*log(5)-primes(chi)) > .2                              # wrong: conductor left out


def sx52_1():
    """The constant 7/8 in the mean count of the zeros of ζ below height 100."""
    from cmath import exp, log, pi
    def zeta(s, N=60):                                      # Euler-Maclaurin
        return (sum(n**-s for n in range(1, N)) + N**(1-s)/(s-1) + N**-s/2
                + s*N**(-s-1)/12 - s*(s+1)*(s+2)*N**(-s-3)/720)
    theta = lambda t: t/2*log(t/(2*pi)).real - t/2 - pi/8 + 1/(48*t)
    hardy = lambda t: (exp(1j*theta(t))*zeta(.5+1j*t)).real
    grid = [10+k/20 for k in range(1801)]                   # no zero lies below 10
    val = [hardy(t) for t in grid]
    zeros = [t for t, a, b in zip(grid, val, val[1:]) if a*b < 0]
    assert len(zeros) == 29
    def states(T, constant, cell=2*pi):                     # area of xp <= T over the cutoff, divided by 2 pi
        return T/(2*pi)*(log(T/cell).real-1)+constant
    mean = lambda c: sum(sum(z < T for z in zeros)-states(T, c) for T in grid)/len(grid)
    assert abs(mean(7/8)) < .01
    assert abs(mean(1)) > .1                                # wrong: the bare area without the phase
    assert abs(states(100, 7/8)-29) < .01
    assert states(100, 1/(2*pi), 1) > 57                    # wrong: cutoff with product hbar


def li07_1():
    """The kernel for four marked points gives commuting operators."""
    from fractions import Fraction as F
    import random
    random.seed(5)
    def f(t, x, y, z, s=1): return (x*y+y*z+z*x-t)**2 + s*4*x*y*z*(1+t-x-y-z)
    def quad(t, x, y, s):                             # coefficients of f in its last variable
        a, b, c = (f(t, x, y, F(k), s) for k in range(3))
        return a, b-a-(c-2*b+a)/2, (c-2*b+a)/2
    def invariants(p, q):                             # I and J of the quartic p*q
        e, d, c, b, a = [sum(p[i]*q[k-i] for i in range(3) if 0 <= k-i < 3) for k in range(5)]
        b, c, d = b/4, c/6, d/4
        return a*e-4*b*d+3*c*c, a*c*e+2*b*c*d-c**3-a*d*d-b*b*e
    def same(t, x, u, y, z, s):                       # the kernels of H_x H_u and H_u H_x
        return invariants(quad(t, x, y, s), quad(t, u, z, s)) == invariants(quad(t, u, y, s), quad(t, x, z, s))
    right = wrong = 0
    for _ in range(100):
        t, x, u, y, z = (F(random.randint(-9, 9), random.randint(1, 7)) for _ in range(5))
        a, b, c = z-t, x*y+t-z*(x+y), x*y*(z-1)       # z(s-x)(s-y)-(ts-xy)(s-1) as polynomial in s
        assert b*b-4*a*c == f(t, x, y, z)
        c0, c1, c2 = quad(t, x, y, 1)
        assert c1*c1-4*c0*c2 == 16*x*(x-1)*(x-t)*y*(y-1)*(y-t)
        right += same(t, x, u, y, z, 1)
        wrong += same(t, x, u, y, z, -1)              # the sign of the cubic term exchanged
    assert right == 100 and wrong < 20


def nq15_1():
    """The relations of the Podleś spheres hold inside quantum SU(2) for every parameter."""
    from fractions import Fraction as F
    q = F(1, 3)      # a, A = a*, c, C = c* act on vectors f_k z^e, which are orthogonal and not normalized
    OP = {'a': lambda k, e: (k - 1, e, 1 - q**(2*k)), 'A': lambda k, e: (k + 1, e, F(1)),
          'c': lambda k, e: (k, e + 1, q**k), 'C': lambda k, e: (k, e - 1, q**k)}
    def act(p, k):
        out = {}
        for x, w in p:
            n, e = k, 0
            for letter in reversed(w):
                n, e, y = OP[letter](n, e); x *= y
            out[n, e] = out.get((n, e), 0) + x
        return {m: v for m, v in out.items() if v}
    def mul(p, r): return [(x*y, u + w) for x, u in p for y, w in r]
    def sc(t, p): return [(t*x, w) for x, w in p]
    def star(p): return [(x, w[::-1].swapcase()) for x, w in p]
    def same(p, r): return all(act(p, k) == act(r, k) for k in range(6))
    one = [(F(1), '')]
    for s in (F(0), F(5, 7), F(3)):                             # s is the square root of kappa
        A, B = [(F(1), 'Cc'), (s/q, 'ac'), (s/q, 'CA')], [(F(1), 'aC'), (s, 'aa'), (-s*q, 'CC')]
        assert same(A, star(A)) and same(mul(B, A), sc(q*q, mul(A, B)))
        assert same(mul(star(B), B), A + sc(-1, mul(A, A)) + sc(s*s, one))
        assert same(mul(B, star(B)), sc(q*q, A) + sc(-q**4, mul(A, A)) + sc(s*s, one))
        assert not same(mul(B, A), sc(q, mul(A, B)))            # q in place of q^2 is wrong
        assert s == 0 or not same(mul(star(B), B), A + sc(-1, mul(A, A)))      # and so is leaving out kappa


def nq25_1():
    """The first Chern chain vanishes for three phases, also in a quotient, and does not vanish for quantum SU(2)."""
    from itertools import product
    E = (0, 1)
    T = [((1, 0), (0, 1)), ((0, 1j), (1j, 0)), ((0, 1), (-1, 0)), ((1j, 0), (0, -1j))]      # 1 and i times the Pauli matrices
    def mul(a, b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in E) for j in E) for i in E)
    def star(a): return tuple(tuple(complex(a[j][i]).conjugate() for j in E) for i in E)
    def chain(phase, n, use=4):
        """Largest coefficient of U(x)U*(x)U... minus U*(x)U(x)U*... with n factors, for U = sum phase[j] T[j] x_j over j < use."""
        M = [tuple(tuple(phase[j]*x for x in row) for row in T[j]) for j in range(use)]
        best = 0
        for w in product(range(use), repeat=n):
            v = []
            for start in E:
                m = T[0]
                for place, j in enumerate(w): m = mul(m, M[j] if place % 2 == start else star(M[j]))
                v.append(m[0][0] + m[1][1])
            best = max(best, abs(v[0] - v[1]))
        return best
    general, toric = (65, 63 + 16j, 33 + 56j, 25 + 60j), (65, 63 + 16j, 63 + 16j, 65)         # 65 times phases, exact in floats
    assert chain(general, 2) == 0 and chain(general, 4) > 0
    assert chain(toric, 2) == 0 and chain(toric, 4) > 0 and chain(toric, 4, 3) > 0            # x_3 = 0 keeps the top chain
    assert chain((1, 1j, 1, 1), 4) == 0 == chain((1, 1, 1, 1), 4, 3)      # the excluded phases, and x_3 = 0 in the classical S^3
    q, out = 0.5, {}                                          # SU_q(2) with rows (a, -q c*), (c, a*), capitals are adjoints
    for letter, x in (('a', 1), ('C', -q), ('c', 1), ('A', 1)):
        for pair, y in (((letter, letter.swapcase()), x*x), ((letter.swapcase(), letter), -x*x)): out[pair] = out.get(pair, 0) + y
    assert out['a', 'A'] == 0 and out['C', 'c'] == q*q - 1 == -out['c', 'C'] != 0          # its chain does not vanish


def nq26_1():
    """The representation of the q-deformed spheres satisfies the relations."""
    from fractions import Fraction as F
    from itertools import product
    q = F(1, 2)
    def z(j, n, v, star=False):                 # v maps (k, e) to a coefficient; the last generator is q^(k1+k2+...) times a phase
        out = {}
        for (k, e), x in v.items():
            x = x * q**sum(k[:j]); d = -1 if star else 1
            if j == n - 1: out[k, e + d] = x
            elif not star: out[k[:j] + (k[j] + 1,) + k[j+1:], e] = x
            elif k[j]: out[k[:j] + (k[j] - 1,) + k[j+1:], e] = x * (1 - q**(2*k[j]))
        return out
    def add(*terms):
        out = {}
        for c, v in terms:
            for m, x in v.items(): out[m] = out.get(m, 0) + c*x
        return {m: x for m, x in out.items() if x}
    for n in (2, 3, 4):
        for k in product(range(3), repeat=n - 1):
            v = {(k, 0): F(1)}
            zz = [z(j, n, z(j, n, v, True)) for j in range(n)]                                # z_j z_j* v
            assert add(*[(1, w) for w in zz]) == v                                            # the sum is 1
            for i in range(n):
                assert add((1, z(i, n, z(i, n, v), True)), (-1, zz[i])) == add(*[(1 - q*q, w) for w in zz[i+1:]])
                assert all(add((1, z(j, n, z(i, n, v)))) == add((q, z(i, n, z(j, n, v)))) for j in range(i + 1, n))
            assert add((1, z(0, n, z(0, n, v), True)), (-1, zz[0])) != {}                      # a sum over j < i would give 0


def nq28_1():
    """The orientation cycle of the quantum torus needs the matching phases."""
    from itertools import permutations
    def boundary(d, matching):
        t = lambda i, j: (7*i + 3*j + 1)*(i < j) - (7*j + 3*i + 1)*(j < i)      # U_i U_j = exp(i t(i,j)) U_j U_i
        def mul(a, b):                                                          # (phase, exponents) of ordered monomials
            return (a[0] + b[0] + sum(a[1][i]*b[1][j]*t(i, j) for i in range(d) for j in range(i)),
                    tuple(x + y for x, y in zip(a[1], b[1])))
        U = [(0, tuple(int(i == j) for i in range(d))) for j in range(d)]
        out = {}
        for s in permutations(range(d)):
            w = (0, (0,)*d)
            for j in (s if matching else range(d)): w = mul(w, U[j])
            minus = tuple(-x for x in w[1])
            c = [(-mul((0, minus), w)[0], minus)] + [U[j] for j in s]           # the inverse of w, then the generators
            sign = (-1)**sum(s[i] > s[j] for i in range(d) for j in range(i + 1, d))
            for i in range(d + 1):
                face = c[:i] + [mul(c[i], c[i + 1])] + c[i + 2:] if i < d else [mul(c[d], c[0])] + c[1:d]
                key = (sum(x[0] for x in face), tuple(x[1] for x in face))
                out[key] = out.get(key, 0) + sign*(-1)**i
        return [x for x in out.values() if x]
    assert all(boundary(d, True) == [] for d in (2, 3, 4))
    assert boundary(2, False) != [] and boundary(3, False) != []                # one coefficient for all orders is no cycle


def nq21_1():
    """The antipode of the algebra of Sweedler has order four."""
    def mul(u, v):                            # basis g^i x^j with g^2 = 1, x^2 = 0, x g = -g x
        out = {}
        for (i, j), a in u.items():
            for (k, l), b in v.items():
                if j + l < 2:
                    m = ((i + k) % 2, j + l); out[m] = out.get(m, 0) + a*b*(-1)**(j*k)
        return {m: c for m, c in out.items() if c}
    one, g, x, gx = (0, 0), (1, 0), (0, 1), (1, 1)
    D = {one: [(one, one)], g: [(g, g)], x: [(x, one), (g, x)], gx: [(gx, g), (one, gx)]}
    eps = {one: 1, g: 1, x: 0, gx: 0}
    def is_antipode(S):
        for h, terms in D.items():
            for left in (True, False):
                out = {}
                for p, r in terms:
                    for m, c in (mul(S[p], {r: 1}) if left else mul({p: 1}, S[r])).items(): out[m] = out.get(m, 0) + c
                if {m: c for m, c in out.items() if c} != ({one: 1} if eps[h] else {}): return False
        return True
    S = {one: {one: 1}, g: {g: 1}, x: {gx: -1}, gx: {x: 1}}
    assert is_antipode(S)
    assert not is_antipode({one: {one: 1}, g: {g: 1}, x: {x: -1}, gx: {gx: 1}})        # S(x) = -x as in enveloping algebras fails
    twice = {h: {m: c*d for k, c in S[h].items() for m, d in S[k].items()} for h in S}
    assert twice[x] == {x: -1} and twice[g] == {g: 1} and twice != {h: {h: 1} for h in S}


def nq31_1():
    """Serre duality on hypersurfaces singles out the degree m+1."""
    from fractions import Fraction as F
    def c(t, n):
        p = F(1)
        for i in range(n):
            p = p * (t - i) / (i + 1)
        return p
    def P(m, d, t):  # Euler characteristic of O(t) on a hypersurface of degree d in projective m-space
        return c(F(t) + m, m) - c(F(t) + m - d, m)
    def parity(m, d):
        v = range(-7, 8)
        if all(P(m, d, -t) == P(m, d, t) for t in v):
            return 1
        return -1 if all(P(m, d, -t) == -P(m, d, t) for t in v) else 0
    for m in range(2, 6):
        for d in range(1, 8):
            assert (parity(m, d) == (-1) ** (m - 1)) == (d == m + 1)
    assert all(P(4, 5, t) == F(5 * t**3 + 25 * t, 6) for t in range(-5, 6))
    assert all(P(3, 4, t) == 2 * t * t + 2 for t in range(-5, 6))
    assert parity(4, 4) == 0 and parity(4, 5) != 1


def nq33_1():
    """Matrix sizes and trace of the AF algebra of Penrose tilings."""
    from itertools import product
    def count(length, ban=True):
        w = [''.join(p) for p in product('01', repeat=length)]
        w = [x for x in w if not (ban and '11' in x)]
        return sum(x[-1] == '0' for x in w), sum(x[-1] == '1' for x in w)
    assert [count(n + 1) for n in range(4)] == [(1, 1), (2, 1), (3, 2), (5, 3)]
    assert [a * a + b * b for a, b in (count(n + 1) for n in range(4))] == [2, 5, 13, 34]
    def power(n):  # phi to the power -n as p + q*phi, with 1/phi = phi - 1
        p, q = 1, 0
        for _ in range(n):
            p, q = q - p, p
        return p, q
    def trace_of_unit(n, ban=True):
        (a, b), u, v = count(n + 1, ban), power(n + 1), power(n + 2)
        return a * u[0] + b * v[0], a * u[1] + b * v[1]
    assert all(trace_of_unit(n) == (1, 0) for n in range(9))
    assert all(trace_of_unit(n, ban=False) != (1, 0) for n in range(1, 9))


def nq30_1():
    """Convolution on the line with two origins."""
    def mul(a, b):  # (F, u, v): polynomial F on the line, values u, v at the two origins, F(0) = u + v
        (F, u, v), (G, x, y) = a, b
        H = [0] * (len(F) + len(G) - 1)
        for i, s in enumerate(F):
            for j, t in enumerate(G):
                H[i + j] += s * t
        return H, u * x + v * y, u * y + v * x
    def inside(a):
        return a[0][0] == a[1] + a[2]
    a, b = ([3, 1, 2], 1, 2), ([-1, 5], 4, -5)
    assert inside(a) and inside(b) and inside(mul(a, b))
    assert mul(a, b)[1] - mul(a, b)[2] == (a[1] - a[2]) * (b[1] - b[2])
    def continuous(a):
        return a[0][0] == a[1] == a[2]
    c = ([1, 7], 1, 1)
    assert continuous(c) and not continuous(mul(c, c))


def nq34_1():
    """The relation of the quantum disc and the count of automorphic forms."""
    from fractions import Fraction as F
    def sides(p, q, mu):  # values of both sides if z*z and zz* have the values p and q
        return p - q, mu * (1 - p) * (1 - q)
    for r in (F(3, 2), F(2), F(7, 3), F(4), F(11)):
        for n in range(8):
            left, right = sides(F(n + 1) / (n + r), F(n) / (n + r - 1), 1 / (r - 1))
            assert left == right
    assert sides(1, 0, F(1, 3)) == (1, 0)  # the unweighted shift fails on the first vector
    def forms(g, r):  # trivial character, even r, line bundle of degree r(g-1)
        return g if r == 2 else r * (g - 1) + 1 - g
    assert all(forms(g, r) == (r - 1) * (g - 1) for g in range(2, 6) for r in (4, 6, 8))
    assert forms(2, 4) == 3 and forms(2, 2) == 2 != (2 - 1) * (2 - 1)


def nq32_1():
    """The Serre functor of graded factorizations of x^d."""
    def times(A, B):
        return [[sum(x * y for x, y in zip(row, col)) for col in zip(*B)] for row in A]
    def serre(m):  # on K_0 of the quiver with m vertices in a line
        upper = [[int(i <= j) for j in range(m)] for i in range(m)]
        inverse = [[int(i == j) - int(j == i + 1) for j in range(m)] for i in range(m)]
        return times(inverse, [list(c) for c in zip(*upper)])
    def power(A, e):
        P = [[int(i == j) for j in range(len(A))] for i in range(len(A))]
        for _ in range(e):
            P = times(P, A)
        return P
    for d in range(2, 9):
        sign = (-1) ** (d - 2)
        assert power(serre(d - 1), d) == [[sign * int(i == j) for j in range(d - 1)] for i in range(d - 1)]
    assert serre(2) not in ([[1, 0], [0, 1]], [[-1, 0], [0, -1]])  # x^3 has no integral dimension


def os22_1():
    """Modular homomorphism and KMS condition for permutations of three weighted points."""
    from fractions import Fraction as F
    from itertools import permutations, product
    S3 = list(permutations(range(3)))
    mul = lambda g, h: tuple(g[h[i]] for i in range(3))
    inv = lambda g: tuple(sorted(range(3), key=lambda i: g[i]))
    mu = [F(1, 2), F(1, 3), F(1, 6)]
    arrows = [(g, x) for g in S3 for x in range(3)]           # (g,x) goes from x to g(x)
    s, r = (lambda a: a[1]), (lambda a: a[0][a[1]])
    delta = {a: mu[r(a)] / mu[s(a)] for a in arrows}          # density of nu against its image under inversion
    for a, b in product(arrows, repeat=2):
        if s(a) == r(b):
            assert delta[(mul(a[0], b[0]), b[1])] == delta[a] * delta[b]
    assert all(delta[a] == 1 for a in arrows if r(a) == s(a)) and set(delta.values()) != {1}
    def conv(f, g):                                           # sum of f(b) g(b^-1 a) over the arrows b with r(b) = r(a)
        return {a: sum(f[b] * g[(mul(inv(b[0]), a[0]), a[1])] for b in arrows if r(b) == r(a)) for a in arrows}
    phi = lambda f: sum(f[((0, 1, 2), x)] * mu[x] for x in range(3))
    f = {a: F(i * i % 7 - 3) for i, a in enumerate(arrows)}
    g = {a: F(i * 5 % 11 - 4) for i, a in enumerate(arrows)}
    right = {a: delta[a] * f[a] for a in arrows}              # the flow delta^(it) f at t = -i
    wrong = {a: f[a] / delta[a] for a in arrows}
    assert phi(conv(f, g)) == phi(conv(g, right)) != phi(conv(g, wrong))
    assert phi(conv(f, g)) != phi(conv(g, f))                 # no trace, since mu is not invariant


def os23_1():
    """Periodicity map on the trace of 2 by 2 matrices and the factor m!."""
    from fractions import Fraction as F
    from itertools import product
    from math import factorial
    mul = lambda a, b: tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    def d(j, x):                                              # faces of (a0,...,am), the last one is (am a0, a1, ...)
        m = len(x) - 1
        return x[:j] + (mul(x[j], x[j + 1]),) + x[j + 2:] if j < m else (mul(x[m], x[0]),) + x[1:m]
    def S(phi):
        return lambda *x: -sum((-1) ** (i + j) * phi(*d(i, d(j, x))) for j in range(len(x)) for i in range(j))
    def b(phi):
        return lambda *x: sum((-1) ** j * phi(*d(j, x)) for j in range(len(x)))
    tr = lambda a: a[0][0] + a[1][1]
    phi = S(tr)
    E = [tuple(tuple(int((i, j) == (p, q)) for j in range(2)) for i in range(2)) for p in range(2) for q in range(2)]
    assert all(phi(z, x, y) == phi(x, y, z) for x, y, z in product(E, repeat=3))        # cyclic in degree two
    assert all(b(phi)(*x) == 0 for x in product(E, repeat=4))                            # and a cocycle
    assert phi(E[0], E[0], E[0]) == 1 and phi(E[1], E[2], E[0]) == 1
    e, tau = ((3, -2), (3, -2)), tr                                                      # an idempotent of rank one
    assert mul(e, e) == e
    for m in range(4):
        v = tau(*[e] * (2 * m + 1))
        assert F(v, factorial(m)) == 1 and (m < 2 or v != 1)                             # without 1/m! the value changes
        tau = S(tau)


def os24_1():
    """Crossing ℂ² and ℂ with ℤ/2 and then with the dual action."""
    from itertools import product
    def crossed(mult, n, act):            # algebra on basis 0..n-1, act[g][i] = (sign, index) for g in Z/2
        def m(p, q):                      # (a, r)(b, t) = (a act_r(b), r + t)
            (a, r), (b, t) = p, q
            c, j = act[r][b]
            return {(k, (r + t) % 2): c * v for k, v in mult(a, j).items()}
        B = [(a, r) for a in range(n) for r in (0, 1)]
        return lambda i, j: {B.index(k): v for k, v in m(B[i], B[j]).items()}, B
    def center(mult, n):                  # n minus the rank of x -> (x e_j - e_j x) for all j, over the field with 10007 elements
        p, rank, rows = 10007, 0, [[0] * n for _ in range(n * n)]
        for i, j in product(range(n), repeat=2):
            for k, v in [*mult(i, j).items(), *((k, -v) for k, v in mult(j, i).items())]: rows[j * n + k][i] += v
        for c in range(n):
            piv = next((q for q in rows[rank:] if q[c] % p), None)
            if piv is None: continue
            rows.remove(piv); rows.insert(rank, [x * pow(piv[c], -1, p) % p for x in piv]); rank += 1
            for q in rows[rank:]: q[:] = [(x - q[c] * y) % p for x, y in zip(q, rows[rank - 1])]
        return n - rank
    def chain(n, act, sign):              # centers of A = functions on n points, of A x Z/2 and of the second crossing
        B1, b1 = crossed(lambda i, j: {i: 1} if i == j else {}, n, act)
        B2, b2 = crossed(B1, 2 * n, [[(1, i) for i in range(2 * n)], [(sign ** r, i) for i, (a, r) in enumerate(b1)]])
        return n, center(B1, 2 * n), center(B2, 4 * n)
    assert chain(2, [[(1, 0), (1, 1)], [(1, 1), (1, 0)]], -1) == (2, 1, 2)            # C^2, M_2, then M_2 + M_2
    assert [chain(1, [[(1, 0)]] * 2, s) for s in (-1, 1)] == [(1, 2, 1), (1, 2, 4)]   # C, C^2, then M_2, or C^4 if the second action is trivial


def os08_1():
    """Conway–Sloane lattices with equal theta series and different angles."""
    from collections import Counter
    from itertools import product
    from math import isqrt
    w, bound = (1, 7, 13, 19), 12 * 60
    def vectors(e):                       # all v of the lattice with 12 q(v) <= bound, complete since 12 q(v) = sum w_i v_i^2
        M = [(3 * e, -1, -1, -1), (1, 3 * e, -1, 1), (1, 1, 3 * e, -1), (1, -1, 1, 3 * e)]
        assert all(sum(a * b for a, b in zip(M[i], M[j])) == 12 * (i == j) for i in range(4) for j in range(4))
        out = []                          # M is orthogonal up to the factor 12, so v lies in the row lattice if all products are 0 mod 12
        for v in product(*(range(-isqrt(bound // c), isqrt(bound // c) + 1) for c in w)):
            n = sum(c * x * x for c, x in zip(w, v))
            if 0 < n <= bound and all(sum(a * b for a, b in zip(m, v)) % 12 == 0 for m in M): out.append((n, v))
        return sorted(out)
    P, Q = vectors(1), vectors(-1)
    theta = [Counter(n for n, v in L) for L in (P, Q)]
    assert theta[0] == theta[1] and len(P) > 300            # equal numbers of vectors of every length up to the bound
    def angles(L, k):
        return Counter((n, m, abs(sum(c * x * y for c, x, y in zip(w, u, v)))) for n, u in L[:k] for m, v in L[:k])
    assert P[39][0] < P[40][0] and Q[39][0] < Q[40][0]      # the first 40 vectors are full shells
    assert angles(P, 40) != angles(Q, 40)                   # an isometry would keep these numbers, so the tori are not isometric


def os08_2():
    """Sunada subgroups that are not conjugate."""
    from collections import Counter
    from itertools import product
    G = list(product((1, 3, 5, 7), range(8)))                # x -> ax + b on Z/8
    mul = lambda g, h: (g[0] * h[0] % 8, (g[0] * h[1] + g[1]) % 8)
    inv = {g: h for g in G for h in G if mul(g, h) == (1, 0)}
    conj = lambda g, h: mul(mul(g, h), inv[g])
    H1 = {(1, 0), (3, 0), (5, 0), (7, 0)}
    H2 = {(1, 0), (3, 4), (5, 4), (7, 0)}
    assert all(mul(x, y) in H for H in (H1, H2) for x in H for y in H)
    cls = {h: min(conj(g, h) for g in G) for h in G}
    assert Counter(cls[h] for h in H1) == Counter(cls[h] for h in H2)   # equally many elements in every conjugacy class
    assert all({conj(g, h) for h in H1} != H2 for g in G)               # and yet the subgroups are not conjugate


def dy02_1():
    """A positive roof with convergent sums gives a quotient that is not Hausdorff."""
    from fractions import Fraction as F

    def image(x, y, n):
        "sum S_n of r = x^2+y^2 along n steps of f(x,y) = (2x,y/2), and the end point"
        s = F(0)
        for _ in range(n):
            s, x, y = s + x*x + y*y, 2*x, y/2
        return s, (x, y)

    # the points ((2^-n,1),0) tend to ((0,1),0), their n-th images to ((1,0),-5/3)
    for n in range(1, 30):
        s, end = image(F(1, 2**n), F(1), n)
        assert end == (1, F(1, 2**n)) and s == F(5, 3)*(1 - F(1, 4**n))
    # the orbit of (0,1) has total roof 4/3, so the time 2 is never reached
    assert all(image(F(0), F(1), n)[0] == F(4, 3)*(1 - F(1, 4**n)) for n in range(40))
    # tempting: for every positive roof only finitely many images meet a bounded time interval
    assert sum(image(F(1, 2**n), F(1), n)[0] <= 2 for n in range(1, 30)) == 29
    # with a roof bounded below by 1/10 this holds
    assert [n for n in range(1, 60) if n*F(1, 10) <= 2] == list(range(1, 21))


def dy04_1():
    """Solenoids of circles are classified by the total exponents of all primes."""
    from fractions import Fraction as F
    from math import inf, prod
    def exponents(first, period):
        "total exponent of each prime for the degrees first, then period repeated forever"
        out = {}
        for n, forever in ((prod(first), False), (prod(period), True)):
            p = 2
            while n > 1:
                while n % p == 0:
                    out[p] = inf if forever else out.get(p, 0) + 1
                    n //= p
                p += 1
        return out
    def same(s, t):
        a, b = exponents(*s), exponents(*t)
        pairs = [(a.get(p, 0), b.get(p, 0)) for p in set(a) | set(b)]
        return all(x == y or inf not in (x, y) for x, y in pairs)

    assert same(([], [2, 3]), ([], [6])) and same(([], [4]), ([], [2])) and same(([3], [2]), ([], [2]))
    assert not same(([], [2]), ([], [3])) and not same(([], [2]), ([], [2, 3]))
    # tempting: compare only which primes divide some degree. It separates 3,2,2,... from 2,2,2,...
    assert set(exponents([3], [2])) != set(exponents([], [2]))
    # multiplication by 3 maps the fractions a/(3*2^j) onto the fractions a/2^j
    assert {3*F(a, 3*2**5) for a in range(97)} == {F(a, 2**5) for a in range(97)}


def dy23_1():
    """Expansion alone does not make the inverse limit a disk times a Cantor set."""
    def ends(sub, steps=12):
        "numbers of outgoing and incoming arcs at the vertex that survive after each step"
        out, into, counts = set(sub), set(sub), []
        for _ in range(steps):
            out, into = {sub[x][0] for x in out}, {sub[x][-1] for x in into}
            counts.append((len(out), len(into)))
        return counts

    def length(sub, k):
        words = {x: x for x in sub}
        for _ in range(k):
            words = {x: ''.join(sub[c] for c in w) for x, w in words.items()}
        return min(map(len, words.values()))

    s, fib = {'a': 'aab', 'b': 'ab'}, {'a': 'ab', 'b': 'a'}
    assert length(s, 10) > 80 and length(fib, 10) > 80          # both maps expand
    assert ends(s)[0] == (1, 1)                                  # s flattens at once
    assert set(ends(fib)) == {(1, 2)}                            # two arcs enter the vertex forever
    M = [[s[x].count(y) for y in 'ab'] for x in 'ab']
    assert M == [[2, 1], [1, 1]] and M[0][0]*M[1][1] - M[0][1]*M[1][0] == 1   # H^1 is Z^2, of rank two


def dy24_1():
    """Golden mean shift, even shift, and two shifts with equal periodic counts."""
    from itertools import product
    from math import gcd
    words = lambda ok, n: {w for w in map(''.join, product('01', repeat=n)) if ok(w)}
    golden = lambda w: '11' not in w
    even = lambda w: all(len(z) % 2 == 0 for z in w.split('1')[1:-1])
    code = lambda w: ''.join('1' if w[i:i+2] == '00' else '0' for i in range(len(w) - 1))
    assert [len(words(golden, n)) for n in range(1, 6)] == [2, 3, 5, 8, 13]
    assert [len(words(even, n)) for n in range(1, 6)] == [2, 4, 7, 12, 20]
    assert all({code(w) for w in words(golden, n + 1)} == words(even, n) for n in range(1, 9))
    # tempting: a sofic shift is given by finitely many forbidden words
    for m in (3, 5, 7, 9):
        assert even('1' + '0'*m) and even('0'*m + '1') and not even('1' + '0'*m + '1')
    mul = lambda A, B: [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    M, N = [[3, 4], [1, 3]], [[3, 2], [2, 3]]
    P, Q = M, N
    for n in range(1, 9):
        assert P[0][0] + P[1][1] == Q[0][0] + Q[1][1] == 5**n + 1
        P, Q = mul(P, M), mul(Q, N)
    # tempting: equal counts for all n give conjugate shifts. The first invariant factors of 1-M and 1-N differ
    factor = lambda A: gcd(*(abs((i == j) - A[i][j]) for i in (0, 1) for j in (0, 1)))
    assert (factor(M), factor(N)) == (1, 2)
    S, R = [[1, 0], [1, 0], [0, 1]], [[1, 0, 1], [0, 1, 1]]
    assert [[sum(c) for c in zip(*A)] for A in (mul(R, S), mul(S, R))] == [[2, 2], [2, 1, 3]]


def dy25_1():
    """Rotation of loops is not differentiable in H¹."""
    from fractions import Fraction as F
    m = 360                                                  # 2m cells of length 1/m, circle of length 2
    tent = [1 if i < m else -1 for i in range(2*m)]          # derivative of the tent function, an H^1 loop
    smoother = [F(min(i, 2*m - i), m) for i in range(2*m)]   # derivative of an H^2 loop, up to a constant

    def quotient(d, s):
        "squared L^2 norm of (d(x+t)-d(x))/t for t = s/m and a function d that is constant on cells"
        t = F(s, m)
        return sum((d[(i + s) % (2*m)] - d[i])**2 for i in range(2*m))*F(1, m)/t**2

    for s in (1, 2, 5, 12, 60):
        assert quotient(tent, s) == 8/F(s, m)
        assert quotient(smoother, s) <= 2
    # tempting: rotations act smoothly on H^1 loops as they do on smooth loops, so the quotients stay bounded
    assert quotient(tent, 1) == 2880


def ma01_1():
    """Two different finite étale schemes with isomorphic Artin motives."""
    # Gal(Q(zeta8)/Q) = (Z/8)^x acts on exponents of zeta8. Each field is the orbit algebra of the stabilizer of its generator.
    V = (1, 3, 5, 7)
    generator = {'zeta8': {1}, 'i': {2}, 'sqrt2': {1, 7}, 'sqrt-2': {1, 3}, 'Q': {0}}
    H = {n: [a for a in V if {a * e % 8 for e in g} == g] for n, g in generator.items()}
    def character(fields):                          # trace of each group element on the functions on all embeddings
        return [sum(len(V) // len(H[n]) for n in fields if g in H[n]) for g in V]
    left, right = ('zeta8', 'Q', 'Q'), ('i', 'sqrt2', 'sqrt-2')
    assert character(left) == character(right) == [6, 2, 2, 2]
    degrees = [sorted(len(V) // len(H[n]) for n in fields) for fields in (left, right)]
    assert degrees == [[1, 1, 4], [2, 2, 2]]        # the schemes are not isomorphic
    assert character(('i', 'i', 'i')) != character(right)   # equal degrees alone do not give isomorphic motives


def ac07_1():
    """Archimedean factors from Hodge numbers and complex conjugation, compared by their poles."""
    from collections import Counter
    from math import gamma, isclose, pi
    N = 30
    R = lambda a: Counter({-a - 2 * m: 1 for m in range(N)})           # poles of Gamma_R(s+a)
    C = lambda a: Counter({-a - m: 1 for m in range(2 * N)})           # poles of Gamma_C(s+a)
    def factor(H, sign=True):                       # H lists (p, q, eigenvalue of F on H^{p,p}), one entry for each pair p < q
        out = Counter()
        for p, q, e in H:
            plus = (-1) ** p if sign else 1
            out += C(-p) if p < q else R(-p) if e == plus else R(1 - p)
        return sorted(out.elements(), reverse=True)[:12]
    twist = lambda H, n: [(p - n, q - n, e and e * (-1) ** n) for p, q, e in H]
    unit, qi, E = [(0, 0, 1)], [(0, 0, 1), (0, 0, -1)], [(0, 1, None)]
    assert factor(qi) == factor(E) == sorted(C(0), reverse=True)[:12]   # weights 0 and 1, one factor
    def order(H, m):                                # real vectors in F^m of the Hodge filtration on which F is (-1)^m
        return sum(m <= p and (p < q or e == (-1) ** m) for p, q, e in H)
    for H in (unit, qi, E, [(0, 0, -1)], [(0, 2, None), (1, 1, -1), (1, 1, 1)]):
        assert all(factor(H).count(m) == order(H, m) for m in range(-3, 3))     # the order of the pole at m
    for H in (unit, qi, E, [(0, 2, None), (1, 1, -1)]):
        assert factor(twist(H, 1)) == [s - 1 for s in factor(H)]        # a twist by n replaces s by s+n
    assert factor(twist(unit, 1), sign=False) != [s - 1 for s in factor(unit)]   # fails without the sign (-1)^p
    g = lambda s: pi ** (-s / 2) * gamma(s / 2)
    assert isclose(g(2.5) * g(3.5), 2 * (2 * pi) ** -2.5 * gamma(2.5))


def ma26_1():
    """Frobenius elements see the extension class of 2, and the Hilbert series for the integers."""
    primes = [p for p in range(7, 500, 6) if all(p % q for q in range(2, int(p ** .5) + 1))]      # p = 1 mod 3
    cube = lambda a, p: pow(a, (p - 1) // 3, p) == 1
    assert not cube(2, 7) and cube(2, 31)
    assert all(cube(2, p) == any(x * x + 27 * y * y == p for x in range(23) for y in range(5)) for p in primes)
    assert all(cube(-1, p) for p in primes)         # the class of -1 is torsion, and no Frobenius modulo 3 sees it
    def free(degrees, n):                           # dimensions of the free associative algebra on these generators
        a = [1]
        for m in range(1, n):
            a.append(sum(a[m - d] for d in degrees if d <= m))
        return a
    def quotient(num, den, n):                      # coefficients of the power series num/den
        out = []
        for m in range(n):
            out.append((num[m] if m < len(num) else 0) - sum(den[i] * out[m - i] for i in range(1, min(m, len(den) - 1) + 1)))
        return out
    odd = range(3, 13, 2)
    assert free(odd, 13) == quotient([1, 0, -1], [1, 0, -1, -1], 13) == [1, 0, 0, 1, 0, 1, 1, 1, 2, 2, 3, 4, 5]
    assert free([1, *odd], 13) != free(odd, 13)     # a generator in degree one belongs to Z[1/2], not to Z


def sx60_1():
    """The Betti and the de Rham group of the motives of x^3-2 are different forms."""
    from itertools import permutations
    mul = lambda a, b: tuple(a[i] for i in b)
    inv = lambda a: tuple(sorted(range(len(a)), key=a.__getitem__))
    def points(G, galois):                          # rational points of G twisted by conjugation with the image of Galois
        return [g for g in G if all(mul(mul(s, g), inv(s)) == g for s in galois)]
    def torsor(G, galois):                          # rational points of the torsor of isomorphisms, Spec L
        return [g for g in G if all(mul(s, g) == g for s in galois)]
    S3, C2 = list(permutations(range(3))), [(0, 1), (1, 0)]
    one = [(0, 1, 2)]
    assert len(points(S3, one)) == 6                # Betti cohomology gives the constant group
    assert len(points(S3, S3)) == 1                 # de Rham cohomology gives a form with one rational point
    assert len(points(C2, C2)) == 2 and torsor(C2, C2) == []   # Q(i): one group, but functors that are not isomorphic
    assert torsor(S3, S3) == [] and len(points(S3, S3)) != len(S3)   # the group does change for a group that is not abelian


def sx61_1():
    """Two isogenous curves with equal Euler factors and different lattices at 2."""
    primes = [p for p in range(3, 60) if all(p % q for q in range(2, p))]
    def points(a, p):                               # affine points of y^2 = x^3 + ax
        return [(x, y) for x in range(p) for y in range(p) if (y * y - x ** 3 - a * x) % p == 0]
    for p in primes:
        P, Q = points(-1, p), points(4, p)
        assert len(P) == len(Q)                     # the same number of points at every odd prime
        for x, y in P:
            if x:
                r = pow(x, -2, p)
                assert (y * y * r % p, y * (-1 - x * x) * r % p) in Q        # the isogeny with kernel generated by (0,0)
    two = lambda a, p: 1 + sum(y == 0 for x, y in points(a, p))              # points of order dividing two
    assert len(points(-1, 3)) == len(points(4, 3)) == 3
    assert (two(-1, 3), two(4, 3)) == (4, 2)        # the groups (Z/2)^2 and Z/4, so the lattices T_2 differ
    assert len(points(-1, 5)) != len(points(1, 5))  # y^2 = x^3 + x is not isogenous to them


def ac10_1():
    """Zero Kähler differentials and a square-zero extension of 𝔽₂ that does not split."""
    def sections(E, add, mul, proj):             # ring maps F2 -> E over F2: lifts s of 1 with s + s = 0 and s * s = s
        zero = next(z for z in E if all(add(z, e) == e for e in E))
        return [s for s in E if proj(s) == 1 and add(s, s) == zero and mul(s, s) == s]
    Z4 = (list(range(4)), lambda a, b: (a + b) % 4, lambda a, b: a * b % 4, lambda a: a % 2)
    dual = ([(a, b) for a in (0, 1) for b in (0, 1)], lambda u, v: ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2),
            lambda u, v: (u[0] * v[0] % 2, (u[0] * v[1] + u[1] * v[0]) % 2), lambda u: u[0])   # (a, b) = a + b e
    for E, add, mul, proj in (Z4, dual):         # both are square-zero extensions of F2 by F2
        ker = [e for e in E if proj(e) == 0]
        zero = next(z for z in E if all(add(z, e) == e for e in E))
        assert len(ker) == 2 and all(mul(x, y) == zero for x in ker for y in ker)
    assert sections(*dual) == [(1, 0)] and sections(*Z4) == []       # F2[e] splits, Z/4 does not
    ders = [d1 for d1 in (0, 1) if d1 == (1 * d1 + d1 * 1) % 2]      # Z-derivations F2 -> F2: d(1) = d(1 * 1)
    assert ders == [0]                           # so the Kaehler module of F2 over Z is 0
    # tempting wrong version: a zero Kaehler module makes every square-zero extension split
    assert not (ders == [0] and all(sections(*R) for R in (Z4, dual)))


def ma20_1():
    """Covariances of step functions survive refinement, and mutual information is no covariance."""
    from fractions import Fraction as F
    from itertools import combinations
    def det(M):
        if not M: return F(1)
        return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))
    def psd(K):                                  # all principal minors are >= 0
        n = len(K)
        return all(det([[K[a][b] for b in S] for a in S]) >= 0 for r in range(1, n + 1) for S in combinations(range(n), r))
    gram = lambda c, h: [[sum(ci[j] * ck[j] * h[j] for j in range(len(h))) for ck in c] for ci in c]
    h = [F(1, 2), F(1, 3), F(1, 6)]                        # block widths
    c = [[1, 2, -1], [0, 1, 3], [2, -1, 1], [1, 1, 1]]     # values of four step functions
    K = gram(c, h)
    assert psd(K) and det(K) == 0                # a covariance, of rank at most three on three blocks
    h2 = [h[0] / 2, h[0] / 2] + h[1:]            # split the first block in two
    c2 = [[ci[0], ci[0]] + ci[1:] for ci in c]
    assert gram(c2, h2) == K                     # refinement keeps the covariance
    assert not psd([[F(1), F(2)], [F(2), F(1)]])            # symmetry and a positive diagonal do not suffice
    pts = [(a, b) for a in (0, 1) for b in (0, 1)]         # {0,1}^2 with equal masses, entropies in units of log 2
    parts = [lambda w: w, lambda w: w[0], lambda w: w[1], lambda w: sum(w) % 2]
    size = lambda fs, w: sum(all(f(u) == f(w) for f in fs) for u in pts)
    H = lambda *fs: 2 - F(sum({1: 0, 2: 1, 4: 2}[size(fs, w)] for w in pts), 4)
    info = [[H(f) + H(g) - H(f, g) for g in parts] for f in parts]
    x = (1, -1, -1, -1)                          # tempting wrong version: mutual information is a covariance
    assert sum(x[a] * info[a][b] * x[b] for a in range(4) for b in range(4)) == -1 and not psd(info)
    assert psd([[min(H(f), H(g)) for g in parts] for f in parts])


def ac10_2():
    """Ring sections of A ⊕ M → A are the derivations, for A = 𝔽₃[t]/(tⁿ)."""
    from itertools import product
    def sections(n, r, p=3):
        """Additive maps phi: A -> M for which a -> (a, phi(a)) is a ring map into A + M.
        A = F_p[t]/(t^n), M = F_p[t]/(t^r) with r <= n. Both sides are bilinear, so powers of t suffice."""
        times = lambda i, m: (0,) * min(i, r) + m[:max(r - i, 0)]            # t^i m
        add = lambda u, v: tuple((x + y) % p for x, y in zip(u, v))
        good = []
        for phi in product(product(range(p), repeat=r), repeat=n):           # phi[i] is the value at t^i
            value = lambda k: phi[k] if k < n else (0,) * r                  # t^k = 0 for k >= n
            if all(value(i + j) == add(times(i, phi[j]), times(j, phi[i])) for i in range(n) for j in range(i, n)):
                good.append(phi)
        return good
    assert sections(3, 1) == [((0,), (m,), (0,)) for m in range(3)]          # d(1) = 0, d(t) free, d(t^2) = 2t d(t) = 0 in M
    assert {f[1] for f in sections(3, 3)} == set(product(range(3), repeat=3)) and len(sections(3, 3)) == 27
    assert {f[1] for f in sections(2, 2)} == {(0, 0), (0, 1), (0, 2)}        # t^2 = 0 forces 2t d(t) = 0
    # tempting wrong versions: every additive section is a ring section, and d(t) is always free
    assert len(sections(3, 1)) < 3 ** 3 and len(sections(2, 2)) < 3 ** 2


def sx70_1():
    """Signals from and to an observer in de Sitter space determine the region X₁ > abs(X₀)."""
    from fractions import Fraction as F
    from itertools import product
    def pair(X, s):  # <X, gamma(tau)> with l = 1 and s = exp(tau)
        s = F(s)
        return -X[0]*(s - 1/s)/2 + X[1]*(s + 1/s)/2
    pts = set()
    for p, q, w in product(range(-4, 5), repeat=3):  # lines through (0,1,0)
        k = q*q + w*w - p*p
        if k and q:
            t = F(-2*q, k)
            pts.add((t*p, 1 + t*q, t*w))
    assert all(-x*x + y*y + z*z == 1 for x, y, z in pts) and len(pts) > 100
    wrong = 0
    for X in pts:
        to_g, from_g = pair(X, 10**6) > 1, pair(X, F(1, 10**6)) > 1
        assert (to_g and from_g) == (X[1] > abs(X[0]))
        wrong += (to_g and from_g) != (X[1] > X[0])
    assert wrong > 0  # X1 > X0 alone is a larger region
    X = (F(0), F(3, 5), F(4, 5))
    assert pair(X, 3) == pair(X, F(1, 3)) == 1  # light needs the time log 3


def sx71_1():
    """Energy at infinity of Schwarzschild and flat space in four radial charts."""
    from fractions import Fraction as F
    N = 9
    def mul(p, q):
        r = [F(0)]*N
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                if i + j < N: r[i+j] += x*y
        return r
    def S(**c):  # series in u = rho^(-1/2)
        return [F(c.get(f'u{i}', i == 0)) for i in range(N)]
    def E(A, B):  # A drho^2 + B rho^2 domega^2, G = 1, E = lim (rho/2)(A - B - rho B')
        D = [A[i] - B[i] + F(i, 2)*B[i] for i in range(N)]
        assert D[0] == D[1] == 0
        return D[2]/2
    m, a = F(3), F(5)
    psi2 = mul(S(u2=m/2), S(u2=m/2))
    assert E(mul(psi2, psi2), mul(psi2, psi2)) == m  # isotropic Schwarzschild
    geo = [(2*m)**(i//2) if i % 2 == 0 else F(0) for i in range(N)]
    assert E(geo, S()) == m  # the same slice in the area radius
    assert E(S(), mul(S(u2=a), S(u2=a))) == 0  # flat, r = rho + a
    flat = E(mul(S(u1=a/2), S(u1=a/2)), mul(S(u1=a), S(u1=a)))  # flat, r = rho + a sqrt(rho)
    assert flat == a*a/8 != 0  # p = 1/2 is too slow


def sx72_1():
    """First law and Smarr formula of Kerr–Newman horizons with entropy A/4."""
    from fractions import Fraction as F
    from math import isqrt
    def law(M, a, Q, c):  # G = 1, entropy c·A. The factors of pi cancel
        w = isqrt(M*M - a*a - Q*Q)
        assert w*w == M*M - a*a - Q*Q > 0
        r, q = M + w, M - w
        n = F(r*r + a*a)  # A = 4·pi·n
        kappa, om, phi = (r - q)/(2*n), a/n, Q*r/n
        first = True
        for dM, da, dQ in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            dw = F(M*dM - a*da - Q*dQ, w)
            dn = 2*r*(dM + dw) + 2*a*da
            first &= dM == 2*c*kappa*dn + om*(a*dM + M*da) + phi*dQ
        smarr = M == 4*c*kappa*n + 2*om*a*M + phi*Q
        return first, smarr
    data = [(3, 1, 2), (7, 2, 3), (9, 4, 4), (15, 5, 10), (5, 4, 0), (5, 0, 3)]
    assert all(law(*d, F(1, 4)) == (True, True) for d in data)
    assert not any(any(law(*d, F(1, 2))) for d in data)  # S = A/2 fails


def sx73_1():
    """Frontier and complement for the 29 topologies on three points."""
    from itertools import combinations
    X = frozenset(range(3))
    P = [frozenset(c) for k in range(4) for c in combinations(X, k)]
    mid = [p for p in P if p and p != X]
    tops = []
    for k in range(len(mid) + 1):
        for c in combinations(mid, k):
            T = {frozenset(), X, *c}
            if all(a | b in T and a & b in T for a in T for b in T):
                tops.append(T)
    assert len(tops) == 29
    def cl(T, A):
        return min((X - U for U in T if A <= X - U), key=len)
    wrong = 0
    for T in tops:
        for A in P:
            frontier = cl(T, A) & cl(T, X - A)
            dense = cl(T, A) == X
            assert (frontier == X - A) == (dense and A in T)
            wrong += (frontier == X - A) != dense
    assert wrong > 0  # density alone is not enough


def sx74_1():
    """Degrees of freedom of eleven-dimensional supergravity on tori."""
    from math import comb
    def metric(d): return (d - 1)*(d - 2)//2 - 1
    def form(d, p): return comb(d - 2, p)
    def torus(d, q, skip=None):  # metric and three-form of dimension d + q on a q-torus
        n = metric(d) + q*form(d, 1) + q*(q + 1)//2
        return n + sum(comb(q, j)*form(d, 3 - j) for j in range(4) if 3 - j != skip)
    assert (metric(11), form(11, 3)) == (44, 84)
    for q in range(1, 9):
        assert torus(11 - q, q) == 128
    assert torus(10, 1) == 35 + 8 + 1 + 56 + 28
    assert comb(7, 1)*form(4, 2) == 7  # seven two-forms in dimension four
    assert torus(4, 7, skip=2) == 121  # a count that forgets them fails


def t30_1():
    """Ties in two generators do not give the tropical variety of their ideal."""
    def ties(f, w):      # f is {(i, j): c} for the sum of c x^i y^j, and every c has the value 0
        v = [i*w[0] + j*w[1] for (i, j), c in f.items() if c]
        return v.count(min(v)) >= 2
    def comb(a, f, b, g):
        h = {m: a*f.get(m, 0) + b*g.get(m, 0) for m in set(f) | set(g)}
        return {m: c for m, c in h.items() if c}
    f = {(0, 0): 1, (1, 0): 1, (0, 1): 1}      # 1 + x + y
    g = {(1, 0): 1, (0, 1): 2}                 # x + 2y
    p, q = comb(1, f, -1, g), comb(2, f, -1, g)
    assert p == {(0, 0): 1, (0, 1): -1} and q == {(0, 0): 2, (1, 0): 1}       # 1 - y and 2 + x lie in the ideal
    box = [(s, t) for s in range(-5, 6) for t in range(-5, 6)]
    both = [w for w in box if ties(f, w) and ties(g, w)]
    assert both == [(t, t) for t in range(-5, 1)]                             # a ray for the two generators
    assert [w for w in both if ties(p, w) and ties(q, w)] == [(0, 0)]         # one point for the ideal


def t37_1():
    """Two brackets give different operators for x²p²."""
    from fractions import Fraction as F
    from math import comb, factorial
    # {(a, b, k): c} stands for the sum of c X^a P^b h^k with h = i*hbar and XP - PX = h
    def add(u, v, s=1):
        r = {m: u.get(m, 0) + s*v.get(m, 0) for m in set(u) | set(v)}
        return {m: c for m, c in r.items() if c}
    def mul(u, v):
        r = {}
        for (a, b, k), c in u.items():
            for (d, e, l), g in v.items():
                for j in range(min(b, d) + 1):
                    m = (a + d - j, b - j + e, k + l + j)
                    r[m] = r.get(m, 0) + c*g*(-1)**j*factorial(j)*comb(b, j)*comb(d, j)
        return {m: c for m, c in r.items() if c}
    def bracket(u, v, n): return {(a, b, k - 1): F(c)/n for (a, b, k), c in add(mul(u, v), mul(v, u), -1).items()}
    def sym(u, v): return {m: F(c)/2 for m, c in add(mul(u, v), mul(v, u)).items()}
    X, P = {(1, 0, 0): 1}, {(0, 1, 0): 1}
    X2, P2 = mul(X, X), mul(P, P)
    assert bracket(X, P, 1) == {(0, 0, 0): 1}
    a = bracket(mul(X2, X), mul(P2, P), 9)          # {x^3, p^3} = 9 x^2 p^2
    b = bracket(sym(X2, P), sym(X, P2), 3)          # {x^2 p, x p^2} = 3 x^2 p^2
    assert a[2, 2, 0] == b[2, 2, 0] == 1 and a[1, 1, 1] == b[1, 1, 1] == -2
    assert add(a, b, -1) == {(0, 0, 2): F(1, 3)}    # the two values of Q(x^2 p^2) differ by h^2/3


def t40_1():
    """Splitting an outcome keeps the Fisher metric and changes the sum of squares."""
    from fractions import Fraction as F
    def fisher(p, u): return sum(a*a/q for a, q in zip(u, p))
    def plain(p, u): return sum(a*a for a in u)
    def split(v, r): return [r*v[0], (1 - r)*v[0]] + v[1:]      # the first outcome splits in the proportions r and 1-r
    def push(T, v): return [sum(T[i][j]*v[j] for j in range(len(v))) for i in range(len(T))]
    p, u = [F(1, 2), F(1, 3), F(1, 6)], [F(1), F(-3), F(2)]
    assert sum(p) == 1 and sum(u) == 0
    for r in (F(1, 2), F(1, 3), F(3, 4)):
        assert fisher(split(p, r), split(u, r)) == fisher(p, u)
        assert plain(split(p, r), split(u, r)) != plain(p, u)   # the metric given by the sum of dp_i^2 changes
    T = [[F(1, 2), F(1, 3), 0], [F(1, 2), F(2, 3), 1]]          # a Markov map to two outcomes
    assert all(T[0][j] + T[1][j] == 1 for j in range(3))
    assert fisher(push(T, p), push(T, u)) < fisher(p, u)
    grid = [F(k, 7) for k in range(8)]                          # on two outcomes alone dp^2 does not increase either
    assert all(plain(None, push([[a, b], [1 - a, 1 - b]], [1, -1])) <= plain(None, [1, -1]) for a in grid for b in grid)


def t43_1():
    """Unique a and b with f(d)=a+bd exist in no ring ℤ/n with n ≥ 2 and exist in the model over 𝔽₂."""
    from itertools import product
    def form(n):       # maps D -> R of the form a + bd for R = Z/n: the size of D, does every map have the form, are a and b unique
        D = [d for d in range(n) if d*d % n == 0]
        lines = [tuple((a + b*d) % n for d in D) for a in range(n) for b in range(n)]
        return len(D), len(set(lines)) == n**len(D), len(set(lines)) == len(lines)
    assert form(1) == (1, True, True)                           # the zero ring
    assert [form(n)[0] for n in (4, 6, 8, 9, 12)] == [2, 1, 2, 3, 2]
    for n in range(2, 80):
        size, exists, unique = form(n)
        assert not unique and exists == (size == 1)
    # The model over k = F_2, tested on k and A = k[e] with e^2 = 0. The pair (a, b) is a + be.
    A = list(product(range(2), repeat=2))
    D = [x for x in A if x[0] == 0]                             # (a + be)^2 = a^2
    def scale(c, x): return (x[0], c*x[1] % 2)                  # the algebra maps e -> ce, for c = 0 through k
    maps = [dict(zip(D, v)) for v in product(A, repeat=len(D))]
    natural = [f for f in maps if all(f[scale(c, d)] == scale(c, f[d]) for c in range(2) for d in D)]
    assert len(maps) == 16 and sorted(f[0, 1] for f in natural) == A       # one natural map for each a + be
    assert all(f[0, 0] == (f[0, 1][0], 0) for f in natural)


def t45_1():
    """Representations of ℤ/4 and of ℤ/2 × ℤ/2 agree as linear and differ as tensor categories."""
    from itertools import product, permutations
    def characters(G):       # homomorphisms from the abelian group with the orders G to Z/4, as tables of values
        E = list(product(*[range(n) for n in G]))
        add = lambda x, y: tuple((a + b) % n for a, b, n in zip(x, y, G))
        tables = (dict(zip(E, v)) for v in product(range(4), repeat=len(E)))
        return [tuple(h[x] for x in E) for h in tables if all((h[x] + h[y] - h[add(x, y)]) % 4 == 0 for x in E for y in E)]
    def tensor(a, b): return tuple((x + y) % 4 for x, y in zip(a, b))
    def matches(A, B):       # bijections of the simple objects that respect the tensor product
        def respects(p):
            f = dict(zip(A, p))
            return all(f[tensor(a, b)] == tensor(f[a], f[b]) for a in A for b in A)
        return [p for p in permutations(B) if respects(p)]
    A, B = characters((4,)), characters((2, 2))
    assert len(A) == len(B) == 4                                # four simple objects, so equivalent as linear categories
    assert not matches(A, B)                                    # and not as tensor categories
    assert len(matches(A, A)) == 2 and len(matches(B, B)) == 6  # the automorphisms of the two groups


def w07_1():
    """Exponent vectors of lattices and coordinates of the apartment have opposite signs."""
    from fractions import Fraction as Q
    def v(x, p=3):
        x, k = Q(x), 0
        while x.numerator % p == 0: x, k = x / p, k + 1
        while x.denominator % p == 0: x, k = x * p, k - 1
        return k
    k = [2, -1, 0]                               # L has the basis p^k_i e_i
    z = [Q(9), Q(1, 3), Q(5)]                    # a diagonal matrix over Q_3
    norm = lambda e: [-a for a in e]             # values at e_i of the norm of a lattice
    after = [a + v(c) for a, c in zip(k, z)]     # exponents of zL
    x, y = norm(k), norm(after)
    # W20: z moves the apartment by the translation with chi(nu(z)) = -v(chi(z))
    assert y == [a - v(c) for a, c in zip(x, z)]
    assert after != [a - v(c) for a, c in zip(k, z)]
    # u = 1 + c E_12 maps L into L exactly if x_1 - x_2 + v(c) >= 0 in norm coordinates
    C = [Q(3) ** i for i in range(-5, 6)]
    stable = [v(c) + k[1] >= k[0] for c in C]
    assert stable == [x[0] - x[1] + v(c) >= 0 for c in C]
    assert stable != [k[0] - k[1] + v(c) >= 0 for c in C]


def zd19_1():
    """The profinite completion of the integers has H² with integral and none with torsion coefficients."""
    # H^2(C_n, M) = M/nM for trivial M. The class of a cocycle f is the sum of f(i,1) over i.
    def f(n, m):
        return lambda a, b: m if a % n + b % n >= n else 0
    def value(g, N):
        return sum(g(i, 1) for i in range(N))
    for n in range(2, 8):
        for m in range(1, n):
            g = f(n, m)
            R = range(n)
            assert all(g(b, c) - g(a + b, c) + g(a, b + c) - g(a, b) == 0 for a in R for b in R for c in R)
            # over Z the class survives inflation to every C_nk, so H^2 of the limit is not zero
            assert all(value(g, n * k) % (n * k) != 0 for k in range(1, 9))
            # over Z/l it dies after inflation of index l, so torsion modules give no H^2 in the limit
            for l in (2, 3, 5, 7):
                assert value(g, n * l) % l == 0
    assert value(f(3, 1), 3) % 3 != 0            # before inflation the class mod 3 is not zero


def g16_1():
    """a flat torus without one point has locally shortest curves between all points and is no geodesic space."""
    from fractions import Fraction as F
    from itertools import product
    # the flat torus R^2/Z^2 without the image of 0, points with denominator 7 in the square [0,1)^2
    P = [(F(a, 7), F(b, 7)) for a, b in product(range(7), repeat=2) if a or b]
    def hits(p, q):  # does the straight line from p to q contain a lattice point
        for i, j in product(range(-2, 3), repeat=2):
            u, w = (q[0] - p[0], q[1] - p[1]), (i - p[0], j - p[1])
            if u[0] * w[1] == u[1] * w[0] and 0 <= u[0] * w[0] + u[1] * w[1] <= u[0] ** 2 + u[1] ** 2:
                return True
        return False
    # any two points are joined by a straight curve, and it is locally shortest
    assert not any(hits(p, q) for p in P for q in P if p != q)
    # (a,0) and (-a,0) have distance 2a in the torus, for one straight curve only
    a = F(1, 7)
    squares = sorted((i - 2 * a) ** 2 + j ** 2 for i, j in product(range(-2, 3), repeat=2))
    assert squares[0] == (2 * a) ** 2 < squares[1]
    # wrong version: this shortest curve stays in the space, so the two points are joined by a segment
    assert hits((a, F(0)), (-a, F(0)))


def sx61_2():
    """the multiplicative norm of a lattice is q to the minus additive norm."""
    from fractions import Fraction as F
    from itertools import product
    p = 3
    def v(x):
        n, d, k = x.numerator, x.denominator, 0
        while n % p == 0: n //= p; k += 1
        while d % p == 0: d //= p; k -= 1
        return k
    # the lattice spanned by (1,1) and (0,3), alpha(x) is the largest m with x in p^m L
    def alpha(x): return min(v(c) for c in (x[0], (x[1] - x[0]) / p) if c)
    norm = lambda x: F(p) ** -alpha(x)
    V = [(F(a, 3), F(b)) for a, b in product(range(-4, 5), repeat=2) if a or b]
    S = [(x, y, (x[0] + y[0], x[1] + y[1])) for x in V for y in V if (x[0] + y[0], x[1] + y[1]) != (0, 0)]
    assert all(alpha(s) >= min(alpha(x), alpha(y)) and norm(s) <= max(norm(x), norm(y)) for x, y, s in S)
    assert all(alpha((p * x[0], p * x[1])) == 1 + alpha(x) and norm((p * x[0], p * x[1])) == norm(x) / p for x in V)
    # wrong version: log_q of the norm without the sign satisfies the rule for additive norms
    assert any(-alpha(s) < min(-alpha(x), -alpha(y)) for x, y, s in S)


def ac08_1():
    """image defect and saturation length at 2 are both one half."""
    from fractions import Fraction as F
    from math import gcd
    U = [(1, 1), (1, -1)]  # the images of the two eigenvectors in the basis e1, e2
    det = U[0][0] * U[1][1] - U[0][1] * U[1][0]
    g = gcd(*(abs(x) for r in U for x in r))
    def rank(p): return 2 if det % p else int(any(x % p for r in U for x in r))
    def length(p): return sum(det % p ** k == 0 for k in range(1, 9))
    assert (g, abs(det) // g) == (1, 2)
    assert F(2 - rank(2), 2) == F(length(2), 2) == F(1, 2)
    assert (rank(3), length(3)) == (2, 0)
    # wrong version: a map with nonzero determinant keeps its rank modulo every prime
    assert rank(2) != 2


def n18_1():
    """The sign in the twisted Jacobi identity for the Hamiltonian fields of N17."""
    from itertools import product
    R = range(4)                                            # coordinates x, y, z, t
    def add(*ts):                                           # functions of x as {power of exp(x): number}
        r = {}
        for s, f in ts:
            for n, c in f.items(): r[n] = r.get(n, 0) + s*c
        return {n: c for n, c in r.items() if c}
    def mul(*fs):
        r = {0: 1}
        for f in fs: r = add(*((c, {m+n: b}) for m, c in r.items() for n, b in f.items()))
        return r
    def dx(f): return {n: n*c for n, c in f.items() if n}
    def w(u, v): return add((1, mul(u[0], v[1])), (-1, mul(u[1], v[0])), (1, mul({1: 1}, u[2], v[3])), (-1, mul({1: 1}, u[3], v[2])))
    def H(u, v, s): return add(*((e, mul({1: 1}, u[a], v[b], s[c])) for e, a, b, c in ((1,0,2,3), (1,2,3,0), (1,3,0,2), (-1,0,3,2), (-1,3,2,0), (-1,2,0,3))))
    E = [[{0: 1} if i == j else {} for i in R] for j in R]
    X = [[{}, {0: -1}, {}, {}], E[0], [{}, {}, {}, {-1: -1}], [{}, {}, {-1: 1}, {}]]
    assert all(w(X[k], E[m]) == E[k][m] for k in R for m in R)            # the fields of x, y, z, t for w = dx dy + exp(x) dz dt, H = dw
    P = [[w(X[j], X[k]) for k in R] for j in R]                           # brackets of the coordinates
    def involutive(s):                                                    # the sections (-X_j, dx_j) of the graph of pi, three-form s*H
        a = {(j, k): [add((1, dx(P[j][k]) if l == 0 else {}), (s, H(X[j], X[k], E[l]))) for l in R] for j in R for k in R}
        return all(add((1, mul(X[j][0], dx(X[k][m]))), (-1, mul(X[k][0], dx(X[j][m]))), *((1, mul(a[j, k][l], X[l][m])) for l in R)) == {} for j, k in a for m in R)
    assert involutive(1) and not involutive(-1) and not involutive(0)
    def jacobi(i, j, k): return add(*((1, mul(dx(P[b][c]), P[a][0])) for a, b, c in ((i, j, k), (j, k, i), (k, i, j))))
    assert all(jacobi(*t) == H(*(X[i] for i in t)) for t in product(R, repeat=3))
    assert jacobi(1, 2, 3) == {-1: 1} != H(*([add((-1, c)) for c in X[i]] for i in (1, 2, 3)))   # tempting and wrong: the fields pi#(df)


def n28_2():
    """The sign of the first structure of a generalized Kähler pair against N24."""
    def mul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def neg(A): return [[-x for x in r] for r in A]
    def block(A, B, C, D): return [a+b for a, b in zip(A, B)] + [c+d for c, d in zip(C, D)]
    O, I, J = [[0, 0], [0, 0]], [[1, 0], [0, 1]], [[0, -1], [1, 0]]      # the plane with J e1 = e2 and the Euclidean metric
    Jt = [list(r) for r in zip(*J)]                                      # J* on covectors
    first = block(J, O, O, neg(Jt))                                      # (J, -J*) of N28
    second = block(O, J, J, O)                                           # (X, a) -> (-w^-1 a, wX), where wX = g(JX, .) and w^-1 = -J
    of_n24 = block(neg(J), O, O, Jt)                                     # (-J, J*) of N24
    for s in (first, second, of_n24): assert mul(s, s) == neg(block(I, O, O, I))
    assert of_n24 == neg(first) and mul(first, second) == mul(second, first)
    assert neg(mul(first, second)) == block(O, I, I, O)                  # (X, a) -> (g^-1 a, gX), positive for the pairing
    # tempting and wrong: the structure of N24 forms a generalized Kaehler pair with the same second structure
    assert neg(mul(of_n24, second)) == neg(block(O, I, I, O))


def n17_1():
    """The sign of the Hamiltonian field in the prequantum rule of T37."""
    from itertools import product
    def add(*ts):                                                        # polynomials in q, p as {(exponents): number}
        r = {}
        for s, f in ts:
            for m, c in f.items(): r[m] = r.get(m, 0) + s*c
        return {m: c for m, c in r.items() if c}
    def mul(f, g): return add(*((c, {(a+k, b+l): e}) for (a, b), c in f.items() for (k, l), e in g.items()))
    def d(f, i): return {((a-1, b) if i == 0 else (a, b-1)): c*(a, b)[i] for (a, b), c in f.items() if (a, b)[i]}
    one, q, p = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
    def field(f): return d(f, 1), add((-1, d(f, 0)))                     # the solution X_f of i_X w = df for w = dq dp
    def bracket(f, g):                                                   # {f,g} = w(X_f,X_g)
        u, v = field(f), field(g)
        return add((1, mul(u[0], v[1])), (-1, mul(u[1], v[0])))
    def Q(f, h, s):                                                      # f - i nabla along s*X_f, nabla = d - i p dq has curvature i w, hbar = 1
        u, v = field(f)
        return add((1, mul(f, h)), (-1j*s, mul(u, d(h, 0))), (-1j*s, mul(v, d(h, 1))), (-s, mul(mul(p, u), h)))
    some = [one, q, p, mul(q, q), mul(q, p), mul(p, p), add((1, mul(q, mul(q, p))), (3, p))]
    def rule(s): return all(not add((1, Q(f, Q(g, h, s), s)), (-1, Q(g, Q(f, h, s), s)), (-1j, Q(bracket(f, g), h, s))) for f, g, h in product(some, repeat=3))
    assert bracket(q, p) == one
    assert rule(1)                                                       # [Q(f),Q(g)] = i Q({f,g})
    assert not rule(-1)                                                  # tempting and wrong: the opposite field


def sx26_3():
    """The orders 2, 3, abs(6−p) and the order abs(p) of H₁ give the geometries in the surgery table by the rule of
    ST25."""
    from fractions import Fraction as F
    table = {1: 'S3', 2: 'S3', 5: 'S3', 12: 'Nil', 0: 'E3', -1: 'cover of SL2(R)'}
    def geometry(p, n):  # Seifert over the sphere with orders 2, 3, n, and H1 of order |p|, infinite for p = 0
        chi = 2 - F(1, 2) - F(2, 3) - (1 - F(1, n))
        e = F(abs(p), 6 * n)  # the order of H1 is 2*3*n*|e|
        s = (chi > 0) - (chi < 0)
        return {1: 'S3', 0: 'Nil', -1: 'cover of SL2(R)'}[s] if e else {1: 'S2xR', 0: 'E3', -1: 'H2xR'}[s]
    assert all(geometry(p, abs(6 - p)) == g for p, g in table.items())
    # with orders 2, 3, |6+p|, the left-handed trefoil, slope 1 would leave S3 and slope -1 would enter it
    assert geometry(1, abs(6 + 1)) != table[1] and geometry(-1, abs(6 - 1)) != table[-1]


def lc06_1():
    """Schubert cells of SL₂ belong to cocharacters, not to all coweights of the root system."""
    from itertools import product
    q = 2


    def cells(d, m):  # lattices spanned by (z^i,0) and (f,z^(d-i)) inside z^-m times the standard one, sorted by type
        n = {}
        for i in range(-m, m + d + 1):
            for f in product(range(q), repeat=i + m):
                v = next((k - m for k, c in enumerate(f) if c), i)
                b = min(i, d - i, v)
                n[d - b, b] = n.get((d - b, b), 0) + 1
        return n


    def dim(size):  # a cell of dimension e > 0 is a bundle over the projective line with q^e+q^(e-1) points
        return next(e for e in range(30) if size == (q**e + q ** (e - 1) if e else 1))


    sl2 = {t: dim(s) for t, s in cells(0, 3).items()}
    pgl2 = {t: dim(s) for t, s in cells(1, 3).items()}
    assert sl2 == {(m, -m): 2 * m for m in range(4)}
    assert pgl2 == {(m + 1, -m): 2 * m + 1 for m in range(4)}
    assert 1 not in sl2.values()  # half the coroot is a coweight of the root system and gives no cell of SL2


def md01_1():
    """B(ℤ/p) over 𝔽_p has an adequate moduli space that is not good."""
    from itertools import product
    # Z/p permutes x_0, ..., x_(p-1) in A = F_p[x_0, ..., x_(p-1)]. All x_i go to x in B = F_p[x], where Z/p acts trivially.
    def images(p, m, n):
        """Coefficients mod p of x^n in the images of the orbit sums of degree n, for Z/m acting on m variables."""
        out = set()
        for e in product(range(n + 1), repeat=m):
            if sum(e) == n:
                orbit = {e[i:] + e[:i] for i in range(m)}
                out.add(len(orbit) % p)   # each monomial of the orbit goes to x^n
        return out
    for p in (2, 3, 5):
        # x is invariant in B, and every invariant of degree one in A goes to 0: taking invariants is not exact, no good space
        assert images(p, p, 1) == {0}
        # the p-th power of x lifts, by the product of all x_i: the space is adequate
        assert 1 in images(p, p, p)
    # for a group of order prime to p the average lifts x itself, so the two kinds agree there
    assert all(images(p, m, 1) != {0} for p in (2, 3, 5) for m in (2, 3, 4, 5, 6) if m % p)


def sc07_1():
    """Arithmetic Frobenius has the Hecke polynomial of the cusp form of weight 12."""
    def tau(n):
        a = [1] + [0] * n
        for m in range(1, n + 1):
            for _ in range(24):
                for k in range(n, m - 1, -1):
                    a[k] -= a[k - m]
        return a[n - 1]

    # arithmetic Frobenius acts on 1 + chi^11 with trace 1 + p^11, geometric Frobenius with trace 1 + p^(-11)
    for p in (2, 3, 5, 7, 11):
        assert (tau(p) - 1 - p**11) % 691 == 0
    assert (tau(2) - 1 - pow(2, -11, 691)) % 691 != 0
    # the constant term of X^2 - tau(p) X + p^11 is the product 1 * p^11, not 1 * p^(-11)
    assert pow(2, 11, 691) != pow(2, -11, 691)


def sx20_1():
    """Arithmetic Frobenius gives the L-function of a character and geometric Frobenius that of its dual."""
    chi = {1: 1, 2: 1j, 3: -1j, 4: -1}  # the character modulo 5 with chi(2) = i
    N, s = 4000, 3
    series = sum(chi[n % 5] / n**s for n in range(1, N) if n % 5)
    arithmetic = geometric = 1
    for p in range(2, N):
        if p != 5 and all(p % d for d in range(2, int(p**0.5) + 1)):
            arithmetic /= 1 - chi[p % 5] / p**s  # p acts on fifth roots of unity by z -> z^p
            geometric /= 1 - chi[pow(p, -1, 5)] / p**s  # the inverse
    assert abs(arithmetic - series) < 1e-5
    assert abs(geometric - series.conjugate()) < 1e-5
    assert abs(geometric - series) > 0.1  # the two products differ


def sc02_1():
    """The boundary phase of a section is the inverse of the forward return."""
    import cmath, math

    L, alpha = math.log(3), 1.0
    A = cmath.exp(1j * alpha)  # DY03 glues (t + L, v) to (t, A v)
    for k in range(-3, 4):
        right = (2 * math.pi * k - alpha) / L  # phase 1/A
        wrong = (2 * math.pi * k + alpha) / L  # phase A
        for t in (0.0, 0.4):
            assert abs(A * cmath.exp(1j * right * (t + L)) - cmath.exp(1j * right * t)) < 1e-12
            assert abs(A * cmath.exp(1j * wrong * (t + L)) - cmath.exp(1j * wrong * t)) > 0.1


def nq10_1():
    """Matrix of Rieffel’s product for the torus twist and for the Moyal product."""
    import cmath, math


    def pairing(p, q, e=1e-4):
        # integral of exp(2πi(pu+qv+uv)) over u and v with the factor exp(−e(u²+v²)), the one over v done by hand
        s = math.sqrt(e) / math.pi / 20
        g = lambda u: cmath.exp(2j * math.pi * p * u - e * u * u) * math.exp(-((math.pi * (q + u)) ** 2) / e)
        return s * math.sqrt(math.pi / e) * sum(g(i * s - q) for i in range(-400, 401))


    def rieffel(a, b, j):  # J has the entry j in place (1,2)
        return pairing(-j * a[1], b[0]) * pairing(j * a[0], b[1])


    t = 0.3
    for a, b in [((1, 0), (0, 1)), ((1, 2), (-1, 1)), ((2, -1), (1, 1))]:
        det = a[0] * b[1] - a[1] * b[0]
        twist = cmath.exp(1j * math.pi * t * det)  # exp(πi aᵀΘb) of NQ09
        assert abs(rieffel(a, b, -t / 2) - twist) < 1e-3
        assert abs(rieffel(a, b, t) - twist) > 0.1  # the same matrix in both formulas
        p, q = [x / (2 * math.pi) for x in a], [x / (2 * math.pi) for x in b]
        assert abs(rieffel(p, q, math.pi * t) - cmath.exp(-0.5j * t * det)) < 1e-3  # plane waves in NQ07


def nq05_1():
    """Sign of the phase of the rotation algebra in three reviews."""
    import cmath

    n, k = 5, 2  # α = 2/5, the relation is the same for irrational α
    phase = lambda x: cmath.exp(2j * cmath.pi * x)
    alpha = k / n
    U = [[phase(i * alpha) if i == j else 0 for j in range(n)] for i in range(n)]
    V = [[1 if j == (i + 1) % n else 0 for j in range(n)] for i in range(n)]
    mul = lambda A, B: [[sum(A[i][l] * B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
    star = lambda A: [[complex(A[j][i]).conjugate() for j in range(n)] for i in range(n)]
    close = lambda A, c, B: all(abs(A[i][j] - c * B[i][j]) < 1e-9 for i in range(n) for j in range(n))
    one = [[int(i == j) for j in range(n)] for i in range(n)]
    assert close(mul(V, U), phase(alpha), mul(U, V))  # NQ06
    assert close(mul(U, V), phase(-alpha), mul(V, U))  # NQ05 with U₁ = U, U₂ = V has Θ₁₂ = −α
    assert not close(mul(U, V), phase(alpha), mul(V, U))
    assert close(mul(mul(V, U), mul(star(V), star(U))), phase(alpha), one)  # NQ34 (c) with u₁ = V, v₁ = U


def os22_2():
    """δ^(−1/2) translates the involution of OS22 into the one of OS24."""
    from fractions import Fraction as F
    # one element s with δ(s) = 4, so the root is 2. c is the conjugate of f(s⁻¹)
    root, c = F(2), F(3)
    def sides(e):  # the map f ↦ δ^(e/2) f
        star_first = root**e * c                        # f* has no factor in OS22
        star_last = root**(-2) * root**(-e) * c         # f* has the factor δ(s)⁻¹ in OS24
        return star_first, star_last
    assert sides(-1)[0] == sides(-1)[1]
    assert sides(1)[0] != sides(1)[1]
    assert sides(0)[0] != sides(0)[1]


def nq06_1():
    """VU = exp(2πiα)UV for the coordinate U and the implementer V."""
    q, p = 7, 3  # rotation through 3/7 turns, phases as exponents modulo 7
    def U(k, a): return k, (a + k) % q          # multiplies the indicator of the point k by its coordinate
    def V(k, a): return (k - p) % q, a          # (Vf)(z) = f(exp(2πi p/q) z)
    def phase(S, T):  # the c with TS = c·ST
        x, y = T(*S(1, 0)), S(*T(1, 0))
        assert x[0] == y[0]
        return (x[1] - y[1]) % q
    assert phase(U, V) == p                     # VU = exp(2πiα)UV
    assert phase(V, U) != p                     # UV = exp(2πiα)VU fails for the same letters


def z16_1():
    """The flag variety of a type and the cell of its lattices have the same dimension exactly for minuscule types."""
    from itertools import product

    def dimensions(mu):
        pairs = [(a, b) for i, a in enumerate(mu) for b in mu[i + 1:]]
        flags = sum(a > b for a, b in pairs)    # roots with positive value on mu
        lattices = sum(a - b for a, b in pairs) # value of the sum of positive roots on mu
        return flags, lattices

    assert dimensions((1, 0)) == (1, 1)
    assert dimensions((2, 0)) == (1, 2)
    for n in range(1, 6):
        for mu in product(range(4), repeat=n):
            if list(mu) == sorted(mu, reverse=True):
                flags, lattices = dimensions(mu)
                minuscule = max(mu) - min(mu) <= 1
                assert (flags == lattices) == minuscule
    # The two dimensions differ for some type, so a filtration does not determine a lattice in general.
    assert any(len(set(dimensions(mu))) == 2 for mu in [(2, 0), (2, 1, 0), (1, 0, -1)])


def ph08_1():
    """Transport of a dθ around the circle for d−iA and d+iA."""
    import cmath, math


    def transport(sign, a, n=20000):
        """Solve ds/dθ + sign·i·a·s = 0 around the circle by the midpoint rule."""
        h = 2 * math.pi / n
        s = 1 + 0j
        for _ in range(n):
            k = sign * 1j * a * h / 2
            s *= (1 - k) / (1 + k)
        return s


    a = 0.3
    minus, plus = transport(-1, a), transport(+1, a)
    assert abs(minus - cmath.exp(2j * math.pi * a)) < 1e-6
    assert abs(plus - cmath.exp(-2j * math.pi * a)) < 1e-6
    assert abs(plus - cmath.exp(2j * math.pi * a)) > 1
    assert abs(transport(-1, a + 1) - minus) < 1e-5


def t20_1():
    """A Jacobi bracket misses the Leibniz rule by ghE(f)."""
    def mul(a,b):
        r=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]+=x*y
        return r
    def add(a,b,s=1):
        n=max(len(a),len(b))
        r=[(a[i] if i<len(a) else 0)+s*(b[i] if i<len(b) else 0) for i in range(n)]
        while len(r)>1 and r[-1]==0: r.pop()
        return r
    def d(a): return [i*x for i,x in enumerate(a)][1:] or [0]
    def br(f,g): return add(mul(f,d(g)),mul(g,d(f)),-1)  # {f,g}=fE(g)-gE(f) on the line, E=d/dx
    f,g,h=[1,2,0,3],[0,1,5],[2,0,0,1]  # polynomials by their coefficients
    E=br([1],f)
    left=br(f,mul(g,h))
    leibniz=add(mul(g,br(f,h)),mul(h,br(f,g)))
    defect=mul(mul(g,h),E)
    assert E==d(f)
    assert add(add(br(f,br(g,h)),br(g,br(h,f))),br(h,br(f,g)))==[0]  # Jacobi identity
    assert left==add(leibniz,defect)
    assert left!=leibniz  # the Leibniz rule without the last term is wrong
    assert left!=add(leibniz,defect,-1)  # and so is the other sign


def t05_1():
    """A frame map need not preserve the implication."""
    def imp(F,a,b): return max(c for c in F if min(c,a)<=b)  # join of all c with c and a below b
    F,two=[0,1,2],[0,1]  # the chain 0 < a < 1 written as 0,1,2 and the frame of truth values
    point={0:0,1:0,2:1}  # the point with a -> 0
    other={0:0,1:1,2:1}
    for p in (point,other):
        assert p[0]==0 and p[2]==1
        assert all(p[min(x,y)]==min(p[x],p[y]) and p[max(x,y)]==max(p[x],p[y]) for x in F for y in F)
    keeps=lambda p: all(p[imp(F,x,y)]==imp(two,p[x],p[y]) for x in F for y in F)
    assert not keeps(point)  # so frame maps and maps of Heyting algebras differ
    assert keeps(other)


def nq07_1():
    """The Moyal product with ħθ has the bracket {x₁,x₂} = θ₁₂ to first order in ħ."""
    from cmath import exp, pi
    a, N, s = (1.0, 0.5), 40, 0.2
    gauss = lambda c: lambda y: exp(-((y[0] - c[0]) ** 2 + (y[1] - c[1]) ** 2) / 2)
    f, g = gauss((0, 0)), gauss(a)

    def star(p, c, x, t):  # the integral for p and the Gauss function with center c, theta = ((0, t), (-t, 0))
        total = 0
        for i in range(-N, N + 1):
            for j in range(-N, N + 1):
                u, w = i * s, j * s
                ft = 2 * pi * exp(-(u * u + w * w) / 2 - 1j * (u * c[0] + w * c[1]))  # integral over v
                total += p((x[0] - t * w / 2, x[1] + t * u / 2)) * ft * exp(1j * (u * x[0] + w * x[1]))
        return total * s * s / (2 * pi) ** 2

    x, theta, h = (0.3, -0.4), 2.0, 1e-3
    assert abs(star(f, a, x, 0) - f(x) * g(x)) < 1e-9
    c = (star(f, a, x, h * theta) - star(g, (0, 0), x, h * theta)) / h
    df, dg = [-x[k] * f(x) for k in (0, 1)], [(a[k] - x[k]) * g(x) for k in (0, 1)]
    bracket = theta * (df[0] * dg[1] - df[1] * dg[0])
    assert abs(c - 1j * bracket) < 1e-4  # {x1, x2} = theta
    assert abs(c + 1j * bracket) > 0.1  # the opposite sign fails


def t42_1():
    """On a surface maps with square-integrable derivative need not be bounded, on an interval they are."""
    import math

    def energy(cut, dim, steps=20000):  # u = log(1+log(1/r)), cut off where s = log(1/r) reaches cut
        h, total = cut / steps, 0.0
        for i in range(steps):
            s = (i + 0.5) * h
            r, du = math.exp(-s), math.exp(s) / (1 + s)  # du = |du/dr|
            total += du**2 * r ** (dim - 1) * r * h  # dr = r ds, up to the area of the unit sphere
        return total

    for cut in (5, 50, 300):
        sup = math.log(1 + cut)
        assert abs(energy(cut, 2) - cut / (1 + cut)) < 1e-3  # 2k = dim: the energy stays below 1
        assert energy(cut, 1) > sup**2  # 2k > dim: the energy bounds the function
    assert math.log(1 + 300) ** 2 > 30 * energy(300, 2)  # so no such bound holds for 2k = dim


def nq06_2():
    """The inverse rotation, with the same U, gives the relation of R04."""
    from cmath import exp, pi
    n, k = 5, 2                                     # functions on the n-th roots of unity, turned by k/n
    e = lambda x: exp(2j * pi * x)
    U = lambda f: [e(j / n) * f[j] for j in range(n)]       # multiplication by the coordinate
    V = lambda f: [f[(j + k) % n] for j in range(n)]        # pullback along z ↦ e(k/n)z, as in NQ06
    W = lambda f: [f[(j - k) % n] for j in range(n)]        # pullback along the inverse rotation, as in R04 and OS24
    c = e(k / n)
    f = [1, 2j, -3, 0.5, 4]
    same = lambda a, b: all(abs(x - y) < 1e-9 for x, y in zip(a, b))
    assert same(V(U(f)), [c * x for x in U(V(f))])          # VU = exp(2πik/n)UV
    assert same(U(W(f)), [c * x for x in W(U(f))])          # UW = exp(2πik/n)WU with the same U
    assert not same(U(V(f)), [c * x for x in V(U(f))])      # the relation of R04 fails for the V of NQ06


def nq17_1():
    """A star product with ħ{f,g} becomes one with iħ{f,g} when iħ takes the place of ħ."""
    from math import comb, factorial
    def d(p, a, b):  # derivative of a polynomial {(i, j): c}, a times in x and b times in y
        for v, m in ((0, a), (1, b)):
            for _ in range(m):
                p = {(i - (v == 0), j - (v == 1)): c * (i, j)[v] for (i, j), c in p.items() if (i, j)[v]}
        return p
    def add(r, p, q, s):  # r + s p q
        for (i, j), c in p.items():
            for (k, l), e in q.items():
                r[i + k, j + l] = r.get((i + k, j + l), 0) + s * c * e
    def star(f, g, u):  # exponential formula for the bracket {x, y} = 1 with parameter u
        r = {}
        for n in range(6):
            for k in range(n + 1):
                add(r, d(f, n - k, k), d(g, k, n - k), (u / 2) ** n / factorial(n) * comb(n, k) * (-1) ** k)
        return r
    f, g, h, one = {(2, 1): 1}, {(1, 2): 1}, 1e-3, {(0, 0): 1}
    def error(u, factor):  # (f*g - g*f)/h - factor {f, g}
        r = {}
        add(r, star(f, g, u), one, 1 / h), add(r, star(g, f, u), one, -1 / h)
        add(r, d(f, 1, 0), d(g, 0, 1), -factor), add(r, d(f, 0, 1), d(g, 1, 0), factor)
        return max(map(abs, r.values()))
    assert error(h, 1) < 1e-5 and error(1j * h, 1j) < 1e-5  # NQ17 with h, T37 with ih in its place
    assert error(h, 1j) > 1  # the same parameter does not satisfy both conditions


def z22_2():
    """On the unit circle the action z^(p−q) is the inverse of the action z^(−p)z̄^(−q) of AC07."""
    from cmath import exp, isclose
    z = exp(0.7j)  # a point of the unit circle that is no root of unity
    def z22(p, q): return z ** (p - q)
    def ac07(p, q): return z ** -p * z.conjugate() ** -q
    types = [(p, q) for p in range(-3, 4) for q in range(-3, 4)]
    assert all(isclose(z22(p, q) * ac07(p, q), 1) for p, q in types)  # the two actions are inverse
    assert not any(isclose(z22(p, q), ac07(p, q)) for p, q in types if p != q)  # they are not equal
    h = 1.3 * z  # off the circle z^(-p) zbar^(-q) also sees the weight p + q
    assert isclose(abs(h ** -1 * h.conjugate() ** -2), 1.3 ** -3)


def os07_1():
    """On a plane wave of a flat torus D = Σ c(eⱼ)∂ⱼ acts by 2πi c(v)."""
    from cmath import exp, pi
    v = (3, -1)  # a dual lattice vector of a flat two-torus, |v|² = 10
    c1, c2 = ((0, 1j), (1j, 0)), ((0, 1), (-1, 0))  # squares −1, anticommuting, as [D,f]² = −|df|² asks in OS07
    apply = lambda A, s: [A[i][0] * s[0] + A[i][1] * s[1] for i in (0, 1)]
    cv = [[v[0] * c1[i][j] + v[1] * c2[i][j] for j in (0, 1)] for i in (0, 1)]  # c(v)
    def D(psi, x, y, h=1e-5):  # c(e₁)∂₁ + c(e₂)∂₂
        dx = [(p - q) / (2 * h) for p, q in zip(psi(x + h, y), psi(x - h, y))]
        dy = [(p - q) / (2 * h) for p, q in zip(psi(x, y + h), psi(x, y - h))]
        return [p + q for p, q in zip(apply(c1, dx), apply(c2, dy))]
    s = [1 + 2j, 0.5 - 1j]  # any spinor
    wave = lambda x, y: [exp(2j * pi * (v[0] * x + v[1] * y)) * t for t in s]
    size = lambda a, b: max(abs(p - q) for p, q in zip(a, b))
    now, got = apply(cv, wave(0.2, 0.7)), D(wave, 0.2, 0.7)
    assert size(got, [2j * pi * t for t in now]) < 1e-4  # D acts by 2πi c(v)
    assert size(got, [2 * pi * t for t in now]) > 1      # and not by 2πc(v)
    square = lambda z: z * z * cv[0][1] * cv[1][0]       # the square of z c(v) is this number
    assert abs(square(2j * pi) - 4 * pi ** 2 * 10) < 1e-9  # eigenvalues 2π|v| and −2π|v|
    assert square(2 * pi).real < 0                         # 2πc(v) has imaginary eigenvalues


def sc15_2():
    """The root number of an odd primitive Dirichlet character."""
    import cmath, math

    def theta(chi, N, t):
        return sum(n * chi[n % N] * math.exp(-math.pi * n * n * t / N) for n in range(1, 80))

    t, roots = 1.3, []
    for N, chi in ((4, [0, 1, 0, -1]), (5, [0, 1, 1j, -1j, -1])):
        inverse = [complex(c).conjugate() for c in chi]
        gauss = sum(chi[a] * cmath.exp(2j * math.pi * a / N) for a in range(N))
        root = gauss / (1j * math.sqrt(N))
        roots.append(root)
        # The Mellin transform turns this rule into the functional equation of SC15.
        assert abs(theta(chi, N, 1 / t) - root * t**1.5 * theta(inverse, N, t)) < 1e-12
        assert abs(abs(root) - 1) < 1e-12
    # It is 1 for the character modulo 4 and another number for the character modulo 5.
    assert abs(roots[0] - 1) < 1e-12 and abs(roots[1] - 1) > 0.1
    # With the same character on both sides the rule fails modulo 5.
    assert abs(theta(chi, 5, 1 / t) - roots[1] * t**1.5 * theta(chi, 5, t)) > 0.1


def sc13_1():
    """For four marked points with sᵣ = 0 the Hamiltonians are affine functions of the eigenvalue of the operator L
    of LI07."""
    from fractions import Fraction as F
    # LI07 has L = d/dx P d/dx + x with P = x(x-1)(x-t). With f = P^(-1/2) y the equation (L - lam) f = 0 becomes y'' + T y = 0.
    def T(x, t, lam):
        q = sum(1/(x - a) for a in (0, 1, t))                 # q = P'/P
        dq = -sum(1/(x - a)**2 for a in (0, 1, t))
        return (x - lam)/(x*(x - 1)*(x - t)) - q*q/4 - dq/2   # y'' + (r - q^2/4 - q'/2) y = 0 for f'' + q f' + r f = 0
    def hamiltonians(t, lam):                                 # simple-pole coefficients of T at 0, 1 and t
        return ((1 + t)/2 - lam)/t, (t/2 - lam)/(1 - t), (F(1, 2) - lam)/(t*(t - 1))
    for t in (F(3), F(-2, 5), F(1, 3)):
        for lam in (F(0), F(2), F(-7, 3)):
            H = hamiltonians(t, lam)
            for x in (F(5), F(1, 2), F(-4, 7)):               # double poles 1/4 = -j(j+1) for j = -1/2, the case s = 0
                assert T(x, t, lam) == sum(F(1, 4)/(x - a)**2 + h/(x - a) for a, h in zip((0, 1, t), H))
            assert sum(H) == 0 and H[1] + t*H[2] == F(-1, 2)  # one of the three is independent, n - 3 = 1
            assert lam not in H                               # the eigenvalue of L itself is none of them here
