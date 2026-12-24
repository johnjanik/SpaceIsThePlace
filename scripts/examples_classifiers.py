"""Exact examples for the packet R3B, classifiers, structure groups, dimensions and points.

Each function belongs to the review in its name. It recomputes a Check or a corrected sentence
and shows that a tempting wrong version fails. Finite computations only. They prove nothing about
infinite cases beyond the argument given in the review.
"""


def cl01_1():
    """Covers of the torus: unlabeled covers are monodromy pairs up to conjugacy."""
    from itertools import permutations, product
    def covers(n):                                       # monodromy pairs of the torus: commuting permutations of n sheets
        S = list(permutations(range(n)))
        mul = lambda a, b: tuple(a[i] for i in b)
        inv = lambda a: tuple(sorted(range(n), key=lambda i: a[i]))
        homs = [(a, b) for a, b in product(S, S) if mul(a, b) == mul(b, a)]
        classes = {frozenset((mul(mul(g, a), inv(g)), mul(mul(g, b), inv(g))) for g in S) for a, b in homs}
        return len(homs), len(classes), len(S)
    # independent count: a connected cover of degree d is a sublattice of index d in Z^2 with Hermite basis (a, b), (0, d/a)
    connected = lambda d: sum(1 for a in range(1, d + 1) if d % a == 0 for b in range(d // a))
    def multisets(n):                                    # unordered unions of connected covers with n sheets in all
        ways = [1] + [0] * n
        for d in range(1, n + 1):
            for _ in range(connected(d)):
                for m in range(d, n + 1): ways[m] += ways[m - d]
        return ways[n]
    for n, expected in ((1, 1), (2, 4), (3, 8), (4, 21)):
        homs, classes, order = covers(n)
        assert classes == multisets(n) == expected       # unlabeled covers = representations up to conjugacy
        if n > 2: assert homs > classes                  # labels over the base point count too much once S_n is nonabelian
        if n > 1: assert homs // order < classes         # dividing by n! counts too little, because covers have automorphisms


def cl02_1():
    """The real plane under the line with first Chern number k on S² has w₂ = k mod 2."""
    from itertools import product
    def mul(p, q):                                       # integer quaternions
        a, b, c, d = p; e, f, g, h = q
        return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
    def rot(q):                                          # matrix of v -> q v q*, a rotation times |q|^2
        w, x, y, z = q
        return ((w*w+x*x-y*y-z*z, 2*(x*y-w*z), 2*(x*z+w*y)), (2*(x*y+w*z), w*w-x*x+y*y-z*z, 2*(y*z-w*x)),
                (2*(x*z-w*y), 2*(y*z+w*x), w*w-x*x-y*y+z*z))
    def w2(k):                                           # the line with first Chern number k on S^2 is glued by the k-fold rotation
        q = (1, 0, 0, 0)
        for _ in range(4 * abs(k)): q = mul(q, (1, 1 if k > 0 else -1, 0, 0))     # quarter turn, lifted to 1 + i or 1 - i
        size = q[0]**2 + q[1]**2 + q[2]**2 + q[3]**2
        assert rot(q) == tuple(tuple(size * (i == j) for j in range(3)) for i in range(3))   # the loop closes in SO(3)
        assert q[1:] == (0, 0, 0)
        return int(q[0] < 0)                             # its lift closes in Spin(3) exactly when w2 = 0
    quarter = rot((1, 1, 0, 0))
    assert quarter == ((2, 0, 0), (0, 0, -2), (0, 2, 0)) # one step is a rotation by a right angle
    assert [w2(k) for k in range(-3, 4)] == [abs(k) % 2 for k in range(-3, 4)]    # w2 = c1 mod 2
    assert w2(1) == 1 and w2(0) == 0                     # same trivial determinant, different w2
    assert w2(2) == 0                                    # w2 = 0 does not make the plane trivial: Euler number 2 is TS^2


def cl05_1():
    """Spin lifts of flat 3-plane bundles on the torus: obstruction w₂, four lifts, fewer absolute classes."""
    from itertools import product
    T = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2), (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
    def mul(x, y):                                       # quaternion units as (sign, axis), axis 0 is the unit 1
        a, b = x[1], y[1]
        s, c = (1, a + b) if a * b == 0 else (-1, 0) if a == b else T[a, b]
        return (x[0] * y[0] * s, c)
    Q8 = list(product((1, -1), range(4)))                # inside Spin(3), it covers the group V4 of half turns in SO(3)
    inv = lambda x: x if x[1] == 0 else (-x[0], x[1])
    flips = lambda i, a: int(a not in (0, i))            # the half turn about axis a changes the sign of coordinate i
    def w2(a, b):                                        # Whitney formula for the three coordinate lines on the torus
        L = [(flips(i, a), flips(i, b)) for i in (1, 2, 3)]
        return sum(L[p][0]*L[q][1] - L[p][1]*L[q][0] for p in range(3) for q in range(p + 1, 3)) % 2
    seen = []
    for a, b in product(range(4), repeat=2):             # oriented flat 3-plane bundles on the torus with monodromy in V4
        lifts = [(x, y) for x in Q8 for y in Q8 if (x[1], y[1]) == (a, b) and mul(x, y) == mul(y, x)]
        assert len(lifts) == (0 if w2(a, b) else 4)      # empty, or a torsor under H^1(T^2, Z/2) of order 4
        absolute = {frozenset((mul(mul(g, x), inv(g)), mul(mul(g, y), inv(g))) for g in Q8) for x, y in lifts}
        seen.append((len(lifts), len(absolute)))
    assert seen.count((0, 0)) == 6                       # an orientation alone does not give a spin structure
    assert seen.count((4, 2)) == 9                       # classes without the comparison identify different lifts


def cl06_1():
    """Free, based and disconnected classes of bundles on graphs, and automorphisms of the right torsor."""
    from itertools import permutations, product
    S3 = list(permutations(range(3))); C3 = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    mul = lambda a, b: tuple(a[i] for i in b)
    inv = lambda a: tuple(sorted(range(3), key=lambda i: a[i]))
    def bundles(G, vertices, edges, base=None):          # transition functions on a graph modulo changes of trivialization
        seen, n = set(), 0                               # with base set, the trivialization over that vertex stays fixed
        for t in product(G, repeat=len(edges)):
            if t in seen: continue
            n += 1
            for g in product(*[C3[:1] if v == base else G for v in range(vertices)]):
                seen.add(tuple(mul(mul(g[b], x), inv(g[a])) for x, (a, b) in zip(t, edges)))
        return n
    circle = (2, [(0, 1), (1, 0)])
    assert bundles(S3, *circle) == 3                     # free classes [S^1, BG] are the conjugacy classes of G
    assert bundles(S3, *circle, base=0) == 6             # based classes are all of pi_1(BG) = G, so they count too much
    assert bundles(C3, *circle) == bundles(C3, *circle, base=0) == 3             # no difference for abelian G
    circles = (3, [(0, 1), (1, 0), (2, 2)])              # two disjoint circles
    assert bundles(S3, *circles) == 9 != 3               # monodromy at one base point misses the other component
    assert bundles(S3, 1, []) == 1                       # one class over a point
    left = [{x: mul(g, x) for x in S3} for g in S3]      # and the automorphisms of the standard right torsor are left translations
    maps = [dict(zip(S3, v)) for v in permutations(S3)]
    assert [f for f in maps if all(f[mul(x, h)] == mul(f[x], h) for x in S3 for h in S3)] == [f for f in maps if f in left]


def cl12_1():
    """A nonsplit unipotent representation of the genus-two surface group with the trivial character."""
    from itertools import product
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    U = lambda x: ((1, x), (0, 1))                       # unipotent matrix, its inverse is U(-x)
    def relation(phi):                                   # product of the two commutators for genus two
        P = U(0)
        for a, b in (phi[:2], phi[2:]):
            for x in (a, b, -a, -b): P = mul(P, U(x))
        return P
    def character(gens, length=4):                       # traces of all words up to the given length
        words = {U(0)}
        for _ in range(length): words |= {mul(w, g) for w in words for g in gens}
        return {w[0][0] + w[1][1] for w in words}
    def invariant(gens):                                 # invariant vectors with entries 0, ..., 4 modulo 5
        act = lambda g, v: tuple((g[i][0] * v[0] + g[i][1] * v[1]) % 5 for i in (0, 1))
        return sum(all(act(g, v) == v for g in gens) for v in product(range(5), repeat=2))
    phi = (1, 0, 2, -3)                                  # a nonzero homomorphism from the surface group to the additive group
    rho = [U(x) for x in phi] + [U(-x) for x in phi]
    assert relation(phi) == U(0)                         # rho is a representation of the surface group
    assert character(rho) == {2} == character([U(0)])    # same point of the character variety as the trivial representation
    assert invariant(rho) == 5                           # one invariant line, so no invariant complement
    assert invariant([U(0)]) == 25 != invariant(rho)     # equal characters do not make the representations isomorphic


def cl19_1():
    """The character 1+ℓ² is trivial modulo ℓ², nontrivial modulo ℓ³ and of finite order at every level."""
    def order(x, n):                                     # multiplicative order modulo n, None when x is no unit
        y, k = x % n, 1
        while y != 1:
            if k > n: return None
            y, k = y * x % n, k + 1
        return k
    for l in (2, 3, 5, 7):
        x = 1 + l**2                                     # image of the generator of the free cyclic quotient
        assert x % l**2 == 1                             # agrees with the trivial character modulo l^2
        assert x % l**3 != 1                             # and differs modulo l^3, so one reduction does not decide
        for m in range(2, 6):
            assert order(x, l**m) == l**(m - 2)          # every reduction factors through a finite cyclic quotient
            assert pow(x, l**(m - 2), l**m) == 1         # compatible with the profinite completion
        assert order(l, l**3) is None                    # the value l is a Betti character over Q_l without finite reductions


def cl16_1():
    """S₃-torsors over 𝔽_q have stabilizers 6, 2, 3 and total mass one, checked on squarefree cubics."""
    from itertools import permutations, product
    from fractions import Fraction as F
    G = list(permutations(range(3)))
    mul = lambda a, b: tuple(a[b[i]] for i in range(3))
    # arrows of the trivial right torsor: bijections f of G with f(xh) = f(x)h. They are the 6 left translations
    arrows = {f for f in permutations(G) if all(f[G.index(mul(x, h))] == mul(f[G.index(x)], h) for x in G for h in G)}
    assert arrows == {tuple(mul(g, x) for x in G) for g in G} and len(arrows) == 6
    # over F_q a torsor is G with Frobenius x -> cx. Conjugate c give isomorphic torsors, arrows are the centralizer of c
    classes = {frozenset(d for d in G if any(mul(g, c) == mul(d, g) for g in G)) for c in G}
    aut = {len(k): sum(mul(g, min(k)) == mul(min(k), g) for g in G) for k in classes}   # class size -> stabilizer
    assert aut == {1: 6, 3: 2, 2: 3} and sum(F(1, a) for a in aut.values()) == 1         # mass q^(-dim G) with dim G = 0
    # squarefree monic cubics over F_q map to BG by their splitting torsor: points = sum over torsors of |twisted cover|/|Aut|
    for q in (5, 7):
        roots = [0]*4
        for a, b, c in product(range(q), repeat=3):
            if (a*a*b*b - 4*b**3 - 4*a**3*c - 27*c*c + 18*a*b*c) % q:
                roots[sum((x**3 + a*x*x + b*x + c) % q == 0 for x in range(q))] += 1
        cover = {1: q*(q-1)*(q-2), 3: q*(q*q-q), 2: q**3-q}   # generators of the algebras of type 1+1+1, 1+2, 3
        assert [roots[3], roots[1], roots[0]] == [F(cover[k], aut[k]) for k in (1, 3, 2)]
        assert sum(roots) == q**3 - q**2 == sum(F(cover[k], aut[k]) for k in aut)
        assert sum(F(cover[k], 6) for k in aut) != sum(roots)   # wrong: stabilizer G at every torsor
        assert roots[3] != sum(roots)                          # wrong: only the trivial torsor


def cl09_1():
    """An elliptic family with constant j that is not constant, and becomes so along s² = t."""
    # t*y^2 = x^3+ax+b over t != 0 is a constant curve descended along s^2 = t by inversion.
    # Its short form is y^2 = x^3 + a t^2 x + b t^3
    for p, a, b in ((7, 1, 1), (11, 1, 3), (13, 2, 5)):
        chi = lambda u: 0 if u % p == 0 else (1 if pow(u, (p-1)//2, p) == 1 else -1)
        trace = lambda A, B: -sum(chi(x**3 + A*x + B) for x in range(p))
        j = lambda A, B: 1728*4*A**3*pow(4*A**3 + 27*B*B, -1, p) % p
        T = range(1, p)
        fam = {t: (a*t*t % p, b*t**3 % p) for t in T}
        E = trace(a, b)
        assert a*b % p and (4*a**3 + 27*b*b) % p and E != 0
        assert {j(*fam[t]) for t in T} == {j(a, b)}            # the map to the j-line is constant
        assert all(trace(*fam[t]) == chi(t)*E for t in T)      # Frobenius on H^1 changes by the sign of t
        assert all(trace(*fam[s*s % p]) == E for s in T)       # constant after pullback along s^2 = t
        iso = lambda t: any((a*u**4 - fam[t][0]) % p == 0 == (b*u**6 - fam[t][1]) % p for u in T)
        assert all(iso(t) == (chi(t) == 1) for t in T)         # pointed isomorphism with the constant fiber over F_p
        assert not all(iso(t) for t in T)                      # wrong: equal j gives equal families
        assert sum(trace(*fam[t]) for t in T) == 0 != (p-1)*E  # wrong: the constant family has the same total
        two = lambda A, B: sum((x**3 + A*x + B) % p == 0 for x in range(p))
        assert {two(*fam[t]) for t in T} == {two(a, b)}        # -I is trivial on E[2], so 2-torsion misses the twist


def cl14_1():
    """Without flatness the subschemes near a point of the plane are one too many for a tangent space."""
    from itertools import product
    # closed subschemes Z of the plane over F_p[e], e^2 = 0, whose special fiber is the reduced origin.
    # Their ideals contain m^2 for m = (e,x,y), so they are the subspaces W of m/m^2 with W + <e> = m/m^2
    for p in (2, 3):
        V = list(product(range(p), repeat=3)); e = (1, 0, 0)
        span = lambda *g: frozenset(tuple(sum(c*v[i] for c, v in zip(k, g)) % p for i in range(3))
                                    for k in product(range(p), repeat=len(g)))
        subspaces = {span(v, w) for v in V for w in V} | {frozenset(V)}
        plus_e = lambda W: {tuple((w[i] + c*e[i]) % p for i in range(3)) for w in W for c in range(p)}
        near = [W for W in subspaces if len(plus_e(W)) == p**3]
        # O_Z = F_p[e,x,y]/(W, m^2) is flat over F_p[e] exactly when e stays nonzero in it
        flat = {W for W in near if e not in W}
        moved = {span((-a % p, 1, 0), (-b % p, 0, 1)) for a in range(p) for b in range(p)}
        assert flat == moved and len(flat) == p**2          # the points x = ae, y = be: two directions of motion
        lone = [W for W in near if W not in flat]
        assert lone == [frozenset(V)]                       # Z inside e = 0: polynomial 1 on the only fiber, not flat
        assert len(near) == p**2 + 1                        # wrong version without flatness has one point more
        assert all(len(near) != p**k for k in range(6))     # and is no vector space, so no tangent space


def cl10_1():
    """The pairing on A[N] is perfect for every N only for a principal polarization, and the dimension is
    g(g+1)/2."""
    from itertools import product
    from math import gcd
    # polarization of type (1,d) on a complex abelian surface: the induced pairing on A[N] = (Z/N)^4
    def radical(d, N):
        E = lambda v, w: (v[0]*w[2] - v[2]*w[0] + d*(v[1]*w[3] - v[3]*w[1])) % N
        basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
        return sum(all(E(v, u) == 0 for u in basis) for v in product(range(N), repeat=4))
    assert all(radical(1, N) == 1 for N in range(2, 7))                              # principal: perfect on every A[N]
    assert all(radical(d, N) == gcd(d, N)**2 for d in (2, 3) for N in range(2, 7))   # kernel of the polarization in A[N]
    assert radical(3, 3) == 9 and radical(3, 2) == 1                                 # wrong: one level N decides
    # first-order motions of the Lagrangian subspace F^1 in H^1: graphs of B on which the pairing vanishes
    def motions(g, p, polarized=True):
        n = 0
        for B in product(range(p), repeat=g*g):
            rows = [[int(i == j) for j in range(g)] + list(B[i*g:i*g+g]) for i in range(g)]
            w = lambda v, u: sum(v[i]*u[g+i] - v[g+i]*u[i] for i in range(g)) % p
            n += not polarized or all(w(v, u) == 0 for v in rows for u in rows)
        return n
    assert [motions(g, 2) for g in (1, 2, 3)] == [2**1, 2**3, 2**6]                  # g(g+1)/2 = 1, 3, 6
    assert motions(2, 3) == 3**3
    assert motions(3, 2, polarized=False) == 2**9 != 2**6                            # wrong: forget the polarization


def cl20_1():
    """The order of a rank-one Frobenius matrix is invariant at a rational leg, at a point of degree two
    only the orbit sum is."""
    from itertools import product
    # F_4 = {0,1,w,w+1} written 0..3, q = 2. Polynomials in u are coefficient lists, lowest degree first
    def m(a, b):
        r = (a if b & 1 else 0) ^ ((a << 1) if b & 2 else 0)
        return r ^ 7 if r & 4 else r
    def mul(f, g):
        h = [0]*(len(f) + len(g) - 1)
        for (i, a), (j, b) in product(enumerate(f), enumerate(g)): h[i+j] ^= m(a, b)
        return h
    def order(f, a, n=0):                                  # multiplicity of the root a, by synthetic division
        quo, r = [], 0
        for c in reversed(f): r = m(r, a) ^ c; quo.append(r)
        return n if r else order(quo[-2::-1], a, n+1)
    at = lambda f, a: order(f[0], a) - order(f[1], a)
    x, y, w = 0, 1, 2
    arrow, inverted = ([0, 1], [1, 1]), ([1, 1], [0, 1])   # L -> sigma*L for L = O with L(x-y) = (u-1)/u * O
    assert (at(arrow, x), at(arrow, y)) == (1, -1) and (at(inverted, x), at(inverted, y)) == (-1, 1)
    changed = set()
    for g in (list(g) for g in product(range(4), repeat=3) if any(g)):
        b = mul(inverted[0], [m(c, c) for c in g]), mul(inverted[1], g)   # b -> g^(-1) b sigma(g), sigma fixes u
        assert at(b, y) == 1 and at(b, x) == -1            # rational legs keep their order, only y has the bound +1
        assert at(b, w) + at(b, m(w, w)) == 0              # at a point of degree two only the orbit sum is kept
        changed.add(at(b, w))
    assert changed != {0}                                  # wrong: the order at a nonrational point is an invariant


def cl11_1():
    """Effective divisors of degree two count line bundles with stabilizer 𝔾_m, for g = 0 and g = 1."""
    from fractions import Fraction as F
    from itertools import product
    # genus one curve y^2 = x^3+ax+b: points over F_p and over F_p[r], r^2 = n a nonsquare
    def points(p, a, b):
        n = next(k for k in range(2, p) if pow(k, (p-1)//2, p) == p-1)
        mul = lambda s, t: ((s[0]*t[0] + n*s[1]*t[1]) % p, (s[0]*t[1] + s[1]*t[0]) % p)
        K = list(product(range(p), repeat=2)); roots = {}
        for s in K: roots[mul(s, s)] = roots.get(mul(s, s), 0) + 1
        f = lambda x: tuple((c + a*d + e) % p for c, d, e in zip(mul(mul(x, x), x), x, (b, 0)))
        return 1 + sum((y*y - x**3 - a*x - b) % p == 0 for x, y in K), 1 + sum(roots.get(f(x), 0) for x in K)
    effective = lambda N1, N2: F(N1*N1 + N2, 2)            # effective divisors of degree two, from the points
    # such a divisor is a nonzero section of some L of degree two, up to the scalars Aut(L)
    for p, a, b in ((5, 1, 1), (7, 1, 3), (11, 2, 5)):
        N1, N2 = points(p, a, b)
        assert effective(N1, N2) == N1*F(p**2 - 1, p - 1)  # N1 points of Pic^2 with h^0 = 2 and stabilizer G_m
        assert effective(N1, N2) != N1*(p**2 - 1)          # wrong: the stack without its scalar automorphisms
        assert effective(N1, N2) != F(p**2 - 1, p - 1)     # wrong: one class in each degree, as in genus zero
    for q in (3, 4, 5, 7):                                 # q = 2 has only the scalar 1 and shows nothing
        line = effective(q + 1, q*q + 1)
        assert line == F(q**3 - 1, q - 1)                  # P^1: one class, h^0 = 3, stabilizer G_m, so the stack is BG_m
        assert line != q**3 - 1                            # wrong: no scalar automorphisms


def sg03_1():
    """The null cone returns a form of signature (2,1) up to a positive factor, in signature (1,1) the sign
    is lost too."""
    from fractions import Fraction as F
    from itertools import combinations_with_replacement as CR
    def rank(M):
        M=[[F(x) for x in r] for r in M]; k=0
        for c in range(len(M[0])):
            p=next((i for i in range(k,len(M)) if M[i][c]),None)
            if p is None: continue
            M[k],M[p]=M[p],M[k]
            for i in range(k+1,len(M)): M[i]=[x-M[i][c]/M[k][c]*y for x,y in zip(M[i],M[k])]
            k+=1
        return k
    def family(d,null):                    # dimension of the quadratic forms that vanish on all given null vectors
        n=len(d); assert all(sum(a*x*x for a,x in zip(d,v))==0 for v in null)
        return n*(n+1)//2-rank([[v[i]*v[j] for i,j in CR(range(n),2)] for v in null])
    def signature(d): return sum(x>0 for x in d),sum(x<0 for x in d)
    def minus(d): return [-x for x in d]
    g=(1,1,-1); h=(1,-1)
    assert family(g,[(1,0,1),(1,0,-1),(0,1,1),(0,1,-1),(3,4,5)])==1    # only the multiples f·g remain
    assert signature(minus(g))!=signature(g)                            # p≠q: the signature forces f>0
    assert family(h,[(1,1),(1,-1)])==1
    assert signature(minus(h))==signature(h)                            # p=q: g and −g cannot be told apart
    assert family((1,1),[(0,0)])==3                                     # a definite form has no cone to remember it


def sg12_1():
    """The flat Klein bottle has trivial restricted holonomy, but its full holonomy contains a reflection."""
    from itertools import product
    I,R=((1,0),(0,1)),((-1,0),(0,1))
    def ap(A,v): return tuple(sum(p*q for p,q in zip(r,v)) for r in A)
    def mul(g,h):                                      # composition of the maps x ↦ Ax+t
        (A,s),(B,t)=g,h
        return tuple(zip(*(ap(A,c) for c in zip(*B)))),tuple(x+y for x,y in zip(ap(A,t),s))
    a,b,A,B,e=(I,(1,0)),(R,(0,1)),(I,(-1,0)),(R,(0,-1)),(I,(0,0))
    assert mul(a,A)==mul(b,B)==e and mul(mul(b,a),B)==A
    G={e}
    for _ in range(6): G|={mul(g,x) for g in G for x in (a,b,A,B)}
    assert all(t[1]%2==1 for L,t in G if L==R)         # a reflection always moves y, so the action is free
    full,restricted={L for L,t in G},{I}               # the metric is flat: contractible loops act trivially
    def fixed(H): return {v for v in product((-1,0,1),repeat=2) if all(ap(L,v)==v for L in H)}
    def det(L): return L[0][0]*L[1][1]-L[0][1]*L[1][0]
    assert full=={I,R}
    assert fixed(full)=={(0,-1),(0,0),(0,1)}           # only multiples of ∂y are parallel fields on the quotient
    assert (1,0) in fixed(restricted)-fixed(full)      # restricted holonomy alone would admit ∂x
    assert {det(L) for L in restricted}=={1} and {det(L) for L in full}=={1,-1}   # and it misses the orientation


def sg06_1():
    """A closed form with a compatible J and a positive metric need not be Kähler."""
    from fractions import Fraction as F
    def ap(M,v): return [sum(m*x for m,x in zip(r,v)) for r in M]
    def J(a): return [[0,-1,0,0],[1,0,0,0],[0,0,0,-1/a],[0,0,a,0]]         # Je1=e2, Je3=a e4
    def w(X,Y): return X[0]*Y[1]-X[1]*Y[0]+X[2]*Y[3]-X[3]*Y[2]             # constant coefficients, so dω=0
    E=[[F(i==j) for i in range(4)] for j in range(4)]; Z=[0]*4
    for a in (F(1,3),F(1),F(5,2)):
        g=[[w(x,ap(J(a),y)) for y in E] for x in E]                        # g(X,Y)=ω(X,JY)
        assert g==[[d*(i==j) for j in range(4)] for i,d in enumerate((1,1,a,1/a))]
        assert all(w(ap(J(a),x),x)<0 for x in E)                           # ω(JX,Y) would be negative definite
    J0=J(F(1))
    def bracket(X,dX,Y,dY): return [X[0]*q-Y[0]*p for p,q in zip(dX,dY)]    # coefficients depend on x1 only
    def N(X,Y,J1):                                                         # Nijenhuis tensor at x1=0, J1 is the x1-derivative of J
        A,dA,B,dB=ap(J0,X),ap(J1,X),ap(J0,Y),ap(J1,Y)
        p,q,r=bracket(A,dA,B,dB),ap(J0,bracket(A,dA,Y,Z)),ap(J0,bracket(X,Z,B,dB))
        return [x-y-z for x,y,z in zip(p,q,r)]
    J1=[Z,Z,[0,0,0,1],[0,0,1,0]]                                           # a=exp(x1): a′=1 and (−1/a)′=1 at x1=0
    assert N(E[0],E[2],J1)==E[2]                                           # closed and positive, but not integrable
    assert all(N(x,y,[Z]*4)==Z for x in E for y in E)                      # with constant a the test passes


def sg09_1():
    """A positive three-form has a 14-dimensional stabilizer and a definite form, a changed sign keeps 14
    and loses positivity."""
    from fractions import Fraction as F
    from itertools import combinations as C
    def form(T):
        r={}
        for I,c in T:
            if len(set(I))==len(I): K=tuple(sorted(I)); r[K]=r.get(K,0)+c*(-1)**sum(a>b for a,b in C(I,2))
        return {K:c for K,c in r.items() if c}
    def rank(rows):
        P={}
        for r in rows:
            while r:
                k=min(r); t=r[k]
                if k not in P: P[k]={K:F(v)/t for K,v in r.items()}; break
                r={K:v for K in r.keys()|P[k].keys() if (v:=r.get(K,0)-t*P[k].get(K,0))}
        return len(P)
    def moved(f,a,b): return form([(I[:k]+(b,)+I[k+1:],c) for I,c in f.items() for k in range(len(I)) if I[k]==a])
    def read(t): return form([(tuple(int(c)-1 for c in w[1:]),int(w[0]+'1')) for w in t.split()])
    def stab(f): return 49-rank([moved(f,a,b) for a in range(7) for b in range(7)])
    def hook(a,f): return form([(I[:k]+I[k+1:],(-1)**k*c) for I,c in f.items() for k in range(len(I)) if I[k]==a])
    def square(f,a): return sum(x*y*z*(1 if len(set(I+J+K))==7 else 0)*(-1)**sum(p>q for p,q in C(I+J+K,2)) for I,x in hook(a,f).items() for J,y in hook(a,f).items() for K,z in f.items())
    model=read('+123 +145 +167 +246 -257 -347 -356'); split=read('-123 +145 +167 +246 -257 -347 -356')
    assert stab(model)==14 and [square(model,a) for a in range(7)]==[6]*7   # (u⌟φ)∧(u⌟φ)∧φ = 6|u|²vol
    assert stab(split)==14 and {square(split,a)>0 for a in range(7)}=={True,False}   # open orbit, but not positive
    assert stab(read('+123 +145 +167 +246 -257 -347'))==15   # without the last term the orbit has dimension 34 and is not open


def sg10_1():
    """Flat transport preserves the 7+21 decomposition of two-forms for a constant Cayley form, not for a
    rotating one."""
    from fractions import Fraction as F
    from itertools import combinations as C
    def sgn(I): return (-1)**sum(a>b for a,b in C(I,2))
    def T(O):                                  # β ↦ ★(Ω∧β) on two-forms, eigenvalue 3 on Λ²₇ and −1 on Λ²₂₁
        M={}
        for K,c in O.items():
            rest=set(range(8))-set(K)
            for p in C(sorted(rest),2): q=tuple(sorted(rest-set(p))); M[p,q]=M.get((p,q),0)+c*sgn(K+p+q)
        return {k:v for k,v in M.items() if v}
    def turn(O,a,b,c,s):                       # rotate the coordinates a,b by the angle with cosine c and sine s
        r={}
        for K,v in O.items():
            L=[((),v)]
            for k in K: L=[(I+(j,),x*y) for I,x in L for j,y in {a:((a,c),(b,-s)),b:((a,s),(b,c))}.get(k,((k,1),))]
            for I,x in L:
                if len(set(I))==4: J=tuple(sorted(I)); r[J]=r.get(J,0)+x*sgn(I)
        return {K:v for K,v in r.items() if v}
    def splits(M):                             # M²=2M+3 with trace 0 on 28 dimensions gives multiplicities 7 and 21
        P=list(C(range(8),2)); return all(M.get((p,p),0)==0 for p in P) and all(sum(M.get((p,r),0)*M.get((r,q),0) for r in P)==2*M.get((p,q),0)+3*(p==q) for p in P for q in P)
    O={tuple(int(c) for c in w[1:]):int(w[0]+'1') for w in '+0123 +0145 +0167 +2345 +2367 +4567 +0246 -0257 -0347 -0356 -1247 -1256 -1346 +1357'.split()}
    c,s=F(3,5),F(4,5); moving=turn(O,0,1,c,s)
    assert splits(T(O)) and splits(T(moving))  # both forms are admissible for the same flat metric
    assert T(moving)!=T(O)                     # so the identity transport does not match the two decompositions
    assert turn(moving,2,3,c,-s)==O            # the opposite turn in a second plane lands in Spin(7) and restores Ω


def sg13_1():
    """Stabilizers along Sp(2) ⊂ SU(4) ⊂ Spin(7) have dimensions 10, 15, 21, and two wrong four-forms give
    13 and 15."""
    from fractions import Fraction as F
    from itertools import combinations as C
    def form(T):
        r={}
        for I,c in T:
            if len(set(I))==len(I): K=tuple(sorted(I)); r[K]=r.get(K,0)+c*(-1)**sum(a>b for a,b in C(I,2))
        return {K:c for K,c in r.items() if c}
    def rank(rows):
        P={}
        for r in rows:
            while r:
                k=min(r); t=r[k]
                if k not in P: P[k]={K:F(v)/t for K,v in r.items()}; break
                r={K:v for K in r.keys()|P[k].keys() if (v:=r.get(K,0)-t*P[k].get(K,0))}
        return len(P)
    def moved(f,a,b): return form([(I[:k]+(b,)+I[k+1:],c) for I,c in f.items() for k in range(len(I)) if I[k]==a])
    def wedge(f,g): return form([(I+J,a*b) for I,a in f.items() for J,b in g.items()])
    def mix(*fs): return form([(K,c*v) for c,f in fs for K,v in f.items()])
    def stab(*fs): return 64-rank([{(i,)+K:v for i,f in enumerate(fs) for K,v in moved(f,a,b).items()} for a in range(8) for b in range(8)])
    w=[form([((s+x,s+y),c) for s in (0,4) for x,y,c in t]) for t in ([(0,1,1),(2,3,1)],[(0,2,1),(1,3,-1)],[(0,3,1),(1,2,1)])]
    a,b,c=(wedge(x,x) for x in w); h=F(1,2); re,im=mix((h,b),(-h,c)),wedge(w[1],w[2]); cayley=mix((h,a),(1,re))
    assert [stab(*w),stab(w[0],re,im),stab(cayley)]==[10,15,21] and wedge(cayley,cayley)=={tuple(range(8)):14}
    assert stab(mix((h,a),(h,b),(h,c)))==13     # three plus signs: the four-form of Sp(2)Sp(1)
    assert stab(mix((1,a),(1,re)))==15          # ω² without the factor 1/2 is no Cayley form


def zd05_1():
    """The middle-thirds exponent lies between 5/8 and 2/3, and a homeomorphic set stays below 5/9."""
    from itertools import product
    # Exponent s = p/q. The 2^k basic intervals of length b^-k cost (2^q/b^p)^(k/q), which shrinks exactly when 2^q < b^p.
    def cover_shrinks(b, p, q): return 2**q < b**p
    # Mass principle: if mass <= diameter^s for hulls of consecutive basic intervals, no cover costs less than 1.
    def mass_bound(b, p, q, m):
        x = sorted(sum(d*b**i for i, d in enumerate(w)) for w in product((0, b-1), repeat=m))   # left ends, unit b^-m
        n = len(x)                                                                              # each interval has mass 1/n
        return all((j-i+1)**q * b**(m*p) <= (x[j]-x[i]+1)**p * n**q for i in range(n) for j in range(i, n))
    # Middle thirds: covers give s < 2/3 and the uniform measure gives s >= 5/8, around log 2/log 3 = 0.6309...
    assert cover_shrinks(3, 2, 3) and all(mass_bound(3, 5, 8, m) for m in range(1, 7))
    assert not mass_bound(3, 2, 3, 1) and not cover_shrinks(3, 5, 8)       # the two bounds cannot be exchanged
    # Ratio 1/4 uses the same strings of two digits, so the set is homeomorphic. Its exponent is 1/2.
    assert cover_shrinks(4, 5, 9) and all(mass_bound(4, 1, 2, m) for m in range(1, 7))
    # Tempting: homeomorphic sets share the exponent. At s = 5/9 the quarters set has measure zero, the thirds set has not.
    assert not cover_shrinks(3, 5, 9) and mass_bound(3, 5, 9, 6)


def zd16_1():
    """The countable set {0} ∪ {1/n} needs about 1/√ε intervals, the Cantor set exactly 2ᵏ at scale 3^(−k)."""
    from fractions import Fraction as F
    from itertools import product
    def count(M):                          # least number of intervals of length 2e, e = 1/M^2, that cover {0} and all 1/n
        e, n, c = F(2, M*M), 1, 1          # greedy from the right is optimal: an interval ends at the largest uncovered point 1/n
        while F(1, n) > e:                 # as soon as 1/n <= 2e the interval reaches 0 and covers the infinite tail
            n, c = 1//(F(1, n)-e) + 1, c+1
        return c
    Ms = [2**i for i in range(2, 10)]
    assert all(M <= count(M) <= 2*M for M in Ms)                    # order e^(-1/2), box dimension 1/2
    # Tempting: a countable set has box dimension 0 as it has Hausdorff dimension 0. Even the exponent 1/4 is too small.
    assert not all(count(M)**2 <= 4*M for M in Ms)
    # The lower bound of the Check: gaps 1/(n(n+1)) exceed 2e for all n <= M/2, so M/2 points need M/2 intervals.
    assert all(F(1, n*(n+1)) > F(2, M*M) for M in Ms for n in range(1, M//2+1))
    def cantor(k, m):                      # middle thirds at radius 3^-k, end points of level m in units 3^-m
        x = sorted(sum(d*3**i for i, d in enumerate(w)) + s for w in product((0, 2), repeat=m) for s in (0, 1))
        c, end = 0, -1
        for y in x:
            if y > end: c, end = c+1, y + 2*3**(m-k)
        return c
    assert all(cantor(k, k+3) == 2**k for k in range(1, 7))         # exactly 2^k, exponent log 2/log 3 at these scales


def zd17_1():
    """Fiber dimension is constant for a smooth projection and jumps over the origin for (x,y) ↦ (x,xy)."""
    from itertools import product
    def fibers(p, f, df):                  # value -> sizes of the kernel of the derivative at the points of the fiber over F_p
        out, plane = {}, list(product(range(p), repeat=2))
        for P in plane:
            out.setdefault(f(P), []).append(sum(all(c % p == 0 for c in df(P, v)) for v in plane))
        return out
    for p in (3, 5, 7):
        # Smooth projection: every fiber has p points and relative differentials of rank one at each of them.
        pr = fibers(p, lambda P: P[0], lambda P, v: (v[0],))
        assert len(pr) == p and all(k == [p]*p for k in pr.values())
        # (x,y) -> (x,xy) is not smooth at x = 0. Over the origin the fiber is a line, elsewhere at most a point.
        b = fibers(p, lambda P: (P[0], P[0]*P[1] % p), lambda P, v: (v[0], P[1]*v[0] + P[0]*v[1]))
        assert b[0, 0] == [p]*p and all(k == [1] for a, k in b.items() if a != (0, 0))
        assert not any((0, c) in b for c in range(1, p))            # empty fibers over the rest of the line x = 0
        # Tempting: relative dimension is dim source - dim target = 2 - 2 = 0 at every point. The origin refutes it.
        assert not all(len(k) == 1 for k in b.values())


def zd20_1():
    """Rank two bundles on ℙ¹: h¹−h⁰ is −4 for every type and the weighted count has order q^(−4)."""
    from fractions import Fraction as F
    h0, h1 = (lambda n: max(n+1, 0)), (lambda n: max(-n-1, 0))      # cohomology of O(n) on P1
    # A rank two bundle on P1 is O(a)+O(b) with m = a-b >= 0, and ad P = End has the summands O, O, O(m), O(-m).
    H0 = [2*h0(0) + h0(m) + h0(-m) for m in range(12)]
    H1 = [2*h1(0) + h1(m) + h1(-m) for m in range(12)]
    assert {x - y for x, y in zip(H1, H0)} == {-4}                  # (g-1) dim GL2 at g = 0, for every type and degree
    # Tempting: count tangent directions h1 alone, or subtract one dimension of scalars. Both change with the bundle.
    assert len(set(H1)) > 1 and len({x - 1 for x in H1}) > 1 and -4 not in H1
    # Independent check by points over F_q: sum of 1/#Aut over all types of one degree, with the geometric tail added.
    def aut(q, m): return (q*q-1)*(q*q-q) if m == 0 else (q-1)**2 * q**(m+1)
    for q in (2, 3, 4, 5, 7, 8, 9):
        mass = [sum(F(1, aut(q, m)) for m in range(d, 40, 2)) + F(1, (q-1)**2 * q**(41+d)) / (1 - F(1, q*q)) for d in (0, 1)]
        assert mass[0] == mass[1] == F(1, (q-1)**2 * (q*q-1))       # the same in even and odd degree
        assert 1 <= mass[0] * q**4 <= 6                             # order q^-4, so stack dimension -4
    assert [(g-1)*4 for g in (0, 1, 2, 3, 10)] == [-4, 0, 4, 8, 36]


def zd21_1():
    """Orbit count and stack count differ by the stabilizer dimension, and invariants miss orbits."""
    from fractions import Fraction as F
    from itertools import product
    def orbits(p, act, X):
        seen, n = set(), 0
        for x in X:
            if x not in seen: n += 1; seen |= {act(t, x) for t in range(1, p)}
        return n
    trivial, scale = (lambda p: lambda t, x: x), (lambda p: lambda t, x: tuple(t*c % p for c in x))
    for p in (3, 5, 7, 11):
        line, plane = list(range(p)), list(product(range(p), repeat=2)); off = [x for x in plane if any(x)]
        stack = lambda X: F(len(X), p-1)                             # points of [X/Gm] weighted by 1/#Aut
        # Trivial action on the line: orbits form a line, the stack count p/(p-1) stays below 2. Dimensions 1 and 0, s = 1.
        assert orbits(p, trivial(p), line) == p and 1 < stack(line) < 2
        # Scaling off the origin: stabilizers are trivial and both counts are those of P1. Dimensions 1 and 1, s = 0.
        assert orbits(p, scale(p), off) == stack(off) == p+1
        # Tempting: the invariant ring of the whole plane describes its orbits. A monomial of weight 0 is constant.
        assert [m for m in product(range(6), repeat=2) if sum(m) == 0] == [(0, 0)] and orbits(p, scale(p), plane) == p+2
        # BGL2 has one class and count 1/#GL2, of order p^-4. Tempting: one class, so dimension zero.
        gl2 = p**4 - sum((a*d - b*c) % p == 0 for a, b, c, d in product(range(p), repeat=4)) if p < 7 else (p*p-1)*(p*p-p)
        assert gl2 == (p*p-1)*(p*p-p) and F(1, p**4) < F(1, gl2) < F(2, p**4) and F(1, gl2) < F(1, p**3)


def zd07_1():
    """Kernel minus cokernel is d−r for every derivative, kernel and classical zero locus vary."""
    from itertools import product
    def dims(M, d, r, p=3):                # kernel and cokernel dimension of an r x d matrix over F_3, both by counting
        im = {}
        for v in product(range(p), repeat=d):
            w = tuple(sum(M[i*d+j]*v[j] for j in range(d)) % p for i in range(r)); im[w] = im.get(w, 0) + 1
        log = {p**k: k for k in range(6)}
        return log[im[(0,)*r]], r - log[len(im)]
    for d, r in ((1, 0), (1, 1), (1, 2), (2, 1), (2, 2), (3, 1)):
        D = {dims(M, d, r) for M in product(range(3), repeat=d*r)}
        assert {k - c for k, c in D} == {d - r}                      # the Euler rank is d-r for every derivative
        if r: assert len({k for k, c in D}) > 1                      # tempting: tangent directions alone, they vary
    # One classical line with two structures: zero section of a rank two bundle, and the smooth line itself.
    assert dims((0, 0), 1, 2) == (1, 2) and dims((), 1, 0) == (1, 0)          # 1-2 = -1 and 1-0 = 1
    # Sections x, x^2, 0 of the trivial line bundle on the line, at the zero x = 0 over F_5: number of zeros, derivative.
    S = {'x': (lambda x: x, 1), 'x^2': (lambda x: x*x, 0), '0': (lambda x: 0, 0)}
    row = {n: (sum(f(x) % 5 == 0 for x in range(5)), dims((a,), 1, 1)) for n, (f, a) in S.items()}
    assert row == {'x': (1, (0, 0)), 'x^2': (1, (1, 1)), '0': (5, (1, 1))}
    # Tempting: the virtual dimension 0 is the classical one. The zero section has the whole line as zero locus.
    assert all(k - c == 0 for _, (k, c) in row.values()) and row['0'][0] == 5 != row['x'][0]


def zd10_1():
    """Growth of k[x,y] for two generating subspaces, of a free algebra and of an enveloping algebra with
    partition growth."""
    def ball(gens, mul, one, n):            # dim V^k for k <= n, V spanned by 1 and monomials
        B, out = {one}, [1]
        for _ in range(n):
            B = B | {mul(b, g) for b in B for g in gens}
            out.append(len(B))
        return out
    add = lambda a, b: (a[0]+b[0], a[1]+b[1])
    N = 12
    V = ball([(1, 0), (0, 1)], add, (0, 0), 2*N)          # V = <1, x, y> in k[x,y]
    W = ball([(1, 0), (0, 1), (2, 0)], add, (0, 0), N)    # W = <1, x, y, x^2>
    assert V == [(n+1)*(n+2)//2 for n in range(2*N+1)]
    assert W == [(n+1)**2 for n in range(N+1)]
    assert all(V[n] <= W[n] <= V[2*n] for n in range(N+1))          # V^n in W^n in V^(2n)
    assert all(n*n <= 2*V[n] <= 6*n*n for n in range(1, 2*N+1))     # exponent two for both
    assert ball("xy", lambda a, b: a+b, "", N) == [2**(n+1)-1 for n in range(N+1)]
    # tempting and false: the count is an invariant of the algebra
    assert all(V[n] != W[n] for n in range(1, N+1))
    # tempting and false: an infinite value needs exponential growth. Enveloping algebra of
    # [e_i,e_j]=(j-i)e_(i+j), i > 0, generated by e_1, e_2: P(n) <= dim V^n <= P(2n), P sums partitions
    p = [1] + [0]*1000
    for k in range(1, 1001):
        for m in range(k, 1001): p[m] += p[m-k]
    assert 1000**10 < sum(p) and sum(p)*10**1000 < 11**1000


def zd11_1():
    """Trace dimension of projective modules over 2 × 2 matrices against vector dimension, with the outer
    trace left unnormalized."""
    from fractions import Fraction as F
    def mul(A, B): return [[sum(x*y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
    def rank(A):
        A, r = [list(x) for x in A], 0
        for c in range(len(A[0])):
            i = next((i for i in range(r, len(A)) if A[i][c]), None)
            if i is None: continue
            A[r], A[i] = A[i], A[r]
            for j in range(r+1, len(A)): A[j] = [x - A[j][c]/A[r][c]*y for x, y in zip(A[j], A[r])]
            r += 1
        return r
    def proj(vs):                 # projection in M_n(M), M = 2 x 2 matrices, onto orthogonal vectors
        k = range(len(vs[0])); return [[sum(F(v[i]*v[j], sum(x*x for x in v)) for v in vs) for j in k] for i in k]
    def dim(p, outer=1):          # sum of tau(p_ii), tau = half the trace of the 2 x 2 diagonal block
        return sum((p[i][i]+p[i+1][i+1])/2 for i in range(0, len(p), 2))/outer
    def vect(p):                  # vector dimension of p M^n: rank of x -> px on 2n x 2 matrices
        k = range(2*len(p)); return rank([[p[i//2][j//2]*(i % 2 == j % 2) for j in k] for i in k])
    u, v, w = (1, 2, 2, 0), (2, 1, -2, 0), (0, 0, 0, 1)
    for vs in ([(1, 0)], [(1, 2)], [(1, 0), (0, 1)], [u], [u, v], [u, v, w]):
        p = proj(vs); assert mul(p, p) == p and dim(p) == F(vect(p), 4)     # M has the values 1 and 4
    assert dim(proj([(1, 0)])) == F(1, 2) and dim(proj([u, v, w])) == dim(proj([u, v])) + dim(proj([w]))
    p, q = proj([(1, 2)]), proj([(1, 2, 0, 0)])        # pM and qM^2 are the same module
    assert vect(p) == vect(q) == 2 and dim(p) == dim(q)
    assert dim(p, 1) != dim(q, 2)          # tempting and false: normalize the outer matrix trace too


def zd24_1():
    """Fisher rank by exact derivatives: kept by a map with smooth inverse, lost by the cube."""
    from fractions import Fraction as F
    class D:                                # dual numbers a + b*e give exact first derivatives
        def __init__(s, a, b=0): s.a, s.b = F(a), F(b)
        def __add__(s, o): o = o if isinstance(o, D) else D(o); return D(s.a+o.a, s.b+o.b)
        def __mul__(s, o): o = o if isinstance(o, D) else D(o); return D(s.a*o.a, s.a*o.b+s.b*o.a)
        __radd__, __rmul__ = __add__, __mul__
    def fisher(law, t):                     # sum over outcomes of (dp)(dp)/p at the parameter t
        k = range(len(t)); d = [law(*[D(x, i == j) for j, x in enumerate(t)]) for i in k]
        return [[sum(x.b*y.b/x.a for x, y in zip(d[i], d[j])) for j in k] for i in k]
    def rank(G):
        if len(G) == 1 or G[0][0]*G[1][1] == G[0][1]*G[1][0]: return int(any(map(any, G)))
        return 2
    bern = lambda p: [p, 1+(-1)*p]
    law = lambda a, b: [F(1, 3)+a, F(1, 3)+b, F(1, 3)+(-1)*(a+b)]
    assert all(fisher(bern, [p]) == [[1/(p*(1-p))]] for p in (F(1, 3), F(1, 2), F(5, 7)))
    assert rank(fisher(lambda p, u: bern(p), [F(1, 3), 0])) == 1        # two parameters, one unused
    pair = lambda a, b: [x*y for x in law(a, b) for y in law(a, b)]     # two independent observations
    assert fisher(pair, (0, 0)) == [[2*x for x in r] for r in fisher(law, (0, 0))]
    for t in ((0, 0), (F(1, 9), 0), (0, F(1, 9))):                      # smooth inverse (a-b^2, b)
        assert rank(fisher(lambda a, b: law(a+b*b, b), t)) == rank(fisher(law, t)) == 2
    cube = lambda a, b: law(a*a*a, b)       # smooth and bijective, the inverse is not smooth at a = 0
    assert rank(fisher(cube, (F(1, 9), 0))) == 2
    assert rank(fisher(cube, (0, 0))) == 1  # tempting and false: smooth and invertible keeps the rank


def zd19_1():
    """The carry class of a cyclic quotient dies under inflation, so the value of the profinite completion
    of ℤ is one."""
    def homs(n, l): return [a for a in range(l) if n*a % l == 0]      # homomorphisms Z/n -> Z/l
    for l in (2, 3, 5):
        for n in (l, l*l):
            m = n*l
            c = lambda i, j: (i % n + j % n)//n % l         # carry cocycle on Z/n, spans H^2(Z/n, Z/l)
            N = range(n)
            assert all((c(j, k)-c(i+j, k)+c(i, j+k)-c(i, j)) % l == 0 for i in N for j in N for k in N)
            # if c(i,j) = h(i)+h(j)-h(i+j), then the sum of c(1,j) over j is n*h(1) = 0 mod l
            assert sum(c(1, j) for j in N) % l == 1         # so H^2 of the finite quotient is not zero
            h = lambda i: -(i % m//n)
            assert all((c(i, j)-h(i)-h(j)+h(i+j)) % l == 0 for i in range(m) for j in range(m))
            # the class dies in Z/m: no contribution to H^2 of the profinite completion of Z
            assert len(homs(n, l)) == len(homs(m, l)) == l  # H^1 survives, so the dimension is one
    # tempting and false: continuous homomorphisms to Z/l always give nonzero classes.
    # The Galois group of the reals has order two and only the zero homomorphism to Z/3.
    assert homs(2, 3) == [0] and homs(2, 2) == [0, 1]


def zd13_1():
    """Two colors of blocks cover ℤ at every scale, one family needs unbounded sets, powers of two need one
    family."""
    def runs(points, R):                    # classes under chains with steps at most R
        out = [[points[0]]]
        for a, b in zip(points, points[1:]):
            if b-a <= R: out[-1].append(b)
            else: out.append([b])
        return out
    def diam(sets): return max(max(s)-min(s) for s in sets)
    one = []
    for w in (40, 80, 160):
        Z = list(range(-w, w+1))
        for R in range(1, 8):
            L = R+1                         # blocks of L integers in two alternating colors
            blocks = [[x for x in range(k*L, k*L+L) if -w <= x <= w] for k in range(-w-1, w+1)]
            fam = [[s for s in blocks[c::2] if s] for c in (0, 1)]
            assert sorted(x for f in fam for s in f for x in s) == Z
            assert all(min(t)-max(s) > R for f in fam for s, t in zip(f, f[1:]))
            assert max(map(diam, fam)) == R          # a bound that does not depend on the window
            one.append(diam(runs(Z, R)) == 2*w)
    # tempting and false: covering dimension zero gives one family. A family with gaps above R
    # is a union of chain classes, and in Z the whole window is one class for every R >= 1.
    assert all(one)
    # unbounded and still of value zero: the powers of two
    P = lambda n: [2**i for i in range(n)]
    assert all(diam(runs(P(n), R)) == diam(runs(P(9), R)) < 16 for n in (9, 20, 60) for R in range(1, 8))


def zd12_1():
    """Entropy of an atom mixed with a uniform law of weight a, exactly at m = 2^k, against counting
    occupied cells."""
    from fractions import Fraction as F
    def bits(q):                            # exact log2(1/q) for a mass q = 2^(-k)
        k = q.denominator.bit_length()-1; assert q == F(1, 2**k); return k
    for j in (1, 2, 3):
        a = F(1, 2**j)                      # weight of the uniform law, the point mass at 0 has 1-a
        for k in range(1, 12):
            m = 2**k; cells = [1-a+a/m]+[a/m]*(m-1); assert sum(cells) == 1
            # entropy given the component: 0 for the point mass, k bits for the uniform law
            assert a*sum(F(1, m)*bits(F(1, m)) for _ in range(m)) == a*k
            rest = sum(q*bits(q) for q in cells[1:])     # all cells but the first
            assert rest == a*k + a*j - a*(k+j)/m
            # the first cell adds q*log2(1/q), between 0 and 1, so H - a*k is bounded: value a
            assert -1 <= rest-a*k and rest+1-a*k <= 2
        # a is the average of the local dimensions 0 (mass 1-a) and 1 (mass a)
        assert (1-a)*0+a*1 == a
        # tempting and false: count the occupied cells. The support [0,1] gives 1 for every a
        assert F(bits(F(1, len(cells))), k) == 1 != a


def fl01_1():
    """Weighted point counts give stack dimension −4, −1, 0, 1 and 4, and counting isomorphism classes does
    not."""
    from fractions import Fraction as F
    from itertools import permutations
    from math import prod
    def dim(f):                      # growth exponent of a point count with leading coefficient one
        v=F(f(F(10**6))); return next(d for d in range(-9,10) if F(1,2)<v/F(10**6)**d<2)
    GL=lambda n:lambda t:prod(t**n-t**i for i in range(n))
    def plane(p,a,b):                # punctured plane modulo scaling with weights a, b over the field with p elements
        left={(x,y) for x in range(p) for y in range(p)}-{(0,0)}; n=0; w=F(0)
        while left:
            x,y=min(left); O={(pow(t,a,p)*x%p,pow(t,b,p)*y%p) for t in range(1,p)}
            left-=O; n+=1; w+=F(len(O),p-1)          # weight 1/|stabilizer|
        return n,w
    assert all(plane(p,a,b)[1]==p+1 for p in (3,5,7) for a,b in ((1,1),(1,2),(2,2),(2,3),(4,6)))
    S=list(permutations(range(3))); mul=lambda a,b:tuple(a[i] for i in b)
    classes={frozenset(mul(mul(g,x),tuple(map(g.index,range(3)))) for g in S) for x in S}
    assert sum(F(len(c),6) for c in classes)==1      # torsors of a finite group: dimension zero, floor zero
    f=[lambda t:1/GL(2)(t),lambda t:1/(t-1),lambda t:1,lambda t:(t*t-1)/(t-1),lambda t:(t-1)**5/(t-1)]
    assert [dim(g) for g in f]==[-4,-1,0,1,4]        # BGL2, BGL1, finite group, weighted line, GL1 character stack
    # isomorphism classes without automorphisms: 12 orbits instead of 6, no negative value, five instead of four
    assert plane(5,2,2)[0]==12!=6 and len(classes)==3!=1 and dim(lambda t:1)!=-1 and dim(lambda t:(t-1)**5)==5


def fl02_1():
    """Covering dimension of finite spaces by enumeration: Sierpiński 0 with a chain of length one, the
    four-point circle 1."""
    from itertools import combinations
    def setup(X,basis):
        O={frozenset().union(*c) for r in range(1,len(basis)+1) for c in combinations(basis,r)}
        return [c for r in range(1,len(O)+1) for c in combinations(O,r) if frozenset().union(*c)==X]
    def covdim(X,basis):             # worst cover, best open refinement, multiplicity minus one
        C=setup(X,basis); mult=lambda c:max(sum(x in u for u in c) for x in X)
        best=lambda c:min(mult(d) for d in C if all(any(v<=u for u in c) for v in d))
        return max(map(best,C))-1
    def chain(X,basis):              # longest strict chain of specializations
        U={x:frozenset.intersection(*[b for b in basis if x in b]) for x in X}
        L=lambda x:max([1+L(y) for y in U[x]-{x}],default=0)
        return max(map(L,X))
    fs=frozenset
    sierpinski=(fs('01'),[fs('1'),fs('01')])
    discrete=(fs('abc'),[fs('a'),fs('b'),fs('c')])
    circle=(fs('abcd'),[fs('a'),fs('b'),fs('abc'),fs('abd')])
    assert all(sierpinski[0] in c for c in setup(*sierpinski))      # every open cover contains the whole space
    assert [covdim(*s) for s in (sierpinski,discrete,circle)]==[0,0,1]
    assert [chain(*s) for s in (sierpinski,discrete,circle)]==[1,0,1]
    # the chain length does not compute the covering dimension of a finite space
    assert covdim(*sierpinski)!=chain(*sierpinski)


def fl03_1():
    """Reflection makes the circle an interval with two mirror ends, rotations make it a circle, and only
    the weighted Euler number is χ/|G|."""
    from fractions import Fraction as F
    def quotient(n,G):               # polygon with n vertices, G a list of maps v -> s*v+r modulo n
        move=lambda g,c:frozenset((g[0]*v+g[1])%n for v in c)
        def orbits(cells):
            left=set(cells); out=[]
            while left:
                c=min(left,key=sorted); O={move(g,c) for g in G}; left-=O; out.append(len(G)//len(O))
            return out               # the order of the stabilizer for each orbit
        V=orbits(frozenset([v]) for v in range(n)); E=orbits(frozenset([v,(v+1)%n]) for v in range(n))
        weighted=sum(F(1,s) for s in V)-sum(F(1,s) for s in E)
        return len(V)-len(E),weighted,sorted(s for s in V if s>1)
    reflection=[(1,0),(-1,0)]; rotations=[(1,0),(1,3),(1,6),(1,9)]; both=[(1,0),(1,6),(-1,0),(-1,6)]
    assert quotient(12,rotations)==(0,0,[])          # coarse Euler number 0 and no isotropy: a circle
    assert quotient(12,reflection)==(1,0,[2,2])      # coarse Euler number 1 and two ends of isotropy two: an interval
    assert quotient(12,both)==(1,0,[2,2])
    trivial=[(1,0)]*3
    assert quotient(12,trivial)[0]==0 and set(quotient(12,trivial)[2])=={3}   # circle with isotropy everywhere, not free
    # "a finite group acting on the circle has a circle as quotient" fails, and so does the coarse count chi/|G|
    assert quotient(12,reflection)[0]!=F(0,2)


def fl07_1():
    """Both hyperboloids in signature (2,4) have dimension five, only the level −1 is Lorentzian and can be
    AdS₅."""
    from fractions import Fraction as F
    D=[-1,-1,1,1,1,1]; form=lambda x,y:sum(d*a*b for d,a,b in zip(D,x,y))
    def signature(G):                # (negative, positive) by exact symmetric elimination
        G=[[F(x) for x in r] for r in G]; neg=pos=0
        while G:
            n=len(G); i=next((i for i in range(n) if G[i][i]),None)
            if i is None:
                i,j=next((i,j) for i in range(n) for j in range(n) if G[i][j])
                G[i]=[a+b for a,b in zip(G[i],G[j])]
                for r in G: r[i]+=r[j]
            p=G[i][i]; neg+=p<0; pos+=p>0
            G=[[G[a][b]-G[a][i]*G[i][b]/p for b in range(n) if b!=i] for a in range(n) if a!=i]
        return neg,pos
    def tangent(p):                  # basis of the vectors orthogonal to p, the kernel of the derivative
        k=next(i for i in range(6) if p[i]); e=lambda j:[D[k]*p[k] if i==j else -D[j]*p[j] if i==k else 0 for i in range(6)]
        return [e(j) for j in range(6) if j!=k]
    level={-1:[(1,0,0,0,0,0),(3,0,2,2,0,0),(2,2,1,1,1,2)],1:[(0,0,1,0,0,0),(2,0,1,2,0,0),(2,2,3,0,0,0)]}
    for s,points in level.items():
        for p in points:
            B=tangent(p); assert form(p,p)==s and len(B)==5 and all(form(p,v)==0 for v in B)
            assert signature([[form(v,w) for w in B] for v in B])==((1,4) if s==-1 else (2,3))
    assert 6*5//2-5*4//2==5                          # SO(4,2) modulo SO(4,1)


def fl08_1():
    """Homogeneous spaces on floors five to eight from Cartan matrices, with the slip between complex and
    real dimension."""
    def positive(C):                 # positive roots, grown from the simple ones by simple reflections
        n=len(C); R={tuple(int(i==j) for j in range(n)) for i in range(n)}
        while True:
            N={tuple(r[j]-(sum(r[k]*C[k][i] for k in range(n)) if j==i else 0) for j in range(n)) for r in R for i in range(n)}
            N={r for r in N if min(r)>=0}|R
            if N==R: return R
            R=N
    A=lambda n:[[2 if i==j else -int(abs(i-j)==1) for j in range(n)] for i in range(n)]
    B2=[[2,-2],[-1,2]]; B3=[[2,-1,0],[-1,2,-2],[0,-1,2]]; G2=[[2,-1],[-3,2]]
    dim=lambda C:len(C)+2*len(positive(C))
    assert [dim(C) for C in (A(1),A(2),B2,G2,A(3),B3)]==[3,8,10,14,15,21]
    assert dim(A(2))-dim(A(1))==5==dim(A(3))-dim(B2)         # S^5 = SU(3)/SU(2) and AdS5 = SO(4,2)/SO(4,1)
    assert dim(B2)-dim(A(1))==7==dim(B3)-dim(G2)             # Berger space SO(5)/SO(3) and S^7 = Spin(7)/G2
    flag=len(positive(A(2))); borel=2+flag                   # complex dimensions of SL3/B and of B
    assert flag==3 and 2*dim(A(2))-2*borel==2*flag==6==dim(A(2))-2   # real six, also as SU(3) modulo a torus
    g=2; curves,abelian=3*g-3,g*(g+1)//2
    assert curves==abelian==3 and 2*curves==6 and 4*5//2==10 and 2*(22-2-1)==38
    # slips: the root count read as a real dimension, or the complex group counted once and its Borel subgroup twice
    assert flag!=dim(A(2))-2 and dim(A(2))-2*borel==-2 and 22-2-1!=38


def fl14_1():
    """Sp(4) moves a line of ℍ⁴ in twelve directions and a vector in fifteen, lines of ℍ³ give eight, and
    the twelve of F-theory is a sum."""
    from fractions import Fraction as F
    def mul(p,q):                                          # quaternions as lists (1,i,j,k)
        a,b,c,d=p; e,f,g,h=q
        return [a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e]
    def rank(M):
        M=[list(map(F,r)) for r in M]; k=0
        for c in range(len(M[0])):
            p=next((i for i in range(k,len(M)) if M[i][c]),None)
            if p is None: continue
            M[k],M[p]=M[p],M[k]; k+=1
            for i in range(k,len(M)): t=M[i][c]/M[k-1][c]; M[i]=[x-t*y for x,y in zip(M[i],M[k-1])]
        return k
    units=[[int(i==a) for i in range(4)] for a in range(4)]; v=[[1,2,0,-1],[3,0,1,1],[0,1,-2,5],[2,2,1,0]]
    def algebra(n):                                        # Xv for a basis X of sp(n), the skew-Hermitian quaternionic matrices
        for i,j in ((i,j) for i in range(n) for j in range(i,n)):
            for u in units[i==j:]:
                w=[[0]*4 for _ in range(n)]; w[i]=mul(u,v[j])
                if j>i: w[j]=[-x for x in mul([u[0]]+[-x for x in u[1:]],v[i])]
                yield sum(w,[])
    def orbits(n): X=list(algebra(n)); line=[sum((mul(q,u) for q in v[:n]),[]) for u in units]; return len(X),rank(X),rank(X+line)-4
    assert [orbits(n) for n in (2,3,4)]==[(10,7,4),(21,11,8),(36,15,12)]     # group, unit sphere in H^n, lines in H^n: 4m for HP^m
    assert 36-(21+3)==orbits(4)[2]!=orbits(3)[2]           # HP^3 has four homogeneous coordinates, three of them give HP^2
    total=lambda b: 2*(b+1)                                # real dimension of an elliptic fibration over a complex b-fold
    assert all((10-2*b)+total(b)==12 for b in range(1,5)) and total(3)==8!=12            # twelve is a sum, no dimension of the fourfold
    assert all(11-total(b)==(10-2*b)-1 for b in range(1,5))     # M-theory on the same space keeps one dimension less


def fl18_1():
    """Mode sums cancel for every mode only at D = 26 for the bosonic and D = 10 for the RNS string, and
    exchanged ghosts give 15 and 52/3."""
    from fractions import Fraction as F
    half=F(1,2)
    def pairs(m,start): return [k for k in (start+i for i in range(m)) if 0<k<m]
    boson=lambda m: sum(F(k*(m-k),2) for k in pairs(m,0))                       # norm of L_-m on the vacuum, one free scalar
    fermion=lambda m: sum((m-2*r)**2/4 for r in pairs(m,half) if 2*r<m)          # one Majorana fermion, antiperiodic
    def ghost(m,lam,start,sign): return sign*sum((k-lam*m)*(k+(lam-1)*m) for k in (start+i for i in range(m)))
    bc=lambda m: ghost(m,F(2),1,1); bg=lambda m: ghost(m,F(3,2),half,-1)         # reparametrization and supersymmetry ghosts
    c=lambda f: 2*(f(2)-2*f(1))                                                   # f(m) = c(m^3-m)/12 + linear term
    assert [c(f) for f in (boson,fermion,bc,bg)]==[1,half,-26,11]
    def critical(matter,gh):                                                      # all (D,a) with D·matter + gh + 2am = 0 for every m
        D=-c(gh)/c(matter); a=-(D*matter(1)+gh(1))/2
        return (D,a) if all(D*matter(m)+gh(m)+2*a*m==0 for m in range(1,25)) else None
    super_=lambda m: boson(m)+fermion(m); both=lambda m: bc(m)+bg(m)
    assert critical(boson,bc)==(26,1) and critical(super_,both)==(10,half)       # floors 26 and 10
    assert c(both)==-15 and c(super_)*10==15
    # mixed up: free scalars with the ghosts of the superstring, or RNS matter with the bosonic ghosts
    assert critical(boson,both)[0]==15!=26 and critical(super_,bc)[0]==F(52,3)!=10


def fl16_1():
    """Two different sixteens: the roots of F₄ outside B₄ over ℝ and the positive roots of E₆ that involve
    node 1 or 6 over ℂ, while the other nodes give 21, 25 and 29."""
    from itertools import product
    def positive(C):                                  # positive roots in simple coordinates, by reflections, C[i][j] = <a_i, a_j^v>
        n=len(C); R={tuple(int(i==j) for j in range(n)) for i in range(n)}; new=list(R)
        while new:
            r=new.pop(); assert len(R)<200, 'infinite root system'
            for j in range(n):
                t=r[:j]+(r[j]-sum(r[i]*C[i][j] for i in range(n)),)+r[j+1:]
                if min(t)>=0 and t not in R: R.add(t); new.append(t)
        return R
    bonds={(1,3),(3,4),(4,5),(5,6),(2,4)}             # E6 in Bourbaki numbering
    P=positive([[2 if i==j else -int((min(i,j),max(i,j)) in bonds) for j in range(1,7)] for i in range(1,7)])
    flag=[sum(r[i]>0 for r in P) for i in range(6)]   # complex dimension of E6/P_i, roots outside the parabolic subalgebra
    assert 6+2*len(P)==78 and flag==[16,21,25,29,25,16]          # only the nodes 1 and 6 give a complex Cayley plane
    assert 2*flag[0]==78-(5+2*sum(r[0]==0 for r in P))-1==32     # the same space as E6 modulo Spin(10) and a circle
    e=lambda i,s: tuple(s*(k==i) for k in range(4)); add=lambda a,b: tuple(x+y for x,y in zip(a,b))
    long=[add(e(i,2*s),e(j,2*t)) for i in range(4) for j in range(i) for s in (1,-1) for t in (1,-1)]
    B4=set(long)|{e(i,2*s) for i in range(4) for s in (1,-1)}; spin=set(product((1,-1),repeat=4)); F4=B4|spin     # roots times two
    dot=lambda a,b: sum(x*y for x,y in zip(a,b)); refl=lambda r,s: tuple(x-2*dot(r,s)*y//dot(s,s) for x,y in zip(r,s))
    assert all(refl(r,s) in F4 for r in F4 for s in F4) and all(refl(r,s) in B4 for r in B4 for s in B4)
    assert (4+len(F4),4+len(B4))==(52,36) and F4-B4==spin and len(spin)==16     # tangent weights of F4/Spin(9): the spin module
    assert 2*flag[0]!=len(spin)                       # equal numbers 16, complex for one plane and real for the other


def fl17_1():
    """The 23 root systems of rank 24 with one Coxeter number and the Leech lattice fill the exact mass
    formula, 23 classes alone do not."""
    from fractions import Fraction as F
    from math import comb, factorial as f, prod
    B=[F(1)]                                          # Bernoulli numbers
    for n in range(1,23): B.append(-sum(comb(n+1,k)*B[k] for k in range(n))/(n+1))
    mass=lambda n: abs(B[n//2])/n*prod(abs(B[2*j])/(4*j) for j in range(1,n//2))     # even unimodular lattices of rank n
    W=lambda X,n: f(n+1) if X=='A' else 2**(n-1)*f(n) if X=='D' else {6:51840,7:2903040,8:696729600}[n]
    def systems(h,rank,last=None):                    # root systems of the given rank whose components have Coxeter number h
        if rank==0: yield (); return
        parts=[('A',h-1)]+[('D',h//2+1)]*(h%2==0 and h>=6)+[('E',{12:6,18:7,30:8}.get(h,99))]
        for p in parts:
            if p[1]<=rank and (last is None or p<=last):
                for r in systems(h,rank-p[1],p): yield (p,)+r
    R=[r for h in range(2,47) for r in systems(h,24)]
    name=lambda r: ' '.join(sorted(f'{X}{n}^{r.count((X,n))}' for X,n in set(r)))
    # order of Aut(L) modulo the Weyl group for each root system
    G={'D24^1':1,'D16^1 E8^1':1,'E8^3':6,'A24^1':2,'D12^2':2,'A17^1 E7^1':2,'D10^1 E7^2':2,'A15^1 D9^1':2,'D8^3':6,'A12^2':4,
     'A11^1 D7^1 E6^1':2,'E6^4':48,'A9^2 D6^1':4,'D6^4':24,'A8^3':12,'A7^2 D5^2':8,'A6^4':24,'A5^4 D4^1':48,'D4^6':2160,
     'A4^6':240,'A3^8':2688,'A2^12':2*95040,'A1^24':244823040}
    assert len(R)==23 and {name(r) for r in R}==set(G)                  # with the Leech lattice 24 classes
    rooted=sum(F(1,G[name(r)]*prod(W(*p) for p in r)) for r in R); Co0=8315553613086720000
    assert mass(8)==F(1,W('E',8)) and rooted+F(1,Co0)==mass(24)         # nothing is missing from the list
    assert rooted<mass(24) and (mass(24)-rooted)**-1==Co0               # 23 classes are not enough, the gap is one class without roots


def fl17_2():
    """The Leech lattice from the Golay code has no vector of squared norm two and 196560 of squared norm
    four, and one dropped condition brings back 48 roots."""
    from collections import Counter
    Q={x*x%23 for x in range(1,23)}; code={0}                           # extended quadratic residue code of length 24
    for s in range(23):
        w=sum(1<<(q+s)%23 for q in Q)|1<<23; code|={c^w for c in code}
    golay=Counter(bin(c).count('1') for c in code)
    assert golay=={0:1,8:759,12:2576,16:759,24:1}
    def shells(values,sums):                    # vectors x with x_i in values(c_i), c in the code, and sum of x modulo 8 in sums, by x·x/8
        N=Counter()
        for w,m in golay.items():
            S=Counter({(0,0):1})
            for i in range(24):
                T=Counter()
                for (n,s),k in S.items():
                    for x in values(i<w):
                        if n+x*x<=64: T[n+x*x,(s+x)%8]+=k
                S=T
            for (n,s),k in S.items(): N[n/8]+=k*m*(s in sums)
        return [N[n] for n in (0,2,4,6,8)]
    even=lambda c:(-6,-2,2,6) if c else (-8,-4,0,4,8); odd=lambda c:(-5,-1,3,7) if c else (-7,-3,1,5)
    leech=[a+b for a,b in zip(shells(even,{0}),shells(odd,{4}))]
    mul=lambda a,b:[sum(a[i]*b[n-i] for i in range(n+1)) for n in range(5)]
    E4=[1]+[240*sum(d**3 for d in range(1,n+1) if n%d==0) for n in range(1,5)]; cube=mul(E4,mul(E4,E4)); delta=[0,1,-24,252,-1472]
    assert cube[1]==720 and leech==[a-720*b for a,b in zip(cube,delta)]==[1,0,196560,16773120,398034000]    # three copies of E8, Leech
    loose=shells(even,{0,4})                    # without the condition on the sum there are roots: the Niemeier lattice of type A1^24
    assert loose[1]==48 and loose==[a-672*b for a,b in zip(cube,delta)]


def fl19_1():
    """Each of 52, 78, 133 and 248 belongs to several real forms, E₆ and E₇ to two compact groups each, and
    78 to three types."""
    from itertools import product
    def positive(C):                                       # positive roots in simple coordinates, C[i][j] = <a_i, a_j^v>
        n=len(C); R={tuple(int(i==j) for j in range(n)) for i in range(n)}; new=list(R)
        while new:
            r=new.pop(); assert len(R)<200, 'infinite root system'
            for j in range(n):
                t=r[:j]+(r[j]-sum(r[i]*C[i][j] for i in range(n)),)+r[j+1:]
                if min(t)>=0 and t not in R: R.add(t); new.append(t)
        return R
    def det(M): return M[0][0] if len(M)==1 else sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)) if M[0][j])
    def cartan(n,bonds): return [[2 if i==j else bonds.get((i,j),0) for j in range(1,n+1)] for i in range(1,n+1)]
    E=lambda n: cartan(n,{p:-1 for i,j in [(1,3),(2,4)]+[(k,k+1) for k in range(3,n)] for p in ((i,j),(j,i))})     # Bourbaki numbering
    F4=cartan(4,{(1,2):-1,(2,1):-1,(2,3):-2,(3,2):-1,(3,4):-1,(4,3):-1})
    def inner(C):                                          # dim of the fixed algebra for every element of order at most two in the torus
        P=positive(C); n=len(C); return {n+2*sum(sum(a*b for a,b in zip(r,x))%2==0 for r in P) for x in product((0,1),repeat=n)}
    types=[F4,E(6),E(7),E(8)]
    assert [len(C)+2*len(positive(C)) for C in types]==[52,78,133,248]
    assert [inner(C) for C in types]==[{52,36,24},{78,46,38},{133,79,69,63},{248,136,120}]    # compact form and further real forms
    assert [abs(det(C)) for C in types]==[1,3,2,1]         # order of the center: one compact group for F4 and E8, two for E6 and E7
    assert [len(positive(C)) in inner(C) for C in types]==[True,False,True,True]     # the split form of E6 needs an outer involution
    classical={(X,n):d for n in range(1,18) for X,d in (('A',n*(n+2)),('B',n*(2*n+1)),('C',n*(2*n+1)),('D',n*(2*n-1))) if n>={'A':1,'B':2,'C':3,'D':4}[X]}
    same=lambda d: {t for t,e in classical.items() if e==d}
    assert [same(d) for d in (14,52,133,248)]==[set()]*4 and same(78)=={('B',6),('C',6)}     # 78 does not fix the type E6


def pr02_1():
    """The stalk is faithful on local systems of a connected space, not on a discrete pair and not on all
    sheaves."""
    # Sheaves of F_3-vector spaces of rank at most one on a finite T0 space: functors on the order "x lies in the closure of y".
    from itertools import product
    def sheaves(n, edges, scalars, ranks):               # a rank for each point, a transition scalar for each edge x -> y
        for r in ranks:
            for s in product(scalars, repeat=len(edges)):
                if all(c == 0 or r[x] == r[y] == 1 for c, (x, y) in zip(s, edges)): yield r, s
    def maps(L, M, n, edges):                            # scalars at the points that commute with the transitions
        for f in product(range(3), repeat=n):
            if any(f[x] and not L[0][x] * M[0][x] for x in range(n)): continue
            if all((f[y] * a - b * f[x]) % 3 == 0 for a, b, (x, y) in zip(L[1], M[1], edges)): yield f
    def faithful(S, n, edges, x):                        # every map with stalk zero at x is zero
        return all(f[x] or not any(f) for L in S for M in S for f in maps(L, M, n, edges))
    circle = [(0, 2), (0, 3), (1, 2), (1, 3)]            # connected space of four points with a loop
    local = list(sheaves(4, circle, (1, 2), [(1, 1, 1, 1)]))
    assert len(local) == 16 and all(faithful(local, 4, circle, x) for x in range(4))
    unit, twist = local[0], local[1]                     # End(unit) = F_3, and no nonzero map to the twisted sheaf
    assert len(list(maps(unit, unit, 4, circle))) == 3 and list(maps(unit, twist, 4, circle)) == [(0, 0, 0, 0)]
    pair = list(sheaves(2, [], (1, 2), [(1, 1)]))        # discrete pair, not connected
    assert not faithful(pair, 2, [], 0)                  # the projector to the other point has stalk zero
    every = list(sheaves(4, circle, (0, 1, 2), product((0, 1), repeat=4)))
    assert not faithful(every, 4, circle, 0)             # one stalk misses sheaves that are not locally constant


def pr03_1():
    """Two primes, three points over 𝔽₄ and two points over the dual numbers of one finite spectrum."""
    # Spec A for A = F_2[x]/(x^4+x^3+x^2). Polynomials over F_2 are bit masks, and x^4+x^3+x^2 = x^2(x^2+x+1).
    def mod(a, m):
        while a.bit_length() >= m.bit_length(): a ^= m << (a.bit_length() - m.bit_length())
        return a
    def mul(a, b, m):
        r = 0
        while b: r ^= a * (b & 1); a <<= 1; b >>= 1
        return mod(r, m)
    def value(g, t, m):                                  # g(t) in F_2[z]/(m) by Horner
        r = 0
        for i in reversed(range(g.bit_length())): r = mul(r, t, m) ^ (g >> i & 1)
        return r
    A, RED, F4, D = 0b11100, 0b1110, 0b111, 0b100        # A, its reduction, the field F_4, the dual numbers
    R = range(16)
    ideals = {frozenset(mul(g, h, A) for h in R) for g in R}
    primes = {I for I in ideals if 1 not in I and all(a in I or b in I for a in R for b in R if mul(a, b, A) in I)}
    def points(f, m): return [t for t in range(4) if value(f, t, m) == 0]
    def kernel(t): return frozenset(g for g in R if value(g, t, F4) == 0)
    assert len(primes) == 2 and {kernel(t) for t in points(A, F4)} == primes   # classes of field-valued points are the primes
    assert points(A, F4) == [0, 2, 3] and kernel(2) == kernel(3)               # three points: two conjugate roots, one prime
    assert points(RED, F4) == points(A, F4)                                    # field tests do not see the nilpotent
    assert points(RED, D) == [0] and points(A, D) == [0, 2]                    # dual numbers do
    assert {t & 1 for t in points(A, D)} == {0}                                # and both points agree on the closed point


def pr06_1():
    """The Gauss norm and its square are one adic point, radius 1/2 and a rank-two refinement are others."""
    # Valuations on Q_2<T>, tested on integer polynomials. Additive notation: a larger value is a smaller norm.
    from itertools import product
    def v(a): return (a & -a).bit_length() - 1
    def gauss(f, r=0): return min(v(a) + r * i for i, a in enumerate(f) if a)      # radius 2^(-r)
    def inner(f): return min((v(a), i) for i, a in enumerate(f) if a)              # rank two, first dominant term
    def outer(f): return min((v(a), -i) for i, a in enumerate(f) if a)             # rank two, last dominant term
    def half(f): return gauss(f, 1)
    def square(f): return 2 * gauss(f)
    def times(f, g):
        h = [0] * (len(f) + len(g) - 1)
        for i, a in enumerate(f):
            for j, b in enumerate(g): h[i + j] += a * b
        return h
    P = [f for f in product((0, 1, 2, 3, -4), repeat=3) if any(f)]
    pairs = [(f, g) for f in P for g in P]
    def same(u, w): return all((u(f) <= u(g)) == (w(f) <= w(g)) for f, g in pairs)
    for f, g in pairs[::11]:
        assert all(u(times(f, g)) == u(f) + u(g) for u in (gauss, half, square))
        assert all(u(times(f, g)) == tuple(a + b for a, b in zip(u(f), u(g))) for u in (inner, outer))
    assert same(gauss, square) and (gauss([2]), square([2])) == (1, 2)             # one adic point, one normalized norm
    assert not same(gauss, half) and gauss([0, 1]) == 0 < half([0, 1])             # both kernels are zero, T has two sizes
    assert not same(gauss, inner) and all(gauss(f) <= gauss(g) for f, g in pairs if inner(f) <= inner(g))
    assert all(inner(f) >= (0, 0) for f in P) and outer([0, 1]) < (0, 0)           # only inner is at most 1 on Z_2<T>


def pr07_1():
    """Frame maps to 2 on all topologies with at most three points return the points exactly for T₀ spaces."""
    # Frames of all topologies on at most three points, opens as bit masks.
    from itertools import product
    def topologies(n):
        full = 2**n - 1; mid = range(1, full)
        for k in range(2**len(mid)):
            T = {0, full} | {m for i, m in enumerate(mid) if k >> i & 1}
            if all(a | b in T and a & b in T for a in T for b in T): yield sorted(T)
    def frame_points(T):                                 # frame maps T -> {0,1}, each given by its filter of true opens
        for v in product((0, 1), repeat=len(T)):
            m = dict(zip(T, v))
            if (m[0], m[T[-1]]) != (0, 1): continue
            if all(m[a & b] == m[a] & m[b] and m[a | b] == m[a] | m[b] for a in T for b in T):
                yield frozenset(a for a in T if m[a])
    count, wrong = [], []
    for n in range(4):
        for T in topologies(n):
            P, nbhd = set(frame_points(T)), [frozenset(U for U in T if U >> x & 1) for x in range(n)]
            t0 = all(any((U >> x & 1) != (U >> y & 1) for U in T) for x in range(n) for y in range(x))
            assert len({frozenset(p for p in P if U in p) for U in T}) == len(T)     # finite frames are spatial
            assert P == set(nbhd)                        # every frame point is the neighborhood filter of a point
            assert (len(P) == n) == t0                   # the frame returns the points exactly for T0 spaces
            count.append(n); wrong += [(n, T)] * (len(P) != n)
    assert [count.count(n) for n in range(4)] == [1, 1, 4, 29]
    assert wrong[0] == (2, [0, 3]) and len(wrong) == 11  # the indiscrete pair has two points and one frame point


def pr09_1():
    """Groupoids with equally many classes and different automorphism groups."""
    # Action groupoids of a cyclic group of order n acting on points through the powers of one permutation.
    from fractions import Fraction
    def groupoid(perm, n):                               # arrows (source, g, target)
        arrows = []
        for x in range(len(perm)):
            y = x
            for g in range(n): arrows.append((x, g, y)); y = perm[y]
            assert y == x                                # perm^n = 1
        return arrows
    def classes(G): return {frozenset(t for s, g, t in G if s == x) for x, _, _ in G}
    def loops(G, x): return sum(s == t == x for s, _, t in G)
    def groups(G): return sorted(loops(G, min(c)) for c in classes(G))   # orders of the cyclic groups Aut(x), one x per class
    point, BC2, free, mixed = groupoid([0], 1), groupoid([0], 2), groupoid([1, 0], 2), groupoid([1, 0, 2], 4)
    assert len(classes(point)) == len(classes(BC2)) == 1 and groups(point) != groups(BC2)   # one class each, not equivalent
    assert groups(free) == groups(point) and len({x for x, _, _ in free}) == 2   # two objects, equivalent to a point
    mass = sum(Fraction(1, k) for k in groups(mixed))
    assert groups(mixed) == [2, 4] and mass == Fraction(3, 4) != len(classes(mixed))   # |X|/|G| needs the loops
    for G, n in ((point, 1), (BC2, 2), (free, 2), (mixed, 4)):           # functors from the terminal groupoid to G
        idempotent = [(x, g) for x, g, y in G if x == y and (g + g) % n == g]
        assert len(idempotent) == len({x for x, _, _ in G})              # are the objects of G, loops add none


def pr11_1():
    """Maps from the sphere to K(ℤ,2) have a degree that the fundamental groupoid misses."""
    # Homotopy classes X -> K(Z,2) are H^2(X;Z). X is the boundary of a triangle (circle) or of a tetrahedron (sphere).
    from itertools import combinations, product
    def boundary(n):                                     # edges and triangles of the boundary of the simplex on n vertices
        return list(combinations(range(n), 2)), [f for f in combinations(range(n), 3) if n > 3]
    def d(b, edges, faces):                              # coboundary of an integral edge cochain
        v = dict(zip(edges, b))
        return tuple(v[f[1:]] - v[f[0], f[2]] + v[f[:2]] for f in faces)
    assert boundary(3)[1] == []                          # the circle has no 2-cochains, so K(Z,2) has trivial pi_1
    E, F = boundary(4)
    sign = {f: (-1) ** ({0, 1, 2, 3} - set(f)).pop() for f in F}
    def degree(c): return sum(sign[f] * x for f, x in zip(F, c))
    small = {d(b, E, F) for b in product((-1, 0, 1), repeat=6)}
    assert all(degree(c) == 0 for c in small)            # coboundaries have degree zero
    for f, g in combinations(F, 2):                      # and generators of the kernel of the degree are coboundaries
        assert tuple(sign[h] * ((h == f) - (h == g)) for h in F) in small
    assert degree((1, 0, 0, 0)) == -1                    # H^2 = Z by the degree: pi_2 = Z, missed by the fundamental groupoid


def pr12_1():
    """Vector states are the extreme points of the state space of M₃, a singular state of rank two lies on
    the boundary and is not extreme, and a pure state does not preserve products."""
    from fractions import Fraction as F
    from itertools import product
    def rank(M):
        M=[[F(x) for x in r] for r in M]; r=0
        for c in range(len(M[0])):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is not None:
                M[r],M[p]=M[p],M[r]
                M=[x if i<=r else [a-x[c]/M[r][c]*b for a,b in zip(x,M[r])] for i,x in enumerate(M)]; r+=1
        return r
    V=[(1,2,2),(2,1,-2),(2,-2,1)]; I=list(product(range(3),repeat=2))      # orthogonal vectors of square length 9
    def state(w): return [[sum(F(p)*v[i]*v[j]/9 for p,v in zip(w,V)) for j in range(3)] for i in range(3)]
    def face(w):                                   # dimension of the space of X with trace 0 and rho + tX, rho - tX both states for small t
        rows=[[int(i==j) for i,j in I]]            # positivity on both sides forces X v = 0 for every v in the kernel of rho
        for p,v in zip(w,V):
            if p==0: rows+=[[v[j] if i==r else 0 for i,j in I] for r in range(3)]+[[v[i] if j==r else 0 for i,j in I] for r in range(3)]
        return 9-rank(rows)
    h,t=F(1,2),F(1,3); pure,edge,trace=state((1,0,0)),state((h,h,0)),state((t,t,t))
    assert [rank(x) for x in (pure,edge,trace)]==[1,2,3] and all(sum(x[i][i] for i in range(3))==1 for x in (pure,edge,trace))
    assert [face(w) for w in ((1,0,0),(0,1,0),(0,0,1))]==[0,0,0]           # vector states are extreme points
    assert face((h,h,0))==3 and face((t,t,t))==8                           # r^2-1 for density matrices of rank r
    assert rank(edge)<3 and face((h,h,0))!=0                               # singular, on the boundary, and still not extreme
    assert trace==[[t*(i==j) for j in range(3)] for i in range(3)]         # the normalized trace is the mean of the three vector states
    assert pure[0][0]!=pure[0][0]**2                                       # a pure state does not preserve e11 e11 = e11


def pr13_1():
    """The coordinate states of M₂ share one irreducible GNS representation with different cyclic vectors,
    two points of a two-point space give disjoint ones, and the trace is cyclic and reducible."""
    from fractions import Fraction as F
    def null(M,n):                                   # basis of the vectors of length n killed by all rows of M
        M=[[F(x) for x in r] for r in M]; piv=[]
        for c in range(n):
            k=len(piv); p=next((i for i in range(k,len(M)) if M[i][c]),None)
            if p is None: continue
            M[k],M[p]=M[p],M[k]; M[k]=[x/M[k][c] for x in M[k]]; piv.append(c)
            M=[r if i==k else [x-r[c]*y for x,y in zip(r,M[k])] for i,r in enumerate(M)]
        return [[F(j==c) if j not in piv else -M[piv.index(j)][c] for j in range(n)] for c in range(n) if c not in piv]
    mul=lambda a,b: [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]]   # 2x2 matrices as (11,12,21,22)
    u=[[int(i==j) for j in range(4)] for i in range(4)]; full=u; diag=[u[0],u[3]]
    val=lambda c,A: [sum(x*a[k] for x,a in zip(c,A)) for k in range(4)]
    solve=lambda A,maps: [val(c,A) for c in null([r for f in maps for r in zip(*map(f,A))],len(A))]
    left=lambda A,s: solve(A,[lambda a: mul(a,s)])   # the left ideal of a with w(a*a) = 0, that is a s = 0 for the density matrix s
    gns=lambda A,s: len(A)-len(left(A,s))
    def hom(A,s,t):                                  # the class of 1 may go to the class of x exactly when n x t = 0 for all n in left(A,s)
        N=left(A,s); return len(solve(A,[lambda x,n=n: mul(mul(n,x),t) for n in N]) if N else A)-len(left(A,t))
    pointed=lambda A,s,t: not any(any(mul(n,t)) for n in left(A,s))          # may 1 go to 1
    w=lambda s,a: mul(s,a)[0]+mul(s,a)[3]            # the state Tr(s a)
    e1,e2=[1,0,0,0],[0,0,0,1]; tr=[F(1,2),0,0,F(1,2)]; v=[F(9,25),F(12,25),F(12,25),F(16,25)]
    assert [w(s,u[0]) for s in (e1,e2)]==[1,0] and [gns(full,s) for s in (e1,e2,v,tr)]==[2,2,2,4]
    assert hom(full,e1,e2)==hom(full,e1,v)==1 and hom(full,e1,e1)==1         # one irreducible representation carries all three pure states
    assert not pointed(full,e1,e2) and pointed(full,e1,e1)                   # no intertwiner takes one cyclic vector to the other
    assert hom(full,tr,tr)==4!=1                                             # the trace gives a cyclic representation that is reducible
    assert gns(diag,e1)==gns(diag,e2)==1 and hom(diag,e1,e2)==0              # for functions on two points the representation does fix the state


def pr14_1():
    """M ↦ eM and Ae ⊗ eM return a matrix algebra module while its dimension drops from n to 1, and the way
    back fails for triangular matrices."""
    from fractions import Fraction as F
    def rank(M):
        M=[[F(x) for x in r] for r in M]; r=0
        for c in range(len(M[0]) if M else 0):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            for i in range(r+1,len(M)):
                if M[i][c]: f=M[i][c]/M[r][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
            r+=1
        return r
    mul=lambda a,b: [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
    flat=lambda L: [[x for r in a for x in r] for a in L]
    unit=lambda n,i,j: [[int((a,b)==(i,j)) for b in range(n)] for a in range(n)]
    def trip(A,e,M):    # dimensions of eAe, M, eM, of the product Ae x eM over C, and of the image A e M of its action map to M
        assert mul(e,e)==e
        Ae=[mul(a,e) for a in A]; eM=[mul(e,m) for m in M]
        return rank(flat([mul(e,x) for x in Ae])),rank(flat(M)),rank(flat(eM)),rank(flat(Ae))*rank(flat(eM)),rank(flat([mul(x,m) for x in Ae for m in M]))
    full=lambda n: [unit(n,i,j) for i in range(n) for j in range(n)]
    col=lambda n: [[[int(a==i)] for a in range(n)] for i in range(n)]
    for n in (1,2,3): assert trip(full(n),unit(n,0,0),col(n))==(1,n,1,n,n)      # M and eM have dimensions n and 1, Ae x eM returns M
    assert trip(full(2),[[4,-2],[6,-3]],col(2))==(1,2,1,2,2) and trip(full(2),unit(2,0,0),full(2))==(1,4,2,4,4)   # oblique e, and M = A
    upper=[unit(2,0,0),unit(2,0,1),unit(2,1,1)]
    assert trip(upper,[[1,5],[0,0]],col(2))==(1,2,1,1,1)                        # triangular matrices, same corner C: the way back loses a line
    assert trip(upper,unit(2,1,1),[[[1],[0]]])[1:3]==(1,0)                      # and here a nonzero module goes to zero


def pr15_1():
    """Equal trace gives a partial isometry in M₄ and none in M₂ ⊕ M₂, and three projections of trace 1/2
    meet a fixed one differently."""
    from fractions import Fraction as F
    def rank(M):
        M=[[F(x) for x in r] for r in M]; r=0
        for c in range(len(M[0])):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            for i in range(r+1,len(M)):
                if M[i][c]: f=M[i][c]/M[r][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
            r+=1
        return r
    R=range(4); T=lambda a: [list(r) for r in zip(*a)]; one=[[F(i==j) for j in R] for i in R]
    mul=lambda a,b: [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
    outer=lambda x,y: [[F(a)*b for b in y] for a in x]; add=lambda a,b,s=1: [[x+s*y for x,y in zip(r,q)] for r,q in zip(a,b)]
    tau=lambda p: sum(p[i][i] for i in R)/4          # normalized trace of M4
    meet=lambda p,q: F(4-rank(add(one,p,-1)+add(one,q,-1)),4)      # trace of the projection on the vectors fixed by p and by q
    join=lambda p,q: F(rank(T(p)+T(q)),4)
    e,u=[1,0,0,0],[0,0,F(3,5),F(4,5)]; p,q=outer(e,e),outer(u,u); v=outer(u,e)
    assert tau(p)==tau(q)==F(1,4) and mul(T(v),v)==p and mul(v,T(v))==q            # equal trace, and v witnesses the equivalence
    blocks=[outer(one[i],one[j]) for i in R for j in R if (i<2)==(j<2)]            # M2 + M2 inside M4 contains p and q
    assert all(not any(map(any,mul(mul(q,b),p))) for b in blocks)                  # there q b p = 0: without the factor condition the trace misleads
    h=add(p,outer(one[1],one[1])); k=add(one,h,-1); a,b=[F(3,5),0,F(4,5),0],[0,1,0,0]; g=add(outer(a,a),outer(b,b))
    assert tau(h)==tau(k)==tau(g)==F(1,2) and [meet(x,h) for x in (h,g,k)]==[F(1,2),F(1,4),0]     # one trace, three positions against h
    assert all(meet(x,y)+join(x,y)==tau(x)+tau(y) for x in (h,k,g,p,q) for y in (h,k,g,p,q))      # the dimension identity of the lattice
    assert meet(g,h)==tau(mul(g,h)) - F(9,100)     # g and h do not commute, so the trace of the product is no meet


def pr16_1():
    """The sections 0 and 1 are joined on the affine line, on the punctured line 1 and 2 are never joined,
    and 1 and −1 only after doubling."""
    from itertools import product
    R=range(-4,5); S=lambda *z: tuple(sorted(z))
    def roots(a,b): return next((S(x,-a-x) for x in range(-9,10) if x*x+a*x+b==0),None)    # of x^2+ax+b, with multiplicity
    line,punctured=set(),set()        # pairs (fiber over t=0, fiber over t=1) of x^2+(a+ct)x+(b+dt), a finite correspondence from the t-line
    for a,c,b,d in product(R,repeat=4):
        s,t=roots(a,b),roots(a+c,b+d)
        if s and t:
            line.add((s,t))
            if d==0 and b!=0: punctured.add((s,t))                # it stays in the punctured line exactly when b+dt has no zero
    assert all((S(0,y),S(1,y)) in line for y in (0,1,2))          # the points 0 and 1 are joined on the affine line, next to a fixed point y
    assert all((S(1,y),S(2,y)) in line for y in (1,2))            # and so are 1 and 2
    assert punctured and all(s[0]*s[1]==t[0]*t[1] for s,t in punctured)       # on the punctured line the product of the points never moves
    assert not any((S(1,y),S(2,y)) in punctured for y in range(-9,10))        # so its sections 1 and 2 stay apart
    assert ((1,1),(-1,-1)) in punctured                           # 2[1] and 2[-1] are joined, so 1 and -1 agree with rational coefficients
    assert not any((S(1,y),S(-1,y)) in punctured for y in range(-9,10))       # with integral coefficients they differ


def pr17_1():
    """Over X the kernels from X to X compose by the tensor product of D(X), over a smaller base the same X
    gives noncommuting matrices."""
    from itertools import product
    X=range(3)
    def pairs(f): return [(x,y) for x in X for y in X if f[x]==f[y]]             # X x_S X for a map f from X to a base S
    def compose(K,L,P):                                                         # pull back to X x_S X x_S X, tensor, push forward to X x_S X
        out=dict.fromkeys(P,0)
        for (x,y),(w,z) in product(P,P):
            if y==w: out[x,z]+=K[x,y]*L[w,z]
        return out
    def kernels(P,values=(0,1,2)): return [dict(zip(P,v)) for v in product(values,repeat=len(P))]
    def unit(P): return {(x,y):int(x==y) for x,y in P}
    def commutative(P,Ks): return all(compose(K,L,P)==compose(L,K,P) for K in Ks for L in Ks)
    over_X=pairs((0,1,2)); two=pairs((0,0,1)); point=pairs((0,0,0))
    assert over_X==[(x,x) for x in X]                                           # X x_X X is X
    for K,L in product(kernels(over_X),repeat=2):
        assert compose(K,L,over_X)=={p:K[p]*L[p] for p in over_X}               # composition of kernels over X is the tensor product of D(X)
    assert all(compose(unit(over_X),K,over_X)==K for K in kernels(over_X))      # its unit is the tensor unit
    assert (len(over_X),len(two),len(point))==(3,5,9)
    assert commutative(over_X,kernels(over_X)) and not commutative(two,kernels(two,(0,1)))   # over a smaller base the same X gives matrices
