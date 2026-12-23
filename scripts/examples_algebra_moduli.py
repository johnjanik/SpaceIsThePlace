"""Exact examples for the packet R07, algebraic and moduli families.

Each function belongs to the review in its name. It recomputes a Check or a corrected sentence
and shows that a tempting wrong version fails. Finite computations only. They prove nothing about
infinite cases beyond the argument given in the review.
"""


def y25_1():
    """Noether’s formula 12χ = K²+e for all seven named surface types, and its failure for wrong Euler
    numbers."""
    from itertools import combinations
    from math import prod, factorial
    # Each surface as (K^2, e, chi(O)), the three numbers computed without Noether's formula.
    def chi_P(N, m): return prod(m+i for i in range(1, N+1))//factorial(N)     # Euler characteristic of O(m) on P^N
    def ci(*d):                                      # smooth complete intersection of degrees d in P^(2+len d)
        N = 2+len(d); c1, c2 = N+1, (N+1)*N//2       # Chern classes of P^N, divided by 1+aH for each degree a
        for a in d: c1, c2 = c1-a, c2-a*(c1-a)
        chi = sum((-1)**r*chi_P(N, -sum(S)) for r in range(len(d)+1) for S in combinations(d, r))     # Koszul
        return c1**2*prod(d), c2*prod(d), chi
    def curves(g, h): return 2*(2*g-2)*(2*h-2), (2-2*g)*(2-2*h), (1-g)*(1-h)   # product of curves of genus g and h
    def blow(s, n): return s[0]-n, s[1]+n, s[2]      # n points blown up
    def half(s): return tuple(x//2 for x in s)       # quotient by a free involution
    S = {'rational P2': ci(), 'rational cubic': ci(3), 'ruled': curves(2, 0), 'K3 quartic': ci(4), 'K3 of degree 8': ci(2, 2, 2),
         'Enriques': half(ci(2, 2, 2)), 'abelian': curves(1, 1), 'elliptic and ruled': curves(1, 0),
         'elliptic and rational': blow(ci(), 9), 'general type': ci(5), 'general type, 3 blowups': blow(ci(5), 3)}
    assert ci(3) == blow(ci(), 6) and S['K3 quartic'] == S['K3 of degree 8'] == (0, 24, 2)
    assert S['Enriques'] == S['elliptic and rational'] == (0, 12, 1) and S['general type'] == (5, 55, 5)
    for name, (K2, e, chi) in S.items(): assert 12*chi == K2+e, name           # Noether
    # Tempting wrong Euler numbers: b2 for e, e of the K3 cover, e unchanged by blowups, a lost sign.
    for name, e in (('K3 quartic', 22), ('Enriques', 24), ('general type, 3 blowups', 55), ('ruled', 4)):
        assert 12*S[name][2] != S[name][0]+e


def y28_1():
    """Quartic K3, quintic surface and quintic threefold by Chern classes and by the Jacobian ring."""
    from math import comb
    def chern(N, d):                                 # c_i of a smooth degree-d hypersurface in P^N, in units of H^i
        c = [1]
        for i in range(1, N): c.append(comb(N+1, i)-d*c[-1])
        return c
    def ring(N, d, k):                               # degree k of C[x_0..x_N]/(x_i^(d-1)), the Fermat Jacobian ring
        a = [1]+[0]*max(k, 0)
        for _ in range(N+1): a = [sum(a[j-i] for i in range(min(j, d-2)+1)) for j in range(len(a))]
        return a[k] if k >= 0 else 0
    def prim(N, d): return [ring(N, d, (q+1)*d-N-1) for q in range(N)]         # primitive h^(N-1-q,q) by Griffiths
    def euler(N, d): return d*chern(N, d)[-1]
    assert (chern(3, 4)[1], euler(3, 4), prim(3, 4)) == (0, 24, [1, 19, 1])            # quartic K3, h^11 = 19+1
    assert (chern(4, 5)[1], euler(4, 5), prim(4, 5)) == (0, -200, [1, 101, 101, 1])    # quintic threefold, h^21 = 101
    assert (chern(3, 5)[1], euler(3, 5), prim(3, 5)) == (-1, 55, [4, 44, 4])           # quintic surface, K = O(1)
    assert comb(9, 4)-1-24 == prim(4, 5)[1]          # quintic forms up to scale and PGL_5, the count in FL08
    for N in (3, 4, 5):
        for d in range(1, 9):
            assert euler(N, d) == N+(-1)**(N-1)*sum(prim(N, d))      # top Chern number against Hodge numbers
            assert (chern(N, d)[1] == 0) == (d == N+1)               # K is trivial exactly for d = N+1
    # Tempting wrong versions: a quintic has trivial K in every P^N, and h^11 of the quartic is 19.
    assert [N for N in (3, 4, 5) if chern(N, 5)[1] == 0] == [4]
    assert 2+sum([1, 19, 1]) != euler(3, 4) == 2+sum([1, 20, 1])


def y03_1():
    """ℙ¹ × ℙ¹ and F₂ have the same Picard lattice with K and only F₂ has an effective class of square −2."""
    from itertools import product
    # Pic of F_n = P(O+O(n)): basis s (section with s^2 = -n) and fiber f, with s.f = 1 and f^2 = 0.
    dot = lambda n, u, v: -n*u[0]*v[0]+u[0]*v[1]+u[1]*v[0]
    K = lambda n: (-2, -n-2)
    box = list(product(range(-5, 6), repeat=2))
    for n in range(5):                               # K^2 = 8 and adjunction on the rational curves s and f
        assert dot(n, K(n), K(n)) == 8 and all(dot(n, C, C)+dot(n, K(n), C) == -2 for C in ((1, 0), (0, 1)))
    def isometries(n, m):                            # lattice isomorphisms Pic F_n -> Pic F_m that carry K to K
        return [(u, v) for u in box for v in box if abs(u[0]*v[1]-u[1]*v[0]) == 1
                and (dot(m, u, u), dot(m, u, v), dot(m, v, v)) == (-n, 1, 0)
                and tuple(K(n)[0]*u[i]+K(n)[1]*v[i] for i in (0, 1)) == K(m)]
    effective = [c for c in box if min(c) >= 0]      # the classes a s + b f with a, b >= 0
    squares = lambda n: {dot(n, c, c) for c in effective}
    assert isometries(0, 2) and isometries(2, 0)     # P1 x P1 = F_0 and F_2 share the lattice and K
    assert -2 in squares(2) and min(squares(0)) == 0 # but only F_2 has an effective class of square -2
    u, v = isometries(2, 0)[0]
    assert dot(0, u, u) == -2 and u not in effective # the curve s of F_2 goes to a class that is not effective
    assert not isometries(0, 1)                      # the lattice does separate P1 x P1 from F_1, the blowup of P2
    # Tempting wrong version: an isometry of Picard lattices that respects K gives isomorphic models.
    same = {(n, m) for n in range(5) for m in range(5) if isometries(n, m)}
    assert same == {(n, m) for n in range(5) for m in range(5) if (n-m) % 2 == 0} != {(n, n) for n in range(5)}


def y23_1():
    """ℙ(E) and blown-up planes have a ruling class, ℙ² has none."""
    from itertools import product
    # A general fiber f of a ruling X -> C satisfies f != 0, f^2 = 0 and K.f = -2 (adjunction for P^1).
    def ruling_classes(gram, K, B=3):
        r = range(len(K)); dot = lambda u, v: sum(u[i]*gram[i][j]*v[j] for i in r for j in r)
        return [f for f in product(range(-B, B+1), repeat=len(K)) if any(f) and dot(f, f) == 0 and dot(K, f) == -2]
    diag = lambda *d: [[d[i] if i == j else 0 for j in range(len(d))] for i in range(len(d))]
    def bundle(g, n): return [[-n, 1], [1, 0]], (-2, 2*g-2-n)      # P(E) over a curve of genus g, basis section, fiber
    def plane(r): return diag(1, *[-1]*r), (-3,)+(1,)*r            # P^2 blown up in r points, basis H, E_1, .., E_r
    for g, n in product(range(4), range(-3, 4)):
        G, K = bundle(g, n)
        assert sum(K[i]*G[i][j]*K[j] for i in (0, 1) for j in (0, 1)) == 8*(1-g)
        assert (0, 1) in ruling_classes(G, K)                      # the projection P(E) -> C is a ruling
    assert ruling_classes(*bundle(0, 0)) == [(0, 1), (1, 0)]       # both projections of P^1 x P^1
    assert ruling_classes(*plane(1)) == [(1, -1)]                  # the lines through the blown-up point
    assert len(ruling_classes(*plane(3))) == 3
    # Tempting wrong version: every surface birational to C x P^1 has a ruling. P^2 has no candidate class.
    assert ruling_classes(*plane(0), B=200) == []


def y27_1():
    """Singular fibers, Noether’s formula and Kodaira dimension of elliptic surfaces with section over ℙ¹."""
    from fractions import Fraction as Q
    # y^2 = x^3+a x+b over P^1 with deg a = 4n and deg b = 6n, a fibration with zero section at infinity
    def mul(f, g):
        h = [Q(0)]*(len(f)+len(g)-1)
        for i, x in enumerate(f):
            for j, y in enumerate(g): h[i+j] += x*y
        return h
    def trim(f):
        while f and f[-1] == 0: f = f[:-1]
        return f
    def coprime(f, g):
        while g:
            while len(f) >= len(g): f = trim([x-(f[-1]/g[-1]*g[i-len(f)] if i >= len(f)-len(g) else 0) for i, x in enumerate(f)])
            f, g = g, f
        return len(f) == 1
    def singular_fibers(n):                          # a simple zero of 4a^3+27b^2 is one nodal fiber, with e = 1
        top = [Q(1)]*(n > 0); a, b = [Q(1)]+[Q(0)]*(4*n-1)+top, [Q(1)]+top+[Q(0)]*(6*n-2)+top
        D = [4*x+27*y for x, y in zip(mul(a, mul(a, a)), mul(b, b))]
        assert D[-1] and coprime(D, trim([i*x for i, x in enumerate(D)][1:])) and coprime(b, a)
        return len(D)-1                              # simple zeros only and none at infinity
    P = lambda n, m: max(0, m*(n-2)+1)               # m-th plurigenus, K is n-2 times a fiber
    kappa = [('-inf', 0, 1)[min(2, max(P(n, m) for m in range(1, 13)))] for n in range(4)]
    for n in range(4): assert singular_fibers(n) == 12*(1-(n == 0)+P(n, 1))    # Noether, K^2 = 0, q = 1 only for n = 0
    assert [n for n in range(4) if singular_fibers(n) == 0] == [0]   # wrong version: all fibers are smooth, true for E x P^1
    assert kappa == ['-inf', '-inf', 0, 1] and set(kappa) != {1}     # wrong version: kappa is always 1


def y02_1():
    """Genus-two curves over 𝔽₃ number 3³ when weighted by automorphisms, and 69 as plain isomorphism
    classes."""
    from itertools import product
    from fractions import Fraction as Q
    q = 3                                            # genus-two curves y^2 = f(x,z) over F_3, f a squarefree binary sextic
    def trim(f):
        while f and f[-1] % q == 0: f = f[:-1]
        return f
    def squarefree(c):                               # c[i] is the coefficient of x^i z^(6-i)
        f, g = trim(list(c)), trim([i*a % q for i, a in enumerate(c)][1:])
        if len(f) < 6: return False                  # z^2 divides f
        while g:                                     # remainders of f and its derivative
            while len(f) >= len(g):
                m, s = f[-1]*pow(g[-1], -1, q), len(f)-len(g); f = trim([(a-m*g[i-s]) % q if i >= s else a for i, a in enumerate(f)])
            f, g = g, f
        return len(f) == 1
    def mul(f, g): return [sum(f[i]*g[k-i] for i in range(len(f)) if 0 <= k-i < len(g)) % q for k in range(len(f)+len(g)-1)]
    def power(l, n): return mul(l, power(l, n-1)) if n else [1]
    GL2 = [A for A in product(range(q), repeat=4) if (A[0]*A[3]-A[1]*A[2]) % q]
    act = [[mul(power([b, a], i), power([d, c], 6-i)) for i in range(7)] for a, b, c, d in GL2]     # f(ax+bz, cx+dz)
    seen, aut = set(), []
    for f in filter(squarefree, product(range(q), repeat=7)):
        if f in seen: continue
        orbit = {tuple(sum(f[i]*M[i][k] for i in range(7)) % q for k in range(7)) for M in act}
        seen |= orbit; aut.append(len(GL2)//len(orbit))      # order of Aut, since every square in F_3^* is 1
    assert sum(Q(1, n) for n in aut) == q**3 and min(aut) == 2       # q^(3g-3) at g = 2, the involution is always there
    assert len(aut) == 69 != q**3                    # wrong version: isomorphism classes counted without automorphisms


def y08_1():
    """A plane cone gives a smooth chart exactly when its primitive generators form a lattice basis."""
    from itertools import product
    from math import gcd
    def chart(u, v):  # irreducible m in the dual monoid of cone(u, v), written as (<m,u>, <m,v>)
        D = abs(u[0]*v[1] - u[1]*v[0])
        S = {(a, b) for a, b in product(range(D+1), repeat=2) if a+b
             and (a*v[1] - b*u[1]) % D == 0 and (b*u[0] - a*v[0]) % D == 0}
        return D, sorted(p for p in S if not any((p[0]-a, p[1]-b) in S for a, b in S))
    prim = [w for w in product(range(-3, 4), repeat=2) if gcd(*w) == 1]
    singular = 0
    for u, v in product(prim, repeat=2):
        if u[0]*v[1] != u[1]*v[0]:
            D, gens = chart(u, v)
            assert (len(gens) == 2) == (D == 1)  # tangent dimension 2 at the fixed point iff u, v is a lattice basis
            singular += D > 1
    assert singular > 0  # so linearly independent primitive generators do not suffice
    assert chart((0, 1), (1, -1)) == (1, [(0, 1), (1, 0)])  # affine plane
    assert chart((0, 1), (2, -1)) == (2, [(0, 2), (1, 1), (2, 0)])  # (0,2) + (2,0) = 2 (1,1), the cone xz = y^2
    points = lambda n, dims, q: sum((q-1)**(n-d) for d in dims)  # one orbit of dimension n-d per cone of dimension d
    P1, P2, P1xP1 = [0, 1, 1], [0] + [1]*3 + [2]*3, [0] + [1]*4 + [2]*4
    for q in (3, 4, 5, 7):
        assert [points(1, fan, q) for fan in ([0], [0, 1], P1)] == [q-1, q, q+1]
        assert points(2, P2, q) == (q**3-1)//(q-1) and points(2, P1xP1, q) == (q+1)**2
        assert sum((q-1)**d for d in P2) != q*q+q+1  # an orbit of dimension d per cone is the wrong direction
        assert points(1, [], q) == 0  # the empty fan has no dense torus


def y16_1():
    """Rank loci have r(m+n−r) as dimension, counted over 𝔽₂ and 𝔽₃."""
    from itertools import product
    from math import comb, prod
    def rank(M, p):
        M, r = [list(row) for row in M], 0
        for c in range(len(M[0])):
            k = next((i for i in range(r, len(M)) if M[i][c] % p), None)
            if k is None: continue
            M[r], M[k] = M[k], M[r]; inv = pow(M[r][c], -1, p)
            for i in range(r+1, len(M)):
                f = M[i][c]*inv; M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
            r += 1
        return r
    def orbit(m, n, r, q):  # images: r-planes in k^m, then surjections k^n -> image
        planes = prod(q**m - q**i for i in range(r)) // prod(q**r - q**i for i in range(r))
        return planes * prod(q**n - q**i for i in range(r))
    for m, n, p in ((2, 2, 3), (2, 3, 3), (3, 2, 2), (3, 3, 2)):
        ranks = [rank([e[i*n:i*n+n] for i in range(m)], p) for e in product(range(p), repeat=m*n)]
        assert [ranks.count(r) for r in range(min(m, n)+1)] == [orbit(m, n, r, p) for r in range(min(m, n)+1)]
    Q = 10**6
    for m, n in product(range(1, 5), repeat=2):
        for r in range(min(m, n)+1): assert Q**(r*(m+n-r)) <= 2*orbit(m, n, r, Q) <= 4*Q**(r*(m+n-r))
    assert comb(2, 2)*comb(3, 2) == 3 != 2*3 - 1*(2+3-1) == 2  # number of minors is not the codimension
    tangent = lambda a, b, c, d, p: sum((a*w + d*x - b*z - c*y) % p == 0 for x, y, z, w in product(range(p), repeat=4))
    for p in (2, 3, 5): assert (tangent(0, 0, 0, 0, p), tangent(1, 0, 0, 0, p)) == (p**4, p**3)


def y17_1():
    """Schubert cells, closures and order in Gr(2,4) over 𝔽₂, and the 21 flags of SL₃/B."""
    from itertools import combinations, permutations, product
    planes = lambda n: {frozenset((0, a, b, a ^ b)) for a, b in combinations(range(1, 2**n), 2)}  # over F_2
    dim = lambda W, i: sum(w < 2**i for w in W).bit_length() - 1  # dim of W with F_i = vectors below 2^i
    Gr, I = planes(4), list(combinations(range(1, 5), 2))
    below = lambda i, k: all(a <= b for a, b in zip(i, k))
    jumps = lambda W: tuple(i for i in range(1, 5) if dim(W, i) > dim(W, i-1))
    cell = {i: {W for W in Gr if jumps(W) == i} for i in I}
    X = {i: {W for W in Gr if dim(W, i[0]) >= 1 and dim(W, i[1]) >= 2} for i in I}
    assert len(Gr) == 35
    for i in I:
        assert len(cell[i]) == 2**(i[0]-1 + i[1]-2)
        assert X[i] == set().union(*(cell[k] for k in I if below(k, i)))
        assert all((X[i] <= X[k]) == below(i, k) for k in I)
    equal = {W for W in Gr if dim(W, 2) == 1 and dim(W, 4) == 2}
    assert (len(cell[2, 4]), len(equal), len(X[2, 4])) == (8, 18, 19)  # equalities at i_j do not cut out the cell
    for a, b, c, d in product((0, 1), repeat=4):  # graph of e1 -> a e3 + b e4, e2 -> c e3 + d e4
        u, v = 1 + 4*a + 8*b, 2 + 4*c + 8*d
        assert (frozenset((0, u, v, u ^ v)) in X[2, 4]) == ((a*d - b*c) % 2 == 0)
    flags = sum(line in plane for plane in planes(3) for line in range(1, 8))
    inv = [sum(w[a] > w[b] for a, b in combinations(range(3), 2)) for w in permutations(range(3))]
    assert flags == 21 == sum(2**l for l in inv) and max(inv) == 3  # SL3/B: complex dimension 3
    assert flags != 7*7  # without incidence of line and plane the dimension would be 4


def y05_1():
    """Equal j without an isomorphism over ℚ, and a 2-isogeny that changes j."""
    from fractions import Fraction as Q
    from itertools import product
    def j(a, b):  # y^2 = x^3 + a x + b
        return Q(1728*4*a**3, 4*a**3 + 27*b**2)
    def trace(a, b, p):  # p + 1 - number of points over F_p
        square = {x*x % p for x in range(1, p)}
        values = [(x**3 + a*x + b) % p for x in range(p)]
        return sum((v != 0) - 2*(v in square) for v in values)
    E, F, G = (-1, 0), (-4, 0), (-11, -14)
    assert j(*E) == j(*F) == 1728
    assert not any(u**4 == 4 for u in range(5)) and any(u**4 == 16 for u in range(17))  # 4 is no fourth power
    for p in (5, 7, 13):  # y^2=x^3+ax and y^2=x^3+bx are isomorphic exactly when b/a is a fourth power
        a = p-1
        for b in range(1, p):  # pointed isomorphisms are (x, y) -> (u^2 x + r, u^3 y) as 2 is invertible
            iso = any(all((u**6*(x**3 + a*x) - (u*u*x + r)**3 - b*(u*u*x + r)) % p == 0 for x in range(p))
                      for u, r in product(range(1, p), range(p)))
            assert iso == any((u**4*a - b) % p == 0 for u in range(1, p))
    assert (trace(*E, 5), trace(*F, 5)) == (-2, 2)  # equal j does not even give an isogeny over Q
    assert j(*G) == 66**3 != j(*E)  # an isogeny does not preserve j
    for x in range(2, 40):  # (x, y) -> (y^2/(x-1)^2 - 2, y (2-(x-1)^2)/(x-1)^2) maps E to G, with y^2 = x^3 - x
        s = x**3 - x; X = Q(s, (x-1)**2) - 2
        assert Q(s*(2 - (x-1)**2)**2, (x-1)**4) == X**3 - 11*X - 14
    assert all(trace(*E, p) == trace(*G, p) for p in (5, 7, 11, 13, 17, 19, 23, 29))


def y06_1():
    """Tangent dimension equals dimension for SL₂ and fails for μ_p in characteristic p."""
    from itertools import product
    def mul(x, y, p): return (x[0]*y[0] % p, (x[0]*y[1] + x[1]*y[0]) % p)  # F_p[e]/(e^2)
    def power(x, n, p):
        r = (1, 0)
        for _ in range(n): r = mul(r, x, p)
        return r
    def det(m, p):
        (a, b, c, d), s = m, lambda u, v: ((u[0]-v[0]) % p, (u[1]-v[1]) % p)
        return s(mul(a, d, p), mul(b, c, p))
    for p in (2, 3, 5, 7):
        for n in range(1, 15):  # tangent vectors 1 + t e of mu_n, a group of dimension 0
            tangent = sum(power((1, t), n, p) == (1, 0) for t in range(p))
            assert tangent == (p if n % p == 0 else 1)  # tangent dimension 0 exactly when p does not divide n
        assert sum(power((1, t), p, p) == (1, 0) for t in range(p)) == p != p**0  # mu_p: 1 against dimension 0
        assert [x for x in range(p) if pow(x, p, p) == 1] == [1]  # and its only point over F_p is the identity
    for p in (2, 3, 5):  # SL_2 is smooth in every characteristic: dimension 3 and tangent dimension 3
        points = sum((a*d - b*c) % p == 1 for a, b, c, d in product(range(p), repeat=4))
        tangent = sum(det(((1, a), (0, b), (0, c), (1, d)), p) == (1, 0) for a, b, c, d in product(range(p), repeat=4))
        assert points == p**3 - p and tangent == p**3


def y04_1():
    """Two inequivalent principal polarizations on E × E, and a self-dual product without any."""
    from itertools import product
    # Polarizations of E x E with End E = Z[s], s^2 = -2, are the positive Hermitian matrices [[a, c], [c*, b]] over
    # Z[s]. They are principal when a b - |c|^2 = 1. Automorphisms change the basis and keep the set of values.
    norm = lambda z: z[0]**2 + 2*z[1]**2  # numbers p + q s as pairs (p, q)
    def value(a, b, c, x, y):  # a|x|^2 + b|y|^2 + 2 Re(x* c y)
        m = lambda z, w: (z[0]*w[0] - 2*z[1]*w[1], z[0]*w[1] + z[1]*w[0])
        return a*norm(x) + b*norm(y) + 2*m(m((x[0], -x[1]), c), y)[0]
    I2, H = (1, 1, (0, 0)), (2, 2, (1, 1))
    for a, b, c in (I2, H): assert a > 0 and a*b - norm(c) == 1
    assert value(*I2, (1, 0), (0, 0)) == 1
    for p, q, r, s in product((0, 1), repeat=4):  # parity depends on the vector mod 2
        assert value(*H, (p, q), (r, s)) % 2 == 0  # H never takes the value 1, so it is inequivalent to I2
    # With End E = Z every form has a reduced one, 2c <= a <= b, and only I2 has determinant 1.
    box = product(range(1, 9), range(1, 9), range(5))
    assert [(a, b, c) for a, b, c in box if 2*c <= a <= b and a*b - c*c == 1] == [(1, 1, 0)]
    # On B x B^ with End B = Z and L of type (1, t) a principal polarization needs t a b - c^2 = 1.
    solvable = lambda t: any((c*c + 1) % t == 0 for c in range(t))
    assert not solvable(3)  # B x B^ is isomorphic to its dual and has no principal polarization
    assert solvable(2) and 2*1*1 - 1*1 == 1


def y09_1():
    """one point before and two points after base change."""
    # X = Spec F9 over F3 and its base change to F9, the finite analog of Spec C over R
    from itertools import product
    p=3
    def mul(u,v):                       # F3[x,y]/(x^2+1,y^2+1), basis 1,x,y,xy, index bits are the exponents
        r=[0]*4
        for i in range(4):
            for j in range(4): r[i^j]=(r[i^j]+u[i]*v[j]*(-1)**bin(i&j).count('1'))%p
        return tuple(r)
    B=list(product(range(p),repeat=4)); A=[u for u in B if u[2]==u[3]==0]; zero=(0,)*4
    def reduced(R): return all(u==zero or mul(u,u)!=zero for u in R)
    def points(R):                      # a finite reduced ring with m points has 2^m idempotents
        e=sum(mul(u,u)==u for u in R); return e.bit_length()-1
    minus1=(p-1,0,0,0)
    roots=lambda R: sum(mul(u,u)==minus1 for u in R)          # maps F3[x]/(x^2+1) -> R over F3
    assert reduced(A) and reduced(B)
    assert points(A)==1 and points(B)==2                      # one point before, two after
    assert points(A)!=points(B)                               # wrong: base change keeps the underlying space
    assert roots([(c,0,0,0) for c in range(p)])==0 and roots(A)==2   # no point over F3, two over F9
    # k=F3(t), K=k(s), s^3=t: in K[x]/(x^3-s^3) the element x-s is nonzero and its cube is zero
    from math import comb
    cube=[comb(3,i)*(-1)**(3-i)%p for i in range(4)]          # coefficients of x^i s^(3-i) in (x-s)^3
    assert cube==[p-1,0,0,1]                                  # so Spec K is reduced and its base change is not
    assert comb(2,1)%p!=0                                     # in exponent 2 the middle term stays


def y11_1():
    """the set of places determines a Dedekind scheme only when it is separated."""
    # Glue Spec k[x] and Spec k[z] along x != 0, k = F5: z = x doubles the origin, z = 1/x gives the projective line
    N=6; E=range(N+1); W=range(-N,N+1)
    def separated(s):                   # O(U) (x) O(V) -> O(U n V) = k[x,1/x] is onto, read on exponents of x
        return {a+s*b for a in E for b in E}>=set(W)
    def ring(s): return frozenset(e for e in W if s*e>=0)     # exponents e with x^e regular at the origin of a chart z = x^s
    common=[('x=%d'%c,) for c in range(1,5)]                  # rational points shared by both charts
    line=common+[ring(1)]                                     # places at the points of Spec k[x]
    def glued(s): return common+[ring(1),ring(s)]
    def regular(s): return ring(1)&ring(s)                    # monomials regular on the whole glued curve
    for s in (1,-1):
        P=glued(s); assert separated(s)==(len(set(P))==len(P))      # separated iff different points give different places
    assert separated(-1) and set(glued(-1))!=set(line) and regular(-1)=={0}
    # wrong version without "separated": function field and set of places determine the scheme
    assert set(glued(1))==set(line) and regular(1)==ring(1)
    assert not separated(1) and len(glued(1))==len(line)+1


def y12_1():
    """the free sign action gives a sheaf quotient, not a quotient of points."""
    # Squaring on G_m as an atlas: R = {z^2=w^2} is the graph of the free sign action, and the quotient is a sheaf quotient
    q=5; F=[(a,b) for a in range(q) for b in range(q)]        # F25 = F5[r] with r^2 = 2
    assert all((a*a-2)%q for a in range(q))                   # 2 is no square mod 5, so F is a field
    mul=lambda x,y:((x[0]*y[0]+2*x[1]*y[1])%q,(x[0]*y[1]+x[1]*y[0])%q)
    neg=lambda x:(-x[0]%q,-x[1]%q)
    def image(U):
        R={(z,w) for z in U for w in U if mul(z,z)==mul(w,w)}
        graph=[(z,w) for z in U for w in (z,neg(z))]          # G x U -> U x U for G = {1,-1}
        assert len(set(graph))==len(graph)==2*len(U) and set(graph)==R   # free, two sheets
        return {mul(z,z) for z in U}
    small=[(a,0) for a in range(1,q)]; big=[x for x in F if x!=(0,0)]
    assert set(small)<=image(big)                             # every F5-point of the target lifts over F25
    assert not set(small)<=image(small)                       # wrong: X(T) = U(T)/R(T) without sheafifying
    assert len(image(small))==len(small)//2
    trivial=[(z,z) for z in ['pt'] for g in (1,-1)]           # trivial sign action on a point
    assert len(set(trivial))<len(trivial)                     # G x pt -> pt x pt is no monomorphism: inertia of order two


def y14_1():
    """union and limit of affine spaces have different points and functions."""
    # A^n -> A^(n+1) appending zero (Y14) against A^(n+1) -> A^n dropping the last coordinate (Y15)
    N=8
    append=lambda v:v+(0,); drop=lambda v:v[:-1]
    ones=[(1,)*n for n in range(1,N+1)]
    assert all(drop(ones[n+1])==ones[n] for n in range(N-1))      # a point of the inverse limit
    assert not any(append(ones[n])==ones[n+1] for n in range(N-1))    # in no stage of the union
    assert all(drop(append(v))==v for v in ones) and any(append(drop(v))!=v for v in ones)
    # linear functions as coefficient vectors: pull back along append is drop, pull back along drop is append
    s=ones                                                        # s[n] = x1+...+x(n+1)
    assert all(drop(s[n+1])==s[n] for n in range(N-1))            # a function on the union
    assert all(append(s[n])!=s[n+1] for n in range(N-1))          # wrong: it is a function on the limit
    # a test factors through a stage: finitely many points do, the disjoint union of all points e_m does not
    stage=lambda pts:max(max(i+1 for i,c in enumerate(v) if c) for v in pts)
    e=[tuple(int(i==m) for i in range(N)) for m in range(N)]
    need=[stage(e[:m]) for m in range(1,N+1)]
    assert need==list(range(1,N+1))                               # each finite part has a stage, no stage serves all


def y19_1():
    """automorphisms of the line over reduced and nonreduced rings."""
    # Polynomials of degree <= 2 over R that are invertible under composition: R = F2, F3 and F2[e]/(e^2)
    from itertools import product
    def autos(p,nil):
        R=list(product(range(p),range(p) if nil else (0,))); O=(0,0)      # a+b*e as (a,b)
        add=lambda x,y:((x[0]+y[0])%p,(x[1]+y[1])%p)
        mul=lambda x,y:(x[0]*y[0]%p,(x[0]*y[1]+x[1]*y[0])%p)
        def comp(f,g):                                                    # f(g(x)) by Horner
            out=[O]
            for c in reversed(f):
                new=[O]*(len(out)+len(g)-1)
                for i,x in enumerate(out):
                    for j,y in enumerate(g): new[i+j]=add(new[i+j],mul(x,y))
                new[0]=add(new[0],c); out=new
            while len(out)>1 and out[-1]==O: out.pop()
            return out
        P=list(product(R,repeat=3)); X=[O,(1,0)]
        return [f for f in P if any(comp(f,g)==X==comp(g,f) for g in P)]
    affine=lambda L:[f for f in L if f[2]==(0,0)]
    for p in (2,3):
        A=autos(p,False); assert affine(A)==A and len(A)==p*(p-1)         # reduced base: only x -> ax+b
    A=autos(2,True)
    assert len(A)==16 and len(affine(A))==8                               # wrong for n=1 over every base: only x -> ax+b
    assert all(f[1][0]==1 and f[2][0]==0 for f in A)                      # unit linear and nilpotent quadratic coefficient


def y20_1():
    """a linear map acts on quotients by its inverse."""
    # P^2(F3) as quotients of k^3 (rows q, Y20) against lines in k^3 (columns v, J12): v -> Av goes with q -> q A^-1
    from itertools import product
    p=3; A=[[1,1,0],[0,1,1],[0,0,1]]; B=[[1,-1,1],[0,1,-1],[0,0,1]]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))%p
    col=lambda M,v:tuple(dot(r,v) for r in M)
    row=lambda q,M:tuple(dot(q,c) for c in zip(*M))
    assert all(row(r,B)==tuple(int(i==j) for j in range(3)) for i,r in enumerate(A))      # B = A^-1
    def norm(v):
        c=next(x for x in v if x); return tuple(x*c%p for x in v)          # c^-1 = c in F3
    P=sorted({norm(v) for v in product(range(p),repeat=3) if any(v)})
    assert len(P)==1+p+p*p
    lines={v:norm(col(A,v)) for v in P}; quot={q:norm(row(q,B)) for q in P}
    kills=lambda q,v:dot(q,v)==0
    assert sorted(lines.values())==sorted(quot.values())==P                # both are permutations of the 13 points
    assert all(kills(q,v)==kills(quot[q],lines[v]) for q in P for v in P)  # the kernel of q moves with the lines
    # wrong version: identify a quotient with the line of the same coordinates and let A act on both
    assert any(kills(q,v)!=kills(lines[q],lines[v]) for q in P for v in P)
    assert lines!=quot


def w01_1():
    """The cover of SL₂(ℝ) has infinite cyclic kernel, a larger center, and finite-dimensional
    representations miss the kernel."""
    # The cover acts on pairs (k, v): k counts full turns, the angle of v lies in [0, 2π).
    rot = lambda k, v: (k + (v[0] >= 0 > v[1]), (-v[1], v[0]))         # lift s of the quarter turn S
    shear = lambda k, v: (k, (v[0] + v[1], v[1]))                      # lift u of U = (1 1; 0 1), it keeps both half planes
    def act(word, p):
        for c in reversed(word): p = rot(*p) if c == 's' else shear(*p)
        return p
    pts = [(k, (x, y)) for k in (-1, 0, 2) for x in range(-3, 4) for y in range(-3, 4) if (x, y) != (0, 0)]
    same = lambda a, b: all(act(a, p) == act(b, p) for p in pts)
    assert same('sususu', 'ss')                                        # the relation (SU)^3 = S^2 lifts
    for n in range(1, 8):                                              # s^4 lies over 1 and adds one turn each time
        assert all(act('ssss'*n, (k, v)) == (k + n, v) for k, v in pts)
    assert same('ssu', 'uss')                                          # s^2 commutes with s and u, so it is central
    assert all(act('ss', (k, v))[1] == (-v[0], -v[1]) for k, v in pts) # it lies over -1: the center is larger than the kernel
    mul = lambda A, B: [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def killed(d, parity):       # X = y d/dx - x d/dy on binary forms of degree d: is the product of X^2 + m^2 zero?
        X = [[(d - j)*(i == j + 1) - j*(i == j - 1) for j in range(d + 1)] for i in range(d + 1)]
        P = [[int(i == j) for j in range(d + 1)] for i in range(d + 1)]
        for m in range(parity, d + 1, 2):
            P = mul(P, X if m == 0 else [[a + m*m*(i == j) for j, a in enumerate(r)] for i, r in enumerate(mul(X, X))])
        return not any(map(any, P))
    assert all(killed(d, d % 2) for d in range(1, 7))                  # eigenvalues im with m = d mod 2, so exp(2πX) = 1
    assert not any(killed(d, 1 - d % 2) for d in range(1, 7))          # exp(πX) = (-1)^d: a half turn is seen, a full turn never


def w18_1():
    """Rank plus root count gives the dimensions, and rank with dimension does not determine the type."""
    from itertools import permutations
    def cartan(n, *bonds):                                  # bond (i, j, a_ij, a_ji), a path where nothing is said
        A = [[2*(i == j) for j in range(n)] for i in range(n)]
        for i, j, a, b in bonds: A[i][j], A[j][i] = a, b
        return A
    path = lambda n: [(i, i + 1, -1, -1) for i in range(n - 1)]
    def dim(A):                                             # rank plus the roots made from simple ones by reflections
        n = len(A); R = {tuple(int(i == j) for j in range(n)) for i in range(n)}; new = list(R)
        while new:
            r = new.pop()
            for j in range(n):
                t = r[:j] + (r[j] - sum(r[i]*A[i][j] for i in range(n)),) + r[j+1:]
                if t not in R: R.add(t); new.append(t)
        return n + len(R)
    A, B = lambda n: cartan(n, *path(n)), lambda n: cartan(n, *path(n - 1), (n - 2, n - 1, -2, -1))
    C, D = lambda n: cartan(n, *path(n - 1), (n - 2, n - 1, -1, -2)), lambda n: cartan(n, *path(n - 1), (n - 3, n - 1, -1, -1))
    E = lambda n: cartan(n, *path(n - 1), (2, n - 1, -1, -1))
    F4, G2 = cartan(4, (0, 1, -1, -1), (1, 2, -2, -1), (2, 3, -1, -1)), cartan(2, (0, 1, -1, -3))
    assert [dim(X) for X in (G2, F4, E(6), E(7), E(8))] == [14, 52, 78, 133, 248]
    so, su, sp = lambda n: n*(n - 1)//2, lambda n: n*n - 1, lambda n: n*(2*n + 1)
    for n in range(3, 8): assert (dim(A(n)), dim(B(n)), dim(C(n)), dim(D(n))) == (su(n + 1), so(2*n + 1), sp(n), so(2*n))
    iso = lambda X, Y: any(all(X[i][j] == Y[p[i]][p[j]] for i in range(len(X)) for j in range(len(X))) for p in permutations(range(len(X))))
    assert iso(B(2), C(2)) and iso(A(3), D(3))              # Spin(5) = Sp(2) and Spin(6) = SU(4)
    assert dim(B(3)) == dim(C(3)) == 21 and not iso(B(3), C(3))   # Spin(7) and Sp(3): rank and dimension do not fix the type
    assert dim(B(6)) == dim(C(6)) == dim(E(6)) and not iso(B(6), E(6))


def w13_1():
    """Two antiholomorphic involutions of SL₂(ℂ) fix real dimension three, a holomorphic one fixes two."""
    from itertools import product                                     # complex numbers with small integer parts, so exact
    mul = lambda a, b: tuple(tuple(sum(a[i][k]*b[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    conj = lambda g: tuple(tuple(complex(z).conjugate() for z in r) for r in g)
    trans, neg = lambda g: tuple(zip(*g)), lambda g: tuple(tuple(-z for z in r) for r in g)
    inv = lambda g: ((g[1][1], -g[0][1]), (-g[1][0], g[0][0]))        # for determinant one
    split, compact, holomorphic = conj, lambda g: inv(trans(conj(g))), lambda g: inv(trans(g))
    Z = [complex(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    G = [((a, b), (c, d)) for a, b, c, d in product(Z, repeat=4) if a*d - b*c == 1]
    for s in (split, compact, holomorphic):                           # involutive automorphisms
        assert all(s(s(g)) == g for g in G) and all(s(mul(g, h)) == mul(s(g), s(h)) for g in G[::9] for h in G[::7])
    assert any(trans(conj(mul(g, h))) != mul(trans(conj(g)), trans(conj(h))) for g in G[::9] for h in G[::7])   # inverse needed
    basis = [tuple(tuple(c*z for z in r) for r in X) for c in (1, 1j) for X in (((1, 0), (0, -1)), ((0, 1), (0, 0)), ((0, 0), (1, 0)))]
    def fixed(ds):                                                    # real dimension of the fixed Lie algebra, (6 + trace)/2
        entry = lambda X, i: [X[0][0], X[0][1], X[1][0]][i % 3]
        part = lambda z, i: complex(z).imag if i > 2 else complex(z).real
        return (6 + sum(part(entry(ds(X), i), i) for i, X in enumerate(basis)))/2
    assert fixed(conj) == fixed(lambda X: neg(trans(conj(X)))) == 3   # SL2(R) and SU(2), half of the real dimension six
    assert fixed(lambda X: neg(trans(X))) == 2                        # a holomorphic involution fixes SO2(C), no real form
    size = lambda g: sum(abs(z)**2 for r in g for z in r)
    assert all(round(size(g)) == 2 for g in G if compact(g) == g)     # rows are unit vectors, so SU(2) is bounded
    assert all(split(((1, n), (0, 1))) == ((1, n), (0, 1)) for n in range(50))    # SL2(R) contains unbounded shears


def w04_1():
    """Orbit and stabilizer for two-planes in 𝔽_q⁴, Plücker points on the Klein quadric, and the incidence
    divisor."""
    from itertools import combinations, product
    from math import prod
    V, W0 = range(1, 16), {1, 2, 3}                                  # vectors of F_2^4 as bits, addition is ^
    G = [(a, b, c, d) for a in V for b in V if b != a for c in V if c not in (a, b, a ^ b)
         for d in V if d not in (a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c)]             # images of e1, e2, e3, e4
    orbit = {frozenset((a, b, a ^ b)) for a, b, c, d in G}
    P = [g for g in G if {g[0], g[1], g[0] ^ g[1]} == W0]            # stabilizer of the plane <e1, e2>
    levi = [g for g in P if {g[2], g[3], g[2] ^ g[3]} == {4, 8, 12}] # it also keeps the complement <e3, e4>
    assert len(G) == 20160 and len(orbit) == 35 == len(G)//len(P)
    assert len(G)//len(levi) == 35*2**4                              # block diagonal matrices are not the whole stabilizer
    gl = lambda n, q: prod(q**n - q**i for i in range(n))
    pairs = list(combinations(range(4), 2))
    def normal(v, q):                                                # representative of a point of projective space
        s = pow(next(x for x in v if x), -1, q); return tuple(s*x % q for x in v)
    for q in (2, 3):
        vec = [v for v in product(range(q), repeat=4) if any(v)]
        minors = {tuple((u[i]*v[j] - u[j]*v[i]) % q for i, j in pairs) for u, v in combinations(vec, 2)} - {(0,)*6}
        points = {normal(m, q) for m in minors}                      # Plücker points of all planes
        assert len(points) == gl(4, q)//(gl(2, q)**2*q**4) == (q*q + 1)*(q*q + q + 1)   # degree 16 - 12 = 4 in q
        space = {normal(p, q) for p in product(range(q), repeat=6) if any(p)}
        assert points == {p for p in space if (p[0]*p[5] - p[1]*p[4] + p[2]*p[3]) % q == 0} != space      # Klein quadric
        assert sum(p[5] == 0 for p in points) == 1 + q + 2*q*q + q**3   # planes that meet <e1, e2>, degree three


def w03_1():
    """Complete flags in 𝔽_q³: a line of the vector space, then a plane that contains it, and six Borel
    orbits."""
    from itertools import product, permutations
    for q in (2, 3):
        V = [v for v in product(range(q), repeat=3) if any(v)]
        dot = lambda a, v: sum(x*y for x, y in zip(a, v)) % q
        lines = {frozenset(tuple(c*x % q for x in v) for c in range(1, q)) for v in V}
        planes = {frozenset(v for v in V if dot(n, v) == 0) for n in V}
        flags = {(l, p) for l in lines for p in planes if l <= p}
        assert len(lines) == q*q + q + 1 and all(sum(l <= p for p in planes) == q + 1 for l in lines)    # P^2, then P^1
        assert len(flags) == (q*q + q + 1)*(q + 1)                                                      # degree 2 + 1 = 3
        assert sum(p <= r for p in planes for r in planes) == q*q + q + 1    # a line of P^2 lies in no second plane, degree 2
        det = lambda g: (g[0]*(g[4]*g[8] - g[5]*g[7]) - g[1]*(g[3]*g[8] - g[5]*g[6]) + g[2]*(g[3]*g[7] - g[4]*g[6])) % q
        G = [(g[:3], g[3:6], g[6:]) for g in product(range(q), repeat=9) if det(g) == 1]
        act = lambda g, S: frozenset(tuple(dot(r, v) for r in g) for v in S)
        e1 = next(l for l in lines if (1, 0, 0) in l)
        e12 = next(p for p in planes if (1, 0, 0) in p and (0, 1, 0) in p)
        B = [g for g in G if g[1][0] == g[2][0] == g[2][1] == 0]
        assert B == [g for g in G if act(g, e1) == e1 and act(g, e12) == e12] and len(G) == len(B)*len(flags)
        left, sizes = set(flags), []
        while left:
            l, p = next(iter(left)); o = {(act(b, l), act(b, p)) for b in B}
            left -= o; sizes.append(len(o))
        length = lambda w: sum(w[i] > w[j] for i in range(3) for j in range(i + 1, 3))
        assert sorted(sizes) == sorted(q**length(w) for w in permutations(range(3)))   # six Bruhat cells, one per permutation


def w06_1():
    """Left translation acts on the cosets gP and not on the cosets Pg, and the second quotient leaves the
    group P."""
    from fractions import Fraction
    V = range(1, 8)                                                  # vectors of F_2^3 as bits, a matrix is its three columns
    G = [(a, b, c) for a in V for b in V if b != a for c in V if c not in (a, b, a ^ b)]
    on = lambda g, v: (g[0]*(v & 1)) ^ (g[1]*(v >> 1 & 1)) ^ (g[2]*(v >> 2))
    mul = lambda g, h: tuple(on(g, v) for v in h)
    P = frozenset(g for g in G if g[0] == 1)                         # stabilizer of the line <e1>
    Q = frozenset(g for g in G if {g[0], g[1], g[0] ^ g[1]} == {1, 2, 3})      # stabilizer of the plane <e1, e2>
    left = lambda x, S: frozenset(mul(x, s) for s in S)
    right = lambda S, x: frozenset(mul(s, x) for s in S)
    GP, GQ, PG = {left(g, P) for g in G}, {left(g, Q) for g in G}, {right(P, g) for g in G}
    assert len(G) == 168 and len(P) == len(Q) == 24 and len(GP) == len(GQ) == len(PG) == 7
    assert all(left(x, c) in GP for x in G for c in GP)              # left translation permutes the cosets gP
    assert {x for x in G if left(x, P) == P} == P                    # the base point has stabilizer P
    assert {x for x in G if left(x, P) in PG} == P                   # xP is a right coset only for x in N(P) = P
    assert not all(left(x, c) in PG for x in G for c in PG)          # so left translation does not act on the cosets Pg
    fixed = lambda H, X: [c for c in X if all(left(h, c) == c for h in H)]
    assert len(fixed(P, GP)) == 1 and not fixed(P, GQ)               # equal size, no equivariant map, P and Q not conjugate
    assert Fraction(len(GP), len(G)) == Fraction(1, len(P))          # weighted count of [G\(G/P)], one point with group P
    assert Fraction(len(GP), len(G)) != 1                            # the plain orbit set would count one


def w12_1():
    """Exchanging roots and coroots turns Sp₂ₙ into SO₂ₙ₊₁ and SL₂ into PGL₂, and never gives the Spin
    group."""
    from itertools import combinations, combinations_with_replacement as multisets
    from fractions import Fraction as F
    def add(u, v): return tuple(a+b for a, b in zip(u, v))
    def e(n, i, s=1): return tuple(s*(i == j) for j in range(n))
    def coroot(a): return tuple(F(2*x, sum(y*y for y in a)) for x in a)
    def det(M):                                                  # exact determinant of a small matrix
        return F(1) if not M else sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))
    for n in (1, 2, 3, 4):                                       # X = Y = Z^n with the standard pairing in both groups
        std, zero = [e(n, i, s) for i in range(n) for s in (1, -1)], (0,)*n       # torus weights on k^(2n)
        Sp = {add(u, v) for u, v in multisets(std, 2)} - {zero}                   # sp(2n)   = Sym^2 k^(2n)
        SO = {add(u, v) for u, v in combinations(std+[zero], 2)} - {zero}         # so(2n+1) = Lambda^2 k^(2n+1)
        assert {coroot(a) for a in Sp} == SO and {coroot(a) for a in SO} == Sp    # the swap exchanges the two data
        if n == 1: assert Sp == {(2,), (-2,)} and SO == {(1,), (-1,)}             # SL2 = Sp2 and PGL2 = SO3
        # simple roots e_i - e_(i+1) and 2e_n or e_n. The index of the root lattice in X is the order of the center
        chain = [add(e(n, i), e(n, i+1, -1)) for i in range(n-1)]
        center = lambda last, X: abs(det(chain+[last])/det(X))
        Zn, spin = [e(n, i) for i in range(n)], [e(n, i) for i in range(n-1)]+[(F(1, 2),)*n]
        assert (center(e(n, n-1, 2), Zn), center(e(n, n-1), Zn)) == (2, 1)        # Sp has center of order 2, its dual SO has none
        assert center(e(n, n-1), spin) == 2       # Spin(2n+1) has the roots of SO(2n+1), so type B_n alone leaves two candidates for the dual
        if n > 2: assert len({a for a in Sp if sum(x*x for x in a) == 2}) != len({a for a in SO if sum(x*x for x in a) == 1})


def w16_1():
    """Roots and center do not determine the group: SO₁₂ and HSpin₁₂ differ, while triality identifies SO₈
    and HSpin₈."""
    from itertools import permutations
    from fractions import Fraction as F
    h = F(1, 2)
    def dot(a, b): return sum(x*y for x, y in zip(a, b))
    def name(x):                    # class in P/Q for D_n, n even: 0, v = vector, s and c = half-spin
        if all(F(t).denominator == 1 for t in x): return '0v'[int(sum(x)) % 2]
        return 'sc'[int(sum(x)-F(len(x), 2)) % 2]
    def images(n):                  # images of the classes v and s under all automorphisms of the diagram D_n
        e = [tuple(F(i == j) for j in range(n)) for i in range(n)]
        S = [tuple(a-b for a, b in zip(e[i], e[i+1])) for i in range(n-1)]+[tuple(a+b for a, b in zip(e[n-2], e[n-1]))]
        P = [tuple(F(j <= i) for j in range(n)) for i in range(n-2)]+[(h,)*(n-1)+(-h,), (h,)*n]     # fundamental weights
        assert all(dot(P[i], S[j]) == (i == j) for i in range(n) for j in range(n))
        assert all(name(tuple(a-dot(w, s)*b for a, b in zip(w, s))) == name(w) for w in P for s in S)   # W is trivial on P/Q
        assert name(P[0]) == 'v' and name(P[n-1]) == 's' and {name([2*t for t in w]) for w in P} == {'0'}   # classes of order 2
        C = [[dot(a, b) for b in S] for a in S]
        aut = [p for p in permutations(range(n)) if all(C[i][j] == C[p[i]][p[j]] for i in range(n) for j in range(n))]
        return sorted(name(P[p[0]]) for p in aut), {name(P[p[n-1]]) for p in aut}
    # character lattices of index 2 over Q: Q with the class v is SO(2n), Q with s or c is a half-spin group, all with center of order 2
    v4, s4 = images(4); v6, s6 = images(6)
    assert s6 == {'s', 'c'} and 'v' not in s6            # SO(12), HSpin(12): same roots, same center, root data not isomorphic
    assert 'v' in s4                                     # D4 is special: triality makes HSpin(8) isomorphic to SO(8)
    assert len(v4) == 6 and v4.count('v') == 2           # P is kept by all six symmetries of D4, the lattice of SO(8) by two


def w15_1():
    """Bonds 1, 2, 3 become labels 3, 4, 6, and B₃ and C₃ differ only by the arrow, which duality reverses."""
    from itertools import permutations
    from fractions import Fraction as F
    def dot(a, b): return sum(F(x)*y for x, y in zip(a, b))
    def refl(a, x): c = 2*dot(x, a)/dot(a, a); return tuple(p-c*q for p, q in zip(x, a))
    def order(a, b):                          # order of the product of two reflections, acting on their roots
        x, y, k = refl(a, refl(b, a)), refl(a, refl(b, b)), 1
        while (x, y) != (a, b): x, y, k = refl(a, refl(b, x)), refl(a, refl(b, y)), k+1
        return k
    def diagrams(S):                          # Dynkin: (i, j) -> (bonds, end at which the arrow points). Coxeter: (i, j) -> label
        C = [[2*dot(a, b)/dot(b, b) for b in S] for a in S]; n = range(len(S))      # C[i][j] = <root i, coroot j>
        E = [(i, j) for i in n for j in n if i != j and C[i][j]]
        point = lambda i, j: None if C[i][j] == C[j][i] else i if dot(S[i], S[i]) < dot(S[j], S[j]) else j
        return {(i, j): (C[i][j]*C[j][i], point(i, j)) for i, j in E}, {(i, j): order(S[i], S[j]) for i, j in E}
    def same(D, E, n, f): return any({(p[i], p[j]): f(v, p) for (i, j), v in D.items()} == E for p in permutations(range(n)))
    dynkin = lambda D, E, n: same(D, E, n, lambda v, p: (v[0], None if v[1] is None else p[v[1]]))
    coxeter = lambda D, E, n: same(D, E, n, lambda v, p: v)
    A2, G2 = [(1,-1,0), (0,1,-1)], [(1,-1,0), (-2,1,1)]
    B3, C3 = [(1,-1,0), (0,1,-1), (0,0,1)], [(1,-1,0), (0,1,-1), (0,0,2)]
    dual = lambda S: [tuple(2*x/dot(a, a) for x in a) for a in S]
    label = {D[k][0]: L[k] for S in (A2, B3, G2) for D, L in [diagrams(S)] for k in D}
    assert label == {1: 3, 2: 4, 3: 6}                            # bonds 1, 2, 3 become labels 3, 4, 6
    (DB, LB), (DC, LC) = diagrams(B3), diagrams(C3)
    assert coxeter(LB, LC, 3) and not dynkin(DB, DC, 3)           # one Coxeter diagram, two Dynkin diagrams
    assert dynkin(diagrams(dual(B3))[0], DC, 3)                   # passing to coroots reverses the arrow
    assert DB[1, 2] == (2, 2) and DC[1, 2] == (2, 1)              # the arrow points to e3 in B3 and to e2-e3 in C3, the short ends


def w14_1():
    """Lattice classes form a tree of valency q+1 with distance |a−b|, and PGL₂ can invert an edge."""
    from math import gcd
    # a sublattice of Z_p^2 of index p^k is spanned by the columns (p^a, 0), (b, p^c) with a+c = k and 0 <= b < p^a
    def val(x, p): return 99 if x == 0 else next(k for k in range(99) if x % p**(k+1))
    def exponents(L, M, p):                       # M = span of p^x f1, p^y f2 for a basis f1, f2 of L
        (a, b, c), (d, e, f) = L, M
        low, s = min(val(x, p) for x in (c*d, c*e-b*f, a*f)), val(a*c, p)
        return low-s, val(d*f, p)-low
    def dist(L, M, p): x, y = exponents(L, M, p); return abs(x-y)
    for p, R in ((2, 4), (3, 3)):
        sub = lambda k: [(p**a, b, p**(k-a)) for a in range(k+1) for b in range(p**a)]
        sphere = [[L for L in sub(k) if gcd(*L) % p] for k in range(R+1)]        # one primitive lattice for each vertex
        V, o = sum(sphere, []), (1, 0, 1)
        assert [len(s) for s in sphere] == [1]+[(p+1)*p**(k-1) for k in range(1, R+1)]
        assert all(dist(o, L, p) == k for k, s in enumerate(sphere) for L in s)
        near = {L: [M for M in V if dist(L, M, p) == 1] for L in V}
        assert all(len(near[L]) == p+1 for s in sphere[:R] for L in s)           # valency q+1
        assert all(sum(M in sphere[k-1] for M in near[L]) == 1 for k in range(1, R+1) for L in sphere[k])     # one edge toward o: connected
        assert sum(map(len, near.values())) == 2*(len(V)-1)                      # one edge less than vertices, so the graph is a tree
        assert len(sub(2)) == p*p+p+1 != len(sphere[2])                          # counting lattices instead of homothety classes fails
        assert exponents(o, (p, 0, p), p) == (1, 1) and exponents(o, (p*p, 0, p), p) == (1, 2)     # shift by a common exponent
        # g = (0 1; p 0) sends e1 to p e2 and e2 to e1. It exchanges the ends of the standard edge, so types are not preserved
        end, g_o, g_end = (1, 0, p), (1, 0, p), (p, 0, p)
        assert dist(o, end, p) == 1 and dist(g_o, end, p) == 0 and dist(g_end, o, p) == 0
        assert dist(g_o, o, p) != 0               # g fixes the edge as a set and moves both ends: use the pointwise stabilizer


def w08_1():
    """Maps out of the presentation use elements with square one, and diagram symmetries must keep the
    labels."""
    from itertools import permutations, product
    def mul(a, b): return tuple(a[i] for i in b)
    def order(x):
        e = tuple(range(len(x))); y, k = x, 1
        while y != e: y, k = mul(y, x), k+1
        return k
    def extends(S, X):                            # does s_i -> x_i extend to a homomorphism on the group generated by S?
        e = tuple(range(len(S[0]))); f = {e: tuple(range(len(X[0])))}; todo = [e]
        for w in todo:
            for s, x in zip(S, X):
                ws, y = mul(w, s), mul(f[w], x)
                if ws not in f: f[ws] = y; todo.append(ws)
                elif f[ws] != y: return False
        return True
    def labels(S): return [[order(mul(a, b)) for b in S] for a in S]
    # signed permutations of e1, e2, e3 as permutations of 0..5, with i+3 for -e_i: exchange 1 and 2, exchange 2 and 3, negate 3
    B3 = [(1, 0, 2, 4, 3, 5), (0, 2, 1, 3, 5, 4), (0, 1, 5, 3, 4, 2)]; A3 = [(1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)]
    assert labels(B3) == [[1, 3, 2], [3, 1, 4], [2, 4, 1]] and labels(A3) == [[1, 3, 2], [3, 1, 3], [2, 3, 1]]
    for S in (A3, B3): assert all(extends(S, [S[i] for i in p]) == (labels([S[i] for i in p]) == labels(S)) for p in permutations(range(3)))
    assert extends(A3, A3[::-1]) and not extends(B3, B3[::-1])       # reversing the path keeps the edges of B3 but not the relations
    H = list(permutations(range(4))); st = [B3[1], B3[2]]            # rank two, label 4, into the symmetric group on four letters
    maps = {(x, y) for x, y in product(H, H) if extends(st, [x, y])}
    square_one = {(x, y) for x, y in product(H, H) if order(x) <= 2 and order(y) <= 2 and 4 % order(mul(x, y)) == 0}
    involutions = {(x, y) for x, y in square_one if order(x) == order(y) == 2}
    assert maps == square_one and maps != involutions


def w17_1():
    """Bounded orbit dimension leaves finitely many orbits for PGL_n only, and orbit counts match Sym^m of
    the dual group."""
    from itertools import product
    def height(l): return sum(l[i]-l[j] for i in range(len(l)) for j in range(i+1, len(l)))       # <2 rho, l> in type A
    def dominant(n, N): return [l for l in product(range(-N, N+1), repeat=n) if all(l[i] >= l[i+1] for i in range(n-1))]
    def orbits(n, d, N, adjoint):          # dominant cocharacters of GL_n or PGL_n with orbit dimension at most d, entries up to N
        L = [l for l in dominant(n, N) if height(l) <= d]
        return len({tuple(x-l[-1] for x in l) for l in L} if adjoint else L)
    for n, d in ((2, 3), (3, 4)):
        assert orbits(n, d, 6, True) == orbits(n, d, 8, True)        # PGL_n: a bound on the dimension leaves finitely many orbits
        assert orbits(n, d, 8, False) > orbits(n, d, 6, False)       # GL_n: central shifts give more and more orbits
    assert [orbits(1, 0, N, False) for N in (2, 4, 8)] == [5, 9, 17] # GL_1: infinitely many points, all of dimension zero
    # GL_2 over F_p: lattices of index p^m in the standard one fill the orbits (a, b) with a+b = m, the closure of the orbit (m, 0)
    def val(x, p): return 99 if x == 0 else next(k for k in range(99) if x % p**(k+1))
    for p, m in product((2, 3, 5), range(5)):
        count = {}
        for a in range(m+1):
            for b in range(p**a):
                low = min(a, m-a, val(b, p)); count[m-low, low] = count.get((m-low, low), 0)+1
        assert all(c == (1 if a == b else (p+1)*p**(height((a, b))-1)) for (a, b), c in count.items())    # dimension <2 rho, (a, b)>
        assert sum(count.values()) == sum(p**i for i in range(m+1))  # m+1 cells, the dimension of Sym^m of the dual GL_2
        if m > 1: assert count[m, 0] != sum(p**i for i in range(m+1))   # the open orbit alone does not give Sym^m


def u04_1():
    """Reduction types of integral Weierstrass models: a node leaves p−1 or p+1 smooth points, a cusp leaves
    p, and regularity of the total space is a separate condition."""
    from itertools import product
    def inv(a1,a2,a3,a4,a6):          # c4 and discriminant of y²+a1xy+a3y = x³+a2x²+a4x+a6
        b2,b4,b6=a1*a1+4*a2,2*a4+a1*a3,a3*a3+4*a6; b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
        return b2*b2-24*b4,-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    F=lambda a,x,y: y*y+a[0]*x*y+a[2]*y-x**3-a[1]*x*x-a[3]*x-a[4]
    def fiber(a,p):                   # singular points and number of smooth points, infinity included
        P=[(x,y) for x,y in product(range(p),repeat=2) if F(a,x,y)%p==0]
        S=[(x,y) for x,y in P if (a[0]*y-3*x*x-2*a[1]*x-a[3])%p==0==(2*y+a[0]*x+a[2])%p]
        return S,len(P)-len(S)+1
    for p in (2,3,5):
        for a in product((-1,0,1,2),(-1,0,1),(0,1),(-1,0,1),(-2,-1,0,1,2)):
            c4,D=inv(*a); S,n=fiber(a,p)
            assert len(S)==(D%p==0)   # one singular point if p divides the discriminant, otherwise none
            assert not S or n in ((p-1,p+1) if c4%p else (p,))     # node if p does not divide c4, else cusp
    regular=lambda a,p: F(a,*fiber(a,p)[0][0])%p**2!=0             # total space at the singular point
    p=5; node,node2,cusp,cusp2=(0,1,0,0,p),(0,1,0,0,p*p),(0,0,0,0,p),(0,0,0,0,p*p)
    assert [fiber(a,p)[1] for a in (node,node2,cusp,cusp2)]==[p-1,p-1,p,p]
    # tempting: a regular model has smooth fibers, or the type of the fiber decides regularity
    assert [regular(a,p) for a in (node,node2,cusp,cusp2)]==[True,False,True,False]
    # tempting: the generic fiber fixes the special fiber. (x,y) -> (x/25,y/125) joins these two models over Q
    big,small=(0,0,0,0,p**6),(0,0,0,0,1)
    assert inv(*big)[1]==p**12*inv(*small)[1] and fiber(big,p)==([(0,0)],p) and fiber(small,p)==([],p+1)
    aut=lambda a,b,q: sum((u**4*a-a)%q==0==(u**6*b-b)%q for u in range(1,q))    # automorphisms of y²=x³+ax+b fixing O
    assert all((aut(-3,2,q),aut(0,0,q))==(2,q-1) for q in (5,7,11,13))          # node: finite. cusp: grows with q


def u04_2():
    """Blowup of ℙ¹ over ℤ at a point over p: two lines with one common point, 2p+1 points, and a regular
    surface at the node."""
    from itertools import product
    P1=lambda q: [(1,a) for a in range(q)]+[(0,1)]
    def fiber(c,q):      # F_q-points of T1·V0 = c·T0·V1 in P1 x P1, for c=p the blowup of P1 over Z at p=0, T1=0
        return [(t,v) for t in P1(q) for v in P1(q) if (t[1]*v[0]-c*t[0]*v[1])%q==0]
    def tangent(c,p):    # dimension of m/m² for m=(p,t,v) in Z[t,v]/(tv-c), counted in R/m²
        M=[(a,b,d) for a in range(p*p) for b in range(p) for d in range(p)]        # a+bt+dv, tv=0, pt=pv=0
        ideal={(k*c%(p*p),0,0) for k in range(p*p)}                                # tv=c makes c zero
        size=len(M)//len(ideal); n=0
        while p**(n+1)<size: n+=1
        return n
    for p in (2,3,5,7):
        for q in (2,3,5,7,11): assert len(fiber(p,q))==(2*q+1 if q==p else q+1)    # only the fiber at p changes
        X=fiber(p,p); E={x for x in X if x[0]==(1,0)}; L={x for x in X if x[1]==(0,1)}
        assert len(E)==len(L)==p+1 and E|L==set(X) and E&L=={((1,0),(0,1))}        # two lines, one common point
        assert tangent(p,p)==2                          # the surface is regular at the node of the fiber
        assert len(X)!=2*(p+1) and len(X)!=p+1          # tempting: disjoint lines, or an unchanged fiber
        assert tangent(p*p,p)==3                        # tempting: every model with this fiber is regular


def u01_1():
    """ℚ(√3,i) over ℚ(√3) is étale at every finite prime although ℤ[√3] has class number one."""
    from math import isqrt
    def mul(a,b):                     # Z[z] with z⁴ = z²-1, z a primitive 12th root of unity
        c=[0]*7
        for i,x in enumerate(a):
            for j,y in enumerate(b): c[i+j]+=x*y
        for k in (6,5,4): c[k-2]+=c[k]; c[k-4]-=c[k]
        return c[:4]
    def det(M): return M[0][0] if len(M)==1 else sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))
    e=[[int(i==j) for i in range(4)] for j in range(4)]; tr=lambda a: sum(mul(a,e[j])[j] for j in range(4))
    i,s=e[3],[0,2,0,-1]               # i = z³ and √3 = 2z-z³, so L = Q(z) = K(i) with K = Q(√3)
    assert mul(i,i)==[-1,0,0,0] and mul(s,s)==[3,0,0,0]
    assert det([[tr(mul(x,y)) for y in e] for x in e])==12**2     # disc(L) = disc(K)²: L/K is étale at every finite prime
    def classes(d):                   # narrow and wide class number of discriminant d > 0 from cycles of reduced forms
        R=[(a,b,(b*b-d)//(4*a)) for b in range(1,isqrt(d)+1) for a in range(-d,d+1) if a and (b*b-d)%(4*a)==0
           and (2*abs(a)+b)**2>d and (2*abs(a)<b or (2*abs(a)-b)**2<d)]
        def step(f): a,b,c=f; r=max(r for r in range(-3*d,isqrt(d)+1) if (r+b)%(2*c)==0); return c,r,(r*r-d)//(4*c)
        def count(moves):
            left,n=set(R),0
            while left:
                n+=1; todo=[left.pop()]
                while todo: f=todo.pop(); N={m(f) for m in moves}&left; left-=N; todo+=N
            return n
        return count([step]),count([step,lambda f:(-f[0],f[1],-f[2])])
    assert classes(5)==classes(8)==(1,1) and classes(60)==(4,2)
    assert classes(12)==(2,1)         # tempting: the class group, of order 1, counts the abelian covers of Spec Z[√3]


def u06_1():
    """Genus of X₀(N) for N ≤ 30 from the orbifold area: the elliptic stabilizers are needed and survive at
    some levels N > 1."""
    from math import gcd
    from fractions import Fraction as Q
    def data(N):                      # Γ₀(N) acting on H: index, elliptic points of order 2 and 3, cusps
        U=[u for u in range(1,N+1) if gcd(u,N)==1]
        nf=lambda c,d: min((u*c%N,u*d%N) for u in U)
        X={nf(c,d) for c in range(N) for d in range(N) if gcd(gcd(c,d),N)==1}
        act=lambda x,g: nf(x[0]*g[0]+x[1]*g[2],x[0]*g[1]+x[1]*g[3])
        fix=lambda g: sum(act(x,g)==x for x in X)
        left,cusps=set(X),0
        while left:                   # cusps are the orbits of the translation
            cusps+=1; x=next(iter(left))
            while x in left: left.remove(x); x=act(x,(1,1,0,1))
        return len(X),fix((0,-1,1,0)),fix((0,-1,1,1)),cusps
    stab=[(a,b,c,d) for a in range(-2,3) for b in range(-2,3) for c in range(-2,3) for d in range(-2,3)
          if a*d-b*c==1 and (a,b)==(d,-c)]                   # matrices of determinant 1 with g(i) = i
    assert len(stab)==4 and len({max(g,tuple(-x for x in g)) for g in stab})==2
    genus=lambda m,e2,e3,c: 1+Q(m,12)-Q(e2,4)-Q(e3,3)-Q(c,2)  # hyperbolic area with cone points and cusps
    G={N:genus(*data(N)) for N in range(1,31)}
    assert all(g.denominator==1 and g>=0 for g in G.values()) and (G[1],G[11],G[13],G[23])==(0,1,0,2)
    assert data(1)==(1,1,1,1) and data(4)[1:3]==data(11)[1:3]==(0,0)
    assert data(13)[1:3]==(2,2)       # tempting: a level N > 1 removes the elliptic points
    assert genus(1,0,0,1).denominator!=1                      # tempting: a smooth surface without cone points


def u07_1():
    """Points of the arithmetic site: subgroups of ℚ up to isomorphism of ordered groups, while order
    isomorphism identifies ℤ[1/2] and ℤ[1/3]."""
    from fractions import Fraction as Q
    from itertools import product
    INF=float('inf')
    # H_e = subgroup of Q with v_p(x) >= -e_p at p = 2,3,5 and x integral elsewhere, q·H_e = H_(e-v(q))
    E=list(product((0,1,2,INF),repeat=3)); shifts=list(product(range(-2,3),repeat=3))
    iso=lambda e,f: any(tuple(x-s for x,s in zip(e,q))==f for q in shifts)     # isomorphic ordered groups
    reps=[]
    for e in E:
        if not any(iso(e,f) for f in reps): reps.append(e)
    assert len(reps)==8 and not iso((INF,0,0),(0,INF,0))      # Z[1/2] and Z[1/3] are different point classes
    # tempting: isomorphism of ordered sets. Back and forth between Z[1/2] and Z[1/3]
    def elements(p): return [Q(n,p**k) for k in range(4) for n in range(-2*p**k,2*p**k+1)][:60]
    A,B=elements(2),elements(3); f={}
    def partner(x,g,p):               # an element of Z[1/p] in the same gap of the finite partial map g
        if x in g: return g[x]
        lo=[g[a] for a in g if a<x]; hi=[g[a] for a in g if a>x]
        l=max(lo) if lo else (min(hi)-2 if hi else Q(0)); h=min(hi) if hi else l+2
        return l+(h-l)*Q(1,2 if p==2 else 3)
    for a,b in zip(A,B):
        f[a]=partner(a,f,3); g={v:k for k,v in f.items()}; f[partner(b,g,2)]=b
    K=sorted(f); assert set(A)<=set(K) and set(B)<=set(f.values())
    assert all(f[x]<f[y] for x,y in zip(K,K[1:]))             # every finite stage is an order isomorphism
    assert all(v.denominator%2 for v in f.values()) and Q(1,2) in f           # yet 1/2 is no element of Z[1/3]


def u19_1():
    """Return times of an adèle class with vanishing p-component: exactly the powers of p, and only the time
    zero without the finite units."""
    from fractions import Fraction as Q
    from itertools import product
    P=(2,3,5,7)
    def val(q,p):
        q=Q(q); n=0
        while q.numerator%p==0: q/=p; n+=1
        while q.denominator%p==0: q*=p; n-=1
        return n
    mult=[s*Q(2)**a*Q(3)**b*Q(5)**c*Q(7)**d for s in (1,-1) for a,b,c,d in product(range(-3,4),repeat=4)]
    def returns(x,units):             # x = (real component, components at 2,3,5,7), all others 1
        real,fin=x[0],x[1:]; out=set()
        for q in mult:                # scaling by t>0 at infinity comes back iff (t·real, fin) = q·(real, fin)·u
            t=q                       # forced at infinity, since real != 0
            same=all(y==0 or (val(q,p)==0 if units else q==1) for p,y in zip(P,fin))
            if t>0 and same and (units or q==1): out.add(t)      # the components at all other primes are one
        return out
    x5=(1,1,1,0,1)                    # p = 5 with vanishing component, everything else one
    R=returns(x5,True)
    assert R=={Q(5)**k for k in range(-3,4)} and min(t for t in R if t>1)==5     # least positive log-time log 5
    assert returns(x5,False)=={1}     # tempting: the same period without the finite units
    assert returns((1,1,1,1,1),True)=={1}                                        # an idele class never returns
    two=returns((1,0,0,1,1),True)     # tempting: every vanishing component adds a circle. 2^a·3^b has no least value
    assert Q(9,8) in two and min(t for t in two if t>1)<2


def u16_1():
    """Geometric fibers have degree many points exactly at the unramified primes, the fiber over a prime can
    have fewer, and n = efg needs a Galois cover."""
    def rank(M, p):
        M = [r[:] for r in M]; r = 0
        for c in range(len(M)):
            k = next((i for i in range(r, len(M)) if M[i][c] % p), None)
            if k is None: continue
            M[r], M[k] = M[k], M[r]; u = pow(M[r][c], -1, p)
            for i in range(r+1, len(M)): M[i] = [(a - M[i][c]*u*b) % p for a, b in zip(M[i], M[r])]
            r += 1
        return r
    def fiber(f, p):    # Z[x]/(x^n + f[n-1]x^(n-1) + ... + f[0]) base changed to F_p: (geometric points, points)
        n = len(f); v = [1]+[0]*(n-1); F = []       # rows of F: x^(ip), the matrix of b -> b^p
        for k in range((n-1)*p+1):
            if k % p == 0: F.append(v)
            v = [((v[i-1] if i else 0) - v[-1]*f[i]) % p for i in range(n)]
        G = F                                       # a high power of Frobenius kills exactly the nilpotents
        for _ in range(n): G = [[sum(a*b for a, b in zip(r, c)) % p for c in zip(*F)] for r in G]
        return rank(G, p), n - rank([[F[i][j]-(i == j) for j in range(n)] for i in range(n)], p)
    gauss, cubic, zeta12 = [1, 0], [-1, -1, 0], [1, 0, -1, 0]        # x^2+1, x^3-x-1, x^4-x^2+1
    for f, disc in ((gauss, -4), (cubic, -23), (zeta12, 144)):
        for p in (2, 3, 5, 7, 11, 13, 23, 59):
            assert (fiber(f, p)[0] == len(f)) == (disc % p != 0)     # degree many geometric points iff étale at p
            if f != cubic: g, r = fiber(f, p); assert len(f) % g == 0 == g % r        # n = e*f*g for Galois covers
    assert [fiber(gauss, p) for p in (5, 3, 2)] == [(2, 2), (2, 1), (1, 1)]   # at 3 one point of degree 2, at 2 nilpotents
    assert fiber(cubic, 5) == (3, 2) and fiber(zeta12, 2) == (2, 1)           # not Galois: 2 does not divide 3


def u08_1():
    """Every quadratic étale algebra over ℤ splits, over ℤ[1/2] this fails, and Minkowski's bound settles
    the other degrees."""
    from fractions import Fraction as Q
    from math import factorial, isqrt
    # a quadratic algebra with basis 1, x is R[x]/(x^2+bx+c); it is étale over R = Z[1/N] iff b^2-4c is a unit of R
    def unit(D, N):
        D = abs(D)
        for q in range(2, N+1):
            while D and N % q == 0 and D % q == 0: D //= q
        return D == 1
    square = lambda D: D >= 0 and isqrt(D)**2 == D
    box = [(b, c) for b in range(-30, 31) for c in range(-300, 301)]
    full = [(b, c) for b, c in box if unit(b*b-4*c, 1)]
    assert len(full) > 20 and all(b*b-4*c == 1 for b, c in full)               # discriminant -1 never occurs
    assert all((x*x+b*x+c, y*y+b*y+c) == (0, 0) for b, c in full for x, y in [((-b-1)//2, (-b+1)//2)])   # split
    # on the smaller base Z[1/2] the statement fails: Z[1/2][i] is étale and does not split
    part = {b*b-4*c for b, c in box if unit(b*b-4*c, 2)}
    assert -4 in part and not square(-4) and 8 in part and not square(8)
    # all degrees n >= 2, Minkowski: |d| >= (n^n/n!)^2 (pi/4)^n > 1, here with 3 in place of pi
    low = lambda n: Q(n**n, factorial(n))**2 * Q(3, 4)**n
    assert all(low(n) > 1 for n in range(2, 60)) and not low(1) > 1            # n = 1 is Q itself


def u11_1():
    """On 𝔽₈ geometric Frobenius is the fourth power and differs from squaring, on 𝔽₉ the two conventions
    agree."""
    # F_q = F_p[a]/(m), elements as coefficient tuples, lowest degree first, m monic given by its lower coefficients
    def field(p, m):
        n = len(m)
        def mul(u, v):
            w = [0]*(2*n-1)
            for i, a in enumerate(u):
                for j, b in enumerate(v): w[i+j] += a*b
            for k in range(2*n-2, n-1, -1):
                for i in range(n): w[k-n+i] -= w[k]*m[i]
            return tuple(c % p for c in w[:n])
        def power(u, e):
            r = (1,)+(0,)*(n-1)
            for _ in range(e): r = mul(r, u)
            return r
        els = [()]
        for _ in range(n): els = [t+(c,) for t in els for c in range(p)]
        return els, power
    els, power = field(2, (1, 1, 0))                        # F_8, a^3 = a+1
    arith = {u: power(u, 2) for u in els}; geom = {v: u for u, v in arith.items()}
    assert len(geom) == 8 and all(geom[u] == power(u, 4) for u in els)          # the inverse of squaring is x -> x^4
    assert any(arith[u] != geom[u] for u in els) and all(arith[arith[arith[u]]] == u for u in els)   # order three
    assert [u for u in els if arith[u] == u] == [(0, 0, 0), (1, 0, 0)] == [u for u in els if geom[u] == u]
    # a tempting test of the convention on an order two example sees nothing: on F_9 cubing is its own inverse
    els9, power9 = field(3, (1, 0)); a9 = {u: power9(u, 3) for u in els9}; g9 = {v: u for u, v in a9.items()}
    assert a9 == g9 and a9[(0, 1)] == (0, 2)                # i -> -i for both, the sign line cannot tell them apart


def u18_1():
    """Closed points of Spec ℤ[x] over p are Frobenius orbits and irreducible polynomials, points with
    values in 𝔽_q are too many."""
    from itertools import product
    def rem(h, g, p):                      # remainder by the monic g over F_p, coefficients lowest degree first
        h = [c % p for c in h]
        while len(h) >= len(g):
            c = h.pop(); k = len(h)-len(g)+1
            for i in range(len(g)-1): h[k+i] = (h[k+i] - c*g[i]) % p
        return tuple(h)
    def monic(p, d): return [t+(1,) for t in product(range(p), repeat=d)]
    def irreducible(g, p): return all(any(rem(g, m, p)) for d in range(1, (len(g)-1)//2+1) for m in monic(p, d))
    def orbits(p, d):                      # Frobenius orbits on A^1(F_q), F_q = F_p[a]/(g), q = p^d, u(a)^p = u(a^p)
        g = next(m for m in monic(p, d) if irreducible(m, p)); out = set()
        frob = lambda u: (rem([0 if i % p else u[i//p] for i in range((d-1)*p+1)], g, p) + (0,)*d)[:d]
        for u in product(range(p), repeat=d):
            o = [u]
            while frob(o[-1]) != u: o.append(frob(o[-1]))
            out.add(frozenset(o))
        return out
    for p, d in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (5, 2)):
        size = [len(o) for o in orbits(p, d)]
        for f in range(1, d+1):            # closed points (p,g) of Spec Z[x] whose residue field has p^f elements
            assert size.count(f) == (sum(irreducible(g, p) for g in monic(p, f)) if d % f == 0 else 0)
        assert d == 1 or len(size) < p**d  # counting points with values in F_q instead of orbits gives too many
    assert irreducible((1, 0, 1), 3) and not irreducible((1, 0, 1), 5) and not irreducible((1, 0, 1), 2)


def u15_1():
    """Primes of ℤ[x] specialize along inclusion, the reverse fails, and two sections meet only above primes
    dividing their difference."""
    from itertools import product
    # primes of Z[x] used here: (0), (p), (f) with f monic irreducible, (p, g) with g monic irreducible mod p. None stands for a missing generator
    def member(h, P):
        p, f = P; h = list(h)              # coefficients lowest degree first
        if f:
            while len(h) >= len(f):
                c = h.pop()
                for i in range(len(f)-1): h[len(h)-len(f)+1+i] -= c*f[i]
        return all(c % p == 0 for c in h) if p else not any(h)
    box = list(product(range(-6, 7), repeat=3))
    contained = lambda P, Q: all(member(h, Q) for h in box if member(h, P))
    specializes = contained                # P specializes to Q iff every V(h) that contains P contains Q
    zero, x, x6 = (0, None), (0, (0, 1)), (0, (6, 1))
    for p in (2, 3, 5):
        assert specializes(zero, (p, None)) and specializes((p, None), (p, (0, 1))) and specializes(x, (p, (0, 1)))
        assert not specializes((p, (0, 1)), x) and not specializes((p, None), zero)      # the reversed direction fails
        assert not specializes(x, (p, None)) and not specializes((p, None), x)           # horizontal and vertical curve
        assert not specializes(x, (p, (1, 1)))                                           # (p, x+1) lies off the section x = 0
    # the sections x = 0 and x = -6 have different generic points and meet exactly above the primes dividing 6
    assert [p for p in (2, 3, 5) if specializes(x, (p, (0, 1))) and specializes(x6, (p, (0, 1)))] == [2, 3]
    assert not specializes(x, x6) and not specializes(x6, x)


def u12_1():
    """The product formula holds for the normalized places of ℚ and fails without the real place or with
    another normalization."""
    from fractions import Fraction as Q
    def size(x, p, base=None):             # normalized p-adic absolute value of x != 0, |p| = 1/p
        n = 0; a, b = x.numerator, x.denominator
        while a % p == 0: a //= p; n += 1
        while b % p == 0: b //= p; n -= 1
        return Q(1, base or p)**n
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    x = Q(6, 5)
    assert [size(x, p) for p in (2, 3, 5)] + [abs(x)] == [Q(1, 2), Q(1, 3), 5, x] and all(size(x, p) == 1 for p in primes[3:])
    def total(x, skip=(), base=None):
        r = 1 if 'inf' in skip else abs(x)
        for p in primes:
            if p not in skip: r *= size(x, p, base if p == 2 else None)
        return r
    box = [Q(s*a, b) for a in range(1, 24) for b in range(1, 24) for s in (1, -1)]
    assert all(total(x) == 1 for x in box)                      # the product formula
    assert any(total(x, skip=('inf',)) != 1 for x in box)       # it needs the real place
    assert any(total(x, base=4) != 1 for x in box)              # and the normalization |2| = 1/2, an equivalent value fails
    assert size(Q(1, 2), 2) == 2                                # so 1/2 lies outside the closed unit ball of Q_2


def z14_1():
    """Gauss norms are multiplicative, the supremum norm of an annulus is not."""
    from fractions import Fraction as F
    from itertools import product
    p=3
    def norm(q):                                   # p-adic absolute value on the rationals
        if q==0: return F(0)
        a,b,r=F(q).numerator,F(q).denominator,F(1)
        while a%p==0: a//=p; r/=p
        while b%p==0: b//=p; r*=p
        return r
    def mul(f,g):                                  # Laurent polynomials {exponent: coefficient}
        h={}
        for i,a in f.items():
            for j,b in g.items(): h[i+j]=h.get(i+j,0)+a*b
        return h
    gauss=lambda f,r: max(norm(c)*r**k for k,c in f.items())
    polys=[dict(enumerate(c)) for c in product((0,1,-1,3,F(1,3)),repeat=3) if any(c)]
    for f,g in product(polys[::7],polys[::5]):
        for r in (F(1),F(1,3)): assert gauss(mul(f,g),r)==gauss(f,r)*gauss(g,r)      # Gauss norms are points
    T,T1={1:1},{1:1,0:-1}
    at1=lambda f: norm(sum(f.values()))
    assert gauss(T,F(1))==at1(T)==1 and gauss(T1,F(1))==1 and at1(T1)==0            # the Check: only evaluation kills T-1
    sup=lambda f: max(gauss(f,F(1)),gauss(f,F(1,3)))   # supremum norm of the annulus 1/3 <= |T| <= 1
    S={-1:3}                                           # 3/T
    assert sup(T)==sup(S)==1 and sup(mul(T,S))==F(1,3)<sup(T)*sup(S)                # not multiplicative, so no point


def z05_1():
    """The rank-two point at T = 0 is a continuous valuation, the opposite order is not."""
    from itertools import product
    p=3
    def vp(n):
        k=0
        while n%p==0: n//=p; k+=1
        return k
    def mul(f,g):
        h=[0]*(len(f)+len(g)-1)
        for i,a in enumerate(f):
            for j,b in enumerate(g): h[i+j]+=a*b
        return h
    fine=lambda f: min((vp(a),n) for n,a in enumerate(f) if a)     # Gauss valuation first, then the order at T=0
    swap=lambda f: min((n,vp(a)) for n,a in enumerate(f) if a)     # the opposite lexicographic order
    P=[f for f in product((0,1,2,-3,9),repeat=3) if any(f)]
    for f,g in product(P[::3],P[::4]):
        s=[x+y for x,y in zip(f,g)]
        for v in (fine,swap):                                      # both are valuations with values in Z x Z
            a,b=v(f),v(g)
            assert v(mul(f,g))==(a[0]+b[0],a[1]+b[1]) and (not any(s) or v(s)>=min(a,b))
        assert fine(f)[0]==min(vp(a) for a in f if a)              # forgetting the second coordinate gives the Gauss point
    assert fine([p])==(1,0) and fine([0,1])==(0,1)                 # the Check
    assert all(fine([p**3])>fine(f) for f in P)                    # powers of p pass every value: continuous
    assert all(swap([p**n])<swap([0,1]) for n in range(60))        # opposite order: no power of p passes v(T), not continuous


def z06_1():
    """T has no pth root modulo p in the disc, and Frobenius alone does not exclude ℚ_p."""
    from fractions import Fraction as F
    from itertools import product
    def mul(f,g,p):                                                # characteristic p, exponents in Z[1/p]
        h={}
        for i,a in f.items():
            for j,b in g.items(): h[i+j]=(h.get(i+j,0)+a*b)%p
        return {k:c for k,c in h.items() if c}
    def frob(f,p):
        r={F(0):1}
        for _ in range(p): r=mul(r,f,p)
        return r
    T={F(1):1}
    for p in (2,3,5):
        small=lambda n: [{F(k):c for k,c in enumerate(w) if c} for w in product(range(p),repeat=n)]
        images=[frob(f,p) for f in small(3)]
        assert all(k%p==0 for f in images for k in f) and T not in images      # ordinary disc: T is no pth power modulo p
        assert frob({F(1,p):1},p)==T and frob({F(1,p**2):1},p)=={F(1,p):1}      # tower: each root is a pth power
        assert {a**p%p for a in range(p)}==set(range(p))          # Z_p/p: Frobenius is onto, so it does not exclude Q_p
        cut=lambda f: {k:c for k,c in f.items() if k<2}            # Z_p[sqrt p]/p = F_p[t]/(t^2)
        assert T not in [cut(frob(f,p)) for f in small(2)]         # there Frobenius misses the uniformizer


def z15_1():
    """The sharp map is multiplicative, and addition comes back only as a limit."""
    # F_p lies in the tilt. Its elements x have x# in Z_p, the Teichmueller lift, computed here modulo p^N.
    N=6
    for p in (2,3,5,7):
        M=p**N; A=range(p)
        sharp=lambda a: pow(a,p**(N-1),M) if a%p else 0            # depends only on a modulo p
        assert all(pow(sharp(a),p,M)==sharp(a) and sharp(a)%p==a for a in A)
        assert all(sharp(a*b)==sharp(a)*sharp(b)%M for a in A for b in A)                 # multiplicative
        assert sharp(1)==1 and sharp(p*1)==0 and p*sharp(1)%M==p                          # p·1=0 in the tilt, p is not 0 below
        assert any((sharp(a)+sharp(b)-sharp(a+b))%M for a in A for b in A)                # so the map is not additive
        # addition uses limits: (x+y)# = lim (x^(1/p^n)# + y^(1/p^n)#)^(p^n), and x^(1/p)=x in F_p
        assert all(pow(sharp(a)+sharp(b),p**(N-1),M)==sharp(a+b) for a in A for b in A)
        assert any(pow(sharp(a)+sharp(b),p,M)!=sharp(a+b) for a in A for b in A)          # one step is not enough


def z04_1():
    """The degree of the point T²+1 depends on the base field."""
    def roots(p,N): return [x for x in range(p**N) if (x*x+1)%p**N==0]
    assert roots(3,1)==[]                                   # Q_3: a root would be a unit, so T^2+1 is one point of degree two
    assert [len(roots(5,n)) for n in (1,2,3,4)]==[2]*4      # Q_5: two rational points, the degree depends on the field
    assert roots(2,1)==[1] and roots(2,2)==[]               # Q_2: a root modulo p alone gives no rational point
    # Q_3(i): elements a+bi with a, b modulo 3^4
    M=81
    mul=lambda u,v: ((u[0]*v[0]-u[1]*v[1])%M,(u[0]*v[1]+u[1]*v[0])%M)
    i,mi=(0,1),(0,M-1)
    assert mul(i,mi)==(1,0) and (i[0]+mi[0],(i[1]+mi[1])%M)==(0,0)      # (T-i)(T+i)=T^2+1 and |i|=1, both in the closed disc
    diff=(0,2); size=diff[0]**2+diff[1]**2                  # norm of i-(-i)=2i
    assert size%3!=0 and size%2==0                          # the two points stay apart modulo 3, over Q_2(i) they would meet


def z01_1():
    """Equal values glue functions on crossing axes and do not suffice on tangent branches."""
    from fractions import Fraction as F
    D=8
    def rank(rows):
        rows=[list(map(F,r)) for r in rows]; r=0
        for c in range(2*D+2):
            k=next((i for i in range(r,len(rows)) if rows[i][c]),None)
            if k is None: continue
            rows[r],rows[k]=rows[k],rows[r]
            for i in range(r+1,len(rows)):
                q=rows[i][c]/rows[r][c]; rows[i]=[a-q*b for a,b in zip(rows[i],rows[r])]
            r+=1
        return r
    def pair(f,g): return [int(k==f) for k in range(D+1)]+[int(k==g) for k in range(D+1)]   # t^f on branch 1, t^g on branch 2
    none=-1
    node=[pair(i if j==0 else none, j if i==0 else none) for i in range(D+1) for j in range(D+1-i)]        # xy=0
    tac=[pair(i if j==0 else none, i+2*j) for i in range(D+1) for j in range(D+1) if i+2*j<=D]             # y(y-x^2)=0
    assert all(r[0]==r[D+1] for r in node+tac)              # both restrictions have the same value at the origin
    assert rank(node)==2*D+1                                # crossing axes: equal value is the only condition
    assert rank(tac)==2*D and all(r[1]==r[D+2] for r in tac)   # tangent branches: first derivatives must agree as well
    jump=pair(none,1)                                       # 0 on one branch, t on the other, equal values at 0
    assert rank(node+[jump])==rank(node) and rank(tac+[jump])==rank(tac)+1


def z12_1():
    """Rank, degree and slopes of duals, tensor products and extensions on the curve."""
    from fractions import Fraction as Q
    # a bundle is {slope: multiplicity of the stable bundle O(slope)}
    rk=lambda V:sum(m*s.denominator for s,m in V.items())
    deg=lambda V:sum(m*s.numerator for s,m in V.items())
    dual=lambda V:{-s:m for s,m in V.items()}
    def tensor(V,W):
        T={}
        for s,m in V.items():
            for t,n in W.items(): T[s+t]=T.get(s+t,0)+m*n*s.denominator*t.denominator//(s+t).denominator
        return T
    def bundles(r,d,top,low):  # all bundles of rank r and degree d with slopes in [low, top]
        if r==0: return [{}] if d==0 else []
        out=[]
        for s in {Q(a,b) for b in range(1,r+1) for a in range(-3*b,3*b+1)}:
            if low<=s<=top and s.denominator<=r:
                out+=[{**V,s:V.get(s,0)+1} for V in bundles(r-s.denominator,d-s.numerator,s,low)]
        return out
    ext=lambda quo,sub:any(s<0 for s in tensor(dual(quo),sub))  # H^1 of Hom(quo,sub) is nonzero
    O,O1,half,split={Q(0):1},{Q(1):1},{Q(1,2):1},{Q(1):1,Q(0):1}
    assert rk(half)==rk(O)+rk(O1) and deg(half)==deg(O)+deg(O1) and ext(O1,O)  # half extends O(1) by O
    B=bundles(2,1,Q(1),Q(0)); assert len(B)==2 and half in B and split in B    # these are the only candidates
    assert tensor(half,dual(half))=={Q(0):4}!=tensor(split,dual(split))        # wrong: rank and degree decide
    assert not ext(O,O1)                                                       # wrong: O by O(1) has nonsplit extensions
    assert dual(half)=={Q(-1,2):1} and tensor(half,O1)=={Q(3,2):1} and (rk(dual(half)),deg(dual(half)))==(2,-1)  # wrong: the dual keeps slope and degree


def z19_1():
    """Dimension of the strata of the bundle stack for GL_n."""
    from fractions import Fraction as Q
    from itertools import combinations_with_replacement as cwr
    S=sorted({Q(a,b) for b in range(1,4) for a in range(-b,b+1)},reverse=True)
    def end(V,keep):  # degree of the part of End(V) with the chosen slopes s-t, V a list of stable slopes
        return sum((s-t)*s.denominator*t.denominator for s in V for t in V if keep(s-t))
    def pairing(V):   # <2rho, nu_b>, nu_b the dominant vector of slopes repeated by rank
        nu=sorted((s for s in V for _ in range(s.denominator)),reverse=True); n=len(nu)
        return sum((n-1-2*i)*x for i,x in enumerate(nu))
    for k in range(1,5):
        for V in cwr(S,k):
            assert end(V,lambda s:True)==0                      # Bun has dimension -deg End(V) = 0 at V
            dim=-end(V,lambda s:s>0)                            # stratum [*/Aut(V)]
            assert dim==-pairing(V) and Q(dim).denominator==1
            assert (dim==0)==(len(set(V))==1)                   # 0 exactly for semistable V, that is basic b
    assert -end((Q(1),Q(0)),lambda s:s>0)==-1                   # wrong: every stratum has the dimension 0 of the stack


def z16_1():
    """Weak admissibility needs the semilinear Frobenius over the unramified part of L."""
    from fractions import Fraction as Q
    # a+b√2 in L = L0 = Q3(√2) is the pair (a,b), sigma is conjugation
    mul=lambda x,y:(x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    sig=lambda x:(x[0],-x[1])
    def val3(q):
        q,v=Q(q),0
        while q.numerator%3==0: q/=3; v+=1
        while q.denominator%3==0: q*=3; v-=1
        return v
    F=lambda v:(mul((2,0),sig(v[1])),sig(v[0]))     # phi(e1)=e2, phi(e2)=2e1, extended semilinearly
    c,v=(Q(2),Q(1)),((Q(1),Q(0)),(Q(1),Q(-1,2)))
    assert F(v)==(mul(c,v[0]),mul(c,v[1]))          # the line of v is stable over L0
    assert all((x*x-2)%3 for x in range(3))         # T^2-2 has no root: no stable line over Q3
    n=mul(c,sig(c)); assert n[1]==0
    newton_line=Q(val3(n[0]),2); newton,hodge=val3(-2),-1+1  # jumps at -1 and 1, Fil^1 spanned by v
    passes=lambda lines:hodge==newton and all(h<=t for h,t in lines)
    assert not passes([(1,newton_line)])            # tested over L0: not weakly admissible
    assert passes([])                               # wrong version, tested over Q3 only: nothing objects
    # Check of the section: Frobenius diag(1,p), Fil^1 spanned by (x,y), eigenlines of Newton number 0 and 1
    good=lambda x,y:int(y==0)<=0 and int(x==0)<=1
    assert [f for f in [(1,0),(0,1),(1,1),(1,3),(3,1)] if not good(*f)]==[(1,0)]


def z10_1():
    """The ℓ-dimension of BH is 0 while its cohomological dimension depends on ℓ."""
    from itertools import product
    def rank(M,l):
        M,r=[x[:] for x in M],0
        for c in range(len(M[0])):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]; inv=pow(M[r][c],-1,l); M[r]=[x*inv%l for x in M[r]]
            M=[x if i==r or not x[c] else [(a-x[c]*b)%l for a,b in zip(x,M[r])] for i,x in enumerate(M)]; r+=1
        return r
    def betti(l,top):  # Cech complex of the atlas S -> S x BH with overlaps S x H^i, H = Z/2, S a geometric point
        X=[list(product((0,1),repeat=i)) for i in range(top+2)]; r=[0]
        for i in range(top+1):
            M=[]
            for g in X[i+1]:
                faces=[g[1:]]+[g[:k-1]+((g[k-1]+g[k])%2,)+g[k+1:] for k in range(1,i+1)]+[g[:-1]]
                M.append([sum((-1)**k for k,f in enumerate(faces) if f==x)%l for x in X[i]])
            r.append(rank(M,l))
        return [len(X[i])-r[i]-r[i+1] for i in range(top+1)]
    # the atlas is finite étale and S -> S x BH -> S is the identity, so the l-dimension is 0-0=0 for every l
    assert betti(3,4)==[1,0,0,0,0]    # l prime to the order of H
    assert betti(2,4)==[1,1,1,1,1]    # wrong: dimension 0 means no cohomology in positive degrees


def z08_1():
    """A split cover cannot test the sheaf condition, a cover by two parts can."""
    from itertools import product
    # tests are finite sets. P: two values on nonempty tests, one on the empty test. F: functions to {0,1}
    P=lambda S:[0,1] if S else [0]
    resP=lambda a,S,T:a if T else 0
    F=lambda S:[tuple(zip(S,f)) for f in product((0,1),repeat=len(S))]
    resF=lambda a,S,T:tuple(x for x in a if x[0] in T)
    def matching(G,res,cover):
        ov=lambda U,V:tuple(x for x in U if x in V)
        n=range(len(cover))
        return [m for m in product(*map(G,cover)) if all(res(m[i],cover[i],ov(cover[i],cover[j]))==res(m[j],cover[j],ov(cover[i],cover[j])) for i in n for j in n)]
    def glues(G,res,S,cover):  # sections over S correspond bijectively to matching families
        image=[tuple(res(a,S,U) for U in cover) for a in G(S)]
        return sorted(image)==sorted(matching(G,res,cover))
    S=(0,1,2); split,parts=[S,S],[(0,),(1,2)]
    assert all(a==b for a,b in matching(F,resF,split))          # matching pairs are (a,a)
    assert glues(F,resF,S,split) and glues(F,resF,S,parts)      # the sheaf passes both
    assert glues(P,resP,S,split)                                # the split cover does not see that P is no sheaf
    assert not glues(P,resP,S,parts)                            # the cover by two parts does
    assert (len(P(S)),len(matching(P,resP,parts)))==(2,4)


def z11_1():
    """Sp(4,ℤ) is the group of markings only for a unimodular lattice."""
    from itertools import product
    gram=lambda d:[[0,0,1,0],[0,0,0,d],[-1,0,0,0],[0,-d,0,0]]   # basis e1,e2,f1,f2 with <e1,f1>=1, <e2,f2>=d
    pair=lambda J,u,v:sum(u[i]*J[i][j]*v[j] for i in range(4) for j in range(4))
    def preserves(M,J):  # the columns of M are the images of the basis
        c=list(zip(*M)); return all(pair(J,c[i],c[j])==J[i][j] for i in range(4) for j in range(4))
    swap=[[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]]              # e1<->e2, f1<->f2
    assert preserves(swap,gram(1))                              # unimodular lattice: an element of Sp(4,Z)
    assert not preserves(swap,gram(2))                          # wrong without the hypothesis: type (1,2)
    V=[v for v in product((0,1),repeat=4) if any(v)]
    def orbit(v,J):      # orbit modulo 2 under the transvections x -> x+<x,t>t, which preserve the form over Z
        seen,todo={v},[v]
        while todo:
            x=todo.pop()
            for t in V:
                y=tuple((a+pair(J,x,t)*b)%2 for a,b in zip(x,t))
                if y not in seen: seen.add(y); todo.append(y)
        return seen
    radical=lambda d:[v for v in V if all(pair(gram(d),v,w)%2==0 for w in V)]
    assert len(orbit(V[0],gram(1)))==15 and radical(1)==[]      # Sp(4,Z) joins all nonzero vectors modulo 2
    assert len(radical(2))==3                                   # the group of type (1,2) keeps a plane, so no basis identifies them


def dg01_1():
    """Tropical plane curves in the minimum convention balance at every vertex with dual lattice lengths,
    unit weights fail for 1+x+y²."""
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd
    def low(t, w):                          # t = {exponent: valuation of the coefficient}, minimum convention
        v = {u: c+u[0]*w[0]+u[1]*w[1] for u, c in t.items()}
        return [u for u in t if v[u] == min(v.values())]
    def vertices(t):                        # points where three noncollinear exponents tie for the minimum
        for a, b, c in combinations(t, 3):
            p, q, r, s = (b[0]-a[0], b[1]-a[1]), (c[0]-a[0], c[1]-a[1]), t[a]-t[b], t[a]-t[c]
            d = p[0]*q[1]-p[1]*q[0]
            if d and a in low(t, w := (F(r*q[1]-s*p[1], d), F(p[0]*s-q[0]*r, d))): yield w
    def star(t, w):                         # {primitive ray leaving w: lattice length of the dual edge}
        A, out = low(t, w), {}
        for (a, b), (c, d) in combinations(A, 2):
            g = gcd(a-c, b-d)
            for n in ((b-d)//g, (c-a)//g), ((d-b)//g, (a-c)//g):
                h = [n[0]*x+n[1]*y for x, y in A]
                if n[0]*a+n[1]*b == min(h) < max(h): out[n] = max(g, out.get(n, 0))
        return out
    total = lambda r, unit=False: [sum((1 if unit else m)*n[i] for n, m in r.items()) for i in (0, 1)]
    line, conic = {(0, 0): 0, (1, 0): 0, (0, 1): 0}, {(0, 0): 0, (1, 0): 0, (0, 2): 0}       # 1+x+y and 1+x+y²
    square, cubic = {(0, 0): 0, (1, 0): 1, (0, 1): 1, (2, 0): 0, (1, 1): 1, (0, 2): 0}, {(0, 0): 0, (3, 0): 1, (1, 1): 0, (0, 2): 3, (0, 3): 5}
    assert star(line, (0, 0)) == {(1, 0): 1, (0, 1): 1, (-1, -1): 1} and star(square, (0, 0)) == {(1, 0): 2, (0, 1): 2, (-1, -1): 2}  # 2-adic (1+x+y)²
    assert len(set(vertices(cubic))) > 1 and all(total(star(t, w)) == [0, 0] for t in (line, conic, square, cubic) for w in vertices(t))
    assert total(star(conic, (0, 0)), unit=True) == [-1, 0]                                  # with unit weights 1+x+y² does not balance


def dg12_1():
    """The points 1 and 1+a share a weight for |a| < 1, re-embedding keeps the dimension of the image,
    projection can lower it."""
    from fractions import Fraction as F
    from math import gcd
    def val(x, p):                          # minus the logarithm to base p of the p-adic norm, x a nonzero rational
        k = 0
        while x.numerator % p == 0: x /= p; k += 1
        while x.denominator % p == 0: x *= p; k -= 1
        return k
    def directions(W):                      # primitive directions of the nonzero weight vectors
        return {tuple(c//gcd(*w) for c in w) for w in W if any(w)}
    for p in (2, 3, 5):
        for a in (F(p), F(-p), F(p*p, p+1)):                       # nonzero, norm less than one
            assert val(1+a, p) == val(F(1), p) == 0                # the points 1 and 1+a have weight 0
            assert (1+a)-1 != 0 == F(1)-1                          # T-1 vanishes at 1 only
        assert val(F(p-1), p) == 0 and val(1+F(p-1), p) == 1       # norm one is too large: 1+a can change its weight
        X = [F(n)*F(p)**e for n in range(-40, 41) for e in range(-3, 4) if n]
        W = {(val(x, p), val(-1-x, p)) for x in X if x != -1}      # points of the curve 1+x+y = 0
        assert directions(W) == {(1, 0), (0, 1), (-1, -1)}         # one-dimensional in the plane torus
        again = {(a, b, a+b) for a, b in W}                        # the same curve embedded by (x, y, xy)
        assert directions(again) == {(1, 0, 1), (0, 1, 1), (-1, -1, -2)}      # still one-dimensional
        D = {(val(F(1), p), val(y, p)) for y in X}                 # the curve x = 1 has the vertical line as image
        assert directions(D) == {(0, 1), (0, -1)} and {w[0] for w in D} == {0}  # projection to x leaves one point


def dg03_1():
    """Power sets are idempotent semirings with sum as join, singletons of a pair have no inverse, additive
    maps to groups vanish."""
    from itertools import product
    def power(n):                           # subsets of an n-element set as bit masks, with union and intersection
        return range(1 << n), int.__or__, int.__and__, 0, (1 << n)-1
    def semifield(n):
        U, add, mul, zero, one = power(n)
        return zero != one and all(any(mul(a, b) == one for b in U) for a in U if a != zero)
    for n in range(4):
        U, add, mul, zero, one = power(n)
        le = lambda a, b: add(a, b) == b    # the canonical order
        for a, b, c in product(U, repeat=3):
            assert add(a, a) == a == add(a, zero) == mul(a, one) and mul(a, zero) == zero
            assert mul(a, add(b, c)) == add(mul(a, b), mul(a, c))
            assert le(a, add(a, b)) and le(b, add(a, b))           # a+b is an upper bound
            assert le(add(a, b), c) or not (le(a, c) and le(b, c)) # and the least one, so it is the join
            assert le(mul(c, a), mul(c, b)) or not le(a, b)
    assert semifield(1) and not semifield(2) and not semifield(0)  # a singleton of a pair has no inverse
    def additive(M, add, m):                # monoid maps from (M,+,0) to Z/m as tuples of values
        return [f for f in product(range(m), repeat=len(M)) if f[0] == 0 and
                all(f[add(a, b)] == (f[a]+f[b]) % m for a in M for b in M)]
    for m in (2, 3, 4): assert additive(range(4), int.__or__, m) == [(0, 0, 0, 0)]            # idempotent: only zero
    assert additive(range(2), lambda a, b: (a+b) % 2, 2) == [(0, 0), (0, 1)]                  # without a+a = a this fails


def dg06_1():
    """Stalk ranks and chain length of sharp saturated monoids, failure for ℕ×ℤ, and each map from ℕ² to ℕ
    is local on the stalk of exactly one face."""
    from itertools import product, combinations
    def rank(V):                            # rank of a list of vectors in Z²
        return 2 if any(a[0]*b[1] != a[1]*b[0] for a in V for b in V) else int(any(map(any, V)))
    def faces(G, N=4):                      # J is a face if every sum with value in <J> uses generators from J only
        S = [(tuple(sum(m*g[i] for m, g in zip(c, G)) for i in (0, 1)), {j for j, m in enumerate(c) if m})
             for c in product(range(N), repeat=len(G))]
        subsets = [frozenset(J) for k in range(len(G)+1) for J in combinations(range(len(G)), k)]
        return [J for J in subsets if all(s <= J for x, s in S if x in {y for y, t in S if t <= J})]
    def longest(L):                         # number of strict steps in a longest chain of faces
        return max([1+longest([K for K in L if K < J]) for J in L if any(K < J for K in L)], default=0)
    def ranks(G): return [rank(G)-rank([G[j] for j in J]) for J in faces(G)]                  # stalk ranks, small faces first
    plane, cone, unsharp = [(1, 0), (0, 1)], [(2, 0), (1, 1), (0, 2)], [(1, 0), (0, 1), (0, -1)]
    for G in (plane, cone):                 # both sharp, fine and saturated
        assert ranks(G) == [2, 1, 1, 0] and longest(faces(G)) == rank(G) == 2
    assert {frozenset(), frozenset({0, 1})} < set(faces(plane))    # closed point and the empty prime
    assert longest(faces(unsharp)) == 1 != rank(unsharp)           # N x Z: the length is not the rank without sharpness
    # G: a monoid map h to N is local on the stalk at the face h⁻¹(0), and there h(s) = 0 only for units
    def zeros(H): return {frozenset(j for j, v in enumerate(h) if v == 0) for h in H}
    H = list(product(range(5), repeat=3))   # candidate values on the generators
    assert zeros(h[:2] for h in H) == set(faces(plane))            # the zero sets of maps N² -> N are the four faces
    assert zeros(h for h in H if h[0]+h[2] == 2*h[1]) == set(faces(cone))                     # additive: respects xz = y²
    assert zeros(H) - set(faces(cone))      # values that ignore the relation vanish on sets that are no faces
    local = lambda h, F: all((h[j] == 0) == (j in F) for j in range(len(h)))                  # h on the stalk at F: only F goes to 0
    K = faces(plane); assert all(sum(local(h[:2], F) for F in K) == 1 for h in H)             # each map is local on exactly one stalk
    assert local((1, 0), {1}) and not local((1, 0), set())         # (a,b) -> a sends the nonunit (0,1) to 0, so it is not local on N²


def dg07_1():
    """Slices of the cone of xy = t, reversal of direction under duality, and a cone complex that fits in no
    single lattice."""
    from fractions import Fraction as F
    def mul(f, g):                          # product of polynomials in s given by coefficient lists
        h = [0]*(len(f)+len(g)-1)
        for i, a in enumerate(f):
            for j, b in enumerate(g): h[i+j] += a*b
        return h
    order = lambda f: next(i for i, a in enumerate(f) if a)
    for c in range(1, 8):                   # arcs in xy = t over the arc t = (unit)·s^c
        S = [(a, b) for a in range(c+1) for b in range(c+1) if a+b == c]
        assert len(S) == c+1 and S[0] == (0, c) and S[-1] == (c, 0)
        for a, b in S:
            x, y = [0]*a+[1, 5], [0]*b+[2, -3]                     # x = s^a(1+5s), y = s^b(2-3s)
            assert order(mul(x, y)) == a+b == c                    # the dual of 1 -> (1,1) is (a,b) -> a+b
            assert (x[0] == 0 == y[0]) == (a > 0 and b > 0)        # the center is the node on the interior only
        assert sum(a > 0 and b > 0 for a, b in S) == c-1           # the two endpoints lie on one branch each
    mat = lambda A, B: [[sum(p*q for p, q in zip(r, k)) for k in zip(*B)] for r in A]
    dual = lambda A: [list(r) for r in zip(*A)]
    f, g = [[1, 1], [0, 1]], [[1, 0], [1, 1]]                      # two monoid maps N² -> N²
    assert dual(mat(g, f)) == mat(dual(f), dual(g)) != mat(dual(g), dual(f))                  # duality reverses composition
    # three cones 12, 23, 13 glued in a triangle, 12 and 23 with half the sum of their ray generators, 13 without
    v1, v2, v3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    half = lambda a, b: tuple(F(p+q, 2) for p, q in zip(a, b))
    forced = tuple(p+q-r for p, q, r in zip(half(v1, v2), half(v2, v3), v2))
    assert forced == half(v1, v3) and any(q.denominator > 1 for q in forced)                  # so no single lattice fits


def dg15_1():
    """Stabilizers on Artin cones have the rank of the codimension, a nonsaturated monoid gives a
    disconnected one."""
    from itertools import product
    # torus points over F_q act on Spec k[P] by t·x_g = t^g x_g for the generators g of P, with Pgp = Z²
    def stabilizer(q, G, x):
        return [t for t in product(range(1, q), repeat=2)
                if all(pow(t[0], g[0], q)*pow(t[1], g[1], q)*c % q == c for g, c in zip(G, x))]
    plane, cone, umbrella = ((1, 0), (0, 1)), ((1, 0), (1, 1), (1, 2)), ((2, 0), (1, 1), (0, 1))
    codim = {plane: {(0, 0): 2, (1, 0): 1, (0, 1): 1, (1, 1): 0},                             # codimension of the stratum
             cone: {(0, 0, 0): 2, (1, 0, 0): 1, (0, 0, 1): 1, (1, 1, 1): 0}}                  # the quadric cone xz = y²
    for q in (3, 5, 7, 11):
        for G, strata in codim.items():     # sharp, fine and saturated: a split torus of rank codim
            for x, c in strata.items(): assert len(stabilizer(q, G, x)) == (q-1)**c
            X = [x for x in product(range(q), repeat=len(G)) if G is plane or (x[0]*x[2]-x[1]**2) % q == 0]
            assert len(X) == q**2           # atlas of dimension 2, torus of order (q-1)²: stack dimension 0
            assert sum(len(stabilizer(q, G, x)) for x in X) == 4*(q-1)**2                     # Burnside: four orbits
        # b² = a c² is fine and sharp but not saturated: the stabilizer of (1,0,0) is G_m x {1,-1}, no torus
        assert len(stabilizer(q, umbrella, (1, 0, 0))) == 2*(q-1) != q-1
        # 1 -> (1,1): the product of the two sections has weight st, their sum has no weight
        T = [(s, t, x, y) for s, t, x, y in product(range(1, min(q, 6)), repeat=4)]
        assert all((s*x)*(t*y) % q == s*t*(x*y) % q for s, t, x, y in T)
        assert any((s*x+t*y) % q != s*t*(x+y) % q for s, t, x, y in T)


def dg14_1():
    """The nodal family xy = t is log smooth at every point and stays so under t = sⁿ, the cuspidal family
    y² − x³ = t fails at the origin."""
    from itertools import product
    def tangent(branches, mult, x, y, p):
        """dimension over F_p of the relative log tangent space at (x,y): vectors (dx, dy, dlog f, ...) with
        df = f dlog f for every boundary branch f and dlog t = sum of mult * dlog f = 0"""
        n = 0
        for dx, dy, *dl in product(range(p), repeat=2 + len(branches)):
            ok = all((fx(x, y) * dx + fy(x, y) * dy - f(x, y) * l) % p == 0 for (f, fx, fy), l in zip(branches, dl))
            n += ok and sum(m * l for m, l in zip(mult, dl)) % p == 0
        return [p ** d for d in range(5)].index(n)
    X = (lambda x, y: x, lambda x, y: 1, lambda x, y: 0)
    Y = (lambda x, y: y, lambda x, y: 0, lambda x, y: 1)
    XY = (lambda x, y: x * y, lambda x, y: y, lambda x, y: x)
    CUSP = (lambda x, y: y * y - x ** 3, lambda x, y: -3 * x * x, lambda x, y: 2 * y)
    for p in (2, 3, 5):
        P = list(product(range(p), repeat=2))
        assert all(tangent([X, Y], [1, 1], *q, p) == 1 for q in P)       # chart 1 -> (1,1), every characteristic
        assert tangent([XY], [1], 0, 0, p) == 2                          # node with only the pulled back log structure: fails
        assert tangent([CUSP], [1], 0, 0, p) == 2                        # cusp: the same test fails
    assert [q for q in P if tangent([CUSP], [1], *q, 5) != 1] == [(0, 0)]
    for n in (1, 2, 3, 5):                                               # base change xy = s^n, x = (1,0), s = (0,1), y = (-1,n)
        monoid = {(a - b, n * b + c) for a, b, c in product(range(11), range(6), range(26)) if a * b == 0}
        assert all(q in monoid for q in product(range(-5, 6), range(26)) if n * q[0] + q[1] >= 0)   # saturated
        assert (n * 0 ** (n - 1) == 0) == (n > 1)                        # d(xy - s^n) = 0 at the origin: total space singular


def dg16_1():
    """Over the node a fixed base phase cuts one circle out of the phase torus, t = (xy)² gives two and a
    non-saturated monoid breaks the torsor statement."""
    def fibers(m, n, N):
        """phases (u,v) in the Nth roots of unity, written additively, sorted by the base phase m*u + n*v"""
        F = {}
        for u in range(N):
            for v in range(N): F.setdefault((m * u + n * v) % N, set()).add((u, v))
        return F
    circle = lambda q, N: {((q[0] + k) % N, (q[1] - k) % N) for k in range(N)}  # orbit of (k,-k)
    for N in (4, 6, 12):
        F = fibers(1, 1, N)                                       # chart 1 -> (1,1) of xy = t
        assert sum(map(len, F.values())) == N ** 2                # rank two at the node
        assert len(F) == N                                        # every base phase occurs
        assert all(f == circle(q, N) for f in F.values() for q in f)   # the fiber is one circle
        G = fibers(2, 2, N)                                       # chart 1 -> (2,2) of t = (xy)²
        assert not any(f == circle(q, N) for f in G.values() for q in f)
        assert all(len({frozenset(circle(q, N)) for q in f}) == 2 for f in G.values())   # two circles
        rank_one = lambda rel: sum(rel(u, v) % N == 0 for u in range(N) for v in range(N))
        assert rank_one(lambda u, v: u - v) == N                  # characteristic monoid with a = b: torsor under one circle
        assert rank_one(lambda u, v: 2 * u - 2 * v) == 2 * N      # 2a = 2b is not saturated: also rank one, two circles


def dg09_1():
    """Two four-element monoids of idempotents have the same integral extension ℤ³ and spectra of dimension
    2 and 1."""
    from itertools import product, combinations
    M = '01ef'
    def monoid(ef):                                               # e, f idempotent, ef given
        return {(a, b): '0' if '0' in (a, b) else b if a == '1' else a if b in ('1', a) else ef for a, b in product(M, repeat=2)}
    def primes(m):
        good = lambda I: all(m[a, b] in I for a in I for b in M) and all(m[a, b] not in I for a in M for b in M if a not in I and b not in I)
        return [I for r in range(4) for c in combinations('1ef', r) if good(I := {'0', *c}) and '1' not in I]
    def height(P, p): return max([1 + height(P, q) for q in P if q < p], default=0)
    def mul(u, v, m):                                             # ℤ₀[M] on the basis 1, e, f with [0] = 0
        w = [0, 0, 0]
        for (i, a), (j, b) in product(enumerate('1ef'), repeat=2):
            if m[a, b] != '0': w['1ef'.index(m[a, b])] += u[i] * v[j]
        return tuple(w)
    dims = []
    for ef, idem in (('e', [(0, 1, 0), (0, -1, 1), (1, 0, -1)]), ('0', [(0, 1, 0), (0, 0, 1), (1, -1, -1)])):
        m = monoid(ef); P = primes(m)
        assert all(m[m[a, b], c] == m[a, m[b, c]] for a, b, c in product(M, repeat=3))
        assert all(mul(u, v, m) == (u if u is v else (0, 0, 0)) for u in idem for v in idem)      # orthogonal idempotents
        assert tuple(map(sum, zip(*idem))) == (1, 0, 0)           # with sum 1, so the ring is ℤ³
        assert len(P) == 3 and {'0', 'e', 'f'} in P               # the nonunits form the greatest prime
        dims.append(max(height(P, p) for p in P))
    assert dims == [2, 1] and dims[0] != dims[1]                  # the ring does not determine the monoid scheme


def dg10_1():
    """Prime ideals that respect the relations give the usual spectrum of ℤ/12, all monoid primes give too
    many, and x+y ≡ 1 removes (x,y)."""
    def height(P, p): return max([1 + height(P, q) for q in P if q < p], default=0)
    def dim(P): return max(height(P, p) for p in P)
    n = 12; R = range(n)
    ideals = {frozenset({0})}
    for a in R: ideals |= {I | {a * b % n for b in R} for I in ideals}           # unions of principal ideals of (ℤ/12, ·)
    mono = [I for I in ideals if 1 not in I and all(a * b % n not in I for a in R for b in R if a not in I and b not in I)]
    # the ring read as a blueprint has all true relations, so a + c ≡ b with a, b in I must put c in I
    resp = [I for I in mono if all((b - a) % n in I for a in I for b in I)]
    assert sorted(resp, key=len) == [frozenset(range(0, n, 3)), frozenset(range(0, n, 2))] and dim(resp) == 0
    assert len(mono) == 3 and dim(mono) == 1                                     # tempting wrong spectrum
    # x+y ≡ 1: the vanishing sets of solutions of a + b = 1 over 𝔽₃ are the respecting primes {0}, (x), (y)
    pairs = [(a, b) for a in range(3) for b in range(3)]
    solutions = [q for q in pairs if sum(q) % 3 == 1]
    vanish = lambda Q: {frozenset(v for v, c in zip('xy', q) if c == 0) for q in Q}
    assert (len(pairs), len(solutions)) == (9, 3)
    assert vanish(solutions) == {frozenset(), frozenset('x'), frozenset('y')} and dim(vanish(solutions)) == 1
    assert frozenset('xy') in vanish(pairs) and dim(vanish(pairs)) == 2          # the free pointed monoid without the relation


def dg17_1():
    """Power and Chebyshev lifts on ℤ[t] commute, t² and t³+3 are lifts that do not, and only 0 and 1
    satisfy ψ₂(a) = a² for the Chebyshev lift."""
    from itertools import product, zip_longest
    def trim(a):
        a = list(a)
        while a and a[-1] == 0: a.pop()
        return tuple(a)
    def mul(a, b):
        c = [0] * (len(a) + len(b))
        for i, x in enumerate(a):
            for j, y in enumerate(b): c[i + j] += x * y
        return trim(c)
    def add(a, b): return trim(x + y for x, y in zip_longest(a, b, fillvalue=0))
    def sub(a, g): return add(mul(sub(a[1:], g), g), a[:1]) if a else ()         # a(g), coefficients from degree 0
    def power(a, n): return mul(power(a, n - 1), a) if n else (1,)
    S = [trim(c) for c in product(range(-2, 3), repeat=4)]
    def lift(g, p): return all((x - y) % p == 0 for a in S for x, y in zip_longest(sub(a, g), power(a, p), fillvalue=0))
    T2, T3, W3, D2, D3 = (0, 0, 1), (0, 0, 0, 1), (3, 0, 0, 1), (-2, 0, 1), (0, -3, 0, 1)   # t², t³, t³+3, t²−2, t³−3t
    assert lift(T2, 2) and lift(D2, 2) and lift(T3, 3) and lift(W3, 3) and lift(D3, 3)
    assert not lift(T2, 3) and not lift((1, 0, 0, 1), 3)
    assert sub(T2, T3) == sub(T3, T2) and sub(D2, D3) == sub(D3, D2)
    assert sub(T2, W3) != sub(W3, T2)                             # commuting has to be required
    assert {a for a in S if sub(a, T2) == power(a, 2)} == {(), (1,), (0, 1), T2, T3}
    assert {a for a in S if sub(a, D2) == power(a, 2)} == {(), (1,)}             # these lifts come from no pointed monoid


def dg11_1():
    """Eight signed monomial automorphisms of ℤ[x,y], two lift to the pointed monoid, and a lattice
    automorphism has to preserve the fan."""
    from itertools import product
    term = [(s, e) for s in (1, -1) for e in product((0, 1), repeat=2)]          # ±1, ±x, ±y, ±xy
    def comp(f, g):                                               # substitute the images g of x, y into f
        (s1, e1), (s2, e2) = g
        return tuple((s * s1 ** a * s2 ** b, (a * e1[0] + b * e2[0], a * e1[1] + b * e2[1])) for s, (a, b) in f)
    ID = ((1, (1, 0)), (1, (0, 1)))
    maps = list(product(term, repeat=2))
    aut = [f for f in maps if any(comp(f, g) == ID == comp(g, f) for g in maps)]
    lifts = [f for f in aut if all(s == 1 for s, e in f)]         # a pointed monoid map sends x, y to 0 or a monomial
    assert len(lifts) == 2 and len(aut) == 8                      # signs are automorphisms over ℤ that do not lift
    images = [(0, 0)] + [(1, 0), (0, 1)]                          # constant and linear coefficient of 0, 1, t
    lines = [(c, u) for u in (1, -1) for c in range(-3, 4)]       # t -> ut + c, automorphisms of ℤ[t]
    assert [q for q in lines if q in images] == [(0, 1)]          # t -> t+1 and t -> -t do not lift
    # lattice automorphisms of the fans of 𝔸², ℙ², ℙ¹×ℙ¹ in GL₂(ℤ), entries −1, 0, 1
    GL = [g for g in product((-1, 0, 1), repeat=4) if abs(g[0] * g[3] - g[1] * g[2]) == 1]
    act = lambda g, v: (g[0] * v[0] + g[1] * v[1], g[2] * v[0] + g[3] * v[1])
    def keep(fan): return sum({frozenset(act(g, v) for v in s) for s in fan} == fan for g in GL)
    x, y, z, X, Y = (1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1)
    fan = lambda *s: {frozenset(c) for c in s}
    assert (keep(fan((x, y))), keep(fan((x, y), (y, z), (z, x))), keep(fan((x, y), (y, X), (X, Y), (Y, x)))) == (2, 6, 8)
    assert len(GL) > 8                                            # a monomial change of the torus need not extend


def st01_1():
    """Natural isomorphisms between objects of a groupoid are all arrows, loops included."""
    # ST01: functors from the terminal groupoid and their natural isomorphisms, by brute force
    from itertools import permutations
    from fractions import Fraction as F
    def action(G,mul,M,act):                      # arrow (g,x) from x to act(g,x)
        A=[(g,x) for g in G for x in M]; src=lambda a:a[1]; tgt=lambda a:act(*a)
        return list(M),A,src,tgt,lambda b,a:(mul(b[0],a[0]),a[1])
    S3=list(permutations(range(3))); m3=lambda a,b:tuple(a[i] for i in b)
    add=lambda a,b:(a+b)%2
    groupoids={'pair':action([0,1],add,[0,1],lambda g,x:(g+x)%2),
               'BC2':action([0,1],add,['*'],lambda g,x:x),
               'S3 on points':action(S3,m3,range(3),lambda g,x:g[x])}
    arrows,others={},{}
    for name,(Ob,A,s,t,comp) in groupoids.items():
        functors=[e for e in A if s(e)==t(e) and comp(e,e)==e]           # image of the identity arrow
        assert len(functors)==len(Ob)                                     # one functor for each object
        nat=[(e,f,n) for e in functors for f in functors for n in A
             if s(n)==s(e) and t(n)==s(f) and comp(n,e)==comp(f,n)]
        arrows[name]=len(nat); others[name]=sum(e!=f for e,f,_ in nat)
        assert len(nat)==len(A)                                           # every arrow, loops included
        iso=lambda x:sum(s(a)==t(a)==x for a in A)
        assert sum(F(1,sum(s(a)==x for a in A)) for x in Ob)==F(1,iso(Ob[0]))   # one component each
    assert arrows=={'pair':4,'BC2':2,'S3 on points':18}
    assert others=={'pair':2,'BC2':0,'S3 on points':12} and others!=arrows        # "to other objects" loses the loops


def st03_1():
    """Four transitive actions with one orbit are separated by their stabilizers."""
    # ST03: four transitive S3-spaces have the same orbit set, the action groupoid tells them apart
    from itertools import permutations
    from fractions import Fraction as F
    G=list(permutations(range(3))); mul=lambda a,b:tuple(a[i] for i in b)
    sign=lambda g:sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))%2
    def stab(x,act): return [g for g in G if act(g,x)==x]
    def orbits(M,act): return {frozenset(act(g,x) for g in G) for x in M}
    def mass(M,act): return sum(F(1,len(stab(min(o),act))) for o in orbits(M,act))
    models=[([0],lambda g,x:x),([0,1],lambda g,x:x^sign(g)),([0,1,2],lambda g,x:g[x]),(G,mul)]
    for M,act in models:
        assert len(orbits(M,act))==1 and mass(M,act)==F(len(M),len(G))
        for x in M:
            for g in G:                                                   # stabilizers along an orbit are conjugate
                y=act(g,x); assert {mul(g,h) for h in stab(x,act)}=={mul(k,g) for k in stab(y,act)}
    assert [mass(*m) for m in models]==[F(1,6),F(1,3),F(1,2),F(1)]
    assert len({len(orbits(*m)) for m in models})==1                     # the quotient set is one point four times
    assert [mass(*m)==len(orbits(*m)) for m in models]==[False,False,False,True]   # counting orbits needs a free action
    M,act=models[2]; assert stab(0,act)!=stab(1,act)                     # conjugate, in general not equal


def st08_1():
    """Stabilizers, weighted point count and bad orbifolds for ℙ(a,b)."""
    # ST08: stabilizers of P(a,b) and its two point counts over F_13, which contains all roots of unity needed
    from fractions import Fraction as F
    from math import gcd
    q=13; units=range(1,q)
    def census(a,b):
        pts=[(x,y) for x in range(q) for y in range(q) if (x,y)!=(0,0)]
        act=lambda t,p:(pow(t,a,q)*p[0]%q,pow(t,b,q)*p[1]%q)
        stab={p:sum(act(t,p)==p for t in units) for p in pts}
        orb={frozenset(act(t,p) for t in units) for p in pts}
        return stab,orb,sum(F(1,stab[min(o)]) for o in orb)
    naive={}
    for a,b in ((1,1),(2,3),(4,6),(2,2)):
        stab,orb,mass=census(a,b); naive[a,b]=len(orb)
        assert {stab[p] for p in stab if p[1]==0}=={a} and {stab[p] for p in stab if p[0]==0}=={b}
        assert {stab[p] for p in stab if p[0]*p[1]}=={gcd(a,b)}          # ineffective when gcd > 1
        assert mass==q+1                                                 # weighted count: the coarse line, for all weights
    assert naive=={(1,1):14,(2,3):17,(4,6):34,(2,2):28}
    assert [w for w in naive if naive[w]==q+1]==[(1,1)]                  # counting classes without 1/|Aut| fails
    # orbifold Euler number 1/a+1/b: a covering of degree d by a sphere needs d*(1/a+1/b)=2 with a and b dividing d
    cover=lambda a,b:[d for d in range(1,2*a*b+1) if d*(F(1,a)+F(1,b))==2 and d%a==d%b==0]
    assert all(bool(cover(a,b))==(a==b==1) for a in range(1,9) for b in range(1,9) if gcd(a,b)==1)   # teardrops and spindles
    assert cover(3,3)==[3]                                               # equal cone orders: the sphere modulo C_3


def st14_1():
    """Local and global roots of 𝒪(m) on a triangulated sphere."""
    # ST14: rth roots of O(m) on the nerve of a tetrahedron, a triangulated projective line
    from itertools import product
    E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; T=[(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
    def roots(m,r,faces):
        n={t:m if t==T[0] else 0 for t in T}; out=0      # integral 2-cocycle of degree m
        for v in product(range(r),repeat=6):
            s=dict(zip(E,v))
            out+=all((s[i,j]+s[j,k]-s[i,k]-n[i,j,k])%r==0 for i,j,k in faces)
        return out
    for r in (2,3):
        for m in range(-3,5):
            assert all(roots(m,r,[t for t in T if v in t])>0 for v in range(4))   # a root over each vertex star
            assert (roots(m,r,T)>0)==(m%r==0)                                     # a global object only for r | m
            # one global root up to isomorphism, with automorphism group mu_r: cocycles / cochains = 1/r
            assert m%r or roots(m,r,T)*r==r**4
    assert roots(1,2,T)==0                               # O(1) has local and no global square roots


def st11_1():
    """Smooth invariants determine the order of the rotation, the power map alone does not."""
    # ST11: invariants of the rotation of order n on the normal plane, monomials z^i zbar^j with i = j mod n
    from itertools import product
    def inv(n,D): return {(i,j) for i,j in product(range(D),repeat=2) if (i-j)%n==0}
    def generators(n):
        S=inv(n,2*n+2)-{(0,0)}
        return sorted(m for m in S if not any((m[0]-a,m[1]-b) in S for a,b in S))
    def jacobian(n):          # monomials left after dividing by the derivatives a, b, u^(n-1) of the relation ab=u^n
        S=inv(n,3*n); I=((n,0),(0,n),(n-1,n-1))
        return len([m for m in S if not any((m[0]-a,m[1]-b) in S for a,b in I)])
    def series(n,D):          # dimensions of C[u,a,b]/(ab-u^n) by degree, deg u = 2, deg a = deg b = n
        c=[1]+[0]*D
        for e in (2,n,n):
            for d in range(e,D+1): c[d]+=c[d-e]
        return [c[d]-(c[d-2*n] if d>=2*n else 0) for d in range(D+1)]
    for n in range(2,9):
        assert generators(n)==[(0,n),(1,1),(n,0)]
        assert series(n,40)==[sum((2*i-d)%n==0 for i in range(d+1)) for d in range(41)]   # one relation suffices
        assert jacobian(n)==n-1                                # the smooth functions determine n
    assert generators(1)==[(0,1),(1,0)]                        # n=1: a plane, no singularity
    # the coordinate z^n of the homeomorphism alone gives one ring for every n and misses |z|^2
    assert all((1,1) not in {(n*k,n*l) for k in range(3) for l in range(3)} for n in range(2,9))


def st12_1():
    """S³ needs coprime weights, and multiplicities do not classify Seifert fibrations."""
    # ST12: Seifert invariants (a,b1),(b,b2) over the sphere, generators q1,q2 and fiber h
    from fractions import Fraction as F
    from math import gcd
    def det(M):
        (a,b,c),(d,e,f),(g,h,i)=M; return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    def h1(p,r):                              # order of the first homology, 0 means infinite
        return abs(det([[p[0],0,p[1]],[0,r[0],r[1]],[1,1,0]]))
    euler=lambda p,r:-F(p[1],p[0])-F(r[1],r[0])
    def spheres(a,b):
        R=range(-a*b-1,a*b+2)
        return [((a,x),(b,y)) for x in R for y in R if gcd(a,x)==gcd(b,y)==1 and h1((a,x),(b,y))==1]
    for a in range(1,7):
        for b in range(1,7):
            S=spheres(a,b)
            assert bool(S)==(gcd(a,b)==1)                      # the three-sphere needs coprime weights
            assert {abs(euler(*s)) for s in S}<={F(1,a*b)}
    p,r=(2,1),(3,-1)
    assert h1(p,r)==1 and euler(p,r)==F(-1,6)
    q,s=(2,1+2),(3,-1-3)                                      # another normalization of the same fibration
    assert h1(q,s)==1 and euler(q,s)==euler(p,r)
    assert h1((2,1),(3,1))==5 and euler((2,1),(3,1))==F(-5,6) # same multiplicities, a lens space
    assert h1((1,1),(1,0))==1 and h1((1,0),(1,0))==0          # Hopf fibration and S^2 x S^1


def st23_1():
    """Lines on three charts glue exactly when their units satisfy the cocycle equation, a defect collapses
    the fiber."""
    from itertools import product
    q=5; units=range(1,q); pairs=((0,1),(1,2),(0,2))
    def fiber(p,g):    # number of classes of (chart,vector) over a point p that lies in the charts of p
        top={(i,v):(i,v) for i in p for v in range(q)}
        def find(a):
            while top[a]!=a: a=top[a]
            return a
        for (i,j),u in g.items():
            if i in p and j in p:
                for v in range(q): top[find((i,u*v%q))]=find((j,v))   # v in frame j is u*v in frame i
        return len({find(a) for a in top})
    circle=[(0,),(1,),(2,),(0,1),(1,2),(0,2)]; disc=circle+[(0,1,2)]  # points named by the charts around them
    glues=lambda X,g: all(fiber(p,g)==q for p in X)                   # effective: every fiber is a line again
    data=[dict(zip(pairs,t)) for t in product(units,repeat=3)]
    cocycle=lambda g: g[0,1]*g[1,2]%q==g[0,2]
    assert all(glues(disc,g)==cocycle(g) for g in data)               # with a triple overlap: the cocycle equation
    assert sum(not glues(disc,g) for g in data)==48                   # wrong: "any units on double overlaps glue"
    assert any(glues(disc,g)!=(g[0,1]*g[1,2]*g[0,2]%q==1) for g in data)      # wrong direction of the third unit
    assert fiber((0,1,2),{(0,1):1,(1,2):1,(0,2):2})==2                # a defect merges all nonzero vectors
    assert all(glues(circle,g) for g in data)                         # without a triple overlap nothing is asked
    def classes(D):    # up to changing the three local frames by units
        return len({min(tuple(c[i]*g[i,j]*pow(c[j],-1,q)%q for i,j in pairs) for c in product(units,repeat=3)) for g in D})
    assert classes([g for g in data if cocycle(g)])==1 and classes(data)==4   # 4 lines on the circle, all locally trivial
    for g in data:     # automorphisms of a glued line are the global units
        assert sum(all(c[i]*g[i,j]%q==g[i,j]*c[j]%q for i,j in pairs) for c in product(units,repeat=3))==q-1


def st07_1():
    """Points of [𝔸¹/C₂] over 𝔽_q: q+1 classes with weighted count q, stabilizer C₂ only over zero, and the
    rule f(pg) = g⁻¹f(p)."""
    from fractions import Fraction as F
    from itertools import permutations, product
    for q in (3,5,7,11,13):                    # F_q-points of [A^1/C2] as pairs (torsor, equivariant map)
        n=next(d for d in range(2,q) if pow(d,(q-1)//2,q)==q-1)
        mul=lambda a,b: ((a[0]*b[0]+n*a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)   # F_q^2 = F_q[r], r*r=n
        neg=lambda a: (-a[0]%q,-a[1]%q)
        def frob(a):
            r=(1,0)
            for _ in range(q): r=mul(r,a)
            return r
        field=list(product(range(q),repeat=2))
        # torsor {p,-p} with Frobenius fixing (c=1) or exchanging (c=-1) the points, x=f(p), f(-p)=-f(p)
        objects=[(c,x) for c in (1,-1) for x in field if frob(x)==(x if c==1 else neg(x))]
        classes={(c,frozenset((x,neg(x)))) for c,x in objects}
        aut=lambda k: 3-len(k[1])              # the sign fixes f only for f=0
        coarse=[mul(min(s),min(s)) for c,s in classes]
        assert len(classes)==q+1 and set(coarse)=={(x,0) for x in range(q)}   # every rational value of x^2 occurs
        assert {mul(min(k[1]),min(k[1])) for k in classes if aut(k)==2}=={(0,0)} and coarse.count((0,0))==2
        assert sum(F(1,aut(k)) for k in classes)==q                           # size q^(1-0), the dimension is one
        naive=[k for k in classes if k[0]==1]                                 # wrong: orbits of rational points only
        assert len(naive)==(q+1)//2 and sum(F(1,aut(k)) for k in naive)==F(q,2)
    S=list(permutations(range(3))); m=lambda a,b: tuple(a[i] for i in b); inv=lambda a: tuple(map(a.index,range(3)))
    maps=lambda rule: sum(all(f[S.index(m(p,g))]==rule(g)[f[S.index(p)]] for p in S for g in S) for f in product(range(3),repeat=6))
    assert maps(inv)==3 and maps(lambda g: g)==0      # f(pg)=g^-1 f(p) has one map per point, f(pg)=g f(p) has none


def st06_1():
    """μ_n is unramified exactly when p does not divide n, the constant group of order p always."""
    from itertools import product
    def mul(a,b,p): return (a[0]*b[0]%p,(a[0]*b[1]+a[1]*b[0])%p)      # a0+a1*e over F_p with e*e=0
    def power(a,n,p):
        r=(1,0)
        for _ in range(n): r=mul(r,a,p)
        return r
    def mu(n,p):       # points of mu_n over the dual numbers, and those that reduce to the identity
        P=[z for z in product(range(p),repeat=2) if power(z,n,p)==(1,0)]
        return P,[z for z in P if z[0]==1]
    def constant(n,p): # points of the constant group Z/n: n orthogonal idempotents with sum one
        I=[z for z in product(range(p),repeat=2) if mul(z,z,p)==z]
        P=[e for e in product(I,repeat=n) if sum(z[0] for z in e)==1 and all(mul(x,y,p)==(0,0) for i,x in enumerate(e) for y in e[:i])]
        return P,[e for e in P if e[0]==(1,0)]
    for p in (2,3,5,7):
        for n in range(1,9):
            assert (len(mu(n,p)[1])==1)==(n%p!=0)                     # unramified at the identity iff p does not divide n
            P,near=constant(n,p); assert len(P)==n and len(near)==1   # the constant group is unramified for every n
        f=[1]
        for _ in range(p): f=[(a-b)%p for a,b in zip([0]+f,f+[0])]    # multiply by x-1
        assert f==[p-1]+[0]*(p-1)+[1]                                 # x^p-1=(x-1)^p: length p with one point
        # wrong: "order p decides". Z/p and mu_p both have length p, only mu_p has tangent vectors at the identity
        assert (len(constant(p,p)[1]),len(mu(p,p)[1]))==(1,p)


def st15_1():
    """Constant functions fail to glue on two intervals, the constant functor fails only over the empty set."""
    from itertools import combinations, product
    opens=[frozenset(s) for s in ('','a','b','ab')]     # unions of two disjoint intervals a and b
    def covers(U):     # covering sieves: families of opens in U closed under smaller opens, with union U
        low=[V for V in opens if V<=U]
        for r in range(len(low)+1):
            for S in combinations(low,r):
                if frozenset().union(*S)==U and all(W in S for V in S for W in low if W<=V): yield S
    def defects(F,res):
        out=set()
        for U in opens:
            for S in covers(U):
                match=[m for m in product(*map(F,S)) if all(res(s,W)==m[S.index(W)] for V,s in zip(S,m) for W in S if W<=V)]
                if sorted(tuple(res(s,V) for V in S) for s in F(U))!=sorted(match): out.add((''.join(sorted(U)),len(F(U)),len(match)))
        return out
    cut=lambda s,W: tuple(t for t in s if t[0] in W)    # a function is a tuple of (interval, value)
    constant=lambda U: list({tuple((x,v) for x in sorted(U)) for v in (0,1)})
    local=lambda U: [tuple(zip(sorted(U),v)) for v in product((0,1),repeat=len(U))]
    assert defects(constant,cut)=={('ab',2,4)}          # four matching families on the two intervals, two of them glue
    assert defects(local,cut)==set() and len(local(opens[3]))==4 and set(constant(opens[3]))<set(local(opens[3]))
    # wrong: the functor with two values on every open set, the empty one included, fails on the two intervals
    assert defects(lambda U: [0,1],lambda s,W: s)=={('',2,1)}         # it fails only at the empty cover of the empty set


def st22_1():
    """Every bundle on ℙ¹ gives dimension −n², and the weighted count of rank-two bundles over 𝔽_q has size
    q⁻⁴."""
    from fractions import Fraction as F
    from itertools import combinations_with_replacement as types
    N=40               # Cech cover of P^1: x^i with i>=0 on one chart, i<=m on the other, all i on the overlap
    def h(m):
        zero=[i for i in range(-N,N) if 0<=i<=m]; one=[i for i in range(-N,N) if not i>=0 and not i<=m]
        return len(zero),len(one)
    def end(a):        # h^0 and h^1 of End E for E = sum of O(a_i)
        H=[h(x-y) for x in a for y in a]; return sum(u for u,_ in H),sum(v for _,v in H)
    g=0
    for n in (1,2,3,4):
        H={a:end(a) for a in types(range(-3,4),n)}
        assert {h1-h0 for h0,h1 in H.values()}=={n*n*(g-1)}           # dimension n^2(g-1) at every bundle
        assert (len({h0 for h0,_ in H.values()})>1)==(n>1)            # wrong: "minus the automorphisms alone", it jumps
    # Count bundles of rank 2 and degree 0 over F_q, each with weight 1/#Aut E
    for q in (2,3,4,5,10007):
        gl2=(q*q-1)*(q*q-q)
        weight=lambda a: F(1,(q-1)**2*q**(end((a,-a))[0]-2)) if a else F(1,gl2)      # E = O(a)+O(-a)
        mass=sum(map(weight,range(10)))+weight(9)/(q*q-1)             # the rest is a geometric series of ratio q^-2
        assert mass==F(1,(q-1)**2*(q*q-1))!=F(1,gl2)                  # q^-3 zeta(2)/(q-1). Wrong: only semistable E
    assert abs(mass*q**4-1)<F(3,q)                                    # size q^-4 for large q: dimension -4


def st20_1():
    """Subsheaves on Sierpiński space are the maps to the sheaf of opens, two truth values are too few."""
    from itertools import product, chain, combinations
    sub=lambda S: [frozenset(c) for c in chain.from_iterable(combinations(S,r) for r in range(len(S)+1))]
    E,U,X=frozenset(),frozenset('u'),frozenset('ux')    # opens of Sierpinski space. A sheaf is a map r: F(X) -> F(U)
    def subsheaves(nA,nB,r): return [(A,B) for A in sub(range(nA)) for B in sub(range(nB)) if all(r[a] in B for a in A)]
    def arrows(nA,nB,r,topX,topU,res): # natural maps (f,g) from F to a sheaf W with W(X)=topX, W(U)=topU
        return {(f,g) for f in product(topX,repeat=nA) for g in product(topU,repeat=nB) if all(g[r[a]]==res(f[a]) for a in range(nA))}
    def classify(nA,nB,r,A,B):         # the largest open on which the section lies in the subsheaf
        return tuple(X if a in A else U if r[a] in B else E for a in range(nA)),tuple(U if b in B else E for b in range(nB))
    omega=((E,U,X),(E,U),lambda V: V&U)
    for nA,nB in product(range(4),repeat=2):
        for r in product(range(nB),repeat=nA):
            S=subsheaves(nA,nB,r); C=[classify(nA,nB,r,*s) for s in S]
            assert len(set(C))==len(S) and set(C)==arrows(nA,nB,r,*omega)     # Sub(F) = Hom(F,Omega)
            two=arrows(nA,nB,r,(0,1),(0,1),lambda v: v)                       # wrong: truth values {0,1} on every open
            assert (len(two)==len(S))==(nA==0)
    # pullback of a subsheaf is precomposition: test on all maps (h,k) from 1 -> 1 into F = (2 -> 1)
    r=(0,0)
    for A,B in subsheaves(2,1,r):
        for h in range(2):
            f,g=classify(2,1,r,A,B); pulled=(frozenset([0]) if h in A else E,frozenset([0]) if 0 in B else E)
            assert classify(1,1,(0,),*pulled)==((f[h],),g)
    assert U|max((V for V in (E,U,X) if not V&U),key=len)!=X                  # U or not U is not the whole space


def dc01_1():
    """The length of the ordinary ring overcounts an intersection, the Euler characteristic of Tor does not."""
    from fractions import Fraction as Q; from itertools import product
    def rank(M):
        M=[list(map(Q,r)) for r in M]; r=0
        for c in range(len(M[0]) if M else 0):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            for i in range(r+1,len(M)): q=M[i][c]/M[r][c]; M[i]=[a-q*b for a,b in zip(M[i],M[r])]
            r+=1
        return r
    # R = k[a,b,c,d]/(ac,ad,bc,bd): two planes meeting in a point. Monomials (side,i,j), Koszul complex of a-c, b-d
    B=lambda n: [] if n<0 else [('1',0,0)] if n==0 else [(s,i,n-i) for s in ('ab','cd') for i in range(n+1)]
    def times(v,m):
        side='ab' if v in 'ab' else 'cd'
        return (side,m[1]+(v in 'ac'),m[2]+(v in 'bd')) if m[0] in ('1',side) else None
    def mat(p,q,n): return [[(times(p,m)==t)-(times(q,m)==t) for t in B(n+1)] for m in B(n)]   # multiplication by p-q
    tor=[0,0,0]
    for n in range(6):
        d2=[[-e for e in y]+x for x,y in zip(mat('a','c',n-2),mat('b','d',n-2))]; d1=mat('a','c',n-1)+mat('b','d',n-1)
        r2,r1=rank(d2),rank(d1); h=(len(B(n))-r1,2*len(B(n-1))-r1-r2,len(B(n-2))-r2); tor=[s+t for s,t in zip(tor,h)]
    moved=[v for v in product(range(7),repeat=4) if not any(v[i]*v[j]%7 for i in (0,1) for j in (2,3)) and (v[0]-v[2]-1)%7==(v[1]-v[3]-1)%7==0]
    assert tor==[3,1,0] and tor[0]-tor[1]+tor[2]==len(moved)==2   # Euler characteristic = number of points of the translate a-c=1, b-d=1
    assert tor[0]!=len(moved)                       # "the length of the ordinary ring is the intersection number" fails
    line=lambda m,n: (lambda r: (n-r,n-r))(rank([[int(j==i+m) for j in range(n)] for i in range(n)]))   # t^m on k[t]/(t^n)
    assert line(1,1)==(1,1)!=(1,0)                  # origin of the line met with itself: Tor1=k, number 0, "a reduced point counts 1" fails


def dc02_1():
    """Counting bundles over dual numbers shows the rank −n² of the tangent complex of BGL_n."""
    from fractions import Fraction as Q
    from itertools import product
    def gl(n,q,dual):                               # order of GL_n over F_q, or over F_q[e]/e^2 with elements (a,b)=a+be
        R=list(product(range(q),range(q) if dual else (0,)))
        mul=lambda x,y: (x[0]*y[0]%q,(x[0]*y[1]+x[1]*y[0])%q)
        sub=lambda x,y: ((x[0]-y[0])%q,(x[1]-y[1])%q)
        unit=lambda x: any(mul(x,y)==(1,0) for y in R)
        U={x for x in R if unit(x)}
        return len(U) if n==1 else sum(sub(mul(a,d),mul(b,c)) in U for a,b,c,d in product(R,repeat=4))
    # both rings are local, so there is one bundle of rank n and BGL_n has mass 1/|GL_n|
    for n,q in ((1,2),(1,3),(1,5),(2,2),(2,3)):
        growth=Q(1,gl(n,q,True))/Q(1,gl(n,q,False)) # points over dual numbers / points over the field = q^(h0-h(-1)) of T
        assert growth==Q(1,q**(n*n))                # T = gl_n[1]: rank -n^2, all of it in degree -1
        assert growth!=q**(n*n)                     # gl_n placed in degree 0 (rank +n^2) fails
        assert growth!=1                            # counting isomorphism classes (one over each ring, rank 0) fails


def dc05_1():
    """An odd shift forces virtual dimension zero, and the shift drops by dim M on maps from M to BG."""
    from itertools import product
    W=range(-9,10)
    rk=lambda t: sum(d if i%2==0 else -d for i,d in t.items())                # virtual dimension of T with dims t[i] in degree i
    fits=lambda t,n: all(t.get(i,0)==t.get(-i-n,0) for i in W)                # dims of T equal dims of L[n], needed for T = L[n]
    ranks={n:set() for n in range(-3,4)}
    for d in product(range(3),repeat=5):
        t=dict(zip(range(-2,3),d))
        for n in ranks:
            if fits(t,n): ranks[n].add(rk(t))
    assert all(ranks[n]=={0} for n in (-3,-1,1,3))                            # an odd shift forces virtual dimension 0
    assert all(ranks[n]-{0} for n in (-2,0,2))                                # so "the shift is independent of it" fails
    shifts=lambda t: [n for n in range(-6,7) if fits(t,n)]
    for r in (1,2,3): assert shifts({-1:r*r})==[2] and rk({-1:r*r})==-r*r     # BGL_r: gl_r[1], shift 2, rank -r^2
    # Map(M,BG) at the trivial G-bundle: T = C*(M;g)[1], so t[i] = dim g * b[i+1]
    for g in (1,3,4):
        for b in ((1,1),(1,0,1),(1,4,1),(1,3,3,1),(1,0,22,0,1)):              # circle, sphere, genus 2, 3-torus, K3
            dim=len(b)-1; t={i-1:g*x for i,x in enumerate(b)}
            assert 2-dim in shifts(t)                                         # shift 2 on BG drops by dim M
            assert 2 not in shifts(t) and 2+dim not in shifts(t)              # "stays 2" and "rises by dim M" fail
    # gl_2: trace form against Killing form tr(ad x ad y) = 4tr(xy)-2tr(x)tr(y), basis E11,E12,E21,E22
    E=[(0,0),(0,1),(1,0),(1,1)]; tr2=lambda x,y: int(x==y[::-1]); tr=lambda x: int(x[0]==x[1])
    K=[[4*tr2(x,y)-2*tr(x)*tr(y) for y in E] for x in E]
    assert [[tr2(x,y) for y in E].index(1) for x in E]==[0,2,1,3]             # E_ij pairs with E_ji, a perfect pairing
    assert [a+b for a,b in zip(K[0],K[3])]==[0]*4                             # invariant, but it kills the identity matrix


def dc16_1():
    """A derived critical locus has virtual dimension zero whatever the dimension of the critical set."""
    from fractions import Fraction as Q
    from itertools import product
    def rank(M):
        M=[list(map(Q,r)) for r in M]; r=0
        for c in range(len(M[0])):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            for i in range(r+1,len(M)): q=M[i][c]/M[r][c]; M[i]=[a-q*b for a,b in zip(M[i],M[r])]
            r+=1
        return r
    neg=lambda r: [-x for x in r]
    # f = quadratic form with Hessian h on affine n-space, tangent complexes at the origin
    for h in ([[1]],[[0]],[[1,0],[0,1]],[[1,0],[0,0]],[[0,1],[1,0]],[[0,0],[0,0]]):
        n=len(h); I=[[int(i==j) for j in range(n)] for i in range(n)]; O=[0]*n; s=rank(h)
        # M x_{T*M} M: (v,w) -> (v-w, 0-hw) in T+T*, first copy the zero section, second the graph of df
        r=rank([I[i]+O for i in range(n)]+[neg(I[i])+neg(h[i]) for i in range(n)]); H0,H1=2*n-r,2*n-r
        assert (H0,H1)==(n-s,n-s)                   # kernel and cokernel of the Hessian T -> T*
        crit=sum(not any(sum(a*b for a,b in zip(row,v))%5 for row in h) for v in product(range(5),repeat=n))
        assert crit==5**H0                          # points of the critical set over F_5: it has dimension H0
        assert (crit==5**(H0-H1))==(s==n)           # "its dimension is the virtual dimension H0-H1=0" fails for s<n
        e=rank([O+neg(h[i]) for i in range(n)])     # homotopies in T*M that do not lie over M: v -> (0,-hv)
        assert (n-e,2*n-e)==(H0,H1+n)               # n further obstructions, rank -n: the homotopy has to lie over M
        assert (s==0)==(not any(map(any,h)))        # for f=0 the Hessian pairs nothing, while T with T* stays perfect


def dc03_1():
    """Sections of a connective structure sheaf need not be connective on the plane without its origin."""
    N=4; R=range(-N,N+1); W=[(i,j) for i in R for j in R]
    def pi(a,b,ab):                                 # (pi_0, pi_-1) of k^a + k^b -> k^ab, the Cech complex O(S)+O(T) -> O(ST)
        r=int(a+b>0 and ab>0); return a+b-r,ab-r
    sec=lambda S,m: int((m[0]>=0 or 'x' in S) and (m[1]>=0 or 'y' in S))      # x^i y^j on the chart where S is inverted
    total=lambda L: tuple(map(sum,zip(*L)))
    sections=lambda S,T: total(pi(sec(S,m),sec(T,m),sec(S+T,m)) for m in W)   # spectrum of sections over the union of two charts
    plane=sum(i>=0 and j>=0 for i,j in W)
    assert sections('','x')==(plane,0)              # affine plane = itself with D(x): connective
    assert sections('x','xy')[1]==0==sections('y','xy')[1]    # affine charts D(x), D(y): connective
    U=sections('x','y')                             # plane minus origin, covered by D(x) and D(y)
    assert U==(plane,N*N)                           # pi_-1 = H^1(U,O) has basis x^i y^j with i,j<0
    assert U[1]!=0                                  # "sections of a connective structure sheaf are connective" fails
    # the homotopy SHEAF in degree -1 vanishes, because it vanishes on D(x) and D(y), and these cover U
    P1=total(pi(int(k>=0),int(k<=0),1) for k in R)  # projective line, charts k[t] and k[1/t], degree k
    assert P1==(1,0)                                # connective although not affine, so the converse of the affine case fails


def dc12_1():
    """Killing a nilpotent gives an arc-cover and the arc-topology is not subcanonical."""
    from itertools import product
    def spectrum(A,add,mul,one,zero):               # multiplicative seminorms of a finite ring; |x| repeats among powers, so |x| is 0 or 1
        out=[]
        for v in product((0,1),repeat=len(A)):
            s=dict(zip(A,v))
            if s[zero]==0 and s[one]==1 and all(s[mul(x,y)]==s[x]*s[y] and s[add(x,y)]<=s[x]+s[y] for x in A for y in A): out.append(s)
        return out
    for p in (2,3):
        F=range(p); A=list(product(F,F))
        add=lambda x,y: ((x[0]+y[0])%p,(x[1]+y[1])%p)
        dual=lambda x,y: (x[0]*y[0]%p,(x[0]*y[1]+x[1]*y[0])%p)                # F_p[e]/e^2, x = x0 + x1 e
        norm=lambda x: (x[0]!=0)+(x[1]!=0)                                    # sum norm for the trivial absolute value
        assert all(norm(dual(x,y))<=norm(x)*norm(y) for x in A for y in A)    # a Banach ring
        M=spectrum(A,add,dual,(1,0),(0,0))
        assert len(M)==1 and all(M[0][x]==int(x[0]!=0) for x in A)            # one point, it kills e
        cover={tuple(int(x[0]!=0) for x in A)}                                # image of the point of F_p = A/(e)
        assert cover=={tuple(s[x] for x in A) for s in M}                     # so A -> A/(e) is an arc-cover
        kernel=[x for x in A if x[0]==0]; assert len(kernel)==p               # though the ring map is not injective
        # bounded maps F_p[x]/(x^2) -> B are the elements of square zero: p of them for B = A, one for B = A/(e)
        maps=[x for x in A if dual(x,x)==(0,0)]; glued=[x for x in F if x*x%p==0]
        assert len(maps)==p and len(glued)==1                                 # "representable functors are arc-sheaves" fails
        split=lambda x,y: (x[0]*y[0]%p,x[1]*y[1]%p)                           # F_p x F_p instead of dual numbers
        M2=spectrum(A,add,split,(1,1),(0,0)); hit=[s for s in M2 if all(s[x]==int(x[0]!=0) for x in A)]
        assert len(M2)==2 and len(hit)==1                                     # killing an idempotent misses a point: no cover


def dc18_1():
    """Kernels compose by pull, tensor and push, and the reversed order acts differently."""
    from itertools import product
    from random import Random
    rnd = Random(1)
    def push(M, f, T):                                  # sum of dimensions over the fibers of f
        out = dict.fromkeys(T, 0)
        for s, v in M.items(): out[f(s)] += v
        return out
    def compose(K, L, X, Y, Z):                         # pull to X×Y×Z, tensor, push to X×Z
        return push({t: K[t[0], t[1]] * L[t[1], t[2]] for t in product(X, Y, Z)}, lambda t: (t[0], t[2]), product(X, Z))
    def act(K, M, X, Y): return push({t: M[t[0]] * K[t] for t in product(X, Y)}, lambda t: t[1], Y)
    def ker(rows): return {(i, j): v for i, r in enumerate(rows) for j, v in enumerate(r)}
    X, Y, Z = range(2), range(3), range(2)
    K, L = ker([(1, 2, 0), (0, 1, 1)]), ker([(1, 0), (0, 1), (2, 1)])
    assert compose(K, L, X, Y, Z) == ker([(1, 2), (2, 2)])
    assert [K[1, y] * L[y, 1] for y in Y] == [0, 1, 1]  # the lower right entry by middle point
    assert act(K, {0: 1, 1: 0}, X, Y) == {0: 1, 1: 2, 2: 0}
    wrong = 0
    for _ in range(100):
        K, L, N = ({t: rnd.randrange(3) for t in product(Y, Y)} for _ in range(3))
        M = {y: rnd.randrange(4) for y in Y}
        KL = compose(K, L, Y, Y, Y)
        assert act(KL, M, Y, Y) == act(L, act(K, M, Y, Y), Y, Y)   # K first, then L
        assert compose(KL, N, Y, Y, Y) == compose(K, compose(L, N, Y, Y, Y), Y, Y, Y)
        wrong += act(compose(L, K, Y, Y, Y), M, Y, Y) != act(KL, M, Y, Y)
    assert wrong > 60                                   # the reversed order is another kernel


def dc13_1():
    """A kernel that acts as the identity need not be a unit."""
    from itertools import product
    X = (0, 1); XX = list(product(X, X))                # X is a free orbit of C₂, the swap s exchanges its points
    def compose(K, L): return {(x, z): sum(K[x, y] * L[y, z] for y in X) for x, z in XX}
    def act(K, M): return tuple(sum(M[x] * K[x, y] for x in X) for y in X)
    def graph(f): return {(x, y): int(f(x) == y) for x, y in XX}
    diagonal, swap = graph(lambda x: x), graph(lambda x: 1 - x)
    kernels = [{(x, y): a if x == y else b for x, y in XX} for a in range(4) for b in range(4)]
    assert all(K[x, y] == K[1 - x, 1 - y] for K in kernels for x, y in XX)     # equivariant kernels
    assert diagonal in kernels and swap in kernels
    for m in range(6):                                  # an equivariant bundle on X has dimensions (m,m)
        assert act(diagonal, (m, m)) == act(swap, (m, m)) == (m, m)
    for K in kernels:
        assert compose(diagonal, K) == K == compose(K, diagonal)               # unit law
    acts_as_identity = [E for E in kernels if all(act(E, (m, m)) == (m, m) for m in range(6))]
    units = [E for E in kernels if all(compose(E, K) == K == compose(K, E) for K in kernels)]
    assert acts_as_identity == [swap, diagonal] and units == [diagonal]        # acting as the identity is weaker
    assert act(swap, (1, 0)) == (0, 1)                  # families without group action do see the swap


def dc14_1():
    """Spans compose by base change alone, coefficients need the projection formula."""
    from math import prod
    from random import Random
    rnd = Random(1)
    def pull(N, f): return {s: N[f[s]] for s in f}
    def push(M, f, T, op): return {t: op(M[s] for s in M if f[s] == t) for t in T}
    def ten(M, N): return {s: M[s] * N[s] for s in M}
    differ = nonempty = 0
    for _ in range(300):
        X, Y, Z, S, T = (range(rnd.randint(1, 3)) for _ in range(5))           # spans X <-a- S -b-> Y, Y <-c- T -d-> Z
        a, b = {s: rnd.choice(X) for s in S}, {s: rnd.choice(Y) for s in S}
        c, d = {t: rnd.choice(Y) for t in T}, {t: rnd.choice(Z) for t in T}
        M, K, L = ({i: rnd.randint(1, 3) for i in A} for A in (X, S, T))
        P = [(s, t) for s in S for t in T if b[s] == c[t]]                     # fiber product
        def two_steps(op, L): return push(ten(pull(push(ten(pull(M, a), K), b, Y, op), c), L), d, Z, op)
        def one_step(op, L, P): return push({p: M[a[p[0]]] * K[p[0]] * L[p[1]] for p in P}, {p: d[p[1]] for p in P}, Z, op)
        one = dict.fromkeys(T, 1)
        for op in (sum, prod):                          # f_! sums over fibers, the other pushforward tensors over fibers
            assert two_steps(op, one) == one_step(op, one, P)                  # base change alone composes spans
        assert two_steps(sum, L) == one_step(sum, L, P)                        # coefficients, by the projection formula
        differ += two_steps(prod, L) != one_step(prod, L, P)                   # which fails for tensoring over fibers
        if P:
            nonempty += 1
            assert two_steps(sum, one) != one_step(sum, one, P[1:])            # the square has to be Cartesian
    assert differ > 100 and nonempty > 100


def dc08_1():
    """Transition maps push forward, and the telescoping sum excludes real scalars."""
    from fractions import Fraction as F
    def push(c, f, T):
        out = dict.fromkeys(T, 0)
        for s, v in c.items(): out[f[s]] += v
        return out
    f = {1: '*', 2: '*'}
    assert push({1: 3, 2: 5}, f, '*') == {'*': 8}                              # (a,b) -> a+b
    assert push({1: 1, 2: 0}, f, '*') == push({1: 0, 2: 1}, f, '*') == {'*': 1}  # Dirac goes to Dirac
    assert {s: 1 for s in f} not in ({1: 1, 2: 0}, {1: 0, 2: 1})               # pulled back, a Dirac measure is lost
    def tree(K): return [(k, j) for k in range(K) for j in range(2 ** k)]      # 2^k points on level k, limit point oo
    for K in range(1, 9):                               # finite quotient of S, levels >= K collapse to oo
        sigma = dict.fromkeys(tree(K), 1)               # sum of e(k,j) = delta(k,j) - delta(oo)
        psi = dict.fromkeys(tree(K), 0)
        for (k, j), c in sigma.items():                 # psi e(k,j) = e(k+1,2j) + e(k+1,2j+1)
            for i in (0, 1):
                if k + 1 < K: psi[k + 1, 2 * j + i] += c
        assert psi == {e: c - (e == (0, 0)) for e, c in sigma.items()}         # psi(sigma) = sigma - e(0,0)
        real = {(k, j): F(1, 2 ** k) for k, j in tree(K + 1)}
        assert all(real[k + 1, 2 * j] + real[k + 1, 2 * j + 1] == real[k, j] for k, j in tree(K))  # phi psi = phi, so 1 = 0
        assert sum(real[e] for e in tree(K)) == K       # the real partial sums have no limit
        assert (3 * sum(2 ** k for k, j in tree(K)) + 1) % 4 ** K == 0         # 2-adic values 2^k sum to -1/3


def dc09_1():
    """The parameter p shows up on infinite probes only."""
    from fractions import Fraction as F
    half = threequarters = F(0)
    for k in range(1, 40):                              # 4^k atoms of mass 16^-k at distinct points of an infinite S
        c, n = F(1, 16 ** k), 4 ** k
        r, t = F(1, 4 ** k), F(1, 8 ** k)
        assert r ** 2 == c and t ** 4 == c ** 3         # r = c^(1/2), t = c^(3/4)
        half, threequarters = half + n * r, threequarters + n * t
        assert half == k                                # unbounded, the measure is outside M_q for q = 1/2
        assert threequarters == 1 - F(1, 2 ** k)        # bounded, the measure lies in M_q for q = 3/4
    for r in range(8):                                  # on a finite S both conditions hold for every vector
        for s in range(8):
            assert r * r + s * s <= (r + s) ** 2        # q = 1/2: merging masses r², s² does not raise the sum of roots
    assert (1 + 1) ** 2 > 1 ** 2 + 1 ** 2               # q = 2: merging leaves the unit ball, so q <= 1 is needed
    v1, v2 = (F(1), F(2)), (F(-3), F(5))
    def extend(a, b): return tuple(a * x + b * y for x, y in zip(v1, v2))
    assert extend(1, 0) == v1 and extend(0, 1) == v2    # Dirac measures go to v1 and v2
    assert extend(2, 3) == (F(-7), F(19))               # no exponent enters on two points


def dc07_1():
    """Enough probes make the embedding of spaces fully faithful, points alone do not."""
    from itertools import product
    # Finite spaces on two points as preorders, continuous maps are the monotone ones.
    # Probes: the one-point space and the Sierpinski space C, a map C -> X is a pair (x,y) with x <= y.
    V = (0, 1)
    order = {'discrete': [], 'up': [(0, 1)], 'down': [(1, 0)], 'indiscrete': [(0, 1), (1, 0)]}
    def over_C(X): return [(x, x) for x in V] + order[X]                      # sections over the probe C
    def continuous(f, X, Y): return all((f[x], f[y]) in over_C(Y) for x, y in over_C(X))
    def natural(X, Y, use_C):                           # families of maps on sections that respect both points of C
        found = []
        for f in product(V, repeat=2):                  # sections over the point
            if not use_C: found.append(f); continue
            for g in product(over_C(Y), repeat=len(over_C(X))):
                if all(t == (f[s[0]], f[s[1]]) for s, t in zip(over_C(X), g)): found.append(f)
        return found
    too_many = 0
    for X, Y in product(order, repeat=2):
        maps = [f for f in product(V, repeat=2) if continuous(f, X, Y)]
        assert natural(X, Y, True) == maps              # enough probes: the embedding is fully faithful
        too_many += natural(X, Y, False) != maps        # the point alone: faithful, not full
    assert too_many == 9
    same = (0, 1)                                       # identity on points between two topologies
    assert continuous(same, 'discrete', 'indiscrete') and not continuous(same, 'indiscrete', 'discrete')


def md02_1():
    """Hom(I_Z,𝒪_Z) has dimension 2·length for points in the plane and 18 > 12 for 𝔪² in three-space."""
    from fractions import Fraction as F
    from itertools import combinations, product
    def rank(rows):
        basis = {}
        for w in rows:
            w = [F(x) for x in w]
            for c, v in basis.items(): w = [x-w[c]*y for x, y in zip(w, v)]
            c = next((i for i, x in enumerate(w) if x), None)
            if c is not None: basis[c] = [x/w[c] for x in w]
        return len(basis)
    def add(a, b, k=1): return tuple(x+k*y for x, y in zip(a, b))
    def tangent(std, n):                                # dim Hom(I, S/I), I monomial, std = the monomials outside I
        unit = [tuple(int(i == j) for j in range(n)) for i in range(n)]
        gen = [g for g in {add(s, u) for s in std for u in unit}-std if all(min(d) < 0 or d in std for d in (add(g, u, -1) for u in unit))]
        var, rows = {k: i for i, k in enumerate(product(gen, std))}, []
        for (g, h), t in product(combinations(gen, 2), std):
            row, l = [0]*len(var), tuple(map(max, g, h))    # (l/g) phi(g) = (l/h) phi(h) at the basis monomial t
            for sign, e in ((1, g), (-1, h)):
                s = add(add(t, l, -1), e)
                if s in std: row[var[e, s]] += sign
            rows.append(row)
        return len(var)-rank(rows)
    def partitions(k, m=9): return [()] if k == 0 else [(p,)+r for p in range(min(k, m), 0, -1) for r in partitions(k-p, p)]
    for k in range(1, 6): assert {tangent({(i, j) for i, p in enumerate(P) for j in range(p)}, 2) for P in partitions(k)} == {2*k}
    assert tangent({(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)}, 3) == 18 > 3*4     # not the dimension 3k of k moving points


def md07_1():
    """Genus-two curves over 𝔽₃ have total weight 3³, always with an even automorphism group."""
    from itertools import product
    from fractions import Fraction as F
    q = 3
    def mul(a, b):
        c = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): c[i+j] = (c[i+j]+x*y) % q
        return tuple(c)
    def power(a, n): return mul(power(a, n-1), a) if n else (1,)
    def forms(d): return product(range(q), repeat=d+1)             # binary forms, coefficients of x^i z^(d-i)
    square = {mul(mul(h, h), k) for d in (1, 2, 3) for h in forms(d) if any(h) for k in forms(6-2*d)}
    S = set(forms(6))-square                                       # y^2 = f(x,z) of genus two over F_3
    G = [[mul(power((b, a), i), power((d, c), 6-i)) for i in range(7)]     # x^i z^(6-i) under x -> ax+bz, z -> cx+dz
         for a, b, c, d in product(range(q), repeat=4) if (a*d-b*c) % q]
    todo, classes, mass = set(S), 0, F(0)
    while todo:
        f = min(todo); orbit = [tuple(sum(x*r[k] for x, r in zip(f, T)) % q for k in range(7)) for T in G]
        aut = orbit.count(f); todo -= set(orbit); classes += 1; mass += F(1, aut)
        assert aut % 2 == 0                                        # the hyperelliptic involution is always there
    assert (len(S), len(G), mass) == (1296, 48, q**(3*2-3))        # weighted count q^3, dimension 3g-3 = 3
    assert classes == 69 != q**3                                   # classes without weights give no power of q


def md08_1():
    """Groupoid count of elliptic curves over 𝔽_q is q, nodal cubics add 1, the cusp has stabilizer 𝔾_m."""
    from fractions import Fraction as F
    for q in (5, 7, 11, 13):
        weight, classes, order, seen = dict(smooth=F(0), nodal=F(0), cusp=F(0)), 0, {}, set()
        for a in range(q):
            for b in range(q):
                if (a, b) in seen: continue                        # y^2 = x^3+ax+b, u sends (a,b) to (u^4 a, u^6 b)
                orbit = [(pow(u, 4, q)*a % q, pow(u, 6, q)*b % q) for u in range(1, q)]; seen |= set(orbit)
                singular = any((x**3+a*x+b) % q == 0 == (3*x*x+a) % q for x in range(q))
                assert singular == ((4*a**3+27*b*b) % q == 0)      # the open part of P(4,6) is the smooth one
                kind = 'smooth' if not singular else 'nodal' if a or b else 'cusp'
                aut = orbit.count((a, b)); weight[kind] += F(1, aut); classes += kind == 'smooth'
                order.setdefault((kind, a == 0, b == 0), set()).add(aut)
        assert weight['smooth'] == q                               # the weighted count of elliptic curves is q
        assert classes == {5: 12, 7: 18, 11: 22, 13: 32}[q] != q   # the number of classes is not
        assert weight['smooth']+weight['nodal'] == q+1             # one more point, as for the stack P(4,6)
        assert weight['cusp'] == F(1, q-1)                         # stabilizer G_m, no point of P(4,6)
        if q == 13:                                                # F_13 contains the 4th and 6th roots of unity
            assert order['smooth', False, False] == {2} and order['nodal', False, False] == {2}
            assert order['smooth', False, True] == {4} and order['smooth', True, False] == {6}


def md08_2():
    """The Legendre family has a nodal stable limit, a cuspidal limit exists only among Weierstrass curves."""
    from fractions import Fraction as F
    def kind(a, b): return 'smooth' if 4*a**3+27*b**2 else 'nodal' if a or b else 'cusp'
    def order(p): return next((i for i, c in enumerate(p) if c), None)
    def limit(a, b, whole=False):
        # y^2 = x^3+a(t)x+b(t), lists of coefficients. Divide a by u^4 and b by u^6 with u = t^r, r as large as possible
        r = min(F(order(p), w) for p, w in ((a, 4), (b, 6)) if order(p) is not None)
        if whole: r = F(r.numerator//r.denominator)                # no root of t allowed
        at = lambda p, k: p[int(k)] if k.denominator == 1 and k < len(p) else 0
        return kind(at(a, 4*r), at(b, 6*r)), r.denominator         # special fiber, least base change t = s^m
    third = F(1, 3)
    # Legendre y^2 = x(x-1)(x-1-t) with x moved by (2+t)/3
    legendre = [-third, -third, -third], [F(2, 27), F(1, 9), -F(1, 9), -F(2, 27)]
    for x in (F(5), F(-7, 2)):
        for t in (F(3), F(-1, 5)):
            a, b = (sum(c*t**i for i, c in enumerate(p)) for p in legendre); X = x-(2+t)/3
            assert X**3+a*X+b == x*(x-1)*(x-1-t)
    assert limit(*legendre) == ('nodal', 1)                        # stable, at once
    for a, b, m in (([0], [0, 1], 6), ([0], [0, 0, 1], 3), ([0, -1], [0], 4), ([0, 1, 5], [0, 0, 1], 4), ([0, 0, 0, 0, 1], [0]*6+[1], 1)):
        assert kind(a[0], b[0]) == 'cusp'                          # allowed in the ambient Weierstrass family
        assert limit(a, b) == ('smooth', m)                        # the stable limit has no cusp
    assert limit([0, 0, -third], [0, 0, 0, F(2, 27)]) == ('nodal', 2)    # y^2 = x^3+t x^2, after t = s^2
    assert limit([0], [0, 1], whole=True) == ('cusp', 1)           # without t = s^6 no stable limit appears


def md09_1():
    """Only eight automorphisms of E × E preserve the product polarization, level N ≥ 3 removes inversion."""
    from itertools import product
    def mul(A, B): return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in zip(*B)) for r in A)
    def T(A): return tuple(zip(*A))
    def one(n): return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
    def on_H1(M): return tuple(tuple(M[i//2][j//2]*(i % 2 == j % 2) for j in range(4)) for i in range(4))
    # E x E with H_1 = Z^2 (x) H_1(E): the product polarization is the form W, M acts through the first factor
    W = ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0))
    def preserves(M): return mul(mul(T(on_H1(M)), W), on_H1(M)) == W
    gl2 = [((a, b), (c, d)) for a, b, c, d in product(range(-2, 3), repeat=4) if a*d-b*c in (1, -1)]
    good = [M for M in gl2 if preserves(M)]
    assert len(good) == 8 and all(mul(T(M), M) == one(2) for M in good)      # signed permutations, a finite group
    assert ((-1, 0), (0, -1)) in good                                        # inversion is one of them
    assert not preserves(((1, 1), (0, 1))) and len(gl2) > 8                  # not every group automorphism preserves it
    order3 = ((0, -1), (1, -1))
    assert mul(order3, mul(order3, order3)) == one(2) and not preserves(order3)    # finite order is not enough
    def finite(M):
        P = one(2)
        for _ in range(12): P = mul(P, M)
        return P == one(2)
    level = lambda N: [M for M in ((( a, b), (c, d)) for a, b, c, d in product(range(-7, 8), repeat=4) if a*d-b*c == 1
                       and all(x % N == 0 for x in (a-1, b, c, d-1))) if finite(M)]
    assert [len(level(N)) for N in (2, 3, 4, 5)] == [2, 1, 1, 1]             # level 3 kills inversion, level 2 does not


def md12_1():
    """Bun_GL₂ of ℙ¹ has dimension −4 and the same weight in every degree, a Borel subgroup has no single
    dimension."""
    from fractions import Fraction as F
    h0 = lambda m: max(m+1, 0)
    h1 = lambda m: max(-m-1, 0)                                    # cohomology of O(m) on the projective line
    types = [(a, b) for a in range(-3, 6) for b in range(-3, a+1)]     # E = O(a)+O(b), all have this form
    ad = lambda E: [x-y for x in E for y in E]                         # End E = ad E for GL_2
    assert {sum(h1(m)-h0(m) for m in ad(E)) for E in types} == {-4}    # stack dimension (g-1) dim GL_2 at g = 0
    assert len({sum(h1(m) for m in ad(E)) for E in types}) > 3         # tangent directions alone jump
    borel = {h1(a-b)-h0(a-b)-2*h0(0) for a, b in types}                # Borel subgroup: ad P has parts O(a-b), O, O
    assert len(borel) > 3                                              # not reductive, so no single dimension
    def aut(q, m):                                                     # |Aut(O(b+m)+O(b))| over a field with q elements
        return (q*q-1)*(q*q-q) if m == 0 else (q-1)**2*q**h0(m)
    def mass(q, degree, unstable=True):                                # sum of 1/|Aut E| over the E of this degree
        m = degree % 2
        total = F(1, aut(q, 0)) if m == 0 else F(0)                    # the only semistable type is a = b
        if unstable: total += F(1, aut(q, m or 2))/(1-F(1, q*q))       # a-b = m, m+2, ... is a geometric series
        return total
    for q in (2, 3, 4, 5, 7, 8, 9):
        assert sum(F(1, aut(q, m)) for m in range(0, 40, 2)) < mass(q, 0) < sum(F(1, aut(q, m)) for m in range(0, 40, 2))+F(1, 2**38)
        assert mass(q, 0) == mass(q, 1) == F(1, (q-1)**2*(q*q-1))      # same in all degrees, of order q^-4
        assert mass(q, 0, False) != mass(q, 1, False)                  # false for semistable bundles alone


def md13_1():
    """Genus 2 into S₃: 486 homomorphisms, 116 classes, groupoid count 81."""
    # Stabilizer test: genus-2 surface group into S3, homomorphisms, isomorphism classes, groupoid count.
    from itertools import permutations, product
    from fractions import Fraction as F
    G = list(permutations(range(3))); e = (0, 1, 2)
    mul = lambda a, b: tuple(a[i] for i in b)
    inv = lambda a: tuple(a.index(i) for i in range(3))
    com = lambda a, b: mul(mul(a, b), mul(inv(a), inv(b)))
    act = lambda h, t: tuple(mul(mul(h, x), inv(h)) for x in t)
    Hom = [t for t in product(G, repeat=4) if mul(com(t[0], t[1]), com(t[2], t[3])) == e]
    seen, stab = set(), []
    for t in Hom:
        if t not in seen:
            seen |= {act(h, t) for h in G}
            stab.append(sum(act(h, t) == t for h in G))      # order of the automorphism group
    groupoid = sum(F(1, s) for s in stab)
    assert len(Hom) == 486 and groupoid == F(len(Hom), len(G)) == 81
    assert groupoid == sum(F(6, d) ** 2 for d in (1, 1, 2))  # Frobenius: sum of (|G|/dim)^(2g-2)
    # Wrong version: count isomorphism classes and forget their stabilizers.
    assert len(stab) == 116 and len(stab) != groupoid and set(stab) == {1, 2, 3, 6}


def md05_1():
    """Tangent dimension of Hom(Γ,GL₂) in genus 2 is 12+dim End ρ."""
    # Tangent spaces of Hom(Gamma, GL_2) in genus 2: the relation [a1,b1][a2,b2] evaluated on A + eX with e^2 = 0, over F_5.
    from itertools import product
    p, I, Z = 5, (1, 0, 0, 1), (0, 0, 0, 0)
    mul = lambda a, b: tuple(sum(a[2*i+k] * b[2*k+j] for k in (0, 1)) % p for i in (0, 1) for j in (0, 1))
    def inv(a): d = pow(a[0]*a[3] - a[1]*a[2], -1, p); return tuple(d * x % p for x in (a[3], -a[1], -a[2], a[0]))
    Mul = lambda s, t: (mul(s[0], t[0]), tuple((x + y) % p for x, y in zip(mul(s[0], t[1]), mul(s[1], t[0]))))
    Inv = lambda s: (inv(s[0]), tuple(-x % p for x in mul(mul(inv(s[0]), s[1]), inv(s[0]))))
    E = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    def relation(a, b, c, d): return Mul(Mul(Mul(a, b), Mul(Inv(a), Inv(b))), Mul(Mul(c, d), Mul(Inv(c), Inv(d))))
    def tangent(rho):                                   # 16 minus the rank of the derivative
        span = {Z}
        for k, x in product(range(4), E):
            one, v = relation(*[(a, x if l == k else Z) for l, a in enumerate(rho)])
            assert one == I                             # rho satisfies the surface relation
            span = {tuple((s + c * t) % p for s, t in zip(w, v)) for w in span for c in range(p)}
        return 16 - [p**i for i in range(5)].index(len(span))
    def end(rho): return [p**i for i in range(5)].index(sum(all(mul(x, a) == mul(a, x) for a in rho) for x in product(range(p), repeat=4)))
    U, V, D = (1, 1, 0, 1), (1, 0, 1, 1), (2, 0, 0, 1)
    irreducible, nonsplit = (U, V, V, U), (D, I, U, I)
    singular = [(D, I, I, I), (U, I, I, I), (I, I, I, I)]
    for rho in [irreducible, nonsplit] + singular: assert tangent(rho) == 3 * 4 + end(rho)
    assert tangent(irreducible) == 3 * 4 + 1 == 13      # the dimension of the scheme
    assert [tangent(r) for r in singular] == [14, 14, 16]   # "smooth of dimension 13 everywhere" fails
    assert tangent(nonsplit) == 13                      # "singular at every reducible point" fails too


def md05_2():
    """Point count of Hom(Γ,GL₂) has degree 4(2g−1)+1 and leading coefficient 1 for g ≥ 2."""
    # |Hom(Gamma_g, GL_2(F_q))| = |G| * sum over irreducible characters of (|G|/degree)^(2g-2), as a polynomial in q.
    from fractions import Fraction as F
    from itertools import product
    from collections import Counter
    def times(*fs):
        r = [F(1)]
        for f in fs: r = [sum(r[i] * f[k-i] for i in range(len(r)) if 0 <= k-i < len(f)) for k in range(len(r)+len(f)-1)]
        return r
    q, m, p, half = [0, 1], [-1, 1], [1, 1], [F(1, 2)]     # q, q-1, q+1, and |G| = q (q-1)^2 (q+1)
    def hom(g):
        s = 2 * g - 2                                       # degrees 1, q, q+1, q-1
        T = [times(m, *[q, m, m, p]*s), times(m, *[m, m, p]*s), times(half, m, [-2, 1], *[q, m, m]*s), times(half, q, m, *[q, m, p]*s)]
        r = times(q, m, m, p, [sum(f[i] for f in T if i < len(f)) for i in range(max(map(len, T)))])
        while r[-1] == 0: r.pop()
        return r
    def brute(l):                                           # genus 2 over F_l
        mul = lambda a, b: tuple(sum(a[2*i+k] * b[2*k+j] for k in (0, 1)) % l for i in (0, 1) for j in (0, 1))
        G = [a for a in product(range(l), repeat=4) if (a[0]*a[3] - a[1]*a[2]) % l]
        inv = {a: b for a in G for b in G if mul(a, b) == (1, 0, 0, 1)}
        c = Counter(mul(mul(a, b), mul(inv[a], inv[b])) for a in G for b in G)
        return sum(k * c[inv[x]] for x, k in c.items())
    for l in (2, 3): assert brute(l) == sum(c * l**i for i, c in enumerate(hom(2)))
    for g in (2, 3, 4): assert (len(hom(g)) - 1, hom(g)[-1]) == ((2*g-1)*4 + 1, 1)   # one component of top dimension
    assert len(hom(1)) - 1 == 6 != (2*1-1)*4 + 1            # the formula without g >= 2 fails: commuting pairs


def md19_1():
    """Shifted tangent cohomology in genus 2: constant virtual rank, varying classical rank."""
    # Cochains of the genus-2 surface with values in ad(rho), over F_5: shifted tangent cohomology for GL_2, SL_2 and GL_1.
    p, I, Z = 5, (1, 0, 0, 1), (0, 0, 0, 0)
    mul = lambda a, b: tuple(sum(a[2*i+k] * b[2*k+j] for k in (0, 1)) % p for i in (0, 1) for j in (0, 1))
    def inv(a): d = pow(a[0]*a[3] - a[1]*a[2], -1, p); return tuple(d * x % p for x in (a[3], -a[1], -a[2], a[0]))
    Mul = lambda s, t: (mul(s[0], t[0]), tuple((x + y) % p for x, y in zip(mul(s[0], t[1]), mul(s[1], t[0]))))
    Inv = lambda s: (inv(s[0]), tuple(-x % p for x in mul(mul(inv(s[0]), s[1]), inv(s[0]))))
    def relation(a, b, c, d): return Mul(Mul(Mul(a, b), Mul(Inv(a), Inv(b))), Mul(Mul(c, d), Mul(Inv(c), Inv(d))))
    def rank(vs):
        span = {(0,) * len(vs[0])}
        for v in vs: span = {tuple((s + c * t) % p for s, t in zip(w, v)) for w in span for c in range(p)}
        return [p**i for i in range(6)].index(len(span))
    def cohomology(rho, g):                      # g = basis of the Lie algebra inside gl_2
        assert relation(*[(a, Z) for a in rho])[0] == I     # rho satisfies the surface relation
        d0 = rank([sum((tuple((s - t) % p for s, t in zip(mul(x, a), mul(a, x))) for a in rho), ()) for x in g])
        d1 = rank([relation(*[(a, x if l == k else Z) for l, a in enumerate(rho)])[1] for k in range(4) for x in g])
        return len(g) - d0, 4 * len(g) - d0 - d1, len(g) - d1
    gl2, sl2, gl1 = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)], [(1, 0, 0, 4), (0, 1, 0, 0), (0, 0, 1, 0)], [(1, 0, 0, 1)]
    U, V, D = (1, 1, 0, 1), (1, 0, 1, 1), (2, 0, 0, 1)
    irreducible, split, trivial = (U, V, V, U), (D, I, I, I), (I, I, I, I)
    assert cohomology(trivial, gl1) == (1, 4, 1)                     # 1, 2g, 1 in rank one
    H = [cohomology(r, gl2) for r in (irreducible, split, trivial)]
    assert [b - a - c for a, b, c in H] == [8, 8, 8]                 # virtual rank (2g-2) dim G at every point
    assert [b - a for a, b, c in H] == [9, 10, 12]                   # dropping the degree-one term is not invariant
    a, b, c = cohomology(irreducible, sl2); assert (a, c, b - a) == (0, 0, 6)   # finite center: no derived direction


def md22_1():
    """Spectral genus, Hitchin base and the degree shift of the spectral line."""
    # Line bundles on a degree-n spectral curve S in the total space of K over a curve of genus g, with
    # pi_* O_S = O + K^-1 + ... + K^(1-n). All numbers come from Riemann-Roch on C.
    def h0(i, g): return 0 if i < 0 else 1 if i == 0 else g if i == 1 else i * (2*g - 2) + 1 - g   # dim H^0(C, K^i)
    for g in range(2, 9):
        for n in range(1, 9):
            base = sum(h0(i, g) for i in range(1, n + 1))            # Hitchin base
            connected = sum(h0(-i, g) for i in range(n))             # h^0(S, O_S)
            genus = sum(h0(1 + i, g) for i in range(n))              # h^1(S, O_S), by Serre duality on C
            assert connected == 1 and genus == base == n*n*(g - 1) + 1
            assert 2 * genus - 2 == n * n * (2*g - 2)                # adjunction in a surface with trivial canonical bundle
            for m in range(-3, 4):                                   # L = pi^* M with deg M = m, E = pi_* L = M + M K^-1 + ...
                line, d = n * m, sum(m - i * (2*g - 2) for i in range(n))
                assert line == d + n * (n - 1) * (g - 1)             # the degree shift
                assert line + 1 - genus == d + n * (1 - g)           # equal Euler characteristics
                if n > 1: assert line != d and line != d - n * (n - 1) * (g - 1)     # no shift, or the opposite sign, fails
    g, n, d = 2, 2, 1                                                # the Check of MD22
    assert (n*n*(g-1) + 1, d + n*(n-1)*(g-1)) == (5, 3) and d + n*(1-g) == 3 + 1 - 5 == -1
    assert (h0(1, 2), h0(2, 2)) == (2, 3)                            # the Check of MD14


def md21_1():
    """The charge one connection is anti-self-dual with density 24t²/(t+r²)⁴."""
    # The k=1 instanton A = Im(conj(x-c) dx)/(t+|x-c|^2) with center c and squared scale t, curvature exact at rational points.
    from fractions import Fraction as F
    def quat(a, b):
        w, x, y, z = a; p, r, s, t = b
        return (w*p-x*r-y*s-z*t, w*r+x*p+y*t-z*s, w*s-x*t+y*p+z*r, w*t+x*s-y*r+z*p)
    bar = lambda a: (a[0], -a[1], -a[2], -a[3])
    lin = lambda *ts: tuple(sum(c * v[i] for c, v in ts) for i in range(4))
    e = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    def curvature(x, c, t, form):
        y = tuple(F(u) - v for u, v in zip(x, c)); r = 1 / (t + sum(u * u for u in y))
        im = lambda a, b: (0,) + form(a, b)[1:]
        A = [lin((r, im(y, e[i]))) for i in range(4)]
        d = lambda j, i: lin((r, im(e[j], e[i])), (-2 * y[j] * r * r, im(y, e[i])))          # derivative of A_i along x_j
        return {(i, j): lin((1, d(i, j)), (-1, d(j, i)), (1, quat(A[i], A[j])), (-1, quat(A[j], A[i]))) for i in range(4) for j in range(4)}, r
    selfdual = lambda f: [lin((1, f[a]), (1, f[b])) for a, b in (((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2)))]
    points = [(0, 0, 0, 0), (1, 2, -1, 3), (F(1, 2), 0, F(5, 3), -1)]
    for c, t in (((0, 0, 0, 0), F(1)), ((1, 0, -2, F(1, 3)), F(4)), ((F(2, 7), 1, 1, -1), F(1, 9))):
        for x in points:
            f, r = curvature(x, c, t, lambda a, b: quat(bar(a), b))
            assert not any(map(any, selfdual(f)))                                             # F^+ = 0
            assert sum(u * u for i, j in f if i < j for u in f[i, j]) == 24 * t**2 * r**4     # the action density finds c and t
            g, _ = curvature(x, c, t, lambda a, b: quat(a, bar(b)))
            assert any(map(any, selfdual(g)))                                                 # x d(conj x) solves the other equation
    assert F(2 * 24, 8) * F(1, 6) == 1      # charge: the integral of t^2 r^4 over R^4 is pi^2/6, the density of -Tr F^2 is twice |F|^2


def am02_1():
    """The genus of X₀(N) needs index, elliptic points and cusps, and without the elliptic terms the formula
    fails at N = 13, 37 and 65."""
    from math import gcd
    from fractions import Fraction as F
    def cycles(f):
        seen, n = set(), 0
        for p in f:
            n += p not in seen
            while p not in seen: seen.add(p); p = f[p]
        return n
    def level(N):   # index, elliptic points of order 2 and 3, cusps, genus of X₀(N) from SL₂(ℤ) acting on ℙ¹(ℤ/N)
        U = [u for u in range(1, N + 1) if gcd(u, N) == 1]
        nf = lambda c, d: min((u*c % N, u*d % N) for u in U)
        P = {nf(c, d) for c in range(N) for d in range(N) if gcd(gcd(c, d), N) == 1}
        S, T = {p: nf(p[1], -p[0]) for p in P}, {p: nf(p[0], p[0] + p[1]) for p in P}
        R = {p: T[S[p]] for p in P}
        chi = cycles(S) + cycles(R) + cycles(T) - len(P)      # Euler number of the compact curve X₀(N)
        return len(P), sum(S[p] == p for p in P), sum(R[p] == p for p in P), cycles(T), F(2 - chi, 2)
    known = {1: (1,1,1,1,0), 2: (3,1,0,2,0), 11: (12,0,0,2,1), 13: (14,2,2,2,0), 25: (30,2,0,6,0),
             37: (38,2,2,2,2), 49: (56,0,2,8,1), 64: (96,0,0,12,3), 65: (84,4,0,4,5)}
    for N, k in known.items():
        m, e2, e3, c, g = level(N)
        assert (m, e2, e3, c, g) == k and g == 1 + F(m, 12) - F(e2, 4) - F(e3, 3) - F(c, 2)
    dropped = {N: 1 + F(k[0], 12) - F(k[3], 2) for N, k in known.items()}      # no elliptic terms
    assert [N for N in known if dropped[N] == known[N][4]] == [11, 64]         # right only without elliptic points
    assert dropped[13] == F(7, 6) and dropped[65] == 6                         # not an integer, or a wrong integer


def am02_2():
    """A generator of a cyclic subgroup of order N is additional data exactly for N ≥ 3."""
    from math import gcd
    def counts(N):   # in E[N] = (ℤ/N)²: points of exact order N, cyclic subgroups of order N, points up to the inversion of E
        P = [(a, b) for a in range(N) for b in range(N) if gcd(gcd(a, b), N) == 1]
        C = {frozenset((k*a % N, k*b % N) for k in range(N)) for a, b in P}
        Q = {frozenset({(a, b), (-a % N, -b % N)}) for a, b in P}
        return len(P), len(C), len(Q)
    table = {N: counts(N) for N in range(1, 16)}
    assert table[1] == (1, 1, 1) and table[2] == (3, 3, 3) and table[3] == (8, 4, 4) and table[5] == (24, 6, 12)
    assert all((p > c) == (N >= 3) for N, (p, c, q) in table.items())     # a generator is extra data exactly for N ≥ 3
    assert not all(p > c for p, c, q in table.values())                   # without N ≥ 3 the statement fails, at N = 1 and 2
    assert [N for N, (p, c, q) in table.items() if q == c] == [1, 2, 3, 4, 6]   # there the two coarse curves still agree


def am03_1():
    """The coarse fiber over j(E) has ℓ+1 points for general E and fewer at j = 1728 and j = 0."""
    def act(g, v, l):                      # a line of 𝔽_l² is (1,t) or (0,1)
        x, y = (g[0]*v[0] + g[1]*v[1]) % l, (g[2]*v[0] + g[3]*v[1]) % l
        return (1, y*pow(x, -1, l) % l) if x else (0, 1)
    def orbits(l, g):                      # subgroups of order l up to the automorphism g of E
        seen, n = set(), 0
        for v in [(1, t) for t in range(l)] + [(0, 1)]:
            n += v not in seen
            while v not in seen: seen.add(v); v = act(g, v, l)
        return n
    one, minus, i, rho = (1, 0, 0, 1), (-1, 0, 0, -1), (0, -1, 1, 0), (0, -1, 1, 1)   # orders 1, 2, 4, 6 on the lattice
    symbol = lambda a, l: {0: 0, 1: 1}.get(pow(a, (l - 1)//2, l), -1)
    for l in (2, 3, 5, 7, 11, 13, 17, 19, 37):
        e2, e3 = (1, 0) if l == 2 else (1 + symbol(-1, l), 1 + symbol(-3, l))         # lines fixed by i and by rho
        assert orbits(l, one) == orbits(l, minus) == l + 1                            # E identified, or Aut(E) = {±1}
        assert orbits(l, i) == e2 + (l + 1 - e2)//2                                   # coarse fiber over j = 1728
        assert orbits(l, rho) == e3 + (l + 1 - e3)//3                                 # coarse fiber over j = 0
        assert orbits(l, i) != l + 1 != orbits(l, rho)                                # "always l+1 coarse points" fails


def md10_1():
    """Polarized periods have dimension 19 for K3 surfaces and 20 for K3^[2] type, one less than without a
    polarization."""
    from fractions import Fraction as F
    def inertia(M):                          # numbers of positive, negative, zero squares and the determinant, exact
        M, s, D = [[F(x) for x in r] for r in M], [0, 0, 0], F(1)
        while M:
            n = len(M); k = max(range(n), key=lambda i: M[i][i] != 0)
            if not M[k][k]:
                k, j = max(((a, b) for a in range(n) for b in range(n)), key=lambda t: M[t[0]][t[1]] != 0)
                if not M[k][j]: s[2] += n; D = 0; break
                M[k] = [a + b for a, b in zip(M[k], M[j])]
                for r in M: r[k] += r[j]
            d = M[k][k]; D *= d; s[d < 0] += 1
            M = [[r[c] - r[k]*M[k][c]/d for c in range(n) if c != k] for r in M[:k] + M[k+1:]]
        return tuple(s), D
    E8 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)]
    E = {(0, 1), (2, 3), (4, 5)} | {(o + a, o + b) for o in (6, 14) for a, b in E8}      # U³ ⊕ E₈(−1)², then ⟨−2⟩
    K3, K32 = ([[-2 if i == j > 5 else int((i, j) in E or (j, i) in E) for j in range(n)] for i in range(n)] for n in (22, 23))
    def perp(G, h):                          # square of h, signature of its complement, dimension of the period quadric
        w = [sum(g*h.get(j, 0) for j, g in enumerate(r)) for r in G]; q = sum(w[j]*x for j, x in h.items())
        s = inertia([[g - F(w[i]*w[j], q) for j, g in enumerate(r)] for i, r in enumerate(G)])[0][:2]
        return q, s, sum(s) - 2
    assert inertia(K3) == ((3, 19, 0), -1) and inertia(K32) == ((3, 20, 0), 2)
    assert perp(K3, {0: 1, 1: 2}) == (4, (2, 19), 19) and perp(K32, {0: 2, 1: 2, 22: 1}) == (6, (2, 20), 20)
    assert [sum(inertia(G)[0]) - 2 for G in (K3, K32)] == [20, 21] != [19, 20]     # one more without a polarization
    assert perp(K3, {0: 1, 1: -2}) == (-4, (3, 18), 19)        # a class of negative square leaves the wrong signature


def md17_1():
    """Smooth sextic fourfolds have 426 embedded moduli and h¹(T) = 426, quartic surfaces have 19 and h¹(T)
    = 20."""
    from fractions import Fraction as F
    from math import comb, factorial, prod
    def directions(n, d, used):     # rank of the forms x_j ∂F/∂x_i for F = Σ x_i^d over the first `used` variables
        mono = lambda i, j: tuple((d - 1)*(k == i) + (k == j) for k in range(n + 1))
        return len({mono(i, j) for i in range(used) for j in range(n + 1)})       # each form is one monomial
    def chi_omega(n, d):            # χ(X, Ω¹) for a smooth hypersurface of degree d, from the Euler and conormal sequences
        p = lambda k: F(prod(k + i for i in range(1, n + 1)), factorial(n))
        O = lambda k: p(k) - p(k - d)
        return (n + 1)*O(-1) - O(0) - O(-d)
    family = lambda n, d: comb(n + d, n) - directions(n, d, n + 1)     # dimension of the stack [smooth forms / GL]
    assert comb(11, 5) == 462 and directions(5, 6, 6) == 1 + 35 and family(5, 6) == 426
    assert chi_omega(5, 6) == -427                      # h¹¹ = 1 and h¹² = 0, so h¹³ = 426 = h¹(T) and no direction is missing
    assert family(3, 4) == 19 != -chi_omega(3, 4) == 20            # quartic K3: h¹(T) = h¹¹ = 20, one direction leaves ℙ³
    assert directions(5, 6, 5) == 30 < 36               # cone over a sextic threefold: infinite stabilizer, smoothness is used


def am01_1():
    """Γ(N) is torsion-free and neat for N ≥ 3, Γ(2) contains −I, and Γ₁(4) is torsion-free without being
    neat."""
    from itertools import product
    G = [(a, b, c, d) for a, b, c, d in product(range(-8, 9), repeat=4) if a*d - b*c == 1]     # part of SL₂(ℤ)
    one, minus = (1, 0, 0, 1), (-1, 0, 0, -1)
    def mul(x, y): return (x[0]*y[0] + x[1]*y[2], x[0]*y[1] + x[1]*y[3], x[2]*y[0] + x[3]*y[2], x[2]*y[1] + x[3]*y[3])
    def finite(g):                                   # finite orders in SL₂(ℤ) are 1, 2, 3, 4, 6
        x = one
        for _ in range(12): x = mul(x, g)
        return x == one
    root = lambda g: -2 <= g[0] + g[3] <= 1          # the eigenvalues are roots of unity other than 1
    Gamma = lambda N: [g for g in G if all((x - y) % N == 0 for x, y in zip(g, one))]
    for N in (3, 4, 5, 6):
        H = Gamma(N)
        assert len(H) > 1 and all((g[0] + g[3] - 2) % N**2 == 0 for g in H)
        assert [g for g in H if finite(g)] == [one] and not any(map(root, H))      # free action, and even neat
    assert [g for g in Gamma(2) if finite(g)] == [minus, one]                      # level two is not enough
    assert any(finite(g) and g not in (one, minus) for g in Gamma(1))              # level one has elliptic points too
    H = [g for g in G if g[2] % 4 == 0 and g[0] % 4 == g[3] % 4 == 1]              # Γ₁(4)
    assert [g for g in H if finite(g)] == [one]                                    # torsion-free
    assert (1, -1, 4, -3) in H and root((1, -1, 4, -3))                            # with eigenvalue −1: not neat


def am04_1():
    """Symmetric integral matrices give multiplication by ℚ(√5) on E × E and none gives ℚ(√3), and the
    determinant pairing is not principal."""
    def mul(X, Y): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*Y)] for r in X]
    def squarefree(m): return all(m % (k*k) for k in range(2, m) if k*k <= m)
    def fundamental(D): return squarefree(D) if D % 4 == 1 else D % 4 == 0 and D//4 % 4 in (2, 3) and squarefree(D//4)
    def on_square(D):
        "symmetric integral A with discriminant D: a self-adjoint generator of the integers of Q(sqrt D) on E x E"
        for u in range(D):
            for b in range(1, D):
                if u*u + 4*b*b == D: return [[(D % 2 - u)//2, b], [b, (D % 2 + u)//2]]
    def gram(D):
        "Tr(det(x,y)) on O_F + O_F in the basis 1, w with w = (D + sqrt D)/2"
        t = lambda i, j: 2 if i + j == 0 else D if i + j == 1 else (D*D + D)//2
        T = [[t(i, j) for j in (0, 1)] for i in (0, 1)]
        return T, (T[0][0]*T[1][1] - T[0][1]*T[1][0])**2
    A = [[0, 1], [1, 1]]
    assert mul(A, A) == [[1, 1], [1, 2]] == [[A[i][j] + (i == j) for j in (0, 1)] for i in (0, 1)]
    for D in (5, 8, 13, 17, 29):
        M = on_square(D); t = M[0][0] + M[1][1]; n = M[0][0]*M[1][1] - M[0][1]**2
        assert fundamental(D) and t*t - 4*n == D > 0        # two real eigenvalues, one for each embedding
        assert mul(M, M) == [[t*M[i][j] - n*(i == j) for j in (0, 1)] for i in (0, 1)]
    # wrong field: no symmetric integral matrix generates the integers of Q(sqrt 3), Q(sqrt 21), Q(sqrt 6), Q(sqrt 7)
    assert all(fundamental(D) and on_square(D) is None for D in (12, 21, 24, 28))
    # wrong lattice: the product polarization is principal, the trace of the determinant pairing has determinant D^2
    assert [gram(D)[1] for D in (5, 8, 12)] == [25, 64, 144] and all(gram(D)[1] != 1 for D in (5, 8, 12))


def am05_1():
    """Index of full level N, inversion survives at N = 2, one component for each root of unity."""
    from itertools import product
    from math import gcd
    def sp(g, N):
        "order of Sp_2g(Z/N): count the pairs e, f with <e,f> = 1 and continue in the complement"
        w = lambda x, y: sum(x[i]*y[i+g] - x[i+g]*y[i] for i in range(g)) % N
        V, n = list(product(range(N), repeat=2*g)), 1
        for _ in range(g):
            pairs = [(e, f) for e in V for f in V if w(e, f) == 1]
            n, (e, f) = n*len(pairs), pairs[0]
            V = [v for v in V if w(v, e) == w(v, f) == 0]
        return n
    assert [sp(1, N) for N in (2, 3, 4, 5, 6)] == [6, 24, 48, 120, 144] and sp(2, 2) == 720
    def mul(x, y): return (x[0]*y[0]+x[1]*y[2], x[0]*y[1]+x[1]*y[3], x[2]*y[0]+x[3]*y[2], x[2]*y[1]+x[3]*y[3])
    one = (1, 0, 0, 1); torsion = []
    for m in product(range(-3, 4), repeat=4):
        if m[0]*m[3] - m[1]*m[2] == 1 and m != one:
            p = mul(mul(m, m), m); p = mul(p, p)
            if mul(p, p) == one: torsion.append(m)          # m^12 = 1
    survive = {N for N in range(2, 9) for m in torsion if all((a - b) % N == 0 for a, b in zip(m, one))}
    assert (0, -1, 1, 0) in torsion and survive == {2}      # full level 2 keeps -1, level 3 and higher is rigid
    for N in (3, 4, 5):                                     # all bases of the N-torsion against symplectic ones
        bases = sum(gcd(a*d - b*c, N) == 1 for a, b, c, d in product(range(N), repeat=4))
        phi = sum(gcd(a, N) == 1 for a in range(N))
        assert bases == phi*sp(1, N) != sp(1, N)            # without the chosen root of unity phi(N) components


def am06_1():
    """The Shimura axioms for GSp₂g give dimension g(g+1)/2, GL₂g fails them from g = 2 on."""
    def mul(X, Y): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*Y)] for r in X]
    def theta(X):
        "conjugation by h(i) = J = (0,1;-1,0) in blocks of size g, J^-1 = -J"
        n = len(X); g = n//2; J = [[(j == i+g) - (i == j+g) for j in range(n)] for i in range(n)]
        return [[-x for x in r] for r in mul(mul(J, X), J)]
    def mat(n, *E):
        X = [[0]*n for _ in range(n)]
        for i, j, c in E: X[i][j] += c
        return X, E[0][:2]
    def sp(g):
        B = [mat(2*g, (i, j, 1), (j+g, i+g, -1)) for i in range(g) for j in range(g)]
        for i in range(g):
            for j in range(i, g):
                for a, b in ((0, g), (g, 0)): B.append(mat(2*g, (i+a, j+b, 1), *([(j+a, i+b, 1)] if i != j else [])))
        return B
    def gl(n): return [mat(n, (i, j, 1)) for i in range(n) for j in range(n)]
    def dim_X(B):  # half the real dimension of the (-1)-eigenspace of theta, read off from the trace of theta
        return (len(B) - sum(theta(X)[i][j] for X, (i, j) in B))//4
    assert [len(sp(g)) for g in (1, 2, 3, 4)] == [3, 10, 21, 36] and [dim_X(sp(g)) for g in (1, 2, 3, 4)] == [1, 3, 6, 10]
    assert all(theta(X) == [[-x for x in r] for r in zip(*X)] for g in (1, 2, 3) for X, _ in sp(g))  # -tr(X theta X) = tr(X X^t) > 0
    # wrong group: GL_2g forgets the polarization, the dimension becomes g^2 and the Cartan condition fails from g = 2 on
    assert [dim_X(gl(2*g)) for g in (1, 2, 3)] == [1, 4, 9]
    bad = mat(4, (0, 0, 1), (1, 1, -1), (2, 2, 1), (3, 3, -1))[0]
    assert theta(bad) == bad and -sum(mul(bad, theta(bad))[i][i] for i in range(4)) < 0


def am06_2():
    """The reflex field of a quartic CM torus can differ from the CM field."""
    def mul(x, y): return tuple(x[i] for i in y)
    def group(*gens):
        G = {(0, 1, 2, 3)}
        while True:
            H = G | {mul(g, h) for g in G for h in gens}
            if H == G: return G
            G = H
    def stab(G, S): return frozenset(g for g in G if {g[i] for i in S} == set(S))
    turn, flip = (1, 2, 3, 0), (0, 3, 2, 1)
    conj = mul(turn, turn)                                  # complex conjugation, central in both groups
    for G in (group(turn), group(turn, flip)):              # cyclic and dihedral quartic CM fields, embeddings 0..3
        assert all(mul(g, conj) == mul(conj, g) for g in G)
        types = [(i, j) for i in range(4) for j in range(i) if conj[i] != j]
        assert len(types) == 4                              # one embedding from each conjugate pair
        field = {stab(G, {i}) for i in range(4)}            # subgroups fixing K and its conjugates
        reflex = {stab(G, T) for T in types}                # subgroups fixing the reflex field of (K, type)
        assert all(len(G)//len(H) == 4 for H in reflex)     # the reflex field has degree 4 as well
        if len(G) == 4: assert reflex == field              # cyclic case: the reflex field is K
        else: assert not reflex & field                     # dihedral case: it is no conjugate of K, using K is wrong
    # an imaginary quadratic field has the types {0} and {1}, both with trivial stabilizer, so there the reflex field is K
    two = {(0, 1), (1, 0)}
    assert all([g for g in two if g[i] == i] == [(0, 1)] for i in (0, 1))


def am11_1():
    """Hecke operators sum over the cosets bK, and those of GL₂(ℚ_p) can change the height component."""
    from fractions import Fraction as Q
    def mul(X, Y): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*Y)] for r in X]
    def inv(X):
        (a, b), (c, d) = X; D = Q(a*d - b*c); return [[d/D, -b/D], [-c/D, a/D]]
    def val(x, p):
        x, v = Q(x), 0
        while x.numerator % p == 0: x, v = x/p, v + 1
        while x.denominator % p == 0: x, v = x*p, v - 1
        return v
    def det(X): return X[0][0]*X[1][1] - X[0][1]*X[1][0]
    def in_K(X, p): return all(Q(x).denominator % p for r in X for x in r) and val(det(X), p) == 0      # GL_2(Z_p)
    for p in (2, 3, 5):
        a = [[p, 0], [0, 1]]
        k = [[[1, j], [0, 1]] for j in range(p)] + [[[0, 1], [1, 0]]]
        b = [mul(x, a) for x in k]                          # elements of KaK
        left = lambda x, y: in_K(mul(inv(x), y), p)         # xK = yK, the same lattice x Z_p^2
        right = lambda x, y: in_K(mul(y, inv(x)), p)        # Kx = Ky
        assert not any(left(x, y) for x in b for y in b if x is not y)
        lines = {tuple((c*x) % p for x in v) for v in [(1, j) for j in range(p)] + [(0, 1)] for c in range(1, p)}
        assert len(b) == p + 1 == (p*p - 1)//(p - 1) == len(lines)//(p - 1)     # all sublattices of index p
        phi = lambda x: int(left(x, b[0]))                  # a right K-invariant function: indicator of the coset b0 K
        assert sum(map(phi, b)) == 1                        # value at 1 of the operator of KaK
        assert all(right(b[0], x) for x in b) and {phi(x) for x in b} == {0, 1}   # one coset Kb, two values: ill defined
        assert {val(det(x), p) for x in b} == {1}           # every term changes the height, none keeps the component
        assert val(det([[p, 0], [0, Q(1, p)]]), p) == 0     # valuation 0 keeps it


def am07_1():
    """First order lifts: d(h−d) parameters, equal to h−1 only for d = 1 or h−1."""
    from itertools import product
    def lifts(h, d):
        "free rank d summands of F_2[e]^h that reduce to the span of the first d unit vectors, counted as sets"
        add = lambda x, y: tuple(a ^ b for a, b in zip(x, y))       # vectors v + e w stored as (v, w)
        seen = set()
        for w in product(product((0, 1), repeat=h), repeat=d):
            gens = []
            for i in range(d):
                v = tuple(int(j == i) for j in range(h))
                gens += [v + w[i], (0,)*h + v]                      # v + e w and e (v + e w) = e v
            S = {(0,)*(2*h)}
            for g in gens: S |= {add(s, g) for s in S}
            seen.add(frozenset(S))
        return len(seen)
    cases = [(1, 1), (2, 1), (3, 1), (4, 1), (2, 2), (3, 2), (4, 2)]
    assert all(lifts(h, d) == 2**(d*(h - d)) for h, d in cases)     # d(h-d) parameters
    # one-dimensional groups: the Tate module has rank h = parameters + 1, so the two numbers fix each other
    assert all(lifts(h, 1) == 2**(h - 1) for h in (1, 2, 3, 4))
    # wrong for d = 2, h = 4: four parameters, not h - 1 = 3
    assert lifts(4, 2) == 16 != 2**(4 - 1)
    # rigid exactly for d = 0 and d = h
    assert [d for d in range(5) if d*(4 - d) == 0] == [0, 4] and lifts(2, 2) == 1


def am08_1():
    """Rank three: lattices of each relative position over 𝔽_q fit the dimension Σ(μᵢ−μⱼ)."""
    from itertools import product
    from collections import Counter
    from fractions import Fraction as Q
    def val(f): return next((i for i, c in enumerate(f) if c), 99)
    def minor(f, h, g, b, q):                       # f*h - g*z^b over F_q
        r = [0] * (len(f) + len(h) + len(g) + b + 1)
        for (i, x), (j, y) in product(enumerate(f), enumerate(h)): r[i + j] += x * y
        for i, x in enumerate(g): r[i + b] -= x
        return [c % q for c in r]
    def cells(q, N):                                # lattices with rows (z^a,f,g), (0,z^b,h), (0,0,z^c) and a+b+c = N, by type
        C = Counter()
        for a, b in ((a, b) for a in range(N + 1) for b in range(N + 1 - a)):
            c = N - a - b
            for F in product(range(q), repeat=b + 2 * c):
                f, g, h = F[:b], F[b:b + c], F[b + c:]
                d1 = min(a, b, c, val(f), val(g), val(h))
                d2 = min(a + b, a + c, b + c, a + val(h), c + val(f), val(minor(f, h, g, b, q)))
                C[N - d2, d2 - d1, d1] += 1         # elementary divisors in dominant order
        return C
    def size(mu, q, dim):                           # q^dim times the number of flags of the type of mu, read in 1/q
        t = Q(1, q); return q ** dim * [1, 1 + t + t * t, (1 + t) * (1 + t + t * t)][len(set(mu)) - 1]
    for q, N in ((2, 1), (3, 1), (5, 1), (2, 2), (3, 2), (2, 3)):
        for mu, n in cells(q, N).items():           # the cell has dimension 2(mu1-mu3), the sum of mu_i-mu_j over i < j
            assert n == size(mu, q, 2 * (mu[0] - mu[2])) and (len(set(mu)) == 1 or n != size(mu, q, mu[0] - mu[2]))
    assert cells(2, 2) == {(2, 0, 0): 28, (1, 1, 0): 7}   # colength two alone is a larger bound than type (2,0,0)


def am13_1():
    """Colength one is a hyperplane, for type (2,0) the line no longer fixes the lattice."""
    from itertools import product
    from collections import Counter
    # F_q[[z]] stands in for the complete valuation ring B+ and z for xi. Rank two, L0 the standard lattice.
    def lattices(q, N):                 # rows (z^a, f), (0, z^d) with a+d = N and deg f < d give each sublattice of colength N once
        for a in range(N + 1):
            d = N - a
            for f in product(range(q), repeat=d):
                m = min(a, d, next((i for i, c in enumerate(f) if c), d))
                line = (1, f[0]) if a == 0 else (0, 1) if d == 0 or f[0] else None      # image of L in L0/zL0
                yield (N - m, m), line
    for q in (2, 3, 5, 7):
        one, two = list(lattices(q, 1)), list(lattices(q, 2))
        # Colength one: L lies between zL0 and L0 and is the preimage of its hyperplane, here a line.
        assert {t for t, _ in one} == {(1, 0)} and len(one) == len({l for _, l in one}) == q + 1
        # Colength two: over each line sit q lattices of type (2,0), and zL0 itself has type (1,1).
        over = Counter(l for t, l in two if t == (2, 0))
        assert len(over) == q + 1 and set(over.values()) == {q} and [l for t, l in two if t == (1, 1)] == [None]
        # Wrong version: the line in L0/zL0 also describes the bound (2,0).
        assert len(over) < sum(over.values()) == q * q + q
        # Convolution: chains L2 < L1 < L0 of colength one steps. L1 contains zL0 and L2, so it is a line over the image of L2.
        between = {(2, 0): 1, (1, 1): q + 1}
        assert sum(between[t] for t, _ in two) == (q + 1) ** 2
        assert len(two) != (q + 1) ** 2   # a chain is more than its last lattice


def am09_1():
    """ℙ¹: q+1 upward steps, reversal needs automorphism weights, closed two-leg chains."""
    from collections import Counter
    from fractions import Fraction as Q
    # E = O(a)+O(b), a >= b, on P^1 over F_q. Sections of E(m) are pairs of polynomials of degree <= a+m, b+m.
    def inside(l, S): return all(S[i] or l[i] == 0 for i in (0, 1))   # line l in a coordinate subspace
    def h0(a, b, m, l, up):
        A, B = a + m, b + m
        h = max(A + 1, 0) + max(B + 1, 0)
        if up: return h + inside(l, (A >= -1, B >= -1))               # one pole at 0 allowed, polar part in l
        return h - (A >= 0) - (B >= 0) + inside(l, (A >= 0, B >= 0))  # value at infinity must lie in l
    def step(E, l, up):                                               # splitting type of the modified bundle
        top = next(m for m in range(E[0] + 2, E[1] - 3, -1) if h0(*E, -m, l, up))
        return top, sum(E) + (1 if up else -1) - top
    def moves(E, q, up): return Counter(step(E, l, up) for l in [(1, c) for c in range(q)] + [(0, 1)])
    def aut(E, q): return (q * q - 1) * (q * q - q) if E[0] == E[1] else (q - 1) ** 2 * q ** (E[0] - E[1] + 1)
    for q in (2, 3, 4, 5, 7):
        for k in range(6):
            U = moves((k, 0), q, True)
            assert sum(U.values()) == q + 1                           # fiber of the source projection is P^1
            for T, n in U.items():                                    # reversing the span needs automorphism weights
                assert Q(n, aut((k, 0), q)) == Q(moves(T, q, False)[k, 0], aut(T, q))
            closed = sum(n * moves(T, q, False)[k, 0] for T, n in U.items())   # shtukas on E, legs 0 up and infinity down, weight 1/|Aut E|
            assert closed == (q * q + q if k == 0 else q * q + 2 * q if k == 1 else 2 * q)
        # Wrong versions: equal counts in both directions, and degree one higher as the only condition on the target.
        assert moves((1, 0), q, True)[1, 1] == q != moves((1, 1), q, False)[1, 0] == q + 1
        assert moves((0, 0), q, True) == {(1, 0): q + 1} and (2, -1) not in moves((0, 0), q, True)


def am14_1():
    """ℂ/ℤ[i]: ℓ+1 kernels, fewer isomorphism classes of targets, two steps in the tree."""
    from math import gcd
    from collections import Counter
    # E = C/Z[i]. Subgroups H of order l correspond to sublattices (a,b),(0,d) with a*d = l, vectors (re,im), up to homothety.
    def sub(l): return [((a, b), (0, l // a)) for a in range(1, l + 1) if l % a == 0 for b in range(l // a)]
    def hermite(v, w):
        (a, b), (c, d) = v, w
        while c: k = a // c; a, b, c, d = c, d, a - k * c, b - k * d
        return (abs(a), (b if a > 0 else -b) % abs(d)), (0, abs(d))
    def times_i(L): return hermite(*[(-y, x) for x, y in L])
    def target(L):                                  # reduced norm form of the oriented basis, equal exactly for isomorphic E/H
        (p, r), (_, s) = L
        a, b, c = p * p + r * r, 2 * r * s, s * s
        g = gcd(a, b, c); a, b, c = a // g, b // g, c // g
        while True:
            k = (a - b) // (2 * a); b, c = b + 2 * a * k, a * k * k + b * k + c
            if a < c or (a == c and b >= 0): return a, b, c
            a, b, c = c, -b, a
    for l, orbits, targets in ((2, 2, 2), (3, 2, 2), (5, 4, 3), (7, 4, 4), (13, 8, 7)):
        S = sub(l); T = Counter(map(target, S))
        assert len(S) == sum(T.values()) == l + 1   # the sum over kernels sends 1 to l+1
        assert len({frozenset((L, times_i(L))) for L in S}) == orbits and len(T) == targets
        assert targets < l + 1                      # wrong version: one summand for each isomorphism class of targets
        # Two steps in the tree: l(l+1) cyclic sublattices of index l^2, and l+1 ways back by the dual isogeny.
        cyclic = [L for L in sub(l * l) if gcd(*L[0], L[1][1]) == 1]
        assert (l + 1) ** 2 == len(cyclic) + (l + 1) and len(cyclic) == l * (l + 1) != len(sub(l * l))


def am10_1():
    """Rank one on ℙ¹: stabilizer 𝔽_q× and the degree test for σ on the test scheme only."""
    # Rank one on P^1 over F = F_{q^m}: L = O(d) glued by c*t^d, legs 0 (order +1) and infinity (order -1).
    # F^x is cyclic of order N = q^m-1. Write scalars additively, so sigma multiplies them by q.
    for q, m in ((2, 1), (2, 4), (3, 1), (3, 3), (4, 2), (5, 2)):
        N = q ** m - 1
        move = [(q - 1) * a % N for a in range(N)]              # an automorphism a changes the comparison c by sigma(a)/a
        stabilizer, classes = move.count(0), N // len(set(move))
        assert stabilizer == classes == q - 1                   # stabilizer F_q^x for every m, weighted count 1
        M = q ** (m * (q - 1)) - 1                              # over the extension of degree q-1 all classes become one
        assert all(M // N * c % (q - 1) == 0 for c in range(N))
        # Wrong version: close with L in place of sigma*L. Then all scalars stabilize and no finite bound holds.
        unmoved = [(1 - 1) * a % N for a in range(N)]
        assert unmoved.count(0) == N and (N == q - 1) == (m == 1)
    def pull(monomial, q, s):                                   # Frobenius on scalars, t goes to t^s
        c, d = monomial; return q * c, s * d
    def closes(d, orders, q, s): return d + sum(orders) == pull((0, d), q, s)[1]   # degrees of L(D) and of the pullback
    R = range(-30, 31)
    for q in (2, 3, 4, 5):
        assert all(closes(d, (1, -1), q, 1) for d in R)         # sigma = id x Frob_S: balanced legs, one class per degree
        assert not any(closes(d, (1,), q, 1) for d in R)        # a single upward step never closes
        # Wrong version: Frobenius on the curve as well. Degree d becomes qd and only d = 0 survives with balanced legs.
        assert [d for d in R if closes(d, (1, -1), q, q)] == [0]
    assert [d for d in R if closes(d, (1,), 2, 2)] == [1]       # and for q = 2 a single step would close, O(1) to O(2)


def am15_1():
    """σ-conjugation: integral changes keep the relative position, rational ones only the order."""
    import random
    # Laurent polynomials over F_4 = {0,1,w,w+1}, coded 0..3, as dicts exponent -> coefficient. Here q = 2 and squaring swaps 2 and 3.
    MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    def add(f, g): return {k: c for k in f.keys() | g.keys() if (c := f.get(k, 0) ^ g.get(k, 0))}
    def mul(f, g):
        r = {}
        for i, x in f.items():
            for j, y in g.items(): r = add(r, {i + j: MUL[x][y]})
        return r
    def dot(A, B): return [[add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])) for j in (0, 1)] for i in (0, 1)]
    def order(A): return min(add(mul(A[0][0], A[1][1]), mul(A[0][1], A[1][0])))       # z-order of the determinant
    def kind(A): m = min(k for r in A for f in r for k in f); return order(A) - m, m  # relative position
    def sigma(A, s): return [[{s * k: MUL[c][c] for k, c in f.items()} for f in r] for r in A]    # s = 1 fixes z
    def change(b, g, inverse, s=1): return dot(dot(inverse, b), sigma(g, s))
    one, z, up, low = {0: 1}, {1: 1}, lambda f: [[{0: 1}, f], [{}, {0: 1}]], lambda f: [[{0: 1}, {}], [f, {0: 1}]]
    random.seed(20)
    def poly(): return {k: c for k in range(3) if (c := random.randrange(4))}
    for _ in range(60):                                       # integral base change keeps the relative position
        e, f, h = poly(), poly(), poly()
        g, ginv = dot(dot(up(e), low(f)), up(h)), dot(dot(up(h), low(f)), up(e))
        b = [[{random.randrange(3): 1}, poly()], [{}, {random.randrange(3): 2}]]
        assert kind(change(b, g, ginv)) == kind(b) and dot(g, dot(change(b, g, ginv), sigma(b, 1))) == dot(b, sigma(dot(g, b), 1))   # the same Frobenius, read in the basis eg
    g, ginv, b = [[z, {}], [{}, one]], [[{-1: 1}, {}], [{}, one]], [[one, one], [{}, z]]
    assert kind(b) == (1, 0) and kind(change(b, g, ginv)) == (2, -1)                  # a rational change keeps only the order
    assert order(b) == order(change(b, g, ginv)) == 1 != order(change(b, g, ginv, s=2))   # wrong version: z goes to z^2


def contrast_dimensions():
    """Contrast. Parameters, orbits, stacks, coarse spaces and virtual dimensions of seven moduli problems. No two columns agree in every row."""
    from fractions import Fraction
    from itertools import combinations
    def rank(rows):
        rows, n = [[Fraction(x) for x in r] for r in rows], 0
        for c in range(len(rows[0]) if rows else 0):
            p = next((i for i in range(n, len(rows)) if rows[i][c]), None)
            if p is None: continue
            rows[n], rows[p] = rows[p], rows[n]
            for i in range(n + 1, len(rows)):
                f = rows[i][c] / rows[n][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[n])]
            n += 1
        return n
    # infinitesimal action of gl_2 on binary sextics with the twist by det², one row per matrix unit; f[i] is the coefficient of x^i z^(6-i)
    def sextic(f):
        d = [i * f[i] for i in range(7)], [(6 - i) * f[i] for i in range(7)]
        xdz = [0] + [(6 - i) * f[i] for i in range(6)]; zdx = [i * f[i] for i in range(1, 7)] + [0]
        return [[2 * a - b for a, b in zip(f, d[0])], [2 * a - b for a, b in zip(f, d[1])], [-a for a in xdz], [-a for a in zdx]]
    curve = lambda a, b: [[4 * a, 6 * b]]
    genus_two = [sextic(f) for f in ([-1, 0, 0, 0, 0, 0, 1], [0, -1, 0, 0, 0, 1, 0], [1, 0, 0, 1, 0, 0, 1])]
    assert all(rank(m) == 4 for m in genus_two)                              # finite stabilizers at smooth curves
    assert rank(curve(1, 0)) == rank(curve(0, 1)) == rank(curve(1, 1)) == 1
    chi = lambda rk, g: rk * rk * (1 - g)                                    # Euler characteristic of End E on a genus g curve
    h0, h1 = 1, 1 - chi(2, 2)                                                # a stable bundle has scalar endomorphisms only
    table = {                       # one object, parameters, largest orbit, stack, coarse space, virtual
        'MD08': (1, 2, 1, 2 - 1, 1, 2 - 1),
        'MD07': (1, 7, 4, 7 - 4, 3, 7 - 4),
        'MD12': (3, None, None, -chi(2, 2), h1, h1 - h0),
        'ST18': (1, 1, 1, 1 - 1, 0, 1 - 1),
        'ST21': (2, 0, 0, 0 - 4, 0, 0 - 4),
        'MD02': (0, 2, 0, 2, 2, 2),
        'DC01': (0, None, None, 0, 0, 1 - 1 - 1),
    }
    assert table['MD12'][3:] == (4, 5, 4) and table['MD07'][3:] == (3, 3, 3)
    for i, j in combinations(range(6), 2):
        assert any(None not in (r[i], r[j]) and r[i] != r[j] for r in table.values()), (i, j)
    # a stack of dimension d has about q^d points when each one counts with weight 1/|Aut|
    degree = lambda count: round(max((q for q in range(-9, 9)), key=lambda e: -abs(count(10 ** 9) / Fraction(10 ** 9) ** e - 1)))
    gl2 = lambda q: (q * q - 1) * (q * q - q)
    assert degree(lambda q: Fraction(q * q - q, q - 1)) == table['MD08'][3]
    assert degree(lambda q: Fraction(1, gl2(q))) == table['ST21'][3] and degree(lambda q: Fraction(q, q - 1)) == table['ST18'][3]


def contrast_stabilizers():
    """Contrast. Elliptic curves over small prime fields: classes, j-values and the count weighted by automorphisms are three numbers."""
    from fractions import Fraction
    for p in (5, 7, 11, 13, 17, 19, 23):
        smooth = {(a, b) for a in range(p) for b in range(p) if (4 * a ** 3 + 27 * b * b) % p}
        act = lambda u, c: (u ** 4 * c[0] % p, u ** 6 * c[1] % p)
        left, weighted, stabilizers = set(smooth), Fraction(0), set()
        classes = 0
        while left:
            c = min(left); orbit = {act(u, c) for u in range(1, p)}; aut = sum(act(u, c) == c for u in range(1, p))
            assert len(orbit) * aut == p - 1
            left -= orbit; classes += 1; weighted += Fraction(1, aut); stabilizers.add(aut)
        j = {1728 * 4 * a ** 3 * pow(4 * a ** 3 + 27 * b * b, -1, p) % p for a, b in smooth}
        assert classes == 2 * p + {1: 6, 5: 2, 7: 4, 11: 0}[p % 12] and len(j) == p == weighted
        assert stabilizers == {2} | ({4} if p % 4 == 1 else set()) | ({6} if p % 3 == 1 else set())


def contrast_basechange():
    """Contrast. The Weierstrass family y² = x³ + t has a cuspidal fiber at t = 0. After t = s⁶ its general fiber extends to a smooth curve."""
    from fractions import Fraction
    disc = lambda a, b: -16 * (4 * a ** 3 + 27 * b * b)
    for s in (Fraction(1, 2), Fraction(3), Fraction(-5, 7)):
        t = s ** 6
        for X, Y in ((Fraction(2), Fraction(3)), (Fraction(0), Fraction(1)), (Fraction(-1), Fraction(0))):
            assert Y ** 2 == X ** 3 + 1 and (s ** 3 * Y) ** 2 == (s ** 2 * X) ** 3 + t
        assert disc(0, t) == s ** 12 * disc(0, 1)
    assert disc(0, 0) == 0 and disc(0, 1) == -432                 # the old fiber is singular, the new one is not
    # no smaller base change works: over t = s^e the scaling u with u^4 a, u^6 b needs 6 | e
    assert [e for e in range(1, 13) if e % 6 == 0] == [e for e in range(1, 13) if any(6 * v == e for v in range(1, 13))]
