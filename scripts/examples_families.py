"""Exact examples for the packet R2B, the 45 master families.

Each function belongs to the review in its name. It recomputes a Check or a corrected sentence
and shows that a tempting wrong version fails. Finite computations only. They prove nothing about
infinite cases beyond the argument given in the review.
"""


def t02_1():
    """Upper sets give x ≤ y iff x lies in the closure of {y}, and binary operations are weaker than finite
    ones."""
    from itertools import product, combinations
    N = range(3)
    pairs = [(i, j) for i in N for j in N if i != j]
    subsets = [frozenset(c) for r in range(4) for c in combinations(N, r)]
    posets = []
    for bits in product((0, 1), repeat=6):
        R = {p for p, b in zip(pairs, bits) if b} | {(i, i) for i in N}
        if any((b, a) in R for a, b in R if a != b): continue
        if all((a, d) in R for a, b in R for c, d in R if b == c): posets.append(R)
    assert len(posets) == 19
    def closure(R, y):
        opens = [U for U in subsets if all(b in U for a, b in R if a in U)]
        return {x for x in N if all(y in U for U in opens if x in U)}
    # x <= y iff x lies in the closure of {y}
    assert all(((x, y) in R) == (x in closure(R, y)) for R in posets for x in N for y in N)
    # tempting wrong version: y lies in the closure of {x}. True only for the antichain
    wrong = [R for R in posets if all(((x, y) in R) == (y in closure(R, x)) for x in N for y in N)]
    assert len(wrong) == 1 and len(wrong[0]) == 3
    # lattice maps of the chain 0 < 1: binary joins and meets allow constants, the empty ones do not
    C = [f for f in product((0, 1), repeat=2) if f[0] <= f[1]]
    binary = [f for f in C if all(f[max(a, b)] == max(f[a], f[b]) and f[min(a, b)] == min(f[a], f[b])
                                  for a in (0, 1) for b in (0, 1))]
    assert len(binary) == 3 and len([f for f in binary if f == (0, 1)]) == 1


def t05_1():
    """A finite space returns from its frame of open sets exactly when it is T₀."""
    from itertools import product, combinations
    X = range(3); full = frozenset(X); empty = frozenset()
    proper = [frozenset(c) for r in (1, 2) for c in combinations(X, r)]
    tops = []
    for bits in product((0, 1), repeat=6):
        T = {s for s, b in zip(proper, bits) if b} | {empty, full}
        if all(a | b in T and a & b in T for a in T for b in T): tops.append(sorted(T, key=sorted))
    assert len(tops) == 29
    def points(T):  # maps to {0,1} that preserve finite meets and all joins, the empty ones included
        out = []
        for v in product((0, 1), repeat=len(T)):
            f = dict(zip(T, v))
            if f[empty] == 0 and f[full] == 1 and all(
                    f[a | b] == max(f[a], f[b]) and f[a & b] == min(f[a], f[b]) for a in T for b in T):
                out.append(f)
        return out
    recovered = 0
    for T in tops:
        P = points(T); ev = [{U: int(x in U) for U in T} for x in X]
        assert all(e in P for e in ev)
        sober = all(p in ev for p in P) and all(ev[x] != ev[y] for x, y in combinations(X, 2))
        recovered += sober
    # finite spaces are sober iff they are T0. The other 10 topologies do not return from their opens
    assert recovered == 19 and recovered != len(tops)


def t11_1():
    """Pullback is an L² isometry for the image measure and does not see null points."""
    from fractions import Fraction as F
    from itertools import product
    mu = [F(1, 2), F(0), F(1, 3), F(1, 6)]                 # masses, one null point
    f = [0, 1, 0, 2]                                       # a map to three points
    nu = [sum((m for m, y in zip(mu, f) if y == j), F(0)) for j in range(3)]
    assert nu == [F(5, 6), 0, F(1, 6)]
    norm = lambda g, w: sum(m * x * x for m, x in zip(w, g))
    functions = list(product(range(-2, 3), repeat=3))
    # pullback along f is an isometry L2(nu) -> L2(mu) when nu is the image of mu
    assert all(norm([g[y] for y in f], mu) == norm(g, nu) for g in functions)
    # tempting wrong version: it is one for every measure of the same total mass on the target
    other = [F(1, 3)] * 3
    assert sum(other) == sum(mu)
    assert any(norm([g[y] for y in f], mu) != norm(g, other) for g in functions)
    # L2 sees the points of positive mass only, strict isomorphism counts all points
    dim = lambda w: sum(m > 0 for m in w)
    one, two = [F(1)], [F(1), F(0)]
    assert dim(one) == dim(two) and len(one) != len(two)


def t18_1():
    """The inverse of a nondegenerate two-form gives a Poisson bracket only if the form is closed."""
    from itertools import combinations
    from fractions import Fraction as F
    # polynomials in x,y,z,t as {exponents: coefficient}
    def add(f, g, c=1):
        h = dict(f)
        for k, v in g.items(): h[k] = h.get(k, 0) + c * v
        return {k: v for k, v in h.items() if v}
    def mul(f, g):
        h = {}
        for a, x in f.items():
            for b, y in g.items():
                k = tuple(i + j for i, j in zip(a, b)); h[k] = h.get(k, 0) + x * y
        return h
    def d(f, i): return {tuple(e - (j == i) for j, e in enumerate(k)): v * k[i] for k, v in f.items() if k[i]}
    X = [{tuple(int(i == j) for j in range(4)): 1} for i in range(4)]
    def br(P, f, g):
        h = {}
        for (i, j), c in P.items(): h = add(h, mul(c, add(mul(d(f, i), d(g, j)), mul(d(f, j), d(g, i)), -1)))
        return h
    def jacobi(P): return all(not add(add(br(P, a, br(P, b, c)), br(P, b, br(P, c, a))), br(P, c, br(P, a, b)))
                              for a, b, c in combinations(X, 3))
    one = {(0, 0, 0, 0): 1}; f = add(one, mul(X[0], X[0]))  # f = 1 + x^2 has no zero
    # inverse of dx^dy + dz^dt, a closed form, and of dx^dy + dz^dt/f with differential -f'/f^2 dx^dz^dt
    assert jacobi({(0, 1): one, (2, 3): one})
    assert not jacobi({(0, 1): one, (2, 3): f})             # nondegenerate, not closed: no Poisson bracket


def t19_1():
    """Contact forms with one cooriented kernel differ by a smooth positive factor, which need not be
    constant."""
    from fractions import Fraction as F
    def forms(x, scale):                       # alpha = dz - x dy, or (1+x^2) alpha, at (x,y,z)
        a = [F(0), F(-x), F(1)]
        da = [[F(0), F(-1), F(0)], [F(1), F(0), F(0)], [F(0)] * 3]          # d alpha = -dx^dy
        if scale:
            f, df = F(1 + x * x), [F(2 * x), F(0), F(0)]
            da = [[f * da[i][j] + df[i] * a[j] - df[j] * a[i] for j in range(3)] for i in range(3)]
            a = [f * u for u in a]
        return a, a[0] * da[1][2] - a[1] * da[0][2] + a[2] * da[0][1]       # form, a^da in dx^dy^dz
    ratios = set()
    for x in range(-3, 4):
        (a, v), (b, w) = forms(x, False), forms(x, True)
        assert all(a[i] * b[j] == a[j] * b[i] for i in range(3) for j in range(3))   # same kernel
        r = b[2] / a[2]; assert r > 0                                                # same coorientation
        assert v != 0 and w == r * r * v                                             # both contact
        ratios.add(r)
    # tempting wrong version: two such forms differ by a positive constant
    assert len(ratios) > 1


def t22_1():
    """Loops in the torus of G₂ lift to Spin(7), loops in the torus of U(3) need not."""
    from itertools import product
    # phi = 123+145+167+246-257-347-356. A rotation with speeds a,b,c in the planes 23,45,67 acts by E
    phi = {(1, 2, 3): 1, (1, 4, 5): 1, (1, 6, 7): 1, (2, 4, 6): 1, (2, 5, 7): -1, (3, 4, 7): -1, (3, 5, 6): -1}
    omega = {(2, 3): 1, (4, 5): 1, (6, 7): 1}
    def move(form, speeds):
        E = {}
        for (i, j), s in zip(omega, speeds): E[i], E[j] = (j, s), (i, -s)
        out = {}
        for t, c in form.items():
            for p, i in enumerate(t):
                if i not in E: continue
                j, s = E[i]; u = list(t); u[p] = j
                if len(set(u)) < len(u): continue
                sign = (-1) ** sum(u[a] > u[b] for a in range(len(u)) for b in range(a + 1, len(u)))
                k = tuple(sorted(u)); out[k] = out.get(k, 0) + sign * c * s
        return {k: v for k, v in out.items() if v}
    speeds = list(product(range(-3, 4), repeat=3))
    torus_G2 = [s for s in speeds if not move(phi, s)]
    torus_U3 = [s for s in speeds if not move(omega, s)]
    # a loop with speeds s closes up in Spin(7) iff sum(s) is even, and loops of a maximal torus generate pi_1
    assert len(torus_G2) == 37 and all(sum(s) % 2 == 0 for s in torus_G2)
    assert any(sum(s) % 2 for s in torus_U3) and len(torus_U3) == len(speeds)   # wrong for U(3)


def t23_1():
    """Quotients of S₄ by its 30 subgroups: isomorphic exactly for conjugate stabilizers, automorphisms
    N(H)/H, and two isomorphic Klein groups with different quotients."""
    from itertools import permutations, product
    G=list(permutations(range(4))); e=tuple(range(4))
    def mul(a,b): return tuple(a[b[i]] for i in range(4))
    def inv(a): return tuple(a.index(i) for i in range(4))
    def gen(*S):
        H={e}
        while True:
            N=H|{mul(a,s) for a in H for s in S}
            if N==H: return frozenset(H)
            H=N
    def conj(H,a): return frozenset(mul(mul(a,h),inv(a)) for h in H)
    def coset(a,H): return frozenset(mul(a,h) for h in H)
    def maps(H,K): return {coset(a,K) for a in G if all(coset(mul(h,a),K)==coset(a,K) for h in H)}  # H-fixed points of G/K
    subs={gen(a,b) for a,b in product(G,repeat=2)}
    assert len(subs)==30
    for H in subs:
        N=[a for a in G if conj(H,a)==H]
        assert len(maps(H,H))==len(N)//len(H)   # automorphisms of G/H are N(H)/H
        for K in subs:
            assert (len(H)==len(K) and bool(maps(H,K)))==any(conj(H,a)==K for a in G)
    V,W=gen((1,0,3,2),(2,3,0,1)),gen((1,0,2,3),(0,1,3,2))
    assert len(V)==len(W)==4 and all(mul(a,a)==e for a in V|W)
    assert not maps(V,W) and not maps(W,V)   # isomorphic subgroups, no equivariant map between the quotients


def t27_1():
    """Spec ℤ[i] and Spec ℤ[3i] share the generic fiber and differ over 3, where one fiber is good. Spec 𝔽₃
    and Spec(ℤ × 𝔽₃) are not flat."""
    from fractions import Fraction as F
    def mul(a,b,c,p=0):   # pairs x+y*t with t^2=-c, modulo p if p>0
        r=(a[0]*b[0]-c*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
        return tuple(x%p for x in r) if p else r
    def fiber(c,p):   # numbers of nonzero square-zero elements and of units in Z[t]/(p,t^2+c)
        R=[(x,y) for x in range(p) for y in range(p)]
        nil=[a for a in R if a!=(0,0) and mul(a,a,c,p)==(0,0)]
        return len(nil),sum(any(mul(a,b,c,p)==(1,0) for b in R) for a in R)
    s=(F(0),F(1)); t=(F(0),F(3))
    assert mul(t,t,1)==(-9,0) and mul(s,s,1)==(-1,0)   # t=3s over the rationals: Z[i] and Z[3i] share the generic fiber
    assert fiber(1,3)==(0,8)      # over 3 the ring Z[i] gives the field with nine elements, a good fiber
    assert fiber(9,3)==(2,6)      # Z[3i] gives F_3[t]/(t^2)
    assert fiber(1,3)!=fiber(9,3)   # so the base change to Q does not return the good fiber either
    assert all(fiber(1,p)==fiber(9,p) for p in (2,5,7,11,13))
    def flat(orders):   # sum of cyclic groups Z/n, n=0 for Z: multiplication by p is injective for every p
        return all(n==0 for n in orders if n!=1)
    assert flat([0,0]) and not flat([3]) and not flat([0,3])   # Spec F_3 and Spec(Z x F_3) are of finite type and not flat
    assert [n for n in [0,3] if n==0]==[0]   # after tensoring with Q the second one looks like Z


def t31_1():
    """The standard log point over 𝔽₅ has four automorphisms over the identity of the scheme."""
    from itertools import product
    p=5; U=range(1,p); TOP=4
    def mul(a,b): return (a[0]+b[0],a[1]*b[1]%p)
    def alpha(a): return a[1] if a[0]==0 else 0   # structure map of the standard log point over F_5
    M=[(n,u) for n in range(TOP+1) for u in U]
    def hom(m,c): return lambda a:(m*a[0],pow(c,a[0],p)*a[1]%p)   # 1 -> (m,c), identity on units
    good=[]
    for m,c in product(range(TOP+1),U):
        f=hom(m,c)
        assert all(f(mul(a,b))==mul(f(a),f(b)) for a in M for b in M)
        if all(alpha(f(a))==alpha(a) for a in M) and all(any(f(a)==b for a in M) for b in M): good.append((m,c))
    assert good==[(1,c) for c in U]
    assert len(good)==p-1>1      # the scheme Spec F_5 has one automorphism, the log point has four over it
    assert alpha(hom(0,1)((1,1)))!=alpha((1,1))   # 1 -> (0,1) respects the monoid law and breaks the structure map


def t41_1():
    """A period p^ℤ needs a zero component at p and the quotient by the finite units, and an orbit
    equivalence can change the period of a circle."""
    from fractions import Fraction as F
    from math import gcd
    def primes(n): return {d for d in range(2,n+1) if n%d==0 and all(d%e for e in range(2,d))}
    p=3; Q=[F(a,b) for a in range(1,28) for b in range(1,28) if gcd(a,b)==1]
    # scaling by lam>0 fixes the class of x iff a positive rational q=lam is a unit at every finite place where x is not zero
    def stab(zero): return sorted(q for q in Q if primes(q.numerator)|primes(q.denominator)<=zero)
    assert stab(set())==[1]                                   # A07: all components 1, trivial stabilizer
    assert stab({p})==[F(1,27),F(1,9),F(1,3),1,3,9,27]        # A07, A08: component zero at p, the powers of p
    assert stab({p})!=stab(set())
    A05=lambda zero: [q for q in Q if all(q==1 for l in (2,3,5,7) if l not in zero)]   # before the finite units are divided out q must equal 1 there
    assert A05({p})==[1]!=stab({p})   # the same point has the period log p in A07 only, so the quotient matters
    times=[F(k,12) for k in range(1,37)]; xs=[F(k,8) for k in range(8)]
    def period(c): return min(t for t in times if all((x+c*t-x)%1==0 for x in xs))   # flow x+ct on R/Z
    assert period(F(1))==1 and period(F(2))==F(1,2)
    assert {F(k,24)%1 for k in range(24)}=={2*F(k,48)%1 for k in range(24)}   # the same orbit at both speeds
    assert period(F(1))!=period(F(2))        # the identity is an orbit equivalence and changes the period
    h=lambda x:(-x)%1                        # conjugates speed 1 to speed -1 and keeps the clock
    assert all(h((x+t)%1)==(h(x)-t)%1 for x in xs for t in times) and period(F(-1))==period(F(1))
    assert not all((x+t)%1==(x+2*t)%1 for x in xs for t in times)   # the identity is no conjugacy


def t43_1():
    """Kock–Lawvere holds for functors on test algebras over 𝔽₃ and fails for nonzero rings ℤ/n in the topos
    of sets."""
    from itertools import product
    q=3; K=[(x,0) for x in range(q)]; E=list(product(range(q),repeat=2))   # k=F_3 and the dual numbers x+y*eps
    def mul(a,b): return (a[0]*b[0]%q,(a[0]*b[1]+a[1]*b[0])%q)
    def D(A): return [a for a in A if mul(a,a)==(0,0)]
    def sub(c): return lambda a:(a[0],a[1]*c%q)   # the algebra map eps -> c*eps
    assert D(K)==[(0,0)] and len(D(E))==q
    tables=[dict(zip(D(E),v)) for v in product(E,repeat=q)]
    natural=[f for f in tables if all(f[sub(c)(d)]==sub(c)(f[d]) for c in range(q) for d in D(E))]
    forms=[{d:((a+b*d[0])%q,b*d[1]%q) for d in D(E)} for a in range(q) for b in range(q)]   # d -> a+b*d
    assert len(natural)==q*q==len({tuple(sorted(f.items())) for f in forms})   # every map D -> R once
    assert all(f in natural for f in forms)
    assert len(tables)>len(natural)      # maps of sets that ignore the test algebras are too many
    assert len({(a+b*0)%q for a in range(q) for b in range(q)})==q<q*q   # on the point set D(k)={0} the slope disappears
    def kl(n):   # the axiom for the ring Z/n in the topos of sets
        S=[d for d in range(n) if d*d%n==0]
        return all(sum(all((a+b*d)%n==v for d,v in zip(S,f)) for a in range(n) for b in range(n))==1 for f in product(range(n),repeat=len(S)))
    assert kl(1) and not any(kl(n) for n in range(2,9))


def t45_1():
    """Yoneda by counting, and a monoid that has the presheaves of its idempotent splitting without being
    equivalent to it."""
    from itertools import product, permutations
    from math import factorial
    src=dict(a='A',e='A',r='A',b='B',s='B'); tgt=dict(a='A',e='A',r='B',b='B',s='A')   # a,b identities, rs=1, sr=e
    T={('r','s'):'b',('s','r'):'e',('e','e'):'e',('e','s'):'s',('r','e'):'r'}
    def comp(g,f): return f if g in 'ab' else g if f in 'ab' else T[g,f]
    def Hom(X,Y,M): return [f for f in M if (src[f],tgt[f])==(X,Y)]
    def nat(X,Y,M):   # natural transformations Hom(-,X) -> Hom(-,Y)
        P=[f for f in M if tgt[f]==X]; n=0
        for v in product(*[Hom(src[f],Y,M) for f in P]):
            t=dict(zip(P,v)); n+=all(t[comp(f,g)]==comp(t[f],g) for f in P for g in M if tgt[g]==src[f])
        return n
    for X,Y in product('AB',repeat=2): assert nat(X,Y,'aerbs')==len(Hom(X,Y,'aerbs'))
    assert nat('A','A','ae')==2
    def splits(M): return any(comp(r,s) in 'ab' and comp(s,r)=='e' for r in M for s in M if tgt[s]==src[r] and tgt[r]==src[s])
    assert splits('aerbs') and not splits('ae')   # the two categories are not equivalent
    for n in range(1,4):                          # but an idempotent set map splits, uniquely up to the k! labels of its image
        for m in product(range(n),repeat=n):
            if any(m[m[x]]!=m[x] for x in range(n)): continue
            for k in range(1,n+1):
                c=sum(all(p[i[j]]==j for j in range(k)) and all(i[p[x]]==m[x] for x in range(n)) for i in permutations(range(n),k) for p in product(range(k),repeat=n))
                assert c==factorial(k)*(k==len(set(m)))
