"""Exact examples for the packet R08, operators, dynamics and absolute families.

Each function belongs to the review in its name. It recomputes a Check or a corrected sentence
and shows that a tempting wrong version fails. Finite computations only. They prove nothing about
infinite cases beyond the argument given in the review.
"""


def nq02_1():
    """A free rotation has one irreducible per orbit, a reflection has more."""
    # Irreducibles of the crossed product C[X] x| Z/n = dimension of its center.
    # Basis d_x u_g with u_g d_y u_g* = d_{g.y}, so (d_x u_g)(d_y u_h) = d_x u_{g+h} if x = g.y, else 0.
    def irreducibles(X, n, act):
        B = [(x, g) for x in X for g in range(n)]
        mul = lambda a, b: (a[0], (a[1]+b[1]) % n) if a[0] == act(a[1], b[0]) else None
        par = {b: b for b in B + [None]}          # None stands for a coefficient that must vanish
        def root(b):
            while par[b] != b: b = par[b]
            return b
        for b in B:                               # z b = b z, compared at each basis element p
            for p in B:
                left = [c for c in B if mul(c, b) == p]; right = [c for c in B if mul(b, c) == p]
                assert len(left) < 2 and len(right) < 2
                par[root(left[0] if left else None)] = root(right[0] if right else None)
        return len({root(b) for b in B} - {root(None)})
    def orbits(X, n, act): return len({frozenset(act(g, x) for g in range(n)) for x in X})
    hexagon = range(6)
    rotation = lambda g, x: (x + 2*g) % 6         # Z/3, free
    reflection = lambda g, x: -x % 6 if g else x  # Z/2, fixes 0 and 3
    assert irreducibles(hexagon, 3, rotation) == orbits(hexagon, 3, rotation) == 2
    assert 2 * 3**2 == 6 * 3                      # two blocks of size n = 3 fill the algebra
    # Tempting wrong version: the quotient space gives the Morita class for every action.
    assert irreducibles(hexagon, 2, reflection) == 6 != orbits(hexagon, 2, reflection) == 4


def nq03_1():
    """Restriction of a chain state is a partial trace, and matching neighbors need not extend to a state."""
    # States of a spin-1/2 chain restrict by partial trace. Matching neighbors do not yet make a state.
    from fractions import Fraction as F
    def kron(a, b): return [[x*y for x in r for y in s] for r in a for s in b]
    def mul(a, b): return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]
    def add(a, b, s=1): return [[x + s*y for x, y in zip(r, t)] for r, t in zip(a, b)]
    def tr(a): return sum(a[i][i] for i in range(len(a)))
    def one(n, c=1): return [[F(c*(i == j)) for j in range(n)] for i in range(n)]
    def drop_last(r):                             # partial trace over the last site
        return [[r[2*i][2*j] + r[2*i+1][2*j+1] for j in range(len(r)//2)] for i in range(len(r)//2)]
    def drop_first(r):
        n = len(r)//2; return [[r[i][j] + r[n+i][n+j] for j in range(n)] for i in range(n)]
    v = [[F((i*i + i*j + 2*j) % 5 - 1) for j in range(8)] for i in range(8)]
    rho = mul(v, list(zip(*v))); rho = [[x/tr(rho) for x in r] for r in rho]      # a state on three sites
    units = [[[F((r, c) == (i, j)) for c in range(4)] for r in range(4)] for i in range(4) for j in range(4)]
    agree = lambda r: all(tr(mul(rho, kron(a, one(2)))) == tr(mul(r, a)) for a in units)
    assert agree(drop_last(rho)) and not agree(drop_first(rho))  # the traced site is the one where 1 was inserted
    P = [[F(0)]*4, [F(0), F(1, 2), F(-1, 2), F(0)], [F(0), F(-1, 2), F(1, 2), F(0)], [F(0)]*4]     # singlet
    assert drop_last(P) == drop_first(P) == one(2, F(1, 2))      # P on sites 12 and P on 23 agree on site 2
    H = add(kron(P, one(2)), kron(one(2), P))
    cubic = mul(mul(H, add(H, one(8, F(1, 2)), -1)), add(H, one(8, F(3, 2)), -1))
    assert not any(x for r in cubic for x in r)                  # eigenvalues of H lie in {0, 1/2, 3/2}
    # Tempting wrong version: P on 12 and P on 23 come from a state. Its expectation of H would be 2.
    assert tr(mul(P, P)) + tr(mul(P, P)) == 2 > F(3, 2)


def nq08_1():
    """The index map vanishes for the product of commutators and not for the Klein bottle word."""
    # Boundary word of a polygon -> graph, index map on K_1 and K-groups of the preimage in the Toeplitz algebra.
    from math import gcd
    def surface(word):                            # "abAB" means a b a^-1 b^-1
        n = len(word); par = list(range(n))
        def root(x):
            while par[x] != x: x = par[x]
            return x
        ends = {}
        for i, c in enumerate(word):
            e = (i, (i+1) % n) if c.islower() else ((i+1) % n, i)
            for p, q in zip(ends.setdefault(c.lower(), e), e): par[root(p)] = root(q)
        vertices = len({root(i) for i in range(n)}); edges = len(ends)
        winding = [word.count(c) - word.count(c.upper()) for c in ends]     # of the pulled back circle maps
        d = 0
        for w in winding: d = gcd(d, w)
        b1 = edges - vertices + 1                 # K_1 of C(graph) is Z^b1, the index map has image dZ
        return vertices, edges, d, dict(K0=2 if d == 0 else 1, torsion=d if d > 1 else 1, K1=b1 - (d > 0))
    for g in range(1, 6):
        word = "".join(x + y + x.upper() + y.upper() for x, y in zip("acegi"[:g], "bdfhj"[:g]))
        vertices, edges, d, K = surface(word)
        assert (vertices, edges, d) == (1, 2*g, 0)               # wedge of 2g circles, index map zero
        assert K == dict(K0=2, torsion=1, K1=2*g)                # the K-groups of the classical surface
    # Tempting wrong version: any gluing in pairs gives a zero index map. One reversed edge breaks it.
    assert surface("abAb") == (1, 2, 2, dict(K0=1, torsion=2, K1=1))         # Klein bottle


def nq11_1():
    """The return rotation depends on the transverse circle."""
    # Lines y = alpha x + c on the two-torus, alpha = sqrt(2), numbers a + b sqrt(2) as pairs of fractions.
    from fractions import Fraction as F
    add = lambda x, y, s=1: (x[0] + s*y[0], x[1] + s*y[1])
    mul = lambda x, y: (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    def inv(x): n = x[0]**2 - 2*x[1]**2; return (x[0]/n, -x[1]/n)
    integer = lambda x: x[1] == 0 and x[0].denominator == 1
    zero, one, alpha, c = (F(0), F(0)), (F(1), F(0)), (F(0), F(1)), (F(1, 7), F(0))
    height = lambda x: add(mul(alpha, x), c)                    # the leaf through (0, c)
    on_x0 = add(height(one), c, -1)                             # from (0, c) to (1, c + alpha)
    foot = mul(add(zero, c, -1), inv(alpha))                    # the leaf meets y = 0 here
    on_y0 = add(mul(add(one, c, -1), inv(alpha)), foot, -1)     # and y = 1 there
    assert height(foot) == zero and on_x0 == alpha and on_y0 == inv(alpha)
    # Tempting wrong version: every transverse circle returns through alpha turns, up to sign and modulo 1.
    assert not integer(add(on_y0, alpha, -1)) and not integer(add(on_y0, alpha))
    def member(x, t):                                           # is x in Z + Z t ?
        n = x[1]/t[1]; return n.denominator == 1 and (x[0] - n*t[0]).denominator == 1
    assert not member(on_y0, alpha)                             # the trace groups Z + Z alpha and Z + Z/alpha differ
    assert all(member(mul(on_y0, x), on_y0) for x in (one, alpha))            # and are proportional
    assert all(member(mul(alpha, x), alpha) for x in (one, on_y0))
    # The mode exp(2 pi i (m x + n y)) is constant on leaves iff m + n alpha = 0, for irrational slope only m = n = 0.
    R = range(-20, 21)
    assert [(m, n) for m in R for n in R if add((F(m), F(0)), mul(alpha, (F(n), F(0)))) == zero] == [(0, 0)]
    assert (1, -2) in [(m, n) for m in R for n in R if m + n*F(1, 2) == 0]    # slope 1/2 has invariant functions


def nq12_1():
    """A Penrose patch has no period, the same rhombi without matching rules can have one."""
    # Exact patches in Z[zeta], zeta = exp(2 pi i/5): a Penrose patch and a periodic tiling by the same rhombi.
    import cmath, collections, itertools
    val = lambda p: sum(c*cmath.exp(2j*cmath.pi*k/5) for k, c in enumerate(p))
    add = lambda p, q, s=1: tuple(a + s*b for a, b in zip(p, q))
    up = lambda p: (-p[3], p[0]-p[3], p[1]-p[3], p[2]-p[3])     # times zeta
    down = lambda p: (p[1]-p[0], p[2]-p[0], p[3]-p[0], -p[0])   # times 1/zeta
    cut = lambda X, Y: add(X, add(up(add(Y, X, -1)), down(add(Y, X, -1))))    # X + (Y-X)/phi, 1/phi = zeta + 1/zeta
    o, a, b, c = (0,)*4, (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0); ray = [a]; L = range(-20, 21)
    for k in range(10): ray.append(tuple(-x for x in down(down(ray[-1]))))    # exp(pi i/5) = -1/zeta^2
    T = [(0, o) + tuple(ray[k:k+2])[::(-1)**k] for k in range(10)]            # ten half rhombi
    for _ in range(6):                                                        # six inflations
        T = [s for t, A, B, C in T for P, Q, S in [(cut(A, B), cut(B, A), cut(B, C))]
             for s in ([(0, C, P, B), (1, P, C, A)] if t == 0 else [(1, S, C, A), (1, Q, S, B), (0, S, Q, A)])]
    size = ((5**.5 - 1)/2)**6; sides = collections.Counter(frozenset(e) for t in T for e in itertools.combinations(t[1:], 2))
    assert {n for e, n in sides.items() if all(abs(val(p)) < 15*size for p in e)} == {2}       # an edge to edge tiling
    move = lambda t, v: (t[0],) + tuple(add(p, v) for p in t[1:])
    def translations(tiles, size):      # up to about 11 edges: how many carry the central tile to a tile, how many the core
        pos = lambda t: abs(sum(map(val, t[1:])))/(len(t) - 1)/size
        core = [t for t in tiles if pos(t) < 3]; base = min(core, key=pos)
        vs = [v for t in tiles if pos(t) < 11 for v in [add(t[1], base[1], -1)] if any(v) and move(base, v) == t]
        return len(vs), sum(all(move(t, v) in tiles for t in core) for v in vs)
    found, kept = translations(set(T), size); assert found > 20 and kept == 0                  # equal tiles recur, no period
    # Tempting wrong version: the two rhombi alone exclude periods. Two thick and one thin rhombus fill a hexagon.
    cell = [(0, p, add(p, x), add(add(p, x), y), add(p, y)) for p, x, y in ((o, a, b), (b, a, c), (o, b, c))]
    found, kept = translations({move(t, (-n, m, m+n, 0)) for t in cell for m in L for n in L}, 1); assert found == kept > 50


def nq13_1():
    """Covariance needs the inverse in the regular representation."""
    # Regular covariant representation of functions on X = {0,1,2} on l2(G x X), G a group of permutations of X.
    from itertools import permutations
    X = range(3); e = (0, 1, 2)
    mul = lambda g, h: tuple(g[h[i]] for i in X)
    inv = lambda g: tuple(g.index(i) for i in X)
    alpha = lambda g, a: tuple(a[inv(g)[x]] for x in X)         # (alpha_g a)(x) = a(g^-1 x)
    # operators as dictionaries: basis vector -> (basis vector, factor)
    def good(a, G): return {(h, x): ((h, x), alpha(inv(h), a)[x]) for h in G for x in X}
    def bad(a, G): return {(h, x): ((h, x), alpha(h, a)[x]) for h in G for x in X}
    def u(g, G): return {(h, x): ((mul(g, h), x), 1) for h in G for x in X}
    def dot(S, T): return {b: (S[c][0], S[c][1]*f) for b, (c, f) in T.items()}
    a, b = (1, 4, 7), (5, 4, 3)
    def covariant(pi, G): return all(dot(dot(u(g, G), pi(a, G)), u(inv(g), G)) == pi(alpha(g, a), G) for g in G)
    C2, S3 = [e, (1, 0, 2)], list(permutations(X))
    assert covariant(good, C2) and covariant(good, S3)          # u_g a u_g* = alpha_g(a)
    for g in S3:
        for h in S3:                                            # (a u_g)(b u_h) = a alpha_g(b) u_gh
            ab = tuple(p*q for p, q in zip(a, alpha(g, b)))
            left = dot(dot(good(a, S3), u(g, S3)), dot(good(b, S3), u(h, S3)))
            assert left == dot(good(ab, S3), u(mul(g, h), S3))
    coeff = {g: (i + 1, i*i, 7*i + 2) for i, g in enumerate(S3)}
    blocks = [dot(good(coeff[g], S3), u(g, S3)) for g in S3]    # E of the sum of coeff_g u_g is coeff_e
    assert tuple(sum(t[e, x][1] for t in blocks if t[e, x][0] == (e, x)) for x in X) == coeff[e]
    # Tempting wrong version: alpha_h in place of alpha_{h^-1}. The group C2 does not notice it, S3 does.
    assert covariant(bad, C2) and not covariant(bad, S3)


def nq05_1():
    """Quantum four-torus: six entries, integral shifts invisible, half-integral shifts visible, second
    trace, mode count R⁴."""
    from fractions import Fraction as F
    from itertools import product, combinations
    D=range(4); V=list(product((-1,0,2),repeat=4))[::5]; e=[tuple(int(i==j) for i in D) for j in D]
    def skew(x):                                    # the entries above the diagonal fix the skew matrix
        T=[[F(0)]*4 for _ in D]
        for (j,k),v in zip(combinations(D,2),x): T[j][k]=F(v); T[k][j]=-F(v)
        return T
    def c(T,m,n): return sum(T[k][j]*m[k]*n[j] for k in D for j in range(k))   # U^m U^n = exp(2 pi i c) U^(m+n)
    add=lambda m,n: tuple(a+b for a,b in zip(m,n)); neg=lambda m: tuple(-a for a in m)
    x=[F(1,3),F(2,5),F(-3,7),F(1,2),F(5,8),F(-1,9)]; T=skew(x)
    assert len(list(combinations(D,2)))==len(x)==6                             # six entries for d = 4
    assert all(c(T,e[j],e[k])-c(T,e[k],e[j])==T[j][k] for j in D for k in D)   # Uj Uk = exp(2 pi i T_jk) Uk Uj
    assert all(c(T,a,b)+c(T,add(a,b),g)==c(T,b,g)+c(T,a,add(b,g)) for a in V for b in V for g in V[::4])
    assert all(c(T,m,neg(m))==c(T,neg(m),m) for m in V)                        # the coefficient at zero is a trace
    same=lambda S: all((c(S,a,b)-c(T,a,b)).denominator==1 for a in V for b in V)
    assert same(skew([a+b for a,b in zip(x,(2,-1,0,3,1,-4))]))                 # integral skew shifts are invisible
    assert not same(skew([x[0]+F(1,2)]+x[1:]))                                 # half integral shifts are not
    central=lambda S,m: all((c(S,m,g)-c(S,g,m)).denominator==1 for g in e)
    assert central(skew([F(1,3),0,0,0,0,0]),(3,0,0,0))   # "the trace state is unique" fails: a second one is supported on U1^3
    def modes(R):                                   # number of n in Z^4 with |n| <= R
        N=[1]+[0]*R*R
        for _ in D: N=[N[s]+2*sum(N[s-k*k] for k in range(1,R+1) if k*k<=s) for s in range(R*R+1)]
        return sum(N)
    for R in range(4,17,2): assert (R+1)**4<=modes(R)<=(2*R+1)**4 and modes(R)<R**6   # exponent 4, not the six entries


def nq06_1():
    """Weyl matrices at α = p/q: orientation of the relation, second trace, (U+V)ⁿ = Uⁿ+Vⁿ only at order n,
    and trace groups of √2 and 1/√2."""
    from itertools import product
    # q x q matrices over Z[w], w a primitive q-th root of unity, q prime. An entry lists q integers and is 0 iff they are equal.
    def mono(q,f): return [[[int(f(i,j)==t) for t in range(q)] for j in range(q)] for i in range(q)]
    def mul(A,B):
        q=len(A); C=[[[0]*q for _ in A] for _ in A]
        for i,k,s in product(range(q),repeat=3):
            if A[i][k][s]:
                for j,t in product(range(q),repeat=2): C[i][j][(s+t)%q]+=A[i][k][s]*B[k][j][t]
        return C
    def add(A,B): return [[[x+y for x,y in zip(a,b)] for a,b in zip(r,s)] for r,s in zip(A,B)]
    def power(A,n): return A if n==1 else mul(power(A,n-1),A)
    def times(A,p): return [[a[-p%len(a):]+a[:-p%len(a)] for a in r] for r in A]                # multiply by w^p
    def same(A,B): return all(len({x-y for x,y in zip(a,b)})==1 for r,s in zip(A,B) for a,b in zip(r,s))
    def trace_is_zero(A): return len({sum(c) for c in zip(*(A[i][i] for i in range(len(A))))})==1
    def weyl(p,q): return mono(q,lambda i,j: -p*j%q if i==j else None), mono(q,lambda i,j: 0 if i==(j+1)%q else None)
    for p,q in ((1,3),(2,5),(3,7)):                                                             # alpha = p/q
        U,V=weyl(p,q); Uq=power(U,q); W=mul(V,U)
        assert same(W,times(mul(U,V),p)) and not same(mul(U,V),times(W,p))                      # V U = exp(2 pi i alpha) U V
        assert same(mul(V,Uq),mul(Uq,V)) and not trace_is_zero(Uq)      # rational alpha: U^q is central, a second trace sees it
        assert all(trace_is_zero(mul(power(U,m),power(V,n))) for m in range(1,q) for n in range(1,q))
        V2=add(V,V); assert same(power(add(U,V2),q),add(Uq,power(V2,q)))   # (U+V)^q = U^q+V^q when the phase has order q, here for 2V
    for p,q,n in ((1,7,5),(1,5,3),(2,5,4)):                             # the identity breaks at every other order
        U,V=weyl(p,q); assert not same(power(add(U,V),n),add(power(U,n),power(V,n)))
    A,B=({(2*m,k*n) for m in range(-9,10) for n in range(-9,10)} for k in (2,1))   # x+y*r2 as (2x,2y): Z+Z*alpha, Z+Z*beta
    assert A!=B and {(2*y,x) for x,y in B}==A   # alpha = r2, beta = 1/r2: trace groups differ, r2 times the second is the first


def nq07_1():
    """Moyal product: associative and translation invariant for a constant form, neither for x ∂x∧∂p."""
    from fractions import Fraction as F
    from math import comb, factorial, perm
    from itertools import product
    # Polynomials in x, p, h as {(i,j,s): c}, h = i theta/2. Moyal product: sum over n of (h^n/n!) P^n(f,g), P = d_x f d_p g - d_p f d_x g.
    # With twist=1 the same exponential formula uses the nonconstant tensor x dx^dp.
    def star(f,g,twist=0):
        R={}
        for ((a,b,s),c),((d,e,t),k) in product(f.items(),g.items()):
            for n in range(a+b+1):
                for l in range(n+1):                       # l derivatives in p on f and in x on g
                    v=c*k*F((-1)**l*comb(n,l)*perm(a,n-l)*perm(b,l)*perm(d,l)*perm(e,n-l),factorial(n))
                    key=(a+d-n+n*twist,b+e-n,s+t+n)
                    if v: R[key]=R.get(key,0)+v
        return {m:v for m,v in R.items() if v}
    def shift(f,u,v):                                      # translation x -> x+u, p -> p+v
        R={}
        for (a,b,s),c in f.items():
            for i,j in product(range(a+1),range(b+1)): R[i,j,s]=R.get((i,j,s),0)+c*comb(a,i)*comb(b,j)*u**(a-i)*v**(b-j)
        return {m:c for m,c in R.items() if c}
    x,p={(1,0,0):F(1)},{(0,1,0):F(1)}; M=[{(i,j,0):F(1),(1,1,0):F(2)} for i in range(4) for j in range(3)]
    assert star(x,p)=={(1,1,0):1,(0,0,1):1} and star(p,x)=={(1,1,0):1,(0,0,1):-1}      # commutator 2h = i theta
    assert all(star(star(f,g),k)==star(f,star(g,k)) for f in M for g in M[::2] for k in M[::3])
    assert all(shift(star(f,g),2,-3)==star(shift(f,2,-3),shift(g,2,-3)) for f in M for g in M)
    assert star(star(p,p,1),x,1)!=star(p,star(p,x,1),1)                                # not associative
    assert shift(star(x,p,1),1,0)!=star(shift(x,1,0),shift(p,1,0),1)                   # translations do not preserve it


def nq09_1():
    """Toric spheres: commutation phase 2πiΘ, the sphere relation needs a skew matrix, Dirac count of
    exponent 2r−1."""
    from fractions import Fraction as F
    from itertools import product
    from math import comb
    # Monomials z^m zbar^n on the unit sphere of C^r have weight m-n. Their twisted product has phase exp(pi i a^T T b).
    def phase(T,a,b): return sum(x*T[j][k]*y for j,x in enumerate(a) for k,y in enumerate(b))%2
    def unit(r,j,s=1): return tuple(s*(i==j) for i in range(r))
    def commutation(T,j,k): u,v=unit(len(T),j),unit(len(T),k); return (phase(T,u,v)-phase(T,v,u))%2
    def relation_survives(T): r=len(T); return all(phase(T,unit(r,j,-1),unit(r,j))==0 for j in range(r))   # zj* zj = |zj|^2
    add=lambda a,b: tuple(x+y for x,y in zip(a,b)); W=list(product((-2,0,1),repeat=3))
    T=[[F(0),F(1,3),F(-2,5)],[F(-1,3),F(0),F(3,7)],[F(2,5),F(-3,7),F(0)]]
    assert all(commutation(T,j,k)==2*T[j][k]%2 for j in range(3) for k in range(3))      # zj zk = exp(2 pi i T_jk) zk zj
    assert all((phase(T,a,b)+phase(T,add(a,b),c)-phase(T,b,c)-phase(T,a,add(b,c)))%2==0 for a in W for b in W for c in W[::4])
    assert relation_survives(T) and not relation_survives([[F(1,3),F(1,3)],[F(-1,3),F(0)]])   # the matrix has to be skew
    def dirac_s3(K):      # S^3 = SU(2): on V_j x V_j x C^2 the Dirac operator is 4 S.J + 3/2, count |eigenvalue| <= K+3/2
        N=0
        for k,s in product(range(2*K+4),(F(1,2),F(-1,2))):
            j=F(k,2); l=j+s                                   # l = total spin of V_j x C^2, 4 S.J = 2(l(l+1)-j(j+1)-3/4)
            if l>=0 and abs(2*(l*(l+1)-j*(j+1)-F(3,4))+F(3,2))<=K+F(3,2): N+=int(2*l+1)*(k+1)
        return N
    count=lambda n,K: 2*2**(n//2)*comb(n+K,n)                 # round S^n: +-(n/2+k) has multiplicity 2^[n/2] C(n+k-1,k)
    assert all(dirac_s3(K)==count(3,K) for K in range(12))
    for r in range(2,6):                                      # exponent 2r-1, neither the torus rank r nor 2r = dim C^r
        grows=lambda e: F(count(2*r-1,4000),count(2*r-1,2000))/2**e
        assert abs(grows(2*r-1)-1)<F(1,50) and grows(r)>F(3,2) and grows(2*r)<F(2,3)


def nq10_1():
    """A bounded first commutator without smoothness, no deformation from a circle action, center of the
    twisted S⁴."""
    from fractions import Fraction as F
    from itertools import product
    # 1. Bounded [D,a] on a circle of length one, sampled at N points: a(x) = distance from x to 0
    def quotient(f): N=len(f); return [N*(f[(j+1)%N]-f[j]) for j in range(N)]
    for N in (8,64,512):
        a=[F(min(j,N-j),N) for j in range(N)]; b=quotient(a)
        assert max(map(abs,b))==1                    # the first commutator stays bounded
        assert max(map(abs,quotient(b)))==2*N        # the second does not, so "bounded [D,a] means smooth" is false
    # 2. Twist of weights a, b in Z^r by exp(2 pi i a^T M b). Coboundaries never change the ratio s(a,b)/s(b,a).
    def ratio(M,a,b): return sum(x*(M[j][k]-M[k][j])*y for j,x in enumerate(a) for k,y in enumerate(b))%1
    def deforms(M): B=list(product(range(-2,3),repeat=len(M))); return any(ratio(M,a,b) for a in B for b in B)
    assert not any(deforms([[F(n,12)]]) for n in range(24))               # a circle action deforms nothing
    assert deforms([[0,F(1,3)],[0,0]]) and not deforms([[0,1],[0,0]])     # rank two does, for a nonintegral matrix
    # 3. S^4 in C^2 x R with theta = 1/2: weights z1 (1,0), z2 (0,1), x (0,0)
    M=[[0,F(1,2)],[0,0]]; central=lambda a: not any(ratio(M,a,b) for b in ((1,0),(0,1)))
    assert central((0,0)) and not central((1,0)) and not central((0,1))   # the real coordinate stays central
    assert central((2,0))                                                 # so does z1^2, although its weight is not zero


def nq16_1():
    """The displayed three-form is definite with stabilizer of dimension 14, one wrong sign gives the split
    form."""
    from fractions import Fraction as F
    from itertools import combinations as C
    R=range(1,8)
    def sign(p): return 0 if len(set(p))<len(p) else (-1)**sum(a>b for a,b in C(p,2))
    def at(f,*t): return f.get(tuple(sorted(t)),0)*sign(t)
    def rest(s,t): return tuple(k for k in R if k not in s+t)
    def metric(f):              # g(i,j) vol = (i_i f ^ i_j f ^ f)/6, definite exactly for the forms equivalent to the compact model
        return [[sum(F(at(f,i,*s)*at(f,j,*t)*at(f,*rest(s,t))*sign(s+t+rest(s,t)),6)
                     for s in C(R,2) for t in C(R,2) if not set(s)&set(t)) for j in R] for i in R]
    def rank(M):
        M=[list(map(F,r)) for r in M]; n=0
        for c in range(len(M[0])):
            p=next((i for i in range(n,len(M)) if M[i][c]),None)
            if p is not None:
                M[n],M[p]=M[p],M[n]; q=M[n]
                M[n+1:]=[[x-r[c]/q[c]*y for x,y in zip(r,q)] if r[c] else r for r in M[n+1:]]; n+=1
        return n
    def stabilizer(f):          # dimension of the X in gl_7 with f(X.,.,.)+f(.,X.,.)+f(.,.,X.) = 0
        return 49-rank([[(b==i)*at(f,a,j,k)+(b==j)*at(f,i,a,k)+(b==k)*at(f,i,j,a) for a in R for b in R] for i,j,k in C(R,3)])
    diag=lambda *d: [[d[i]*(i==j) for j in range(7)] for i in range(7)]
    phi={(1,2,3):1,(1,4,5):1,(1,6,7):1,(2,4,6):1,(2,5,7):-1,(3,4,7):-1,(3,5,6):-1}
    assert metric(phi)==diag(*[1]*7) and stabilizer(phi)==14            # compact G2 for the flat metric
    wrong=dict(phi); wrong[3,5,6]=1                                     # one wrong sign gives the split form
    assert metric(wrong)==diag(1,1,-1,1,-1,-1,1) and stabilizer(wrong)==14   # and dimension 14 alone does not notice


def nq14_1():
    """Coefficients of the two-dimensional module satisfy the relations of SU_q(2) and ad − q·bc = 1, and
    the Haar state is a trace only at q = 1."""
    from fractions import Fraction as Q
    mul=lambda A,B: [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
    kron=lambda A,B: [[x*y for x in r for y in s] for r in A for s in B]
    add=lambda A,B: [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]
    I=[[1,0],[0,1]]
    def words(q):                       # all words of length <= 4 in E, F, K acting on V⊗V, V the 2-dimensional module of NQ20
        E,F,K,L=[[0,1],[0,0]],[[0,0],[1,0]],[[q,0],[0,1/q]],[[1/q,0],[0,q]]
        gens=[(add(kron(E,I),kron(K,E)),0),(add(kron(F,L),kron(I,F)),0),(kron(K,K),1)]      # coproduct of NQ20 and counit
        level=out=[(kron(I,I),1)]
        for _ in range(4): level=[(mul(M,G),e*f) for M,e in level for G,f in gens]; out=out+level
        return out
    u=lambda M,i,j,k,l: M[2*i+k][2*j+l]                    # value of the product of coefficients u_ij u_kl on a word
    def relations(q,W): return all(u(M,0,0,1,0)==q*u(M,1,0,0,0) and u(M,0,1,1,0)==u(M,1,0,0,1) for M,e in W)   # ac = q ca, bc = cb
    def det(t,W): return all(u(M,0,0,1,1)-t*u(M,0,1,1,0)==e for M,e in W)       # ad - t bc = 1, with b = -q c* and d = a*
    for q in (Q(1,2),Q(3,5),Q(1)):
        W=words(q); w=[0,1,-q,0]; n=1+q*q                  # w = v0⊗v1 - q v1⊗v0 is invariant
        assert relations(q,W) and det(q,W)                 # aa* + q^2 cc* = 1
        P=[[x*y/n for y in w] for x in w]                  # P[ik][jl] = h(u_ij u_kl), the Haar state on degree two
        assert all(mul(M,P)==[[e*x for x in r] for r in P]==mul(P,M) for M,e in W)        # two-sided invariance
        h_aas,h_asa,h_ccs=P[1][1],P[2][2],-P[2][1]/q       # h(aa*), h(a*a), h(cc*)
        assert h_aas+q*q*h_ccs==1==h_asa+h_ccs and h_aas*q*q==h_asa
        assert (h_aas==h_asa)==(q==1)                      # the Haar state is a trace only at q = 1
        assert det(1,W)==relations(1/q,W)==(q==1)          # classical determinant and inverse parameter fail for q != 1


def nq20_1():
    """Dimension n+1 and the splitting 3+1 hold for generic q and fail at q = i."""
    from fractions import Fraction as Q
    def br(m,q,p): return sum(q**(m-1-k)*p**k for k in range(m))         # quantum integer [m], p = 1/q, no division
    def weyl(n,q,p):                                                     # basis v_0..v_n, F v_j = v_j+1, K v_j = q^(n-2j) v_j
        N=range(n+1); pw=lambda m: q**m if m>=0 else p**-m
        E=[[br(j,q,p)*br(n+1-j,q,p) if i==j-1 else 0 for j in N] for i in N]
        F=[[int(i==j+1) for j in N] for i in N]
        return E,F,[pw(n-2*j) for j in N],[pw(2*j-n) for j in N]
    mul=lambda A,B: [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
    def relation(n,q,p):                                                 # (q-1/q)(EF-FE) = K-1/K
        E,F,K,L=weyl(n,q,p); X,Y=mul(E,F),mul(F,E)
        return q!=p and all((q-p)*(X[i][j]-Y[i][j])==(K[i]-L[i])*(i==j) for i in range(n+1) for j in range(n+1))
    def simple_dim(n,q,p):                                               # v_j survives in the simple quotient while E^j v_j != 0
        c,d=1,1
        for j in range(1,n+1):
            c=c*br(j,q,p)*br(n+1-j,q,p)
            if c==0: break
            d+=1
        return d
    def splits(q,p):                                                     # V1⊗V1: is the invariant line outside the 3-dimensional module?
        (a,b),(c,d)=(1,p),(1,-q); return a*d-b*c!=0                      # F(v0⊗v0) and the invariant in the basis v0⊗v1, v1⊗v0
    for q,p in ((Q(2),Q(1,2)),(Q(1,2),Q(2)),(Q(-3,5),Q(-5,3))):          # generic parameters
        assert all(relation(n,q,p) and simple_dim(n,q,p)==n+1 for n in range(7)) and splits(q,p)
    i,j=1j,-1j                                                           # q = i, small Gaussian integers, so the arithmetic is exact
    assert all(relation(n,i,j) for n in range(7))                        # the algebra and its modules still exist at q = i
    assert [simple_dim(n,i,j) for n in range(5)]==[1,2,1,2,1] and not splits(i,j)     # n+1 and the splitting 3+1 both fail


def nq23_1():
    """The left coaction restricts to the fixed algebra, the right one need not, and a left coideal of ℂ[S₃]
    is no subgroup quotient."""
    from itertools import permutations
    G=list(permutations(range(3))); mul=lambda g,h: tuple(g[i] for i in h); e=(0,1,2); t=(1,0,2)
    subs=[{e},{e,t},{g for g in G if g in (e,(1,2,0),(2,0,1))},set(G)]
    def partition(H): return {frozenset(mul(g,h) for h in H) for g in G}     # cosets gH, their indicators span {f : f(gh) = f(g)}
    blocks=lambda f: {frozenset(g for g in G if f[g]==v) for v in set(f.values())}
    constant=lambda f,P: all(len({f[g] for g in c})==1 for c in P)
    def coaction_stays(H,leg):                 # does (Δf)(s,t) = f(st) stay in the fixed algebra in the given leg?
        P=partition(H); F=[{g:int(g in c) for g in G} for c in P]
        if leg=='second': return all(constant({x:f[mul(s,x)] for x in G},P) for f in F for s in G)
        return all(constant({x:f[mul(x,s)] for x in G},P) for f in F for s in G)
    assert [len(partition(H)) for H in subs]==[6,3,2,1]                      # trivial H keeps everything, H = G only constants
    assert all(coaction_stays(H,'second') for H in subs)                     # the left G coaction restricts
    assert not coaction_stays(subs[1],'first')                               # the right one does not, H is not normal
    f={g:3**k for k,g in enumerate(G)}
    for H in subs:                                                           # averaging over H lands in the fixed algebra and fixes it
        av=lambda f: {g:sum(f[mul(g,h)] for h in H) for g in G}              # times card(H)
        assert constant(av(f),partition(H)) and av(av(f))=={g:len(H)*v for g,v in av(f).items()}
    # dual example: A = C[S3], Δg = g⊗g. Quantum subgroups are the quotients C[S3/N], N normal, with fixed algebra span(N)
    normal=lambda H: all(mul(mul(g,h),tuple(g.index(i) for i in range(3))) in H for g in G for h in H)
    assert sorted(len(H) for H in subs if normal(H))==[1,3,6]
    B=subs[1]; assert {mul(x,y) for x in B for y in B}==B                    # span(B) is a unital *-algebra and Δg = g⊗g keeps it
    assert len(B)==2 and not normal(B)                                       # so an ergodic left coideal need not be a quotient


def nq22_1():
    """Both density conditions single out the groups among finite semigroups, one condition does not, and
    the empty set passes both."""
    from itertools import product
    def associative(n):                                      # all associative multiplications on {0..n-1}
        R=range(n)
        for v in product(R,repeat=n*n):
            m=[v[n*i:n*i+n] for i in R]
            if all(m[m[a][b]][c]==m[a][m[b][c]] for a in R for b in R for c in R): yield m
    # A = functions, Δf(s,t) = f(st). The products f(st)g(t) span functions of the pair (st,t),
    # so Δ(A)(1⊗A) is all of A⊗A exactly when (s,t) -> (st,t) is injective, and Δ(A)(A⊗1) likewise with (st,s)
    def right(m): n=len(m); return len({(m[s][t],t) for s in range(n) for t in range(n)})==n*n
    def left(m):  n=len(m); return len({(m[s][t],s) for s in range(n) for t in range(n)})==n*n
    def group(m):
        R=range(len(m)); one=[e for e in R if all(m[e][x]==x==m[x][e] for x in R)]
        return bool(one) and all(any(m[x][y]==one[0]==m[y][x] for y in R) for x in R)
    groups=[]
    for n in (1,2,3):
        M=list(associative(n)); groups.append(sum(map(group,M)))
        assert all((left(m) and right(m))==group(m) for m in M)      # both density conditions single out the groups
        if n>1:
            assert any(left(m) and not group(m) for m in M)          # one condition alone does not
            assert any(right(m) and not group(m) for m in M)
    assert groups==[1,2,3]                                           # labeled groups with 1, 2 and 3 elements
    zero=next(associative(0))                                        # A = functions on the empty set, the zero algebra
    assert left(zero) and right(zero) and not group(zero)            # both conditions hold, yet there is no point and no state


def nq24_1():
    """G₂ has twelve roots, rank two and dimension fourteen, and its smallest nontrivial representation has
    dimension seven."""
    from fractions import Fraction as Q
    form=((2,-3),(-3,6))                                             # inner products of the simple roots, the first one short
    ip=lambda x,y: sum(form[i][j]*x[i]*y[j] for i in (0,1) for j in (0,1))
    def reflect(r,x): k=Q(2*ip(x,r),ip(r,r)); return tuple(a-k*b for a,b in zip(x,r))
    roots={(1,0),(0,1)}
    while True:
        new=roots|{reflect(r,x) for r in roots for x in roots}
        if new==roots: break
        roots=new
    positive=[r for r in roots if min(r)>=0]
    rank=2
    assert len(roots)==12 and len(positive)==6
    assert len(roots)+rank==14 and len(roots)!=14                    # the dimension is fourteen, the root count is not
    def dim(m,n):                                                    # Weyl dimension formula, highest weight (m,n)
        d=Q(1)
        for r in positive:
            a,b=(Q(r[i]*form[i][i],ip(r,r)) for i in (0,1))          # coroot in simple coroots
            d*=(a*(m+1)+b*(n+1))/(a+b)
        return d
    assert dim(1,0)==7 and dim(0,1)==14                              # smaller fundamental and adjoint representation
    assert min(dim(m,n) for m in range(5) for n in range(5) if m+n)==7
    assert dim(3,0)==dim(0,2)==77                                    # dimension does not determine the representation


def nq15_1():
    """ac* is fixed by the right circle only, and the multiplicities make the isospectral Dirac spectrum
    two-dimensional."""
    from fractions import Fraction as Q
    # weights under the diagonal circle: u = ((a,-q c*),(c,a*)), restriction to the circle is diag(z,1/z)
    place={'a':(0,0),'c*':(0,1),'c':(1,0),'a*':(1,1)}; sign=(1,-1)
    right=lambda *w: sum(sign[place[x][1]] for x in w)              # (id⊗π)Δ scales u_ij by its column
    left=lambda *w: sum(sign[place[x][0]] for x in w)               # (π⊗id)Δ scales u_ij by its row
    assert right('a')==right('c')==1 and right('a','c*')==right('c','c*')==0
    assert left('a','c*')==2 and left('c')==-1                      # with the left circle ac* is not fixed
    # isospectral Dirac operator: eigenvalues ±n, spin l = n-1/2, multiplicity 2l+1 = 2n each
    def block(k,s,mult): return sum(mult(n)*Q(1,n**s) for n in range(2**k,2**(k+1)))     # terms with 2^k <= n < 2^(k+1)
    total=lambda n: 2*(2*n)
    K=range(9)
    assert all(block(k,2,total)>=2 for k in K)                      # s = 2: every block is at least 2, so the sum diverges
    assert all(block(k,3,total)<=Q(4,2**k) for k in K)              # s = 3: geometric bound, so the sum converges
    assert all(sum(total(n) for n in range(1,N+1))==2*N*(N+1) for N in range(1,40))      # counting function of order N^2
    assert all(block(k,2,lambda n: 2)<=Q(2,2**k) for k in K)        # without the multiplicities s = 2 would already converge
    # q-Dirac operator with eigenvalues [n] = (q^-n - q^n)/(1/q - q): already summable at s = 1, no dimension two
    q=Q(1,2); br=lambda n: (q**-n-q**n)/(1/q-q)
    assert all(total(n+1)/br(n+1)<=Q(3,4)*total(n)/br(n) for n in range(2,40))


def os17_1():
    """GNS dimension n·r and commutant r²: irreducible exactly for pure states."""
    from fractions import Fraction as F
    def rank(M):
        M=[[F(x) for x in r] for r in M]; r=0
        for c in range(len(M[0])):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]; q=M[r]
            for i in range(r+1,len(M)):
                if M[i][c]: f=M[i][c]/q[c]; M[i]=[x-f*y for x,y in zip(M[i],q)]
            r+=1
        return r
    def dim(rho):  # rank of the form <e_ij,e_kl> = Tr(rho e_ij* e_kl) on M_n
        E=[(i,j) for i in range(len(rho)) for j in range(len(rho))]
        return rank([[rho[l][j] if i==k else 0 for k,l in E] for i,j in E])
    def commutant(p):  # operators on the GNS space of diag(p) that commute with all left multiplications
        n=range(len(p)); B=[(i,j) for i in n for j in n if p[j]]; d=range(len(B)); rows=[]
        for k in n:
            for l in n:
                L=[[int(B[b][0]==l and B[a]==(k,B[b][1])) for b in d] for a in d]
                rows+=[[(L[c][b] if x==a else 0)-(L[a][x] if c==b else 0) for x in d for c in d] for a in d for b in d]
        return len(B)**2-rank(rows)
    h=F(1,2); pure=[[h,h],[h,h]]; mixed=[[h,0],[0,h]]; two=[[h,0,0],[0,h,0],[0,0,0]]
    assert [dim(r) for r in (pure,mixed,two)]==[2,4,6]                    # n times the rank of rho
    assert [commutant(p) for p in ([1,0],[1,0,0],[h,h,0])]==[1,1,4]       # irreducible for pure states
    assert dim(mixed)!=2 and commutant([h,h])!=1                          # the trace does not give the defining representation


def nq01_1():
    """e₁₁ is full in M₂ and not in the triangular matrices, so only M₂ is Morita equivalent to k."""
    from fractions import Fraction as F
    def rank(M):
        M=[[F(x) for x in r] for r in M]; r=0
        for c in range(len(M[0])):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]; q=M[r]
            for i in range(r+1,len(M)):
                if M[i][c]: f=M[i][c]/q[c]; M[i]=[x-f*y for x,y in zip(M[i],q)]
            r+=1
        return r
    u=lambda i,j: [int((a,b)==(i,j)) for a in (0,1) for b in (0,1)]    # matrix unit as (11,12,21,22)
    mul=lambda x,y: [x[0]*y[0]+x[1]*y[2],x[0]*y[1]+x[1]*y[3],x[2]*y[0]+x[3]*y[2],x[2]*y[1]+x[3]*y[3]]
    e=u(0,0); full=[u(0,0),u(0,1),u(1,0),u(1,1)]; upper=[u(0,0),u(0,1),u(1,1)]
    def data(A):
        n=len(A); one=[1,0,0,1]
        R=[[[mul(a,b)[A[r].index(1)] for a in A] for r in range(n)] for b in A]   # right multiplication by b
        eq=[[(M[c][j] if x==i else 0)-(M[i][x] if c==j else 0) for x in range(n) for c in range(n)] for M in R for i in range(n) for j in range(n)]
        corner=rank([mul(mul(e,a),e) for a in A]); ideal=rank([mul(mul(a,e),b) for a in A for b in A])
        return corner, ideal==n, n*n-rank(eq), rank([mul(a,e) for a in A])**2
    # corner eAe, is AeA = A, dim End of the free right module A, dim End of its image Ae over eAe = k
    assert data(full)==(1,True,4,4)
    assert data(upper)[0]==1 and data(upper)!=(1,True,3,3)             # corner k alone is not enough
    assert data(upper)==(1,False,3,1)


def nq17_1():
    """Symmetric Euler form on the K3 component of a cubic fourfold, and 27 = 24 + 3."""
    from fractions import Fraction as F
    from math import comb,factorial,prod
    C=lambda t: F(prod(t-i for i in range(5)),factorial(5))
    P=lambda t: C(t+5)-C(t+2)                      # chi(X,O(t)) for a cubic fourfold X in P5
    def null(M):                                   # basis of the solutions v of M v = 0
        M=[r[:] for r in M]; n=len(M[0]); piv=[]
        for c in range(n):
            k=len(piv); p=next((i for i in range(k,len(M)) if M[i][c]),None)
            if p is None: continue
            M[k],M[p]=M[p],M[k]; M[k]=[x/M[k][c] for x in M[k]]; piv.append(c)
            for i in range(len(M)):
                if i!=k: f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[k])]
        return [[F(int(j==c)) if j not in piv else -M[piv.index(j)][c] for j in range(n)] for c in range(n) if c not in piv]
    chi=lambda a,b: sum(a[s]*b[t]*P(t-s) for s in range(5) for t in range(5))   # classes sum a_s [O(s)]
    orth=lambda E: null([[P(t-i) for t in range(5)] for i in E])                # chi(O(i),v)=0 for i in E
    sym=lambda V: all(chi(a,b)==chi(b,a) for a in V for b in V)
    a,b=orth((0,1,2))
    assert sym((a,b))                              # Serre functor [2] makes the Euler form symmetric on the component
    assert not sym(orth((0,1)))                    # removing only two line bundles leaves a component without this symmetry
    assert chi(a,a)<0<chi(a,a)*chi(b,b)-chi(a,b)**2           # negative definite, so no class of square zero like a point of a K3
    euler=lambda d,n: d*sum((-d)**k*comb(n+2,n-k) for k in range(n+1))          # hypersurface of degree d and dimension n
    assert euler(3,4)-3==euler(4,2)==24            # additivity: X is the component plus three copies of a point
    assert euler(3,4)-2!=euler(4,2)


def nq18_1():
    """Factorizations of xⁿ up to homotopy against stable maps of their cokernels, and the sign in the
    tensor product."""
    def classes(n,a,b):      # even maps (x^a,x^(n-a)) -> (x^b,x^(n-b)) up to homotopy, by exponent on the even part
        cyc={(i,b+i-a) for i in range(3*n) if b+i-a>=0}
        bdy={(u+a,u+b) for u in range(3*n)}|{(u+n-b,u+n-a) for u in range(3*n)}
        return len(cyc-bdy)
    def module_maps(n,a,b,stable=True):   # k[x]/x^a -> k[x]/x^b over k[x]/x^n, modulo maps through a free module
        maps={i for i in range(b) if i+a>=b}
        free={k+l for k in range(n) if k+a>=n for l in range(n)}
        return len(maps-free) if stable else len(maps)
    for n in range(2,7):
        for a in range(n+1):
            for b in range(n+1): assert classes(n,a,b)==module_maps(n,a,b)
    assert classes(2,1,1)==1                                              # the residue field survives for x^2
    assert classes(2,2,2)==0 and module_maps(2,2,2,stable=False)==2       # a free cokernel vanishes only after the quotient
    def square(sign,x=3,y=5):   # square of d(x)⊗1 + g⊗d(y) with g = diag(1,sign) and both arrows equal to the variable
        I=[(i,j) for i in (0,1) for j in (0,1)]; g=(1,sign)
        D=[[x*(i!=k)*(j==l)+g[i]*y*(i==k)*(j!=l) for k,l in I] for i,j in I]
        return [[sum(D[r][m]*D[m][c] for m in range(4)) for c in range(4)] for r in range(4)]
    assert square(-1)==[[34*(r==c) for c in range(4)] for r in range(4)]  # with the parity sign the potentials add
    assert square(1)!=square(-1)                                          # without it a cross term stays


def os02_1():
    """Dimension, center and characters of ℂ ⊕ M₂ from structure constants, and the empty spectrum of the
    zero algebra."""
    from fractions import Fraction as F
    def rank(M):
        M=[[F(x) for x in r] for r in M]; r=0
        for c in range(len(M[0]) if M else 0):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]; q=M[r]
            for i in range(r+1,len(M)):
                if M[i][c]: f=M[i][c]/q[c]; M[i]=[x-f*y for x,y in zip(M[i],q)]
            r+=1
        return r
    def invariants(blocks):    # dimension, dimension of the center, number of characters of a sum of matrix blocks
        B=[(b,i,j) for b,n in enumerate(blocks) for i in range(n) for j in range(n)]; ix={x:k for k,x in enumerate(B)}
        mul=lambda x,y: ix[x[0],x[1],y[2]] if x and y and x[0]==y[0] and x[2]==y[1] else None
        com=lambda x,y: [(k==mul(x,y))-(k==mul(y,x)) for k in range(len(B))]
        center=len(B)-rank([r for y in B for r in zip(*[com(x,y) for x in B])])
        pairs=[(x,y) for x in B for y in B if any(com(x,y))]                    # commutators generate the ideal u[x,y]v
        side=lambda u,x,y,v: [sum(s for w,s in ((mul(x,y),1),(mul(y,x),-1)) if w is not None and mul(u,B[w]) is not None and mul(B[mul(u,B[w])],v)==k) for k in range(len(B))]
        ideal=rank([side(u,x,y,v) for x,y in pairs for u in B for v in B if u[0]==x[0]==v[0]])
        return len(B),center,len(B)-ideal
    cover=lambda points: max((1 for p in points),default=0)-1     # singletons refine every open cover of a finite discrete space
    assert invariants((1,2))==(5,2,1) and invariants((1,2))[1]!=invariants((1,2))[2]   # the Check: irreducible classes outnumber characters
    assert invariants((2,))[1:]==(1,0) and invariants((1,))[1:]==(1,1)                 # one-point spectra, a character only for C
    assert cover(range(invariants((1,2))[1]))==0 and cover(range(invariants(())[1]))!=0  # the zero algebra has empty spectrum


def os03_1():
    """Unital ∗-maps C(X) → C(Y) are the maps Y → X, with more maps when the unit or the product is dropped."""
    from fractions import Fraction as F
    from itertools import product
    def linear(m,n):                # linear maps C^m -> C^n whose rows y are weights 0, 1/2 or 1 on the points x
        return product(product((F(0),F(1,2),F(1)),repeat=m),repeat=n)
    def multiplicative(T,m):        # T(e_x e_z) = T(e_x) T(e_z) for the point functions e_x
        return all((r[x] if x==z else 0)==r[x]*r[z] for r in T for x in range(m) for z in range(m))
    for m,n in ((1,1),(2,1),(3,1),(2,2),(3,2),(2,3)):
        H=[T for T in linear(m,n) if multiplicative(T,m)]
        U=[T for T in H if all(sum(r)==1 for r in T)]
        maps={tuple(r.index(1) for r in T) for T in U}          # the point x at which row y evaluates
        assert len(U)==len(maps)==m**n                          # unital *-maps C(X) -> C(Y) are the maps Y -> X
        assert len(H)==(m+1)**n!=m**n                           # without the unit, partial maps: rows y may vanish
        states=[T for T in linear(m,n) if all(sum(r)==1 for r in T)]
        assert m==1 or len(states)>m**n                         # unital positive maps are more, a mean of two points is no character


def os18_1():
    """The winding cocycle is cyclic and closed, a changed sign in the rotation or in b breaks it, and
    closed alone is not cyclic."""
    from itertools import product
    def mul(f,g):                                   # Laurent polynomials in z as {exponent: coefficient}
        o={}
        for a,x in f.items():
            for b,y in g.items(): o[a+b]=o.get(a+b,0)+x*y
        return o
    d=lambda f: {k:k*c for k,c in f.items()}        # df = (z f') dz/z, and (1/2πi)∮ h dz/z is the constant term
    psi=lambda f,g: mul(f,d(g)).get(0,0)
    phi=lambda f,g: psi(mul({1:1,-1:1},f),g)        # the same integral with the extra weight z + 1/z
    def b(c,x,y,z,last=1): return c(mul(x,y),z)-c(x,mul(y,z))+last*c(mul(z,x),y)
    M=[{k:1} for k in range(-4,5)]; P=list(product(M,repeat=2)); T=list(product(M,repeat=3))
    assert all(psi(f,g)==-psi(g,f) for f,g in P)    # cyclic: in degree one the rotation comes with the sign -1
    assert not all(psi(f,g)==psi(g,f) for f,g in P)               # the rotation without its sign fails
    assert all(b(psi,*t)==0 for t in T)             # closed: b psi = 0
    assert not all(b(psi,*t,last=-1)==0 for t in T)               # b with the last sign changed fails
    assert all(b(phi,*t)==0 for t in T) and not all(phi(f,g)==-phi(g,f) for f,g in P)   # closed alone is not cyclic
    for k in range(-4,5):                           # psi(1/u,u) for u = z^k and the compression of u to modes 0,1,2,...
        hit={j+k for j in range(60) if j+k>=0}
        ker=60-len(hit); cok=len(set(range(50))-hit)
        assert psi({-k:1},{k:1})==k==-(ker-cok)     # winding k, Fredholm index -k
    assert psi({1:1},{-1:1})==-1                    # the inverse function winds the other way


def os10_1():
    """Hochschild cohomology of M₂, dual numbers and triangular matrices: vanishing with coefficients in A
    does not give separability."""
    from fractions import Fraction as F; from itertools import product
    def rank(rows):
        piv={}
        for r in rows:
            while r:
                k=min(r); f=r[k]
                if k not in piv: piv[k]={a:F(v)/f for a,v in r.items()}; break
                r={a:v for a in {*r,*piv[k]} if (v:=r.get(a,0)-f*piv[k].get(a,0))}
        return len(piv)
    def HH(A,mul,B,L,R,N):                          # dim HHⁿ(A,B), n = 0..N. Products of basis vectors are basis vectors or None
        def rk(n):
            eq={}
            for a in product(A,repeat=n+1):
                t=[(a[1:],lambda i:L(a[0],i),1),(a[:-1],lambda i:R(i,a[-1]),(-1)**(n+1))]
                t+=[(a[:j]+(mul(a[j],a[j+1]),)+a[j+2:],lambda i:i,(-1)**(j+1)) for j in range(n)]
                for (arg,f,s),i in product(t,B):
                    if None not in arg and f(i) is not None: q=eq.setdefault((a,f(i)),{}); q[arg,i]=q.get((arg,i),0)+s
            return rank([{k:v for k,v in q.items() if v} for q in eq.values()])
        r=[0]+[rk(n) for n in range(N+1)]; return [len(B)*len(A)**n-r[n]-r[n+1] for n in range(N+1)]
    unit=lambda x,y: x[0]+y[1] if x[1]==y[0] else None            # matrix units "ij"
    M2=["11","12","21","22"]; T2=["11","12","22"]; dual=lambda x,y: x+y if x+y<2 else None
    assert HH(M2,unit,M2,unit,unit,2)==[1,0,0]                    # the Check for n = 2
    assert HH([0,1],dual,[0,1],dual,dual,2)==[2,1,1]              # x²=0 deforms to x²=ε, a nonzero class in HH²
    assert HH(T2,unit,T2,unit,unit,2)==[1,0,0]                    # triangular matrices: same numbers, yet not separable:
    assert HH(T2,unit,[0],lambda a,i:0 if a=="11" else None,lambda i,a:0 if a=="22" else None,2)==[0,1,0]


def os15_1():
    """The modular operator of a density is x ↦ ρxρ⁻¹, the inverse direction fails, and only the trace has a
    trivial flow."""
    from fractions import Fraction as F
    from itertools import product
    def mul(*m):
        a=m[0]
        for b in m[1:]: a=[[sum(a[i][k]*b[k][j] for k in (0,1)) for j in (0,1)] for i in (0,1)]
        return a
    star=lambda a: [list(r) for r in zip(*a)]       # real matrices
    tr=lambda a: a[0][0]+a[1][1]
    def inv(a): D=a[0][0]*a[1][1]-a[0][1]*a[1][0]; return [[a[1][1]/D,-a[0][1]/D],[-a[1][0]/D,a[0][0]/D]]
    E=[[[F((i,j)==(k,l)) for l in (0,1)] for k in (0,1)] for i,j in product((0,1),repeat=2)]
    def is_delta(rho,D):                            # Δ=S*S for S: xΩ -> x*Ω means φ(x y*) = φ(y* Δ(x)), φ = Tr(ρ ·)
        return all(tr(mul(rho,x,star(y)))==tr(mul(rho,star(y),D(x))) for x in E for y in E)
    diag=lambda a: [[a,F(0)],[F(0),1-a]]
    mixed=[[F(1,2),F(1,4)],[F(1,4),F(1,2)]]
    for rho in (diag(F(2,3)),diag(F(3,4)),mixed):
        q=inv(rho)
        assert is_delta(rho,lambda x: mul(rho,x,q))               # so σₜ(x) = ρ^(it) x ρ^(-it)
        assert not is_delta(rho,lambda x: mul(q,x,rho))           # the opposite direction fails
        assert not is_delta(rho,lambda x: x)                      # no trivial flow for a state that is no trace
    assert is_delta(diag(F(1,2)),lambda x: x)                     # the normalized trace fixes everything
    rho=diag(F(2,3)); assert mul(rho,E[1],inv(rho))==[[0,2],[0,0]]     # e₁₂ has eigenvalue 2, phase 2^(it)
    spec=lambda a: {x/y for x in (a,1-a) for y in (a,1-a)}
    assert spec(F(2,3))&spec(F(3,4))&spec(F(1,2))=={1}!=spec(F(2,3))   # one state alone does not give the intersection S(M₂)={1}


def os16_1():
    """The dual action λ(t) ↦ exp(−ist)λ(t) scales the trace by exp(−s), and the opposite character scales
    it by exp(s)."""
    from fractions import Fraction as F
    from itertools import product
    r=(F(2,3),F(1,3))    # φ = Tr(diag(r) ·) on M₂. The core is M₂ ⊗ functions of q>0, with λ(t) = ρ^(it) ⊗ q^(it)
    # (i,j,k,a,b) stands for e_ij ⊗ q^(-k) on the interval [a,b), k >= 1, zero elsewhere
    def dual(c,y):       # dual weight φ ⊗ ∫ dq/q, times a scalar c
        i,j,k,a,b=y; return c*r[i]*(a**-k-b**-k)/k if i==j else 0
    def mul(x,y):
        (i,j,k,a,b),(m,n,l,c,d)=x,y; lo,hi=max(a,c),min(b,d)
        return (1,(i,n,k+l,lo,hi)) if j==m and lo<hi else (0,x)
    def tau(c,y):        # τ(y) = dual(h⁻¹ y) for h = λ(-i) = ρ ⊗ q
        i,j,k,a,b=y; return dual(c/r[i],(i,j,k+1,a,b))
    def theta(c,y,u):    # fixes M₂ and sends λ(t) to u^(it) λ(t), so q goes to u q
        i,j,k,a,b=y; return c*u**-k,(i,j,k,a/u,b/u)
    Y=[(i,j,k,F(a),F(b)) for i,j in product((0,1),repeat=2) for k in (1,2) for a,b in ((1,2),(1,3),(2,5))]
    assert all(tau(*mul(x,y))==tau(*mul(y,x)) for x in Y for y in Y)            # τ is a trace
    assert not all(dual(*mul(x,y))==dual(*mul(y,x)) for x in Y for y in Y)      # the dual weight itself is none
    u=F(1,2)             # exp(-s) at s = log 2, that is λ(t) -> exp(-ist) λ(t)
    assert all(dual(*theta(1,y,u))==dual(1,y) for y in Y)                       # the dual weight is invariant
    assert all(tau(*theta(1,y,u))==u*tau(1,y) for y in Y)                       # τ∘θ_s = exp(-s) τ
    bad=[tau(*theta(1,y,1/u))/tau(1,y) for y in Y if tau(1,y)]                  # opposite character exp(+ist)
    assert bad and all(x==2 for x in bad)                                       # scales by exp(+s), not exp(-s)


def os09_1():
    """Integrating the identity coefficient is a trace for an invariant measure only, and an ergodic action
    with isotropy gives no factor."""
    from fractions import Fraction as F
    def rank(rows):
        piv={}
        for r in rows:
            while r:
                k=min(r); f=r[k]
                if k not in piv: piv[k]={a:F(v)/f for a,v in r.items()}; break
                r={a:v for a in {*r,*piv[k]} if (v:=r.get(a,0)-f*piv[k].get(a,0))}
        return len(piv)
    def groupoid(N,k):                              # ℤ/N turns k points, k divides N. Arrow (n,x) goes from x to x+n
        A=[(n,x) for n in range(N) for x in range(k)]
        return A,lambda a,b: ((a[0]+b[0])%N,b[1]) if a[1]==(b[1]+b[0])%k else None
    def center(A,mul):                              # dimension of the center of the convolution algebra
        eq={}
        for g,a in ((g,a) for g in A for a in A):
            for p,s in ((mul(a,g),1),(mul(g,a),-1)):
                if p: q=eq.setdefault((g,p),{}); q[a]=q.get(a,0)+s
        return len(A)-rank([{k:v for k,v in q.items() if v} for q in eq.values()])
    def tracial(A,mul,mu):                          # integrate the coefficient of the identity n = 0 against mu
        t=lambda a: mu[a[1]] if a and a[0]==0 else 0
        return all(t(mul(a,b))==t(mul(b,a)) for a in A for b in A)
    free=groupoid(5,5); loops=groupoid(4,2)         # both ergodic (one orbit), the second with isotropy of order 2
    assert center(*free)==1 and center(*loops)==2   # free and ergodic gives a factor, ergodic alone does not
    assert tracial(*free,[F(1,5)]*5)                # invariant probability: a trace
    assert not tracial(*free,[F(1,2)]+[F(1,8)]*4)   # same null sets, only quasi-invariant: no trace


def os04_1():
    """A closed ∗-algebra of matrices equals its bicommutant when it acts nondegenerately, and misses the
    unit otherwise."""
    from fractions import Fraction as F
    from itertools import product
    def reduce(rows,n):                             # reduced row echelon form as {pivot: row}
        piv={}
        for r in rows:
            for c,p in piv.items(): r=[a-r[c]*b for a,b in zip(r,p)]
            c=next((i for i in range(n) if r[i]),None)
            if c is None: continue
            r=[F(a)/r[c] for a in r]
            piv={k:[a-p[c]*b for a,b in zip(p,r)] for k,p in piv.items()}; piv[c]=r
        return piv
    def commutant(S,n):                             # basis of all x with xa = ax for a in S
        m=n*n; I=range(n); eq=[]
        for a,i,j in product(S,I,I):
            r=[0]*m
            for k in I: r[i*n+k]+=a[k*n+j]; r[k*n+j]-=a[i*n+k]
            eq.append(r)
        P=reduce(eq,m); return [[F(c==f)-(P[c][f] if c in P else 0) for c in range(m)] for f in range(m) if f not in P]
    def e(n,*ij): return [sum(c==i*n+j for i,j in ij) for c in range(n*n)]
    dims=lambda S,n: (len(reduce(S,n*n)),len(commutant(commutant(S,n),n)))           # dim A and dim A''
    two=[(0,0),(0,1),(1,0),(1,1)]
    assert dims([e(2,(0,0)),e(2,(1,1))],2)==(2,2)                                    # ℂ ⊕ ℂ
    assert dims([e(3,p) for p in two]+[e(3,(2,2))],3)==(5,5)                         # M₂ ⊕ ℂ
    assert dims([e(4,(2*i,2*j),(2*i+1,2*j+1)) for i,j in two],4)==(4,4)              # M₂ with multiplicity two
    assert dims([e(2,(0,0))],2)==(1,2) and dims([e(3,p) for p in two],3)==(4,5)      # degenerate: closed, but A'' also contains 1


def os07_1():
    """Commutator norm and length of df agree for real functions and differ for complex ones."""
    from itertools import product
    # Clifford action of a covector w = (w1, w2) on spinors of the flat plane: c(w) = [[0, w1 - i w2], [w1 + i w2, 0]].
    def norm2(w):                                 # square of the operator norm, exact for Gaussian integers
        c = [[0, w[0] - 1j*w[1]], [w[0] + 1j*w[1], 0]]
        cc = [[sum(complex(c[k][i]).conjugate()*c[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
        assert cc[0][1] == cc[1][0] == 0          # c*c is diagonal and carries the squared singular values
        return max(int(cc[0][0].real), int(cc[1][1].real))
    def length2(w): return sum(int(z.real)**2 + int(z.imag)**2 for z in w)      # squared Hermitian length of w
    R = range(-3, 4)
    for a, b in product(R, R):                    # df of a real function: norm of the commutator = |df|
        assert norm2((complex(a), complex(b))) == length2((complex(a), complex(b))) == a*a + b*b
    for a, b, c, d in product(R, repeat=4):       # df = xi + i eta with xi = (a, b) and eta = (c, d)
        w = (complex(a, c), complex(b, d))
        assert norm2(w) == length2(w) + 2*abs(a*d - b*c)
    # Tempting wrong version: the equality for complex f. Take f = sin x + i sin y on the flat torus, df = (cos x, i cos y).
    grid = [(complex(u), complex(0, v)) for u, v in product((-1, 0, 1), repeat=2)]      # contains the extreme points
    assert max(map(norm2, grid)) == 4             # the commutator has norm 2
    assert max(map(length2, grid)) == 2           # while the supremum of |df| is the square root of 2


def os21_1():
    """Two-point distance is 1/m, 2D halves it, and m=0 removes every bound."""
    from fractions import Fraction as F
    # C^2 acts diagonally on C^2 and D = [[p, m], [m, q]]. OS21 has p = q = 0.
    def mul(X, Y): return [[sum(X[i][k]*Y[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    def norm2(m, a, b, p=0, q=0):                 # squared operator norm of [D, diag(a, b)]
        D, A = [[p, m], [m, q]], [[a, 0], [0, b]]
        P, Q = mul(D, A), mul(A, D)
        C = [[P[i][j] - Q[i][j] for j in (0, 1)] for i in (0, 1)]
        S = mul([[C[j][i] for j in (0, 1)] for i in (0, 1)], C)
        assert S[0][1] == S[1][0] == 0 and S[0][0] == S[1][1]
        return S[0][0]
    grid = [F(k, 24) for k in range(-60, 61)]     # values a - b, up to 5/2
    def distance(m, **d): return max(a for a in grid if norm2(m, a, 0, **d) <= 1)
    for m in (F(1, 2), F(2, 3), F(1), F(3), F(12)):
        assert all(norm2(m, a, b) == (m*(a - b))**2 for a in grid[::15] for b in grid[::20])      # the norm is m|a - b|
        assert distance(m) == 1/m and norm2(m, 1/m, 0) == 1       # the bound 1/m is attained
        assert distance(m, p=F(5), q=F(-7)) == 1/m                # the diagonal of D is invisible
        assert distance(2*m) == distance(m)/2                     # replacing D by 2D halves the distance
    # Failure at m = 0: every element commutes with D, so nothing bounds a - b and the search returns the end of the grid.
    assert distance(F(0)) == max(grid) and norm2(F(0), 10**9, 0) == 0
    # Tempting wrong versions: the distance is m, or 2D doubles it.
    assert distance(F(3)) != 3 and distance(F(2)) != 2*distance(F(1))


def os08_1():
    """Milnor’s lattices share the theta series but not the root graph."""
    from functools import reduce
    from itertools import combinations, product
    M = 41                                        # entry e of a coefficient list counts vectors of squared length e/4
    def series(f): return [sum(c for k in range(-9, 9) for d, c in [f(k)] if d == e) for e in range(M)]
    def mul(a, b): return [sum(a[i]*b[e - i] for i in range(e + 1)) for e in range(M)]
    def power(a, n): return reduce(mul, [a]*n)
    th3, th4 = series(lambda k: (4*k*k, 1)), series(lambda k: (4*k*k, 1 - 2*(k % 2)))
    th2 = series(lambda k: ((2*k + 1)**2, 1))
    def Dplus(n): return [(x + y + z)//2 for x, y, z in zip(power(th3, n), power(th4, n), power(th2, n))]
    split, D16 = mul(Dplus(8), Dplus(8)), Dplus(16)
    assert split == D16 and D16[8] == 480 and D16[16] == 480*(1 + 2**7) == 61920      # squared lengths 2 and 4
    assert power(th3, 16) != D16                  # unimodular of rank 16 is not enough: Z^16 has 32 vectors of length 1
    # Tempting wrong version: equal spectra make the tori isometric. An isometry would match the graphs of roots.
    def pairs(n): return [tuple(s*(i == a) + t*(i == b) for i in range(n)) for a, b in combinations(range(n), 2) for s in (2, -2) for t in (2, -2)]
    e8, z = pairs(8) + [s for s in product((1, -1), repeat=8) if s.count(-1) % 2 == 0], (0,)*8      # doubled coordinates
    def pieces(R):                                # sizes of the components of the graph "not orthogonal"
        left, out = set(R), []
        while left:
            todo, n = [left.pop()], 1
            while todo:
                v = todo.pop(); near = {w for w in left if sum(x*y for x, y in zip(v, w))}
                left -= near; todo += near; n += len(near)
            out.append(n)
        return out
    assert pieces([v + z for v in e8] + [z + v for v in e8]) == [240, 240] and pieces(pairs(16)) == [480]


def os19_1():
    """KMS condition of a finite truncation, its sign, and what the cutoff destroys."""
    from fractions import Fraction as F
    # Gibbs state of H = diag(log k), k = 1..6, at beta = 2. On matrix units alpha at time s*i*beta multiplies e_ij by (j/i)^(s*beta).
    N, beta = 6, 2
    Z = sum(F(1, k**beta) for k in range(1, N + 1))
    def mul(A, B):
        C = {}
        for (i, j), x in A.items():
            for (k, l), y in B.items():
                if j == k: C[i, l] = C.get((i, l), 0) + x*y
        return C
    def phi(A): return sum(x*F(1, i**beta)/Z for (i, j), x in A.items() if i == j)
    def alpha(A, s): return {(i, j): x*F(j, i)**(s*beta) for (i, j), x in A.items()}
    def star(A): return {(j, i): x for (i, j), x in A.items()}
    def mu(n): return {(n*k, k): F(1) for k in range(1, N//n + 1)}            # the shift k -> nk, cut off at N
    E = [{(i, j): F(1)} for i in range(1, N + 1) for j in range(1, N + 1)]
    def kms(s): return all(phi(mul(a, b)) == phi(mul(b, alpha(a, s))) for a in E for b in E)
    assert kms(1)                                 # phi(ab) = phi(b alpha_{i beta}(a)) on all 1296 pairs of matrix units
    assert not kms(-1)                            # the opposite sign of the time evolution fails
    for n in (2, 3):
        p, q = phi(mul(mu(n), star(mu(n)))), phi(mul(star(mu(n)), mu(n)))
        assert p == F(1, n**beta)*q               # KMS relation for the shift
        assert q < 1 and p != F(1, n**beta)       # the value n^-beta needs mu*mu = 1, which every cutoff destroys


def os19_2():
    """At β=2 the state values are rational and depend on w, so Galois equivariance fails."""
    from fractions import Fraction as F
    from math import gcd
    # e(r) is the function exp(2 pi i r x) on the profinite integers. At beta = 2 the extremal state of the unit w takes the
    # value v(w, r) on (e(r) + e(-r))/2, because the sum of cos(2 pi k x)/k^2 is pi^2 (x^2 - x + 1/6) on [0, 1].
    def v(w, r): x = w*r % 1; return 6*x*x - 6*x + 1
    R = [F(a, b) for b in range(1, 13) for a in range(b) if gcd(a, b) == 1]
    for w in (1, 13, 17, 19):                     # units modulo every denominator in use
        assert v(w, F(0)) == 1
        for n in (2, 3, 4, 6):                    # KMS: mu_n e(r) mu_n* = (1/n) sum of e(s) over ns = r has value n^-2 phi(e(r))
            assert all(sum(v(w, (r + j)/n) for j in range(n))/n == v(w, r)/n**2 for r in R)
    # beta = infinity: the value on e(1/5) is zeta^w, and zeta -> zeta^u carries the value at w to the value at u*w.
    def ground(w, s=1): return [int(i == w % 5) + s*int(i == -w % 5) for i in range(5)]      # e(1/5) + s e(-1/5), s=0 shows the direction
    def galois(u, c): return [c[i*pow(u, -1, 5) % 5] for i in range(5)]
    assert all(galois(u, ground(w, s)) == ground(u*w, s) for u in range(1, 5) for w in range(1, 5) for s in (0, 1)) and ground(1) != ground(13)
    # Tempting wrong version: the same equivariance at beta = 2. Rational values are fixed by Galois, so v could not depend on w.
    assert (2*v(1, F(1, 5)), 2*v(13, F(1, 5))) == (F(2, 25), F(-22, 25))
    assert any(v(w, r) != v(1, r) for w in (13, 17, 19) for r in R)


def os20_1():
    """Only a single vanishing prime gives a circle of length log p."""
    from fractions import Fraction as F
    from itertools import product
    P, B = (2, 3, 5, 7), 3
    def val(r, l):
        a, b, v = r.numerator, r.denominator, 0
        while a % l == 0: a //= l; v += 1
        while b % l == 0: b //= l; v -= 1
        return v
    Q = [F(2)**a*F(3)**b*F(5)**c*F(7)**d for a, b, c, d in product(range(-B, B + 1), repeat=4)]
    # The finite adele a is 0 at the primes in Z and equal to a given rational at the other primes. Collect the r with r*a = a.
    def stab(Z, units, a=lambda l: F(1)):
        return {r for r in Q if all(val(r*a(l), l) == val(a(l), l) if units else r*a(l) == a(l) for l in P if l not in Z)}
    for p in P:
        assert stab({p}, True) == {F(p)**m for m in range(-B, B + 1)}      # a circle of length log p
        assert stab({p}, False) == {F(1)}         # before dividing by finite units the orbit never closes
    assert stab(set(), True) == {F(1)}            # an idele has no period
    assert stab(set(), True, a=F) == {F(1)}       # the noninvertible adele with component l at every l has none either
    # Tempting wrong version: every noninvertible class closes up. With zeros at 2 and 3 the return times have no least element.
    two = stab({2, 3}, True)
    assert {F(4, 3), F(9, 8)} <= two and 1 < F(3**12, 2**19) < F(2**8, 3**5) < F(9, 8) < F(4, 3)


def dy05_1():
    """Periodic points of a shift from its transition matrix, and two shifts with equal entropy that are not
    conjugate."""
    from itertools import product
    def mul(P, Q): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*Q)] for r in P]
    def power(A, n): return A if n == 1 else mul(power(A, n-1), A)
    def trace(A): return sum(A[i][i] for i in range(len(A)))
    def edges(A): return [(i, j) for i, r in enumerate(A) for j, m in enumerate(r) for _ in range(m)]
    def fixed(A, n):                      # points fixed by the nth iterate: closed walks of n edges, by brute force
        E = edges(A)
        return [w for w in product(range(len(E)), repeat=n) if all(E[w[i-1]][1] == E[w[i]][0] for i in range(n))]
    def least(w): return next(d for d in range(1, len(w)+1) if w[d:] + w[:d] == w)
    def words(A, n): return sum(map(sum, power(A, n)))                   # all walks of n edges
    golden, other = [[1, 1], [1, 0]], [[0, 1, 0], [0, 0, 1], [1, 2, 0]]
    for A in ([[2]], [[3]], golden, other):
        assert all(len(fixed(A, n)) == trace(power(A, n)) for n in range(1, 6))
    assert all(len(fixed([[q]], n)) == words([[q]], n) == q**n for q in (2, 3) for n in range(1, 6))
    W = fixed([[2]], 2)
    assert len(W) == 4 and sum(least(w) == 2 for w in W) == 2            # shorter periods are counted in 2^2
    # tempting: as many periodic points as words in every shift. This fails outside full shifts
    assert [len(fixed(golden, n)) for n in (1, 2, 3)] == [1, 3, 4] != [words(golden, n) for n in (1, 2, 3)]
    # tempting: equal entropy gives conjugate shifts. Both growth rates are the positive root of (t+1)(t^2-t-1)
    def plus(M, c): return [[x + c*(i == j) for j, x in enumerate(r)] for i, r in enumerate(M)]
    def quad(M): return [[x-y for x, y in zip(r, s)] for r, s in zip(plus(mul(M, M), -1), M)]      # M^2-M-1
    assert not any(map(any, quad(golden))) and not any(map(any, mul(quad(other), plus(other, 1))))
    assert min(map(min, power(other, 8))) > 0                            # primitive, so the growth rate is that root
    assert [len(fixed(A, 1)) for A in (golden, other)] == [1, 0]         # yet the numbers of fixed points differ


def dy03_1():
    """Homology of the mapping torus separates two torus maps with equal periodic point counts."""
    from itertools import product
    from math import gcd, prod
    def mul(P, Q): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*Q)] for r in P]
    def power(A, n): return A if n == 1 else mul(power(A, n-1), A)
    def less1(A): return [[A[0][0]-1, A[0][1]], [A[1][0], A[1][1]-1]]
    def det(M): return M[0][0]*M[1][1] - M[0][1]*M[1][0]
    def H1(A):             # mapping torus of A on R^2/Z^2: H_1 = Z + coker(A-1), written as (rank, torsion)
        N = less1(A); d = gcd(*N[0], *N[1]); e = abs(det(N))//d if d else 0
        return 1 + (d, e).count(0), [x for x in (d, e) if x > 1]
    def homs(A, m):        # maps of the group <a,b,t | ab=ba, tat^-1=A(a), tbt^-1=A(b)> to Z/m, one by one
        (p, q), (r, s) = A
        return sum((p*x+r*y-x) % m == 0 == (q*x+s*y-y) % m for x, y, t in product(range(m), repeat=3))
    def expected(A, m):    # number of maps H_1 -> Z/m that the formula predicts
        rank, torsion = H1(A)
        return m**rank * prod(gcd(d, m) for d in torsion)
    def fixed(A, n):       # fixed points of the nth iterate on the torus, by brute force on fractions with denominator D
        N = less1(power(A, n)); D = abs(det(N))
        return sum((N[0][0]*x+N[0][1]*y) % D == 0 == (N[1][0]*x+N[1][1]*y) % D for x in range(D) for y in range(D))
    A, B, one = [[4, 1], [1, 0]], [[3, 2], [2, 1]], [[1, 0], [0, 1]]
    for M in (A, B, one, [[1, 1], [0, 1]], [[-1, 0], [0, -1]], [[2, 1], [1, 1]]):
        assert all(homs(M, m) == expected(M, m) for m in range(2, 7))
    assert H1(one) == (3, []) != H1(A)                      # tempting: H_1(F) + Z always. True for the product only
    assert [fixed(A, n) for n in (1, 2, 3)] == [fixed(B, n) for n in (1, 2, 3)] == [4, 16, 76]
    assert all(abs(det(less1(power(A, n)))) == abs(det(less1(power(B, n)))) for n in range(1, 15))
    assert H1(A) == (1, [4]) and H1(B) == (1, [2, 2])       # tempting: equal periodic counts give conjugate maps


def dy02_1():
    """Roof sums give the closing time, the forward return is f, and one flow can have two return maps."""
    from fractions import Fraction as F
    def suspension(f, r):                       # normal form for (x, t+r(x)) ~ (f(x), t), f a permutation
        back = {y: x for x, y in f.items()}
        def norm(x, t):
            while t >= r[x]: t -= r[x]; x = f[x]
            while t < 0: x = back[x]; t += r[x]
            return x, t
        return norm
    def closing(f, r, x, t=F(0)):               # least T > 0 on a grid of quarters with [x, t+T] = [x, t]
        norm = suspension(f, r)
        return next(F(k, 4) for k in range(1, 400) if norm(x, t+F(k, 4)) == norm(x, t))
    two = {0: 1, 1: 0}
    assert {closing(two, {0: 2, 1: 3}, x, t) for x in two for t in (F(0), F(1, 2), F(7, 4))} == {5}
    assert closing(two, {0: 1, 1: 1}, 0) == 2 != 5                # the unit roof changes the clock
    f, r = {0: 1, 1: 2, 2: 0}, {0: F(1), 1: F(5, 2), 2: F(3)}     # a three-cycle tells f from its inverse
    norm = suspension(f, r)
    assert all(norm(x, r[x]) == (f[x], 0) for x in f)             # first return to the section: the map f after time r(x)
    assert all(norm(x, r[x]*F(k, 8)) == (x, r[x]*F(k, 8)) for x in f for k in range(8))      # and not earlier
    assert not any(norm(x, r[x]) == (next(y for y in f if f[y] == x), 0) for x in f)         # tempting: the inverse
    # one flow, two return maps: a two-cycle with roof 1 and a fixed point with roof 2 both give a circle of length 2
    P, Q = suspension(two, {0: 1, 1: 1}), suspension({0: 0}, {0: 2})
    h = lambda p: Q(0, p[0]+p[1])
    points = [(x, F(k, 4)) for x in two for k in range(4)]
    assert len({h(p) for p in points}) == 8 and all(h(P(x, t+F(1, 4))) == Q(0, h((x, t))[1]+F(1, 4)) for x, t in points)
    assert len(two) != len({0: 0})                                # so the flow alone does not return f, keep the section


def dy05_2():
    """A product measure is shift invariant for one common law, and one changed site leaves it at best
    quasi-invariant."""
    from fractions import Fraction as F
    from itertools import product
    def mass(law, word, site):             # product measure of the cylinder x_site = word[0], x_(site+1) = word[1], ...
        m = F(1)
        for i, a in enumerate(word): m *= law(site+i)[a]
        return m
    words = [w for n in range(1, 6) for w in product((0, 1), repeat=n)]
    pairs = lambda law: [(mass(law, w, s), mass(law, w, s+1)) for w in words for s in range(-7, 8)]   # a set, its preimage
    half = (F(1, 2), F(1, 2))
    same = lambda site: (F(1, 3), F(2, 3))                         # copies of one law
    bent = lambda site: (F(3, 4), F(1, 4)) if site == 0 else half  # independent, another law at site 0
    cut = lambda site: (F(1), F(0)) if site == 0 else half         # independent, one symbol impossible at site 0
    for law in (same, bent, cut):                                  # all three are product probabilities
        assert all(sum(mass(law, w, s) for w in words if len(w) == n) == 1 for n in range(1, 6) for s in range(-7, 8))
    assert all(x == y for x, y in pairs(same))                     # one law at every site: shift invariant
    # tempting: independence is enough for a shift invariant measure
    assert not all(x == y for x, y in pairs(bent)) and (mass(bent, (0,), 0), mass(bent, (0,), 1)) == (F(3, 4), F(1, 2))
    # bent is still quasi-invariant with bounded density, cut is not: a null set has a preimage of mass 1/2
    assert all(x/3 <= y <= 3*x for x, y in pairs(bent))
    assert (mass(cut, (1,), 0), mass(cut, (1,), 1)) == (0, F(1, 2))


def dy04_1():
    """First return on the solenoid adds one in ℤₚ, every stage is periodic and the orbit is not."""
    from fractions import Fraction as F
    def frac(x): return x - x // 1                     # the point exp(2 pi i x) of the circle, 0 <= x < 1
    def point(p, t, a, J): return [frac((F(t)+a)/p**j) for j in range(J)]     # time t after the point a of the fiber Z_p
    for p in (2, 3, 5):
        J = 5; quarter = [F(k, 4) for k in range(-9, 10)]
        for t in quarter:
            x = point(p, t, 0, J)
            assert all(frac(p*x[j+1]) == x[j] for j in range(J-1))            # x_j = x_(j+1)^p
            assert (x[0] == 0) == (t.denominator == 1)                        # the fiber over 1 is met at integer times
        fiber = {tuple(point(p, 0, a, J)) for a in range(p**J)}
        assert len(fiber) == p**(J-1)                                         # residues modulo p^(J-1), a stage of Z_p
        assert all(point(p, 1, a, J) == point(p, 0, a+1, J) for a in range(p**J))              # first return adds one
        assert all(point(p, t+1, a, J) == point(p, t, a+1, J) for t in quarter for a in range(9))  # gluing of DY03, L = 1
        same = [(t, a) for t in quarter for a in range(p**2) if point(p, t, a, J) == [0]*J]
        assert all(t.denominator == 1 and (t+a) % p**(J-1) == 0 for t, a in same)              # and no other identification
        period = [next(t for t in range(1, p**j+1) if frac(F(t, p**j)) == 0) for j in range(J)]
        assert period == [p**j for j in range(J)]                             # every projection is periodic
        T = p**(J-1)                                                          # a period of the first J stages
        assert point(p, T, 0, J) == [0]*J and point(p, T, 0, J+1) != [0]*(J+1)     # the next stage breaks it
        # tempting: coordinates exp(2 pi i t p^j). They satisfy x_(j+1) = x_j^p, and the orbit closes at time 1
        wrong = [frac(F(1)*p**j) for j in range(9)]
        assert wrong == [0]*9 and point(p, 1, 0, 9) != [0]*9


def dy16_1():
    """The local factor decides the flat bundle for return maps of finite order and not for a unipotent
    block."""
    from itertools import permutations
    def sign(s): return (-1)**sum(s[i] > s[j] for j in range(len(s)) for i in range(j))
    def factor(A):                       # coefficients of det(1-T A), T = p^(-s). The empty matrix gives [1]
        n = len(A); out = [0]*(n+1)
        for s in permutations(range(n)):
            poly = [sign(s)]
            for i in range(n):           # multiply by the entry (i, s(i)) of 1-T A
                c, d = int(i == s[i]), -A[i][s[i]]
                poly = [c*x + d*y for x, y in zip(poly+[0], [0]+poly)]
            out = [x+y for x, y in zip(out, poly)]
        return out
    chi = {p: 1 if p % 4 == 1 else -1 for p in (3, 5, 7, 13)}       # i -> i^p on Q(i)
    assert factor([[1]]) == [1, -1] and factor([[chi[3]]]) == [1, 1] and factor([[chi[5]]]) == [1, -1]
    fixed = lambda signs: sum(s == 1 for s in signs)                # inertia at 2 acts on a line by the last sign
    line, square = (1, -1), (1, (-1)*(-1))
    assert factor([]) == [1] and fixed({line[1]}) == 0              # no invariants of the sign line at 2, factor 1
    assert fixed({square[1]}) == 1 != fixed({line[1]})**2           # tensor first, then take invariants
    S = list(permutations(range(4)))
    matrix = lambda s: [[int(s[j] == i) for j in range(4)] for i in range(4)]
    conjugates = lambda s: {tuple(g[s[g.index(i)]] for i in range(4)) for g in S}
    classes = {}
    for s in S: classes.setdefault(tuple(factor(matrix(s))), set()).add(s)
    assert len(classes) == 5 and all(c == conjugates(min(c)) for c in classes.values())     # finite order: factor decides
    U, I = [[1, 1], [0, 1]], [[1, 0], [0, 1]]                       # tempting: for every return map. U is not of finite order
    assert factor(U) == factor(I) == [1, -2, 1] and U != I          # and the identity is conjugate to itself only


def dy13_1():
    """Index 0, 1, −1 of the three subspaces, kept by maps with g(L)=L and raised by multiplication by z."""
    import random
    p=10007; M=5; n=2*M; random.seed(1)            # window z^-M .. z^(M-1). W = listed vectors plus all powers below the window
    def rank(A):
        A=[r[:] for r in A]; r=0
        for c in range(n):
            i=next((i for i in range(r,len(A)) if A[i][c]%p),None)
            if i is None: continue
            A[r],A[i]=A[i],A[r]; u=pow(A[r][c],-1,p)
            for j in range(r+1,len(A)):
                q=A[j][c]*u%p; A[j]=[(a-q*b)%p for a,b in zip(A[j],A[r])]
            r+=1
        return r
    e=lambda i:[int(j==i+M) for j in range(n)]
    L=[e(i) for i in range(M)]; P=[e(-i) for i in range(1,M+1)]
    def kc(W): s=rank(W+L); return rank(W)+M-s, n-s # dimensions of W∩L and of k((z))/(W+L)
    act=lambda A,W:[[sum(w[i]*A[i][j] for i in range(n))%p for j in range(n)] for w in W]
    z=lambda W:[[0]+w[:-1] for w in W]+[e(-M)]      # multiplication by z, one power from below enters the window
    assert [kc(W) for W in (P,P+[e(0)],P[1:])]==[(0,0),(1,0),(0,1)]                            # the Check: index 0, 1, -1
    assert kc(z(P[1:]))==kc(P) and kc(z(P))==(1,0)  # z raises the index, so not every automorphism keeps it
    for W in (P,P+[e(0)],P[1:],P[1:]+[e(0)]):
        A=[[random.randrange(1,p) if j>=M or i<M else 0 for j in range(n)] for i in range(n)]   # random g with g(L)=L
        assert rank(A)==n and kc(act(A,W))==kc(W)   # these keep kernel and cokernel
    swap=[e(i-M) for i in range(n)]; swap[M-1],swap[M]=swap[M],swap[M-1]                       # exchange z^-1 and 1
    assert kc(act(swap,P))==(1,1)                   # index zero outside the big cell


def dy13_2():
    """Krichever data on y²=f(x) have index d+1−g, on the affine line the kernel is infinite-dimensional."""
    # y^2=f(x) with deg f=2g+1, p the point at infinity, z a coordinate there. The functions regular off p are k[x]+k[x]y,
    # with a basis of distinct pole orders 2i and 2i+2g+1. The generator z^-d of O(d p) at p turns pole order m into exponent d-m.
    def W(g,d,B=60): return {d-2*i for i in range(B)}|{d-2*i-2*g-1 for i in range(B)}      # lowest exponents of a basis of W
    def kernel(E): return sum(e>=0 for e in E)                          # dim of W∩k[[z]] = h^0
    def cokernel(E,B=40): return sum(e not in E for e in range(-B,0))   # dim of k((z))/(W+k[[z]]) = h^1
    for g in range(6):
        for d in range(-4,14):
            E=W(g,d); assert kernel(E)-cokernel(E)==d+1-g               # index = degree + 1 - genus
            if d>2*g-2: assert cokernel(E)==0
            if d<0: assert kernel(E)==0
    assert (kernel(W(1,0)),cokernel(W(1,0)))==(1,1)                     # genus 1, trivial bundle: index 0 outside the big cell
    assert [kernel(W(3,0,B)) for B in (20,40,80)]==[1,1,1]              # complete curve: the kernel is finite-dimensional
    affine=lambda B:set(range(-B,B))                                    # affine line with p=0: functions off p are k[z,1/z]
    assert [kernel(affine(B)) for B in (20,40,80)]==[20,40,80]          # not complete: the kernel k[z] has infinite dimension


def dy15_1():
    """Filtered colimits of sets commute with products, others need not, and lim colim differs from colim
    lim."""
    from itertools import product
    def colim(X,s):                                  # colimit in Set over one object with endomorphism s: X modulo x ~ s(x)
        cls={x:frozenset([x]) for x in X}
        for x in X:
            c=cls[x]|cls[s(x)]
            for y in c: cls[y]=c
        return set(cls.values())
    X=(0,1,2); XX=list(product(X,X))
    both=lambda s:(lambda q:(s(q[0]),s(q[1])))
    idem=lambda x:min(x,1)                           # the category {1,idem} is filtered, since idem∘1 = idem∘idem
    swap=lambda x:(1,0,2)[x]                         # the category {1,swap} is not filtered
    assert idem(idem(2))==idem(2) and all(swap(swap(x))==x for x in X)
    order=lambda s:(len(colim(XX,both(s))),len(colim(X,s))**2)      # colim of the product, product of the colims
    assert order(idem)==(4,4)                        # filtered colimits commute with finite limits
    assert order(swap)==(5,4)                        # without filteredness the order of limit and colimit matters
    # DY15: Hom in Ind(C) is lim_i colim_j Hom(X_i,Y_j). Test the identity of X=Y=(k^n, append zero).
    lands=lambda i,j:all(c<j for c in range(i))      # the first i basis vectors lie in stage j
    assert all(any(lands(i,j) for j in range(i+1)) for i in range(60))            # each source stage has its target stage
    assert not any(all(lands(i,j) for i in range(j+2)) for j in range(60))        # wrong order colim_j lim_i loses the identity


def dy21_1():
    """The all-ones family lies in the limit, and exchanging limit and colimit breaks the morphism formula."""
    from itertools import product
    def limit(sets,maps):                            # limit in Set: families compatible with all maps (source, target, function)
        return [c for c in product(*sets) if all(f(c[s])==c[t] for s,t,f in maps)]
    k=(0,1); T=[list(product(k,repeat=n)) for n in range(5)]
    L=limit(T,[(n+1,n,lambda v:v[:-1]) for n in range(4)])          # truncation tower
    assert tuple((1,)*n for n in range(5)) in L and all(len({c[n] for c in L})==2**n for n in range(5))
    assert limit([k,k],[(0,1,lambda x:x),(0,1,lambda x:1-x)])==[]   # nonempty finite sets, index not cofiltered: empty limit
    for B in (1,2,3,4):                              # tower of infinite sets N with x -> x+1: x_0=x_B+B, so no family has x_0<B
        assert limit([range(B)]*(B+1),[(n+1,n,lambda x:x+1) for n in range(B)])==[]
    # matrices a(row, column) on k^n for all n. S is the partial sum operator (Sx)_r = x_0+...+x_r
    S=lambda r,c:int(c<=r); St=lambda r,c:S(c,r)
    def pro(a,j,n): return max([c+1 for r in range(j) for c in range(n) if a(r,c)],default=0)  # inputs needed for j outputs
    def ind(a,i,n): return max([r+1 for c in range(i) for r in range(n) if a(r,c)],default=0)  # outputs reached by i inputs
    stage=lambda f,a:all(f(a,s,40)==f(a,s,80) for s in range(1,20))             # a finite stage exists: no growth with n
    assert stage(pro,S) and stage(ind,St)            # S acts on the pro-object, its transpose on the ind-object
    assert not stage(ind,S) and not stage(pro,St)    # with the roles of limit and colimit exchanged both fail


def dy19_1():
    """Entries 1/n are Hilbert–Schmidt, 1/√n only compact, and the index jumps in a strong limit."""
    from fractions import Fraction as F
    # Graph W of T e_n = t_n f_n with orthonormal bases. The unit vector of W over e_n is (e_n+t_n f_n)/sqrt(1+t_n^2).
    def minus(t2,N): return sum(t2(n)/(1+t2(n)) for n in range(1,N+1))   # squared Hilbert-Schmidt norm of W -> H_-, N terms
    a=lambda n:F(1,n*n)                              # squares of t_n = 1/n
    b=lambda n:F(1,n)                                # squares of t_n = 1/sqrt(n)
    for m in range(1,10):
        assert minus(a,2**m)<2-F(1,2**m)             # bounded: this graph belongs to the restricted Grassmannian
        assert minus(b,2**m)>=F(m,2)                 # unbounded: this graph does not
    assert all(sum(b(n)>=F(1,q) for n in range(1,500))==q for q in range(1,20))   # yet entries tend to 0, so this map is compact
    for t in (F(1,3),F(1),F(5,2)):                   # P_W-P_+ on the plane spanned by e_n and f_n
        d=1/(1+t*t); D=[[d-1,t*d],[t*d,t*t*d]]
        assert sum(x*x for r in D for x in r)==2*t*t/(1+t*t)             # so P_W-P_+ is Hilbert-Schmidt iff T is
    # W(n) = indices of the basis vectors that span W_n inside H_+, all k != n. Kernel 0, cokernel spanned by the others
    W=lambda n,N:[k for k in range(1,N) if k!=n]
    index=lambda n,N:len(W(n,N))-(N-1)
    gap=lambda n,v:sum(x*x for k,x in enumerate(v,1) if k not in W(n,len(v)+1))    # squared norm of (P_+ - P_W_n)v
    v=[F(1,2**k) for k in range(1,30)]
    assert all(index(n,99)==-1 for n in range(1,30)) and gap(29,v)<F(1,10**17)      # W_n -> H_+ strongly, index -1, not 0
    assert all(gap(n,[int(k==n) for k in range(1,40)])==1 for n in range(1,40))     # the norm distance stays 1


def dy17_1():
    """exp(tx) has derivative x·exp(tx), while |t| and a separately smooth family fail to be smooth curves."""
    from fractions import Fraction as F
    from math import factorial
    # exp(tx) as a power series in t and x, coefficients {(i,j): c} of t^i x^j
    E={(i,i):F(1,factorial(i)) for i in range(12)}
    dt=lambda f:{(i-1,j):i*c for (i,j),c in f.items() if i}
    x=lambda f:{(i,j+1):c for (i,j),c in f.items()}
    low=lambda f:{k:c for k,c in f.items() if k[1]<=11}
    assert dt(E)==low(x(E))                          # the curve t -> exp(t.) has derivative x exp(tx)
    q=lambda h:F(abs(h))/h                           # difference quotient of c(t)(x)=|t| at t=0, every x
    assert {q(F(1,n)) for n in range(1,50)}=={1} and {q(F(-1,n)) for n in range(1,50)}=={-1}       # no derivative at t=0
    # c(t)(x)=tx/(t^2+x^2), c(0)=0: smooth in x for fixed t and smooth in t for fixed x
    c=lambda t,x:F(0) if t==0 else F(t*x)/(t*t+x*x)
    for i in range(1,30):
        a=F(i,7); assert all(abs(c(F(1,n),a))<=F(1,n)/a for n in range(1,60))   # each evaluation tends to c(0)(a)=0
    assert all(c(F(1,n),F(1,n))==F(1,2) for n in range(1,60))    # sup over x stays 1/2: no continuous curve in C^oo(R,R)


def dy10_1():
    """Fixing both endpoints is a pullback, and the contraction of based paths leaves it."""
    from itertools import product
    V = range(4)                               # a path is a walk of three steps in a 4-cycle with resting steps
    P = [w for w in product(V, repeat=4) if all((a - b) % 4 != 2 for a, b in zip(w, w[1:]))]
    ends = lambda w: (w[0], w[-1])
    x, y = 0, 2
    F = [(w, s) for w in P for s in "*" if ends(w) == (x, y)]   # pullback of the endpoint map along (x,y)
    assert len(P) == 108 and len(F) == 6
    def lifts(C, f):                           # maps T -> C over f: T -> P and T -> *
        return [u for u in product(C, repeat=len(f)) if all(c[0] == w and c[1] == "*" for c, w in zip(u, f))]
    fix = [w for w, _ in F]
    for w in P: assert len(lifts(F, [w])) == (1 if ends(w) == (x, y) else 0)
    for f in product(fix, repeat=2): assert len(lifts(F, f)) == 1
    Q = [(w, "*") for w in P]                  # the product drops the condition on the endpoints
    assert any(ends(w) != (x, y) and len(lifts(Q, [w])) == 1 for w in P)
    start = [w for w in P if w[0] == x]        # fixing one endpoint only gives a larger space
    assert len(start) == 27
    cut = lambda w, s: tuple(w[min(t, s)] for t in range(4))    # stop after s steps
    assert all(cut(w, s) in start for w in start for s in range(4)) and all(cut(w, 0) == (x,)*4 for w in start)
    assert any(ends(cut(w, s)) != (x, y) for w in fix for s in range(4))     # the other endpoint moves


def dy11_1():
    """Energy is constant on rotation orbits and changes under another reparametrization."""
    from fractions import Fraction as F
    I = [(1, 0), (0, 1), (-1, 0), (0, -1)]                       # powers of i
    mul = lambda z, w: (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
    speed = lambda a: {0: (F(1), F(0)), 1: (a/2, F(0)), -1: (a/2, F(0))}   # 1 + a cos t
    turn = lambda c, j: {k: mul(v, I[k*j % 4]) for k, v in c.items()}      # rotate by j quarter turns
    def mean(c, d):                                               # mean of a product over the circle
        t = [mul(v, d.get(-k, (0, 0))) for k, v in c.items()]
        return (sum(z[0] for z in t), sum(z[1] for z in t))
    for a in (F(0), F(1, 2), F(-1, 3)):                           # the loop t + a sin t with |a| < 1
        c = speed(a)
        assert c[0] == (1, 0)                                     # degree one, a reparametrization of t
        assert all(mean(turn(c, j), turn(c, j)) == mean(c, c) == (1 + a*a/2, 0) for j in range(4))
    assert mean(speed(F(1, 2)), speed(F(1, 2))) != mean(speed(F(0)), speed(F(0)))   # 9/8 and 1
    stab = lambda n, N: [k for k in range(N) if n*k % N == 0]     # rotations by k/N that fix z^n
    for n in (1, 2, 3, -4, 6):
        S = stab(n, 5*abs(n))
        assert len(S) == abs(n) and all((p - q) % (5*abs(n)) in S for p in S for q in S)
    assert len(stab(0, 30)) == 30                                 # constant loop: every rotation


def dy18_1():
    """Smash product and pointed maps are adjoint, with unit and counit."""
    from itertools import product
    def pointed(a, b): return [(0,) + t for t in product(range(b), repeat=a - 1)]      # maps with 0 -> 0
    nrm = lambda b, s: (b, s) if b and s else (0, 0)
    for B, S, M in ((3, 2, 3), (2, 3, 3), (3, 3, 2)):
        X = [(0, 0)] + [(b, s) for b in range(1, B) for s in range(1, S)]               # smash product
        L = pointed(S, M)                                                               # Map_*(S, M)
        left = [dict(zip(X, (0,) + t)) for t in product(range(M), repeat=len(X) - 1)]   # B ^ S -> M
        right = [((0,)*S,) + t for t in product(L, repeat=B - 1)]                       # B -> L
        eta = [tuple(nrm(b, s) for s in range(S)) for b in range(B)]                    # unit
        eps = lambda g, s: g[s]                                                         # counit
        curry = lambda f: tuple(tuple(f[p] for p in eta[b]) for b in range(B))
        back = lambda h: {(b, s): eps(h[b], s) for b, s in X}
        assert all(back(curry(f)) == f for f in left) and all(curry(back(h)) == h for h in right)
        assert all(eps(eta[b], s) == (b, s) for b, s in X)                              # triangle 1
        assert all(tuple(eps(g, s) for s in range(S)) == g for g in L)                  # triangle 2
        assert len(left) == len(right) == M**((B - 1)*(S - 1))
        assert M**(B*S - 1) != len(right)      # pointed maps out of the product B x S are too many


def dy12_1():
    """A family of functions on the circle can be smooth at every point and still jump."""
    from fractions import Fraction as F
    sin = lambda u: 2*u/(1 + u*u)                      # rational points of the circle, u = tan(x/2)
    cos = lambda u: (1 - u*u)/(1 + u*u)
    f = lambda s, u: s*sin(u)/(s*s + sin(u)**2) if s or sin(u) else F(0)
    g = lambda s, u: s*sin(u) + s*s*cos(u)             # smooth on the product
    U = [F(k, 7) for k in range(-21, 22)]
    for n in range(2, 40):
        v = F(1, n); s = sin(v)
        assert all(abs(f(s, u)) <= abs(s/sin(u)) for u in U if sin(u)) and f(s, F(0)) == 0   # pointwise to 0
        assert f(s, v) == F(1, 2) and all(abs(f(s, u)) <= F(1, 2) for u in U + [v])          # supremum 1/2
        assert all(abs((g(s, u) - g(F(0), u))/s - sin(u)) <= s for u in U + [v])             # uniform derivative
    assert all(f(F(0), u) == 0 for u in U)


def dy14_1():
    """The periodic Laplace kernel has dimension one, without a boundary condition it has dimension two."""
    from fractions import Fraction as F
    def rank(M):
        M = [list(map(F, r)) for r in M]; r = 0
        for c in range(len(M[0])):
            p = next((i for i in range(r, len(M)) if M[i][c]), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]
            for i in range(len(M)):
                if i != r and M[i][c]: q = M[i][c]/M[r][c]; M[i] = [a - q*b for a, b in zip(M[i], M[r])]
            r += 1
        return r
    for n in range(6):
        modes = [(0, 'c')] + [(k, t) for k in range(1, n + 1) for t in 'cs']
        L = [[k*k if i == j else 0 for j in range(len(modes))] for i, (k, _) in enumerate(modes)]
        assert len(modes) == 2*n + 1 and len(modes) - rank(L) == 1
    m = 5                                                    # polynomials of degree < 5 on [0,1]
    D2 = [[i*(i-1) if j == i - 2 else 0 for i in range(m)] for j in range(m - 2)]
    val = lambda x: [F(x)**i for i in range(m)]
    der = lambda x: [i*F(x)**(i-1) if i else 0 for i in range(m)]
    minus = lambda u, v: [a - b for a, b in zip(u, v)]
    kernel = lambda rows: m - rank(D2 + rows)
    assert kernel([]) == 2                                   # affine functions: the interval is not closed
    assert kernel([val(0), val(1)]) == 0 and kernel([der(0), der(1)]) == 1
    assert kernel([minus(val(1), val(0)), minus(der(1), der(0))]) == 1    # periodic, the circle


def dy20_1():
    """Gauge orbits on a lattice circle: set count m, groupoid count 1."""
    from itertools import product
    from fractions import Fraction as F
    def model(n, m):                                      # n edges on a circle, structure group Z/m
        A = list(product(range(m), repeat=n))             # connections, and gauge functions
        act = lambda g, a: tuple((a[e] + g[(e + 1) % n] - g[e]) % m for e in range(n))
        left, orbits = set(A), []
        while left:
            a = min(left); O = {act(g, a) for g in A}; left -= O
            orbits.append((O, [g for g in A if act(g, a) == a]))
        return A, orbits
    for n, m in ((1, 3), (3, 2), (3, 3), (4, 3), (2, 5)):
        A, orbits = model(n, m)
        hol = [{sum(a) % m for a in O} for O, _ in orbits]
        assert all(len(h) == 1 for h in hol) and len(set.union(*hol)) == len(orbits) == m   # holonomy classifies
        assert all(len(S) == m and all(len(set(g)) == 1 for g in S) for _, S in orbits)     # constants
        mass = sum(F(1, len(S)) for _, S in orbits)
        assert mass == F(len(A), len(A)) == 1             # connections divided by gauge functions
        assert mass != len(orbits)                        # the orbit set has m elements


def ma01_1():
    """The permutation module of ℚ(i) splits into unit and sign, and forgetting the action or keeping only
    Frobenius at 5 merges the two lines."""
    from fractions import Fraction as F
    from itertools import product
    mul=lambda A,B:[[sum(a*b for a,b in zip(r,k)) for k in zip(*B)] for r in A]
    I=[[1,0],[0,1]]; c=[[0,1],[1,0]]                       # conjugation on the two embeddings of Q(i)
    P,M=[[[F(I[i][j]+s*c[i][j],2) for j in (0,1)] for i in (0,1)] for s in (1,-1)]
    assert mul(P,P)==P and mul(M,M)==M and mul(P,M)==mul(M,P)==[[0,0],[0,0]]
    assert [[a+b for a,b in zip(r,s)] for r,s in zip(P,M)]==I
    assert mul(c,P)==P and mul(c,M)==[[-x for x in r] for r in M]                    # unit line and sign line
    assert any(x.denominator==2 for r in M for x in r)     # the splitting needs 1/2, over the integers it fails
    def frob(p):                                           # x -> x^p on the roots of x^2+1, computed in F_p[x]/(x^2+1)
        r=(1,0)
        for _ in range(p): r=(-r[1]%p,r[0])
        return I if r==(0,1) else c
    assert frob(3)==c and [frob(p)==c for p in (5,7,11,13)]==[False,True,True,False] # interchanged exactly for p = 3 mod 4
    def homs(A,B):                                         # number of matrices T over F_3 with T A = B T
        n,m=len(A),len(B); n_=0
        for v in product(range(3),repeat=n*m):
            X=[v[i*n:i*n+n] for i in range(m)]
            n_+=all((a-b)%3==0 for r,s in zip(mul(X,A),mul(B,X)) for a,b in zip(r,s))
        return n_
    unit,sign=[[1]],[[-1]]
    assert homs(unit,sign)==1 and homs(unit,unit)==homs(sign,sign)==3                # only the zero map joins unit and sign
    assert homs(c,c)==3**2 and homs(frob(5),frob(5))==3**4                           # at 5 both lines carry the same action
    assert homs(unit,unit)!=homs(unit,sign)                # a fiber without the action would give equal numbers


def ma02_1():
    """H²(ℙ¹) is ℚℓ(−1): geometric Frobenius p counts points, the other twist and arithmetic Frobenius do
    not."""
    from fractions import Fraction as F
    from itertools import product
    arith=lambda p,n:F(p)**n; geom=lambda p,n:F(p)**-n     # Frobenius at p on Q_l(n), l different from p
    def points(p,N,eq=lambda v:0):                         # points of eq=0 in projective N-space over F_p
        return sum(any(v) and eq(v)%p==0 for v in product(range(p),repeat=N+1))//(p-1)
    for p in (2,3,5):
        line=points(p,1); quadric=points(p,3,lambda v:v[0]*v[3]-v[1]*v[2])           # P^1 and P^1 x P^1
        assert line==1+geom(p,-1)                          # H^0 + H^2 with H^2 = Q_l(-1)
        assert 1+geom(p,1)!=line!=1+arith(p,-1)            # wrong twist, wrong Frobenius
        assert quadric==1+2*geom(p,-1)+geom(p,-2) and geom(p,-1)**2==geom(p,-2)      # twists add under tensor product
        assert all(geom(p,n)**2==F(p)**w for n in range(-3,4) for w in [-2*n])       # absolute value p^(w/2) with w=-2n
    assert arith(3,1)==3 and arith(3,-1)==F(1,3) and arith(3,1)*arith(3,-1)==1       # the Check at p=3
    for k in range(1,7):                                   # the same on 5^k-th roots of unity, exponents modulo 5^k
        m=5**k; a,b=3%m,pow(3,-1,m)
        assert a*b%m==1 and a!=b                           # not self-inverse, so the direction of Frobenius matters
    assert (3*2)%5==1 and 1+geom(3,-1)+geom(3,-2)==points(3,2)                       # P^2: Q + Q(-1) + Q(-2)


def ma03_1():
    """Point × line and line × point are complementary projectors on ℙ¹, on an elliptic curve they do not
    fill the diagonal."""
    def mul(u,v):                                    # Z[h1,h2,h3]/(h_i^2), a monomial is the set of its indices
        w={}
        for m,x in u.items():
            for n,y in v.items():
                if not m&n: w[m|n]=w.get(m|n,0)+x*y
        return {k:x for k,x in w.items() if x}
    S=lambda *i:frozenset(i)
    def comp(A,B):                                   # B after A: pull back to three factors, intersect, push forward the middle one
        B={frozenset(i+1 for i in s):x for s,x in B.items()}
        return {frozenset(1 if i==1 else 2 for i in s-{2}):x for s,x in mul(A,B).items() if 2 in s}
    p0={S(1):1}; p2={S(2):1}; diag={S(1):1,S(2):1}   # point x line, line x point, and their sum
    assert comp(p0,p0)==p0 and comp(p2,p2)==p2 and comp(p0,p2)=={}==comp(p2,p0)
    graph=lambda d:{S(1):d,S(2):1}                   # class of the graph of t -> t^d
    deg=lambda A,B:mul(A,B).get(S(1,2),0)            # intersection number on P^1 x P^1
    for d in (2,3,4,7):                              # fixed points of t^d, seen over F_7, and infinity
        assert deg(graph(d),diag)==1+sum(pow(t,d,7)==t for t in range(7))==d+1
        assert comp(graph(d),graph(3))==graph(3*d)
    assert all(comp(diag,x)==x==comp(x,diag) for x in (p0,p2,graph(5)))              # the sum of the projectors is the identity
    act=lambda A,x:{frozenset(1 for i in s if i==2):y for s,y in mul(x,A).items() if 1 in s}
    one,pt={S():1},{S(1):1}
    assert act(p0,one)==one and act(p0,pt)=={} and act(p2,one)=={} and act(p2,pt)==pt  # degree zero, degree two
    assert deg(diag,diag)==2                         # 2-2g for g=0
    assert deg(diag,diag)!=2-2*1                     # on an elliptic curve the diagonal has square 0, so h^1 is missing


def ma11_1():
    """Classes of units in bidegree (1,1): −1 dies rationally, 2 survives, and graded ranks do not see it."""
    from fractions import Fraction as F
    def val(q,p):
        n,a,b=0,F(q).numerator,F(q).denominator
        while a%p==0: a//=p; n+=1
        while b%p==0: b//=p; n-=1
        return n
    cls=lambda q:tuple(val(q,p) for p in (2,3,5,7))  # class in Q^x ⊗ Q of a number built from these primes
    U=[s*F(2)**a*F(3)**b*F(5)**c*F(7)**d for s in (1,-1) for a in (-1,0,2) for b in (-1,0,1) for c in (0,1) for d in (-1,0)]
    assert all(cls(u*v)==tuple(x+y for x,y in zip(cls(u),cls(v))) for u in U for v in U)       # products give sums
    assert {u for u in U if not any(cls(u))}=={1,-1} # the class vanishes exactly for 1 and -1
    assert -1!=1 and (-1)**2==1 and not any(cls(-1)) # -1 is nonzero torsion in Q^x and dies after ⊗Q
    assert cls(2)==(1,0,0,0) and cls(8)==(3,0,0,0)
    def frob(a,p=7,l=3):                             # Frobenius at p on the extension of 1 by mu_l made from a^(1/l)
        z=next(x for x in range(2,p) if pow(x,l,p)==1)
        t=pow(a,(p-1)//l,p)                          # it multiplies a^(1/l) by t
        return ((p%l,next(k for k in range(l) if pow(z,k,p)==t)),(0,1))
    pure=lambda M:(M[0][0],M[1][1])                  # the graded pieces
    assert pure(frob(2))==pure(frob(1))==(1,1)       # graded ranks and graded actions agree
    assert frob(2)!=frob(1)==((1,0),(0,1))           # the extension made from 2 does not split
    assert frob(-1)==frob(1)==frob(8)                # -1 and 8 are cubes


def ma12_1():
    """The exchange on E × E has a sign, so Sym² of h¹(E) has rank one and Λ² has rank three."""
    from itertools import combinations
    def wedge(u,v):                                  # exterior algebra on 0:x1 1:y1 2:x2 3:y2, monomials are sorted tuples
        w={}
        for a,s in u.items():
            for b,t in v.items():
                if set(a)&set(b): continue
                m=a+b; sg=(-1)**sum(m[i]>m[j] for i,j in combinations(range(len(m)),2))
                k=tuple(sorted(m)); w[k]=w.get(k,0)+sg*s*t
        return {k:c for k,c in w.items() if c}
    def ring(f,u):                                   # the ring map that sends generator i to f[i]
        r={}
        for m,c in u.items():
            t={():c}
            for i in m: t=wedge(t,f[i])
            for k,d in t.items(): r[k]=r.get(k,0)+d
        return {k:c for k,c in r.items() if c}
    g=lambda i:{(i,):1}
    swap=[g(2),g(3),g(0),g(1)]; diagonal=[g(0),g(1),g(0),g(1)]        # exchange of the factors, restriction to the diagonal
    B=[(0,2),(0,3),(1,2),(1,3)]                      # basis of H^1 ⊗ H^1 inside H^2(E x E)
    tr=sum(ring(swap,{b:1}).get(b,0) for b in B)
    assert tr==-2 and ((4+tr)//2,(4-tr)//2)==(1,3)   # ranks of Sym^2 and Λ^2 of h^1(E) for the usual swap
    w={(0,3):1,(1,2):-1}                             # x1 y2 - y1 x2
    assert ring(swap,w)==w and ring(diagonal,w)=={(0,1):2}            # the symmetric square maps onto H^2(E)
    bare=sum((i,j)==(j,i) for i in (0,1) for j in (0,1))              # exchange on the bare vector space, no sign
    assert ((4+bare)//2,(4-bare)//2)==(3,1)!=((4+tr)//2,(4-tr)//2)    # there the exterior square is the line


def ma12_2():
    """y²=x³−x has 4 points over 𝔽₃ and 16 over 𝔽₉, which fixes the sign in 1+3T²."""
    def count(p,n):                                  # points of y^2=x^3-x over F_p (n=1) or over F_p(i) (n=2, p = 3 mod 4)
        K=[(a,b) for a in range(p) for b in (range(p) if n==2 else (0,))]
        mul=lambda u,v:((u[0]*v[0]-u[1]*v[1])%p,(u[0]*v[1]+u[1]*v[0])%p)
        squares={}
        for y in K: s=mul(y,y); squares[s]=squares.get(s,0)+1
        total=1                                      # the point at infinity
        for x in K:
            c=mul(mul(x,x),x); total+=squares.get(((c[0]-x[0])%p,(c[1]-x[1])%p),0)
        return total
    assert [(x**3-x)%3 for x in range(3)]==[0,0,0] and count(3,1)==4
    a=3+1-count(3,1)                                 # trace of geometric Frobenius on H^1
    assert a==0
    def predict(a,d,q): return q*q+1-(a*a-2*d)       # from 1-aT+dT^2, the squared eigenvalues sum to a^2-2d
    assert count(3,2)==predict(a,3,3)==16            # 1+3T^2
    assert 3+1-a==4 and predict(a,-3,3)==4!=count(3,2)                # 1-3T^2 also gives 4 over F_3 but fails over F_9
    for p in (7,11,19): assert count(p,1)==p+1 and count(p,2)==predict(0,p,p)==(p+1)**2
    assert count(5,1)==8 and 5+1-count(5,1)==-2      # at 5 the trace is not zero


def ma06_1():
    """Rank-one shtukas on y² = x³ − x over 𝔽₃ exist for every pair of rational legs, never on the trivial
    bundle."""
    # E: y^2 = x^3 - x over F_3. A degree-zero bundle L is a point of E, and sigma^*L is its Frobenius.
    F = [(a, b) for a in range(3) for b in range(3)]                       # a + bi in F_9
    add = lambda u, v: ((u[0]+v[0]) % 3, (u[1]+v[1]) % 3)
    neg = lambda u: (-u[0] % 3, -u[1] % 3)
    mul = lambda u, v: ((u[0]*v[0]-u[1]*v[1]) % 3, (u[0]*v[1]+u[1]*v[0]) % 3)
    inv = lambda u: next(v for v in F if mul(u, v) == (1, 0))
    cube = lambda u: mul(u, mul(u, u))
    E = [None] + [(x, y) for x in F for y in F if mul(y, y) == add(cube(x), neg(x))]
    def plus(P, Q):
        if P is None or Q is None: return Q if P is None else P
        (x, y), (u, v) = P, Q
        if x == u and add(y, v) == (0, 0): return None
        s = mul(neg((1, 0)), inv(add(y, y))) if P == Q else mul(add(v, neg(y)), inv(add(u, neg(x))))
        w = add(mul(s, s), neg(add(x, u)))
        return w, add(mul(s, add(x, neg(w))), neg(y))
    Frob = lambda P: P and (cube(P[0]), cube(P[1]))
    rational = [P for P in E if Frob(P) == P]
    assert (len(E), len(rational)) == (16, 4)
    for x, y in [(x, y) for x in rational for y in rational if x != y]:
        D = plus(x, y and (y[0], neg(y[1])))                               # class of x - y
        L = [P for P in E if Frob(P) == plus(P, D)]                        # L(x-y) = sigma^*L
        assert len(L) == len(rational)                                     # shtukas exist, one torsor under Pic^0(F_3)
        assert None not in L                                               # the trivial bundle of the P^1 example fails
        assert not set(L) & set(rational)                                  # so does every bundle defined over F_3


def ma13_1():
    """Order does not classify rank-one local shtukas over 𝔽₄, and the inverted arrow has order −1 at x."""
    # Units b of K[[z]] modulo z^3 up to b -> g^-1 b sigma(g), q = 2. sigma squares coefficients and fixes z.
    from itertools import product
    M, N = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]], 3      # F_4 = {0,1,w,w+1}, addition is xor
    def mul(a, b):
        c = [0]*N
        for i in range(N):
            for j in range(N-i): c[i+j] ^= M[a[i]][b[j]]
        return tuple(c)
    sigma = lambda a: tuple(M[x][x] for x in a)
    def classes(K):
        U = [a for a in product(K, repeat=N) if a[0]]
        inv = {a: next(b for b in U if mul(a, b) == (1, 0, 0)) for a in U}
        return U, {frozenset(mul(mul(inv[g], b), sigma(g)) for g in U) for b in U}
    U, C = classes(range(4))
    assert len(U) == 48 and len(C) == 4                 # all 48 matrices have order 0
    assert not len(C) == 1                              # so the order alone is no complete invariant
    norm = lambda b: mul(b, sigma(b))
    assert all(len({norm(b) for b in c}) == 1 for c in C) and len({norm(b) for b in U}) == 4
    V, D = classes(range(2))
    assert len(D) == len(V) == 4                        # over F_q a change of basis changes nothing
    # P^1 over F_5, legs x=1, y=2, f=(t-1)/(t-2). sigma^*L -> L is division by f, and 1/f is a frame of O(x-y).
    order = lambda zero, pole, a: ((a-zero) % 5 == 0) - ((a-pole) % 5 == 0)
    assert (order(2, 1, 1), order(2, 1, 2)) == (-1, 1)  # inverted arrow, order -1 at x and +1 at y
    assert (order(1, 2, 1), order(1, 2, 2)) != (-1, 1)  # the uninverted arrow has the opposite signs


def ma18_1():
    """Rows over 𝔽_{p²} detect descent of a line, rows over 𝔽_p do not."""
    # Lines in k^2 for k of order p^2: a row t against its entrywise p-power.
    from itertools import product
    for p, (c, d) in {2: (1, 1), 3: (0, 2), 5: (0, 2)}.items():             # k = F_p[s] with s^2 = cs + d
        k = list(product(range(p), repeat=2)); one, zero = (1, 0), (0, 0)
        mul = lambda u, v: ((u[0]*v[0]+d*u[1]*v[1]) % p, (u[0]*v[1]+u[1]*v[0]+c*u[1]*v[1]) % p)
        power = {}
        for u in k:
            r = one
            for _ in range(p): r = mul(r, u)
            power[u] = r
        rank = lambda t, v: int(any(sum(z) % p for z in zip(mul(t[0], v[0]), mul(t[1], v[1]))))
        lines = [(one, a) for a in k] + [(zero, one)]
        rows = list(product(k, repeat=2)); prime = [t for t in rows if t[0][1] == t[1][1] == 0]
        passes = lambda v, R: all(rank(t, v) == rank((power[t[0]], power[t[1]]), v) for t in R)
        for v in lines: assert passes(v, rows) == (v[0][1] == v[1][1] == 0)  # equality for all rows is descent to F_p
        assert all(passes(v, prime) for v in lines)                          # rows over F_p accept every line
        assert not all(passes(v, rows) for v in lines)
        a = (0, 1); minus = lambda u: (-u[0] % p, -u[1] % p)
        assert rank((minus(a), one), (one, a)) == 0 and rank((minus(power[a]), one), (one, a)) == 1


def ma24_1():
    """Factor table of the sign line of ℚ(i) from point counts, and the reading of the return at 2."""
    # Euler factors of h^0(Spec Q(i)) from point counts of x^2+1=0, compared with unit times sign line, T = p^-s.
    from fractions import Fraction as Q
    D = 7
    def zeta(p):                                         # exp of the sum of N_n T^n/n
        N = lambda n: 1 if p == 2 else 1+(-1)**((p**n-1)//2)
        assert N(1) == sum((x*x+1) % p == 0 for x in range(p))
        a = [Q(1)]
        for m in range(1, D): a.append(sum(N(k)*a[m-k] for k in range(1, m+1))/m)
        return a
    geo = lambda c: [Q(c)**n for n in range(D)]          # 1/(1-cT)
    mul = lambda a, b: [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(D)]
    one = [Q(1)]+[Q(0)]*(D-1)
    for p, sign in {2: one, 3: geo(-1), 5: geo(1), 7: geo(-1), 13: geo(1)}.items():
        assert zeta(p) == mul(geo(1), sign)
    assert zeta(2) not in (mul(geo(1), geo(1)), mul(geo(1), geo(-1)))        # no sign +1 or -1 fits at 2
    chi = {pow(2, k, 5): 1j**k for k in range(4)}        # chi(2) = i on (Z/5)^x
    raw = pow(2, -1, 5)                                  # unit 1/2 left by the positive-time lift at p = 2
    assert raw == 3 and chi[raw] == -1j
    assert chi[pow(raw, -1, 5)] == chi[2] == 1j          # Frobenius is read on the inverse unit
    assert chi[raw] != chi[2] and chi[raw]**2 == chi[2]**2                   # a quadratic character hides the direction


def ma25_1():
    """ℤ/p² and 𝔽_p[t]/(t²) look alike, and only the second has a free derivation d(t)."""
    # Z/p^2 and F_p[t]/(t^2) have the same order, length and residue field. Sections of A + F_p -> A are a -> (a, d(a)).
    from itertools import product
    def derivations(p, add, mul):
        A = range(p*p)
        ok = lambda d: all(d[add(a, b)] == (d[a]+d[b]) % p and
                           d[mul(a, b)] == (a % p*d[b]+b % p*d[a]) % p for a in A for b in A)
        return [d for d in product(range(p), repeat=p*p) if d[0] == 0 and ok(d)]
    for p in (2, 3):
        integers = derivations(p, lambda a, b: (a+b) % (p*p), lambda a, b: a*b % (p*p))
        # a + bt is coded as a + p*b
        functions = derivations(p, lambda x, y: (x+y) % p+p*((x//p+y//p) % p),
                                lambda x, y: x*y % p+p*((x % p*(y//p)+x//p*(y % p)) % p))
        assert {d[p] for d in functions} == set(range(p)) and len(functions) == p     # d(t) is free
        assert integers == [(0,)*(p*p)]                  # d(1) = 0 leaves only d = 0
        assert len(integers) != len(functions)           # copying d/dt from the function field side fails


def ma07_1():
    """The sign character at 3 becomes the unit over 𝔽₉ and stays distinct over 𝔽₃."""
    # Unit and unramified sign line at p = 3 as Frobenius modules over W_k(F_9) = Z/3^k[i] and W_k(F_3) = Z/3^k.
    # An isomorphism is a unit u with phi(u) = -u. phi(a+bi) = a-bi, and phi is the identity over F_3.
    for k in (1, 2, 3):
        N = 3**k
        over9 = [(a, b) for a in range(N) for b in range(N)
                 if (a % 3 or b % 3) and (a, -b % N) == (-a % N, -b % N)]
        over3 = [a for a in range(N) if a % 3 and a == -a % N]
        assert (0, 1) in over9 and len(over9) == 2*3**(k-1)     # u = i works, so a field containing F_9 sees no sign
        assert over3 == []                                      # over F_3 the two lines differ
        assert not (over3 and over9)                            # "distinct everywhere" and "equal everywhere" both fail
        square = [a for a in range(N) if a % 3 and a == (-1)*(-1)*a % N]
        assert len(square) == 2*3**(k-1)                        # the tensor square is the unit over F_3 already
    # At p = 5 arithmetic Frobenius fixes i, so the return is +1 and this prime cannot tell the lines apart.
    assert [pow(-1, (p-1)//2) for p in (3, 5)] == [-1, 1]


def ma22_1():
    """Rank lost modulo p counts the positive elementary-divisor exponents of an integral image in its
    saturation and is bounded by the length."""
    from itertools import combinations, product
    from math import gcd
    def det(M): return M[0][0] if len(M) == 1 else sum((-1)**c*M[0][c]*det([r[:c]+r[c+1:] for r in M[1:]]) for c in range(len(M)))
    def dk(M, k):                       # k-th determinantal divisor, gcd of all k x k minors
        g = 0
        for R in combinations(range(len(M)), k):
            for C in combinations(range(len(M[0])), k): g = gcd(g, det([[M[i][j] for j in C] for i in R]))
        return g
    def vp(x, p): return 0 if x % p else 1 + vp(x // p, p)
    def rank_p(M, p):                   # rank over F_p by elimination, independent of the minors
        M, r = [[x % p for x in row] for row in M], 0
        for c in range(len(M[0])):
            k = next((i for i in range(r, len(M)) if M[i][c]), None)
            if k is None: continue
            M[r], M[k] = M[k], M[r]; inv = pow(M[r][c], -1, p)
            M = [v if i == r else [(x - v[c]*inv*y) % p for x, y in zip(v, M[r])] for i, v in enumerate(M)]; r += 1
        return r
    for e in product(range(-2, 3), repeat=6):  # u: Z^2 -> Z^3, A = u(Z_p^2), B = its saturation in Z_p^3
        u = [list(e[0:2]), list(e[2:4]), list(e[4:6])]; D = [1, dk(u, 1), dk(u, 2)]
        r = max(k for k in range(3) if D[k])
        for p in (2, 3, 5):
            ex = [vp(D[k], p) - vp(D[k-1], p) for k in range(1, r+1)]   # A has elementary divisors p^e in B
            assert r - rank_p(u, p) == sum(x > 0 for x in ex) <= sum(ex) == (vp(D[r], p) if r else 0)
    p, u = 3, [[1, 0], [0, 9]]; assert (2 - rank_p(u, p), vp(det(u), p)) == (1, 2)   # Check: defect 1, length 2, so 1/2 < 1 with N = 2
    assert 2 - rank_p(u, p) != vp(det(u), p)                            # wrong: rank lost equals the length


def ma23_1():
    """The split product bound holds for the permanent-marginal weights and fails for the admissible
    identity weights."""
    from fractions import Fraction as F
    from itertools import product
    from math import gcd
    def lhs(V):                     # N = 1, U = 0: product over the two steps of the saturation indices, exp of the left side
        (a, b), (c, d) = V          # columns v1 = (a, b), v2 = (c, d)
        g = gcd(a, b)               # step 1: saturated line Z(v1/g) over Z v1
        return g * abs((a//g)*d - (b//g)*c)   # step 2: Z^2 over Z(v1/g) + Z v2
    def exp_rhs_pow(V, W, D):       # exp(D * RHS(W)) for rational W with denominator D; entries w = n/D give (|v| D/n)^n
        out = F(1)
        for (j, i), n in W.items():
            if n: out *= F(abs(V[i][j]) * D, n) ** n
        return out
    for e in product(range(-3, 4), repeat=4):
        V = (e[:2], e[2:]); dt = e[0]*e[3] - e[1]*e[2]
        if not dt: continue
        assert lhs(V) == abs(dt)
        t1, t2 = abs(e[0]*e[3]), abs(e[1]*e[2]); per = t1 + t2            # permanent of |V| in the row-j, column-i layout
        W = {(0, 0): t1, (1, 1): t1, (1, 0): t2, (0, 1): t2}              # marginals of the permanent law, times per
        assert all(W[(j, i)] == 0 or V[i][j] for (j, i) in W)             # supported on nonzero entries, row and column sums 1
        assert exp_rhs_pow(V, W, per) >= lhs(V) ** per                    # the bound holds for the best weights
    V = ((1, -1), (1, 1))
    assert lhs(V) == 2 and exp_rhs_pow(V, {(0, 0): 1, (1, 1): 1}, 1) == 1 < 2   # identity weights are admissible but give 0 < log 2


def ma19_1():
    """Binomial tensor profile, 11/16 at n = 4, exact approach to 1/2, additive variance, and no limit 1/2
    when σ² = 0."""
    from fractions import Fraction as F
    from math import comb
    def law(m, n):                  # multiplicities of the total weight on the nth tensor power
        out = {0: 1}
        for _ in range(n):
            new = {}
            for a, x in out.items():
                for b, y in m.items(): new[a+b] = new.get(a+b, 0) + x*y
            out = new
        return out
    def at_or_above_mean(m, n):
        d, s = sum(m.values()), sum(w*x for w, x in m.items())
        return F(sum(v for k, v in law(m, n).items() if k*d >= n*s), d**n)
    L = law({0: 1, 1: 1}, 4)
    assert [L[k] for k in range(5)] == [1, 4, 6, 4, 1] and at_or_above_mean({0: 1, 1: 1}, 4) == F(11, 16)
    for n in range(1, 41):
        assert at_or_above_mean({0: 1, 1: 1}, n) == F(1, 2) + (0 if n % 2 else F(comb(n, n//2), 2**(n+1)))
    assert at_or_above_mean({0: 1, 1: 1}, 400) - F(1, 2) < F(1, 40)
    m = {0: 2, 3: 1}                # d = 3, mean 1, variance 2: tensor powers add means and variances
    for n in range(1, 7):
        L, t = law(m, n), 3**n
        mean = F(sum(k*v for k, v in L.items()), t)
        assert mean == n and F(sum(k*k*v for k, v in L.items()), t) - mean**2 == 2*n
    assert at_or_above_mean({5: 1}, 60) == 1                       # sigma^2 = 0: the fraction stays 1, so the hypothesis matters
    assert at_or_above_mean({0: 1, 1: 1}, 4) != F(1, 2)            # wrong: the value 1/2 already at finite n


def ma20_1():
    """Covariance of the block Gaussians is positive semidefinite, has rank at most the positive widths and
    survives refinement only with √h scaling."""
    from fractions import Fraction as F
    from itertools import combinations
    import random
    random.seed(5)
    def cov(C, h, s=lambda x: x):   # Y_i = sum_j c_ij sqrt(h_j) Z_j gives sum_j c_ij c_kj h_j; s replaces h_j
        return [[sum(a*b*s(w) for a, b, w in zip(r, q, h)) for q in C] for r in C]
    def det(M): return M[0][0] if len(M) == 1 else sum((-1)**c*M[0][c]*det([r[:c]+r[c+1:] for r in M[1:]]) for c in range(len(M)))
    def rank(M): return max([k for k in range(1, len(M)+1) for I in combinations(range(len(M)), k) for J in combinations(range(len(M)), k) if det([[M[i][j] for j in J] for i in I])] or [0])
    for _ in range(150):
        m, J = random.randint(1, 3), random.randint(1, 4)
        C = [[random.randint(-2, 2) for _ in range(J)] for _ in range(m)]
        h = [F(random.randint(0, 3), random.randint(1, 3)) for _ in range(J)]
        S = cov(C, h)
        assert rank(S) <= sum(x > 0 for x in h)                         # rank at most the number of positive widths
        assert all(det([[S[i][j] for j in I] for i in I]) >= 0 for k in range(1, m+1) for I in combinations(range(m), k))
        j = random.randrange(J); C2 = [r + [r[j]] for r in C]; h2 = h[:]; h2[j] /= 2; h2.append(h[j]/2)
        assert cov(C2, h2) == S                                         # refinement keeps the covariance
        if h[j] and any(r[j] for r in C):
            assert cov(C2, h2, lambda x: x*x) != cov(C, h, lambda x: x*x)   # wrong: scaling by h_j instead of sqrt(h_j)
    C, h = [[1, 1], [1, 1]], [F(1), F(1)]                               # two blocks and two variables, still singular
    assert det(cov(C, h)) == 0
    c = F(3); assert c*c*1 == 2*(c*c*F(1, 2))                           # Check, widths in units of log 2


def ma21_1():
    """The rank distance is a metric with 1-Lipschitz meet and join on all subspaces of 𝔽₂⁴, while equal
    dimension is not compatible with meet."""
    from fractions import Fraction as F
    from itertools import combinations
    def span(vs):
        S = {0}
        for v in vs: S |= {x ^ v for x in S}
        return frozenset(S)
    subs = sorted({span(c) for k in range(5) for c in combinations(range(1, 16), k)}, key=len)   # all 67 subspaces of F_2^4
    ix = {S: i for i, S in enumerate(subs)}; D = [len(S).bit_length() - 1 for S in subs]; n = len(subs)
    P = [[ix[span(list(S) + list(T))] for T in subs] for S in subs]; M = [[ix[S & T] for T in subs] for S in subs]
    dl = [[D[P[a][b]] - D[M[a][b]] for b in range(n)] for a in range(n)]
    assert n == 67 and all(D[P[a][b]] + D[M[a][b]] == D[a] + D[b] for a in range(n) for b in range(n))
    for a in range(n):
        for b in range(n):
            for c in range(n):
                assert dl[a][c] <= dl[a][b] + dl[b][c] and dl[M[a][c]][M[b][c]] <= dl[a][b] and dl[P[a][c]][P[b][c]] <= dl[a][b]
    x, y = ix[span([1])], ix[span([2])]
    assert D[x] == D[y] and D[M[x][x]] != D[M[y][x]]               # wrong: equal dimension is not compatible with meet
    for d in (2, 3):                                               # floor(a d^n) segments: nested, rank -> a
        for a, b in ((F(1, 3), F(1, 2)), (F(0), F(2, 7))):
            for k in range(1, 14):
                assert (a*d**k) // 1 <= (b*d**k) // 1 and 0 <= a - F((a*d**k) // 1, d**k) < F(1, d**k)
    alt = [F(k % 2) for k in range(1, 40)]                         # V, 0, V, 0, ...: no limit, the ultralimit depends on the ultrafilter
    assert set(alt[1::2]) == {0} and set(alt[0::2]) == {1}


def ma15_1():
    """Normal form of an idèle class: two rational multipliers clear the finite places, the sign picks one,
    and the real coordinate is then the norm."""
    from fractions import Fraction as Q
    from itertools import product
    S = (2, 3, 5)                                 # idele of Q that is a unit outside S, x = (real, x2, x3, x5)
    def v(x, p):
        n, d, k = x.numerator, x.denominator, 0
        while n % p == 0: n //= p; k += 1
        while d % p == 0: d //= p; k -= 1
        return k
    def finite(x):                                # product of the normalized absolute values at S
        m = Q(1)
        for p, c in zip(S, x[1:]): m *= Q(p)**(-v(c, p))
        return m
    def norm(x): return abs(x[0])*finite(x)
    R = [s*Q(2)**a*Q(3)**b*Q(5)**c for s in (1, -1) for a, b, c in product(range(-3, 4), repeat=3)]
    for x in product((Q(1), Q(-7, 3)), (Q(1), Q(2), Q(10, 7)), (Q(1), Q(9)), (Q(-1, 5), Q(3))):
        clear = [r for r in R if all(v(r*c, p) == 0 for p, c in zip(S, x[1:]))]
        assert len(clear) == 2 and sum(clear) == 0            # r and -r, the finite places leave the sign open
        r = max(clear, key=lambda r: r*x[0])
        assert r*x[0] == norm(x) > 0                          # real coordinate of the normal form
        assert all(norm([t*c for c in x]) == norm(x) for t in R)      # product formula, so classes have a norm
    # tempting: leave out the real place. Then the norm depends on the representative
    assert finite([Q(2)]*4) == Q(1, 2) != finite([Q(1)]*4)
    # tempting: the norm determines the class. (1; 1, 2, 1) and (1; 1, 1, 1) are two different normal forms
    one, y = (Q(1),)*4, (Q(1), Q(1), Q(2), Q(1))
    assert norm(y) == norm(one) == 1 and [r for r in R if [r*c for c in one] == list(y)] == []


def ma16_1():
    """Lift of the prime orbit at level N: the class with a zero at p closes after ord(p mod N) turns, and
    each turn multiplies the units by 1/p."""
    from fractions import Fraction as Q
    # Divide the adeles by Q* and by the finite units that are 1 mod N, with N prime to p.
    # x = (1; 0 at p, 1 elsewhere). Scaling by r > 0 fixes its class iff r is a unit at every l != p and r = 1 mod N.
    R = {Q(a, b) for a in range(1, 90) for b in range(1, 90)}
    def strip(n, p):
        while n % p == 0: n //= p
        return n
    def stabilizer(p, N):
        return {r for r in R if strip(r.numerator, p) == strip(r.denominator, p) == 1 and (r.numerator - r.denominator) % N == 0}
    def least(p, N): return min(r for r in stabilizer(p, N) if r > 1)
    def turn(u, p, N):                            # real coordinate 1 travels to p, then multiply everything by r = 1/p
        r = Q(1, p)
        assert p*r == 1
        return u*r.numerator*pow(r.denominator, -1, N) % N
    for p, N in ((2, 3), (2, 5), (2, 7), (3, 4), (3, 8), (5, 4), (5, 6), (7, 4), (7, 6)):
        u, k = turn(1, p, N), 1
        while u != 1: u, k = turn(u, p, N), k + 1
        assert least(p, N) == p**k                # the lift closes when the units have come back
        assert least(p, 1) == p                   # in the Riemann sector N = 1 the length is log p
        assert (p in stabilizer(p, N)) == (k == 1)
    # tempting: the lift closes after time log p as well
    assert [least(2, N) for N in (1, 3, 5, 7)] == [2, 4, 16, 8]
    # tempting: positive travel multiplies the units by p. It multiplies them by 1/p
    assert turn(1, 2, 5) == 3 and turn(1, 2, 7) == 4 and all(turn(2, 2, N) == 1 for N in (3, 5, 7))


def ma16_2():
    """The prime orbit is indiscrete in the quotient topology, while the class of the idèle 1 keeps its
    distance from the class with real coordinate 3."""
    from fractions import Fraction as Q
    from math import gcd
    # x = (1; 0 at p, 1 elsewhere). A basic neighborhood of x: real part within eps, component = 1 mod M at l != p.
    # r in Q* moves (s; 0 at p, 1 elsewhere) into it iff r is integral at every l != p, r = 1 mod M, |r s - 1| < eps.
    def moves(r, s, p, M, eps):
        d = r.denominator
        while d % p == 0: d //= p
        return d == 1 and (r.numerator - r.denominator) % M == 0 and abs(r*s - 1) < eps
    def find(s, p, M, eps):
        for j in range(80):
            k = p**j + M*round((p**j/s - p**j)/M)      # the number nearest to p^j/s in the class of p^j mod M
            if k > 0 and moves(Q(k, p**j), s, p, M, eps): return Q(k, p**j)
    for p in (2, 3, 5, 7):
        for s in (Q(1, 7), Q(3), Q(22, 7), Q(99, 100), Q(1000)):
            for M in (1, 11, 143, 7429):
                assert gcd(M, p) == 1 and find(s, p, M, Q(1, 10**6))
    assert find(Q(3), 2, 15, Q(1, 100)) == Q(683, 2048)
    # So every open set around one point of the orbit contains all points, although 3 is no power of 2:
    # a circle would keep log 3 at a positive distance from (log 2)Z.
    assert all(2**a != 3**b for a in range(1, 40) for b in range(1, 40))
    # tempting: the same for every class. Without a zero coordinate r must be integral at every prime, r in Z.
    assert min(abs(3*r - 1) for r in range(-99, 100) if r) == 2


def ma16_3():
    """Equal length and different monodromy at p = 3, and a sign character cannot tell the forward from the
    backward return."""
    # Flat lines over the circle C_p of length log p, glued by a character modulo N prime to p.
    # Values are powers of i, written as exponents mod 4.
    one = (1, {0: 0})
    sign = (4, {1: 0, 3: 2})                      # character of Q(i)
    chi = (5, {1: 0, 2: 1, 4: 2, 3: 3})           # order four, chi(2) = i
    for N, val in (sign, chi):                    # both are characters
        assert all((val[a] + val[b]) % 4 == val[a*b % N] for a in val for b in val)
    def unit(p, N, forward):                      # unit away from p after one turn, forward travel leaves 1/p
        return pow(p, -1, N) if forward else p % N
    def turn(p, line, forward=True):
        N, val = line
        return val[unit(p, N, forward)] if N > 1 else 0
    def length(p):                                # exp(length): least integer > 1 that is a unit at every prime but p
        return next(r for r in range(2, 100) if all(r % l for l in range(2, r + 1) if l % p and all(l % d for d in range(2, l))))
    # tempting: the length determines the return. C_3 carries two lines with returns +1 and -1
    assert length(3) == 3 and (turn(3, one), turn(3, sign)) == (0, 2)
    assert turn(5, one) == turn(5, sign) == 0     # at 5 the same two lines agree
    # tempting: test the direction with the sign character. It never sees it
    assert all(turn(p, sign) == turn(p, sign, False) for p in (3, 5, 7, 11, 13, 17, 19))
    assert (turn(2, chi), turn(2, chi, False)) == (3, 1)       # -i forward, i backward
    assert turn(19, chi) == turn(19, chi, False) == 2          # 19 = 4 mod 5 is its own inverse, so p matters too


def ma08_1():
    """Semiring endomorphisms of ℤ_max: multiplication of exponents by n ≥ 1, while n = −1 and tropical
    multiplication by a scalar fail."""
    O = None                                      # minus infinity, the zero of Z_max. The unit is the exponent 0
    def add(a, b): return b if a is O else a if b is O else max(a, b)
    def mul(a, b): return O if a is O or b is O else a + b
    E = [O, *range(-8, 9)]
    def endomorphism(f):
        return f(O) is O and f(0) == 0 and all(f(add(a, b)) == add(f(a), f(b)) and f(mul(a, b)) == mul(f(a), f(b)) for a in E for b in E)
    def Fr(n): return lambda a: O if a is O else n*a
    assert [n for n in range(-5, 7) if endomorphism(Fr(n))] == [0, 1, 2, 3, 4, 5, 6]
    assert [n for n in range(-5, 7) if len({Fr(n)(a) for a in E}) == len(E)] == [n for n in range(-5, 7) if n]
    assert all(Fr(2)(Fr(3)(a)) == Fr(6)(a) == Fr(3)(Fr(2)(a)) for a in E)
    # tempting: every nonzero integer acts, because the maps still compose. n = -1 turns max into min
    assert all(Fr(-1)(Fr(-1)(a)) == a for a in E) and Fr(-1)(add(1, 2)) == -2 != add(Fr(-1)(1), Fr(-1)(2))
    # tempting: the nth Frobenius is multiplication by the scalar n. That map respects max only
    shift = lambda a: mul(2, a)
    assert all(shift(add(a, b)) == add(shift(a), shift(b)) for a in E for b in E) and not endomorphism(shift)
    # tempting: a ringed topos. 1 + 1 = 1, and no element is an additive inverse of 1
    assert add(0, 0) == 0 and all(add(0, b) is not O for b in E)


def ma14_1():
    """Integral dilations keep integral slopes. A real dilation does so only if the values are rescaled as
    well."""
    from fractions import Fraction as Q
    T = [Q(k, 60) for k in range(301)]            # grid on [0, 5] that contains every breakpoint below
    def slopes(h): return [(h(b) - h(a))/(b - a) for a, b in zip(T, T[1:])]
    def breaks(h): s = slopes(h); return [T[i + 1] for i in range(len(s) - 1) if s[i] != s[i + 1]]
    def convex(h): s = slopes(h); return s == sorted(s)
    def integral(h): return all(s.denominator == 1 for s in slopes(h))
    f = lambda t: max(Q(0), t - 1)
    g = lambda t: max(2 - t, Q(1), 2*t - 3)       # slopes -1, 0, 2 with breakpoints 1 and 2
    assert set(slopes(f)) == {0, 1} and breaks(f) == [1] and set(slopes(g)) == {-1, 0, 2} and breaks(g) == [1, 2]
    assert set(slopes(lambda t: f(2*t))) == {0, 2} and breaks(lambda t: f(2*t)) == [Q(1, 2)]
    for h in (f, g):
        assert convex(h) and integral(h)
        for n in (1, 2, 3):
            assert convex(lambda t: h(n*t)) and integral(lambda t: h(n*t))
        for lam in (Q(2), Q(3, 2), Q(1, 2)):      # real scaling together with the automorphism a -> lam a of R_max
            k = lambda t: lam*h(t/lam)
            assert convex(k) and set(slopes(k)) <= set(slopes(h)) and breaks(k) == [lam*b for b in breaks(h)]
    # tempting: every positive real dilation preserves the structure sheaf
    assert not integral(lambda t: f(t/2)) and not integral(lambda t: f(3*t/2))
    # tempting: adding functions pointwise is the sum of the semiring. The sum is max, the product is +
    assert max(f(Q(3)), f(Q(3))) == f(Q(3)) != f(Q(3)) + f(Q(3))


def ft02_1():
    """No density on ℓ² is tracial. The shift alone excludes faithful states only, and on ℂⁿ the density 1/n
    is tracial."""
    from fractions import Fraction as F
    # Vector weights r of a diagonal density on l2 (finitely many nonzero, sum 1). An isometry V sends e_i to e_f(i), so
    # V*V = 1 and Tr(rho VV*) is the weight that rho puts on the range of V.
    def on_range(r, f): return sum(x for j, x in enumerate(r) if j in {f(i) for i in range(len(r))})
    shift, even, odd = (lambda i: i + 1), (lambda i: 2*i), (lambda i: 2*i + 1)
    D = [[F(1)], [F(0), F(1)], [F(1, 2)]*2, [F(0), F(1, 6), F(1, 3), F(1, 2)], [F(1, 7)]*7, [F(2, 3), F(0), F(0), F(1, 3)]]
    for r in D:
        assert sum(r) == 1
        assert on_range(r, shift) == 1 - r[0]                 # a trace would need 1 here, so the minimal projection p gets 0
        assert on_range(r, even) + on_range(r, odd) == 1      # a trace would need 1 + 1, so no density is tracial
    # Tempting shortcut: the shift alone. It is no contradiction for a state that is not faithful.
    r = [F(0), F(1)]
    assert on_range(r, shift) == 1 and (on_range(r, even), on_range(r, odd)) == (0, 1)
    # In dimension n the identity can hold: Tr(rho e_ij e_ji) = r_i and Tr(rho e_ji e_ij) = r_j.
    def tracial(r): return all(x == y for x in r for y in r)
    assert all(tracial([F(1, n)]*n) for n in range(1, 7)) and not tracial([F(2, 3), F(1, 3)])


def ft06_1():
    """Places of 𝔽₂(t) give λ = q^(−βn). Forgetting the constants of L gives the wrong value q^(−β)."""
    from fractions import Fraction as F
    from math import gcd
    def times(a, b):                                # product of polynomials over F_2 stored as bit masks
        c = 0
        while b: c ^= a*(b & 1); a <<= 1; b >>= 1
        return c
    top = 9                                         # places of F_2(t): irreducible polynomials and the infinite place
    low = [f for f in range(2, 1 << top//2 + 1)]
    composite = {times(a, b) for a in low for b in range(2, 1 << top) if a.bit_length() + b.bit_length() - 2 < top}
    places = [f.bit_length() - 1 for f in range(2, 1 << top) if f not in composite] + [1]
    assert [places.count(d) for d in range(1, 6)] == [3, 1, 2, 3, 6]
    def exponent(n, S=()):                          # Frobenius of a place of degree d is d mod n on the constants F_{2^n}
        P = [d for d in range(1, top) if places.count(d) > S.count(d)]      # S is the finite set of excluded places
        g = 0
        for d in P:
            for e in P:
                if (d - e) % n == 0: g = gcd(g, d - e)                      # ratio q^(-beta(d-e)) returning to the same point
        return g
    assert [exponent(n) for n in (1, 2, 3, 4)] == [1, 2, 3, 4]              # lambda = q^(-beta n)
    assert exponent(2, S=(1, 1, 1)) == 2                                    # excluding all places of degree one changes nothing
    lam = lambda two_beta, n: F(1, 2)**F(two_beta*exponent(n), 2)
    assert (lam(2, 2), lam(1, 2), lam(2, 1)) == (F(1, 4), F(1, 2), F(1, 2)) # the three cases of the Check
    assert lam(2, 2) != F(1, 2)                                             # wrong: q^(-beta), forgetting the constants of L


def ft06_2():
    """A Powers density has largest modular ratio λ below 1. Ratios 1/4 and 1/8 together give 1/2, and 1/2
    with 1/3 gives no largest one."""
    from fractions import Fraction as F
    from math import prod
    from itertools import product
    def spectrum(densities):                        # eigenvalues r_i/r_j of the modular operator of a product state
        S = {F(1)}
        for r in densities: S = {s*a/b for s in S for a in r for b in r}
        return S
    powers = lambda l: (1/(1 + l), l/(1 + l))       # the density on M_2 whose infinite tensor power gives III_lambda
    below = lambda S: max(s for s in S if s < 1)
    for l in (F(1, 2), F(1, 3), F(2, 5)):
        for n in range(1, 7):
            S = spectrum([powers(l)]*n)
            assert S == {l**k for k in range(-n, n + 1)} and below(S) == l  # cyclic, and lambda is the largest element below 1
    # Two ratios: 1/4 and 1/8 generate the powers of 1/2, so the tensor product has type III_1/2 and neither 1/4 nor 1/8.
    S = spectrum([powers(F(1, 4))]*3 + [powers(F(1, 8))]*3)
    assert below(S) == F(1, 2) and F(1, 2) not in spectrum([powers(F(1, 4))]*3) | spectrum([powers(F(1, 8))]*3)
    # 1/2 and 1/3 are independent: no largest ratio below 1, the group is dense and the type is III_1.
    best = [below({F(1, 2)**a*F(1, 3)**b for a, b in product(range(-n, n + 1), repeat=2)}) for n in (1, 3, 8, 20)]
    assert best == sorted(set(best)) and best[:3] == [F(2, 3), F(8, 9), F(243, 256)] and best[-1] > F(98, 100)


def ft09_1():
    """Observables compatible with the constraint have trace weight 2^(−q), and the bound q ≥ 0 makes the
    trace of the unit finite."""
    from fractions import Fraction as F
    # Discrete model: M_2 with thermal weights (2/3, 1/3), energies 0 and 1 in units of log 2, and an observer of integer energy q.
    rho, E = (F(2, 3), F(1, 3)), (0, 1)
    def units(Q, constraint=True):                  # |i,q><j,p|, compatible with the constraint if the total energy agrees
        return [(i, q, j, p) for i in (0, 1) for j in (0, 1) for q in Q for p in Q if not constraint or E[i] + q == E[j] + p]
    def tr(w, x, y):                                # trace of the product xy, with weight w(q) on the observer energy
        (i, q, j, p), (k, r, l, s) = x, y
        return rho[i]*w(q) if (j, p) == (k, r) and (i, q) == (l, s) else 0
    def tracial(w, U): return all(tr(w, x, y) == tr(w, y, x) for x in U for y in U)
    w = lambda q: F(1, 2)**q
    Q = range(-3, 4)
    assert tracial(w, units(Q))                     # weight exp(-beta q) gives a trace on the dressed algebra
    assert not tracial(lambda q: 1, units(Q)) and not tracial(lambda q: F(2)**q, units(Q))
    assert not tracial(w, units(Q, constraint=False))                       # the tensor product without the constraint has another algebra
    unit = lambda a, b: sum(rho[i]*w(q) for i in (0, 1) for q in range(a, b + 1))
    assert all(unit(0, L) == 2 - F(1, 2)**L for L in range(1, 40))          # q >= 0: the unit has trace 2, a finite corner
    assert all(unit(-L, 0) >= 2**L for L in range(1, 40))                   # no lower bound on q: infinite trace, as for the unit of the II_infinity core


def ft11_1():
    """One scale fixes projection traces and the zero of entropy. Rescaling the trace without the density
    breaks the normalization."""
    from fractions import Fraction as F
    # A density is a list of (k, t): the value 2^k on orthogonal projections of trace t. Entropies are in units of log 2.
    two = F(2)
    mass = lambda d: sum(two**k*t for k, t in d)                            # tau(rho)
    S = lambda d: -sum(two**k*k*t for k, t in d)                            # -tau(rho log rho)
    rescale = lambda d, m: [(k - m, two**m*t) for k, t in d]                # tau' = 2^m tau and rho' = rho/2^m, the same state
    A, B = [(1, F(1, 4)), (-1, F(1))], [(2, F(1, 8)), (0, F(1, 4)), (-2, F(1))]
    uniform = lambda j: [(-j, two**j)]                                      # p/tau(p) for a projection p of trace 2^j
    for d in (A, B, uniform(0), uniform(3), uniform(-2)):
        assert mass(d) == 1
        for m in range(-4, 5):
            e = rescale(d, m)
            assert mass(e) == 1 and S(e) == S(d) + m                        # S' = S + log c
            assert S(e) - S(rescale(B, m)) == S(d) - S(B)                   # differences do not see the scale
    assert all(S(uniform(j)) == j for j in range(-5, 6))                    # entropy of p/tau(p) is log tau(p)
    assert S(uniform(0)) == 0 == S(A)                                       # trace one is the zero of entropy
    # Wrong versions: rescale the trace alone, or take the zero of entropy to be independent of the trace of p.
    assert all(mass([(k, 2*t) for k, t in d]) == 2 for d in (A, B))
    assert S(rescale(uniform(0), 1)) == 1 and rescale(uniform(0), 1) == uniform(1)


def sc01_1():
    """The dilation generator needs the shift 1/2 for dx and no shift for dx/x."""
    from fractions import Fraction as F
    from math import factorial
    # functions P(x) exp(-x/2) on the half-line, integral of x^n exp(-x) dx = n!
    def ip(P, Q, w):                      # w = 0 for the measure dx, w = -1 for dx/x
        return sum(a * b * factorial(i + j + w) for i, a in enumerate(P) for j, b in enumerate(Q) if a * b)
    def B(P, c):                          # (x d/dx + c) applied to P exp(-x/2)
        out = [F(0)] * (len(P) + 1)
        for i, a in enumerate(P): out[i] += (i + c) * a; out[i + 1] -= F(a) / 2
        return out
    def skew(c, w):                       # -i(x d/dx + c) is symmetric iff x d/dx + c is skew
        T = [[0, 1], [0, -1, 2], [0, 5, 0, -2], [0, 0, 3]]
        return all(ip(B(P, c), Q, w) + ip(P, B(Q, c), w) == 0 for P in T for Q in T)
    half = F(1, 2)
    assert skew(half, 0) and not skew(0, 0) and not skew(1, 0)           # L2(dx) needs the shift 1/2
    assert skew(0, -1) and not skew(half, -1)                            # L2(dx/x) needs no shift
    # |exp(t/2) f(exp(t) x)|^2 dx keeps the norm: integral of (lam x)^n exp(-lam x) lam dx = n!, here lam = 3
    norm = lambda n, lam, amp2: amp2 * F(lam)**n * F(factorial(n), F(lam)**(n + 1))
    assert all(norm(n, 3, 3) == factorial(n) for n in range(5)) and norm(2, 3, 1) != 2


def sc02_1():
    """Period log p of the prime orbit, and the boundary phase as inverse of the forward gluing."""
    from fractions import Fraction as F
    # orbit of the adele with component 0 at p and 1 elsewhere: rational r returns it up to finite units iff r is a unit off p
    primes = [l for l in range(2, 60) if all(l % d for d in range(2, l))]
    def val(l, r):
        n, a, b = 0, r.numerator, r.denominator
        while a % l == 0: a //= l; n += 1
        while b % l == 0: b //= l; n -= 1
        return n
    pos = {F(a, b) for a in range(1, 60) for b in range(1, 60)}
    def stab(p): return {r for r in pos if all(val(l, r) == 0 for l in primes if l != p)}
    assert stab(3) == {F(3)**k for k in range(-3, 4)}                    # period log 3
    assert {r for r in pos if all(val(l, r) == 0 for l in primes)} == {1} # keeping a unit condition at p kills the period
    # N sample points on the circle, f(t+N) = e f(t), shift S f(t) = f(t+1): S^N = e, so exp(i w N) = e
    def turns(e, N=4):
        S = lambda f: f[1:] + [e * f[0]]
        f = [1, 2j, 3, 5]; g = f
        for _ in range(N): g = S(g)
        return [c for c in (1, -1, 1j, -1j) if g == [c * x for x in f]]
    assert turns(1) == [1] and turns(-1) == [-1] and turns(1j) == [1j]
    # sections of the mapping torus (t+N, v) ~ (t, A v) satisfy s(t) = A s(t+N), so the phase is e = 1/A
    A = 1j; e = 1 / A
    assert turns(e) == [-1j] != [A]                                      # reading e = A is wrong for a quartic phase
    A = -1; assert turns(1 / A) == [A]                                   # and invisible for a sign


def sc03_1():
    """Two moment conditions make the theta image over F₅ an ideal whose cokernel carries the zeros."""
    from itertools import product
    # trivial sector over the function field of E: y^2 = x^3 + x + 1 over F_5. A_n = number of effective divisors of degree n
    q = 5
    def points(n, f):                     # projective points over F_q[s]/f, f monic of degree n, lowest coefficient first
        def mul(a, b):
            r = [0] * (2 * n - 1)
            for i, u in enumerate(a):
                for j, v in enumerate(b): r[i + j] += u * v
            for i in range(2 * n - 2, n - 1, -1):
                for j in range(n): r[i - n + j] -= r[i] * f[j]
            return tuple(c % q for c in r[:n])
        K = list(product(range(q), repeat=n)); sq = {}
        for y in K: sq[mul(y, y)] = sq.get(mul(y, y), 0) + 1
        rhs = lambda x: tuple((a + b + (i == 0)) % q for i, (a, b) in enumerate(zip(mul(x, mul(x, x)), x)))
        return 1 + sum(sq.get(rhs(x), 0) for x in K)
    N1, N2, N3 = points(1, [0]), points(2, [2, 0]), points(3, [1, 1, 0])   # s, s^2+2, s^3+s+1 have no root mod 5
    closed = {1: N1, 2: (N2 - N1) // 2, 3: (N3 - N1) // 3}
    A = [1, 0, 0, 0]
    for d in [d for d, b in closed.items() for _ in range(b)]:
        for n in range(d, 4): A[n] += A[n - d]
    times = lambda P: [sum(P[i] * A[n - i] for i in range(min(len(P), n + 1))) for n in range(4)]
    both = times([1, -1 - q, q])          # f(0) = 0 removes the pole at T = 1, integral zero the pole at T = 1/q
    assert both == [1, 3, 5, 0]           # finite: the image is the ideal of 1 + 3T + 5T^2 and the cokernel has dimension 2
    assert 3**2 < 4 * 5                   # its roots are conjugate with product 1/5, so |T| = q^(-1/2), the critical line
    assert times([1, -1])[3] != 0 and times([1, -q])[3] != 0               # one condition alone leaves an infinite tail


def sc05_1():
    """Explicit formula for an elliptic curve over F₅ with minus sign and primitive weight."""
    from itertools import product
    # explicit formula for E: y^2 = x^3 + x + 1 over F_5, lengths deg(v) replace log p, test function a delta at n > 0
    q = 5
    def points(n, f):                     # projective points over F_q[s]/f, f monic of degree n, lowest coefficient first
        def mul(a, b):
            r = [0] * (2 * n - 1)
            for i, u in enumerate(a):
                for j, v in enumerate(b): r[i + j] += u * v
            for i in range(2 * n - 2, n - 1, -1):
                for j in range(n): r[i - n + j] -= r[i] * f[j]
            return tuple(c % q for c in r[:n])
        K = list(product(range(q), repeat=n)); sq = {}
        for y in K: sq[mul(y, y)] = sq.get(mul(y, y), 0) + 1
        rhs = lambda x: tuple((a + b + (i == 0)) % q for i, (a, b) in enumerate(zip(mul(x, mul(x, x)), x)))
        return 1 + sum(sq.get(rhs(x), 0) for x in K)
    N = {1: points(1, [0]), 2: points(2, [2, 0]), 3: points(3, [1, 1, 0])}
    closed = {1: N[1], 2: (N[2] - N[1]) // 2, 3: (N[3] - N[1]) // 3}         # closed points by degree
    a = q + 1 - N[1]; zeros = {1: a, 2: a * a - 2 * q, 3: a**3 - 3 * q * a}  # power sums of the roots of X^2 - aX + q
    poles = lambda n: q**n + 1                                               # H(0) + H(1)
    primes = lambda n, weight: sum(weight(d, n) * closed[d] for d in closed if n % d == 0)
    for n in N: assert zeros[n] == poles(n) - primes(n, lambda d, n: d)      # primitive weight, minus sign
    assert all(zeros[n] != poles(n) + primes(n, lambda d, n: d) for n in N)  # plus sign fails
    assert zeros[2] != poles(2) - primes(2, lambda d, n: n)                  # weight log(p^m) in place of log p fails


def sc13_1():
    """The Hecke kernel satisfies the second-order equation with double-pole coefficient −j(j+1)."""
    from fractions import Fraction as F
    from itertools import permutations
    # Hecke kernel K = prod a_r^(-j_r) b_r^(2 j_r) Psi(w), a = z-y, b = x-x0, w = a/b, Psi = prod (w_r-w_s)^m_rs translation invariant
    z, x, j = [F(0), F(1), F(4)], [F(2), F(-3), F(5, 2)], [F(1, 3), F(-2, 5), F(3, 7)]
    y, x0, m, R = F(7, 2), F(1, 5), {(0, 1): F(2, 3), (0, 2): F(-1, 4), (1, 2): F(5)}, range(3)
    a = [t - y for t in z]; b = [t - x0 for t in x]; w = [p / q for p, q in zip(a, b)]
    g = lambda r, s, k: m[min(r, s), max(r, s)] / (w[r] - w[s])**k
    p = [sum(g(r, s, 1) for s in R if s != r) for r in R]                          # first derivatives of log Psi
    h = lambda r, s: g(r, s, 2) if r != s else -sum(g(r, t, 2) for t in R if t != r)
    Ky = sum(j[r] / a[r] - p[r] / b[r] for r in R)                                 # all derivatives are divided by K
    Kyy = Ky**2 + sum(j[r] / a[r]**2 for r in R) + sum(h(r, s) / (b[r] * b[s]) for r in R for s in R)
    Kx = [2 * j[r] / b[r] - p[r] * a[r] / b[r]**2 for r in R]
    Kxx = lambda r, s: Kx[r] * Kx[s] + h(r, s) * a[r] * a[s] / (b[r] * b[s])**2
    def omega(r, s):   # D0 D0 + (D+ D- + D- D+)/2 for D+ = d/dx, D0 = x d/dx - j, D- = 2jx - x^2 d/dx
        d0 = x[r] * x[s] * Kxx(r, s) - j[s] * x[r] * Kx[r] - j[r] * x[s] * Kx[s] + j[r] * j[s]
        return d0 + j[r] * x[r] * Kx[s] + j[s] * x[s] * Kx[r] - (x[r]**2 + x[s]**2) * Kxx(r, s) / 2
    simple = 2 * sum(omega(r, s) / (z[r] - z[s]) / (y - z[r]) for r, s in permutations(R, 2))
    double = sum(j[r] * (j[r] + 1) / (y - z[r])**2 for r in R)
    assert Kyy - double - simple == 0                              # (d^2 + T)K = 0 with double-pole coefficient -j(j+1)
    assert Kyy + double - simple != 0 != Kyy + double + simple     # with +j(j+1) it fails for either sign of the residues
    spin, e = -0.5 + 1j, 0.5 + 1j                                  # s_r = 1
    assert -spin * (spin + 1) == 1.25 and e * (e - 1) == -1.25     # coefficient 5/4, local exponents 1/2 + i and 1/2 - i


def sc14_1():
    """Two-site twisted chain: the TQ relation holds for the dressed Q and fails for the bare polynomial."""
    from fractions import Fraction as F
    from itertools import product
    # u = iv makes the twisted chain rational: L = v - 1/2 + P, twist diag(w, 1/w), here w = 2 and two sites
    w, h, S = F(2), F(1, 2), list(product((0, 1), repeat=2))
    def t(v):
        L = lambda a, b, s, r: (v - h) * (a == b and s == r) + (a == r and s == b)
        return {(x, y): sum(w**(1 - 2 * a) * L(a, b, x[0], y[0]) * L(b, a, x[1], y[1]) for a, b in S) for x in S for y in S}
    def rhs(v, A, d): return (v + h)**2 * d * A(v - 1) + (v - h)**2 / d * A(v + 1)   # q = dressing * A, d = q-ratio of the dressing
    def is_eigenvalue(v, lam):                                    # one spin down
        M = t(v); p, r = (0, 1), (1, 0)
        return (M[p, p] - lam) * (M[r, r] - lam) == M[p, r] * M[r, p]
    X, Y = t(F(3)), t(F(-5, 7))
    assert all(sum(X[a, c] * Y[c, b] - Y[a, c] * X[c, b] for c in S) == 0 for a in S for b in S)   # commuting family
    up = (0, 0); one = lambda v: 1
    for v in (F(3), F(-5, 7), F(9, 4)):
        assert t(v)[up, up] == rhs(v, one, w) != rhs(v, one, 1)   # reference state: the dressed q works, the bare one fails
    for sign in (1, -1):
        root = h * (sign / w + 1) / (sign / w - 1); A = lambda v: v - root                          # Bethe root
        assert rhs(root, A, w) == 0 != rhs(root, A, 1)            # the shifted terms cancel at the zero of q
        for v in (F(3), F(-5, 7), F(9, 4)):
            assert is_eigenvalue(v, rhs(v, A, w) / A(v)) and not is_eigenvalue(v, rhs(v, A, 1) / A(v))


def sc07_1():
    """Hecke relations of τ(n)/n^(11/2) hold with product one, and any other power of p breaks them."""
    from math import gcd
    N=60; c=[1]+[0]*N                       # q-expansion of prod (1-q^m)^24, tau(n)=c[n-1]
    for m in range(1,N+1):
        for _ in range(24):
            for j in range(N,m-1,-1): c[j]-=c[j-m]
    tau=lambda n:c[n-1]
    assert [tau(n) for n in range(1,7)]==[1,-24,252,-1472,4830,-6048]
    def hecke(e):                           # tau(m)tau(n) = sum over d|(m,n) of d^e tau(mn/d^2)
        return all(tau(m)*tau(n)==sum(d**e*tau(m*n//d**2) for d in range(1,m+1) if gcd(m,n)%d==0)
                   for m in range(1,N+1) for n in range(1,N//m+1))
    assert hecke(11)                        # a_n = tau(n)/n^(11/2) has a_p^2 = a_(p^2)+1, roots with product one
    assert not any(hecke(e) for e in (0,10,12))   # dividing by another power of p breaks product one
    primes=[p for p in range(2,N) if all(p%q for q in range(2,p))]
    for p in primes:
        assert tau(p)**2<4*p**11            # cusp form Delta: |a_p|<2, both roots on the unit circle
        assert (p+1)**2>4*p                 # constant function: a_p=(p+1)/sqrt(p)>2, roots sqrt(p), 1/sqrt(p)
    assert any(tau(p)**2>p**11 for p in primes)   # |a_p|<=1 already fails at p=11, the bound is two


def sc07_2():
    """The p+1 summands are needed for invariance, and only the factor p^(−1/2) gives Tₚ² = T_{p²}+1."""
    from collections import Counter
    from fractions import Fraction as F
    def hnf(a,b,c,d):                       # representative of the coset SL2(Z)M: upper triangular, 0<=b<d
        while c:
            q=a//c; a,b,c,d=c,d,q*c-a,q*d-b
        if a<0: a,b,d=-a,-b,-d
        return a,b%d,0,d
    mul=lambda A,B:(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
    S,T=(0,-1,1,0),(1,1,0,1)
    for p in (2,3,5,7):
        R=[(p,0,0,1)]+[(1,b,0,p) for b in range(p)]                   # f(pz) and f((z+b)/p)
        for g in (S,T): assert {hnf(*mul(r,g)) for r in R}==set(R)    # so T_p f is again SL2(Z)-invariant
        assert {hnf(*mul(r,S)) for r in R[1:]}!=set(R[1:])            # the p terms f((z+b)/p) alone are not enough
        square=Counter(hnf(*mul(r,s)) for r in R for s in R)
        once=Counter((a,b,0,p*p//a) for a in (1,p,p*p) for b in range(p*p//a))   # sum defining p T_(p^2)
        extra=square-once
        assert not once-square and extra==Counter({(p,0,0,p):p})      # scalar matrix p acts trivially, p times
        product=lambda norm2:norm2*extra[(p,0,0,p)]                   # alpha*beta when T_p carries the factor sqrt(norm2)
        assert product(F(1,p))==1                                     # factor p^(-1/2) as in SC07
        assert product(F(1,p*p))!=1 and product(F(1))!=1              # factors p^(-1) and 1 give 1/p and p


def sc11_1():
    """Tensor square = symmetric square + exterior square, and Sym² does not separate A from −A."""
    from fractions import Fraction as F
    from itertools import product
    def mul(A,B): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
    def det1(A):                            # coefficients of det(1-XA) by Faddeev-LeVerrier
        n=len(A); M=[[F(i==j) for j in range(n)] for i in range(n)]; c=[F(1)]
        for k in range(1,n+1):
            P=mul(A,M); c.append(-sum(P[i][i] for i in range(n))/k)
            M=[[P[i][j]+(c[-1] if i==j else 0) for j in range(n)] for i in range(n)]
        return c
    def pm(p,q): return [sum(p[i]*q[n-i] for i in range(len(p)) if 0<=n-i<len(q)) for n in range(len(p)+len(q)-1)]
    kron=lambda A,B:[[x*y for x in r for y in s] for r in A for s in B]
    def sym2(A):
        (a,b),(c,d)=A; return [[a*a,a*b,b*b],[2*a*c,a*d+b*c,2*b*d],[c*c,c*d,d*d]]
    for t,d in product(range(-4,5),(1,2,5)):          # trace t = alpha+beta, determinant d = alpha*beta
        A=[[1,t-1-d],[1,t-1]]; m=[[-x for x in r] for r in A]
        square,sym,ext=det1(kron(A,A)),det1(sym2(A)),[1,-d]
        assert square==pm(sym,ext)                    # tensor square = symmetric square + exterior square
        assert square!=pm(pm(sym,ext),ext)[:5]        # one copy of alpha*beta outside Sym^2, not two
        assert det1(sym2(m))==sym                     # Sym^2 is the same for A and -A
        assert (det1(m)==det1(A))==(t==0)             # although A and -A are conjugate only for trace zero


def sc11_2():
    """Rankin–Selberg factor det(I−XA⊗B) against the plain product of coefficients, which misses ζ(2s)."""
    from fractions import Fraction as F
    from itertools import product
    K=9
    def h(t,d):                             # a(p^k): complete symmetric functions of the roots, sum t, product d
        a=[1,t]
        while len(a)<K: a.append(t*a[-1]-d*a[-2])
        return a
    def pm(p,q): return [sum(p[i]*q[n-i] for i in range(len(p)) if 0<=n-i<len(q)) for n in range(K)]
    def tensor(t,d,s,e):                    # det(1-X A(x)B) for 2x2 classes with traces t,s and determinants d,e
        return [1,-t*s,t*t*e+s*s*d-2*d*e,-t*s*d*e,(d*e)**2]
    # control: eigenvalues 2,3 and 5,7 give the product of the factors 1-10X, 1-14X, 1-15X, 1-21X
    c=[1]
    for x in (10,14,15,21): c=[(c[i] if i<len(c) else 0)-(x*c[i-1] if i else 0) for i in range(len(c)+1)]
    assert tensor(5,6,12,35)==c
    naive=0
    for t,s,d,e in product(range(-3,4),range(-3,4),(1,2),(1,3)):
        coefficientwise=[x*y for x,y in zip(h(t,d),h(s,e))]          # sum a(p^k) b(p^k) X^k
        left=pm(coefficientwise,tensor(t,d,s,e))
        assert left==[1,0,-d*e]+[0]*(K-3)                            # = (1-de X^2)/det(1-X A(x)B)
        naive+=left==[1]+[0]*(K-1)
    assert naive==0      # the plain product of coefficients is never the Rankin-Selberg factor, it misses zeta(2s)


def sc08_1():
    """Trace formula of PSL₂(ℤ) closes with the primitive length in the hyperbolic weight and fails with the
    full length."""
    import math,cmath
    pi,a=math.pi,0.6
    h=lambda r:math.exp(-a*r*r)
    g=lambda u:math.exp(-u*u/4/a)/math.sqrt(4*pi*a)                  # g(u) = (1/2pi) int h(r) exp(-iru) dr
    def psi(z):
        s=0
        while z.real<15: s-=1/z; z+=1
        return s+cmath.log(z)-1/(2*z)-1/(12*z**2)+1/(120*z**4)-1/(252*z**6)
    I=lambda f:sum(f(j/100) for j in range(-850,851))/100
    rest=I(lambda r:r*h(r)*math.tanh(pi*r))/12                       # identity term, area pi/3
    rest+=I(lambda r:h(r)/math.cosh(pi*r)*(1/8+math.cosh(pi*r/3)/27**.5))      # elliptic terms of order 2 and 3
    rest+=g(0)*math.log(pi/2)-I(lambda r:h(r)*(psi(.5+1j*r)+psi(1+1j*r)).real)/2/pi     # parabolic, scattering
    rest+=sum(2*math.log(p)/p**k*g(2*k*math.log(p)) for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47) for k in range(1,9))
    draft=full=0; todo=[('L',1,0,1,1),('R',1,1,0,1)]                 # hyperbolic classes = cyclic words in L and R
    while todo:
        w,x,y,z,t=todo.pop()
        if x+t>60 or len(w)>59: continue
        todo+=[(w+'L',x+y,y,z+t,t),(w+'R',x,x+y,z,z+t)]
        if x+t>2:
            l=2*math.acosh((x+t)/2); n=(w+w).find(w,1); k=len(w)//n  # length, rotations of the word, iterate
            c=g(l)/(2*math.sinh(l/2))/n; draft+=l/k*c; full+=l*c
    constant=math.exp(a/4)                                           # h(i/2), cusp forms contribute less than 1e-20
    assert abs(constant-rest-draft)<1e-9                             # weight l(P)g(kl(P))/(2sinh(kl(P)/2)) of SC08
    assert abs(constant-rest-full)>1e-4 and abs(constant-rest-draft/2)>1e-2    # iterate length, unoriented geodesics


def sc09_1():
    """Two constituents of level one and weight 24 share the Casimir value and differ at p = 2."""
    N=8; mul=lambda f,g:[sum(f[i]*g[n-i] for i in range(n+1)) for n in range(N)]
    sig=lambda n,k:sum(d**k for d in range(1,n+1) if n%d==0)
    E4=[1]+[240*sig(n,3) for n in range(1,N)]; E6=[1]+[-504*sig(n,5) for n in range(1,N)]
    C=mul(E4,mul(E4,E4)); D=[(x-y)//1728 for x,y in zip(C,mul(E6,E6))]
    f,g=mul(D,C),mul(D,D)                   # basis q+..., q^2+... of the cusp forms of level one and weight 24
    def T2(c):                              # coordinates of the classical T_2 c in the basis f,g
        t=[c[2*n]+(2**23*c[n//2] if n%2==0 else 0) for n in range(4)]
        x,y=t[1],t[2]-t[1]*f[2]; assert t[3]==x*f[3]+y*g[3]
        return x,y
    (a,b),(c,d)=T2(f),T2(g); tr,det=a+d,a*d-b*c
    assert (tr,det)==(1080,-20468736) and tr*tr-4*det==576*144169    # two eigenforms, a_2 = (540 +- 12 sqrt 144169)/2^(23/2)
    def casimir(k):                         # -y^2(dx^2+dy^2)+iky dx on y^(k/2) exp(2 pi i n z), as a polynomial in 2 pi n y
        m=k//2; return -m*(m-1),2*m-k
    assert casimir(24)==(-132,0)            # one Casimir value for every form of weight 24
    assert (b,c)!=(0,0) or a!=d             # T_2 is no scalar, so that value does not index the constituents


def ac07_1():
    """Point counts of x²+1 equal traces of Frobenius on inertia invariants, and invariants are not monoidal
    at 2."""
    # AC07: roots of x^2+1 over F_(p^k) = trace of Frob^k on inertia invariants of 1+chi
    def mul(a,b,f,p):
        k=len(f); r=[0]*(2*k-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
        for d in range(2*k-2,k-1,-1):
            c,r[d]=r[d],0
            for i,fi in enumerate(f): r[d-k+i]=(r[d-k+i]-c*fi)%p
        return r[:k]
    from itertools import product
    def roots(p,f): return sum(1 for a in product(range(p),repeat=len(f)) if mul(list(a),list(a),f,p)==[(p-1)%p]+[0]*(len(f)-1))
    FIELDS={2:[[0],[1,1],[1,1,0]],3:[[0],[2,1],[1,2,0]],5:[[0],[2,0]]}
    for p,fs in FIELDS.items():
        for f in fs[1:]: assert all(sum(c*x**i for i,c in enumerate(f+[1]))%p for x in range(p))
    DATA={2:(1,True),3:(-1,False),5:(1,False)}   # chi(Frob) at odd p, inertia acts by -1 on chi at 2
    for p,fs in FIELDS.items():
        s,ram=DATA[p]
        for k,f in enumerate(fs,1):
            on_inv=1+(0 if ram else s**k)
            assert roots(p,f)==on_inv
            if ram: assert all(roots(p,f)!=1+lift**k for lift in (1,-1))
    fac=lambda inert,frob: [1] if inert!=1 else [1,-frob]   # det(1-T Frob) on the invariants of a line
    assert fac(-1,1)==fac(-1,-1)==[1]                       # sign line at 2: no invariants, factor 1
    assert fac((-1)*(-1),1)==[1,-1]                         # chi x chi at 2: factor 1/(1-T)
    assert fac(-1,1)!=fac((-1)*(-1),1)                      # invariants first would give 1 for chi x chi


def ac06_1():
    """Naturality squares of the return at p force equivariance exactly when p ≡ 3 mod 4."""
    # AC06: naturality squares of the return at p versus C2-equivariance
    from itertools import product
    def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
    C={'1':[[1]],'chi':[[-1]],'P':[[0,1],[1,0]]}      # action of complex conjugation c
    E={'1':[[1]],'chi':[[1]],'P':[[1,0],[0,1]]}
    ret=lambda p:C if p%4==3 else E                    # arithmetic Frobenius at odd p is c iff p = 3 mod 4
    def homs(V,W):
        n,m=len(C[V]),len(C[W])
        return [[list(r[i*n:(i+1)*n]) for i in range(m)] for r in product(range(-2,3),repeat=n*m)]
    for p in (3,5,7,13,19):
        full=True
        for V,W in product(C,repeat=2):
            for f in homs(V,W):
                eq=mm(C[W],f)==mm(f,C[V]); sq=mm(ret(p)[W],f)==mm(f,ret(p)[V])
                assert sq or not eq
                full=full and (eq or not sq)
        assert full==(p%4==3)
    f=[[1,-1]]                                          # projection P -> chi, (x,y) -> x-y
    assert mm(C['chi'],f)==mm(f,C['P'])                 # equivariant
    A=ret(3); assert mm(A['chi'],f)==mm(f,A['P'])       # the return at 3 is natural
    fam={'1':[[1]],'chi':[[-1]],'P':E['P']}             # same scalars on the lines, identity on P
    assert mm(fam['chi'],f)!=mm(f,fam['P'])             # not natural
    assert A['chi'][0][0]**2==A['1'][0][0]              # chi x chi = 1 forces the square to be 1


def ac04_1():
    """The forward unit idèle 1/p is arithmetic Frobenius under reciprocity and its inverse read as ζ ↦ ζᵘ."""
    # AC04: forward unit idele 1/p versus the reading u -> (zeta -> zeta^u), chi mod 5 with chi(2)=i
    from fractions import Fraction as Fr
    LOG={1:0,2:1,4:2,3:3}                                # chi(u) = i^LOG[u mod 5]
    def val(n,l):
        v=0
        while n%l==0: n//=l; v+=1
        return v,n
    def omega(r):                                        # exponent of i of the Hecke character on the diagonal r
        (_,n),(_,d)=val(abs(r.numerator),5),val(r.denominator,5)
        e=(2 if r<0 else 0)-LOG[(1 if r>0 else -1)*n*pow(d,-1,5)%5]   # infinity: sign (chi odd), 5: chi(unit)^(-1)
        for l in range(2,max(n,d)+1):
            if l!=5 and all(l%q for q in range(2,l)): e+=(val(n,l)[0]-val(d,l)[0])*LOG[l%5]
        return e%4
    assert all(omega(Fr(a,b))==0 for a in range(-40,41) if a for b in range(1,30))
    for p in (2,3,7,13,11):
        forward=(-LOG[pow(p,-1,5)])%4                    # unit idele 1/p away from p: only the place 5 sees it
        cyclo=LOG[pow(p,-1,5)]                           # the same unit read as zeta -> zeta^(1/p)
        assert forward==LOG[p%5]                         # reciprocity: arithmetic Frobenius, chi(p)
        assert cyclo==(-LOG[p%5])%4                      # cyclotomic reading: the inverse
        assert (forward!=cyclo)==(p%5 in (2,3))          # order-four values separate the two readings
        assert (2*forward)%4==(2*cyclo)%4                # after squaring chi they agree


def ac11_1():
    """Order of Ω for ℤ[t]/(t²+c) equals |disc|, the conductor 4 only for the maximal order, and derived
    ranks at 2."""
    # AC11 with AC10: Omega of Z[t]/(t^2+c) over Z has order |det(mult by 2t)| = |disc|; conductor of the root count
    def det_mult_2t(c): return abs(0*0-(-2*c)*2)       # 2t acts on basis 1,t by [[0,-2c],[2,0]]
    assert det_mult_2t(1)==4 and det_mult_2t(9)==36
    assert det_mult_2t(1)==abs(0-4*1) and det_mult_2t(9)==abs(0-4*9)   # equals |disc(t^2+c)|
    from math import gcd
    def chi(p,c): return sum(1 for t in range(p) if (t*t+c)%p==0)-1
    primes=[p for p in range(3,400) if all(p%q for q in range(2,p))]
    def conductor(c):
        good=[p for p in primes if c%p]
        for N in range(1,50):
            if all(chi(p,c)==chi(q,c) for p in good for q in good if (p-q)%N==0 and gcd(p,N)==1): return N
    assert conductor(1)==4==det_mult_2t(1)              # Z[i]: order of Omega = conductor of chi_-4
    assert conductor(9)==4!=det_mult_2t(9)              # Z[3i]: same character, order 36
    assert all(((1+0)**2+1)%2==0 and (2*a)%2==0 for a in (0,1))  # two lifts of t -> 1 over F2[e]/(e^2)
    ranks=lambda p,t: (1,1) if (2*t)%p==0 else (0,0)    # base change of [B --2t--> B] along t -> root mod p
    assert ranks(2,1)==(1,1) and ranks(5,2)==(0,0) and ranks(13,5)==(0,0)
    assert (2*2+1)%5==0 and (5*5+1)%13==0


def ac08_1():
    """Eigenlattice index 2 for the permutation lattice and 1 for ℤ[i], and rank loss versus length."""
    # AC08: eigenlattice index of the permutation lattice versus Z[i]; rank loss versus length
    from itertools import product
    det=lambda m:m[0][0]*m[1][1]-m[0][1]*m[1][0]
    assert abs(det([[1,1],[1,-1]]))==2                  # v+ and v- in Z^2 with c = swap: index 2
    assert abs(det([[1,0],[0,1]]))==1                   # 1 and i in Z[i] with c(i) = -i: index 1
    S=[[0,1],[1,0]]; D=[[1,0],[0,-1]]
    mm=lambda A,B:[[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    inter=[m for m in ([[a,b],[c,d]] for a,b,c,d in product(range(-3,4),repeat=4)) if mm(m,S)==mm(D,m)]
    assert inter and all(det(m)%2==0 for m in inter)    # no integral isomorphism Z[C2] -> Z[i]
    assert any(det(m)!=0 for m in inter)                # but a rational one exists
    def rank_mod(m,p):
        if det(m)%p: return 2
        return 1 if any(x%p for r in m for x in r) else 0
    def length2(m):
        d,v=abs(det(m)),0
        while d%2==0: d//=2; v+=1
        return v
    M=[[1,1],[1,-1]]; U=[[1,0],[0,4]]
    assert 2-rank_mod(M,2)==length2(M)==1               # AC08: both 1, normalized 1/2 with N = 2
    assert 2-rank_mod(U,2)==1 and length2(U)==2         # diag(1,p^2): they differ
    assert all(rank_mod(M,p)==2 for p in (3,5,7))       # odd primes: the eigenbasis change is invertible


def contrast_representation():
    """Contrast. One algebra of two by two matrices, a pure state and two faithful states: GNS spaces of dimension 2 and 4, modular ratios 1 or powers of 1/2."""
    from fractions import Fraction
    from itertools import product
    units = list(product(range(2), repeat=2))
    def gns(rho):                       # rank of the form φ(e_ij* e_kl) = δ_ik ρ_lj for a diagonal density matrix ρ
        form = [[Fraction(rho[l]) if i == k and j == l else Fraction(0) for k, l in units] for i, j in units]
        return sum(any(row) for row in form)       # the form is diagonal in the matrix units
    half, third = (Fraction(1, 2), Fraction(1, 2)), (Fraction(2, 3), Fraction(1, 3))
    assert gns((1, 0)) == 2 and gns(half) == gns(third) == 4
    ratios = lambda rho, n: {__import__('math').prod((Fraction(rho[i], rho[j]) for i, j in w), start=Fraction(1)) for w in product(units, repeat=n)}
    for n in (1, 2, 3):                 # product states on the n-th tensor power of the same algebra
        assert ratios(half, n) == {1} and ratios(third, n) == {Fraction(2) ** k for k in range(-n, n + 1)}


def contrast_trace():
    """Contrast. A matrix factor has one normalized trace. The sum of two factors has a segment of them, and scaling a trace moves sizes without moving the type."""
    from fractions import Fraction
    from itertools import product
    def traces(*sizes):                 # functionals on ⊕ M_n that vanish on all commutators of matrix units
        basis = [(b, i, j) for b, n in enumerate(sizes) for i, j in product(range(n), repeat=2)]; at = {u: k for k, u in enumerate(basis)}
        parent = list(range(len(basis))); zero = set()
        def root(k):
            while parent[k] != k: k = parent[k]
            return k
        for (b, i, j), (c, k, l) in product(basis, repeat=2):
            if b != c: continue
            left, right = (at[b, i, l] if j == k else None), (at[b, k, j] if l == i else None)
            if left is None and right is None: continue
            if None in (left, right): zero.add(left if right is None else right)
            elif left != right: parent[root(left)] = root(right)
        return len({root(k) for k in range(len(basis))} - {root(k) for k in zero})
    assert traces(5) == 1 and traces(2, 3) == 2 and traces(1, 1, 2) == 3
    sizes = lambda scale: [Fraction(rank, 4) * scale for rank in range(5)]
    assert sizes(1) != sizes(3) and [s / sizes(3)[-1] for s in sizes(3)] == sizes(1)


def contrast_orbit():
    """Contrast. The group of order two swaps two points or fixes one. Both have one orbit, and the crossed products have dimensions 4 and 2 and centers of dimensions 1 and 2."""
    from fractions import Fraction
    def rank(rows):
        rows, n = [[Fraction(x) for x in r] for r in rows], 0
        for c in range(len(rows[0])):
            p = next((i for i in range(n, len(rows)) if rows[i][c]), None)
            if p is None: continue
            rows[n], rows[p] = rows[p], rows[n]
            for i in range(n + 1, len(rows)):
                f = rows[i][c] / rows[n][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[n])]
            n += 1
        return n
    def crossed(points, swap):
        basis = [(x, g) for x in points for g in (0, 1)]; act = lambda g, x: swap(x) if g else x
        times = lambda a, b: (a[0], (a[1] + b[1]) % 2) if a[0] == act(a[1], b[0]) else None       # δ_x u_g · δ_y u_h
        rows = [[(times(z, b) == t) - (times(b, z) == t) for z in basis] for b in basis for t in basis]
        assert all((times(times(a, b), c) if times(a, b) else None) == (times(a, times(b, c)) if times(b, c) else None) for a in basis for b in basis for c in basis)
        orbits = {frozenset((x, swap(x))) for x in points}
        return len(orbits), len(basis), len(basis) - rank(rows)
    assert crossed((0, 1), lambda x: 1 - x) == (1, 4, 1)          # M₂(ℂ)
    assert crossed((0,), lambda x: x) == (1, 2, 2)                # ℂ ⊕ ℂ, one summand for each character of the stabilizer


def contrast_motive():
    """Contrast. Two Artin lines with one Hodge type and two returns at 3, and four curves with one rational motive and no isomorphism among them."""
    from fractions import Fraction
    from itertools import combinations
    line = lambda p: {'unit': 1, 'sign': 1 if p % 4 == 1 else -1}          # return at an odd prime on the lines of ℚ(i)
    assert line(3)['unit'] != line(3)['sign'] and line(5)['unit'] == line(5)['sign']
    curves = [(-1, 0), (4, 0), (-11, -14), (-11, 14)]
    count = lambda a, b, p: 1 + sum(1 + (0 if not (r := (x ** 3 + a * x + b) % p) else 1 if pow(r, (p - 1) // 2, p) == 1 else -1) for x in range(p))
    primes = [p for p in range(3, 200) if all(p % q for q in range(2, p))]
    for p in primes:
        assert len({count(a, b, p) for a, b in curves}) == 1
    assert [p + 1 - count(-1, 0, p) for p in (3, 5, 7, 11, 13)] == [0, -2, 0, 0, 6]
    assert any(count(-1, 0, p) != count(-1, 1, p) for p in primes)          # another curve is told apart
    def power(q, n):                    # is the rational number q an n-th power
        root = lambda m: next((r for r in range(m + 1) if r ** n >= m), 0)
        return (q >= 0 or n % 2 == 1) and all(root(abs(m)) ** n == abs(m) for m in (q.numerator, q.denominator))
    for (a, b), (c, d) in combinations(curves, 2):          # an isomorphism multiplies a by u⁴ and b by u⁶
        same = (b == 0) == (d == 0) and power(Fraction(c, a), 4) and (b == 0 or (power(Fraction(d, b), 6) and Fraction(c, a) ** 3 == Fraction(d, b) ** 2))
        assert not same
