"""Exact examples for the packet R09, Langlands, physics and supplementary names.

Each function belongs to the review in its name. It recomputes a Check or a corrected sentence
and shows that a tempting wrong version fails. Finite computations only. They prove nothing about
infinite cases beyond the argument given in the review.
"""


def lc18_1():
    """ζ₃(−1) = 1/6, and on the trivial branch (s−1)ζ₃(s) is 3-adically continuous with the Euler factor and
    not without it."""
    # Kubota-Leopoldt zeta, trivial branch, p = 3: zeta_3(1-n) = (1-3^(n-1)) zeta(1-n) for even n, zeta(1-n) = -B_n/n.
    from fractions import Fraction as Q
    from math import comb
    B = [Q(1)]
    for m in range(1, 40): B.append(-sum(comb(m+1, j)*B[j] for j in range(m))/(m+1))
    def v3(x):
        if x == 0: return 99
        a, b, k = x.numerator, x.denominator, 0
        while a % 3 == 0: a //= 3; k += 1
        while b % 3 == 0: b //= 3; k -= 1
        return k
    assert (1 - 3)*(-B[2]/2) == Q(1, 6)                           # the Check: (-2)(-1/12) = 1/6
    N = range(2, 38, 2)                                           # positive multiples of p-1 = 2
    g = {n: (1 - Q(3)**(n-1))*B[n] for n in N}                    # (s-1) zeta_3(s) at s = 1-n
    assert all(v3(g[n] - g[m]) >= v3(Q(n - m)) for n in N for m in N if n != m)
    assert all(v3(g[n] - Q(2, 3)) >= v3(Q(n)) for n in N)         # tends to the residue 1-1/3 at s = 1
    assert all(v3(g[n]/(-n)) == -1 - v3(Q(n)) for n in N)         # zeta_3(1-n) grows like 1/|n|: a simple pole
    assert not all(v3(B[n] - B[m]) >= v3(Q(n - m)) for n in N for m in N if n != m)
    assert v3(B[2] - B[8]) == 0 < v3(Q(8 - 2))                    # without the Euler factor: B_2 - B_8 = 1/5


def lc18_2():
    """Kummer congruences modulo p^(k+1) hold with the Euler factor at p and fail without it."""
    # Kummer: n = m mod (p-1)p^k, p-1 not dividing n, gives (1-p^(n-1))B_n/n = (1-p^(m-1))B_m/m mod p^(k+1).
    from fractions import Fraction as Q
    from math import comb
    B = [Q(1)]
    for m in range(1, 70): B.append(-sum(comb(m+1, j)*B[j] for j in range(m))/(m+1))
    def v(x, p):
        if x == 0: return 99
        a, b, k = x.numerator, x.denominator, 0
        while a % p == 0: a //= p; k += 1
        while b % p == 0: b //= p; k -= 1
        return k
    for p in (5, 7):
        for i in range(2, p-1, 2):                                # the nontrivial even branches
            N = range(i, 68, p-1)
            f = {n: (1 - Q(p)**(n-1))*B[n]/n for n in N}
            assert all(v(f[n] - f[m], p) >= v(Q(n - m), p) + 1 for n in N for m in N if n != m)
    plain = {n: B[n]/n for n in (2, 22)}                          # the same values without the Euler factor at 5
    assert v(plain[22] - plain[2], 5) < v(Q(20), 5) + 1           # 22 = 2 mod 4*5, the congruence mod 25 fails


def lc20_1():
    """Regulator normalization with doubled complex coordinates, a fundamental unit of ℚ(√2) and the class
    number formula."""
    # Dirichlet regulator: log|x| at real places, 2 log|x| at complex places, then the class number formula.
    from math import log, sqrt, pi
    def mul(a, b):                                     # Z[t] with t^3 = 2, coefficient triples
        c = [0]*5
        for i in range(3):
            for j in range(3): c[i+j] += a[i]*b[j]
        return (c[0] + 2*c[3], c[1] + 2*c[4], c[2])
    u, w = (-1, 1, 0), (1, 1, 1)                       # u = t-1 at the real place, |t*omega-1|^2 = t^2+t+1
    assert mul(u, w) == (1, 0, 0)                      # |u|_R |u|_C^2 = N(u) = 1: the coordinates sum to zero
    assert mul(mul(u, u), w) != (1, 0, 0)              # with log|u|_C counted once the sum is (1/2)log|u|_R
    m2 = lambda x, y: (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])   # a + b sqrt 2
    e = (1, 1)
    assert m2(e, (1, -1)) == (-1, 0)                   # norm -1: the two real log coordinates are opposite
    units = [(a, b) for a in range(-9, 10) for b in range(-9, 10) if a*a - 2*b*b in (1, -1)]
    assert [x for x in units if 1 < x[0] + x[1]*sqrt(2) < 1 + sqrt(2) - 1e-9] == []   # e is fundamental
    L = sum((1, -1, -1, 1)[(n % 8)//2]/n for n in range(1, 800000, 2))   # L(1, chi_8), the residue of zeta_K
    res = lambda r1, r2, h, R, wK, d: 2**r1*(2*pi)**r2*h*R/(wK*sqrt(d))
    assert abs(res(2, 0, 1, log(1 + sqrt(2)), 2, 8) - L) < 1e-5
    assert abs(res(2, 0, 1, log(3 + 2*sqrt(2)), 2, 8) - L) > 0.1        # the unit e^2 of index two fails


def lc05_1():
    """𝒪(1) ⊕ 𝒪(−1) and 𝒪² share rank and degree, and only 𝒪² is semistable."""
    # Bundles on the schematic curve of an algebraically closed F: sums of stable O(d/r), gcd(d,r) = 1, rank r, degree d.
    from fractions import Fraction as Q
    from itertools import combinations
    parts = lambda E: [(Q(s).denominator, Q(s).numerator) for s in E]   # (rank, degree) of each summand
    rank = lambda E: sum(r for r, d in parts(E))
    deg = lambda E: sum(d for r, d in parts(E))
    slope = lambda E: Q(deg(E), rank(E))
    def semistable(E):                                  # no sum of summands has larger slope
        return all(slope(S) <= slope(E) for k in range(1, len(E)) for S in combinations(E, k))
    A, B = [1, -1], [0, 0]                              # O(1) + O(-1) and O^2
    assert (rank(A), deg(A)) == (rank(B), deg(B)) == (2, 0)
    assert semistable(B) and not semistable(A)          # the Check: rank and degree do not decide
    C, D = [Q(1, 2)], [0, 1]                            # O(1/2) and O + O(1)
    assert (rank(C), deg(C)) == (rank(D), deg(D)) == (2, 1)
    assert semistable(C) and not semistable(D)
    assert sorted(A) != sorted(B)                       # the slope decomposition is what rank and degree forget


def lc06_1():
    """Orbit dimension ⟨2ρ,μ⟩ from a count of sublattices of colength n."""
    # A sublattice L of 𝔽_q[[t]]² of colength n has one basis (tⁿ⁻ᵇ,f),(0,tᵇ) with f a polynomial of degree < b.
    from itertools import product
    def census(q,n):                                     # number of L of each type (n−m,m)
        count={}
        for b in range(n+1):
            for f in product(range(q),repeat=b):
                m=min([n-b,b]+[i for i,c in enumerate(f) if c])       # least order of an entry
                count[n-m,m]=count.get((n-m,m),0)+1
        return count
    for q in (2,3,5):
        assert census(q,1)=={(1,0):q+1}                  # colength one: the points of ℙ¹(𝔽_q)
        assert census(q,0)=={(0,0):1}                    # index one as a subgroup leaves L₀ alone
        assert census(q,2)=={(2,0):q*q+q,(1,1):1}
        for n in range(1,5):
            for (m1,m2),N in census(q,n).items():
                d=m1-m2                                  # ⟨2ρ,μ⟩ for ρ the half sum of the positive roots
                assert q**d<=N<q**(d+1)                  # a cell of dimension d
                assert d==0 or N<q**(2*d)                # ρ taken as the full sum would double d


def lc07_1():
    """The Satake sign makes the symmetric square of the ℙ¹ object the object of type (2,0)."""
    # GL₂ over 𝔽_q: chains L₂ ⊂ L₁ ⊂ L₀ with steps of colength one map to L₂. This is the convolution of ℙ¹ with ℙ¹.
    from fractions import Fraction as F
    from itertools import product
    def fibers(q):                                       # number of L₁ over each L₂
        lines=[(1,c) for c in range(q)]+[(0,1)]; out=[]
        for b in range(3):
            for f in product(range(q),repeat=b):         # L₂ has the basis (t²⁻ᵇ,f),(0,tᵇ)
                gens=[(int(b==2),f[0] if b else 0),(0,int(b==0))]     # its image in L₀/tL₀
                out.append(sum(all((x*v-y*u)%q==0 for x,y in gens) for u,v in lines))
        return sorted(out)
    for q in (2,3,5): assert fibers(q)==[1]*(q*q+q)+[q+1]              # one point off tL₀, a line over tL₀
    pts={q:len(fibers(q)) for q in (2,3,5)}; big=F(0)    # the closure of (2,0) is rationally smooth
    for q,n in pts.items():                              # its total cohomology is the point count at q = 1
        w=F(n)
        for r in pts:
            if r!=q: w*=F(1-r,q-r)
        big+=w
    assert big==3 and big+1==2*2                         # V⊗V = IC(2,0) + IC(1,1)
    deg=(-1,1)                                           # degrees of the two classes of the shifted ℙ¹
    def parts(sign):                                     # dimensions of Sym² and Λ² for the swap v⊗w ↦ sign·w⊗v
        tr=sum(sign(d,d) for d in deg); return (4+tr)//2,(4-tr)//2
    assert parts(lambda a,b:1)==(big,1)                  # Satake sign: Sym² of the standard representation is IC(2,0)
    assert parts(lambda a,b:(-1)**(a*b))==(1,3)          # the usual sign of graded spaces exchanges the two


def lc13_1():
    """Two refinements of Δ at p = 2 and their U₂ eigenvalues."""
    # Δ = q∏(1−qⁿ)²⁴ at p = 2, coefficients in ℤ[α] with α² = τ(2)α − 2¹¹ and β = τ(2) − α, written as pairs x+yα.
    N=60; c=[1]+[0]*N
    for n in range(1,N+1):
        for _ in range(24):
            for k in range(N,n-1,-1): c[k]-=c[k-n]
    tau=[0]+c[:N]; t,Q=tau[2],2**11
    mul=lambda u,v:(u[0]*v[0]-Q*u[1]*v[1],u[0]*v[1]+u[1]*v[0]+t*u[1]*v[1])
    alpha,beta=(0,1),(t,-1)
    assert t==-24 and mul(alpha,beta)==(Q,0) and t*t-4*Q!=0           # two distinct roots, neither is zero
    def stab(r):                                         # Δ(z) − r·Δ(2z)
        half=[tau[n//2] if n%2==0 else 0 for n in range(N+1)]
        return [(tau[n]-r[0]*half[n],-r[1]*half[n]) for n in range(N+1)]
    U=lambda h:[h[2*n] for n in range(N//2+1)]
    eigen=lambda h,r:U(h)==[mul(r,x) for x in h[:N//2+1]]
    assert eigen(stab(beta),alpha) and eigen(stab(alpha),beta)        # two points of weight 12 over the same Δ
    assert not eigen(stab(alpha),alpha)                  # Δ(z) − αΔ(2z) has the eigenvalue β
    assert not any(eigen([(x,0) for x in tau],r) for r in (alpha,beta))   # Δ itself is no eigenform of U₂


def lc14_1():
    """Lifts to dual numbers, and gluing for framed and unframed lifts."""
    # Lifts of a trivial representation of ℤₚ: the generator goes to 1+tX+t²Y. Conjugation by 1+tU+… adds [U,X] to Y.
    from itertools import product
    lifts=lambda p,order:[a for a in range(p) if order*a%p==0]         # (1+εa)^order = 1+order·εa
    assert len(lifts(3,9))==3 and len(lifts(2,4))==2     # quotients of ℤ₃ and ℤ₂: every a in k, one tangent dimension
    assert lifts(3,4)==[0]                               # a pro-2 group has no lift but the trivial one at p = 3
    def sides(n,p=2):                                    # D(B ×_A B) and D(B) ×_{D(A)} D(B) for A = k[t]/t², B = k[t]/t³
        M=list(product(range(p),repeat=n*n)); left=right=framed=0
        mul=lambda a,b:[sum(a[n*i+k]*b[n*k+j] for k in range(n)) for i in range(n) for j in range(n)]
        for X in M:
            moves=len({tuple((x-y)%p for x,y in zip(mul(U,X),mul(X,U))) for U in M})
            left+=len(M)**2//moves; right+=(len(M)//moves)**2; framed+=len(M)**2
        return left,right,framed
    assert sides(1)==(8,8,8)                             # scalar endomorphisms: a prorepresentable functor has equal sides
    left,right,framed=sides(2)
    assert (left,right)==(1408,736)                      # trivial rank two: the unframed functor is not prorepresentable
    assert framed==16**3                                 # framed lifts: 16³ on both sides, X, Y and Y′ are free


def lc16_1():
    """Transfer for SL₂ over ℚ₃ and its unramified elliptic torus needs the factor (−q)^(−d)."""
    # SL₂ over ℚ₃, X = 3ᵈ·X₀ with X₀ = rows (0,2),(1,0). 2 is a nonsquare unit, so X lies in an unramified elliptic torus H.
    # Lattices up to scale at distance n from ℤ₃² are the points v of ℙ¹(ℤ/3ⁿ). X preserves one if det(v,Xv) = 0 there.
    # Even distances give the orbital integral of X, odd ones that of its stable conjugate rows (0,2·3),(1/3,0) times 3ᵈ.
    q=3
    def fixed(d,n):
        m=q**n; P=[(1,y) for y in range(m)]+[(x,1) for x in range(0,m,q)] if n else [(1,0)]
        assert len(P)==((q+1)*q**(n-1) if n else 1)
        return sum(q**d*(x*x-2*y*y)%m==0 for x,y in P)
    for d in range(4):
        S=[fixed(d,n) for n in range(d+3)]
        assert S[d+1:]==[0,0] and all(S[:d+1])           # finitely many fixed lattices, all within distance d
        kappa=sum((-1)**n*s for n,s in enumerate(S)); stable=sum(S)
        assert kappa==(-q)**d                            # the transfer factor (−q)^(−d) gives 1, the integral on H
        assert d==0 or kappa!=1                          # without the transfer factor the two sides differ
        assert d==0 or stable not in (q**d,-q**d)        # the unsigned sum does not match either


def lc17_1():
    """A trace equals the sum of volumes times orbital integrals, on a finite group."""
    # Finite model: tr R(f) on functions on Γ∖G equals Σ vol(Γ_γ∖G_γ)·O_γ(f) over the conjugacy classes [γ] of Γ.
    from fractions import Fraction as F
    from itertools import permutations
    G=list(permutations(range(4))); e=G[0]
    mul=lambda a,b:tuple(a[i] for i in b)
    inv=lambda a:tuple(a.index(i) for i in range(4))
    c=(1,2,3,0); Gam=[e,c,mul(c,c),inv(c)]               # cyclic of order four
    f={g:(3*g[0]+g[1]*g[2])%7-1 for g in G}              # a test function with f(1) = 1
    coset=lambda g:min(mul(h,g) for h in Gam)
    trace=lambda f:sum(f[y] for x in {coset(g) for g in G} for y in G if coset(mul(x,y))==x)
    def geometric(f,volumes=True):
        s=0
        for C in {frozenset(mul(mul(h,g),inv(h)) for h in Gam) for g in Gam}:
            g=min(C); Z=[x for x in G if mul(x,g)==mul(g,x)]
            orbital=F(sum(f[mul(mul(inv(x),g),x)] for x in G),len(Z))
            s+=orbital*(F(len(Z),sum(x in Gam for x in Z)) if volumes else 1)
        return s
    assert f[e]!=0 and trace(f)==geometric(f)!=geometric(f,volumes=False)
    away={**f,e:0}                                       # support away from 1
    assert trace(f)-trace(away)==F(len(G),len(Gam))*f[e] and trace(away)!=0


def li01_1():
    """The sign character of ℚ(i) is trivial on ℚ× only with its factors at 2 and ∞."""
    # Local components on Q* of the quadratic character of Q(i)/Q. An odd p sends p to Frobenius, 2 and infinity are ramified.
    def split(a, p):
        v = 0
        while a % p == 0: a //= p; v += 1
        return v, a
    def local(a, v):
        if v == 'inf': return 1 if a > 0 else -1
        if v == 2: return 1 if split(a, 2)[1] % 4 == 1 else -1      # 2 = 1 + 1 is a norm from Q_2(i)
        return (1 if v % 4 == 1 else -1) ** split(a, v)[0]
    def places(a):
        return ['inf', 2] + [p for p in range(3, abs(a) + 1) if a % p == 0 and all(p % d for d in range(2, p))]
    def product(a, omit=None):
        out = 1
        for v in places(a):
            if v != omit: out *= local(a, v)
        return out
    A = [a for a in range(-200, 201) if a]
    assert (local(3, 3), local(5, 5)) == (-1, 1)                     # the values of the Check
    assert all(product(a) == 1 for a in A)                           # trivial on the diagonal rationals
    assert product(3, omit=2) == -1 and product(-1, omit='inf') == -1   # dropping a ramified place fails
    assert all(product(a, omit=2) == 1 for a in A if a > 0 and split(a, 2)[1] % 4 == 1)
    assert local(2, 2) == 1 and local(-2, 2) == -1                   # two uniformizers at 2 differ, so there is no Frobenius value


def li01_2():
    """Uniformizers to arithmetic Frobenius force units to act by the inverse character."""
    # Characters of the idele classes of Q ramified only at 5, as exponents of i. X(2) = i has order four.
    E = {pow(2, k, 5): k for k in range(4)}
    P = [p for p in range(2, 200) if p != 5 and all(p % d for d in range(2, p))]
    def on_rational(p, sign, m=1):
        """The rational prime p embedded diagonally: a uniformizer at p, a unit at 5, trivial elsewhere."""
        at_p = m * E[p % 5]                 # uniformizer to arithmetic Frobenius
        at_5 = sign * m * E[p % 5]          # units at 5 act through X^(sign m)
        return (at_p + at_5) % 4
    assert all(on_rational(p, -1) == 0 for p in P)            # units act by the inverse: an idele class character
    assert any(on_rational(p, +1) != 0 for p in P)            # the same sign at both places is not trivial on Q*
    assert all(on_rational(p, +1, m=2) == 0 for p in P)       # the quadratic character X^2 hides the mistake
    def return_by(u): return -E[u % 5] % 4                    # value at the idele equal to u at every place prime to p
    for p in P:
        assert return_by(pow(p, -1, 5)) == E[p % 5]           # multiplying units by 1/p is arithmetic Frobenius
    assert return_by(2) == 3 and E[2] == 1                    # multiplying them by p is its inverse, here -i and not i


def li02_1():
    """Local factors of y² = x³−x against its newform of level 32, with factor 1 at the bad prime 2."""
    # E: y^2 = x^3 - x, conductor 32. Its L-series against the newform q prod (1-q^4n)^2 (1-q^8n)^2 of level 32.
    N = 60
    def a(p): return p - sum((y*y - x**3 + x) % p == 0 for x in range(p) for y in range(p))
    def series(good_at_2):
        c = [0] + [1]*N
        for p in (p for p in range(2, N + 1) if all(p % d for d in range(2, p))):
            t = [1, a(p)]
            while p**len(t) <= N:                                   # 1/(1 - a T + p T^2), without p T^2 at the bad prime
                t.append(a(p)*t[-1] - (p if p > 2 or good_at_2 else 0)*t[-2])
            for n in range(1, N + 1):
                k, m = 0, n
                while m % p == 0: m //= p; k += 1
                c[n] *= t[k]
        return c
    f = [0, 1] + [0]*(N - 1)
    for step in (4, 8):
        for n in range(step, N + 1, step):
            for _ in range(2): f = [f[i] - (f[i-n] if i >= n else 0) for i in range(N + 1)]
    assert a(5) == -2 and (1 - a(5) + 5) == 8                       # the Check: eight points over F_5
    assert series(False) == f                                       # local factors agree at every prime up to 60
    assert series(True) != f and series(True)[4] == -2 and f[4] == 0   # the good polynomial 1 + 2T^2 is wrong at 2


def li04_1():
    """The monodromy relation fixes the direction of N, and N changes the local factor."""
    from fractions import Fraction as Q
    def mul(A, B): return [[sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    def times(c, A): return [[c*x for x in r] for r in A]
    q = Q(7)
    Phi, back = [[1/q, 0], [0, 1]], [[q, 0], [0, 1]]        # geometric Frobenius and its inverse, inertia acts trivially
    def conj(N): return mul(mul(Phi, N), back)
    zero, up, down = [[0, 0], [0, 0]], [[0, 1], [0, 0]], [[0, 0], [1, 0]]    # up sends e2 to e1, down sends e1 to e2
    assert conj(zero) == times(1/q, zero) and conj(up) == times(1/q, up)     # both pairs of the Check are parameters
    assert conj(down) != times(1/q, down)                                    # the opposite nilpotent is not one
    assert conj(up) != times(q, up)                                          # nor is up if geometric Frobenius has norm q
    def kernel(N): return [i for i in (0, 1) if N[0][i] == N[1][i] == 0]     # spanned by basis vectors for these N
    def inverse_factor(N, T):
        out = Q(1)
        for i in kernel(N): out *= 1 - Phi[i][i]*T                           # det(1 - T Phi) on ker N
        return out
    assert (len(kernel(zero)), len(kernel(up))) == (2, 1)
    T = Q(1, 3)
    assert inverse_factor(up, T) == 1 - T/q                                  # Steinberg
    assert inverse_factor(zero, T) == (1 - T/q)*(1 - T) != inverse_factor(up, T)   # forgetting N changes the L-factor


def li09_1():
    """The dual twist −1/c is taken from the critical level."""
    # Exact numbers a + b sqrt(2). For SL_2 the twist is t = k + 2, counted from the critical level k = -2.
    from fractions import Fraction as Q
    def add(x, y): return (x[0] + y[0], x[1] + y[1])
    def mul(x, y): return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    def inv(x): n = x[0]**2 - 2*x[1]**2; return (x[0]/n, -x[1]/n)
    def num(a, b=0): return (Q(a), Q(b))
    def dual(t): return mul(num(-1), inv(t))                      # c -> -1/c
    def central(t):                                               # Drinfeld-Sokolov reduction of affine sl_2: 13 - 6t - 6/t
        return add(num(13), mul(num(-6), add(t, inv(t))))
    root2 = num(0, 1)
    assert dual(root2) == num(0, Q(-1, 2)) and dual(dual(root2)) == root2       # the Check
    for t in (root2, num(3, 1), num(Q(3, 5), 2), num(-4, Q(1, 7))):
        k = add(t, num(-2))
        assert add(central(t), central(dual(t))) == num(26)                     # dual twists have complementary central charges
        unshifted = add(dual(k), num(2))                                        # the rule k -> -1/k on the raw level
        assert add(central(t), central(unshifted)) != num(26)
    assert add(dual(num(-2)), num(2)) == num(Q(5, 2))                           # and it sends the critical level to t = 5/2, not to infinity


def li10_1():
    """Flat SL₂ connections on a torus always keep extra symmetry, in genus two some keep only the center."""
    # Flat SL_2 connections on a closed surface, tested over F_3: tuples with product of commutators 1, up to conjugation.
    from itertools import product
    p = 3
    G = [m for m in product(range(p), repeat=4) if (m[0]*m[3] - m[1]*m[2]) % p == 1]
    I, minus = (1, 0, 0, 1), (p-1, 0, 0, p-1)
    def mul(x, y):
        return ((x[0]*y[0] + x[1]*y[2]) % p, (x[0]*y[1] + x[1]*y[3]) % p, (x[2]*y[0] + x[3]*y[2]) % p, (x[2]*y[1] + x[3]*y[3]) % p)
    def inv(x): return (x[3], -x[1] % p, -x[2] % p, x[0])
    def com(x, y): return mul(mul(x, y), mul(inv(x), inv(y)))
    def stabilizer(*xs): return {g for g in G if all(mul(g, x) == mul(x, g) for x in xs)}
    assert len(G) == 24
    torus = [(a, b) for a in G for b in G if com(a, b) == I]            # genus one: the two holonomies commute
    assert len(torus) == 24*7 and all(len(stabilizer(a, b)) > 2 for a, b in torus)
    lifted = [(a, b) for a in G for b in G if com(a, b) == minus]       # torus with an SO(3) bundle that does not lift to SU(2)
    assert lifted and all(stabilizer(a, b) == {I, minus} for a, b in lifted)   # so the genus one statement needs SU(2)
    a, b = (1, 1, 0, 1), (1, 0, 1, 1)
    assert mul(com(a, b), com(b, a)) == I                              # (a, b, b, a) is a flat connection in genus two
    assert stabilizer(a, b, b, a) == {I, minus}                        # only the center is left unbroken
    assert not any(stabilizer(x, y) == {I, minus} for x, y in torus)   # so the claim for every closed surface fails at genus one
    assert stabilizer() == set(G)                                      # genus zero: only the trivial connection, nothing is broken


def ph35_1():
    """The so(3) bracket obeys Jacobi with the squared radius as Casimir, a mere skew derivation bracket
    does not."""
    from itertools import product
    def add(*fs):                                   # polynomials in x, y, z as {exponents: coefficient}
        r = {}
        for f in fs:
            for e, c in f.items(): r[e] = r.get(e, 0) + c
        return {e: c for e, c in r.items() if c}
    def mul(f, g): return add(*({tuple(a + b for a, b in zip(d, e)): c*k} for d, c in f.items() for e, k in g.items()))
    def dif(f, i): return add(*({tuple(a - (j == i) for j, a in enumerate(e)): c*e[i]} for e, c in f.items() if e[i]))
    def neg(f): return {e: -c for e, c in f.items()}
    x, y, z, one = {(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}, {(0, 0, 0): 1}
    def bracket(V):                                 # {f,g} = V . (grad f x grad g)
        det = lambda f, g, i, j: add(mul(dif(f, i), dif(g, j)), neg(mul(dif(f, j), dif(g, i))))
        return lambda f, g: add(*(mul(V[i], det(f, g, (i + 1) % 3, (i + 2) % 3)) for i in range(3)))
    jacobi = lambda B, f, g, h: add(B(f, B(g, h)), B(g, B(h, f)), B(h, B(f, g)))
    F = [x, y, z, mul(x, y), add(mul(z, z), x), mul(mul(x, y), z)]
    r2 = add(mul(x, x), mul(y, y), mul(z, z))
    so3 = bracket([x, y, z])
    assert so3(x, y) == z and all(jacobi(so3, *t) == {} for t in product(F, repeat=3))
    assert all(so3(r2, f) == {} for f in F)         # spheres are unions of leaves
    so21 = bracket([x, y, neg(z)])                  # another Lie algebra: Jacobi holds, the squared radius is no Casimir
    assert all(jacobi(so21, *t) == {} for t in product(F, repeat=3)) and so21(r2, x) != {}
    skew = bracket([y, {}, one])                    # skew and Leibniz alone do not give Jacobi
    assert skew(x, y) == one and jacobi(skew, x, y, z) != {}


def ph02_1():
    """Legendre transform and Hamilton's equations for a mass matrix, with a wrong sign and a singular
    matrix that fail."""
    from fractions import Fraction as F
    from itertools import product
    dot = lambda a, b: sum(s*t for s, t in zip(a, b))
    app = lambda M, v: [dot(r, v) for r in M]
    M, k = [[F(2), F(1)], [F(1), F(3)]], 5          # L = v.Mv/2 - k q.q/2 with positive definite M
    d = M[0][0]*M[1][1] - M[0][1]*M[1][0]
    I = [[M[1][1]/d, -M[0][1]/d], [-M[1][0]/d, M[0][0]/d]]
    L = lambda q, v: dot(v, app(M, v))/2 - F(k)*dot(q, q)/2
    H = lambda q, p: dot(p, app(I, p))/2 + F(k)*dot(q, q)/2
    omega = lambda X, Y: dot(X[0], Y[1]) - dot(X[1], Y[0])          # sum of dq ^ dp = -d(p dq)
    grid = list(product((-2, 0, 1, F(1, 3)), repeat=2)); e = [(1, 0), (0, 1), (0, 0)]
    wrong = 0
    for q, v in product(grid, repeat=2):
        p = app(M, v)                               # fiber derivative of L
        assert dot(p, v) - L(q, v) == H(q, p) and app(I, p) == list(v)      # H = pv - L, and v returns from p
        dH = lambda a, b: k*dot(q, a) + dot(v, b)
        X, Y = (v, [-k*s for s in q]), (v, [k*s for s in q])        # p' = -dH/dq, and the wrong sign
        assert all(omega(X, (a, b)) == dH(a, b) for a in e for b in e)
        wrong += any(omega(Y, (a, b)) != dH(a, b) for a in e for b in e)
    assert wrong == sum(any(q) for q in grid)*len(grid) > 0
    S = [[1, 1], [1, 1]]                            # singular masses: distinct velocities, one momentum
    assert app(S, (1, -1)) == app(S, (0, 0))


def ph06_1():
    """Rational boosts and a rotation preserve the interval, the Galilean boost does not, and −1 exchanges
    future and past."""
    from fractions import Fraction as F
    R = range(4); g = [-1, 1, 1, 1]                 # signature (-,+,+,+), c = 1
    one = [[F(i == j) for j in R] for i in R]
    mul = lambda A, B: [[sum(A[i][k]*B[k][j] for k in R) for j in R] for i in R]
    app = lambda A, v: [sum(A[i][k]*v[k] for k in R) for i in R]
    q = lambda v: sum(s*a*a for s, a in zip(g, v))
    lorentz = lambda A: all(sum(g[k]*A[k][i]*A[k][j] for k in R) == g[i]*(i == j) for i in R for j in R)
    def plane(a, b, aa, ab, ba, bb):                # linear map in the plane of the axes a and b
        A = [r[:] for r in one]; A[a][a], A[a][b], A[b][a], A[b][b] = map(F, (aa, ab, ba, bb)); return A
    def boost(k, a): c, s = (k + 1/k)/2, (k - 1/k)/2; return plane(0, a, c, -s, -s, c)      # k is the Doppler factor
    turn = plane(1, 2, F(3, 5), F(-4, 5), F(4, 5), F(3, 5))
    L = mul(mul(boost(F(2), 1), turn), boost(F(3), 3))
    assert boost(F(2), 1)[1][:2] == [F(-3, 4), F(5, 4)] and lorentz(L)       # speed 3/5, factor 5/4
    v, null, future = [2, 1, -3, 5], [1, 1, 0, 0], [1, 0, 0, 0]
    assert q(app(L, v)) == q(v) and q(null) == 0 and q(app(L, null)) == 0 and app(L, future)[0] >= 1
    galilei = plane(0, 1, 1, 0, F(-3, 5), 1)        # t' = t, x' = x - 3t/5
    assert not lorentz(galilei) and q(app(galilei, null)) != 0
    minus = [[-a for a in r] for r in one]          # determinant +1, preserves the interval, exchanges future and past
    assert lorentz(minus) and q(app(minus, v)) == q(v) and app(minus, future)[0] < 0
    double = [[2*a for a in r] for r in one]        # keeps the null cone and is no Lorentz transformation
    assert q(app(double, null)) == 0 and not lorentz(double)


def ph05_1():
    """Fisher information in β equals the energy variance, and at β = 0 the probabilities forget every
    energy."""
    from fractions import Fraction as F
    from itertools import product
    def law(x, E):                                  # Gibbs law with x = exp(-beta), so x = 1 is beta = 0
        w = [x**e for e in E]; return tuple(a/sum(w) for a in w)
    def var(p, E): m = sum(a*e for a, e in zip(p, E)); return sum(a*(e - m)**2 for a, e in zip(p, E))
    def slope(x, E):                                # derivative of the law in beta, where d(x**e) = -e x**e
        w = [x**e for e in E]; dw = [-e*a for a, e in zip(w, E)]
        return [(b*sum(w) - a*sum(dw))/sum(w)**2 for a, b in zip(w, dw)]
    levels = list(product(range(4), repeat=3))
    shift = lambda E, D: len({a - b for a, b in zip(E, D)}) == 1
    for x in (F(1, 2), F(3), F(1)):                 # Fisher information in beta equals the energy variance
        for E in levels: assert sum(b*b/a for a, b in zip(law(x, E), slope(x, E))) == var(law(x, E), E)
    assert law(F(1), (0, 1)) == (F(1, 2), F(1, 2)) and var(law(F(1), (0, 1)), (0, 1)) == F(1, 4)
    def lost(x):                                    # is the common shift the whole loss at this beta?
        P = {E: law(x, E) for E in levels}; return all((P[E] == P[D]) == shift(E, D) for E in levels for D in levels)
    assert lost(F(1, 2)) and lost(F(3))
    assert not lost(F(1)) and len({law(F(1), E) for E in levels}) == 1       # beta = 0 forgets every energy
    assert law(F(1, 4), (0, 1, 3)) == law(F(1, 2), (0, 2, 6)) and not shift((0, 1, 3), (0, 2, 6))    # beta unknown


def ph08_1():
    """The zeros of a section count F/(2π) for d−iA and its negative for d+iA."""
    import random
    random.seed(1); N = 60                          # potentials along edges in units of 2 pi/N
    faces = []                                      # octahedron with outward orientation
    for x in (1, -1):
        for y in (1, -1):
            for z in (1, -1): f = [(x, 0), (y, 1), (z, 2)]; faces.append(f if x*y*z > 0 else f[::-1])
    edges = sorted({tuple(sorted(e)) for f in faces for e in zip(f, f[1:] + f[:1])})
    mid = lambda k: (k + N//2 - 1) % N - N//2 + 1   # representative in (-N/2, N/2]
    on = lambda A, e: A[e] if e in A else -A[e[::-1]]
    def zeros(A, sign):                             # signed zeros of the section 1 for the covariant derivative d + sign*i*A
        total = 0
        for f in faces:
            E = list(zip(f, f[1:] + f[:1])); flux = mid(sum(on(A, e) for e in E))
            turns = sum(on({e: mid(sign*A[e]) for e in A}, e) for e in E) - sign*flux
            assert turns % N == 0; total += turns//N
        return total
    charges = set()
    for _ in range(300):
        A = {e: random.randrange(N) for e in edges}
        flux = [mid(sum(on(A, e) for e in zip(f, f[1:] + f[:1]))) for f in faces]
        assert sum(flux) % N == 0 and any(a % N for a in flux)      # the total flux is quantized, the local ones are not
        c = sum(flux)//N; charges.add(c)
        assert zeros(A, -1) == c and zeros(A, 1) == -c              # F/(2 pi) gives c1 for d - iA, minus c1 for d + iA
    assert len(charges) > 1 and any(charges)


def ph03_1():
    """The slice integral of the symplectic current is conserved for one mass and fails for two."""
    from fractions import Fraction as F
    N, T = 6, 12                                    # a closed space of N points, slices t = 0, 1, ...
    def solve(u, v, m2):                            # leapfrog for u'' = Laplacian u - m2 u with step ratio 1/2
        out = [u, v]
        for _ in range(T):
            a, b = out[-2:]
            out.append([2*b[i] - a[i] + F(1, 4)*(b[(i + 1) % N] - 2*b[i] + b[i - 1] - m2*b[i]) for i in range(N)])
        return out
    density = lambda u, v, t, i: u[t][i]*v[t + 1][i] - v[t][i]*u[t + 1][i]           # u v' - v u'
    flux = lambda u, v, t, i: F(1, 4)*(u[t][i]*v[t][(i + 1) % N] - v[t][i]*u[t][(i + 1) % N])
    u = solve([1, 0, 2, 0, 0, -1], [0, 1, 1, 0, 3, 0], 1)
    data = [0, 1, 0, -2, 1, 0], [1, 1, 0, 0, 2, 5]
    v, w = solve(*data, 1), solve(*data, 2)         # the same initial data with mass squared 1 and 2
    for t in range(1, T):
        for i in range(N): assert density(u, v, t, i) - density(u, v, t - 1, i) == flux(u, v, t, i) - flux(u, v, t, i - 1)
    total = lambda a, b, S=range(N): {sum(density(a, b, t, i) for i in S) for t in range(T)}
    assert len(total(u, v)) == 1 and total(u, v) != {0}              # one value on all slices
    assert len(total(u, w)) > 1                                      # different masses
    assert len(total(u, v, range(3))) > 1                            # half of the slice loses flux at its ends
    plus = {sum(u[t][i]*v[t + 1][i] + v[t][i]*u[t + 1][i] for i in range(N)) for t in range(T)}
    assert len(plus) > 1                                             # the symmetric combination is not conserved


def ph10_1():
    """Unitary maps and complex conjugation preserve transition probabilities, but conjugation is induced by
    no unitary map."""
    from itertools import product
    ip=lambda u,v:sum(x.conjugate()*y for x,y in zip(u,v))              # Gaussian integers, exact in floats
    n2=lambda z:(z*z.conjugate()).real
    G=[complex(a,b) for a in (-1,0,1) for b in (-1,0,1)]
    proj=lambda v:[x*y.conjugate() for x in v for y in v]               # <v,v> times the rank-one projector
    same=lambda u,v:all(p*ip(v,v)==q*ip(u,u) for p,q in zip(proj(u),proj(v)))
    R=[]                                                                # one vector for every ray
    for v in product(G,G):
        if v!=(0,0) and not any(same(v,r) for r in R): R.append(v)
    U=lambda v:(v[0]+1j*v[1],1j*v[0]+v[1])                              # U*U = 2, a unitary up to a positive factor
    J=lambda v:tuple(z.conjugate() for z in v)                          # complex conjugation, antiunitary
    S=lambda v:(v[0]+v[1],v[1])                                         # a shear, invertible and not unitary
    size=lambda u:ip(u,u).real
    def probabilities(T): return all(n2(ip(T(u),T(v)))*size(u)*size(v)==n2(ip(u,v))*size(T(u))*size(T(v)) for u in R for v in R)
    def cycle(u,v,w): return ip(u,v)*ip(v,w)*ip(w,u)                    # its phase is a function of the three rays
    def cycles(T): return all(cycle(T(u),T(v),T(w))*size(u)*size(v)*size(w)==cycle(u,v,w)*size(T(u))*size(T(v))*size(T(w)) for u in R for v in R for w in R)
    assert len(R)==14 and same((1,1),(1j,1j)) and not same((1,1),(1,1j))  # global phase lost, relative phase kept
    assert probabilities(U) and probabilities(J) and not probabilities(S)
    assert cycles(U)                                                    # kept by every unitary
    assert not cycles(J)                                                # so conjugation preserves probabilities, yet no unitary induces it
    assert cycle((1,0),(1,1),(1,1j))==1+1j and cycle((1,0),(1,1),(1,-1j))==1-1j


def ph11_1():
    """Transposition sends states to states and is no channel, and Bell states share their reductions."""
    from itertools import combinations, product
    R=range(2); E=lambda i,j:[[int((a,b)==(i,j)) for b in R] for a in R]
    def det(M): return M[0][0] if len(M)==1 else sum((-1)**k*M[0][k]*det([r[:k]+r[k+1:] for r in M[1:]]) for k in range(len(M)))
    psd=lambda M:all(det([[M[a][b] for b in S] for a in S])>=0 for r in range(1,len(M)+1) for S in combinations(range(len(M)),r))
    transpose=lambda X:[[X[j][i] for j in R] for i in R]
    K=[[[5,0],[0,4]],[[0,3],[0,0]]]                              # 5 times the Kraus operators of amplitude damping
    damping=lambda X:[[sum(k[i][a]*X[a][b]*k[j][b] for k in K for a in R for b in R) for j in R] for i in R]
    trace=lambda f:{(i,j):sum(f(E(i,j))[k][k] for k in R) for i,j in product(R,R)}
    half=lambda f:[[f(E(i,j))[k][l] for j,l in product(R,R)] for i,k in product(R,R)]       # f on one half of (00+11)(00+11)*
    G=[complex(a,b) for a in (-1,0,1) for b in (-1,0,1)]
    def positive(f):                                             # f(vv*) >= 0, tested on Gaussian integers, exact
        for v in product(G,G):
            Y=f([[a*b.conjugate() for b in v] for a in v])
            if any(sum(x[i].conjugate()*Y[i][j]*x[j] for i in R for j in R).real<0 for x in product(G,G)): return False
        return True
    assert trace(damping)=={(0,0):25,(0,1):0,(1,0):0,(1,1):25} and positive(damping) and psd(half(damping))    # a channel
    assert trace(transpose)=={(0,0):1,(0,1):0,(1,0):0,(1,1):1} and positive(transpose)      # states go to states
    assert not psd(half(transpose))                              # yet half of a Bell state leaves the state space
    s=[0,1,-1,0]; assert sum(s[a]*half(transpose)[a][b]*s[b] for a in range(4) for b in range(4))==-2
    bell=[{(0,0):1,(1,1):e,(0,1):0,(1,0):0} for e in (1,-1)]
    assert sum(bell[0][k]*bell[1][k] for k in bell[0])==0        # orthogonal vectors, all four reductions are 2(I/2)
    for b in bell: assert all(sum(b[i,k]*b[j,k] for k in R)==sum(b[k,i]*b[k,j] for k in R)==int(i==j) for i in R for j in R)


def ph13_1():
    """The modes of one free boson satisfy the Virasoro bracket with the cocycle (m³−m)/12 and c = 1."""
    from fractions import Fraction as F
    from itertools import product
    def add(u,v,s=1):
        w=dict(u)
        for k,c in v.items(): w[k]=w.get(k,0)+s*c
        return {k:c for k,c in w.items() if c}
    def a(n,v):                                # current modes [a_m,a_n] = m delta(m+n) on Fock space, a_0 = 0
        if n<0: return {tuple(sorted(p+(-n,))):c for p,c in v.items()}
        return {p[:p.index(n)]+p[p.index(n)+1:]:c*n*p.count(n) for p,c in v.items() if n in p}
    def L(n,v):                                # L_n = 1/2 sum :a_j a_(n-j): with annihilators on the right
        M=max([sum(p) for p in v],default=0)+abs(n)+1; w={}
        for j in range(-M,M+1): w=add(w,a(min(j,n-j),a(max(j,n-j),v)),F(1,2))
        return w
    states=[(),(1,),(2,),(1,1),(3,),(1,2),(1,1,1)]; S=range(-4,5)
    def virasoro(central):                     # [L_m,L_n] = (m-n)L_(m+n) + central(m) delta(m+n)
        for m,n,p in product(S,S,states):
            v={p:F(1)}; right={k:c*(m-n) for k,c in L(m+n,v).items() if m!=n}
            if m+n==0: right=add(right,v,central(m))
            if add(L(m,L(n,v)),L(n,L(m,v)),-1)!=right: return False
        return True
    def jacobi(p): return all((m-n)*p(l)+(n-l)*p(m)+(l-m)*p(n)==0 for l in S for m in S for n in [-l-m])
    assert virasoro(lambda m:F(m**3-m,12))     # the modes of one current have c = 1
    assert not virasoro(lambda m:0) and not virasoro(lambda m:F(m**3,12)) and not virasoro(lambda m:F(m**3-m,24))
    assert jacobi(lambda m:m**3-m) and jacobi(lambda m:m) and not jacobi(lambda m:m**5) and not jacobi(lambda m:abs(m))
    assert L(-1,{():1})==L(0,{():1})==L(1,{():1})=={} and L(-2,{():1})!={}      # vacuum fixed by sl2 only


def ph14_1():
    """Two theories agree on every closed surface and are not isomorphic."""
    from itertools import product
    class Theory:                              # circle algebra C[x,..]/(x_i^b_i), trace = coefficient of the top monomial
        def __init__(s,*bounds): s.B=list(product(*map(range,bounds))); s.one={s.B[0]:1}; s.top=s.B[-1]
        def pants(s,u,v):
            w={}
            for (m,c),(n,d) in product(u.items(),v.items()):
                e=tuple(map(sum,zip(m,n)))
                if e in s.B: w[e]=w.get(e,0)+c*d
            return w
        def cap(s,u): return u.get(s.top,0)
        def closed(s,g):                       # genus g: cap after g handles, a handle is the sum of e * dual(e)
            u,h=s.one,{}
            for m in s.B:
                for k,c in s.pants({m:1},{tuple(t-x for t,x in zip(s.top,m)):1}).items(): h[k]=h.get(k,0)+c
            for _ in range(g): u=s.pants(u,h)
            return s.cap(u)
        def laws(s):                           # a disc glued into the pants gives the cylinder, and the pairing is perfect
            return all(s.pants(s.one,{m:1})=={m:1} and sum(s.cap(s.pants({m:1},{n:1})) for n in s.B)==1 for m in s.B)
        def cubes(s):                          # is there a nilpotent element with nonzero cube
            return any(any(s.pants(s.pants(u,u),u).values()) for c in product((0,1,2),repeat=len(s.B)-1) for u in [dict(zip(s.B[1:],c))])
    A,B,C=Theory(4),Theory(2,2),Theory(2)
    assert A.laws() and B.laws() and [A.closed(g) for g in range(5)]==[0,4,0,0,0]   # the torus gives dim = 4
    assert [B.closed(g) for g in range(5)]==[0,4,0,0,0]!=[C.closed(g) for g in range(5)]
    assert A.cubes() and not B.cubes()         # equal on every closed surface, and yet no isomorphism of theories


def ph15_1():
    """The ordinary critical set loses Koszul cohomology in degree −1 exactly when the critical points are
    not isolated."""
    from fractions import Fraction as F
    def rank(M):
        M=[r[:] for r in M]; k=0
        for c in range(len(M[0]) if M else 0):
            i=next((i for i in range(k,len(M)) if M[i][c]),None)
            if i is None: continue
            M[k],M[i]=M[i],M[k]
            for i in range(k+1,len(M)):
                q=F(M[i][c],1)/M[k][c]; M[i]=[x-q*y for x,y in zip(M[i],M[k])]
            k+=1
        return k
    S=lambda d:[(i,d-i) for i in range(d+1)]                       # monomials of degree d in x, y (none for d<0)
    def partial(f,i): return {(a-(i==0),b-(i==1)):c*(a,b)[i] for (a,b),c in f.items() if (a,b)[i]}
    def times(m,g): return {(m[0]+a,m[1]+b):c for (a,b),c in g.items()}
    def koszul(f,e):                                               # dim H^0, H^-1, H^-2 in polynomial degree e
        s=sum(next(iter(f)))-1; g=[partial(f,0),partial(f,1)]      # Q xi_i = d_i f, xi_i of degree -1
        one=[(i,m) for i in (0,1) for m in S(e-s)]
        Q1=[[times(m,g[i]).get(t,0) for t in S(e)] for i,m in one]
        Q2=[[(-1)**(i==0)*times(m,g[1-i]).get(t,0) for i,t in one] for m in S(e-2*s)]
        assert all(sum(a*b for a,b in zip(r,c))==0 for r in Q2 for c in zip(*Q1))      # Q^2 = 0
        return len(S(e))-rank(Q1),len(one)-rank(Q1)-rank(Q2),len(S(e-2*s))-rank(Q2)
    isolated,line,none={(3,0):1,(0,3):1},{(2,1):1},{(2,0):1}       # x^3+y^3, x^2 y, x^2
    assert [koszul(isolated,e) for e in range(7)]==[(1,0,0),(2,0,0),(1,0,0)]+[(0,0,0)]*4     # only degree 0, Milnor number 4
    assert [koszul(line,e)[1] for e in range(7)]==[0,0,0,1,1,1,1]  # discarded by the ordinary zeros, in degree -1
    assert all(koszul(none,e)[1]==1 for e in range(1,7))           # critical line x=0, xi_2 survives: H^-1 = k[y] xi_2


def ph36_1():
    """Nested insertion agrees with direct insertion only with signs, and ordinary covers do not suffice for
    descent."""
    from itertools import combinations, product
    # Odd excitations at points: F(U) has the finite subsets of U as basis, disjoint inputs multiply by the wedge product
    def insert(*parts):                                    # sorted list of points and the sign of the sorting
        w=sum(parts,()); return tuple(sorted(w)),(-1)**sum(a>b for i,a in enumerate(w) for b in w[i+1:])
    def basis(U,k=99): return [c for r in range(min(k,len(U))+1) for c in combinations(sorted(U),r)]
    def rank(M,p=101):
        M=[r[:] for r in M]; k=0
        for c in range(len(M[0]) if M else 0):
            i=next((i for i in range(k,len(M)) if M[i][c]%p),None)
            if i is None: continue
            M[k],M[i]=M[i],M[k]; q=pow(M[k][c],-1,p)
            for i in range(k+1,len(M)): f=M[i][c]*q; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[k])]
            k+=1
        return k
    def glued(C,k=99):                                     # dimension of the cokernel of sum F(U_i n U_j) -> sum F(U_i)
        col=[(i,c) for i,U in enumerate(C) for c in basis(U,k)]
        d=[[(x==(i,c))-(x==(j,c)) for x in col] for i,j in combinations(range(len(C)),2) for c in basis(C[i]&C[j],k)]
        return len(col)-rank(d)
    for a,b,c in product(basis({0,3}),basis({1}),basis({2,4})):
        ab,s=insert(a,b); abc,t=insert(ab,c)
        assert (abc,s*t)==insert(a,b,c) and insert(b,a)==(ab,s*(-1)**(len(a)*len(b)))      # nested insertion, graded symmetry
    assert insert((3,),(1,))!=insert((1,),(3,))            # symmetry without the sign fails
    X={0,1,2,3}
    for r in range(1,4): C=[X-{x} for x in range(r+1)]; assert glued(C,1)==1+4 and glued(C,r)==len(basis(X,r)) and glued(C)==16-2**(3-r)<16


def ph18_1():
    """128 bosonic and 128 fermionic states of eleven-dimensional supergravity, type IIA by restriction to
    Spin(8), and three wrong counts."""
    from collections import Counter as C
    from itertools import combinations, product
    from math import comb, prod
    # Weights of Spin(9) and Spin(8), doubled so that they are integers. Both groups have rank four.
    add = lambda *ws: tuple(map(sum, zip(*ws)))
    V8 = [tuple(s*(i == j) for j in range(4)) for i in range(4) for s in (2, -2)]; V9 = V8 + [(0,)*4]
    S9 = list(product((1, -1), repeat=4)); Sp, Sm = [[w for w in S9 if prod(w) == e] for e in (1, -1)]
    tensor = lambda A, B: C(add(a, b) for a in A for b in B)
    forms = lambda A, k: C(add(*c) for c in combinations(A, k))
    metric = forms(V9, 2) + C(add(a, a) for a in V9) - C([(0,)*4])     # traceless symmetric tensors
    C3, gravitino = forms(V9, 3), tensor(V9, S9) - C(S9)               # three-forms, vector-spinors without gamma trace
    size = lambda A: sum(A.values())
    assert (size(metric), size(C3), size(gravitino)) == (44, 84, 128) and size(metric + C3) == size(gravitino)
    # Sixteen real fermion zero modes, as in the matrix model at N = 1, act on 2^8 states with the same weights.
    half, state = [w for w in S9 if w[0] == 1], {1: C(), -1: C()}
    for e in product((1, -1), repeat=8):
        state[prod(e)][tuple(sum(s*w[j] for s, w in zip(e, half))//2 for j in range(4))] += 1
    assert state[1] == metric + C3 and state[-1] == gravitino
    # Reduction on a circle restricts to Spin(8). The result is type IIA. Type IIB has the same number of states and other weights.
    IIA, IIB = tensor(V8, V8) + tensor(Sp, Sm), tensor(V8, V8) + tensor(Sp, Sp)
    assert metric + C3 == IIA and size(IIA) == size(IIB) == 128 and metric + C3 != IIB
    assert gravitino == tensor(V8, Sm) + tensor(Sp, V8)
    # Wrong counts: components of the fields at a point, the massive little group SO(10), a gravitino with its gamma trace.
    assert comb(11, 3) + 66 != 128 and comb(10, 3) + 54 != 128 and len(V9)*len(S9) == 144 != 128


def ph38_1():
    """Two separated points have eight off-diagonal modes of frequency |x−y| and one gauge direction,
    matched by sixteen fermionic values."""
    # Two D0-brane positions x, y in Z^9 and X^i = [[x_i, w_i], [w_i, y_i]] with small real off-diagonal entries w_i.
    def mul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def kron(A, B): return [[a*b for a in r for b in s] for r in A for s in B]
    def V(x, y, w):                                  # potential -1/2 sum_{i<j} Tr [X^i, X^j]^2
        X = [[[a, c], [c, b]] for a, b, c in zip(x, y, w)]; v = 0
        for i in range(len(X)):
            for j in range(i):
                P, Q = mul(X[i], X[j]), mul(X[j], X[i]); K = [[p - q for p, q in zip(r, s)] for r, s in zip(P, Q)]
                v -= mul(K, K)[0][0] + mul(K, K)[1][1]
        return v//2
    def quadratic(x, y, w):                          # V(sw) = s^2 V2 + s^4 V4, so 12 V2 = 16 V(w) - V(2w)
        q, r = divmod(16*V(x, y, w) - V(x, y, [2*a for a in w]), 12); assert r == 0; return q
    x, y = (3, 1, 0, 2, 0, 0, 1, 0, 4), (1, 0, 0, 0, 1, 0, 0, 2, 0); d = [a - b for a, b in zip(x, y)]; r2 = sum(a*a for a in d)
    E9 = [[int(i == j) for j in range(9)] for i in range(9)]; q = [quadratic(x, y, e) for e in E9]
    H = [[q[i] if i == j else (quadratic(x, y, [a + b for a, b in zip(E9[i], E9[j])]) - q[i] - q[j])//2 for j in range(9)] for i in range(9)]
    assert mul(H, H) == [[r2*a for a in r] for r in H] and sum(H[i][i] for i in range(9)) == 8*r2   # eigenvalue r2, eight times
    assert mul(H, [[a] for a in d]) == [[0]]*9 and V(x, y, d) == 0          # the ninth mode is the gauge direction
    I, e, s, t = [[1, 0], [0, 1]], [[0, 1], [-1, 0]], [[0, 1], [1, 0]], [[1, 0], [0, -1]]
    G = [(e, e, e, e), (e, I, s, e), (e, I, t, e), (e, s, e, I), (e, t, e, I), (e, e, I, s), (e, e, I, t), (s, I, I, I), (t, I, I, I)]
    G = [kron(kron(a, b), kron(c, f)) for a, b, c, f in G]                  # nine real symmetric gamma matrices
    D = [[sum(c*g[i][j] for c, g in zip(d, G)) for j in range(16)] for i in range(16)]
    assert mul(D, D) == [[r2*(i == j) for j in range(16)] for i in range(16)] and sum(D[i][i] for i in range(16)) == 0
    bosons, values = sum(H[i][i] for i in range(9))//r2, len(D)             # complex off-diagonal modes, eigenvalues +-|x-y|
    assert 2*bosons == values != 2*9                 # zero-point energies cancel, with the gauge direction they would not


def ph17_1():
    """Products of circles in the two-torus are associative over all triangles, fail over the smallest ones,
    and see the holonomy."""
    from fractions import Fraction as F
    from collections import defaultdict
    # Lines of slopes 0, 1, 2, 4 through the origin of R^2/Z^2. Slopes s and s+d meet in d points, the k-th at x = k/d.
    # A triangle with corners x = a/d and x = b/e + n on the middle line has a third corner of index a+b+en modulo d+e and
    # area de(b/e + n - a/d)^2/(2(d+e)). Morphisms of degree zero are {index: {area: coefficient}}, kept up to area 6.
    def product(f, d, g, e, h=1, smallest=False):    # h is the holonomy of the middle circle, used for d = e = 1
        out = defaultdict(lambda: defaultdict(int))
        for a in f:
            for b in g:
                T = [(F(d*e, 2*(d+e))*(F(b, e)+n-F(a, d))**2, (a+b+e*n) % (d+e), n) for n in range(-9, 10)]
                for area, c, n in T:
                    if smallest and area > min(A for A, k, _ in T if k == c): continue
                    for p, u in f[a].items():
                        for q, v in g[b].items():
                            if area+p+q <= 6: out[c][area+p+q] += u*v*h**abs(n)
        return {c: {p: u for p, u in s.items() if u} for c, s in out.items()}
    o = {0: {F(0): 1}}                               # the intersection point at the origin
    full, low = product(o, 1, o, 1), product(o, 1, o, 1, smallest=True)
    assert full == {0: {F(0): 1, F(1): 2, F(4): 2}, 1: {F(1, 4): 2, F(9, 4): 2}}      # two points, two theta series
    assert product(full, 2, o, 2) == product(o, 1, product(o, 1, o, 2), 3)            # all triangles: associative
    assert product(low, 2, o, 2, smallest=True) != product(o, 1, product(o, 1, o, 2, smallest=True), 3, smallest=True)
    minus = product(o, 1, o, 1, h=-1)                # the same middle circle with holonomy -1
    assert minus[0] == full[0] and minus[1] == {p: -u for p, u in full[1].items()}    # so the support is not the whole brane


def ph40_1():
    """State sums under Pachner moves with and without the vertex factor, and L(3,1) with two values for its
    two orientations."""
    from fractions import Fraction as F
    from collections import Counter
    from itertools import combinations, product
    # State sum of G-graded vector spaces. All simple objects have dimension one, so it is |G|^(-vertices) times the sum over
    # edge labelings with g_ab g_bc = g_ac on every triangle, weighted by the associator on every tetrahedron.
    def cells(tets, k): return sorted({c for t in tets for c in combinations(t, k)})
    def flat(tets, p):                               # number of labelings for G = Z/p, from a rank modulo p
        E = {e: i for i, e in enumerate(cells(tets, 2))}; piv = {}
        for a, b, c in cells(tets, 3):
            r = [0]*len(E); r[E[a, b]] = r[E[b, c]] = 1 % p; r[E[a, c]] = -1 % p
            for i in range(len(E)):
                if r[i] and i in piv: r = [(x - r[i]*y) % p for x, y in zip(r, piv[i])]
                elif r[i]: q = pow(r[i], -1, p); piv[i] = [q*x % p for x in r]; break
        return p**(len(E) - len(piv))
    S = list(combinations(range(5), 4))              # the three-sphere as boundary of the four-simplex, then two Pachner moves
    S14 = [t for t in S if t != (0, 1, 2, 3)] + [t + (5,) for t in combinations(range(4), 3)]
    S23 = [t for t in S14 if t[:3] != (0, 1, 2)] + [(0, 1, 4, 5), (0, 2, 4, 5), (1, 2, 4, 5)]
    assert all(F(flat(X, p), p**len(cells(X, 1))) == F(1, p) for X in (S, S14, S23) for p in (1, 2, 3, 5))   # p = 1 is Vect
    assert all(set(Counter(f for t in X for f in combinations(t, 3)).values()) == {2} for X in (S, S14, S23))   # closed: two tetrahedra on each triangle
    assert [flat(X, 2) for X in (S, S14, S23)] == [16, 32, 32]                # wrong: the count without the vertex factor
    # Associator of Z/3 as exponent of z = exp(2 pi i/3). L(3,1) has three tetrahedra with labels -e, x+ke, e and two vertices.
    w = lambda a, b, c: a*((b+c)//3) % 3
    assert not any((w(b, c, d)-w((a+b) % 3, c, d)+w(a, (b+c) % 3, d)-w(a, b, (c+d) % 3)+w(a, b, c)) % 3 for a, b, c, d in product(range(3), repeat=4))
    lens = lambda sign: Counter(sign*sum(w(-e % 3, (x+k*e) % 3, e) for k in range(3)) % 3 for x in range(3) for e in range(3))
    assert lens(1) == {0: 3, 2: 6} != lens(-1) == {0: 3, 1: 6}                # wrong: orientation plays no role


def ph39_1():
    """Distance one on two points, the same norm from an operator that is not self-adjoint, infinite
    distance from the same eigenvalues."""
    from itertools import product
    # Functions a on n points act diagonally on C^n, D is a real matrix. The distance of two points is the largest difference
    # of values among functions with commutator norm at most one, and real functions suffice.
    mul = lambda A, B: [[sum(x*y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
    bracket = lambda D, a: [[d*(a[j]-a[i]) for j, d in enumerate(r)] for i, r in enumerate(D)]
    def norm2(M):                                    # square of the operator norm, exact when G = M^T M satisfies G^2 = cG
        G = mul([list(c) for c in zip(*M)], M); H = mul(G, G)
        c = next((h//g for r, s in zip(H, G) for h, g in zip(r, s) if g), 0)
        assert H == [[c*g for g in s] for s in G]; return c
    swap, jordan, split = [[0, 1], [1, 0]], [[0, 1], [0, 0]], [[1, 0], [0, -1]]
    R = range(-4, 5)
    for a in product(R, repeat=2):
        assert norm2(bracket(swap, a)) == (a[0]-a[1])**2                     # distance one, as in the row
        assert norm2(bracket(jordan, a)) == (a[0]-a[1])**2                   # the same norm without self-adjointness
        assert norm2(bracket(split, a)) == 0                                 # no bound, so infinite distance
    assert mul(jordan, jordan) == [[0, 0], [0, 0]] != jordan                 # only eigenvalue 0 although jordan is not 0
    char = lambda D: (D[0][0]+D[1][1], D[0][0]*D[1][1]-D[0][1]*D[1][0])
    assert char(swap) == char(split) == (0, -1)                              # wrong: the eigenvalues +-1 fix the distance
    # Wrong: points joined by an entry 1 always have distance one. With a third point joined to both the square drops to 2/3.
    D = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    for x, y, z in product(R, repeat=3): assert 2*norm2(bracket(D, (x, y, z))) == 3*(x-y)**2 + (x+y-2*z)**2
    assert norm2(bracket(D, (1, -1, 0))) == 6                                # 4/6 is attained at z = (x+y)/2


def ph20_1():
    """The factor exp(2f) from an isometry of AdS₅, and many Einstein metrics with one conformal boundary."""
    from fractions import Fraction as F
    # Inversion y -> y/Q, Q = z^2 + eta(x,x), is an isometry of AdS5 with metric (dz^2 + eta(dx,dx))/z^2 and pulls the defining
    # function z back to z/Q. On the boundary this multiplies the metric by exp(2f) with exp(f) = 1/Q.
    s, K = (1, -1, 1, 1, 1), range(5)
    def pulled(y):                                   # J^T s J and Q, where J is the derivative of the inversion at y
        Q = sum(a*b*b for a, b in zip(s, y)); J = [[F(i == j)/Q - 2*y[i]*s[j]*y[j]/Q**2 for j in K] for i in K]
        return [[sum(s[k]*J[k][i]*J[k][j] for k in K) for j in K] for i in K], Q
    flat = lambda c: [[c*s[i]*(i == j) for j in K] for i in K]
    y = (F(1, 2), F(1, 3), F(2), F(-1), F(3, 5)); g, Q = pulled(y)
    assert [[a*(Q/y[0])**2 for a in r] for r in g] == flat(1/y[0]**2)        # isometry in the bulk
    g, Q = pulled((F(0),) + y[1:]); assert g == flat(1/Q**2) != flat(1/Q)    # exp(2f) on the boundary, the factor exp(f) fails
    # Static metrics -f dt^2 + dr^2/f + r^2 dS3 with f = 1 + r^2 - m/r^2, as Laurent polynomials {power: coefficient} in r.
    def lin(*terms):                                 # sum of c * p * r^n
        out = {}
        for c, p, n in terms:
            for k, a in p.items(): out[k+n] = out.get(k+n, 0) + c*a
        return {k: a for k, a in out.items() if a}
    der, sq = lambda p: {k-1: k*a for k, a in p.items() if k}, lambda p: lin(*[(a, p, k) for k, a in p.items()])
    for m in (0, 1, 7):
        one, f = {0: 1}, {k: a for k, a in ((0, 1), (2, 1), (-2, -m)) if a}; d, dd = der(f), der(der(f))
        assert lin((F(-1, 2), dd, 0), (F(-3, 2), d, -1)) == lin((2, one, -2), (-2, f, -2), (-1, d, -1)) == {0: -4}    # Ric = -4g
        assert max(f) == 2 and f[2] == 1             # r^-2 g tends to -dt^2 + dS3 for every m
        assert lin((1, sq(dd), 0), (6, sq(d), -2), (12, sq(lin((1, one, 0), (-1, f, 0))), -4)) == lin((40, one, 0), (72*m*m, one, -8))


def ph21_1():
    """Finite Fourier transform: Plancherel, parity, sign of the momentum operator."""
    from itertools import product
    W=[(1,0),(0,-1),(-1,0),(0,1)]                       # powers of exp(-2 pi i/4) = -i as (real, imaginary)
    mul=lambda z,w: (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
    scale=lambda c,f: [(c*a,c*b) for a,b in f]
    norm=lambda f: sum(a*a+b*b for a,b in f)
    def F(f,s=1):                                       # twice the unitary transform on Z/4, kernel exp(-2 pi i s p x/4)
        rows=[[mul(W[s*p*x%4],f[x]) for x in range(4)] for p in range(4)]
        return [(sum(a for a,_ in r),sum(b for _,b in r)) for r in rows]
    for f in product([(0,0),(1,0),(0,1),(2,-1)],repeat=4):
        f=list(f); g=F(f)
        assert norm(g)==4*norm(f)                       # with the factor 1/2 the norm is preserved
        assert F(g)==scale(4,[f[-x%4] for x in range(4)])                   # twice forward is psi(-x)
        assert F(g,-1)==scale(4,f)                      # the inverse has the positive phase and the same factor 1/2
        moved=[f[(x+1)%4] for x in range(4)]            # exp(iP) with P = -i d/dx takes psi(x) to psi(x+1)
        assert F(moved)==[mul([(1,0),(0,1),(-1,0),(0,-1)][p],g[p]) for p in range(4)]              # and becomes the factor exp(2 pi i p/4)
    f=[(1,0),(2,0),(0,0),(0,1)]; g=F(f)
    assert F(g)!=scale(4,f)                             # the forward transform is not its own inverse
    assert norm(g)!=norm(f)                             # without the factor 1/2 the norm changes
    assert F(f[1:]+f[:1])!=[mul(W[p],g[p]) for p in range(4)]               # the opposite sign of p fails
    a,b=[(1,0),(0,1),(0,0),(1,0)],[(1,0),(1,0),(0,0),(0,-1)]                # not proportional
    assert [norm([z]) for z in a+F(a)]==[norm([z]) for z in b+F(b)] and a[0]==b[0] and a!=b     # equal densities in x and in p


def ph22_1():
    """A discontinuous homomorphism pulls a character out of the dual group, and the finite double dual."""
    from fractions import Fraction as Q
    from itertools import product
    # f(a + b sqrt2) = a is additive on Q + Q sqrt2 and extends to an additive map from R to R.
    # Pull the character exp(i pi t) back along f and along the continuous map t -> 3t, near t = p - q sqrt2.
    p=q=1
    for _ in range(60):
        assert abs(p*p-2*q*q)==1                        # so |t| = 1/(p + q sqrt2) < 1/q
        along_f=(-1)**(p%2)                             # exp(i pi f(t)) = (-1)^p
        assert along_f==-1                              # stays at -1 while t tends to 0, this pullback is not continuous
        p,q=p+2*q,p+q
    assert Q(3,q)<Q(1,10**20)                           # exp(i pi 3t) has phase below 3 pi/q, this pullback tends to 1
    # Double dual of G = Z/4 x Z/2. A character has values in Q/Z and is fixed by the images of two generators.
    def characters(orders,values):
        return [t for t in product(values,repeat=len(orders)) if all((n*x).denominator==1 for n,x in zip(orders,t))]
    circle,signs=[Q(k,4) for k in range(4)],[Q(0),Q(1,2)]
    G=list(product(range(4),range(2))); value=lambda g,c: sum(x*t for x,t in zip(g,c))%1
    dual=characters((4,2),circle); d1,d2=(Q(1,4),Q(0)),(Q(0),Q(1,2))        # d1 of order 4 and d2 of order 2 generate the dual
    assert set(dual)=={tuple((a*x+b*y)%1 for x,y in zip(d1,d2)) for a,b in G}
    assert {(value(g,d1),value(g,d2)) for g in G}==set(characters((4,2),circle))       # evaluation is onto the double dual
    assert len({tuple(value(g,c) for c in dual) for g in G})==8             # and it separates the points of G
    assert len({tuple(value(g,c) for c in characters((4,2),signs)) for g in G})==4     # characters into {1,-1} do not


def ph24_1():
    """Poincaré duality on a triangulated torus, its failure on the Klein bottle and the twisted repair."""
    def surface(flip,n=5):                              # n x n squares cut by diagonals, glued to a torus or with a flip to a Klein bottle
        v=lambda i,j: (0,-j%n) if flip and i==n else (i%n,j%n)
        return [tuple(sorted((v(i,j),v(*m),v(i+1,j+1)))) for i in range(n) for j in range(n) for m in ((i+1,j),(i,j+1))]
    def kernel(M,cols,p):                               # basis of the solutions of M x = 0 over F_p
        M=[r[:] for r in M]; piv=[]
        for c in range(cols):
            r=next((i for i in range(len(piv),len(M)) if M[i][c]%p),None)
            if r is None: continue
            k=len(piv); M[k],M[r]=M[r],M[k]; q=pow(M[k][c],-1,p); M[k]=[x*q%p for x in M[k]]; piv.append(c)
            M=[M[k] if i==k else [(x-r[c]*y)%p for x,y in zip(r,M[k])] for i,r in enumerate(M)]
        return [[1 if c==f else -M[piv.index(c)][f]%p if c in piv else 0 for c in range(cols)] for f in range(cols) if f not in piv]
    def duality(flip,p,twist=False):                    # Betti numbers and the rank of the cup product pairing on H^1
        T=surface(flip); E=sorted({e for a,b,c in T for e in ((a,b),(a,c),(b,c))}); V=sorted({x for e in E for x in e})
        s=lambda a,b: -1 if twist and {a[0],b[0]}=={0,4} else 1             # transport changes sign across the seam
        d1=[[(s(*e) if x==e[1] else 0)-(x==e[0]) for x in V] for e in E]    # cochain maps, coefficients at the first vertex
        d2=[[s(a,b)*(e==(b,c))-(e==(a,c))+(e==(a,b)) for e in E] for a,b,c in T]
        Z=kernel(d2,75,p); top=kernel([list(r) for r in zip(*d2)],50,p); b0=len(kernel(d1,25,p)); betti=(b0,len(Z)-25+b0,len(top))
        if twist or not top: return betti,0
        B=[[sum(m*x[E.index((a,b))]*y[E.index((b,c))] for m,(a,b,c) in zip(top[0],T))%p for y in Z] for x in Z]
        return betti,len(Z)-len(kernel(B,len(Z),p))     # evaluated on the fundamental class top[0]
    assert duality(False,3)==((1,2,1),2) and duality(True,2)==((1,2,1),2)   # torus over F_3, Klein bottle over F_2: perfect on H^1
    assert duality(True,3)==((1,1,0),0)                 # Klein bottle over F_3: no fundamental class, b_0 and b_2 differ
    assert duality(True,3,True)[0]==(0,1,1)             # coefficients twisted by the orientation repair the symmetry


def ph25_1():
    """Serre duality on plane curves, where the twist can be dropped only for the cubic."""
    from itertools import product
    def rank(M,p=101):
        M=[r[:] for r in M]; k=0
        for c in range(len(M[0]) if M else 0):
            r=next((i for i in range(k,len(M)) if M[i][c]%p),None)
            if r is None: continue
            M[k],M[r]=M[r],M[k]; q=pow(M[k][c],-1,p)
            for i in range(k+1,len(M)): t=M[i][c]*q; M[i]=[(x-t*y)%p for x,y in zip(M[i],M[k])]
            k+=1
        return k
    def S(d): return [a for a in product(range(d+1),repeat=3) if sum(a)==d]                         # H^0(P^2,O(d))
    def N(d): return [tuple(-1-x for x in a) for a in S(-3-d)]                                      # H^2(P^2,O(d))
    def times_f(src,dst,e):                             # multiplication by f = x^e + y^e + z^e in monomial bases
        at={m:i for i,m in enumerate(dst)}; M=[[0]*len(dst) for _ in src]
        for row,m in zip(M,src):
            for v in range(3):
                j=at.get(tuple(x+e*(i==v) for i,x in enumerate(m)))
                if j is not None: row[j]=1
        return M
    h0=lambda e,m: len(S(m))-rank(times_f(S(m-e),S(m),e))                   # sections of O(m) on the smooth curve f = 0
    h1=lambda e,m: len(N(m-e))-rank(times_f(N(m-e),N(m),e))                 # H^1 is the kernel of f on H^2 of the plane
    assert (h0(1,0),h1(1,-2),h1(1,0))==(1,1,0)          # the line, H^0(O) pairs with H^1(O(-2)) and H^1(O) = 0
    for e in range(1,6):
        assert all(h1(e,e-3-m)==h0(e,m) for m in range(-3,7))               # duality with the canonical bundle O(e-3)
        assert all(h1(e,-m)==h0(e,m) for m in range(-3,7))==(e==3)          # without the twist it holds for the cubic alone


def ph27_1():
    """Tensor automorphisms of graded spaces, and fiber functors of Rep(S₃) with different groups."""
    from itertools import product, permutations
    # Tensor automorphisms of the forgetful functor on Z-graded spaces over F_5, degrees -2..2: one unit c_n for each degree.
    D=range(-2,3); fam=[dict(zip(D,c)) for c in product(range(1,5),repeat=5)]
    tensor=[c for c in fam if all(c[m+n]==c[m]*c[n]%5 for m in D for n in D if m+n in D)]
    assert sorted(c[1] for c in tensor)==[1,2,3,4]      # one for each point u = c_1 of G_m over F_5
    assert all(c[n]==pow(c[1],n%4,5) for c in tensor for n in D)            # and c_n = u^n
    assert len(fam)==4**5                               # naturality alone allows an independent unit in every degree
    # Fiber functors of Rep(S_3) over F_3 match cubic etale algebras A = F_3[x]/(x^3 - h). The group is Aut(A).
    def mul(a,b,h):
        c=[0]*5
        for i,j in product(range(3),repeat=2): c[i+j]+=a[i]*b[j]
        for d in (4,3):
            for i in range(3): c[d-3+i]+=c[d]*h[i]
        return tuple(x%3 for x in c[:3])
    def automorphisms(h):                               # images y of x with y^3 = h(y) and 1, y, y^2 a basis
        n=0
        for y in product(range(3),repeat=3):
            y2=mul(y,y,h); y3=mul(y2,y,h)
            n+=y3==tuple((h[0]*(i==0)+h[1]*y[i])%3 for i in range(3)) and (y[1]*y2[2]-y[2]*y2[1])%3!=0
        return n
    centralizer=lambda s: sum(all(g[s[i]]==s[g[i]] for i in range(3)) for g in permutations(range(3)))
    H=((0,1,0),(1,1,0),(0,2,0)); found=[automorphisms(h) for h in H]        # A = F_3^3, F_27 and F_3 x F_9
    assert [sum((x**3-h[1]*x-h[0])%3==0 for x in range(3)) for h in H]==[3,0,1]          # points over F_3, the fixed points of s
    assert found==[centralizer(s) for s in ((0,1,2),(1,2,0),(1,0,2))]==[6,3,2]         # Frobenius acts on S_3 through s
    assert len(set(found))==3                           # so the category does not fix the group without its fiber functor


def ph29_1():
    """Quadratic duals of Sym(V) and of a quadratic algebra that is not Koszul."""
    def kernel(M,cols,p=101):                           # solutions of M x = 0 over F_p
        M=[r[:] for r in M]; piv=[]
        for c in range(cols):
            r=next((i for i in range(len(piv),len(M)) if M[i][c]%p),None)
            if r is None: continue
            k=len(piv); M[k],M[r]=M[r],M[k]; q=pow(M[k][c],-1,p); M[k]=[x*q%p for x in M[k]]; piv.append(c)
            M=[r if i==k or not r[c] else [(x-r[c]*y)%p for x,y in zip(r,M[k])] for i,r in enumerate(M)]
        return [[1 if c==f else -M[piv.index(c)][f]%p if c in piv else 0 for c in range(cols)] for f in range(cols) if f not in piv]
    def dims(R,n):                                      # degrees 0..4 of T(V)/(R), R given by vectors in the n^2 words x_i x_j
        out=[1,n]
        for d in (2,3,4):                               # one row for each relation placed inside a word of length d
            rows=[[r[w//n**k%n**2] if w%n**k==b and w//n**(k+2)==a else 0 for w in range(n**d)]
                  for r in R for k in range(d-1) for a in range(n**(d-2-k)) for b in range(n**k)]
            out.append(len(kernel(rows,n**d)))
        return out
    euler=lambda A,B: [sum((-1)**i*B[i]*A[d-i] for i in range(d+1)) for d in range(1,5)]    # coefficients of A(t) B(-t)
    sym=[[(w==3*i+j)-(w==3*j+i) for w in range(9)] for i in range(3) for j in range(i)]     # x_i x_j - x_j x_i
    ext=[[int(w in (3*i+j,3*j+i)) for w in range(9)] for i in range(3) for j in range(i+1)]                 # y_i y_j + y_j y_i and y_i y_i
    dual=kernel(sym,9)                                  # relations of the quadratic dual, the annihilator
    assert kernel(dual,9)==kernel(ext,9) and dims(sym,3)==[1,3,6,10,15] and dims(dual,3)==[1,3,3,1,0]       # it is exterior
    assert kernel(kernel(dual,9),9)==dual               # the double dual has the relations of Sym(V) again
    assert euler(dims(sym,3),dims(dual,3))==[0,0,0,0]   # exactness of the Koszul resolution, counted degree by degree
    assert dims(kernel([],1),1)==[1,1,0,0,0]            # one variable: one generator of Ext^1 and Ext^2 = 0
    B=[[0,0,1,0],[1,0,0,-1]]                            # yx and xx - yy
    assert euler(dims(B,2),dims(kernel(B,4),2))==[0,0,0,4]                  # quadratic without being Koszul


def ph30_1():
    """Hodge numbers of Fermat Calabi–Yau varieties and their quotient mirrors reflect, and the ranks of a
    curve or a K3 surface cannot show it."""
    from itertools import product
    from collections import Counter
    # Fermat hypersurface of degree d in P^(d-1), a Calabi-Yau of dimension d-2, divided by a group H of diagonal symmetries.
    # A class is a sector h in H with exponents m_i in 1..d-1 on the coordinates that h fixes, invariant under H.
    def hodge(d, H, gens):
        D = Counter()
        for h in H:
            fixed = [i for i in range(d) if h[i] == 0]
            for m in product(range(1, d), repeat=len(fixed)):
                if any(sum(a*g[i] for a, i in zip(m, fixed)) % d for g in gens): continue
                D[(sum(m) + sum(h))//d - 1, (sum(d - a for a in m) + sum(h))//d - 1] += 1
        return D
    def pair(d):
        scalars = [(k,)*d for k in range(d)]                                 # trivial on projective space, gives the hypersurface
        volume = [h for h in product(range(d), repeat=d) if sum(h) % d == 0]  # keeps the holomorphic volume form, gives the mirror
        steps = [tuple((i == j) - (i == j + 1) for i in range(d)) for j in range(d - 1)]
        return hodge(d, scalars, scalars[1:2]), hodge(d, volume, steps)
    reflect = lambda D, n: Counter({(n - p, q): v for (p, q), v in D.items()})
    euler = lambda D: sum((-1)**(p + q)*v for (p, q), v in D.items())
    X = {d: pair(d) for d in (3, 4, 5)}
    for d, (A, B) in X.items(): assert B == reflect(A, d - 2) and euler(B) == (-1)**d*euler(A)
    assert set(X[3][0].values()) == {1} and X[4][0][1, 1] == 20 and (X[5][0][1, 1], X[5][0][2, 1]) == (1, 101)
    assert X[3][0] == X[3][1] and X[4][0] == X[4][1]        # symmetric diamonds: ranks of a curve or a K3 cannot show the exchange
    assert X[5][0] != X[5][1] and euler(X[5][0]) == -200    # wrong for the quintic: a mirror with the same Hodge numbers


def ph30_2():
    """Products of theta sections equal triangle counts on the mirror torus, and a map that keeps all ranks
    can break them."""
    from fractions import Fraction as F
    from collections import Counter
    # Curve side: theta = sum q^(a^2/2) u^a is the section of a degree-one line bundle L, and theta times theta is a section of L^2.
    # Mirror side: circles y = 0, y = x, y = 2x mod Z^2. The lifted triangle (0,0), (k,k), (k/2,0) ends at the crossing x = k/2 mod 1.
    span, cut = range(-12, 13), 16
    low = lambda C: {key: v for key, v in C.items() if key[0] < cut}
    square = low(Counter((F(a*a + b*b, 2), a + b) for a in span for b in span))
    def area(k):
        P = [(F(0), F(0)), (F(k), F(k)), (F(k, 2), F(0))]
        return abs(sum(P[i][0]*P[(i+1) % 3][1] - P[(i+1) % 3][0]*P[i][1] for i in range(3)))/2
    crossings = {F(k, 2) % 1 for k in span}
    assert len(crossings) == 2                                       # as many Floer generators as sections of L^2
    basis = {x: Counter({(F(m*m, 4), m): 1 for m in span if F(m, 2) % 1 == x}) for x in crossings}
    def compose(end, weight=area):                                   # sum over triangles of q^area times the section at the end point
        total = Counter()
        for k in span:
            for (e, m), v in basis[end(k)].items(): total[weight(k) + e, m] += v
        return low(total)
    assert compose(lambda k: F(k, 2) % 1) == square
    assert compose(lambda k: F(k + 1, 2) % 1) != square              # exchanging the two crossings keeps all ranks and breaks composition
    assert compose(lambda k: F(k, 2) % 1, lambda k: 2*area(k)) != square     # so does a wrong symplectic area


def ph31_1():
    """Circle spectrum under radius inversion, and the square of a lift at the self-dual radius."""
    from fractions import Fraction as F
    from collections import Counter
    B = range(-9, 10)
    def p(n, w, R, a): return F(n)/R + w*R/a, F(n)/R - w*R/a          # p_L and p_R, with a for alpha'
    def spectrum(R, a, W=B): return Counter(tuple(a*x*x/4 for x in p(n, w, R, a)) for n in B for w in W)
    for a in (F(1), F(2), F(1, 3)):
        for R in (F(1), F(3, 2), F(5, 7)):
            assert all(p(w, n, a/R, a) == (x, -y) for n in B for w in B for x, y in [p(n, w, R, a)])
            assert spectrum(a/R, a) == spectrum(R, a)
            assert (spectrum(a/R, a, [0]) == spectrum(R, a, [0])) == (R*R == a)      # without winding only the fixed radius survives
    assert spectrum(F(2, 3), F(2)) != spectrum(F(3, 2), F(2))         # R -> 1/R is wrong for alpha' = 2
    # Operators multiply by e(n,w)e(m,v) = (-1)^(n v) e(n+m,w+v). A lift sends e(n,w) to i^k(n,w) e(w,n).
    Q = [(n, w) for n in range(-3, 4) for w in range(-3, 4)]
    def multiplicative(k): return all((k(n+m, w+v) + 2*n*v - k(n, w) - k(m, v) - 2*w*m) % 4 == 0 for n, w in Q for m, v in Q)
    def square(k): return {(n, w): (k(n, w) + k(w, n)) % 4 for n, w in Q}
    fixing = lambda n, w: 2*n*w + n + w                               # trivial on the left-moving operators e(j,j) at R^2 = alpha'
    assert multiplicative(fixing) and all(fixing(j, j) % 4 == 0 for j in B)
    assert square(fixing) == {(n, w): 2*(n + w) % 4 for n, w in Q}    # the square is (-1)^(n+w), so this lift has order four
    other = lambda n, w: 2*n*w
    assert multiplicative(other) and set(square(other).values()) == {0} and other(1, 1) % 4 == 2    # an involution that moves e(1,1)
    assert not multiplicative(lambda n, w: 0)                         # the bare exchange of labels does not respect products


def ph32_1():
    """S preserves BPS masses and dualizes the group only at zero discrete theta angle."""
    from fractions import Fraction as F
    # tau = (x, y) stands for x + iy = theta/2pi + 4 pi i/g^2. Charges (e, m) count units of fundamental weight and coweight.
    def inverse(t, c=1): d = t[0]**2 + t[1]**2; return (-c*t[0]/d, c*t[1]/d)          # tau -> -c/tau
    def mass(e, m, t): return ((e + m*t[0])**2 + (m*t[1])**2)/t[1]                    # |e + m tau|^2 / Im tau, the sign of m is a free choice
    S = lambda e, m: (-m, e)
    Q = [(e, m) for e in range(-4, 5) for m in range(-4, 5)]
    taus = [(F(1, 3), F(2)), (F(-1, 2), F(5, 4)), (F(0), F(3)), (F(7, 5), F(1, 9))]
    for t in taus:
        assert inverse(inverse(t)) == t and all(mass(*S(e, m), inverse(t)) == mass(e, m, t) for e, m in Q)
        assert all(mass(m, e, inverse(t)) == mass(e, m, t) for e, m in Q) == (t[0] == 0)    # swap without sign: only at theta = 0
    assert all(S(*S(e, m)) == (-e, -m) for e, m in Q) and inverse((F(0), F(1))) == (0, 1)
    double = lambda t: (2*t[0], 2*t[1])                               # the normalization theta/pi + 8 pi i/g^2 needs -4/tau
    assert all(inverse(double(t), 4) == double(inverse(t)) != inverse(double(t)) for t in taus)
    # Global forms of su(N): maximal sets of mutually local classes (e, m) mod N, spanned by (k, 0) and (p, N/k).
    def forms(N): return [(p, {((i*k + j*p) % N, j*N//k % N) for i in range(N) for j in range(N)}) for k in range(1, N + 1) if N % k == 0 for p in range(k)]
    def dualized(L, N):                                               # does S lead to the Langlands dual group?
        electric = {e for e, m in L if m == 0}                        # the group is fixed by the classes of its Wilson lines
        after = {e for e, m in {(-m % N, e) for e, m in L} if m == 0}
        return after == {m for m in range(N) if all(e*m % N == 0 for e in electric)}
    for N in range(2, 10):
        assert all(len(L) == N and all((e*n - f*m) % N == 0 for e, m in L for f, n in L) for p, L in forms(N))
        assert all(dualized(L, N) == (p == 0) for p, L in forms(N))   # exactly when the discrete theta angle p vanishes
    assert not all(dualized(L, 2) for p, L in forms(2))               # wrong: S always dualizes the group. SO(3) with p = 1 stays SO(3)


def ph33_1():
    """Central charge (N² − 1)/4 against the supergravity value N²/4, with separate loop and string
    parameters."""
    from fractions import Fraction as F
    # Trace anomaly (a, c) of the free fields: real scalar, Weyl fermion, vector.
    field = {'s': (F(1, 360), F(1, 120)), 'f': (F(11, 720), F(1, 40)), 'v': (F(31, 180), F(1, 10))}
    def anomaly(**n): return tuple(sum(k*field[x][i] for x, k in n.items()) for i in (0, 1))
    assert anomaly(s=6, f=4, v=1) == (F(1, 4), F(1, 4))               # one N = 4 multiplet per generator of the gauge algebra
    assert anomaly(s=2, f=2, v=1) == (F(5, 24), F(1, 6))              # an N = 2 vector multiplet has a different from c
    gauge = lambda N: (N*N - 1)*anomaly(s=6, f=4, v=1)[0]
    # Bulk side: monomials (number, exponents of pi, g_s, N, alpha', L). Then L^4 = 4 pi g_s N alpha'^2 removes L.
    def mul(p, q): return (p[0]*q[0], tuple(x + y for x, y in zip(p[1], q[1])))
    def power(p, k): return (F(p[0])**k, tuple(k*x for x in p[1]))
    def onshell(p):
        q = mul((p[0], p[1][:4] + (0,)), power((F(4), (1, 1, 1, 2, 0)), p[1][4]//4))
        assert p[1][4] % 4 == 0; return q
    G10 = (F(8), (6, 2, 0, 4, 0))                                     # 16 pi G10 = (2 pi)^7 g_s^2 alpha'^4
    G5 = mul(G10, power((F(1), (3, 0, 0, 0, 5)), -1))                 # divided by the volume pi^3 L^5 of the five-sphere
    bulk = onshell(mul((F(1, 8), (1, 0, 0, 0, 3)), power(G5, -1)))    # pi L^3 / (8 G5)
    assert bulk == (F(1, 4), (0, 0, 2, 0, 0))                         # N^2/4, free of pi, g_s and alpha'
    assert all(gauge(N) == F(N*N, 4) - F(1, 4) for N in range(1, 60)) # classical supergravity misses exactly the 1
    assert all(gauge(N) != F(N*N, 4) for N in range(1, 60))           # wrong: the leading value taken as exact at finite N
    assert onshell(mul(G5, (F(1), (0, 0, 0, 0, -3)))) == (F(1, 2), (1, 0, -2, 0, 0))        # loops: G5/L^3 = pi/(2 N^2)
    assert onshell((F(1), (0, 0, 0, 2, -4))) == (F(1, 4), (-1, -1, -1, 0, 0))               # strings: (alpha'/L^2)^2 = 1/(4 pi g_s N)


def ph34_1():
    """Root datum duality is an involution, and the Lie algebra does not determine the dual group."""
    from itertools import combinations, permutations
    from math import gcd
    # A based root datum: simple roots in a basis of X and simple coroots in the dual basis of Y, as rows.
    def det(M): return M[0][0] if len(M) == 1 else sum((-1)**j*M[0][j]*det([r[:j] + r[j+1:] for r in M[1:]]) for j in range(len(M)))
    def cartan(D): return [[sum(x*y for x, y in zip(a, b)) for b in D[1]] for a in D[0]]
    def torsion(A):                                                   # order of the torsion of Z^n modulo the rows
        return gcd(*[det([[r[j] for j in J] for r in A]) for J in combinations(range(len(A[0])), len(A))])
    def dual(D): return (D[1], D[0])
    def loops_center(D): return torsion(D[1]), torsion(D[0])          # torsion of pi_1 = Y/coroots, components of the center from X/roots
    SL2, PGL2, GL2 = ([[2]], [[1]]), ([[1]], [[2]]), ([[1, -1]], [[1, -1]])
    SL2xGm = ([[2, 0]], [[1, 0]])
    def typeC(n): step = [[(j == i) - (j == i + 1) for j in range(n)] for i in range(n - 1)]; last = [0]*(n - 1); return (step + [last + [2]], step + [last + [1]])
    def same_algebra(D, E):                                           # equal rank and Cartan matrices up to renumbering
        A, B, r = cartan(D), cartan(E), range(len(D[0]))
        return len(D[0][0]) == len(E[0][0]) and any(all(A[i][j] == B[s[i]][s[j]] for i in r for j in r) for s in permutations(r))
    for D in (SL2, PGL2, GL2, SL2xGm, typeC(2), typeC(3)):
        assert dual(dual(D)) == D and cartan(dual(D)) == [list(c) for c in zip(*cartan(D))]
        assert loops_center(dual(D)) == loops_center(D)[::-1]
    assert dual(SL2) == PGL2 and dual(GL2) == GL2 and loops_center(typeC(2)) == (1, 2)      # Sp_4 is simply connected with center of order 2
    assert same_algebra(typeC(2), dual(typeC(2))) and loops_center(dual(typeC(2))) == (2, 1)     # wrong: B2 = C2, so Sp_4 is its own dual
    assert same_algebra(GL2, SL2xGm) and loops_center(dual(GL2)) != loops_center(dual(SL2xGm))   # wrong: the Lie algebra fixes the dual group
    assert not same_algebra(typeC(3), dual(typeC(3)))                 # Sp_6 and its dual SO_7 have different Lie algebras


def sx01_1():
    """Membership is not transitive, inclusion is, and neither relation gives the other on the 16 sets of
    rank at most three."""
    from itertools import combinations
    F=frozenset; V=[F()]
    for _ in range(3): V=[F(c) for r in range(len(V)+1) for c in combinations(V,r)]      # all subsets, three times: 2, 4, 16 sets
    T=[(x,y,z) for x in V for y in V for z in V]
    e=F(); a=F([e]); b=F([a])
    assert e in a and a in b and e not in b                          # the Check: membership is not transitive
    assert all(x<=z for x,y,z in T if x<=y and y<=z)                 # inclusion is transitive
    assert all(x==y for x in V for y in V if x<=y and y<=x)          # and antisymmetric
    assert all(x in z for x,y,z in T if x in y and y<=z)             # an element passes along an inclusion
    assert any(x<=y and y in z and x not in z for x,y,z in T)        # a subset does not pass along a membership
    assert {(x in y,x<=y) for x in V for y in V}=={(p,q) for p in (True,False) for q in (True,False)}    # neither relation gives the other
    assert all((x in A)==(F([x])<=A) for x in V for A in V)          # x in A means {x} is a subset of A
    assert any((x in A)!=(x<=A) for x in V for A in V)               # leaving out the braces changes the statement
    swap=lambda x: {e:a,a:e}.get(x,x)                                # a bijection of V moves elements and subsets together
    image=lambda A: F(map(swap,A))
    assert all((x in A)==(swap(x) in image(A)) for x in V for A in V) and all((A<=B)==(image(A)<=image(B)) for A in V for B in V)
    assert any((x in A)!=(x in image(A)) for x in V for A in V)      # moving the set alone loses the element


def sx04_1():
    """Top → Set on a pair is faithful and merges spaces, and four small functors separate faithful, full,
    injective on classes and conservative."""
    from itertools import product
    def cat(ob,hom,comp,one):                                        # finite category with composition g after f
        return ob,hom,lambda a,b,f: any(comp(g,f)==one(a) and comp(f,g)==one(b) for g in hom(b,a))
    def props(C,D,F0,F1):
        (ob,hom,iso),(_,H,I)=C,D; P=list(product(ob,ob)); im=lambda a,b:{F1(f) for f in hom(a,b)}
        return (all(len(im(a,b))==len(hom(a,b)) for a,b in P),                                             # faithful
                all(im(a,b)==set(H(F0(a),F0(b))) for a,b in P),                                            # full
                all(any(iso(a,b,f) for f in hom(a,b)) for a,b in P if any(I(F0(a),F0(b),g) for g in H(F0(a),F0(b)))),   # merges no classes
                all(iso(a,b,f) for a,b in P for f in hom(a,b) if I(F0(a),F0(b),F1(f))))                    # reflects isomorphisms
    maps=list(product((0,1),repeat=2)); after=lambda g,f:(g[f[0]],g[f[1]]); same=lambda x:x; zero=lambda x:0
    cont=lambda S,T:[f for f in maps if f[0]==f[1] or all(T[f[x]]<=S[x] for x in (0,1))]                   # S[x] = 1 if {x} is open
    assert (0,1) not in cont((0,0),(1,1)) and (0,1) in cont((1,1),(0,0))                                   # the Check: indiscrete to discrete fails, the reverse is continuous
    assert all(sum(after(g,f)==(0,1)==after(f,g) for g in maps)==(f[0]!=f[1]) for f in maps)              # SX06: exactly the bijections have a two-sided inverse, and it is unique
    assert all((0,0)[s]==0 and (s,s)!=(0,1) for s in (0,1))                                                # the map from a pair to a point has two sections, neither is an inverse
    top=lambda ob:cat(ob,cont,after,lambda a:(0,1)); sets=cat([0],lambda a,b:maps,after,lambda a:(0,1))
    lines=cat((1,2),lambda a,b:[c for c in range(3) if (c*a-b*c)%3==0],lambda g,f:g*f%3,lambda a:1)        # unit and sign line of C2 over F3
    space=cat([0],lambda a,b:range(3),lambda g,f:g*f%3,lambda a:1)
    C2=cat([0],lambda a,b:(0,1),lambda g,f:(g+f)%2,zero); point=cat([0],lambda a,b:(0,),lambda g,f:0,zero)
    walk=lambda ok:cat((0,1),lambda a,b:[(a,b)] if ok(a,b) else [],lambda g,f:(f[0],g[1]),lambda a:(a,a))
    assert props(top(maps),sets,zero,same)==(True,False,False,False)                                       # Top -> Set on the four topologies of a pair
    assert props(top([(1,1)]),sets,zero,same)==(True,)*4                                                   # full on discrete spaces
    assert props(lines,space,zero,same)==(True,False,False,True)                                           # faithful and still merges two lines
    assert props(C2,point,zero,zero)==(False,True,True,True)                                               # merges no objects and is not faithful
    assert props(walk(lambda a,b:a<=b),walk(lambda a,b:True),same,same)==(True,False,False,False)          # faithful and not conservative


def sx07_1():
    """Anti-equivalence, equivalence and duality differ on finite posets, and V ≅ V* is not natural in
    dimension three over 𝔽₂."""
    from itertools import product
    def bij(n,R,S,rev):                                              # bijections that carry the order R to S, reversed if rev
        T={(b,a) for a,b in S} if rev else S; L=[()]
        for k in range(n): L=[f+(v,) for f in L for v in range(n) if v not in f and all(((i,k) in R)==((f[i],v) in T) and ((k,i) in R)==((v,f[i]) in T) for i in range(k))]
        return L
    up,down={(0,1),(0,2)},{(1,0),(2,0)}                              # posets as categories: a point below two others, and the opposite
    assert len(bij(3,up,down,True))==2 and not bij(3,up,down,False)  # anti-equivalent and not equivalent (SX05)
    s=(1,2,3,0,5,6,7,4,9,8); R={(0,4),(0,5),(4,8)}
    for _ in range(9): R|={(s[b],s[a]) for a,b in R}|{(a,d) for a,b in R for c,d in R if b==c}
    D=bij(10,R,R,True); E=bij(10,R,R,False)
    assert not any((b,a) in R for a,b in R) and set(D)=={s,tuple(map(s.index,range(10)))}
    assert all(tuple(f[x] for x in g) in E for f in D for g in D)    # two anti-equivalences compose to an equivalence
    assert not any(all(f[f[x]]==x for x in range(10)) for f in D)    # none is its own inverse: no duality of this category with itself
    act=lambda g,v: tuple(sum(a*b for a,b in zip(r,v))%2 for r in g)
    dot=lambda f,v: sum(a*b for a,b in zip(f,v))%2
    fixed=[]
    for n in (1,2,3):                                                # nondegenerate forms on F2^n kept by every change of basis
        V=list(product((0,1),repeat=n)); G=[g for g in product(V,repeat=n) if len({act(g,v) for v in V})==2**n]
        fixed.append(sum(all(dot(act(B,act(g,v)),act(g,w))==dot(act(B,v),w) for g in G for v in V for w in V) for B in G))
        t=lambda g: tuple(zip(*g)); after=lambda g,h: t([act(g,c) for c in zip(*h)]); H=G[:40]
        assert all(t(after(g,h))==after(t(h),t(g)) for g in H for h in H)                                  # transposes reverse composition
        assert n==1 or any(t(after(g,h))!=after(t(g),t(h)) for g in H for h in H)
    assert fixed==[1,1,0]                                            # V = V* naturally in dimensions 1 and 2 over F2, not in dimension 3 (SX07)


def sx09_1():
    """The pushout size |B| + |C| − |A| holds if one map is injective and can fail otherwise, and a product
    is fixed up to one isomorphism over its projections."""
    from fractions import Fraction as Q
    from itertools import product, permutations
    def push(f,g,b,c):                                               # B + C modulo the relation generated by f(a) ~ g(a)
        p=list(range(b+c))
        for x,y in zip(f,g): p=[p[x] if q==p[b+y] else q for q in p]
        return p
    seen=set()
    for a,b,c in product(range(4),range(3),range(3)):
        for f,g in product(product(range(b),repeat=a),product(range(c),repeat=a)):
            n=len(set(push(f,g,b,c)))
            for t in range(3):                                       # maps out are the pairs of maps that agree on A
                assert t**n==sum(all(u[x]==v[y] for x,y in zip(f,g)) for u in product(range(t),repeat=b) for v in product(range(t),repeat=c))
            seen.add((a in (len(set(f)),len(set(g))),n==b+c-a))
    assert seen=={(True,True),(False,True),(False,False)}            # |B|+|C|-|A| holds if one map is injective, otherwise it can fail
    assert len(set(push((0,),(0,),2,2)))==3 and len(set(push((0,0),(0,0),1,1)))==1!=1+1-2
    two=list(product((0,1),repeat=4)); cones=list(product(two,two))  # pairs of maps from four points to a pair (SX08)
    def universal(p,q): return all(sorted(tuple((p[h],q[h]) for h in H) for H in product(range(4),repeat=s))==sorted(product(product((0,1),repeat=2),repeat=s)) for s in (0,1,2))
    good=[c for c in cones if universal(*c)]
    assert len(good)==24<len(cones)==256                             # four points are not enough, the projections matter
    over=lambda c,d:[h for h in permutations(range(4)) if all(c[i][x]==d[i][h[x]] for i in (0,1) for x in range(4))]
    assert {len(over(c,d)) for c in good for d in good}=={1}         # one isomorphism over the projections, among 24 bijections
    assert len(over(((0,)*4,)*2,((0,)*4,)*2))==24                    # a cone that is no product has many
    P=list(product((Q(0),Q(1,2),Q(1),Q(2)),repeat=2))                # moduli of points of C x C
    star=lambda N: all(N((a*a,b*b))==N((a,b))**2 for a,b in P)       # the C*-identity
    assert star(max) and not star(sum)                               # the maximum norm has it, the sum norm does not


def sx10_1():
    """A compact space has one Hausdorff compactification, the line misses one point of the circle, and two-
    point compactifications can be inequivalent."""
    from fractions import Fraction as Q
    from itertools import combinations
    def spaces(n):                                                   # all topologies on n points, opens as bit masks
        full=2**n-1
        for r in range(full): yield from (T for T in (set(c)|{0,full} for c in combinations(range(1,full),r)) if all(u&v in T and u|v in T for u in T for v in T))
    dense=lambda T,n:[A for A in range(1,2**n-1) if all(u&A for u in T if u)]
    hausdorff=lambda T,n: all(any(u>>x&1 and v>>y&1 and not u&v for u in T for v in T) for x in range(n) for y in range(x))
    L=[(hausdorff(T,n),dense(T,n)) for n in (1,2,3) for T in spaces(n)]
    assert len(L)==34 and not any(d for h,d in L if h)               # finite spaces: a Hausdorff compactification adds nothing to a compact X
    assert any(d for h,d in L if not h)                              # without Hausdorff it can: one point is dense in the Sierpinski space
    circle={(Q(x,z),Q(y,z)) for z in range(1,40) for x in range(-z,z+1) for y in range(-z,z+1) if x*x+y*y==z*z}
    line=lambda t:((1-t*t)/(1+t*t),2*t/(1+t*t))                      # the open interval, as the real line, in the circle
    hit={p for p in circle if p[0]!=-1 and line(p[1]/(1+p[0]))==p}
    assert circle-hit=={(-1,0)} and all(line(Q(a,7))[0]!=-1 for a in range(-99,99))                        # the image misses one point of the circle
    assert not {p for p in circle if p!=(-1,0)}-hit                  # inside a circle without that point nothing would remain
    part=lambda key:{r:key(r) for r in range(6)}                     # compactify the integers n >= 0: n tends to the point key(n mod 6)
    over=lambda P,S:all(S[r]==S[s] for r in P for s in P if P[r]==P[s])                                    # is there a map over the integers from P to S
    even,three,one=part(lambda r:r%2),part(lambda r:r%3==0),part(lambda r:0)
    assert len(set(even.values()))==len(set(three.values()))==2 and not over(even,three) and not over(three,even)   # two points each, inequivalent
    assert over(even,one) and over(three,one) and not over(one,even) # both map to the one-point compactification


def sx11_1():
    """The k-th repeat of a hyperbolic orbit has the denominator 2 sinh(kℓ/2), and equal lengths leave
    different weights."""
    from fractions import Fraction as Q
    mul=lambda A,B:[[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
    def factor(M):                                                   # product of the two nonzero eigenvalues of 1 - Ad(M) on sl2, up to sign
        (a,b),(c,d)=M; W=[[d,-b],[-c,a]]; col=[]
        for X in ([[0,1],[0,0]],[[0,0],[1,0]],[[1,0],[0,-1]]):
            Y=mul(mul(M,X),W); col.append([Y[0][1],Y[1][0],Y[0][0]])
        N=[[(i==j)-col[j][i] for j in range(3)] for i in range(3)]
        return abs(sum(N[i][i]*N[j][j]-N[i][j]*N[j][i] for i in range(3) for j in range(i)))
    for P in ([[2,1],[1,1]],[[3,1],[2,1]],[[5,2],[2,1]]):            # hyperbolic, 2cosh(l/2) = trace for the length l
        M=P; tr=[2,P[0][0]+P[1][1]]
        for k in range(1,6):
            tr.append(tr[1]*tr[-1]-tr[-2])                           # 2cosh(kl/2) by the addition formula
            assert M[0][0]+M[1][1]==tr[k] and factor(M)==tr[k]**2-4  # the weight has the denominator 2sinh(kl/2), half the total length
            full=lambda k:(tr[k]**2-2)**2-4                          # (2sinh(kl))^2, the total length without the half
            assert factor(M)!=full(k)
            M=mul(M,P)
        assert factor(mul(P,P))==full(1)                             # at the second repeat the half total length is l itself
    for p in (2,3,5,7,11):                                           # suppose l = log p, so that e^(kl/2) = p^(k/2)
        for k in (2,4,6):
            prime,orbit=Q(1,p**(k//2)),1/(p**(k//2)-Q(1,p**(k//2)))
            assert prime!=orbit and prime/orbit==1-Q(1,p**k)         # equal lengths leave different weights


def sx14_1():
    """Two coefficients fix a form of weight 12: a₀ = 0 and a₁ = 1 give τ(2) = −24, and the congruence of Δ
    with the Eisenstein series modulo 691 fails modulo 691²."""
    # M_12 has the basis E4^3, E6^2, so two coefficients fix a form of weight 12 and level one.
    from fractions import Fraction as F
    N = 300
    def sigma(k, n): return sum(d**k for d in range(1, n + 1) if n % d == 0)
    def mul(a, b): return [sum(a[i]*b[n - i] for i in range(n + 1)) for n in range(N + 1)]
    E4 = [1] + [240*sigma(3, n) for n in range(1, N + 1)]
    E6 = [1] + [-504*sigma(5, n) for n in range(1, N + 1)]
    A, B = mul(mul(E4, E4), E4), mul(E6, E6)
    def form(a0, a1):
        y = F(a0*A[1] - a1, A[1] - B[1])
        return [(a0 - y)*u + y*v for u, v in zip(A, B)]
    tau = form(0, 1)                                    # entire completion means a0 = 0
    eis = form(F(691, 65520), 1)                        # a0 left in: poles at s = 0 and s = 12
    assert tau[1:8] == [1, -24, 252, -1472, 4830, -6048, -16744]
    assert eis[1:] == [sigma(11, n) for n in range(1, N + 1)] and eis[1] == tau[1] and eis[2] != tau[2]
    assert all((tau[n] - sigma(11, n)) % 691 == 0 for n in range(1, N + 1))
    assert (tau[2] - sigma(11, 2)) % 691**2 != 0        # no congruence modulo the square
    primes = [p for p in range(2, N) if all(p % d for d in range(2, p))]
    trace = lambda e, p: (1 + pow(p, e, 691)) % 691     # arithmetic Frobenius on 1 + chi^e
    assert all(tau[p] % 691 == trace(11, p) for p in primes)
    assert tau[2] % 691 != trace(-11, 2) and tau[2] % 691 != trace(12, 2)


def sx16_1():
    """Covers of the torus with n sheets are conjugacy classes of commuting pairs in Sₙ, as a count by
    sublattices confirms, and based classes overcount."""
    # n-sheeted covers of the torus: commuting pairs in S_n up to conjugacy, recounted by sublattices of Z^2.
    from itertools import permutations
    def covers(n):
        S = list(permutations(range(n)))
        mul = lambda a, b: tuple(a[i] for i in b)
        inv = lambda a: tuple(sorted(range(n), key=lambda i: a[i]))
        based = [(a, b) for a in S for b in S if mul(a, b) == mul(b, a)]
        conj = lambda g, a: mul(mul(g, a), inv(g))
        free = {min((conj(g, a), conj(g, b)) for g in S) for a, b in based}
        def transitive(a, b):
            orbit = {0}
            for _ in range(n): orbit |= {p[i] for p in (a, b) for i in orbit}
            return len(orbit) == n
        return len(based), len(free), sum(transitive(a, b) for a, b in free)
    sublattices = lambda n: sum(d for d in range(1, n + 1) if n % d == 0)
    total = [1, 0, 0, 0, 0]                              # multisets of connected covers with n sheets in all
    for k in range(1, 5):
        for _ in range(sublattices(k)):
            for n in range(k, 5): total[n] += total[n - k]
    for n in range(1, 5):
        based, free, connected = covers(n)
        assert connected == sublattices(n) and free == total[n]
    assert covers(2) == (4, 4, 3)                        # four classes, as many as H^1(torus, Z/2)
    assert covers(3)[0] == 18 and covers(3)[1] == 8      # based maps count labelled covers


def sx18_1():
    """Clifford modules give KO of a point with period 8 and complex K-theory with period 2, and no smaller
    period."""
    # Atiyah-Bott-Shapiro: for k > 0 the group of a point in degree -k is the cokernel of the restriction from
    # Cl_k-modules to Cl_(k-1)-modules, with e_i^2 = -1. Below 0 stands for Z and m > 0 for Z/m.
    from math import comb
    def irreducible(k, real):
        """real or complex dimension of an irreducible module over Cl_k and the number of these modules"""
        d = 2**(k//2)
        if not real: return d, 1 + k % 2
        s, r = divmod(d*sum(comb(k, j)*(-1)**(j*(j + 1)//2) for j in range(k + 1)), 2**k)
        assert r == 0 and s in (-1, 0, 1)                # Frobenius-Schur indicator
        return (d if s == 1 else 2*d), (2 if k % 2 and s else 1)
    def point(k, real):
        (a, m), (b, _) = irreducible(k - 1, real), irreducible(k, real)
        if m == 1: return b//a
        assert b == 2*a                                  # both modules occur once in the restriction
        return 0
    KO = [0] + [point(k, True) for k in range(1, 41)]
    K = [0] + [point(k, False) for k in range(1, 41)]
    assert KO[:9] == [0, 2, 2, 1, 0, 1, 1, 1, 0] and K[:3] == [0, 1, 0]
    period = lambda L, p: all(L[k] == L[k + p] for k in range(len(L) - p))
    assert period(KO, 8) and period(K, 2)
    assert not any(period(KO, p) for p in range(1, 8)) and not period(K, 1)


def sx19_1():
    """The norm is multiplicative for ℝ, ℂ, ℍ, 𝕆 and fails for the sedenions, while commutativity ends at ℂ
    and associativity at ℍ."""
    # Doubling (a,b)(c,d) = (ac - d*b, da + bc*). Basis products are e_i e_j = T[i,j] e_(i xor j).
    def double(T, m):
        s, U = (lambda j: -1 if j else 1), {}            # s gives the conjugate
        for i, j in T:
            U[i, j], U[i, j + m] = T[i, j], T[j, i]
            U[i + m, j], U[i + m, j + m] = s(j)*T[i, j], -s(j)*T[j, i]
        return U
    def times(T, x, y):
        z = {}
        for i in x:
            for j in y: z[i ^ j] = z.get(i ^ j, 0) + x[i]*y[j]*T[i, j]
        return z
    N = lambda x: sum(c*c for c in x.values())
    def laws(T, n):
        R = range(n)
        V = [{i: 1, j: 1} for i in R for j in range(i + 1)]   # e_i and e_i + e_j prove an identity of quadratic forms
        return (all(N(times(T, x, y)) == N(x)*N(y) for x in V for y in V),
                all(T[i, j] == T[j, i] for i in R for j in R),
                all(T[i, j]*T[i ^ j, k] == T[j, k]*T[i, j ^ k] for i in R for j in R for k in R))
    A = {1: {(0, 0): 1}}
    for m in (1, 2, 4, 8): A[2*m] = double(A[m], m)
    assert A[4][1, 2] == 1 and A[4][2, 1] == -1          # ij = k and ji = -k
    assert [laws(A[n], n) for n in (1, 2, 4, 8)] == [(1, 1, 1), (1, 1, 1), (1, 0, 1), (1, 0, 0)]
    assert laws(A[16], 16) == (0, 0, 0) and N(times(A[16], {1: 1, 10: 1}, {4: 1, 15: -1})) == 0


def sx20_1():
    """Ideal counts for ℚ(i) and ℚ(∛2) match Euler products with inertia invariants, and a factor of full
    degree at 2 fails."""
    # Ideals of Z[x]/(f), counted as sublattices stable under x, against zeta(s)L(s,rho) with inertia invariants.
    from itertools import product
    from math import prod
    def ideals(f, B):
        d, count = len(f), [0]*(B + 1)
        shift = lambda v: [(v[i - 1] if i else 0) - v[-1]*f[i] for i in range(d)]   # multiplication by x
        def outside(H, v):
            for i in range(d): v = [a - v[i]//H[i][i]*b for a, b in zip(v, H[i])]
            return any(v)
        for D in (D for D in product(range(1, B + 1), repeat=d) if prod(D) <= B):
            rows = [product(*[[0]]*i, [D[i]], *map(range, D[i + 1:])) for i in range(d)]
            count[prod(D)] += sum(not any(outside(H, shift(r)) for r in H) for H in product(*rows))
        return count
    def series(factors, B):                             # divide by every local polynomial P(p^-s)
        a = [0, 1] + [0]*(B - 1)
        for p in (p for p in range(2, B + 1) if all(p % q for q in range(2, p))):
            for P in (f(p) for f in factors):
                for n in range(p, B + 1, p): a[n] -= sum(c*a[n//p**j] for j, c in enumerate(P) if j and n % p**j == 0)
        return a
    zeta, sign = lambda p: [1, -1], lambda p, two=[1]: [1, p % 4 - 2] if p > 2 else two
    by_roots = {0: [1, 1, 1], 1: [1, 0, -1], 3: [1, -2, 1]}   # Frobenius a 3-cycle, a transposition, trivial
    S3 = lambda p, two=[1]: by_roots[sum((x**3 - 2) % p == 0 for x in range(p))] if p > 3 else {2: two, 3: [1]}[p]
    Zi, Zr = ideals([1, 0], 60), ideals([-2, 0, 0], 30)       # Z[i] and the integers of Q(2^(1/3))
    assert series([zeta, sign], 60) == Zi and series([zeta, S3], 30) == Zr
    assert Zr not in [series([zeta, lambda p: S3(p, P)], 30) for P in by_roots.values()]   # full degree at 2 fails


def sx21_1():
    """1+8 = 9 refutes constant one at exponent one, powers of 3 refute every constant, and exact powers
    bound the quality of 2+3¹⁰·109 = 23⁵."""
    # Exact comparison of c with powers of rad(abc) for coprime positive a + b = c.
    from math import gcd
    def rad(n):
        r, p = 1, 2
        while p*p <= n:
            if n % p == 0:
                r *= p
                while n % p == 0: n //= p
            p += 1
        return r*n if n > 1 else r
    assert rad(1*8*9) == 6 < 9                          # exponent one with constant one fails
    for k in range(1, 5):                               # exponent one fails for every constant
        c = 3**2**k
        assert (c - 1) % 2**(k + 2) == 0 and 3*c > 2**(k + 1)*rad(c - 1)*rad(c)
    a, b, c = 2, 3**10*109, 23**5                       # the triple of Reyssat
    r = rad(a)*rad(b)*rad(c)
    assert a + b == c and gcd(a, b) == 1 and r == 2*3*109*23
    assert r**162 < c**100 < r**163                     # constant one fails at exponent 1.62
    R = [0] + [rad(n) for n in range(1, 401)]
    small = [(c, R[a]*R[c - a]*R[c]) for c in range(2, 401) for a in range(1, c//2 + 1) if gcd(a, c) == 1]
    assert all(c < r**2 for c, r in small)              # constant one at exponent two, in this range
    assert min(c for c, r in small if c > r) == 9 and sum(c > r for c, r in small) == 17


def contrast_limits():
    """Relations. In finite sets the compatible families of a diagram are its limit and the glued classes its colimit, checked for a cospan, a span, a tower and an equivalence relation."""
    from itertools import product
    def limit(sizes, arrows):
        return [x for x in product(*map(range, sizes)) if all(f[x[i]] == x[j] for i, j, f in arrows)]
    def colimit(sizes, arrows):
        points = [(i, a) for i, n in enumerate(sizes) for a in range(n)]; name = {p: p for p in points}
        for i, j, f in arrows:
            for a in range(sizes[i]):
                old, new = name[i, a], name[j, f[a]]
                name = {p: new if c == old else c for p, c in name.items()}
        return name
    diagrams = [((2, 3, 2), [(0, 1, (0, 1)), (2, 1, (1, 2))]), ((2, 2, 2), [(1, 0, (0, 1)), (1, 2, (0, 0))]),
                ((3, 2, 1), [(0, 1, (0, 1, 1)), (1, 2, (0, 0))]), ((5, 3), [(0, 1, (0, 1, 2, 0, 1)), (0, 1, (0, 1, 2, 1, 0))])]
    for sizes, arrows in diagrams:
        L, C = limit(sizes, arrows), colimit(sizes, arrows); classes = sorted(set(C.values()))
        for t in (1, 2):                # maps from and to a test set with t points
            cones = [c for c in product(*(list(product(range(n), repeat=t)) for n in sizes)) if all(all(f[c[i][s]] == c[j][s] for s in range(t)) for i, j, f in arrows)]
            assert sorted(cones) == sorted(tuple(tuple(x[i] for x in u) for i in range(len(sizes))) for u in product(L, repeat=t))
            cocones = [c for c in product(*(list(product(range(t), repeat=n)) for n in sizes)) if all(c[j][f[a]] == c[i][a] for i, j, f in arrows for a in range(sizes[i]))]
            assert sorted(cocones) == sorted(tuple(tuple(u[classes.index(C[i, a])] for a in range(n)) for i, n in enumerate(sizes)) for u in product(range(t), repeat=len(classes)))
    assert limit(*diagrams[0]) == [(1, 1, 0)]                                    # the intersection of two subsets of a set with three elements
    assert len(set(colimit(*diagrams[3]).values())) == 2                         # five related pairs on three points leave two classes

def contrast_adjoints():
    """Relations. For all topologies on two and three points every function out of a discrete space and into an indiscrete space is continuous. Continuous maps in general are fewer."""
    from itertools import combinations, product
    def topologies(n):
        full = (1 << n) - 1; middle = range(1, full)
        for r in range(len(middle) + 1):
            for c in combinations(middle, r):
                T = {0, full, *c}
                if all(a & b in T and a | b in T for a in T for b in T): yield T
    continuous = lambda f, S, T: all(sum(1 << i for i, y in enumerate(f) if u >> y & 1) in S for u in T)
    assert [len(list(topologies(n))) for n in (1, 2, 3)] == [1, 4, 29]
    for n, m in ((2, 2), (2, 3), (3, 2)):
        maps, discrete, indiscrete = list(product(range(m), repeat=n)), set(range(1 << n)), {0, (1 << m) - 1}
        assert all(continuous(f, discrete, T) for T in topologies(m) for f in maps)                  # Hom(discrete S, X) = all functions S → X
        assert all(continuous(f, S, indiscrete) for S in topologies(n) for f in maps)                # Hom(X, indiscrete S) = all functions X → S
    assert sum(continuous(f, {0, 3}, {0, 1, 2, 3}) for f in product(range(2), repeat=2)) == 2        # faithful, and not full


def contrast_tatecurve():
    """The unipotent action of inertia and geometric Frobenius give a pair with ΦNΦ⁻¹ = q⁻¹N. The inverse relation fails for the same matrices."""
    from fractions import Fraction as Q
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    N = ((0, 1), (0, 0)); exp = lambda t: ((Q(1), Q(t)), (Q(0), Q(1)))
    for q in (2, 3, 5, 9):
        F, inverse = ((Q(1, q), Q(0)), (Q(0), Q(1))), ((Q(q), Q(0)), (Q(0), Q(1)))
        conjugate = lambda A: mul(mul(F, A), inverse)
        assert conjugate(N) == tuple(tuple(Q(x, q) for x in row) for row in N) != tuple(tuple(Q(x * q) for x in row) for row in N)
        for t in range(-6, 7):          # t is the value of the tame character, conjugation by Φ divides it by q
            assert conjugate(exp(t)) == exp(Q(t, q))
            for s in range(-3, 4): assert mul(exp(s), exp(t)) == exp(s + t)
        # ρ(Φᵐu) = r(Φᵐu) exp(t(u)N) with r trivial on inertia is multiplicative
        rho = lambda m, t: mul(tuple(tuple(x ** m if i == j else x for j, x in enumerate(row)) for i, row in enumerate(F)), exp(t))
        for m, k in ((0, 1), (1, 1), (2, 3)):
            for s, t in ((1, 2), (-3, 5)): assert mul(rho(m, s), rho(k, t)) == rho(m + k, Q(s) * Q(q) ** k + t)


def contrast_unitarydual():
    """The map g ↦ J ᵗg⁻¹ J⁻¹ is an involution of GL(n) that keeps the pinning and reverses the diagram. It inverts scalars, so it is not inner, and the L-groups of GL(n) and of a unitary group differ."""
    from fractions import Fraction as Q
    def mul(A, B): return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]
    turn = lambda A: [list(c) for c in zip(*A)]
    diagonal = lambda t: [[x if i == j else 0 for j in range(len(t))] for i, x in enumerate(t)]
    for n in (2, 3, 4, 5):
        unit = diagonal([1] * n); J = [[(-1) ** i if i + j == n - 1 else 0 for j in range(n)] for i in range(n)]; back = turn(J)
        assert mul(J, back) == unit
        def root(i, j, x):              # an elementary matrix, kept with its inverse
            E = [row[:] for row in unit]; F = [row[:] for row in unit]; E[i][j] += x; F[i][j] -= x; return E, F
        torus = lambda t: (diagonal(t), diagonal([1 / Q(x) for x in t]))
        times = lambda g, h: (mul(g[0], h[0]), mul(h[1], g[1]))
        theta = lambda g: tuple(mul(mul(J, turn(x)), back) for x in (g[1], g[0]))
        for i in range(n - 1): assert theta(root(i, i + 1, 1)) == root(n - 2 - i, n - 1 - i, 1)      # simple root vectors go to simple root vectors
        t = [Q(k + 2) for k in range(n)]; assert theta(torus(t)) == torus([1 / x for x in reversed(t)])  # and the diagonal torus to itself
        g, h = times(times(root(0, 1, 2), root(n - 1, 0, 1)), torus(t)), times(root(1, 0, 3), root(0, n - 1, -1))
        assert mul(*g) == unit and theta(times(g, h)) == times(theta(g), theta(h)) and theta(theta(g)) == g
        z = torus([2] * n); assert theta(z) == z[::-1] != z                      # scalars are inverted
        assert times(times(g, z), g[::-1]) == z                                  # and every conjugation fixes them

def contrast_commuting():
    """For Hermitian X and Y the number −Tr [X,Y]² is a sum of squares, zero exactly when they commute. A mass term Tr X² + Tr Y² vanishes on one commuting pair only, the zero pair."""
    from itertools import product
    mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    hermitian = [((a, complex(b, c)), (complex(b, -c), d)) for a, b, c, d in product((-1, 0, 1), repeat=4)]
    flat = massless = 0
    for X, Y in product(hermitian, repeat=2):
        P, R = mul(X, Y), mul(Y, X); C = [[P[i][j] - R[i][j] for j in range(2)] for i in range(2)]
        square = mul(C, C); energy = -(square[0][0] + square[1][1])
        assert energy == sum(abs(c.real) ** 2 + abs(c.imag) ** 2 for row in ((complex(x) for x in r) for r in C) for c in row)
        assert (energy == 0) == (C == [[0, 0], [0, 0]])
        if energy == 0: flat += 1; massless += sum(mul(M, M)[i][i] for M in (X, Y) for i in range(2)) == 0
    assert flat > len(hermitian) and massless == 1

def contrast_propermaps():
    """For finite discrete X and Y the ∗-homomorphisms C(X) → C(Y) are the maps to X from subsets of Y, and the nondegenerate ones are the maps from all of Y."""
    from itertools import product
    for x, y in ((1, 1), (1, 2), (2, 1), (2, 2), (3, 2), (2, 3)):
        # a homomorphism sends the points of X to pairwise orthogonal projections of C(Y), that is to disjoint subsets of Y
        found = [p for p in product(range(1 << y), repeat=x) if all(p[i] & p[j] == 0 for i in range(x) for j in range(i))]
        assert len(found) == (x + 1) ** y and sum(sum(p) == (1 << y) - 1 for p in found) == x ** y


def contrast_cells():
    """Lattices between t L₀ and L₀ of colength k in rank n are the points of a Grassmannian. Their number over 𝔽_q is a polynomial in q with leading term q^⟨2ρ,μ⟩, where ⟨2ρ,μ⟩ = k(n−k)."""
    from itertools import product
    from math import comb
    def gauss(n, k):                    # coefficients of the q-binomial by Pascal's rule
        if k in (0, n): return [1]
        a, b = gauss(n - 1, k - 1), [0] * k + gauss(n - 1, k)
        return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(max(len(a), len(b)))]
    for n in range(1, 7):
        for k in range(n + 1):
            mu = (1,) * k + (0,) * (n - k); pairing = sum(mu[i] - mu[j] for i in range(n) for j in range(i + 1, n))
            g = gauss(n, k); assert len(g) - 1 == pairing == k * (n - k) and g[-1] == 1 and sum(g) == comb(n, k)
    def subspaces(n, k):                # direct count over the field with two elements
        spans = set()
        for vs in product(range(1, 1 << n), repeat=k):
            S = {0}
            for v in vs: S |= {s ^ v for s in S}
            if len(S) == 1 << k: spans.add(frozenset(S))
        return len(spans)
    for n, k in ((2, 1), (3, 1), (3, 2), (4, 2)): assert subspaces(n, k) == sum(c * 2 ** i for i, c in enumerate(gauss(n, k)))

def contrast_triality():
    """The skew triples that preserve Re((xy)z) form a space of dimension 28 for the octonions, 9 for the quaternions and 2 for the complex numbers. Only the first is the dimension of the rotation algebra of the same space. The form is cyclic."""
    from fractions import Fraction as Q
    from itertools import combinations, product
    def table(n):                       # Cayley–Dickson products of basis vectors, e_i e_j = sign e_k
        if n == 1: return {(0, 0): (1, 0)}
        h = n // 2; T = table(h); star = lambda i: 1 if i == 0 else -1; out = {}
        for i, j in product(range(h), repeat=2):        # (a,b)(c,d) = (ac − d*b, da + bc*)
            s, k = T[i, j]; out[i, j] = (s, k)
            s, k = T[j, i]; out[i, h + j] = (s, h + k)
            s, k = T[i, j]; out[h + i, j] = (s * star(j), h + k)
            s, k = T[j, i]; out[h + i, h + j] = (-s * star(j), k)
        return out
    for n, dimension in ((2, 2), (4, 9), (8, 28)):
        T = table(n); t = {}
        for i, j, k in product(range(n), repeat=3):
            s, m = T[i, j]; u, r = T[m, k]; t[i, j, k] = s * u if r == 0 else 0
        assert all(t[i, j, k] == t[j, k, i] for i, j, k in product(range(n), repeat=3))
        pairs = list(combinations(range(n), 2)); column = {(e, *p): c for c, (e, p) in enumerate(product(range(3), pairs))}
        def skew(e, i, j, value, row):  # entry (i,j) of the e-th skew matrix as an unknown
            if i != j: c = column[(e, min(i, j), max(i, j))]; row[c] = row.get(c, 0) + (value if i < j else -value)
        pivots = {}
        for x in product(range(n), repeat=3):
            row = {}
            for e in range(3):
                for i in range(n):      # the e-th matrix moves the e-th argument to e_i
                    y = x[:e] + (i,) + x[e + 1:]
                    if t[y]: skew(e, i, x[e], t[y], row)
            while row := {c: v for c, v in row.items() if v}:
                c = min(row); f = row[c]
                if c not in pivots: pivots[c] = {k: Q(v) / f for k, v in row.items()}; break
                for k, v in pivots[c].items(): row[k] = row.get(k, 0) - f * v
        assert 3 * len(pairs) - len(pivots) == dimension and (dimension == len(pairs)) == (n == 8)

def contrast_cocycles():
    """PH13. The central terms (m³ − m)/12 and m(a,b) satisfy the Jacobi identity. The terms m⁵ and m(a,b) for a form that is not invariant violate it."""
    from itertools import product
    def jacobi(term, reach=4):
        return all((m - n) * term(m + n) + (n - l) * term(n + l) + (l - m) * term(l + m) == 0
                   for m, n in product(range(-reach, reach + 1), repeat=2) for l in (-m - n,))
    assert jacobi(lambda m: m ** 3 - m) and jacobi(lambda m: m ** 3) and jacobi(lambda m: m) and not jacobi(lambda m: m ** 5)
    assert [m for m in range(-4, 5) if m ** 3 == m] == [-1, 0, 1]                                    # no central term on 𝔰𝔩₂
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    bracket = lambda A, B: tuple(tuple(x - y for x, y in zip(r, s)) for r, s in zip(mul(A, B), mul(B, A)))
    e, f, h = ((0, 1), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (0, -1))
    trace_form = lambda A, B: sum(mul(A, B)[i][i] for i in range(2)); euclidean = lambda A, B: sum(x * y for r, s in zip(A, B) for x, y in zip(r, s))
    def closed(form):
        w = lambda A, m, B, n: m * form(A, B) if m + n == 0 else 0
        return all(w(bracket(a, b), m + n, c, l) + w(bracket(b, c), n + l, a, m) + w(bracket(c, a), l + m, b, n) == 0
                   for a, b, c in product((e, f, h), repeat=3) for m, n, l in product(range(-2, 3), repeat=3))
    assert closed(trace_form) and not closed(euclidean)


def contrast_heckerule():
    """SC07. TₘTₙ = Σ T_{mn/d²} in the unitary normalization, checked for Ramanujan's τ in weight 12 and for the constant function in weight zero."""
    from math import gcd
    N = 145; series = [1] + [0] * (N - 1)
    for _ in range(24):
        for n in range(1, N):
            for i in range(N - 1, n - 1, -1): series[i] -= series[i - n]
    tau = lambda n: series[n - 1]; sigma = lambda n: sum(d for d in range(1, n + 1) if n % d == 0)
    assert [tau(n) for n in (1, 2, 3, 4)] == [1, -24, 252, -1472]
    for m in range(1, 13):
        for n in range(1, 13):
            common = [d for d in range(1, gcd(m, n) + 1) if gcd(m, n) % d == 0]
            assert tau(m) * tau(n) == sum(d ** 11 * tau(m * n // d ** 2) for d in common)            # divide by (mn)^(11/2)
            assert sigma(m) * sigma(n) == sum(d * sigma(m * n // d ** 2) for d in common)            # divide by (mn)^(1/2), the eigenvalues of 1
    assert tau(2) ** 2 != tau(4) + 1                                                                 # the rule needs the normalization


def contrast_contact():
    """N06. The form cos(mθ/2)dx + sin(mθ/2)dy is contact for m ≠ 0. Once around the circle it is multiplied by (−1)ᵐ, so for odd m the field of planes has no coorientation and for even m it has one."""
    from fractions import Fraction as Q
    times = lambda z, w: (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
    def power(z, m):
        out = (Q(1), Q(0))
        for _ in range(m): out = times(out, z)
        return out
    for t in (Q(0), Q(1, 2), Q(1), Q(-3, 5), Q(7, 2)):
        z = ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))         # a rational point exp(iθ/2) of the circle
        for m in range(4):
            c, s = power(z, m); dc, ds = -Q(m, 2) * s, Q(m, 2) * c   # coefficients of dx and dy and their derivatives in θ
            assert s * dc - c * ds == -Q(m, 2)                       # the coefficient of dx∧dy∧dθ in α∧dα
            assert power((-z[0], -z[1]), m) == ((-1) ** m * c, (-1) ** m * s)


def contrast_twisted():
    """D03 and PH24. The circle with sign coefficients has H⁰ = 0 and H¹ = ℤ/2. For real projective spaces Hᵏ(ℤ) is Hₙ₋ₖ with orientation coefficients, and in even dimension constant coefficients fail."""
    # complexes of free groups of rank one: a homology group is given by the numbers in and out, as 'Z', 0 or the order of a cyclic group
    group = lambda out, into: 0 if out else ('Z' if into == 0 else abs(into) if abs(into) > 1 else 0)
    for sign, expected in ((-1, (0, 2)), (1, ('Z', 'Z'))):
        d = sign - 1; assert (group(d, 0), group(0, d)) == expected
    for n in range(1, 9):
        w = (-1) ** (n + 1)                                      # the antipode of the n-sphere has degree w
        def boundary(k, T): return 0 if k < 1 or k > n else 1 + (-1) ** k * T
        cohomology = [group(boundary(k + 1, 1), boundary(k, 1)) for k in range(n + 1)]
        homology = lambda T: [group(boundary(k, T), boundary(k + 1, T)) for k in range(n + 1)]
        assert cohomology == homology(w)[::-1] and (cohomology == homology(1)[::-1]) == (n % 2 == 1)


def contrast_koszul():
    """PH29. For a Koszul algebra the series 1/H(−t) counts the Ext groups and has no negative coefficient. This holds for polynomial rings and k[x]/(x²) and fails for k[x]/(x³)."""
    from math import comb
    def ext_series(H, size=8):
        a = [(-1) ** i * (H(i)) for i in range(size)]; out = []
        for n in range(size): out.append((1 if n == 0 else 0) - sum(a[k] * out[n - k] for k in range(1, n + 1)))
        return out
    for n in (1, 2, 3, 4): assert ext_series(lambda i: comb(n + i - 1, i)) == [comb(n, i) for i in range(8)]     # the exterior algebra
    assert ext_series(lambda i: int(i < 2)) == [1] * 8
    assert ext_series(lambda i: int(i < 3))[:4] == [1, 1, 0, -1]


def contrast_casimir():
    """SC09. The Casimir element H²/2 + EF + FE of 𝔰𝔩₂ acts on functions of g·i as 2y²(∂ₓ² + ∂ᵧ²). The element H² alone does not descend to the half-plane."""
    from fractions import Fraction as Q
    class Jet:                          # numbers a + b s + c t + d st with s² = t² = 0
        def __init__(self, *v): self.v = tuple(v) + (0,) * (4 - len(v))
        def __add__(self, o): return Jet(*(x + y for x, y in zip(self.v, o.v)))
        def __mul__(self, o):
            a, b, c, d = self.v; e, f, g, h = o.v; return Jet(a * e, a * f + b * e, a * g + c * e, a * h + b * g + c * f + d * e)
        def inverse(self):
            a, b, c, d = self.v; return Jet(1 / Q(a), -b / Q(a) ** 2, -c / Q(a) ** 2, (2 * b * c - a * d) / Q(a) ** 3)
        def __pow__(self, n):
            out = Jet(Q(1))
            for _ in range(abs(n)): out = out * (self if n > 0 else self.inverse())
            return out
    mul = lambda A, B: [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]
    flow = lambda X, place: [[Jet(Q(i == j), *((X[i][j], 0) if place == 0 else (0, X[i][j]))) for j in range(2)] for i in range(2)]
    H, E, F = ((1, 0), (0, -1)), ((0, 1), (0, 0)), ((0, 0), (1, 0)); W = ((0, 1), (-1, 0))
    def second(X, Y, g, p, q):          # (XYf)(g) for f(g) = xᵖ y^q at x + iy = g·i
        (a, b), (c, d) = mul(mul([[Jet(Q(v)) for v in r] for r in g], flow(X, 0)), flow(Y, 1)); n = (c * c + d * d).inverse()
        return (((a * c + b * d) * n) ** p * n ** q).v[3]        # y = det/(c² + d²) with determinant one, up to s² and t²
    moved = 0
    for g in (((1, 0), (0, 1)), ((2, 1), (1, 1)), ((Q(3, 2), 1), (Q(1, 2), 1)), ((1, Q(2, 3)), (0, 1))):
        (a, b), (c, d) = g; n = Q(1) / (Q(c) ** 2 + Q(d) ** 2); x, y = (Q(a) * c + Q(b) * d) * n, n
        for p in range(4):
            for q in (-1, 0, 1, 2, 3):
                laplace = (p * (p - 1) * x ** max(p - 2, 0) * y ** q if p > 1 else 0) + q * (q - 1) * x ** p * y ** (q - 2)
                assert Q(1, 2) * second(H, H, g, p, q) + second(E, F, g, p, q) + second(F, E, g, p, q) == 2 * y ** 2 * laplace
                rotated = mul([list(map(Q, r)) for r in g], [list(map(Q, r)) for r in ((Q(3, 5), Q(4, 5)), (Q(-4, 5), Q(3, 5)))])
                moved += second(H, H, g, p, q) != second(H, H, rotated, p, q)
    assert moved > 0


def contrast_fisher():
    """I09. Gaussian moments give the metric (dμ² + 2dσ²)/σ² of curvature −1/2. The coordinates μ and σ without the factor two would give curvature −1."""
    from fractions import Fraction as Q
    moment = lambda k: 0 if k % 2 else (1 if k == 0 else (k - 1) * moment(k - 2))                    # of (x − μ)/σ
    def expectation(p, q):              # polynomials in (x − μ)/σ, coefficients by degree
        return sum(a * b * moment(i + j) for i, a in enumerate(p) for j, b in enumerate(q))
    dmu, dsigma = (0, 1), (-1, 0, 1)    # σ ∂_μ log p and σ ∂_σ log p
    assert [expectation(dmu, dmu), expectation(dmu, dsigma), expectation(dsigma, dsigma)] == [1, 0, 2]
    # Gauss' formula −(EG)^(−1/2) d/dσ[G^(−1/2) d/dσ E^(1/2)] for E = σ⁻² and G = kσ⁻². A triple (a,n,j) stands for aσⁿk^(j/2)
    times = lambda f, g: (f[0] * g[0], f[1] + g[1], f[2] + g[2])
    slope = lambda f: (f[0] * f[1], f[1] - 1, f[2])
    a, n, j = times((-1, 2, -1), slope(times((1, 1, -1), slope((1, -1, 0)))))
    assert (a, n, j) == (-1, 0, -2) and [Q(a, k ** (-j // 2)) for k in (1, 2)] == [-1, Q(-1, 2)]


def contrast_branes():
    """PH18, PH31 and PH33. With exact exponents of π, g_s, α′ and N the wrapped membrane has the tension of the string, two T-dualities restore the coupling and G_N/L³ = π/(2N²)."""
    from fractions import Fraction as Q
    class Monomial:
        def __init__(self, number=1, **powers): self.n = Q(number); self.p = {k: Q(v) for k, v in powers.items() if v}
        def __mul__(self, o): return Monomial(self.n * o.n, **{k: self.p.get(k, 0) + o.p.get(k, 0) for k in {*self.p, *o.p}})
        def __pow__(self, e): return Monomial(self.n ** e if Q(e).denominator == 1 else {1: 1}[self.n], **{k: v * e for k, v in self.p.items()})
        def __eq__(self, o): return self.n == o.n and self.p == o.p
    M = Monomial; pi, g, a, N, R = (M(**{k: 1}) for k in ('pi', 'g', 'a', 'N', 'R'))
    radius = g * a ** Q(1, 2); planck3 = g * a ** Q(3, 2)        # circle radius g_s√α′ and the cube of the eleven-dimensional Planck length
    membrane = (M(4) * pi ** 2 * planck3) ** -1
    assert membrane * M(2) * pi * radius == (M(2) * pi * a) ** -1
    dual = lambda radius, coupling: (a * radius ** -1, coupling * a ** Q(1, 2) * radius ** -1)
    once = dual(R, g); assert once != (R, g) and dual(*once) == (R, g)
    four = M(4) * pi * g * N * a ** 2                            # L⁴
    newton10 = M(8) * pi ** 6 * g ** 2 * a ** 4; sphere = pi ** 3    # the volume of the unit five-sphere
    ratio = newton10 * sphere ** -1 * four ** -2                 # G₁₀/(vol(S⁵) L⁵) divided by L³
    assert ratio == M(Q(1, 2)) * pi * N ** -2
    coupling = M(4) * pi * g; assert a ** 2 * four ** -1 == (coupling * N) ** -1                      # (α′/L²)² = 1/λ


def contrast_trace():
    """SC08. A numerical check of the trace formula for PSL₂(ℤ) with h(r) = exp(−ar²) for a = 1/2 and a = 1, where cusp forms contribute less than 10⁻¹⁹. Doubling the elliptic terms destroys the agreement."""
    import cmath, math
    bernoulli = (1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510)
    def digamma(z):
        s = 0
        while z.real < 12: s -= 1 / z; z += 1
        return s + cmath.log(z) - 1 / (2 * z) - sum(b / (2 * k * z ** (2 * k)) for k, b in enumerate(bernoulli, 1))
    def log_derivative_of_zeta(s):      # by Euler–Maclaurin
        N = int(20 + abs(s.imag)); logs = [math.log(n) for n in range(1, N + 1)]; terms = [cmath.exp(-s * L) for L in logs]
        L, t = logs[-1], terms[-1]; z = sum(terms[:-1]) + t * N / (s - 1) + t / 2
        d = -sum(L * t for L, t in zip(logs[:-1], terms[:-1])) - L * t * N / (s - 1) - t * N / (s - 1) ** 2 - L * t / 2
        P, dP, f, factorial = s, 1, t / N, 2
        for k, b in enumerate(bernoulli, 1):
            z += b / factorial * P * f; d += b / factorial * (dP * f - L * P * f)
            for j in (2 * k - 1, 2 * k): dP = dP * (s + j) + P; P = P * (s + j)
            f /= N * N; factorial *= (2 * k + 1) * (2 * k + 2)
        return d / z
    completed = lambda w: -math.log(math.pi) / 2 + digamma(w / 2) / 2 + log_derivative_of_zeta(w)
    scattering = lambda r: (-2 * completed(1 - 2j * r) - 2 * completed(1 + 2j * r)).real             # φ(s) = ξ(2−2s)/ξ(2s) at s = 1/2 + ir
    def classes(D):                     # proper classes of primitive forms of discriminant D, counted by cycles of reduced forms
        root, q = math.sqrt(D), math.isqrt(D); reduced = set()
        for b in range(1, q + 1):
            if (D - b * b) % 4: continue
            m = (D - b * b) // 4
            for a in range(1, m + 1):
                if m % a == 0 and math.gcd(a, b, m // a) == 1 and abs(root - 2 * a) < b: reduced |= {(a, b, -(m // a)), (-a, b, m // a)}
        n = 0
        while reduced:
            n += 1; form = next(iter(reduced))
            while form in reduced:
                reduced.discard(form); a, b, c = form; k = 2 * abs(c); r = -b % k; b = r + k * ((q - r) // k)
                form = (c, b, (b * b - D) // (4 * c))
        return n
    lengths = []; known = {}
    for t in range(3, 61):              # classes of trace t belong to t² − 4 = Du². The smallest such t gives the primitive length for D
        for u in range(1, t):
            D, rest = divmod(t * t - 4, u * u)
            if rest == 0 and D % 4 in (0, 1):
                if D not in known: known[D] = (classes(D), 2 * math.acosh(t / 2))
                lengths.append((2 * math.acosh(t / 2), *known[D]))
    assert [known[D][0] for D in (5, 12, 21, 32)] == [1, 2, 2, 2]
    for a in (0.5, 1.0):
        h = lambda r: math.exp(-a * r * r); g = lambda u: math.exp(-u * u / (4 * a)) / math.sqrt(4 * math.pi * a)
        reach = math.sqrt(40 / a); n = 20 * int(reach); step = reach / n
        integral = lambda f: 2 * step * sum(f((k + .5) * step) for k in range(n))                    # even functions, the shifted trapezoidal rule
        left = math.exp(a / 4) - integral(lambda r: h(r) * scattering(r)) / (4 * math.pi)
        elliptic = integral(lambda r: h(r) / math.cosh(math.pi * r)) / 8 + integral(lambda r: h(r) * math.cosh(math.pi * r / 3) / math.cosh(math.pi * r)) / (3 * math.sqrt(3))
        right = (integral(lambda r: h(r) * r * math.tanh(math.pi * r)) / 12 + elliptic + sum(m * l * g(L) / (2 * math.sinh(L / 2)) for L, m, l in lengths)
                 + h(0) / 2 - g(0) * math.log(2) - integral(lambda r: h(r) * digamma(1 + 1j * r).real) / (2 * math.pi))
        assert abs(left - right) < 1e-6 < 0.2 < elliptic


def contrast_levels():
    """C11 and LI08. The central charge of the principal W-algebra at shifted level u equals that of the dual algebra at 1/(mu) with lacing number m. With a minus sign it does not."""
    from fractions import Fraction as Q
    half = Q(1, 2)
    simple = dict(A1=[(1, -1)], A2=[(1, -1, 0), (0, 1, -1)], B2=[(1, -1), (0, 1)], B3=[(1, -1, 0), (0, 1, -1), (0, 0, 1)], C3=[(1, -1, 0), (0, 1, -1), (0, 0, 2)],
                  F4=[(0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1), (half, -half, -half, -half)], G2=[(1, -1, 0), (-2, 1, 1)])
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    scale = lambda c, a: tuple(c * x for x in a)
    def positive(S):                                     # simple roots, then all positive roots by reflections
        R = set(S); new = list(S)
        while new:
            b = new.pop()
            for a in S:
                c = tuple(y - 2 * dot(a, b) / dot(a, a) * x for x, y in zip(a, b))
                if b != a and c not in R: R.add(c); new.append(c)
        return R
    total = lambda L: tuple(map(sum, zip(*L)))
    def charge(S, u):
        R = positive(S); long = max(dot(a, a) for a in R); form = lambda a, b: 2 * dot(a, b) / long        # long roots have squared length two
        rho = scale(half, total(R)); corho = scale(half, total([scale(2 / form(a, a), a) for a in R]))
        return len(S) - 12 * (form(rho, rho) / u - 2 * form(rho, corho) + u * form(corho, corho))
    for name, S in simple.items():
        S = [tuple(map(Q, a)) for a in S]; dual = [scale(2 / dot(a, a), a) for a in S]
        sizes = [dot(a, a) for a in S]; m = max(sizes) / min(sizes); assert m == dict(B=2, C=2, F=2, G=3).get(name[0], 1)
        for u in (Q(2, 3), Q(5), Q(-7, 4)):
            assert charge(S, u) == charge(dual, 1 / (m * u)) != charge(dual, -1 / (m * u))
            if name == 'A1': assert charge(S, u) == 13 - 6 * u - 6 / u


def contrast_descent():
    """C13. Over 𝔽₉ the element √−1 turns the sign line at 3 into the unit line. Over 𝔽₃, where Frobenius is the identity on ℤ₃, no unit does."""
    n = 3 ** 4
    times = lambda x, y: ((x[0] * y[0] - x[1] * y[1]) % n, (x[0] * y[1] + x[1] * y[0]) % n)               # ℤ₃[i] modulo 81, φ(i) = −i
    frobenius = lambda x: (x[0], -x[1] % n)
    sign = (n - 1, 0); fixed = [x for x in ((a, b) for a in range(n) for b in range(n)) if times(sign, frobenius(x)) == x]
    assert (0, 1) in fixed and times((0, 1), (0, n - 1)) == (1, 0) and frobenius((0, 1)) == (0, n - 1)
    assert set(fixed) == {(0, b) for b in range(n)}       # a line over ℤ₃ with the basis i
    assert [x for x in range(n) if -x % n == x] == [0]    # over 𝔽₃ the equation φ(x) = −x has the solution 0 only


def contrast_lines():
    """C12 and LI10. A Wilson line of ∇ + cφ keeps the supercharge with parameter t only for c = t = ±i, and there Ψ is infinite. At t = 1, where Ψ = Re τ, no c works."""
    from fractions import Fraction as Q
    times = lambda x, y: (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    plus = lambda x, y: (x[0] + y[0], x[1] + y[1])
    grid = [(Q(a, 2), Q(b, 2)) for a in range(-6, 7) for b in range(-6, 7)]
    # up to the factor i the coefficients of ψ and ψ̃ in δ(A + cφ) are 1 + ct and t − c
    kept = [(c, t) for c in grid for t in grid if plus((1, 0), times(c, t)) == (0, 0) and plus(t, (-c[0], -c[1])) == (0, 0)]
    assert sorted(kept) == [((0, -1), (0, -1)), ((0, 1), (0, 1))]
    for c, t in kept: assert plus(times(t, t), (1, 0)) == (0, 0)                       # the denominator t² + 1 of Ψ vanishes
    assert not [c for c, t in kept if t == (1, 0)]
