"""Exact examples for the packet R06, foundations and geometry.

Each function belongs to the review in its name. It recomputes a Check or a corrected sentence
and shows that a tempting wrong version fails. Finite computations only. They prove nothing about
infinite cases beyond the argument given in the review.
"""


def k01_1():
    """Discrete topology is left adjoint and indiscrete topology right adjoint to the underlying set, and
    discrete is not right adjoint."""
    from itertools import product
    def tops(n):                                    # all topologies on {0..n-1}, opens as bitmasks
        F=(1<<n)-1; mid=range(1,F); out=[]
        for r in range(1<<len(mid)):
            T={0,F}|{m for i,m in enumerate(mid) if r>>i&1}
            if all(a&b in T and a|b in T for a in T for b in T): out.append(T)
        return out
    def cont(n,S,m,T):                              # number of continuous maps (n,S) -> (m,T)
        pre=lambda f,o: sum(1<<i for i in range(n) if o>>f[i]&1)
        return sum(all(pre(f,o) in S for o in T) for f in product(range(m),repeat=n))
    disc=lambda n: set(range(1<<n)); ind=lambda n: {0,(1<<n)-1}
    X=[(n,T) for n in range(4) for T in tops(n)]
    assert len(X)==1+1+4+29                         # the empty space is included
    for n,T in X:
        for s in range(4):
            assert cont(s,disc(s),n,T)==n**s        # Top(Disc S, X) = Set(S, UX)
            assert cont(n,T,s,ind(s))==s**n         # Top(X, Ind S) = Set(UX, S)
    # tempting wrong side: Top(X, Disc S) = Set(UX, S), that is U left adjoint to Disc
    fails=[(n,T) for n,T in X if cont(n,T,2,disc(2))!=2**n]
    assert (2,{0,3}) in fails and (2,{0,1,3}) in fails   # indiscrete pair, Sierpinski pair
    assert len(fails)==31 and all(T!=disc(n) for n,T in fails)   # exactly the spaces that are not discrete


def k04_1():
    """A continuous bijection of finite spaces that is no homeomorphism, and the Hausdorff target that
    forbids it."""
    from itertools import permutations, combinations
    def spaces(n):                                  # all topologies on n points, the discrete and the indiscrete one
        sub=[frozenset(c) for r in range(n+1) for c in combinations(range(n),r)]; out=[]
        for r in range(1<<(len(sub)-2)):
            T=frozenset({sub[0],sub[-1]}|{s for i,s in enumerate(sub[1:-1]) if r>>i&1})
            if all(a&b in T and a|b in T for a in T for b in T): out.append(T)
        return out,frozenset(sub),frozenset({sub[0],sub[-1]})
    cont=lambda f,S,T: all(frozenset(x for x in range(len(f)) if f[x] in V) in S for V in T)
    inv=lambda f: tuple(f.index(y) for y in range(len(f)))
    def haus(n,T): return all(any(x in U and y in V and not U&V for U in T for V in T) for x,y in permutations(range(n),2))
    _,disc,ind=spaces(2)
    for f in permutations(range(2)):                # K04: both bijections of the pair
        assert not cont(f,ind,disc) and cont(inv(f),disc,ind)
    for n in (2,3):
        T,disc,ind=spaces(n); H={S for S in T if haus(n,S)}
        bad={(S,R) for S in T for R in T for f in permutations(range(n)) if cont(f,S,R) and not cont(inv(f),R,S)}
        assert (disc,ind) in bad                    # "a continuous bijection is a homeomorphism" fails
        assert not any(R in H for S,R in bad)       # with a Hausdorff target it holds on finite spaces
        assert any(S in H for S,R in bad)           # a Hausdorff source does not help


def k05_1():
    """Six graph maps and nine simplicial maps from an edge to the triangle, and the filled triangle has the
    same edges and no loop."""
    from itertools import combinations, product
    from fractions import Fraction
    def rank(M):
        M=[list(map(Fraction,r)) for r in M]; r=0
        for c in range(len(M[0]) if M else 0):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            for i in range(r+1,len(M)):
                q=M[i][c]/M[r][c]; M[i]=[a-q*b for a,b in zip(M[i],M[r])]
            r+=1
        return r
    V=range(3); A=[[int(i!=j) for j in V] for i in V]                       # the triangle graph
    E={frozenset(e) for e in combinations(V,2)}; F=E|{frozenset([v]) for v in V}
    graph=[f for f in product(V,repeat=2) if frozenset(f) in E]              # maps from one edge to the graph
    simplicial=[f for f in product(V,repeat=2) if frozenset(f) in F]         # maps of the associated complexes
    assert len(graph)==sum(A[i][j]*A[j][i] for i in V for j in V)==2*len(E)  # ordered adjacent pairs, trace of A^2
    assert len(simplicial)==9!=len(graph)           # "every simplicial map is a graph map" fails: 3 maps collapse the edge
    def betti(filled):
        S=[list(combinations(V,k)) for k in (1,2)]+[list(combinations(V,3)) if filled else []]
        d=[[[sum((-1)**j*(s[:j]+s[j+1:]==t) for j in range(k+1)) for t in S[k-1]] for s in S[k]] for k in (1,2)]
        r=[0,rank(d[0]),rank(d[1]),0]; return [len(S[k])-r[k]-r[k+1] for k in range(3)]
    assert betti(False)==[1,1,0]                    # circle
    assert betti(True)==[1,0,0]                     # disk, although vertices and edges are the same


def k06_1():
    """Weakly increasing lists on faces form a simplicial set (Δ[2] and its boundary in K07), functorial for
    exactly the weakly increasing vertex maps."""
    from itertools import product, combinations
    full={frozenset(c) for r in range(4) for c in combinations(range(3),r)}  # all subsets of three vertices
    proper=full-{frozenset(range(3))}
    def X(K,n): return {l for l in product(range(3),repeat=n+1) if list(l)==sorted(l) and frozenset(l) in K}
    d=lambda i,l: l[:i]+l[i+1:]                     # face
    s=lambda i,l: l[:i+1]+l[i:]                     # degeneracy
    for K,dim in ((proper,1),(full,2)):
        assert max(map(len,K))-1==dim
        for n in range(4):
            if n: assert all(d(i,l) in X(K,n-1) for l in X(K,n) for i in range(n+1))
            assert all(s(i,l) in X(K,n+1) for l in X(K,n) for i in range(n+1))
            deg={s(i,l) for l in X(K,n-1) for i in range(n)} if n else set()
            assert len(X(K,n)-deg)==sum(len(f)==n+1 for f in K)   # nondegenerate simplices are the nonempty faces
    assert len(X(proper,2))==9 and frozenset(range(3)) not in proper   # degree 2 is not empty, all 9 are degenerate
    # a vertex map acts on the ordered simplicial set iff it is weakly increasing
    maps=list(product(range(3),repeat=3))           # every vertex map of the full triangle is simplicial
    acts={f for f in maps if all(tuple(f[v] for v in l) in X(full,n) for n in range(3) for l in X(full,n))}
    assert acts=={f for f in maps if f[0]<=f[1]<=f[2]} and len(acts)==10
    assert (1,0,2) not in acts                      # "functorial for all simplicial maps" fails already for a symmetry


def k08_1():
    """The boundary of the cubical square has twelve 2-cubes, all degenerate, and the product of two 1-cubes
    is not the square."""
    from itertools import product
    C=('0','1')
    def cubes(m,n):                                 # maps of m-cube to n-cube: constants, or coordinates 0..m-1 in increasing order
        ok=lambda w: (v:=[a for a in w if a not in C])==sorted(set(v))
        return {w for w in product(C+tuple(range(m)),repeat=n) if ok(w)}
    face=lambda w,i,e: tuple(a if a in C or a<i else e if a==i else a-1 for a in w)   # insert e at i
    up=lambda w,i: tuple(a if a in C or a<i else a+1 for a in w)                      # delete i
    sq=[cubes(m,2) for m in range(4)]
    bd=[{w for w in c if set(w)&set(C)} for c in sq]           # some coordinate constant: the four edges
    nd=lambda X: [len(X[m]-({up(w,i) for w in X[m-1] for i in range(m)} if m else set())) for m in range(4)]
    for X in (sq,bd):                                          # both are closed under faces and degeneracies
        for m in range(1,4):
            assert all(face(w,i,e) in X[m-1] for w in X[m] for i in range(m) for e in C)
            assert all(up(w,i) in X[m] for w in X[m-1] for i in range(m))
    assert nd(sq)==[4,4,1,0]
    assert nd(bd)==[4,4,0,0]                                   # no nondegenerate 2-cube in the boundary
    assert len(bd[2])==12 and sq[2]-bd[2]=={(0,1)}             # "no 2-cube" is false, 12 degenerate ones exist
    I=[cubes(m,1) for m in range(4)]                           # degreewise product of two 1-cubes
    P=[{a+b for a in I[m] for b in I[m]} for m in range(4)]
    assert nd(P)==[4,5,2,0]!=nd(sq)                            # "the product of two intervals is the square" fails


def k09_1():
    """Two cell structures on one circle have the same homology, the identity is cellular one way only, and
    the shortcut for regular complexes fails."""
    from fractions import Fraction as Q
    def rank2(M):                                   # rank over the field with two elements
        M=[r[:] for r in M]; r=0
        for c in range(len(M[0])):
            p=next((i for i in range(r,len(M)) if M[i][c]),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            for i in range(len(M)):
                if i!=r and M[i][c]: M[i]=[a^b for a,b in zip(M[i],M[r])]
            r+=1
        return r
    def circle(*V): return list(V),[(V[i],V[(i+1)%len(V)]) for i in range(len(V))]   # arcs of R/Z between the vertices
    def betti(V,E,entry):
        r=rank2([[entry(v,e) for v in V] for e in E]); return len(V)-r,len(E)-r
    degree=lambda v,e: ((v==e[0])+(v==e[1]))%2      # cellular boundary mod 2 counts both ends
    closure=lambda v,e: int(v in e)                 # shortcut valid for regular complexes only
    one=circle(Q(0)); three=circle(Q(0),Q(1,3),Q(2,3))
    regular=lambda V,E: all(a!=b for a,b in E)
    assert regular(*three) and not regular(*one)
    assert betti(*one,degree)==betti(*three,degree)==(1,1)     # one space, one homology
    assert (len(one[0]),len(one[1]))!=(len(three[0]),len(three[1]))   # two cell structures
    assert betti(*three,closure)==(1,1) and betti(*one,closure)==(0,0)  # the regular shortcut loses the circle
    assert set(one[0])<=set(three[0]) and not set(three[0])<=set(one[0])  # the identity is cellular one way only
    assert betti([0,1],[(0,1)],degree)==(1,0)       # homotopy type is coarser still: an interval counts as a point


def k14_1():
    """Coxeter complexes of S₃ and S₄: empty face, dimension, two-chamber panels wW_s, hexagon and sphere."""
    from itertools import combinations
    def mul(a, b): return tuple(a[i] for i in b)
    def swap(n, i): p = list(range(n)); p[i], p[i+1] = p[i+1], p[i]; return tuple(p)
    def span(gens, n):
        G = new = {tuple(range(n))}
        while new:
            new = {mul(g, s) for g in new for s in gens} - G; G = G | new
        return G
    for n in (3, 4):                                   # W = S_3 (type A2) and S_4 (type A3)
        S = [swap(n, i) for i in range(n-1)]; W = span(S, n); r = len(S); cotype = {}
        for k in range(r+1):
            for J in combinations(range(r), k):
                P = span([S[j] for j in J], n)
                for w in W: cotype[frozenset(mul(w, p) for p in P)] = J
        dim = {c: r-len(J)-1 for c, J in cotype.items()}
        assert [c for c in dim if dim[c] == -1] == [frozenset(W)]      # W is the empty face
        assert max(dim.values()) == r-1                                # dimension card(S)-1
        assert all(sum(w in c for c in cotype) == 2**r for w in W)     # chambers are simplices
        assert all(cotype[frozenset((w, mul(w, S[s])))] == (s,) for w in W for s in range(r))
        assert sum((-1)**d for d in dim.values() if d >= 0) == 1+(-1)**(r-1)   # finite W: a sphere
        if n == 3: assert (len(W), list(dim.values()).count(0)) == (6, 6)      # the hexagon
        # with left cosets the neighbor of w across an s-panel is ws, taking sw instead fails
        assert not all(cotype.get(frozenset((w, mul(S[s], w)))) == (s,) for w in W for s in range(r))


def k15_1():
    """A relation-preserving permutation is an automorphism for finite chamber sets and can fail to be one
    for infinite sets."""
    from itertools import permutations, product
    def preserves(f, rel, X): return all(rel(f(x), f(y)) for x in X for y in X if rel(x, y))
    # finite chamber set, one type: a permutation that preserves the relation also reflects it
    C = range(4)
    for cls in product(C, repeat=4):
        rel = lambda x, y: cls[x] == cls[y]
        for p in permutations(C):
            if preserves(p.__getitem__, rel, C): assert preserves(p.index, rel, C)
    # infinite chamber set {(n,0),(n,1) : n in Z}: (n,0) ~ (n,1) exactly for n >= 0
    rel = lambda x, y: x == y or (x[0] == y[0] and x[0] >= 0)
    shift = lambda x: (x[0]+1, x[1])
    back = lambda x: (x[0]-1, x[1])
    X = [(n, e) for n in range(-9, 10) for e in (0, 1)]      # window around the only critical place n = 0
    assert preserves(shift, rel, X)                          # a bijective chamber map
    assert not preserves(back, rel, X)                       # its inverse is no chamber map


def k17_1():
    """Three atoms give eight elements only in a finite Boolean algebra."""
    from itertools import combinations, product
    def powerset(E): E = list(E); return [frozenset(c) for k in range(len(E)+1) for c in combinations(E, k)]
    # a finite algebra with three atoms: eight elements, three ultrafilters
    P = powerset(range(3)); top = frozenset(range(3))
    ultra = [set(U) for U in powerset(P) if all((x in U) != (top-x in U) for x in P)
             and all((x & y in U) == (x in U and y in U) for x in P for y in P)]
    assert len(P) == 8 and len(ultra) == 3
    assert all(x == frozenset(i for i in range(3) if {i} <= x) for x in P)
    # P(3) x clopens of the Cantor set, a clopen given by binary words of length n
    def algebra(n): return [(s, c) for s in P for c in powerset(product((0, 1), repeat=n))]
    def refine(x): return (x[0], frozenset(w+(b,) for w in x[1] for b in (0, 1)))
    def below(x, A): return sum(y[0] <= x[0] and y[1] <= x[1] for y in A)   # an atom has 2 elements below it
    A1, A2 = algebra(1), algebra(2)
    atoms = [x for x in A1 if below(refine(x), A2) == 2]
    assert atoms == [(frozenset({i}), frozenset()) for i in range(3)]       # still exactly three atoms
    assert not len(A1) == 8 and len(A2) > len(A1)                           # but more than eight elements


def k18_1():
    """Heyting implication as an adjoint on the opens of S01, and its absence on M₃."""
    from itertools import product
    def imp(E, le, a, b):
        # greatest c with (c and a) <= b, or None. In a lattice c∧a <= b iff every d below c and a is below b
        C = [c for c in E if all(le(d, b) for d in E if le(d, c) and le(d, a))]
        return next((c for c in C if all(le(d, c) for d in C)), None)
    # opens of S01: the nonzero orbit n is open, the zero orbit z is closed
    X = frozenset('nz'); O = [frozenset(), frozenset('n'), X]; le = lambda a, b: a <= b
    interior = lambda A: max((U for U in O if U <= A), key=len)
    for a, b in product(O, O): assert imp(O, le, a, b) == interior((X-a) | b)
    bottom, a, top = O
    neg = imp(O, le, a, bottom)
    assert neg == bottom and neg | a == a != top                     # excluded middle fails
    assert any((X-a) | b not in O for a, b in product(O, O))         # the formula needs the interior
    # M3 is a bounded lattice but not distributive, and the adjoint does not exist
    M3 = '0xyz1'; leM = lambda a, b: a == b or a == '0' or b == '1'
    assert imp(M3, leM, 'x', '0') is None


def k19_1():
    """M₃ is modular and not distributive, N₅ is not modular, and the law needs x ≤ z."""
    from itertools import product
    def lattice(E, le):
        low = lambda a, b: [c for c in E if le(c, a) and le(c, b)]
        upp = lambda a, b: [c for c in E if le(a, c) and le(b, c)]
        meet = {(a, b): next(c for c in low(a, b) if all(le(d, c) for d in low(a, b))) for a in E for b in E}
        join = {(a, b): next(c for c in upp(a, b) if all(le(c, d) for d in upp(a, b))) for a in E for b in E}
        return E, le, meet, join
    def law(L, need=True):                    # x v (y ^ z) = (x v y) ^ z, for x <= z when need is True
        E, le, m, j = L
        return all(j[x, m[y, z]] == m[j[x, y], z] for x, y, z in product(E, repeat=3) if le(x, z) or not need)
    def distributive(L):
        E, le, m, j = L
        return all(m[x, j[y, z]] == j[m[x, y], m[x, z]] for x, y, z in product(E, repeat=3))
    V = list(product((0, 1), repeat=2)); o = V[0]        # M3 = subspaces of the plane over F_2
    M3 = lattice([frozenset({o})] + [frozenset({o, v}) for v in V[1:]] + [frozenset(V)], lambda a, b: a <= b)
    up = {'0': '0abc1', 'a': 'ac1', 'b': 'b1', 'c': 'c1', '1': '1'}
    N5 = lattice('0abc1', lambda x, y: y in up[x])       # 0 < a < c < 1 and 0 < b < 1
    assert law(M3) and not distributive(M3)
    assert not law(N5) and (N5[3]['a', N5[2]['b', 'c']], N5[2][N5[3]['a', 'b'], 'c']) == ('a', 'c')
    assert not law(M3, need=False)                       # dropping x <= z breaks the law


def k21_1():
    """The normalized dimension function is unique on the irreducible M₃ and not on the reducible square."""
    from fractions import Fraction as F
    from itertools import product
    def lattice(E, le):
        low = lambda a, b: [c for c in E if le(c, a) and le(c, b)]
        upp = lambda a, b: [c for c in E if le(a, c) and le(b, c)]
        meet = {(a, b): next(c for c in low(a, b) if all(le(d, c) for d in low(a, b))) for a in E for b in E}
        join = {(a, b): next(c for c in upp(a, b) if all(le(c, d) for d in upp(a, b))) for a in E for b in E}
        return meet, join
    def dimension_functions(atoms, N=12):                # values in (1/N)Z on 0 < atoms < 1
        E = '0' + atoms + '1'; le = lambda a, b: a == b or a == '0' or b == '1'; meet, join = lattice(E, le)
        out = []
        for v in product(range(N+1), repeat=len(atoms)):
            D = dict(zip(E, (0, *v, N)))
            if all(D[a]+D[b] == D[join[a, b]]+D[meet[a, b]] for a in E for b in E) and \
               all(D[a] < D[b] for a in E for b in E if a != b and le(a, b)):
                out.append({F(D[x], N) for x in E})
        return out
    # irreducible: the subspaces of the plane over F_2 (three atoms), range {0, 1/2, 1} and no choice
    assert dimension_functions('xyz') == [{F(0), F(1, 2), F(1)}]
    # reducible: the power set of two points is complete, complemented, modular and continuous as well
    assert len(dimension_functions('xy')) == 11          # D(x) = t is free, so uniqueness fails


def p07_1():
    """Separation ladder and soberness on all 29 topologies of three points."""
    # All topologies on {0,1,2}: opens are bitmasks 0..7.
    N, full = range(3), 7
    def closed_under(F): return all(u | v in F and u & v in F for u in F for v in F)
    T = [F for b in range(64) for F in [{0, full} | {s for s in range(1, 7) if b >> s - 1 & 1}] if closed_under(F)]
    pairs = [(x, y) for x in N for y in N if x != y]
    has = lambda u, x: u >> x & 1
    def T0(F): return all(any(has(u, x) != has(u, y) for u in F) for x, y in pairs)
    def T1(F): return all(any(has(u, x) and not has(u, y) for u in F) for x, y in pairs)
    def T2(F): return all(any(has(u, x) and has(v, y) and not u & v for u in F for v in F) for x, y in pairs)
    def cl(F, x):                                  # closure of {x}
        return min((full ^ u for u in F if not has(u, x)), key=lambda c: bin(c).count("1"))
    def irreducible(F, Z): return Z and all(u & v & Z for u in F for v in F if u & Z and v & Z)
    def sober(F): return all([cl(F, x) for x in N].count(full ^ u) == 1 for u in F if irreducible(F, full ^ u))
    assert (len(T), sum(map(T0, T)), sum(map(T2, T))) == (29, 19, 1)
    assert all(T1(F) for F in T if T2(F)) and all(T0(F) for F in T if T1(F))
    assert all(sober(F) for F in T if T2(F)) and all(T0(F) for F in T if sober(F))
    # Tempting wrong versions: T0 implies T1, sober implies T1, sober implies T2.
    assert sum(T0(F) and not T1(F) for F in T) == 18
    assert not all(T1(F) for F in T if sober(F)) and not all(T2(F) for F in T if sober(F))


def p02_1():
    """Maps to Hausdorff spaces identify inseparable pairs, and sometimes separated ones."""
    from itertools import product
    # A finite space has finite, hence discrete, images in Hausdorff spaces, so discrete targets suffice.
    N, full = range(3), 7
    def closed_under(F): return all(u | v in F and u & v in F for u in F for v in F)
    T = [F for b in range(64) for F in [{0, full} | {s for s in range(1, 7) if b >> s - 1 & 1}] if closed_under(F)]
    def separated(F, x, y): return any(u >> x & 1 and v >> y & 1 and not u & v for u in F for v in F)
    def maps(F):                                   # continuous maps to the discrete set {0,1,2}
        return [f for f in product(N, repeat=3) if all(sum(1 << i for i in N if f[i] == y) in F for y in N)]
    def glued(F, x, y): return all(f[x] == f[y] for f in maps(F))
    pairs = [(x, y) for x in N for y in range(x)]
    assert len(T) == 29
    assert all(glued(F, x, y) for F in T for x, y in pairs if not separated(F, x, y))
    # Tempting wrong version: maps to Hausdorff spaces identify inseparable pairs only.
    wrong = [(F, x, y) for F in T for x, y in pairs if separated(F, x, y) and glued(F, x, y)]
    assert ({0, 1, 2, 3, 7}, 1, 0) in wrong        # two open points, both inseparable from the third
    # Inseparable does not mean equal neighborhoods either.
    assert any(not separated(F, x, y) and any((u >> x ^ u >> y) & 1 for u in F) for F in T for x, y in pairs)


def p04_1():
    """Cofinite topology: meeting opens need an infinite set, continuity is read on closed fibers."""
    from itertools import combinations, product
    def subsets(n): return [frozenset(c) for k in range(n + 1) for c in combinations(range(n), k)]
    # Nonempty opens of the cofinite topology on N = {0,1,2,...}, coded by their finite complements.
    C = subsets(6)
    def common(F, G): return next(n for n in range(len(F | G) + 1) if n not in F | G)
    assert all(common(F, G) not in F | G for F in C for G in C)          # any two nonempty opens meet
    assert all(frozenset({y}) in C for y in range(6))                    # N minus a point is open, so T1
    # Tempting wrong version: the same rule makes nonempty opens meet on a finite set. There it is discrete.
    X = frozenset(range(4)); opens = [X - F for F in subsets(4)]
    assert len(opens) == 2 ** 4 and any(U and V and not U & V for U in opens for V in opens)
    # Maps into a cofinite space are continuous exactly when all point fibers are closed (all 29 sources on 3 points).
    def closed_under(F): return all(u | v in F and u & v in F for u in F for v in F)
    T = [F for b in range(64) for F in [{0, 7} | {s for s in range(1, 7) if b >> s - 1 & 1}] if closed_under(F)]
    def pre(f, V): return sum(1 << i for i in range(3) if f[i] in V)
    def continuous(f, F, target): return all(pre(f, V) in F for V in target)
    def fibers_closed(f, F, m): return all(7 ^ pre(f, {y}) in F for y in range(m))
    cofinite = [frozenset(range(3)) - A for A in subsets(3)]
    assert len(T) == 29
    assert all(continuous(f, F, cofinite) == fibers_closed(f, F, 3) for F in T for f in product(range(3), repeat=3))
    # Wrong for other targets: a map into the pair with opens {}, {1}, {0,1} can be continuous with a nonclosed fiber.
    sierpinski = [set(), {1}, {0, 1}]
    assert any(continuous(f, F, sierpinski) and not fibers_closed(f, F, 2) for F in T for f in product(range(2), repeat=3))


def p12_1():
    """Maps to Sierpiński space are the opens and separate points exactly for T₀ spaces."""
    from itertools import product
    N, full = range(3), 7
    def closed_under(F): return all(u | v in F and u & v in F for u in F for v in F)
    T = [F for b in range(64) for F in [{0, full} | {s for s in range(1, 7) if b >> s - 1 & 1}] if closed_under(F)]
    SIGMA, DISCRETE = [set(), {1}, {0, 1}], [set(), {0}, {1}, {0, 1}]
    def pre(f, V): return sum(1 << i for i in N if f[i] in V)
    def maps(F, target): return [f for f in product((0, 1), repeat=3) if all(pre(f, V) in F for V in target)]
    def separate(M): return all(any(f[x] != f[y] for f in M) for x in N for y in range(x))
    def T0(F): return all(any((u >> x ^ u >> y) & 1 for u in F) for x in N for y in range(x))
    assert len(T) == 29
    for F in T:                                    # pulling back the open point gives every open exactly once
        assert sorted(pre(f, {1}) for f in maps(F, SIGMA)) == sorted(F)
        assert separate(maps(F, SIGMA)) == T0(F)   # these maps separate points exactly for T0 spaces
    # Tempting wrong versions: exchange the two labels, or use a Hausdorff pair as target.
    def swap(f): return tuple(1 - v for v in f)
    assert any(swap(f) not in maps(F, SIGMA) for F in T for f in maps(F, SIGMA))
    for F in T:                                    # a discrete pair sees only the subsets that are open and closed
        assert sorted(pre(f, {1}) for f in maps(F, DISCRETE)) == sorted(u for u in F if full ^ u in F)
    assert any(len(maps(F, DISCRETE)) < len(F) for F in T)
    assert any(T0(F) and not separate(maps(F, DISCRETE)) for F in T)


def p13_1():
    """Line with two origins on rational points: Hausdorff charts, one inseparable pair, two limits."""
    from fractions import Fraction as Q
    from itertools import combinations
    # Points (x, s) over x in Q. The label s in {0, 1} matters only at x = 0, elsewhere it is 0.
    def nbhd(p, r):                                # basic open: interval around x, missing zero unless x = 0
        x = p[0]
        if x: r = min(r, abs(x))
        return x - r, x + r
    def common(p, q, r):                           # a nonzero point in both basic opens of radius r, or None
        (a, b), (c, d) = nbhd(p, r), nbhd(q, r)
        lo, hi = max(a, c), min(b, d)
        if lo >= hi: return None
        m = (lo + hi) / 2
        return m or hi / 2
    P = [(Q(k, 4), 0) for k in range(-8, 9)] + [(Q(0), 1)]
    radii = [Q(1, n) for n in (1, 2, 3, 8, 64, 1000)]
    def inseparable(S): return [(p, q) for p, q in combinations(S, 2) if all(common(p, q, r) is not None for r in radii)]
    # Each chart omits one origin and is Hausdorff. This is local Hausdorffness, and T1 follows.
    assert all(inseparable([p for p in P if p != (0, s)]) == [] for s in (0, 1))
    # The origins are the only inseparable pair, so local Hausdorffness does not give the global property.
    assert inseparable(P) == [((Q(0), 0), (Q(0), 1))]
    # Limits are not unique: 1/n enters every basic neighborhood of both origins.
    assert all(nbhd((Q(0), s), r)[0] < Q(1, 1 + int(1 / r)) < nbhd((Q(0), s), r)[1] for s in (0, 1) for r in radii)


def p14_1():
    """Stalk equals fiber for a local homeomorphism only, and a local homeomorphism need not be a covering."""
    from itertools import product
    # Spaces E with 3 points over the Sierpinski base: point 1 is open, the least open around 0 is {0,1}.
    N, full = range(3), 7
    def closed_under(F): return all(u | v in F and u & v in F for u in F for v in F)
    T = [F for b in range(64) for F in [{0, full} | {s for s in range(1, 7) if b >> s - 1 & 1}] if closed_under(F)]
    def least(F, e):                               # least open around e
        m = full
        for u in F: m &= u if u >> e & 1 else full
        return [i for i in N if m >> i & 1]
    def continuous(F, p): return sum(1 << i for i in N if p[i] == 1) in F
    def etale(F, p): return all(sorted(p[i] for i in least(F, e)) == ([1] if p[e] else [0, 1]) for e in N)
    def fiber(p, x): return [e for e in N if p[e] == x]
    def sections(F, p): return [(a, b) for a in fiber(p, 0) for b in fiber(p, 1) if b in least(F, a)]
    over = [(F, p) for F in T for p in product((0, 1), repeat=3) if continuous(F, p)]
    local = [(F, p) for F, p in over if etale(F, p)]
    # Evaluation at 0 is a bijection from sections over the least open around 0 (the stalk) to the fiber.
    assert local and all([a for a, b in sections(F, p)] == fiber(p, 0) for F, p in local)
    # Tempting wrong versions: any continuous map will do, or every local homeomorphism is a covering map.
    assert any([a for a, b in sections(F, p)] != fiber(p, 0) for F, p in over if not etale(F, p))
    doubled = ({0, 4, 5, 6, 7}, (0, 0, 1))         # two points over 0, one over 1
    assert doubled in local and len(sections(*doubled)) == 2


def p09_1():
    """x ≤ y iff x ∈ cl{y} on all preorders with three points, and sheaves restrict upward."""
    from itertools import combinations, product
    # every preorder on three points, x <= y coded as the pair (x,y), opens = upper sets
    P = range(3); S = [frozenset(c) for r in range(4) for c in combinations(P, r)]
    off = [(a, b) for a in P for b in P if a != b]
    n = swapped = against = 0
    for bits in product((0, 1), repeat=6):
        le = {(a, a) for a in P} | {p for p, b in zip(off, bits) if b}
        if any(b == c and (a, d) not in le for a, b in le for c, d in le): continue
        n += 1
        opens = [U for U in S if all(y in U for x, y in le if x in U)]
        closure = {y: {x for x in P if all(y in U for U in opens if x in U)} for y in P}
        least = {x: frozenset.intersection(*[U for U in opens if x in U]) for x in P}
        # P09: x <= y iff x lies in the closure of {y}, and the smallest open around x is its up-set
        assert all(((x, y) in le) == (x in closure[y]) for x in P for y in P)
        assert all(least[x] == {y for y in P if (x, y) in le} for x in P)
        # the sheaf represented by an open W has one section on least[x] iff least[x] <= W, else none
        stalk = {(W, x): int(least[x] <= W) for W in opens for x in P}
        assert all(stalk[W, x] <= stalk[W, y] for W in opens for x, y in le)     # maps F(up x) -> F(up y)
        against += any(stalk[W, y] > stalk[W, x] for W in opens for x, y in le)  # no map F(up y) -> F(up x)
        swapped += all(((x, y) in le) == (y in closure[x]) for x in P for y in P)
    assert n == 29                        # all topologies on three points
    assert swapped == 5 and against == 24 # the opposite convention survives only for equivalence relations


def p21_1():
    """Opens are left adjoint to points on all spaces with at most two points."""
    from itertools import product
    fs = frozenset; e = fs()
    # opens of every space with at most two points up to homeomorphism: empty, point, indiscrete, Sierpinski, discrete pair
    O = [{e}, {e, fs('a')}, {e, fs('ab')}, {e, fs('a'), fs('ab')}, {e, fs('a'), fs('b'), fs('ab')}]
    def top(L): return fs().union(*L)
    def functions(X, Y): X = list(X); return [dict(zip(X, v)) for v in product(Y, repeat=len(X))]
    def cont(X, TX, Y, TY): return [f for f in functions(X, Y) if all(fs(x for x in X if f[x] in U) in TX for U in TY)]
    def frame_maps(L, M):
        return [f for f in functions(L, M) if f[e] == e and f[top(L)] == top(M)
                and all(f[a & b] == f[a] & f[b] and f[a | b] == f[a] | f[b] for a in L for b in L)]
    def pt(L):                    # points of a frame: frame maps to 2, written as the set of opens sent to 1
        points = [fs(a for a in L if p[a]) for p in frame_maps(L, {e, fs('*')})]
        return points, {fs(p for p in points if a in p) for a in L}
    graphs = lambda F: {fs(f.items()) for f in F}
    for T in O:
        for L in O:
            maps, homs = cont(top(T), T, *pt(L)), frame_maps(L, T)
            transposed = [{x: fs(a for a in L if x in h[a]) for x in top(T)} for h in homs]
            assert graphs(maps) == graphs(transposed) and len(maps) == len(homs)   # Top(X, pt L) = Frm(L, opens of X)
    # so opens are left adjoint to points. The other order fails: Top(pt L, X) against Frm(opens of X, L)
    wrong = [(len(cont(*pt(L), top(T), T)), len(frame_maps(T, L))) for T in O for L in O]
    assert any(m != h for m, h in wrong) and wrong[2 * 5 + 1] == (2, 1)            # X the indiscrete pair, L the frame 2
    # an indiscrete pair and a singleton have the same frame and the same single point
    assert len(pt(O[2])[0]) == len(pt(O[1])[0]) == 1 and len(top(O[2])) == 2 == len(pt(O[4])[0])


def p23_1():
    """Every basis of a finite space presents the full frame of opens, a subbasis does not."""
    from itertools import combinations
    fs = frozenset; e = fs(); X = fs(range(3))
    def union(F): return fs().union(*F)
    def families(S): return [c for r in range(len(S) + 1) for c in combinations(S, r)]
    S = [fs(c) for r in range(4) for c in combinations(range(3), r)]
    tops = [set(T) for T in families(S) if e in T and X in T and all(a & b in T and a | b in T for a in T for b in T)]
    assert len(tops) == 29
    bases = other = 0
    for T in tops:
        for B in families(sorted(T, key=sorted)):
            # a covered by U means a <= union(U); saturation j(U) = {a in B : a <= union(U)}
            fixed = {fs(a for a in B if a <= union(U)) for U in families(B)}
            if all(union(b for b in B if b <= W) == W for W in T):       # B is a basis
                bases += 1
                assert len(fixed) == len(T) and {union(s) for s in fixed} == T
                assert all(s & t in fixed and union(s & t) == union(s) & union(t) for s in fixed for t in fixed)
            else:                                                        # any other family misses an open
                other += 1
                assert {union(s) for s in fixed} != T
    assert bases > len(tops) and other > 0      # many bases per topology, one frame each
    B = [fs({0, 1}), fs({1, 2}), X]             # a subbasis of the topology with the extra open {1}
    fixed = {fs(a for a in B if a <= union(U)) for U in families(B)}
    assert len(fixed) == 4 != 5                 # basis cannot be weakened to subbasis


def p24_1():
    """Removing a point of the Cantor space leaves a noncompact open unless the point is isolated."""
    # points of the Cantor space as functions n -> bit, x|n = first n bits
    zero = lambda i: 0
    spike = lambda k: (lambda i: int(i == k))          # 0^k 1 0 0 0 ...
    step = lambda k: (lambda i: int(i >= k))           # 0^k 1 1 1 1 ...
    pre = lambda x, n: tuple(x(i) for i in range(n))
    cyl = lambda k: (0,) * k + (1,)                    # cylinder of words starting 0^k 1
    N = 40
    def covered(x, m): return any(pre(x, k + 1) == cyl(k) for k in range(m))
    # U = all points except zero is the union of the cylinders cyl(k), and no finite number of them suffices
    assert all(covered(spike(k), k + 1) for k in range(N))
    assert not any(covered(spike(m), m) for m in range(N))
    # so the map to S01 classifying U is not spectral: no prefix length decides membership in U
    def decides(X, p, n): return all((pre(x, n) != pre(p, n)) for x in X if pre(x, N) != pre(p, N))
    cantor = [zero] + [spike(k) for k in range(N)]
    assert not any(decides(cantor, zero, n) for n in range(N))
    # with an isolated point the claim fails: in {0^k 1 1 1 ...} with its limit zero, the point 1 1 1 ... is decided
    # by one bit, its complement is the clopen set with first bit 0, hence compact, and the map to S01 is spectral
    sequence = [zero] + [step(k) for k in range(N)]
    assert decides(sequence, step(0), 1)
    assert not any(decides(sequence, zero, n) for n in range(N))   # the limit point is not isolated


def p15_1():
    """Cantor space and middle-thirds set: same prefixes, separate metric data."""
    from fractions import Fraction as Q
    from itertools import product, permutations
    W = lambda n: list(product((0, 1), repeat=n))                          # addresses in lexicographic order
    def left(w, r): return sum((1 - r) * r**i for i, b in enumerate(w) if b)
    # keep the two outer pieces of ratio r at every step: r = 1/3 is C02, r = 1/4 the second example in G08
    for r in (Q(1, 3), Q(1, 4)):
        for n in range(1, 9):
            ends = [left(w, r) for w in W(n)]
            assert all(b - a > r**n for a, b in zip(ends, ends[1:]))       # 2^n disjoint pieces of length r^n
    # both sets have the prefix tower of C01, so they are homeomorphic. The dimension needs the metric:
    # the squared cost (2^n (r^n)^s)^2 at s = 1/2 is (4r)^n, equal to 1 for r = 1/4 and unbounded for r = 1/3
    assert all((4 * Q(1, 4))**n == 1 for n in range(20)) and (4 * Q(1, 3))**20 > 300
    # swapping the first two bits is a homeomorphism whose first bit does not factor through the old first bit
    swap = lambda w: (w[1], w[0]) + w[2:]
    assert sorted(map(swap, W(5))) == W(5) and {(w[0], swap(w)[0]) for w in W(5)} == set(W(2))
    # it is no isometry of C02: only identity and reflection keep the distances of the four pieces at level 2
    p = [left(w, Q(1, 3)) for w in W(2)]
    keeps = lambda s: all(abs(p[s[i]] - p[s[j]]) == abs(p[i] - p[j]) for i in range(4) for j in range(4))
    assert [s for s in permutations(range(4)) if keeps(s)] == [(0, 1, 2, 3), (3, 2, 1, 0)]
    assert not keeps(tuple(W(2).index(swap(w)) for w in W(2)))
    # preserving every labeled prefix projection leaves the identity only
    same = [s for s in permutations(range(8)) if all(W(3)[s[i]][:n] == W(3)[i][:n] for i in range(8) for n in (1, 2, 3))]
    assert same == [tuple(range(8))]


def p20_1():
    """The positive integers are Cauchy for the arctan distance only, and two endpoints are missing."""
    from fractions import Fraction as Q
    # For the distance |arctan x - arctan y| use its tangent (x-y)/(1+xy), exact on rationals.
    def tangent(x, y): return Q(x - y) / (1 + Q(x) * y)
    R = range(1, 90)
    # positive integers: 0 < angle < pi/2 and tangent below 1/m, so the sequence is Cauchy for the arctan distance
    assert all(0 < tangent(n, m) < Q(1, m) for m in R for n in range(m + 1, 180))
    # it is not Cauchy for the usual distance, so Cauchy sequences are no topological invariant
    assert all(abs((n + 1) - n) == 1 for n in R)
    # no limit in R: from a point x > 0 the angle to n increases with n and its tangent passes 1/(2x)
    for x in (Q(1, 3), Q(2), Q(75)):
        far = [tangent(n, x) for n in (10**4, 10**6, 10**8)]
        assert far == sorted(far) and all(Q(1, 2) / x < t < 1 / x for t in far)
    # two endpoints: n and -n are at angle 2 arctan n > pi/2 for n > 1, which shows as a negative tangent
    assert all(1 + Q(n) * (-n) < 0 and tangent(n, -n) < 0 for n in R if n > 1)
    # one endpoint, as in the circle compactification, would need these angles to tend to zero: tangent below 1/n
    assert not any(0 <= tangent(n, -n) < Q(1, n) for n in R if n > 1)


def d01_1():
    """Homotopy type against homeomorphism type: collapses, cell counts and boundary circles."""
    from itertools import combinations
    def closure(F): return {frozenset(c) for f in F for k in range(1, len(f) + 1) for c in combinations(f, k)}
    def collapse(K):                   # elementary collapses are deformation retractions
        K = set(K)
        while True:
            free = next(((s, *up) for s in K for up in [[t for t in K if s < t]] if len(up) == 1), None)
            if free is None: return K
            K -= set(free)
    def circles(E):                    # number of components of a graph in which every vertex has degree 2
        V, n = {v for e in E for v in e}, 0
        assert V and all(sum(v in e for e in E) == 2 for v in V)
        while V:
            S, n = {min(V)}, n + 1
            while any(e & S and e - S for e in E): S |= {v for e in E if e & S for v in e}
            V -= S
        return n
    chi, dim = lambda K: sum((-1) ** (len(s) - 1) for s in K), lambda K: max(map(len, K)) - 1
    rim = lambda K: circles([e for e in K if len(e) == 2 and sum(e < t for t in K) == 1])
    interval = closure([(0, 1), (1, 2)])
    mobius = closure([(i, (i + 1) % 5, (i + 2) % 5) for i in range(5)])
    annulus = closure([t for i in range(3) for j in [(i + 1) % 3] for t in ((i, j, i + 3), (j, i + 3, j + 3))])
    assert len(collapse(interval)) == 1 == chi(interval) and dim(interval) == 1       # same type as a point, other dimension
    for K in (mobius, annulus):        # both collapse onto one circle
        assert circles([e for e in collapse(K) if len(e) == 2]) == 1 and dim(collapse(K)) == 1 and chi(K) == 0
    assert dim(mobius) == dim(annulus) and rim(mobius) == 1 and rim(annulus) == 2     # equal type, yet not homeomorphic


def d02_1():
    """Equal homology with different fundamental groups: torus and S¹ ∨ S¹ ∨ S²."""
    from itertools import permutations, product
    from math import gcd
    # one vertex, loops a and b, one 2-cell attached along a word (capital letter = inverse, empty word = sphere summand)
    torus, wedge, klein = "abAB", "", "abaB"
    def homology(word):                # cellular chains Z -> Z^2 -> Z with d1 = 0 and d2 = the exponent sums
        g = gcd(*(word.count(x) - word.count(x.upper()) for x in "ab"))
        return [(1, []), (2 - (g > 0), [g] if g > 1 else []), (1 - (g > 0), [])]          # (rank, torsion) in degrees 0, 1, 2
    S3 = list(permutations(range(3)))
    mul = lambda p, q: tuple(p[i] for i in q)
    inv = lambda p: tuple(sorted(range(3), key=p.__getitem__))
    def homs(word):                    # homomorphisms from the fundamental group <a, b | word> to S3
        n = 0
        for a, b in product(S3, repeat=2):
            g, img = (0, 1, 2), {"a": a, "b": b, "A": inv(a), "B": inv(b)}
            for x in word: g = mul(g, img[x])
            n += g == (0, 1, 2)
        return n
    assert homology(torus) == homology(wedge) == [(1, []), (2, []), (1, [])]              # Z, Z^2, Z for both
    assert homology(klein) == [(1, []), (1, [2]), (0, [])]                                # the attaching word matters
    assert homs(torus) == 18 and homs(wedge) == 36      # equal homology, different fundamental groups, so different types


def d03_1():
    """The cup product separates the torus from the wedge with the same groups."""
    from random import Random
    rnd, N = Random(5), 3
    V = [(i, j) for i in range(N) for j in range(N)]
    go = lambda v, a, b: ((v[0] + a) % N, (v[1] + b) % N)
    # torus: two ordered triangles per square with opposite signs. sphere: boundary of the tetrahedron, the S^2 summand of the wedge
    T = [(1, v, go(v, 1, 0), go(v, 1, 1)) for v in V] + [(-1, v, go(v, 0, 1), go(v, 1, 1)) for v in V]
    S = [((-1) ** i, *(x for x in range(4) if x != i)) for i in range(4)]
    def boundary(Z):
        d = {}
        for c, u, v, w in Z:
            for s, e in ((c, (v, w)), (-c, (u, w)), (c, (u, v))): d[e] = d.get(e, 0) + s
        return set(d.values())
    assert boundary(T) == boundary(S) == {0}                       # both are integral 2-cycles
    coord = lambda k: lambda u, v: int(v[k] < u[k])                # pullback of the generator of H^1 of the k-th circle
    def moved(f, P):                                               # another representative of the same class
        h = {p: rnd.randint(-9, 9) for p in P}
        return lambda u, v: f(u, v) + h[v] - h[u]
    cup = lambda f, g, Z: sum(c * f(u, v) * g(v, w) for c, u, v, w in Z)
    for _ in range(40):
        a, b = moved(coord(0), V), moved(coord(1), V)
        assert all(f(u, v) + f(v, w) == f(u, w) for f in (a, b) for _, u, v, w in T)      # cocycles
        assert [cup(a, a, T), cup(a, b, T), cup(b, a, T), cup(b, b, T)] == [0, 1, -1, 0]   # a generator of H^2
        p, q = moved(lambda u, v: 0, range(4)), moved(lambda u, v: 0, range(4))           # H^1 of the sphere is 0
        assert cup(p, q, S) == 0 != cup(a, b, T)                   # equal groups do not force equal products


def d05_1():
    """Principal bundles on a circle are conjugacy classes, and [X,BG] needs a CW source."""
    from itertools import permutations, product
    S3 = list(permutations(range(3)))
    C2, C3 = [(0, 1, 2), (1, 0, 2)], [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    mul = lambda p, q: tuple(p[i] for i in q)
    inv = lambda p: tuple(sorted(range(3), key=p.__getitem__))
    E = [(0, 2), (0, 3), (1, 2), (1, 3)]     # a circle with four edges, also the order 0, 1 < 2, 3 of the four-point circle
    def bundles(G):                          # principal G-bundles: gluing data on edges modulo changes at the vertices
        seen, n = set(), 0
        for x in product(G, repeat=len(E)):
            if x not in seen:
                n += 1
                seen |= {tuple(mul(mul(g[u], l), inv(g[v])) for l, (u, v) in zip(x, E)) for g in product(G, repeat=4)}
        return n
    def self_equivalences(G):                # of BG: based classes Aut(G), unbased classes Aut(G) modulo conjugation
        hom = lambda f: all(f[G.index(mul(a, b))] == mul(f[G.index(a)], f[G.index(b)]) for a in G for b in G)
        A = [f for f in permutations(G) if hom(f)]
        return len(A), len({frozenset(tuple(mul(mul(c, y), inv(c)) for y in f) for c in G) for f in A})
    assert bundles(C2) == 2 and bundles(S3) == 3 != len(S3)        # conjugacy classes, while based maps would give 6
    assert self_equivalences(S3) == (6, 1) and self_equivalences(C3) == (2, 2)
    reach = {0}                              # comparable points of the four-point space have equal images in a T1 space
    for _ in E: reach |= {w for e in E if set(e) & reach for w in e}
    assert reach == {0, 1, 2, 3}             # so every map from it to the CW complex BG is constant, one class in all
    assert bundles(C2) != 1                  # but it has two double covers: [X,BG] needs CW (or numerable) hypotheses


def d06_1():
    """The k-invariant of P₃S² is nonzero, and ℝℙ² needs twisted coefficients."""
    def betti(k, top=16):                    # two-stage model Q[c] with x adjoined, |c| = 2, |x| = 3, dx = k c^2
        c = lambda i: 0 if k and i >= 2 else 1                     # c^i is the image of c^(i-2) x when k is nonzero
        x = lambda i: 0 if k else 1                                # c^i x is closed only for k = 0
        return [c(n // 2) if n % 2 == 0 else x((n - 3) // 2) if n >= 3 else 0 for n in range(top)]
    sphere = [1, 0, 1] + [0] * 13            # S^2 has rational homotopy only in degrees 2 and 3, so P3 is rationally S^2
    assert betti(1) == sphere                # a nonzero k-invariant in H^4 of CP^infinity gives the third stage
    assert betti(0)[3] == 1 and betti(0) != sphere                 # the product K(Z,2) x K(Z,3) has H^3 = Z
    def order(n, t):                         # order of H^n(C2; Z), n >= 1, generator acting by t (periodic resolution)
        d = lambda m: t - 1 if m % 2 == 0 else t + 1
        return 1 if d(n) else abs(d(n - 1))
    def det(M): return M[0][0] if len(M) == 1 else sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))
    antipode = det([[-int(i == j) for j in range(3)] for i in range(3)])   # degree of the antipodal map, the action on pi_2 of RP^2
    assert antipode == -1
    # without simple connectivity ordinary coefficients fail: H^3(RP^infinity; Z) = 0 would force the product
    # RP^infinity x K(Z,2), whose H^3 mod 2 is nonzero, but H^3 of P2(RP^2) mod 2 embeds in H^3(RP^2) = 0
    assert order(3, 1) == 1 and order(3, antipode) == 2            # the k-invariant of RP^2 needs the sign-twisted group Z/2


def d09_1():
    """The nerve of a groupoid fills every horn, two other nerves miss an outer horn."""
    from itertools import combinations, product
    def fills(objects, hom, comp, n, k):     # does every horn of dimension n with missing face k extend, in the nerve of a category?
        E, T = list(combinations(range(n + 1), 2)), list(combinations(range(n + 1), 3))
        gap = tuple(i for i in range(n + 1) if i != k)
        known, rest = [e for e in E if e != gap], [e for e in E if e == gap]
        ok = lambda d, tri: all(comp(d[a, b], d[b, c]) == d[a, c] for a, b, c in tri)
        for v in product(objects, repeat=n + 1):
            for m in product(*[hom(v[i], v[j]) for i, j in known]):
                d = dict(zip(known, m))
                if n > 2 and not ok(d, [t for t in T if t != gap]): continue             # faces do not match: no horn
                if not any(ok({**d, **dict(zip(rest, x))}, T) for x in product(*[hom(v[i], v[j]) for i, j in rest])): return False
        return True
    group = ([0], lambda x, y: [0, 1], lambda a, b: (a + b) % 2)                          # C2 as a one-object groupoid
    monoid = ([0], lambda x, y: [0, 1], lambda a, b: a * b)                               # {0, 1} under multiplication
    arrow = ([0, 1], lambda x, y: [(x, y)] if x <= y else [], lambda a, b: (a[0], b[1]))  # the order 0 < 1
    horns = [(n, k) for n in (2, 3) for k in range(n + 1)]
    assert all(fills(*group, n, k) for n, k in horns)                                     # Kan
    for C in (monoid, arrow):                # inner horns fill in every nerve, but these categories are no groupoids
        assert all(fills(*C, n, k) for n, k in horns if 0 < k < n)
        assert not fills(*C, 2, 0) and not fills(*C, 2, 2)


def l01_1():
    """A nonempty space fixes its dimension, the empty space has every dimension."""
    from itertools import combinations
    def rank(rows):                                # rank over F_2, rows are bitmasks
        piv = {}
        for r in rows:
            while r and r.bit_length() in piv: r ^= piv[r.bit_length()]
            if r: piv[r.bit_length()] = r
        return len(piv)
    def betti(F):                                  # nonzero reduced Betti numbers, the empty face has degree -1
        S = {frozenset(c) for f in F for k in range(len(f) + 1) for c in combinations(f, k)}
        by = {d: [s for s in S if len(s) == d + 1] for d in range(-1, 6)}
        rk = {d: rank([sum(1 << by[d - 1].index(s - {v}) for v in s) for s in by[d]]) for d in range(6)}
        b = {d: len(by[d]) - rk.get(d, 0) - rk.get(d + 1, 0) for d in by}
        return {d: x for d, x in b.items() if x}
    def dims(F):                                   # all n < 5 such that every vertex link looks like the sphere S^(n-1)
        links = [[set(f) - {v} for f in F if v in f] for v in {v for f in F for v in f}]
        return [n for n in range(5) if all(betti(L) == {n - 1: 1} for L in links)]
    def sphere(k): return list(combinations(range(k + 2), k + 1))
    assert [dims(sphere(k)) for k in range(4)] == [[0], [1], [2], [3]]   # nonempty: exactly one dimension
    assert dims([(0, 1), (1, 2)]) == []                                  # a closed interval fails at its endpoints
    # Tempting wrong version: every manifold has exactly one dimension. The empty one has all of them.
    assert dims([]) == [0, 1, 2, 3, 4]


def l02_1():
    """PL maps compose after a subdivision, and x³ is affine on no interval."""
    from fractions import Fraction as F
    def pl(pts):                                   # piecewise linear map through the points (x, y)
        pts = sorted(pts)
        def f(x):
            a, b = next((p, q) for p, q in zip(pts, pts[1:]) if p[0] <= x <= q[0])
            return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])
        return f
    P = [(F(0), F(0)), (F(1, 2), F(1, 4)), (F(1), F(1))]       # two PL homeomorphisms f, g of [0,1]
    Q = [(F(0), F(0)), (F(1, 8), F(1, 2)), (F(1), F(1))]
    f, g, back = pl(P), pl(Q), pl([(y, x) for x, y in P])
    grid = [F(i, 60) for i in range(61)]
    assert all(back(f(x)) == x for x in grid)                   # the inverse of a PL homeomorphism is PL
    old = [x for x, _ in P]
    sub = {*old, *(back(y) for y, _ in Q)}
    assert all(pl([(x, g(f(x))) for x in sub])(x) == g(f(x)) for x in grid)   # composition after subdivision
    # Tempting wrong version: the composition is linear on the old pieces.
    assert any(pl([(x, g(f(x))) for x in old])(x) != g(f(x)) for x in grid)
    # x^3 is affine on no interval [a,b]. Its second divided difference at x, y, z is x + y + z.
    def bend(h, x, y, z): return ((h(z) - h(y)) / (z - y) - (h(y) - h(x)) / (y - x)) / (z - x)
    cube = lambda x: x ** 3
    for a, b in [(F(i, 3), F(j, 3)) for i in range(-6, 6) for j in range(i + 1, 7)]:
        assert bend(cube, a, (a + b) / 2, b) or bend(cube, a, (3 * a + b) / 4, b)
    # Tempting wrong version: testing the midpoint is enough. On [-1,1] it accepts x^3.
    assert bend(cube, F(-1), F(0), F(1)) == 0


def l05_1():
    """Local homology at a branch point: only two arms give a manifold."""
    from itertools import combinations, product
    def rank(rows):                                # rank over F_2, rows are bitmasks
        piv = {}
        for r in rows:
            while r and r.bit_length() in piv: r ^= piv[r.bit_length()]
            if r: piv[r.bit_length()] = r
        return len(piv)
    def betti(F):                                  # nonzero reduced Betti numbers of the complex with facets F
        S = {frozenset(c) for f in F for k in range(len(f) + 1) for c in combinations(f, k)}
        by = {d: [s for s in S if len(s) == d + 1] for d in range(-1, 6)}
        rk = {d: rank([sum(1 << by[d - 1].index(s - {v}) for v in s) for s in by[d]]) for d in range(6)}
        b = {d: len(by[d]) - rk.get(d, 0) - rk.get(d + 1, 0) for d in by}
        return {d: x for d, x in b.items() if x}
    def link(k, m):                                # link of a branch point in (star with k arms) x R^m: k points joined with S^(m-1)
        return [[("arm", i)] + list(enumerate(s)) for i in range(k) for s in product("+-", repeat=m)]
    # The local homology at the branch point is the reduced homology of the link, moved up by one degree.
    for m in range(4):
        assert betti(link(2, m)) == {m: 1}         # two arms: a point of an (m+1)-manifold
        assert betti(link(1, m)) == {}             # one arm: a boundary point
        assert betti(link(3, m)) == {m: 2}         # tripod: neither, so no generalized manifold
    # The Check (m = 0): deleting the vertex leaves 3, 2 and 1 pieces.
    assert [betti(link(k, 0)).get(0, 0) + 1 for k in (3, 2, 1)] == [3, 2, 1]
    # Tempting wrong version: deleting one branch point of Y x R^m always leaves three pieces.
    assert [betti(link(3, m)).get(0, 0) + 1 for m in (1, 2)] == [1, 1]


def l06_1():
    """Gluing along t < 0 keeps paired events apart, identifying them gives the tripod."""
    from itertools import combinations
    # One history by strata: n for t<0, z for t=0, p for t>0. near[s] is the smallest open set around s.
    near = {"n": "n", "z": "nzp", "p": "p"}
    def glue(shared):                              # two histories glued along the shared strata, quotient topology
        cls = lambda i, s: s if s in shared else s + str(i)
        pts = sorted({cls(i, s) for i in (1, 2) for s in near})
        is_open = lambda U: all(cls(i, t) in U for i in (1, 2) for s in near if cls(i, s) in U for t in near[s])
        return pts, {U for U in subsets(pts) if is_open(U)}, [frozenset(cls(i, s) for s in near) for i in (1, 2)]
    def subsets(P): return [frozenset(c) for r in range(len(P) + 1) for c in combinations(P, r)]
    def small(opens, x): return frozenset.intersection(*[U for U in opens if x in U])
    X, openX, histories = glue("n")                # L06: common past t<0
    Y, openY, halves = glue("nz")                  # common past t<=0
    assert all(h in openX for h in histories)      # each history is an open chart domain
    assert small(openX, "z1") & small(openX, "z2") == {"n"}   # neighborhoods of paired events meet at negative time
    # Identifying the two t=0 slices of X gives Y, with the quotient topology.
    glued = lambda x: x[0] if x[0] == "z" else x
    assert {U for U in subsets(Y) if frozenset(x for x in X if glued(x) in U) in openX} == openY
    # Y is the tripod of L05: z touches every arm and the three arms are open and disjoint.
    assert small(openY, "z") == set(Y) and all(small(openY, a) == {a} for a in ("n", "p1", "p2"))
    # Tempting wrong version: gluing along t<=0 also keeps the histories open (and paired events apart).
    assert not any(h in openY for h in halves) and len(Y) == len(X) - 1


def l23_1():
    """The saddle turns one circle into two, and Euler characteristic −1 leaves no room for a transverse
    field."""
    from fractions import Fraction as F
    # Level x^2-y^2=c in a square with corners NE, NW, SW, SE: c<0 gives an upper and a lower arc, c>0 a right and a left arc.
    below, above = [("NE", "NW"), ("SW", "SE")], [("NE", "SE"), ("NW", "SW")]
    def circles(arcs):
        part = {c: {c} for c in ("NE", "NW", "SW", "SE")}
        for a, b in arcs:
            u = part[a] | part[b]
            for c in u: part[c] = u
        return len({frozenset(s) for s in part.values()})
    pants, crossed = [("NE", "SE"), ("NW", "SW")], [("NE", "SW"), ("NW", "SE")]     # the level outside the square
    assert (circles(below + pants), circles(above + pants)) == (1, 2)               # one circle in, two out
    # Tempting wrong version: every saddle changes the number of circles. Crossed arcs (nonorientable) keep one.
    assert (circles(below + crossed), circles(above + crossed)) == (1, 1)
    def chi(cells):                                # Euler characteristic of a union of unit squares
        V = {(x + a, y + b) for x, y in cells for a in (0, 1) for b in (0, 1)}
        E = {(x + a, y, "v") for x, y in cells for a in (0, 1)} | {(x, y + b, "h") for x, y in cells for b in (0, 1)}
        return len(V) - len(E) + len(cells)
    def index(v, n=4):                             # turning number of v along a square around 0, counted in quadrants
        side = [(n, i) for i in range(-n, n)]; loop = side + [(-y, x) for x, y in side] + [(-x, -y) for x, y in side] + [(y, -x) for x, y in side]
        q = [0 if a > 0 and b >= 0 else 1 if a <= 0 and b > 0 else 2 if a < 0 else 3 for a, b in (v(F(x), F(y)) for x, y in loop)]
        return sum((b - a + 1) % 4 - 1 for a, b in zip(q, q[1:] + q[:1])) // 4
    disc = {(x, y) for x in range(5) for y in range(3)}
    assert chi(disc - {(1, 1), (3, 1)}) == index(lambda x, y: (2 * x, -2 * y)) == -1   # so a transverse field has a zero
    assert chi(disc - {(1, 1)}) == index(lambda x, y: (F(1), F(0))) == 0               # the annulus has room for a Lorentzian metric


def fl09_1():
    """The E₈ form fails the test of Rokhlin, and 10 of 14 exotic 7-spheres are S³ bundles over S⁴."""
    from fractions import Fraction as F
    # E8 Cartan matrix: even diagonal, leading minors 2..8 and 1, so even, unimodular and positive definite.
    bonds = {(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)}
    A = [[F(2) if i == j else -F((min(i, j), max(i, j)) in bonds) for j in range(8)] for i in range(8)]
    minors, d = [], F(1)
    for i in range(8):
        d *= A[i][i]; minors.append(d)
        for r in range(i + 1, 8):
            t = A[r][i] / A[i][i]; A[r] = [x - t * y for x, y in zip(A[r], A[i])]
    assert minors == [2, 3, 4, 5, 6, 7, 8, 1]
    signature = sum(1 if b / a > 0 else -1 for a, b in zip([F(1)] + minors, minors))
    # Rokhlin: an even form on a closed simply connected smooth 4-manifold has signature divisible by 16.
    assert signature == 8 and signature % 16 != 0 and (3 - 19) % 16 == 0     # E8 manifold excluded, K3 allowed
    # Homotopy 7-spheres: Eells-Kuiper class in Z/28 from p = p1^2 and s = signature of a spin 8-manifold they bound.
    def cls(p, s): return int(28 * ((p - 4 * s) / F(896) % 1))
    assert {n * cls(F(0), 8) % 28 for n in range(28)} == set(range(28))      # the E8 plumbing generates the group
    milnor = {cls(F(2 * k) ** 2, 1) for k in range(-55, 56, 2)}              # S^3 bundles over S^4, Euler number 1, p1 = 2k
    def unoriented(C): return {min(c, -c % 28) for c in C}
    assert len(milnor) == 16 and len(unoriented(milnor)) - 1 == 10 and len(unoriented(range(28))) - 1 == 14
    # Tempting wrong versions: every exotic 7-sphere is such a bundle, and Milnor's invariant mod 7 finds them all.
    assert unoriented(range(28)) - unoriented(milnor) == {2, 5, 9, 12}
    assert {c for c in milnor if c % 7 == 0} == {0, 7, 14, 21}


def l12_1():
    """An odd vector field of square zero, and an odd one whose square is d/dx."""
    N=12
    def P(*c): return list(c)+[0]*(N-len(c))          # polynomial in x, coefficient list
    def d(p): return [(i+1)*p[i+1] for i in range(N-1)]+[0]
    def m(p,q): return [sum(p[i]*q[k-i] for i in range(k+1)) for k in range(N)]
    def a(p,q): return [x+y for x,y in zip(p,q)]
    # superfunction f0(x)+f1(x)θ on the superspace with one even and one odd coordinate, stored as (f0,f1), θθ=0
    def mul(f,g): return (m(f[0],g[0]), a(m(f[0],g[1]),m(f[1],g[0])))
    def plus(f,g): return (a(f[0],g[0]),a(f[1],g[1]))
    def bar(f): return (f[0],[-c for c in f[1]])      # sign (-1) on the odd part
    O=P(0)
    Q=lambda f:(O,d(f[0]))                            # θ d/dx, the de Rham field of T[1]R
    D=lambda f:(f[1],d(f[0]))                         # d/dθ + θ d/dx
    f=(P(1,2,3,4),P(5,0,7)); g=(P(2,0,1),P(0,3,0,1))
    for V in (Q,D):                                   # both are odd derivations: V(fg)=V(f)g+bar(f)V(g)
        assert V(mul(f,g))==plus(mul(V(f),g),mul(bar(f),V(g)))
    for h in (f,g,mul(f,g)):
        assert Q(h)!=(O,O) and Q(Q(h))==(O,O)         # Q is homological
        assert D(D(h))==(d(h[0]),d(h[1]))!=(O,O)      # D is odd, yet D² = d/dx, so odd parity alone is not enough


def l12_2():
    """Q² = 0 is the Jacobi identity, and equal cohomology does not recover Q."""
    from fractions import Fraction as F; from itertools import combinations
    def wedge(p,q):
        r={}
        for S,c in p.items():
            for T,e in q.items():
                if not set(S)&set(T):
                    k=tuple(sorted(S+T)); r[k]=r.get(k,0)+(-1)**sum(a>b for a in S for b in T)*c*e
        return {k:c for k,c in r.items() if c}
    def field(br):                            # degree-one derivation on g[1]: Q e^k = -sum c_ij^k e^i e^j, [e_i,e_j]=sum c_ij^k e_k
        gen={k:{ij:-v[k] for ij,v in br.items() if v.get(k)} for k in (1,2,3)}
        def Q(S,c=1):                         # value on c times one basis form, by the signed product rule
            r={}
            for m,s in enumerate(S):
                for k,v in wedge(wedge({S[:m]:c*(-1)**m},gen[s]),{S[m+1:]:1}).items(): r[k]=r.get(k,0)+v
            return {k:v for k,v in r.items() if v}
        return Q
    def betti(Q,B=[list(combinations((1,2,3),k)) for k in range(4)]):
        im=[[tuple(Q(S)) for S in b if Q(S)] for b in B]; assert all(len(t)==1 for b in im for t in b) and all(len(set(b))==len(b) for b in im)
        return [len(B[k])-len(im[k])-(len(im[k-1]) if k else 0) for k in range(4)]   # basis forms map to distinct basis forms
    square=lambda Q:[v for i in (1,2,3) for T,c in Q((i,)).items() for v in Q(T,c).values()]
    g=lambda a:field({(1,2):{2:1},(1,3):{3:a}})                                      # [e1,e2]=e2, [e1,e3]=a e3
    ratio=lambda Q,x=(3,),y=(2,):{F(Q(x)[(1,3)],Q(y)[(1,2)]),F(Q(y)[(1,2)],Q(x)[(1,3)])}   # eigenvalues of ad e1, up to scale and order
    assert square(g(2))==square(g(3))==[]!=square(field({(1,2):{3:1},(1,3):{1:1}}))  # Q²=0 is the Jacobi identity
    assert betti(g(2))==betti(g(3))==[1,1,0,0]!=betti(g(-1))                         # the same cohomology for a=2 and a=3
    assert ratio(g(2))==ratio(g(F(1,2)))!=ratio(g(3))                                # yet no isomorphism, so cohomology does not recover Q


def l11_1():
    """An even generator takes the parity reduction out of the local models of L10."""
    from fractions import Fraction as F
    def mul(p,q):      # keys (a,S): t^a times the product of θ_s for s in S. t has degree 2, each θ has degree 1
        r={}
        for (a,S),c in p.items():
            for (b,T),e in q.items():
                if not set(S)&set(T):
                    k=(a+b,tuple(sorted(S+T))); r[k]=r.get(k,0)+(-1)**sum(x>y for x in S for y in T)*c*e
        return {k:c for k,c in r.items() if c}
    one={(0,()):1}; t={(1,()):1}; th1={(0,(1,)):1}; th2={(0,(2,)):1}; n=mul(th1,th2)
    degree=lambda p:{2*a+len(S) for a,S in p}
    assert degree(t)==degree(n)=={2}                                     # same degree, both even modulo two
    assert mul(th2,th1)=={(0,(1,2)):-1} and mul(th1,t)==mul(t,th1)         # Koszul signs
    assert mul(th1,th1)=={} and mul(n,n)=={} and mul(t,t)=={(2,()):1}    # θ1θ2 is nilpotent, t is not
    assert mul({**one,**n},{**one,(0,(1,2)):-1})==one                    # exterior model of L10: 1+θ1θ2 is a unit
    def unit(u0,u1,N):  # is there a polynomial p of degree ≤ N in t with (u0+u1 t)p=1? compare coefficients
        if u0==0: return False
        p=[F(1,u0)]
        for _ in range(N): p.append(-u1*p[-1]/u0)
        return u1*p[-1]==0
    assert unit(2,0,9)                                                   # nonzero constants are units
    # t and 1+t are both nonunits although (1+t)-t=1, so a stalk containing t is not local and is no model of L10
    assert not any(unit(u0,1,N) for u0 in (0,1) for N in range(30))


def l13_1():
    """The coarse topology forgets the order m, the invariant functions remember it."""
    def gens(n,k=1,N=14):   # minimal monomials z^a zbar^b fixed when a generator of Z/n acts on C by exp(2πik/n)
        inv={(a,b) for a in range(N) for b in range(N) if (a-b)*k%n==0 and a+b}
        return {v for v in inv if not any((v[0]-u[0],v[1]-u[1]) in inv for u in inv)}
    for m in range(2,7):
        # topology: on 60th roots of unity z -> z^m is constant on the rotation orbits and separates them
        orbits={frozenset((k+j*60//m)%60 for j in range(m)) for k in range(60)}
        pairs={(o,m*k%60) for o in orbits for k in o}
        assert len(pairs)==len(orbits)==len({w for _,w in pairs})==60//m
        # smooth functions: z zbar, z^m, zbar^m are all needed, so z zbar=|w|^(2/m) is no polynomial in w=z^m and its conjugate
        assert gens(m)=={(1,1),(m,0),(0,m)}
    assert gens(1)=={(1,0),(0,1)}
    # the wrong version "the orbit space with its smooth functions is C for every m" would need two generators each time
    assert all(len(gens(m))==3 for m in range(2,7)) and len({frozenset(gens(m)) for m in range(1,7)})==6
    # effectiveness is needed: Z/4 acting through -1 has the invariants of Z/2 but isotropy of order 4 at the origin
    kernel=lambda n,k:sum(g*k%n==0 for g in range(n))
    assert kernel(2,1)==1 and kernel(4,1)==1 and kernel(4,2)==2 and gens(4,2)==gens(2,1)!=gens(4,1)


def l15_1():
    """An irrational line is not embedded, a rational one is, a Reeb plane leaf is embedded and not closed."""
    from fractions import Fraction as F
    from math import isqrt
    # leaf t -> (t, t√2) modulo Z². For p²-2q²=±1 the time t=q lands at distance |q√2-p| = 1/(p+q√2) < 1/p from the origin
    p,q=1,1; hits=[]
    while p<10**12:
        assert p*p-2*q*q in (1,-1); hits.append((q,p)); p,q=p+2*q,p+q
    for k in range(11): assert any(q>10**k and p>10**k for q,p in hits)      # later than 10^k and within 10^-k: no embedding
    assert all(isqrt(2*q*q)**2!=2*q*q for q in range(1,2000))                # the leaf never returns to the origin: injective
    # rational slope 3/7: integer times stay at distance ≥ 1/7 or hit the origin, and the leaf closes up to an embedded circle
    dist=lambda t,s:min(s*t%1,-s*t%1)
    D={dist(t,F(3,7)) for t in range(1,300)}
    assert min(D-{0})==F(1,7) and dist(7,F(3,7))==0
    # not closed does not mean not embedded: a plane leaf of L16 meets a transversal of the torus leaf s=0 at s=1/(n+1) in a suitable topological coordinate
    v=[F(1,n+1) for n in range(500)]
    assert min(v)<F(1,499)                                                   # it accumulates on the torus leaf, so it is not closed
    assert all(min(abs(v[i]-w) for w in v if w!=v[i])==v[i]-v[i+1]>0 for i in range(20))   # but never on itself, so it is embedded


def l16_1():
    """Boundary holonomy of a Reeb component and what smooth gluing demands of it."""
    from fractions import Fraction as F
    # solid torus, s=1-r². Return map in s after one turn around the core, on the torus leaf s=0 and the plane leaves s>0
    g=lambda s:s/2          # leaves (1-r²)2^z = const, from the form ds+(log 2)s dz
    h=lambda s:s/(1+s)      # leaves z = const+1/s, from the smooth nowhere zero form ds+s²dz
    for ret in (g,h):
        x=F(1,3); seen=[x]
        for _ in range(12): x=ret(x); seen.append(x)
        assert ret(F(0))==0 and all(a>b>0 for a,b in zip(seen,seen[1:])) and x<F(1,12)
        # only the torus leaf is fixed. Plane leaves accumulate on it, so they are not closed and the leaf space is not T1
    # in the other solid torus the same loop is a meridian with return map the identity: derivative 1, second derivative 0
    first=lambda r,e:r(e)/e
    second=lambda r,e:(r(2*e)-2*r(e)+r(F(0)))/e**2
    for n in (10,10**3,10**6):
        e=F(1,n)
        assert first(g,e)==F(1,2)                                 # g glues to no C¹ foliation of S³
        assert 0<1-first(h,e)<e and h(e)!=e                       # h has trivial linear part but is not the identity
        assert second(h,e)==-2/((1+2*e)*(1+e)) and abs(second(h,e)+2)<6*e   # and h glues to no C² foliation


def l17_1():
    """Cylinder and Möbius strip share base, fiber and Euler characteristic, and their boundaries differ."""
    def band(s, n=4):                      # n squares over a circle, seam (0,t) ~ (1,s*t)
        v = lambda i, t: (i, t) if i < n else (0, s*t)
        uses = {}
        for i in range(n):
            q = [v(i, -1), v(i+1, -1), v(i+1, 1), v(i, 1)]
            for a, b in zip(q, q[1:] + q[:1]):
                uses[frozenset((a, b))] = uses.get(frozenset((a, b)), 0) + 1
        rim = [tuple(e) for e, k in uses.items() if k == 1]
        root = {x: x for e in rim for x in e}
        def find(x):
            while root[x] != x: x = root[x]
            return x
        for a, b in rim: root[find(a)] = find(b)
        return len({find(x) for x in root}), 2*n - len(uses) + n
    (rims_c, euler_c), (rims_m, euler_m) = band(1), band(-1)
    assert rims_c == 2 and rims_m == 1       # same base and fiber, different boundary
    assert not (euler_c != euler_m)          # the Euler characteristic would miss the twist


def l18_1():
    """S₃-torsors over a circle: cocycles act on the left, a section means trivial, the associated fiber
    uses (pg,f)~(p,gf)."""
    from itertools import permutations
    G = list(permutations(range(3))); e = (0, 1, 2); F = range(3)
    mul = lambda a, b: tuple(a[b[i]] for i in F)
    # right S3-torsors over a circle: the seam must commute with right translation
    ok = lambda seam: all(seam(mul(x, h)) == mul(seam(x), h) for x in G for h in G)
    assert all(ok(lambda x: mul(g, x)) for g in G)            # cocycles multiply on the left
    assert not all(ok(lambda x: mul(x, g)) for g in G)        # on the right they break the action
    for g in G:                                               # sections are fixed points of the seam
        assert any(mul(g, x) == x for x in G) == (g == e)     # principal: section <=> trivial
    swap = (1, 0, 2)                                          # associated three-point bundle
    assert any(swap[f] == f for f in F) and swap != e         # it has a section and is not trivial
    def classes(rel):                                         # one fiber of P x F after gluing
        root = {(p, f): (p, f) for p in G for f in F}
        def find(x):
            while root[x] != x: x = root[x]
            return x
        for p in G:
            for f in F:
                for g in G:
                    a, b = rel(p, f, g); root[find(a)] = find(b)
        return len({find(x) for x in root})
    assert classes(lambda p, f, g: ((mul(p, g), f), (p, g[f]))) == 3   # (pg,f) ~ (p,gf) returns F
    assert classes(lambda p, f, g: ((mul(p, g), g[f]), (p, f))) != 3   # (pg,gf) ~ (p,f) collapses F


def l19_1():
    """Chart Jacobians of the projective plane form a cocycle, for covectors only the inverse transpose
    does."""
    from fractions import Fraction as Q
    P = [Q(2), Q(3), Q(5)]                         # a point of RP2 lying in all three affine charts
    def J(i, j):                                   # Jacobian of chart_i after the inverse of chart_j
        x = [c/P[j] for c in P]
        src = [k for k in range(3) if k != j]; out = [l for l in range(3) if l != i]
        return [[((l == k)*x[i] - x[l]*(i == k))/x[i]**2 for k in src] for l in out]
    mul = lambda A, B: [[sum(A[r][k]*B[k][c] for k in range(2)) for c in range(2)] for r in range(2)]
    tr = lambda A: [list(r) for r in zip(*A)]
    def inv(A):
        (a, b), (c, d) = A; D = a*d - b*c
        return [[d/D, -b/D], [-c/D, a/D]]
    cocycle = lambda g: mul(g(0, 1), g(1, 2)) == g(0, 2)
    assert cocycle(J)                              # TM: chart Jacobians
    assert cocycle(lambda i, j: tr(inv(J(i, j))))  # T*M: inverse transposes
    assert not cocycle(lambda i, j: tr(J(i, j)))   # transposes alone reverse the order


def l20_1():
    """−dλ equals Σ dq∧dp and the inverse transpose lift of a diffeomorphism preserves it."""
    from fractions import Fraction as Q
    R = range(4); z0 = [Q(2), Q(3), Q(5), Q(7)]            # coordinates (q1, q2, p1, p2)
    def D(F, z):                                           # D[i][j] = dF_j/dz_i, exact up to degree two
        at = lambda i, h: F([z[k] + h*(k == i) for k in R])
        return [[(a - b)/2 for a, b in zip(at(i, 1), at(i, -1))] for i in R]
    lam = lambda z: [z[2], z[3], Q(0), Q(0)]               # sum of p dq
    d = D(lam, z0)
    w = [[d[j][i] - d[i][j] for j in R] for i in R]        # omega = -d(lambda)
    assert w[0][2] == w[1][3] == 1 and w[2][0] == w[3][1] == -1    # sum of dq ^ dp
    def keeps(F):                                          # does F preserve lambda, does it preserve omega?
        M = D(F, z0); l = lam(F(z0))
        pull = [[sum(M[i][a]*w[a][b]*M[j][b] for a in R for b in R) for j in R] for i in R]
        return [sum(l[j]*M[i][j] for j in R) for i in R] == lam(z0), pull == w
    lift = lambda z: [z[0], z[1] + z[0]**2, z[2] - 2*z[0]*z[3], z[3]]    # inverse transpose on covectors
    push = lambda z: [z[0], z[1] + z[0]**2, z[2], 2*z[0]*z[2] + z[3]]    # covectors moved like vectors
    shift = lambda z: [z[0], z[1], z[2] + z[1], z[3] + z[0]]             # add the closed form d(q1 q2)
    assert keeps(lift) == (True, True)
    assert not keeps(push)[1]
    assert keeps(shift) == (False, True)                   # symplectic without being a lift


def l21_1():
    """Real lines over a circle: two classes, detected by the sign product and by nowhere-zero sections."""
    from itertools import product
    n = 5                                                  # charts U_0..U_4 around the circle
    signs = list(product((1, -1), repeat=n))               # s[i] glues U_i to U_{i+1}
    move = lambda h, s: tuple(h[i]*s[i]*h[(i+1) % n] for i in range(n))
    classes = {frozenset(move(h, s) for h in signs) for s in signs}
    w1 = lambda s: s.count(-1) % 2
    assert len(classes) == 2 and all(len({w1(s) for s in c}) == 1 for c in classes)
    assert len(set(signs)) != 2                            # without change of trivialization: 32 patterns
    # a nowhere-zero section has a constant sign h[i] on each chart, matched across the seams
    free = lambda s: any(all(h[i] == s[i]*h[(i+1) % n] for i in range(n)) for h in signs)
    assert all(free(s) == (w1(s) == 0) for s in signs)
    mobius = (1, 1, 1, 1, -1)
    assert not free(mobius)
    def sheets(s):                                         # components of the unit endpoints t = +1, -1
        t = 1
        for i in range(n): t *= s[i]
        return 2 if t == 1 else 1
    assert sheets(mobius) == 1 and sheets((1,)*n) == 2     # connected double cover exactly in the twisted case


def l22_1():
    """S₃ fields on an annulus: flat fields have conjugate holonomies, can have monodromy and form three
    gauge classes."""
    from itertools import permutations, product
    G = list(permutations(range(3))); e = (0, 1, 2)
    mul = lambda *g: g[0] if len(g) == 1 else tuple(g[0][i] for i in mul(*g[1:]))
    inv = lambda a: tuple(a.index(i) for i in range(3))
    conj = lambda a: frozenset(mul(x, a, inv(x)) for x in G)
    # annulus: inner loop a, outer loop b, radial edge r, one cell with boundary a r b^-1 r^-1
    fields = list(product(G, repeat=3))
    flat = [(a, b, r) for a, b, r in fields if mul(a, r, inv(b), inv(r)) == e]
    assert all(conj(a) == conj(b) for a, b, r in flat)         # homotopic loops, same holonomy class
    assert any(conj(a) != conj(b) for a, b, r in fields)       # false once curvature is allowed
    assert any(a != e for a, b, r in flat)                     # flat fields with nontrivial holonomy
    act = lambda c, x, y: (mul(x, c[0], inv(x)), mul(y, c[1], inv(y)), mul(x, c[2], inv(y)))
    orbits = {frozenset(act(c, x, y) for x in G for y in G) for c in flat}
    assert len(orbits) == len({conj(g) for g in G}) == 3       # representations of Z up to conjugation
    assert len(orbits) != len(G)                               # six if conjugation is forgotten


def g01_1():
    """Two metrics with the same topology, different completeness and unbounded ratio."""
    from fractions import Fraction as F
    # X = {1, 1/2, 1/3, ...} with the usual distance d and with e(1/m, 1/n) = |m - n|, cut off at N
    N = 200
    d = lambda m, n: abs(F(1, m) - F(1, n))
    e = lambda m, n: abs(m - n)
    def ball(dist, n, r): return [m for m in range(1, N) if dist(m, n) < r]
    # each point is an open ball for d and for e, so both topologies are discrete
    assert all(ball(d, n, F(1, n*(n + 1))) == [n] == ball(e, n, 1) for n in range(1, 60))
    # Cauchy condition for the sequence 1, 1/2, 1/3, ...: some tail lies within eps of its first member
    def cauchy(dist, eps): return any(all(dist(k, n) < eps for n in range(k, N)) for k in range(1, N - 1))
    assert all(cauchy(d, F(1, q)) for q in range(1, 40))
    assert all(d(a, n) >= F(1, 2*a) for a in range(1, 60) for n in range(2*a, N))   # no limit in X
    # tempting: equal topologies have the same Cauchy sequences, or distances with bounded ratio
    assert not cauchy(e, 1)
    assert max(e(n, n + 1)/d(n, n + 1) for n in range(1, 60)) == 59*60               # the ratio is n(n+1)
    # the doubled metric has the same Cauchy sequences and ratio 2, and it is still another metric
    twice = lambda m, n: 2*d(m, n)
    assert all(cauchy(twice, F(1, q)) for q in range(1, 40)) and twice(1, 2) != d(1, 2)


def g01_2():
    """1-Lipschitz functions return d exactly when d satisfies the triangle inequality."""
    from itertools import product
    # largest f(y) - f(x) over integer functions f on {0,1,2} with |f(u) - f(v)| <= d(u,v) for all u, v.
    # The extremal values are lengths of shortest chains, so integer functions suffice for integer d.
    def observed(d, x, y):
        z = 3 - x - y
        return max(a for a, b in product(range(-6, 7), repeat=2)
                   if abs(a) <= d[x][y] and abs(b) <= d[x][z] and abs(a - b) <= d[y][z])
    def triangle(d): return all(d[x][z] <= d[x][y] + d[y][z] for x, y, z in product(range(3), repeat=3))
    pairs = [(0, 1), (0, 2), (1, 2)]
    seen = {True: 0, False: 0}
    for p, q, r in product(range(1, 6), repeat=3):
        d = [[0, p, q], [p, 0, r], [q, r, 0]]
        assert all(observed(d, x, y) <= d[x][y] for x, y in pairs)       # the Lipschitz condition gives the bound
        assert all(observed(d, x, y) == d[x][y] for x, y in pairs) == triangle(d)    # equality needs the triangle inequality
        if triangle(d):                                                  # z -> d(x,z) is then 1-Lipschitz
            assert all(abs(d[x][u] - d[x][v]) <= d[u][v] for x, u, v in product(range(3), repeat=3))
        seen[triangle(d)] += 1
    assert seen == {True: 95, False: 30}
    # tempting: every symmetric positive d is recovered. Here the supremum is 2 and not 5
    assert observed([[0, 1, 5], [1, 0, 1], [5, 1, 0]], 0, 2) == 2


def g03_1():
    """Tripod and circle separate the lower and the upper comparison inequality."""
    from fractions import Fraction as F
    from itertools import product
    # d(p,m)^2 - d(p,q)^2/2 - d(p,r)^2/2 + d(q,r)^2/4 for every midpoint m of q and r. In the plane it is 0
    def defects(d, X):
        even = [x for x in X if x[1] % 2 == 0]
        for p, q, r in product(even, repeat=3):
            for m in X:
                if 2*d(q, m) == 2*d(m, r) == d(q, r):
                    yield d(p, m)**2 - F(d(p, q)**2 + d(p, r)**2, 2) + F(d(q, r)**2, 4)
    tripod = lambda a, b: abs(a[1] - b[1]) if a[0] == b[0] else a[1] + b[1]      # three arms of length 8
    circle = lambda a, b: min((a[1] - b[1]) % 16, (b[1] - a[1]) % 16)            # circumference 16
    line = lambda a, b: abs(a[1] - b[1])
    T = set(defects(tripod, [(i, t) for i in range(3) for t in range(9)]))
    C = set(defects(circle, [(0, t) for t in range(16)]))
    L = set(defects(line, [(0, t) for t in range(17)]))
    assert L == {0}                                  # equality in Euclidean space
    assert max(T) == 0 and min(T) < 0                # tripod: at most the comparison distance, CAT(0) and not CBB(0)
    assert min(C) == 0 and max(C) > 0                # circle: at least the comparison distance, CBB(0) and not CAT(0)
    # tempting: the lower bound CBB(0) means distances at most the comparison distances
    assert not all(x <= 0 for x in C) and not all(x >= 0 for x in T)
    # Check of G03: leaves at mutual distance 16, side midpoints 0 apart, comparison midpoints 8 apart
    a, b, c, o = (0, 8), (1, 8), (2, 8), (0, 0)
    assert {tripod(a, b), tripod(a, c), tripod(b, c)} == {16} and {tripod(o, x) for x in (a, b, c)} == {8}


def g05_1():
    """Path distance can be infinite in a path connected space."""
    from fractions import Fraction as F
    from itertools import product
    # work with squared distances: usual metric |x-y| and s = |x-y|^(1/2) on [0,1]
    usual = lambda x, y: (x - y)**2
    snow = lambda x, y: abs(x - y)
    G = [F(k, 12) for k in range(13)]
    # s is a metric: c <= a + b for squares C, A, B means C <= A + B or (C - A - B)^2 <= 4AB
    for x, y, z in product(G, repeat=3):
        A, B, C = snow(x, y), snow(y, z), snow(x, z)
        assert C <= A + B or (C - A - B)**2 <= 4*A*B
    # s and |x-y| have the same balls with other radii: s < r iff |x-y| < r^2, so [0,1] stays connected
    assert all((snow(x, y) < r*r) == (usual(x, y) < r**4) for x, y, r in product(G, repeat=3))
    def chain(sq, n):      # square of the sum of the n equal steps that every curve from 0 to 1 has to make
        step = sq(F(0), F(1, n))
        assert all(sq(F(k, n), F(k + 1, n)) == step for k in range(n))
        return n*n*step
    assert all(chain(usual, n) == 1 for n in range(1, 80))
    assert all(chain(snow, n) == n for n in range(1, 80))          # unbounded: path distance infinite in a connected space
    # tempting: path distance is finite on a path connected space, say with 0 and 1 at path distance at most 5
    assert not all(chain(snow, n) <= 25 for n in range(1, 80))
    # punctured plane: detours from (-1,0) to (1,0) through (0,e) have squared length 4(1+e^2), above 4 and near 4
    assert all(4 < 4*(1 + e*e) < 4 + 5*e*e for e in (F(1, 2**k) for k in range(20)))


def g07_1():
    """Largest balls inside a cover form a partition for an ultrametric and not for |x−y|."""
    import random
    from itertools import combinations, product
    # X = {0,...,26} with 3-adic distances 27, 9, 3 for valuations 0, 1, 2, and with the usual distance
    def padic(x, y): return 0 if x == y else next(27//3**k for k in (2, 1, 0) if (x - y) % 3**k == 0)
    usual = lambda x, y: abs(x - y)
    X = range(27)
    strong = lambda d: all(d(x, z) <= max(d(x, y), d(y, z)) for x, y, z in product(X, repeat=3))
    assert strong(padic) and not strong(usual)
    def pieces(d, cover):          # around each x the largest open ball of radius 28, 27, 9, 3, 1 inside a member
        balls = lambda x: (frozenset(z for z in X if d(x, z) < r) for r in (28, 27, 9, 3, 1))
        return {next(B for B in balls(x) if any(B <= U for U in cover)) for x in X}
    disjoint = lambda P: all(not A & B for A, B in combinations(P, 2))
    random.seed(5)
    covers = []
    for _ in range(120):
        U = [frozenset(random.sample(X, random.randint(4, 22))) for _ in range(4)]
        covers.append(U + [frozenset(X) - frozenset().union(*U)])
    # the pieces refine the cover and partition X. The argument uses no countability, so covering dimension is zero
    assert all(disjoint(pieces(padic, U)) and frozenset().union(*pieces(padic, U)) == frozenset(X) for U in covers)
    assert any(len(pieces(padic, U)) < 27 for U in covers)          # and the pieces are not always single points
    # tempting: the same recipe works for every metric
    assert not all(disjoint(pieces(usual, U)) for U in covers)


def g08_1():
    """The similarity exponent gives the box count only with a separation hypothesis."""
    from fractions import Fraction as F
    def cells(r, shifts, k):          # left ends of the images of [0,1] under all words of length k in x -> r x + t
        ends = [F(0)]
        for _ in range(k): ends = [r*x + t for x in ends for t in shifts]
        return ends
    third, quarter, half = F(1, 3), F(1, 4), F(1, 2)
    for k in range(1, 8):
        # outer thirds and outer quarters: 2^k words, 2^k cells of length r^k with gaps, so s is log 2/log(1/r)
        for r in (third, quarter):
            E = sorted(cells(r, (0, 1 - r), k))
            assert len(E) == 2**k and all(b - a > r**k for a, b in zip(E, E[1:]))
        assert (2**k)**2 * quarter**k == 1                   # N r^(ks) = 1 with s = 1/2 for quarters
        # x/2, x/2 + 1/4, x/2 + 1/2: the open set condition fails, words share cells, and the cells fill [0,1]
        O = sorted(set(cells(half, (0, quarter, half), k)))
        assert len(cells(half, (0, quarter, half), k)) == 3**k and len(O) == 2**(k + 1) - 1
        assert O[0] == 0 and O[-1] + half**k == 1 and all(b - a < half**k for a, b in zip(O, O[1:]))
    # the attractor of the overlapping system is [0,1], of dimension 1, but 3 r^s = 1 has s > 1 because 3 r > 1
    assert 3*half > 1
    # tempting: the similarity equation gives the box count without the open set condition
    assert len(O) != 3**7 and len(O) <= 2 * 2**7


def g15_1():
    """Left translations preserve the metric of G15, right translations and dilations do not."""
    from fractions import Fraction as F
    from itertools import product
    def mul(p, q): return (p[0] + q[0], p[1] + q[1], p[2] + q[2] + p[0]*q[1])
    def jac(f, p):                                 # central differences are exact for quadratic maps
        at = lambda j, e: f(tuple(p[i] + e*(i == j) for i in range(3)))
        return [[F(at(j, 1)[i] - at(j, -1)[i], 2) for j in range(3)] for i in range(3)]
    def norms(f, p):                               # squared lengths and products of the images of X, Y, Z under f
        J, q = jac(f, p), f(p); frame = [(1, 0, 0), (0, 1, p[0]), (0, 0, 1)]
        w = [[sum(J[i][j]*v[j] for j in range(3)) for i in range(3)] for v in frame]
        w = [(a, b, c - q[0]*b) for a, b, c in w]  # coframe dx, dy, dz - x dy at the image point
        return [[sum(a*b for a, b in zip(u, v)) for v in w] for u in w]
    left = lambda h: lambda p: mul(h, p)
    right = lambda h: lambda p: mul(p, h)
    dil = lambda r: lambda p: (r*p[0], r*p[1], r*r*p[2])
    I = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    P = [tuple(map(F, t)) for t in product((-1, 0, 2), (0, 3), (-2, 1))]
    assert all(norms(left(h), p) == I for h in P for p in P)              # left translations are isometries
    assert all(dil(3)(mul(h, p)) == mul(dil(3)(h), dil(3)(p)) for h in P for p in P)
    assert all(norms(dil(3), p) == [[9, 0, 0], [0, 9, 0], [0, 0, 81]] for p in P)
    flip = lambda p: (p[0], -p[1], -p[2])          # an isometry that fixes the identity, so no left translation
    assert all(norms(flip, p) == I for p in P) and flip((0, 0, 0)) == (0, 0, 0)
    # Tempting wrong versions: right translations are isometries, dilations are Riemannian similarities.
    assert all((norms(right(h), p) == I) == (h[0] == h[1] == 0) for h in P for p in P)
    assert norms(dil(3), P[0]) != [[9*x for x in row] for row in I]


def g19_1():
    """The horizontal lift of a closed polygon ends higher by the oriented area, right-invariant fields
    reverse the sign."""
    from fractions import Fraction as F
    from random import Random
    def mul(p, q): return (p[0] + q[0], p[1] + q[1], p[2] + q[2] + p[0]*q[1])
    def steps(V): return [(u - x, v - y, (u - x)*(v - y)/F(2)) for (x, y), (u, v) in zip(V, V[1:] + V[:1])]  # exp(aX + bY) = (a, b, ab/2)
    def lift(V):                                   # flows of the left-invariant fields X, Y multiply on the right
        p = (V[0][0], V[0][1], F(0))
        for s in steps(V): p = mul(p, s)
        return p
    def wrong(V):                                  # multiplying on the left follows the right-invariant fields instead
        p = (V[0][0], V[0][1], F(0))
        for s in steps(V): p = mul(s, p)
        return p
    def area(V): return sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(V, V[1:] + V[:1]))/F(2)
    for a in (F(1), F(2, 3), F(7)):                # a positively oriented square of side a returns a^2 above its start
        assert lift([(F(0), F(0)), (a, F(0)), (a, a), (F(0), a)]) == (0, 0, a*a)
    rnd = Random(5); q = lambda: F(rnd.randint(-9, 9), rnd.randint(1, 5))
    for _ in range(200):
        V = [(q(), q()) for _ in range(rnd.randint(3, 7))]
        assert lift(V) == (*V[0], area(V))         # the lift of a loop closes up exactly when the oriented area is zero
        assert lift(V[:1] + V[:0:-1])[2] == -area(V)
        assert wrong(V) == (*V[0], -area(V))       # tempting wrong version: right-invariant fields give the same displacement


def g17_1():
    """Isometry dimensions 6,6,6,4,4,4,4,3 of the Thurston geometries, and homogeneous does not imply
    symmetric."""
    from fractions import Fraction as F
    from itertools import product
    N = range(3); PQ = list(product(N, repeat=2))
    def geometry(*b):                              # orthonormal left-invariant frame, (i,j,k,v) puts v e_k into [e_i,e_j]
        c = [[[F(0)]*3 for _ in N] for _ in N]
        for i, j, k, v in b: c[i][j][k] += v; c[j][i][k] -= v
        G = [[[(c[i][j][k] - c[j][k][i] + c[k][i][j])/2 for k in N] for j in N] for i in N]     # <D_i e_j, e_k>
        S = {(j, k): sum(G[j][k][m]*G[i][m][i] - G[i][k][m]*G[j][m][i] - c[i][j][m]*G[m][k][i] for i in N for m in N) for j, k in PQ}
        return S, {(i,) + t: -v for i in N for t, v in act(G[i], S).items()}                    # Ric and D Ric
    def act(A, T): return {t: sum(A[t[p]][m]*T[t[:p] + (m,) + t[p+1:]] for p in range(len(t)) for m in N) for t in T}
    def rank(M):
        if not M or not any(map(any, M)): return 0
        r, k = next((r, k) for r in M for k in range(len(r)) if r[k])
        return 1 + rank([[a - s[k]/r[k]*b for a, b in zip(s, r)] for s in M if s is not r])
    rot = [[[F((a, b) == (i, j)) - F((a, b) == (j, i)) for b in N] for a in N] for i, j in ((0, 1), (0, 2), (1, 2))]
    def isometries(*Ts): return 6 - rank([[v for T in Ts for v in act(A, T).values()] for A in rot])  # 3 + dim of the stabilizer in so(3)
    E3, S3, SL2 = geometry(), *(geometry((0, 1, 2, s), (1, 2, 0, 1), (2, 0, 1, 1)) for s in (1, -1))
    H3, Sol = (geometry((2, 0, 0, 1), (2, 1, 1, s)) for s in (1, -1))
    Nil, H2R = geometry((0, 1, 2, 1)), geometry((1, 0, 0, 1))
    S2R = ({t: F(t in ((0, 0), (1, 1))) for t in PQ}, {t: F(0) for t in product(N, repeat=3)})     # not a Lie group, pi_2 = Z
    assert [isometries(*g) for g in (E3, S3, H3, S2R, H2R, SL2, Nil, Sol)] == [6, 6, 6, 4, 4, 4, 4, 3]
    symmetric = lambda g: not any(g[1].values())
    assert all(map(symmetric, (E3, S3, H3, S2R, H2R)))
    assert not any(map(symmetric, (Nil, SL2, Sol)))  # wrong version: a transitive isometry group makes the space symmetric
    assert isometries(Sol[0]) == 4                   # wrong version: the Ricci tensor without its derivative is enough


def g18_1():
    """Orbits of S₄ are isomorphic exactly for conjugate stabilizers, and their automorphisms number
    |N(H)/H|."""
    from itertools import permutations, product
    G = list(permutations(range(4))); e = tuple(range(4))                 # a finite, hence discrete, Lie group
    def mul(g, h): return tuple(g[i] for i in h)
    def inv(g): return tuple(g.index(i) for i in e)
    def generated(*gens):
        S = {e}
        while True:
            T = S | {mul(a, b) for a in S for b in gens}
            if T == S: return frozenset(S)
            S = T
    subs = {generated(g, h) for g in G for h in G}                        # every subgroup of S4 has two generators
    def coset(g, H): return frozenset(mul(g, h) for h in H)
    def conj(g, H): return frozenset(mul(mul(g, h), inv(g)) for h in H)
    def maps(H, K):                                # equivariant maps G/H -> G/K: the image gK of eH must be fixed by H
        return [c for c in {coset(g, K) for g in G} if all(frozenset(mul(h, x) for x in c) == c for h in H)]
    def iso(H, K): return len(H) == len(K) and bool(maps(H, K))           # equivariant maps onto an orbit are surjective
    assert len(subs) == 30
    assert all(iso(H, K) == any(conj(g, H) == K for g in G) for H, K in product(subs, subs))
    assert all(len(maps(H, H)) == sum(conj(g, H) == H for g in G)//len(H) for H in subs)     # order of N(H)/H
    # Tempting wrong versions: isomorphic stabilizers suffice, and all of G/H acts by equivariant automorphisms.
    A, B = generated((1, 0, 2, 3)), generated((1, 0, 3, 2))               # a transposition and a double transposition
    assert len(A) == len(B) == 2 and not iso(A, B)
    assert [len(maps(H, H)) for H in (A, B)] == [2, 4] and len(G)//2 == 12


def g11_1():
    """An indefinite metric gives functions a positive L² product and gives tangent vectors none."""
    from fractions import Fraction as F
    from math import isqrt
    two = (0, 1); g = ((F(1), F(0)), (F(0), F(-1)))                       # dx^2 - dt^2 on the plane
    one, boost, other = ((F(1), F(0)), (F(0), F(1))), ((F(5, 4), F(3, 4)), (F(3, 4), F(5, 4))), ((F(2), F(1)), (F(0), F(3)))
    def det(A): return sum((-1)**j*A[0][j]*det([r[:j] + r[j+1:] for r in A[1:]]) for j in range(len(A))) if A else 1
    def pull(S, A): return tuple(tuple(sum(A[k][i]*S[k][l]*A[l][j] for k in two for l in two) for j in two) for i in two)
    def q(S, v): return sum(v[i]*S[i][j]*v[j] for i in two for j in two)
    def root(r): s = F(isqrt(r.numerator), isqrt(r.denominator)); assert s*s == r; return s
    V = ((0, 0), (1, 0), (0, 1)); f = [[1, 1, 1], [v[0] for v in V], [v[1] for v in V]]
    def products(A, density=True):                 # L2 products of 1, x, t over a triangle, in coordinates y with (x,t) = A y
        w = F(1, 24)/abs(det(A))*(root(abs(det(pull(g, A)))) if density else 1)
        return [[w*(sum(a*b for a, b in zip(u, v)) + sum(u)*sum(v)) for v in f] for u in f]
    M = products(one)
    assert M == products(boost) == products(other)                        # the density of g makes the product well defined
    assert all(det([r[:k] for r in M[:k]]) > 0 for k in (1, 2, 3))        # it is positive definite on functions
    assert products(other, density=False) != M                            # wrong version: coordinate measure without density
    assert q(g, (1, 0)) == 1 and q(g, (0, 1)) == -1                       # wrong version: g itself is positive on vectors
    # No other form helps on vectors: the isometry doubles (1,1), so an invariant form vanishes there.
    assert pull(g, boost) == g and [sum(row) for row in boost] == [2, 2]
    forms = (((1, 0), (0, 0)), ((0, 1), (1, 0)), ((0, 0), (0, 1)))        # a basis of the symmetric forms
    assert all(q(pull(S, boost), (1, 1)) == 4*q(S, (1, 1)) for S in forms)


def g14_1():
    """Growth (2,3) gives Hausdorff dimension 4, and the weighted formula needs constant ranks."""
    from fractions import Fraction as F
    def d(U, p, j):                                # central differences are exact for coefficients of degree at most 2
        hi, lo = (U([a + e*(k == j) for k, a in enumerate(p)]) for e in (1, -1))
        return [F(a - b, 2) for a, b in zip(hi, lo)]
    def bracket(V, W):
        def U(p):
            v, w, n = V(p), W(p), range(len(p)); dV, dW = ([d(T, p, j) for j in n] for T in (V, W))
            return [sum(v[j]*dW[j][i] - w[j]*dV[j][i] for j in n) for i in n]
        return U
    def rank(M):
        r, k = next(((r, k) for r in M for k in range(len(r)) if r[k]), (0, 0))
        return 1 + rank([[a - F(s[k])/r[k]*b for a, b in zip(s, r)] for s in M if s is not r]) if r else 0
    def growth(D, p):                              # ranks at p of the spans of brackets of length at most 1, 2, 3
        L2 = [bracket(*D)]; L3 = [bracket(a, L2[0]) for a in D]
        return tuple(rank([V(p) for V in L]) for L in (D, D + L2, D + L2 + L3))
    def weight(d): return sum(i*(b - a) for i, (a, b) in enumerate(zip((0,) + d, d), 1))
    heisenberg = [lambda p: [1, 0, -p[1]], lambda p: [0, 1, p[0]]]        # symmetric coordinates, third one is 2z - xy
    martinet = [lambda p: [1, 0, 0], lambda p: [0, 1, p[0]**2]]
    engel = [lambda p: [1, 0, 0, 0], lambda p: [0, 1, p[0], F(p[0]**2, 2)]]
    P = [(x, y, 2, 5) for x in (-2, 0, 1) for y in (0, 3)]
    assert {growth(heisenberg, p[:3]) for p in P} == {(2, 3, 3)} and weight((2, 3)) == 4 > weight((3,)) == 3
    assert {growth(engel, p) for p in P} == {(2, 3, 4)} and weight((2, 3, 4)) == 7
    # Tempting wrong version: apply the formula without constant ranks. The Martinet ranks jump on x = 0.
    assert {p[0]: weight(growth(martinet, p[:3])) for p in P} == {-2: 4, 0: 5, 1: 4}


def i01_1():
    """An extra null point is absorbed on the interval and not on a finite space, and pullback is the
    isometric direction."""
    from fractions import Fraction as Q
    from itertools import product
    # [0,1] with an extra null point "*", shifted along the null sequence 1/2, 1/4, 1/8, ... of the interval.
    def seq(x): return x != "*" and 0 < x < 1 and x.numerator == 1 and x.denominator & (x.denominator - 1) == 0
    def phi(x): return Q(1, 2) if x == "*" else x / 2 if seq(x) else x
    def psi(y): return y if not seq(y) else "*" if y == Q(1, 2) else 2 * y
    I = [Q(a, b) for b in range(1, 65) for a in range(b + 1)]
    assert all(psi(phi(x)) == x for x in I + ["*"]) and all(phi(psi(y)) == y for y in I)
    assert "*" not in map(phi, I + ["*"])          # phi maps onto the interval alone
    # Only points of a countable null set move, so events keep their measure and phi is a strict isomorphism.
    assert all(phi(x) == x for x in I if not seq(x))
    # Finite spaces with masses m and n, all subsets are events.
    def classes(m): return len({tuple(e * w for e, w in zip(A, m)) for A in product((0, 1), repeat=len(m))})
    def maps(m, n): return [f for f in product(range(len(n)), repeat=len(m)) if all(sum(w for w, y in zip(m, f) if y == j) == n[j] for j in range(len(n)))]
    def strict(m, n): return len(m) == len(n) and any(len(set(f)) == len(n) for f in maps(m, n))
    # Tempting wrong version: equal event classes give a strict isomorphism.
    one, two = (Q(1),), (Q(1), Q(0))
    assert classes(one) == classes(two) == 2 and maps(one, two) and maps(two, one) and not strict(one, two)
    # Pullback is isometric from L2 of the target to L2 of the source. Summing over fibers the other way is not.
    m, n, f = (Q(1, 4), Q(1, 4), Q(1, 2)), (Q(1, 2), Q(1, 2)), (0, 0, 1)
    def sq(g, w): return sum(a * a * b for a, b in zip(g, w))
    assert f in maps(m, n) and all(sq([g[y] for y in f], m) == sq(g, n) for g in product(range(-2, 3), repeat=2))
    assert any(sq([sum(g[i] for i in range(3) if f[i] == y) for y in (0, 1)], n) != sq(g, m) for g in product((0, 1), repeat=3))


def i02_1():
    """Homomorphisms of measure algebras run against the maps and forget null points."""
    from fractions import Fraction as Q
    from itertools import combinations, product
    laws = [tuple(Q(x, 4) for x in c) for k in (1, 2, 3) for c in product(range(5), repeat=k) if sum(c) == 4]
    def atoms(m): return [x for x in range(len(m)) if m[x]]
    def mass(m, A): return sum((m[x] for x in A), Q(0))
    def maps(m, n):                                # f: X -> Y that pushes the law m to the law n
        return [f for f in product(range(len(n)), repeat=len(m)) if all(mass(m, [x for x in range(len(m)) if f[x] == y]) == n[y] for y in range(len(n)))]
    def homs(n, m):                                # event classes of Y -> event classes of X, given by the images of atoms
        top = frozenset(atoms(m)); S = [frozenset(c) for k in range(len(top) + 1) for c in combinations(sorted(top), k)]
        return {h for h in product(S, repeat=len(atoms(n))) if all(not a & b for a, b in combinations(h, 2))
                and frozenset().union(*h) == top and all(mass(m, a) == n[y] for a, y in zip(h, atoms(n)))}
    def inverse(f, m, n): return tuple(frozenset(x for x in atoms(m) if f[x] == y) for y in atoms(n))
    two_maps_one_hom = 0
    for m in laws:
        for n in laws:
            F, H = maps(m, n), homs(n, m)
            assert {inverse(f, m, n) for f in F} == H                  # inverse image reaches every homomorphism
            assert len(F) == len(H) * len(n) ** (len(m) - len(atoms(m)))   # maps differ only on null points
            two_maps_one_hom += len(F) > len(H)
    # Tempting wrong versions: the homomorphism determines the map, or event classes travel forward with their mass.
    assert two_maps_one_hom > 0
    half, point = (Q(1, 2), Q(1, 2)), (Q(1),)
    assert maps(half, point) == [(0, 0)] and mass(half, [0]) != mass(point, [0]) and homs(half, point) == set()


def i03_1():
    """Linear symmetries of N(0,Σ) form a conjugate of O(n), and marginals do not fix the covariance."""
    from fractions import Fraction as Q
    from itertools import product
    def mul(A, B): return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def T(A): return [list(r) for r in zip(*A)]
    def cov(L):                                    # covariance of L e by enumeration, e uniform on {-1,1}^k. L Z has the same one.
        X = [[sum(a * b for a, b in zip(r, e)) for r in L] for e in product((-1, 1), repeat=len(L[0]))]
        return [[Q(sum(x[i] * x[j] for x in X)) / len(X) for j in range(len(L))] for i in range(len(L))]
    one, D, Dinv = [[1, 0], [0, 1]], [[1, 0], [0, 2]], [[1, 0], [0, Q(1, 2)]]
    R = [[Q(3, 5), Q(-4, 5)], [Q(4, 5), Q(3, 5)]]  # a rotation
    S = cov(D); A = mul(mul(D, R), Dinv)           # S = diag(1,4), D is its square root
    assert S == [[1, 0], [0, 4]] and mul(R, T(R)) == one
    # A pushes N(0,S) to itself and is not orthogonal: the linear symmetries are D O(2) D^-1.
    assert cov(mul(A, D)) == mul(mul(A, S), T(A)) == S and mul(A, T(A)) != one
    # Tempting wrong versions: orthogonal maps stabilize S, or the pushed covariance is A^T S A.
    assert cov(mul(R, D)) != S and mul(R, S) != mul(S, R) and mul(mul(T(A), S), A) != S
    for F in ([[-1, 0], [0, 1]], [[1, 0], [0, -1]]):    # orthogonal maps that commute with S do stabilize it
        assert mul(F, S) == mul(S, F) and cov(mul(F, D)) == S
    # Check: (U,U) and (U,V) have equal one-coordinate laws and covariance ranks one and two.
    UU, UV = cov([[1, 0], [1, 0]]), cov(one)
    assert UU[0][0] == UU[1][1] == UV[0][0] == UV[1][1] == 1
    assert UU[0][0] * UU[1][1] - UU[0][1] * UU[1][0] == 0 != UV[0][0] * UV[1][1] - UV[0][1] * UV[1][0]


def i04_1():
    """Covariance min(s,t) decides by its energy which translations are admissible."""
    from fractions import Fraction as Q
    from itertools import product
    def solve(M, h):                               # x with M x = h, exact elimination for a positive definite M
        n = len(h); B = [list(map(Q, r)) + [Q(b)] for r, b in zip(M, h)]
        for c in range(n):
            B[c] = [x / B[c][c] for x in B[c]]
            for i in range(n):
                if i != c: B[i] = [x - B[i][c] * y for x, y in zip(B[i], B[c])]
        return [r[n] for r in B]
    def cov(ts): return [[min(s, t) for t in ts] for s in ts]
    def energy(ts, h): return sum(a * b for a, b in zip(h, solve(cov(ts), h)))    # sup of l(h)^2 / Var(l) over evaluations l
    def slope(ts, h): return sum((b - a) ** 2 / (t - s) for s, t, a, b in zip([Q(0)] + ts, ts, [Q(0)] + h, h))
    # Covariance of a scaled sign walk with 4 steps at times 1/2 and 1, as in the Check.
    W = [[sum(e[:2]), sum(e)] for e in product((-1, 1), repeat=4)]
    C = [[Q(sum(w[i] * w[j] for w in W), 4 * len(W)) for j in (0, 1)] for i in (0, 1)]
    assert C == cov([Q(1, 2), Q(1)]) == [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1)]]
    # h(t) = t has energy one on every set of times that contains 1: an admissible Cameron-Martin translation.
    for ts in ([Q(1)], [Q(1, 2), Q(1)], [Q(1, 7), Q(1, 3), Q(5, 6), Q(1)]):
        assert energy(ts, ts) == slope(ts, ts) == 1
    # Tempting wrong version: any continuous path from zero is admissible. h(t) = sqrt(t) has unbounded energy.
    def root(n): return [Q(1, 4 ** k) for k in range(n, -1, -1)], [Q(1, 2 ** k) for k in range(n, -1, -1)]
    E = [energy(*root(n)) for n in range(0, 10, 3)]
    assert E == [slope(*root(n)) for n in range(0, 10, 3)] == [1, 2, 3, 4]


def i06_1():
    """Finite optimal transport on two outcomes, and W₁ stays at one along the weakly convergent laws of
    I05."""
    from fractions import Fraction as Q
    from itertools import permutations
    # Laws are lists of N atoms of mass 1/N, so some matching of atoms is an optimal coupling (Birkhoff). Value: W_p^p.
    def cost(xs, ys, p): return min(sum(abs(x - y) ** p for x, y in zip(xs, s)) for s in permutations(ys)) / Q(len(xs))
    def two(k, N): return [0] * (N - k) + [1] * k  # mass k/N on the second of two outcomes at distance 1
    for p in (1, 2, 3):
        for N in range(1, 6):
            assert all(cost(two(s, N), two(t, N), p) == Q(abs(s - t), N) for s in range(N + 1) for t in range(N + 1))
            d = [cost(two(k, N), two(k + 1, N), p) for k in range(N)]       # p-th powers of the diameters of N equal pieces
            assert sum(d) == 1 and sum(x * x for x in d) == Q(1, N)         # exponent p keeps the cover sum, 2p sends it to 0
        # Equal costs to both Dirac laws force mass 1/2, and this law is a midpoint for p = 1 only.
        mid = [k for k in range(5) if cost(two(0, 4), two(k, 4), p) == cost(two(k, 4), two(4, 4), p) == Q(1, 2 ** p)]
        assert mid == ([2] if p == 1 else [])
    # The laws of I05: mass 1-1/n at 0 and 1/n at n. Bounded functions converge, transport costs do not.
    for n in range(1, 7):
        mu = [0] * (n - 1) + [n]
        for f in (lambda x: x % 3 - 1, lambda x: Q(1, 1 + x), lambda x: (-1) ** x):         # sup norm 1
            assert abs(sum(map(f, mu)) / Q(n) - f(0)) <= Q(2, n)
        assert cost(mu, [0] * n, 1) == 1 and cost(mu, [0] * n, 2) == n
    # Tempting wrong versions: the independent product is optimal, or W_p^p without the root is a distance.
    assert Q(sum(abs(x - y) for x in two(2, 4) for y in two(2, 4)), 16) == Q(1, 2) and cost(two(2, 4), two(2, 4), 1) == 0
    assert cost([0], [2], 1) == cost([0], [1], 1) + cost([1], [2], 1) and cost([0], [2], 2) > cost([0], [1], 2) + cost([1], [2], 2)


def i06_2():
    """W₂ on the line has an isometry that no isometry of the line induces."""
    from fractions import Fraction as Q
    from itertools import combinations_with_replacement, permutations
    def cost(xs, ys, p):                           # W_p^p for laws given by equally many equal atoms on the line
        return min(sum(abs(x - y) ** p for x, y in zip(xs, s)) for s in permutations(ys)) / Q(len(xs))
    def mean(xs): return Q(sum(xs), len(xs))
    def flip(xs): return sorted(2 * mean(xs) - x for x in xs)       # reflect a law about its own mean
    def push(g, xs): return sorted(g(x) for x in xs)
    laws = [list(c) for c in combinations_with_replacement(range(4), 3)]
    pairs = [(a, b) for a in laws for b in laws]
    # A surjective isometry of the base induces an isometry for every p.
    assert all(cost(push(lambda x: 5 - x, a), push(lambda x: 5 - x, b), p) == cost(a, b, p) for a, b in pairs for p in (1, 2, 3))
    # W_2^2 splits into the squared distance of the means and the cost between the centered laws.
    def center(xs): return [x - mean(xs) for x in xs]
    assert all(cost(a, b, 2) == (mean(a) - mean(b)) ** 2 + cost(center(a), center(b), 2) for a, b in pairs)
    # So flip is an isometry for p = 2. It fixes every Dirac law, so only the identity of the base could induce it.
    assert all(cost(flip(a), flip(b), 2) == cost(a, b, 2) for a, b in pairs)
    assert all(flip([x] * 3) == [x] * 3 for x in range(4))
    # Tempting wrong version: every isometry of the Wasserstein space comes from the base.
    assert any(flip(a) != a for a in laws)
    # The exponent matters: flip is no isometry for p = 1.
    assert any(cost(flip(a), flip(b), 1) != cost(a, b, 1) for a, b in pairs)


def i07_1():
    """Relative entropy never rises under a stochastic map, Shannon entropy never rises under merging but
    can rise under other stochastic maps."""
    from fractions import Fraction as F
    from itertools import product
    from math import prod
    def push(T, p): return [sum(t*x for t, x in zip(r, p)) for r in T]
    def eD(p, q, N): return prod((a/b)**int(N*a) for a, b in zip(p, q))   # exp(N·D(p∥q)), N clears denominators of p
    def eH(p, N): return prod((1/a)**int(N*a) for a in p if a)             # exp(N·H(p))
    laws = [(F(a, 6), F(b, 6), F(6-a-b, 6)) for a in range(1, 5) for b in range(1, 6-a)]
    cols = [(F(1), F(0)), (F(0), F(1)), (F(1, 2), F(1, 2))]                # a column is the image of one outcome
    for p, q in product(laws, laws):
        d = eD(p, q, 12)
        assert d >= 1 and (d == 1) == (p == q)                             # D ≥ 0, zero only for p = q
        for c in product(cols, repeat=3):
            T = [[x[j] for x in c] for j in (0, 1)]
            if not all(map(any, T)): continue                              # keep the interior in the interior
            assert eD(push(T, p), push(T, q), 12) <= d                     # D never rises under a stochastic map
            if all(x in (0, 1) for r in T for x in r): assert eH(push(T, p), 12) <= eH(p, 12)
    p, q = (F(1, 2), F(1, 4), F(1, 4)), (F(1, 4), F(1, 2), F(1, 4))
    assert eD(p, q, 4) == eD(q, p, 4) == 2                                 # log(2)/4 in both orders for this pair
    a, b = (F(1, 2), F(1, 2)), (F(1, 4), F(3, 4))
    assert eD(a, b, 4) != eD(b, a, 4)                                      # D is not symmetric in general
    half, r = [[F(1, 2)]*2]*2, (F(5, 6), F(1, 6))
    assert eH(push(half, r), 6) > eH(r, 6)                                 # a stochastic map can raise H


def i08_1():
    """The Fisher matrix has the rank of the differential, and a singular matrix does not exclude
    identifiability."""
    from fractions import Fraction as F
    from itertools import product
    def fisher(J, p):                       # J[i][a] = ∂pᵢ/∂θₐ, the matrix is Σ ∂ₐpᵢ ∂ᵦpᵢ / pᵢ
        k = range(len(J[0])); return [[sum(r[a]*r[b]/x for r, x in zip(J, p)) for b in k] for a in k]
    def rank(M):
        M = [r[:] for r in M]; r = 0
        for c in range(len(M[0])):
            k = next((i for i in range(r, len(M)) if M[i][c]), None)
            if k is None: continue
            M[r], M[k] = M[k], M[r]
            M = [v if i == r else [x-v[c]/M[r][c]*y for x, y in zip(v, M[r])] for i, v in enumerate(M)]; r += 1
        return r
    for s in (F(1, 2), F(1, 5), F(9, 10)):  # logistic Bernoulli model in a+b, both derivatives equal s(1−s)
        d = s*(1-s); M = fisher([[d, d], [-d, -d]], [s, 1-s])
        assert M == [[d, d], [d, d]] and rank(M) == 1 != len(M)            # rank one, two parameters
    p = (F(1, 2), F(1, 3), F(1, 6))         # three outcomes, two parameters: rank of the differential
    for u, v in product(product((-1, 0, 1, 2), repeat=2), repeat=2):
        J = [[F(a), F(b)] for a, b in (*zip(u, v), (-sum(u), -sum(v)))]
        assert rank(fisher(J, p)) == rank(J)
    s = lambda t: F(1, 2)+t**3              # injective in t, yet the Fisher matrix is singular at t = 0
    at = lambda t: fisher([[3*t*t], [-3*t*t]], (s(t), 1-s(t)))[0][0]
    assert len({s(F(k, 10)) for k in range(-7, 8)}) == 15 and at(F(1, 10)) > 0 == at(F(0))
    # two pairs of Bernoulli laws (x², y²) at Fisher distance 2·arccos(24/25) with different total variation
    arcs = ((F(4, 5), F(3, 5)), (F(3, 5), F(4, 5))), ((F(33, 65), F(56, 65)), (F(16, 65), F(63, 65)))
    assert {x[0]*y[0]+x[1]*y[1] for x, y in arcs} == {F(24, 25)} and len({abs(x[0]**2-y[0]**2) for x, y in arcs}) == 2


def i09_1():
    """Splitting preserves the Fisher–Rao form, permutation symmetry alone does not determine it, and it is
    unbounded at the faces."""
    from fractions import Fraction as F
    from itertools import permutations, product
    g = lambda p, u: sum(x*x/a for x, a in zip(u, p))      # Fisher–Rao form on tangent vectors
    e = lambda p, u: sum(x*x for x in u)                   # Euclidean form, also defined on the open simplex
    merge = lambda v: (v[0]+v[1], v[2])
    split = lambda v, t: (t*v[0], (1-t)*v[0], v[1], v[2])  # split outcome 1 in the fixed proportion t : 1−t
    P = [(F(a, 7), F(b, 7), F(7-a-b, 7)) for a in range(1, 6) for b in range(1, 7-a)]
    U = [(F(a), F(b), F(-a-b)) for a, b in product(range(-2, 3), repeat=2) if (a, b) != (0, 0)]
    for p, u in product(P, U):
        for s in permutations(range(3)):
            for m in (g, e): assert m([p[i] for i in s], [u[i] for i in s]) == m(p, u)
        assert g(merge(p), merge(u)) <= g(p, u) == g(split(p, F(1, 3)), split(u, F(1, 3)))
    assert any(e(merge(p), merge(u)) > e(p, u) for p, u in product(P, U))   # permutation symmetry does not single out g
    # on two outcomes alone the Euclidean form is monotone as well: columns (a,1−a), (b,1−b) send (1,−1) to (a−b,b−a)
    assert all(e(None, (a-b, b-a)) <= e(None, (1, -1)) for a, b in product([F(k, 5) for k in range(6)], repeat=2))
    # square-root map: p = x² with |x| = 1 and x·y = 0 for the velocity y of x, so u = 2xy
    x, y = (F(1, 3), F(2, 3), F(2, 3)), (F(2), F(-1), F(0))
    p, u = [a*a for a in x], [2*a*b for a, b in zip(x, y)]
    assert sum(p) == 1 and sum(u) == 0
    assert g(p, u) == sum((2*b)**2 for b in y) != sum(b*b for b in y)       # radius two, not the unit sphere
    # towards the face p₁ = 0 the form g is unbounded, while the Euclidean form extends
    near = lambda n: (F(1, n), F(n-1, 2*n), F(n-1, 2*n))
    assert all(g(near(n), (2, -1, -1)) > 4*n and e(near(n), (2, -1, -1)) == 6 for n in (10, 100, 1000))


def i10_1():
    """Variation of information is a metric on partitions when every outcome has positive mass."""
    from fractions import Fraction as F
    from itertools import product
    from math import prod
    def partitions(n):                      # labels in order of first appearance, one word per partition
        S = [()]
        for _ in range(n): S = [s+(k,) for s in S for k in range(max(s, default=-1)+2)]
        return S
    def eH(P, w):                           # exp(N·H(P)) for integer masses w with sum N, and 0⁰ = 1
        m = {}
        for l, x in zip(P, w): m[l] = m.get(l, 0)+x
        return F(sum(w)**sum(w), prod(x**x for x in m.values()))
    def eVI(P, Q, w): return eH(tuple(zip(P, Q)), w)**2/(eH(P, w)*eH(Q, w))   # VI = 2H(P∨Q) − H(P) − H(Q)
    S = partitions(4); assert len(S) == 15
    for w in ((1, 1, 1, 1), (1, 2, 3, 4)):
        d = {(P, Q): eVI(P, Q, w) for P, Q in product(S, S)}
        assert all(v >= 1 and (v == 1) == (P == Q) and v == d[Q, P] for (P, Q), v in d.items())
        assert all(d[P, R] <= d[P, Q]*d[Q, R] for P, Q, R in product(S, S, S))   # triangle inequality
    A, B, w = (0, 0, 1, 1), (0, 1, 0, 1), (1, 1, 1, 1)
    assert eH(A, w) == eH(B, w) == 2**4 and eVI(A, B, w) == 2**8                 # log 2 each, VI = 2 log 2
    assert eVI(A, B, w) == eH(A, w)*eH(B, w) and eVI(A, (0, 0, 0, 0), w) == eH(A, w)
    # an outcome of mass zero makes two different partitions indistinguishable
    assert eVI((0, 1, 0), (0, 1, 1), (1, 1, 0)) == 1
    # masses must be preserved: exchanging outcomes 1 and 3 of (1,2,3) moves a distance
    s = lambda P: (P[2], P[1], P[0])
    assert eVI((0, 0, 1), (0, 0, 0), (1, 2, 3)) != eVI(s((0, 0, 1)), (0, 0, 0), (1, 2, 3))


def i12_1():
    """The Gibbs law minimizes mean energy minus H/β for entropy in nats and not for entropy in bits."""
    from fractions import Fraction as F
    from math import exp, prod
    N = 30
    grid = [(F(a, N), F(b, N), F(N-a-b, N)) for a in range(N+1) for b in range(N+1-a)]   # laws, zeros allowed
    # β = 1 and energies 0, log 2, log 6, so the weights exp(−E) are rational
    w = (F(1), F(1, 2), F(1, 6)); Z = sum(w); p = tuple(x/Z for x in w)
    f = lambda q: prod((x/y)**int(N*x) for x, y in zip(q, w) if x)     # exp(N·(mean energy − H)), H in nats
    D = lambda q: prod((x/y)**int(N*x) for x, y in zip(q, p) if x)     # exp(N·D(q∥p))
    assert p in grid and f(p) == Z**-N                                 # the minimum is −log Z
    for q in grid: assert f(q) == f(p)*D(q) and (f(q) > f(p) or q == p)
    # same functional with H in bits, energies 0 and 1, β = 1: 2^(N·(q₁ − H₂(q))) is rational
    bits = lambda k: 2**k*prod(F(x, N)**x for x in (k, N-k) if x)
    best = min(range(N+1), key=bits)
    assert F(best, N) == F(1, 3) and sum(bits(k) == bits(best) for k in range(N+1)) == 1
    assert abs(F(best, N-best)-exp(-1)) > F(1, 10)                     # ratio 1/2, the Gibbs ratio is exp(−1)


def i14_1():
    """The KMS identity holds at iβ, fails at −iβ, and the state determines H only at fixed β."""
    from fractions import Fraction as F
    from itertools import product
    def mul(*M):
        A = M[0]
        for B in M[1:]: A = [[sum(x*y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
        return A
    tr = lambda A: A[0][0]+A[1][1]
    W = [[F(17, 25), F(6, 25)], [F(6, 25), F(33, 25)]]                 # exp(−βH), symmetric and not diagonal
    d = W[0][0]*W[1][1]-W[0][1]**2; assert d > 0 < tr(W)
    V = [[W[1][1]/d, -W[0][1]/d], [-W[0][1]/d, W[0][0]/d]]             # exp(βH)
    rho = [[x/tr(W) for x in r] for r in W]
    unit = [[[F((i, j) == (a, b)) for b in (0, 1)] for a in (0, 1)] for i, j in product((0, 1), repeat=2)]
    pairs = list(product(unit, unit)); phi = lambda *M: tr(mul(rho, *M))
    assert all(phi(A, W, B, V) == phi(B, A) for A, B in pairs)         # α(iβ)(B) = exp(−βH) B exp(βH)
    assert any(phi(A, V, B, W) != phi(B, A) for A, B in pairs)         # the opposite sign −iβ fails
    assert any(phi(A, B) != phi(B, A) for A, B in pairs)               # φ is no trace
    # a second faithful state violates the identity for the same dynamics
    mix = lambda *M: tr(mul(*M))/2
    assert any(mix(A, W, B, V) != mix(B, A) for A, B in pairs)
    # β must be fixed: β = 2, H = diag(0,1) and β = 1, H = diag(0,2) have the same weights
    b1, H1, b2, H2 = 2, (0, 1), 1, (0, 2)
    assert [b1*x for x in H1] == [b2*x for x in H2] and len({x-y for x, y in zip(H1, H2)}) == 2


def j01_1():
    """Affine maps over 𝔽₂ and 𝔽₃: a frame fixes them, and two-point combinations suffice over 𝔽₃ but say
    nothing over 𝔽₂."""
    from itertools import product
    def affine(q):
        P = list(product(range(q), repeat=2)); at = {p: i for i, p in enumerate(P)}
        def rules(k):   # affine combinations of k points: nonzero weights with sum 1, and the resulting point
            return [(w, xs, at[tuple(sum(a*P[i][c] for a, i in zip(w, xs)) % q for c in (0, 1))])
                    for w in product(range(1, q), repeat=k) if sum(w) % q == 1
                    for xs in product(range(len(P)), repeat=k)]
        keep = lambda f, R: all((f[j] - sum(a*f[i] for a, i in zip(w, xs))) % q == 0 for w, xs, j in R)
        two, three = rules(2), rules(3)
        A = [f for f in product(range(q), repeat=len(P)) if keep(f, two)]
        B = [f for f in A if keep(f, three)]
        linear_plus_constant = {tuple((a*x + b*y + c) % q for x, y in P) for a, b, c in product(range(q), repeat=3)}
        return A, B, linear_plus_constant, [at[p] for p in ((0, 0), (1, 0), (0, 1))]
    for q in (2, 3):
        A, B, L, frame = affine(q)
        assert set(B) == L and len(B) == q**3                            # maps from the affine plane to the line
        assert len({tuple(f[i] for i in frame) for f in B}) == len(B)    # values on an affine frame fix the map
        assert len({tuple(f[i] for i in frame[:2]) for f in B}) < len(B) # values on two points do not
        # combinations of two points (midpoints over F_3) are enough for q = 3 and no condition at all for q = 2
        assert (len(A) == len(B)) == (q == 3)
        assert (len(A) == q**(q*q)) == (q == 2)


def j12_1():
    """Marking a line in the projective plane over 𝔽₂ and 𝔽₃ leaves the affine group, parallel lines meet on
    it, and three points fix a map only over 𝔽₂."""
    from itertools import product
    for q in (2, 3):
        V = [v for v in product(range(q), repeat=3) if any(v)]
        same = lambda u, v: any(all((a - l*b) % q == 0 for a, b in zip(u, v)) for l in range(1, q))
        far = [v for v in V if v[2] == 0]                      # the marked line Z = 0
        scalar = stab = three = four = 0
        for a, b, c, d, e, f, g, h, k in product(range(q), repeat=9):
            if (a*(e*k - f*h) - b*(d*k - f*g) + c*(d*h - e*g)) % q == 0: continue
            act = lambda v: ((a*v[0] + b*v[1] + c*v[2]) % q, (d*v[0] + e*v[1] + f*v[2]) % q, (g*v[0] + h*v[1] + k*v[2]) % q)
            fixes = lambda S: all(same(act(v), v) for v in S)
            stab += all(act(v)[2] == 0 for v in far)
            if fixes([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
                three += 1; four += fixes([(1, 1, 1)]); scalar += fixes(V)
        linear = (q*q - 1)*(q*q - q)                           # order of GL(2,q)
        assert scalar == q - 1                                 # only scalar matrices act trivially
        assert stab//scalar == q*q*linear                      # marking Z = 0 leaves the affine group of the plane
        assert stab//scalar != linear                          # and more than its linear part
        assert four == scalar                                  # four points in general position fix the map
        assert (three == scalar) == (q == 2)                   # three points do so over F_2, not over F_3
        meet = [v for v in V if v[1] == 0 and (v[1] - v[2]) % q == 0]
        assert meet == [(x, 0, 0) for x in range(1, q)]        # closures of y=0 and y=1 share only [1:0:0]


def j13_1():
    """Three projective circles: an invariant point gives an affine structure only if the developing image
    avoids it, compact does not mean complete, and n = 0 is the exception."""
    from fractions import Fraction as F
    from itertools import product
    from math import gcd
    # circles with a projective structure: holonomy generator in GL(2) and developing image in RP^1
    S = {"R/Z": (((1, 1), (0, 1)), lambda x, y: y != 0), "Hopf": (((2, 0), (0, 1)), lambda x, y: x*y > 0),
         "RP1": (((1, 0), (0, 1)), lambda x, y: True)}
    pts = [(x, y) for x in range(-6, 7) for y in range(7) if gcd(x, y) == 1 and (y > 0 or x > 0)]
    act = lambda M, p: tuple(sum(a*b for a, b in zip(r, p)) for r in M)
    invariant, affine, complete = {}, {}, {}
    for name, (M, image) in S.items():
        assert all(image(*act(M, p)) == image(*p) for p in pts)
        invariant[name] = [h for h in pts if act(M, h)[0]*h[1] == act(M, h)[1]*h[0]]
        affine[name] = [h for h in invariant[name] if not image(*h)]
        complete[name] = [h for h in affine[name] if all(image(*p) for p in pts if p != h)]
        for h in affine[name]:                                    # the holonomy is affine on the complement of h
            t = lambda p: F(h[0]*p[0] + h[1]*p[1], h[0]*p[1] - h[1]*p[0])
            D = [p for p in pts if image(*p)]; a, b = D[:2]; s = (t(act(M, a)) - t(act(M, b)))/(t(a) - t(b))
            assert all(t(act(M, p)) - t(act(M, a)) == s*(t(p) - t(a)) for p in D)
    assert affine == {"R/Z": [(1, 0)], "Hopf": [(0, 1), (1, 0)], "RP1": []}
    assert affine["R/Z"] == invariant["R/Z"] and affine["Hopf"] == invariant["Hopf"]     # x+1 and 2x have no fixed point in the image
    assert len(invariant["RP1"]) == len(pts)       # in RP^1 every point is invariant and none is avoided
    assert complete == {"R/Z": [(1, 0)], "Hopf": [], "RP1": []}     # the compact Hopf circle is not complete
    for n, w in ((n, w) for n in (0, 1, 2) for w in product(range(3), repeat=n+1) if any(w)):
        points = [v for v in product(range(3), repeat=n+1) if any(v) and sum(a*b for a, b in zip(w, v)) % 3 == 0]
        assert bool(points) == (n >= 1)            # a hyperplane of projective n-space over F_3 is empty only for n = 0


def j03_1():
    """Maurer–Cartan equation for the left-invariant form of the affine group, and a flat linear connection
    with torsion that is no flat Cartan geometry."""
    from fractions import Fraction as F
    def mul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def lin(a, A, b, B): return [[a*x + b*y for x, y in zip(r, s)] for r, s in zip(A, B)]
    I = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    X = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]; Y = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]   # a shear and a translation in aff(2)
    g = lambda s, t: mul(lin(1, I, s, X), lin(1, I, t, Y))                          # a surface in the affine group
    inv = lambda s, t: mul(lin(1, I, -t, Y), lin(1, I, -s, X))
    d = lambda f: lin(F(1, 2), f(1), F(-1, 2), f(-1))      # derivative at 0, exact for entries of degree at most 2
    left = lambda s, t: (mul(inv(s, t), d(lambda e: g(s + e, t))), mul(inv(s, t), d(lambda e: g(s, t + e))))
    right = lambda s, t: (mul(d(lambda e: g(s + e, t)), inv(s, t)), mul(d(lambda e: g(s, t + e)), inv(s, t)))
    def curvature(w, sign=1):                              # (dw + sign/2 [w,w]) on the two coordinate fields at 0
        A, B = w(0, 0)
        dw = lin(1, d(lambda e: w(e, 0)[1]), -1, d(lambda e: w(0, e)[0]))
        return lin(1, dw, sign, lin(1, mul(A, B), -1, mul(B, A)))
    zero = [[0]*3]*3
    assert mul(g(2, 3), inv(2, 3)) == I
    assert curvature(left) == zero                         # Maurer-Cartan equation for the left-invariant form
    assert curvature(right) != zero and curvature(right, -1) == zero   # the right-invariant form needs the other sign
    # affine pair on R^2: linear part and coframe. A flat linear connection with torsion is not a flat Cartan geometry
    twist = lambda x, y: ([[0, 0, 1], [0, 0, 0], [0, 0, 0]], [[0, -1, 0], [1, 0, 1], [0, 0, 0]])
    K = curvature(twist)
    assert all(K[i][j] == 0 for i in (0, 1) for j in (0, 1)) and (K[0][2], K[1][2]) != (0, 0)


def j04_1():
    """Equal right angles force a multiple of the metric, one orthonormal frame does not, and the factor
    four doubles lengths."""
    from fractions import Fraction as F
    from itertools import product
    from math import isqrt
    def rank(M):
        M = [[F(x) for x in r] for r in M]; r = 0
        for c in range(len(M[0])):
            p = next((i for i in range(r, len(M)) if M[i][c]), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]
            for i in range(r + 1, len(M)): M[i] = [x - M[i][c]/M[r][c]*y for x, y in zip(M[i], M[r])]
            r += 1
        return r
    # symmetric forms h on R^n that vanish on every pair of vectors at a right angle for the standard metric
    def forms(n, vectors):
        S = [(i, j) for i in range(n) for j in range(i, n)]
        rows = [[u[i]*v[j] + (i != j)*u[j]*v[i] for i, j in S] for u in vectors for v in vectors if sum(a*b for a, b in zip(u, v)) == 0]
        return len(S) - rank(rows)
    for n in (2, 3):
        V = [v for v in product((-1, 0, 1), repeat=n) if any(v)]
        assert forms(n, V) == 1                                      # equal angles force h = positive multiple of the metric
        assert forms(n, [v for v in V if sum(map(abs, v)) == 1]) == n # one orthonormal frame alone does not
    g = ((4, 1), (1, 9)); ip = lambda c, u, v: c*sum(g[i][j]*u[i]*v[j] for i in (0, 1) for j in (0, 1))
    cos2 = lambda c, u, v: F(ip(c, u, v)**2, ip(c, u, u)*ip(c, v, v)); u, v = (1, 0), (0, 1)
    assert cos2(4, u, v) == cos2(1, u, v) and [isqrt(ip(4, w, w)) for w in (u, v)] == [2*2, 2*3]   # lengths 2, 3 double


def j05_1():
    """The displayed formula is torsion-free with Dg = −2θ⊗g, the other sign and the version with torsion
    fail, and a closed θ with a period is not exact."""
    from fractions import Fraction as F
    from itertools import product
    g = ((2, 1), (1, 3)); gi = ((F(3, 5), F(-1, 5)), (F(-1, 5), F(2, 5)))        # metric at a point and its inverse
    ip = lambda u, v: sum(g[i][j]*u[i]*v[j] for i in (0, 1) for j in (0, 1))
    V = list(product((-1, 0, 2), repeat=2))
    for th in ((1, 0), (2, -3)):
        t = lambda X: th[0]*X[0] + th[1]*X[1]
        sharp = [sum(gi[i][j]*th[j] for j in (0, 1)) for i in (0, 1)]
        def test(A):    # A = D - Levi-Civita. Returns (D is torsion-free, D g = -2 theta g)
            return (all(A(X, Y) == A(Y, X) for X in V for Y in V),
                    all(-ip(A(X, Y), Z) - ip(Y, A(X, Z)) == -2*t(X)*ip(Y, Z) for X in V for Y in V for Z in V))
        weyl = lambda X, Y: [t(X)*Y[i] + t(Y)*X[i] - ip(X, Y)*sharp[i] for i in (0, 1)]
        assert test(weyl) == (True, True)
        assert test(lambda X, Y: [-a for a in weyl(X, Y)]) == (True, False)       # opposite sign of theta
        assert test(lambda X, Y: [t(X)*y for y in Y]) == (False, True)            # same equation, but with torsion
    # theta on a circle cut into 12 arcs, value 1 on each. A change of scale by f replaces theta by theta - df
    N = 12; theta = [1]*N
    change = lambda f: [theta[i] - (f[(i + 1) % N] - f[i]) for i in range(N)]
    for f in (list(range(N)), [i*i % 7 for i in range(N)]):
        assert sum(change(f)) == N                                                # the period survives, so theta - df is never 0
    local = change(list(range(N)))
    assert local[:-1] == [0]*(N - 1) and local[-1] != 0                           # exact on the cut circle, not on the whole one


def j06_1():
    """T¹⁰ is closed, its complex tangent hyperplanes are not, and the Levi signature is defined up to
    exchange."""
    # Fields on Im w = e1|z1|^2+e2|z2|^2, components (d1,d2,db1,db2,S) with S = i d/d(Re w), so conj(S) = -S.
    from itertools import product
    def add(a, b, s=1): return {k: v for k in {*a, *b} if (v := a.get(k, 0)+s*b.get(k, 0))}
    def mul(a, b):
        r = {}
        for (k, v), (l, w) in product(a.items(), b.items()): r = add(r, {tuple(map(sum, zip(k, l))): v*w})
        return r
    def app(X, f):                          # X(f) for a polynomial f in z1,z2,zb1,zb2, monomial = exponent tuple
        r = {}
        for i in range(4): r = add(r, mul(X[i], {k[:i]+(k[i]-1,)+k[i+1:]: v*k[i] for k, v in f.items() if k[i]}))
        return r
    def br(X, Y): return [add(app(X, g), app(Y, f), -1) for f, g in zip(X, Y)]
    def x(i, c=1): return {tuple(int(j == i) for j in range(4)): c}
    one, O = {(0,)*4: 1}, {}
    def signature(e):
        Z = [one, O, O, O, x(2, e[0])], [O, one, O, O, x(3, e[1])]
        C = [O, O, one, O, x(0, -e[0])], [O, O, O, one, x(1, -e[1])]
        L = [[br(a, c) for c in C] for a in Z]                   # brackets of T10 with its conjugate have only an S component
        assert br(*Z) == [O]*5 and all(l[:4] == [O]*4 for r in L for l in r) and L[0][1][4] == L[1][0][4] == O
        d = [L[j][j][4].get((0,)*4, 0) for j in (0, 1)]; assert 0 not in d     # T10 closed, tangent hyperplanes not integrable
        return sum(t > 0 for t in d), sum(t < 0 for t in d)
    assert signature((1, 1)) == signature((-1, -1))[::-1] != signature((-1, -1))   # w -> -w exchanges the two quadrics
    assert sorted(signature((1, -1))) != sorted(signature((1, 1)))                 # the unordered pair is an invariant
    assert br([one, O, O, O, O], [O, one, x(0), O, O]) == [O, O, one, O, O]        # a rank-two bundle that is not closed


def j07_1():
    """Twistor integrability needs W₊=0 for orientation-compatible complex structures, tested on S⁴ and ℂP²."""
    # Vertical part of the Nijenhuis tensor of the standard twistor structure at orthogonal complex structures j of R^4.
    from itertools import permutations, product, combinations
    E = range(4); I = [[int(i == j) for j in E] for i in E]
    def mul(A, B): return [[sum(A[i][k]*B[k][j] for k in E) for j in E] for i in E]
    def lin(a, A, b, B): return [[a*x+b*y for x, y in zip(r, s)] for r, s in zip(A, B)]
    def com(A, B): return lin(1, mul(A, B), -1, mul(B, A))
    def ap(A, v): return [sum(a*b for a, b in zip(r, v)) for r in A]
    def round4(x, y): return [[x[i]*y[k]-y[i]*x[k] for k in E] for i in E]      # curvature of the round four-sphere
    J0 = [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]
    def fubini(x, y):                                                           # CP2, holomorphic sectional curvature 4
        a, b = ap(J0, x), ap(J0, y)
        return lin(1, lin(1, round4(x, y), 1, round4(a, b)), -2*sum(p*q for p, q in zip(a, y)), J0)
    for R, (x, y, z) in product((round4, fubini), combinations(I, 3)):          # first Bianchi identity
        assert not any(map(sum, zip(ap(R(x, y), z), ap(R(y, z), x), ap(R(z, x), y))))
    def integrable(R, j):
        def N(x, y, u, v): return lin(1, com(lin(1, R(u, v), -1, R(x, y)), j), -1, mul(j, com(lin(1, R(u, y), 1, R(x, v)), j)))
        return not any(any(map(any, N(x, y, ap(j, x), ap(j, y)))) for x, y in combinations(I, 2))
    G = [[[s[i]*(p[i] == k) for k in E] for i in E] for p in permutations(E) for s in product((1, -1), repeat=4)]
    Js = [g for g in G if mul(g, g) == lin(-1, I, 0, I)]
    def pf(A): return A[0][1]*A[2][3]-A[0][2]*A[1][3]+A[0][3]*A[1][2]
    plus, minus = [[j for j in Js if pf(j) == s*pf(J0)] for s in (1, -1)]       # J0 fixes the orientation
    assert len(plus) == len(minus) == 6 and all(integrable(round4, j) for j in Js)
    assert all(integrable(fubini, j) for j in minus)        # W- = 0: the opposite twistor space is complex
    assert not all(integrable(fubini, j) for j in plus)     # W+ != 0: the orientation-compatible one is not


def j08_1():
    """AdS₅ boundary metric from the hyperboloid, and null infinity excluded by nondegeneracy only."""
    # Rational points only: (cos, sin) = ((1-p^2)/(1+p^2), 2p/(1+p^2)).
    from fractions import Fraction as F
    ETA = [-1, -1, 1, 1, 1, 1]
    def cs(p): p = F(p); return (1-p*p)/(1+p*p), 2*p/(1+p*p)
    def det(M): return 1 if not M else sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))
    def gram(eta, B): return [[sum(e*a*b for e, a, b in zip(eta, u, v)) for v in B] for u in B]
    def diag(*d): return [[d[i]*(i == j) for j in range(len(d))] for i in range(len(d))]
    def ads(l, pr, pt):      # induced metric of -X0^2-X5^2+|X|^2 = -l^2 in the coordinates t, rho and an orthonormal frame of S3
        (c, s), (ct, st) = cs(pr), cs(pt); sec, tan = 1/c, s/c
        n, sph = [F(3, 5), F(4, 5), 0, 0], [[F(-4, 5), F(3, 5), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        assert sum(e*a*a for e, a in zip(ETA, [l*sec*ct, l*sec*st]+[l*tan*a for a in n])) == -l*l
        dt, dr = [-l*sec*st, l*sec*ct, 0, 0, 0, 0], [l*sec*tan*ct, l*sec*tan*st]+[l*sec*sec*a for a in n]
        return gram(ETA, [dt, dr]+[[0, 0]+[l*tan*a for a in v] for v in sph]), c, s
    for l, pr, pt in ((F(2), F(1, 3), F(2, 5)), (F(3, 2), F(9, 10), F(-4, 3))):
        g, c, s = ads(l, pr, pt)
        assert [[c*c/l/l*a for a in r] for r in g] == diag(-1, 1, s*s, s*s, s*s)       # Omega = cos(rho)/l
    c, s = cs(1)                                                 # rho = pi/2: Omega = 0 and dOmega = -s d(rho)/l is nonzero
    assert c == 0 and s == 1 and diag(-1, s*s, s*s, s*s) == diag(-1, 1, 1, 1)          # boundary metric -dt^2+dS3
    # Minkowski space with Omega = cos T+cos R and rescaled metric -dT^2+dR^2+sin^2 R dS2 at null infinity T+R = pi
    cR, sR = cs(F(1, 2)); cT, sT = -cR, sR
    h = gram([-1, 1, sR*sR, sR*sR], [[1, -1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    assert cT+cR == 0 and sT != 0 and det(h) == 0                # without nondegeneracy null infinity would be admitted


def j09_1():
    """The support function recovers the closed convex hull and nothing finer."""
    # Planar lattice sets. Convex hulls are computed by Caratheodory triangles, independently of support functions.
    from itertools import product, combinations_with_replacement as triples
    def cross(a, b, p): return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    def in_triangle(p, T):
        d = [cross(T[i], T[(i+1) % 3], p) for i in range(3)]
        return not min(d) < 0 < max(d) and all(min(t[i] for t in T) <= p[i] <= max(t[i] for t in T) for i in (0, 1))
    box = list(product(range(-1, 6), repeat=2))
    dirs = [u for u in product(range(-4, 5), repeat=2) if any(u)]        # all edge normals of lattice polygons in [0,4]^2
    def hull(S): return {p for p in box if any(in_triangle(p, T) for T in triples(sorted(S), 3))}
    def h(S, u): return max(u[0]*x+u[1]*y for x, y in S)
    def halfspaces(S, D): return {p for p in box if all(u[0]*p[0]+u[1]*p[1] <= h(S, u) for u in D)}
    seg, dart = {(0, 0), (4, 2)}, {(0, 0), (4, 0), (0, 4), (1, 1)}
    for S in (seg, dart, {(0, 1), (3, 0), (4, 4), (1, 3), (2, 2)}, {(2, 3)}):
        assert halfspaces(S, dirs) == hull(S) == halfspaces(hull(S), dirs)
    assert (2, 1) in halfspaces(seg, dirs)-seg                           # without convexity the set itself is not recovered
    assert halfspaces(seg, [(1, 0), (-1, 0), (0, 1), (0, -1)]) != hull(seg)    # four directions give only the bounding box
    K, L = {(0, 0), (2, 1), (1, 3)}, {(0, 0), (1, 0)}
    M = {(a+c, b+d) for a, b in K for c, d in L}
    assert all(h(M, u) == h(K, u)+h(L, u) for u in dirs)                 # Minkowski sum
    assert any(h(K | L, u) != h(K, u)+h(L, u) for u in dirs)             # the union does not add support functions


def j10_1():
    """Valuation identity for V₀, V₁, V₂ with the normalization of V₁ on segments."""
    # Intrinsic volumes (V0, V1, V2) of a convex polygon, segment (two vertices) or point (one vertex), exact.
    from fractions import Fraction as F
    from math import isqrt
    def V(P):
        E, per = list(zip(P, P[1:]+P[:1])), 0
        for (a, b), (c, d) in E:
            q = (a-c)**2+(b-d)**2; assert isqrt(q)**2 == q; per += isqrt(q)      # a segment is traversed twice
        return 1, F(per, 2), F(abs(sum(a*d-b*c for (a, b), (c, d) in E)), 2)
    def box(a, b, h): return [(a, 0), (b, 0), (b, h), (a, h)]
    def valuation(f, U, I, K, L): return f(U)+f(I) == f(K)+f(L)
    cases = [(box(0, 3, 4), box(1, 2, 4), box(0, 2, 4), box(1, 3, 4)),                      # overlapping slabs
             (box(0, 4, 3), [(0, 0), (4, 3)], [(0, 0), (4, 0), (4, 3)], [(0, 0), (4, 3), (0, 3)])]   # cut along the diagonal
    for c in cases:
        assert all(valuation(lambda P: V(P)[j], *c) for j in range(3))
    U, I, K, L = cases[1]
    assert (V(U)[1], V(I)[1], V(K)[1], V(L)[1]) == (7, 5, 6, 6)
    once = lambda P: V(P)[1]/(2 if len(P) == 2 else 1)                   # half the boundary length with a segment counted once
    assert not valuation(once, U, I, K, L)                               # V1 of a segment has to be its length
    assert not valuation(lambda P: V(P)[1]**2, U, I, K, L)               # continuity and invariance alone give no valuation
    assert all(V([(3*x, 3*y) for x, y in K])[j] == 3**j*V(K)[j] for j in range(3))      # degree j
    a, b, c = V([(0, 0)]), V([(0, 0), (1, 0)]), V(box(0, 1, 1))
    det = a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
    assert det != 0                                                      # V0, V1, V2 are independent, dimension 2+1


def j11_1():
    """Planar Crofton formula with factor 1/2, and the width formula fails without convexity."""
    # Integrals over 0 <= theta < pi and all offsets t. Edge normals are rational unit vectors, so everything is exact.
    from fractions import Fraction as F
    from math import isqrt
    def edges(P): return list(zip(P, P[1:]+P[:1]))
    def length(a, b):
        q = (a[0]-b[0])**2+(a[1]-b[1])**2; assert isqrt(q)**2 == q; return isqrt(q)
    def count(P, m):                 # integral over t of the number of boundary points on x.m = t, by counting crossed edges
        p = [x*m[0]+y*m[1] for x, y in P]; c = sorted(set(p))
        return sum((b-a)*sum((u-(a+b)/2)*(v-(a+b)/2) < 0 for u, v in edges(p)) for a, b in zip(c, c[1:]))
    def width(P, m): p = [x*m[0]+y*m[1] for x, y in P]; return max(p)-min(p)
    def integral(f, P, Q):           # f is linear in u(theta) between consecutive normals of P and Q: evaluate f at the integral of u
        N = {(F(1), F(0))}
        for a, b in edges(P)+edges(Q):
            n = F(b[1]-a[1], length(a, b)), F(a[0]-b[0], length(a, b)); N.add(n if n[1] > 0 else (-n[0], -n[1]))
        N = [(F(1), F(0))]+sorted((n for n in N if n[1] > 0), key=lambda n: -n[0])+[(F(-1), F(0))]
        return sum(f(P, (b[1]-a[1], a[0]-b[0])) for a, b in zip(N, N[1:]))
    def perimeter(P): return sum(length(a, b) for a, b in edges(P))
    for P in ([(0, 0), (4, 0), (0, 3)], [(0, 0), (4, 0), (4, 3), (0, 3)]):
        assert integral(count, P, P)/2 == integral(width, P, P) == perimeter(P)
        assert integral(count, P, P) != perimeter(P)             # the factor 1/2 belongs to dt dtheta on 0 <= theta < pi
    notch, hull = [(0, 0), (8, 0), (8, 6), (4, 3), (0, 6)], [(0, 0), (8, 0), (8, 6), (0, 6)]
    assert integral(count, notch, hull)/2 == perimeter(notch) == 30
    assert integral(width, notch, hull) == perimeter(hull) == 28      # without convexity the widths see only the hull


def n01_1():
    """The bracket of the Check leaves the (0,1) span, and the conjugate variable is what obstructs charts."""
    from fractions import Fraction as Q
    # Fields on C^2 in the frame (d/dz1, d/dz2, d/dw1, d/dw2), w = conjugate of z. Coefficients: {exponents: integer}.
    def add(ps):
        r = {}
        for p in ps:
            for k, c in p.items(): r[k] = r.get(k, 0) + c
        return {k: c for k, c in r.items() if c}
    def mul(p, q, s=1): return add([{tuple(a + b for a, b in zip(k, l)): s * c * e} for k, c in p.items() for l, e in q.items()])
    def der(p, j): return add([{tuple(e - (i == j) for i, e in enumerate(k)): c * k[j]} for k, c in p.items() if k[j]])
    def bracket(X, Y): return [add([mul(X[j], der(Y[i], j), s) for X, Y, s in ((X, Y, 1), (Y, X, -1)) for j in range(4)]) for i in range(4)]
    def conj(X): return [{k[2:] + k[:2]: c for k, c in X[i].items()} for i in (2, 3, 0, 1)]
    def rank(fields, x):                           # rank at the real point z1 = x, z2 = 0, where w1 = x, w2 = 0
        M = [[Q(sum(c * x ** (k[0] + k[2]) for k, c in p.items() if not k[1] + k[3])) for p in X] for X in fields]; r = 0
        for c in range(4):
            i = next((i for i in range(r, len(M)) if M[i][c]), None)
            if i is None: continue
            M[r], M[i] = M[i], M[r]; M[r + 1:] = [[a - R[c] / M[r][c] * b for a, b in zip(R, M[r])] for R in M[r + 1:]]; r += 1
        return r
    O, I, z1, w1 = {}, {(0, 0, 0, 0): 1}, {(1, 0, 0, 0): 1}, {(0, 0, 1, 0): 1}
    V1, V2, H2 = [O, O, I, O], [O, w1, O, I], [O, z1, O, I]          # H2: the same field with z1 in place of its conjugate
    near = [Q(k, 9) for k in range(-8, 9)]
    assert bracket(V1, V2) == [O, I, O, O] and all(rank([V1, V2, bracket(V1, V2)], x) == 3 for x in near)
    assert all(rank([V1, V2, conj(V1), conj(V2)], x) == 4 for x in near)
    assert rank([V1, V2, conj(V1), conj(V2)], Q(1)) == 3              # "near zero" is needed: the splitting fails at |z1| = 1
    assert bracket(V1, H2) == [O, O, O, O] and rank([V1, H2, conj(V1), conj(H2)], Q(1, 2)) == 4   # complementary and integrable


def n03_1():
    """Square and hexagonal lattices have 4 and 6 shortest vectors, so genus does not determine a complex
    torus."""
    from fractions import Fraction as Q
    from itertools import product
    # A lattice in C up to rotation is a positive form (A, B, C): |m w1 + n w2|^2 = A m^2 + 2B mn + C n^2.
    def lengths(G, R=15): return [G[0] * m * m + 2 * G[1] * m * n + G[2] * n * n for m, n in product(range(-R, R + 1), repeat=2) if m or n]
    def shortest(G): v = lengths(G); return v.count(min(v))
    def move(G, a, b, c, d, s):                    # basis (a w1 + b w2, c w1 + d w2), then a homothety with |alpha|^2 = s
        A, B, C = G
        return (s * (A * a * a + 2 * B * a * b + C * b * b), s * (A * a * c + B * (a * d + b * c) + C * b * d), s * (A * c * c + 2 * B * c * d + C * d * d))
    def reduced(G):                                # Gauss reduction, scaled to A = 1: complete up to homothety and reflection
        A, B, C = G
        while True:
            k = round(B / A); B, C = B - k * A, C - 2 * k * B + k * k * A
            if A <= C: return 1, abs(B) / A, C / A
            A, C = C, A
    square, hexagonal = (Q(1), Q(0), Q(1)), (Q(1), Q(1, 2), Q(1))
    moves = [(1, 0, 0, 1, Q(7, 3)), (1, 2, 0, 1, Q(1)), (2, 1, 1, 1, Q(5)), (3, 2, 1, 1, Q(1, 4)), (0, 1, 1, 0, Q(2))]
    for G, n in ((square, 4), (hexagonal, 6)):     # the number of shortest vectors survives every change of basis and scale
        assert all(shortest(move(G, *t)) == n and reduced(move(G, *t)) == reduced(G) for t in moves)
    assert reduced(square) != reduced(hexagonal)   # both quotients have genus one, so genus does not determine the complex torus
    # Tempting converse: equally many shortest vectors do not make two lattices homothetic.
    G, H = (Q(1), Q(0), Q(2)), (Q(1), Q(0), Q(3))
    assert shortest(G) == shortest(H) == 2 and reduced(G) != reduced(H)


def n04_1():
    """A nondegenerate two-form in dimension four need not be closed, and then a Hamiltonian field can fail
    to preserve it."""
    # Forms on R^4 with coordinates x, y, z, t = 0, 1, 2, 3. The entry {(I, (p, q)): c} stands for c exp(p x + q z) dx_I.
    def norm(T):
        r = {}
        for I, k, c in T:
            if len(set(I)) == len(I):
                s = (-1) ** sum(I[a] > I[b] for a in range(len(I)) for b in range(a + 1, len(I)))
                K = (tuple(sorted(I)), k); r[K] = r.get(K, 0) + s * c
        return {K: c for K, c in r.items() if c}
    def wedge(f, g): return norm([(I + J, (k[0] + l[0], k[1] + l[1]), a * b) for (I, k), a in f.items() for (J, l), b in g.items()])
    def d(f): return norm([((i,) + I, k, c * e) for (I, k), c in f.items() for i, e in ((0, k[0]), (2, k[1]))])
    def iota(v, f): return norm([(I[:n] + I[n + 1:], k, (-1) ** n * c) for (I, k), c in f.items() for n in range(len(I)) if I[n] == v])
    def lie(v, f): return norm([(I, k, c) for g in (d(iota(v, f)), iota(v, d(f))) for (I, k), c in g.items()])      # Cartan formula
    one = (0, 0)
    w = {((0, 1), one): 1, ((2, 3), (1, 0)): 1}                      # the form of the Check, dx dy + exp(x) dz dt
    u = {((0, 1), one): 1, ((2, 3), (0, 1)): 1}                      # exp(z) in place of exp(x)
    assert wedge(w, w) == {((0, 1, 2, 3), (1, 0)): 2}                # one term 2 exp(x), so w is nondegenerate everywhere
    assert d(w) == {((0, 2, 3), (1, 0)): 1}                          # so "nondegenerate implies closed" fails in dimension four
    assert wedge(u, u) == {((0, 1, 2, 3), (0, 1)): 2} and d(u) == {} # a nonconstant coefficient alone does not break closedness
    # d/dx is the field with contraction dy, the differential of H = y, for both forms. Its flow preserves only the closed one.
    assert iota(0, w) == iota(0, u) == {((1,), one): 1}
    assert lie(0, u) == {} and lie(0, w) == {((2, 3), (1, 0)): 1}


def n05_1():
    """Diffeomorphisms of the sphere keep the total area up to sign, so dh∧ds and 2dh∧ds are not related
    there, while h ↦ 2h relates them on the infinite cylinder."""
    from fractions import Fraction as Q
    # Sphere in cylinder coordinates: height h in [-1, 1], angle s of period 2 pi. An area form is f(h) dh ds with a polynomial f > 0,
    # stored as {exponent: coefficient}. The map F(h, s) = (p(h), e s) with e = 1 or -1 pulls it back to e f(p(h)) p'(h) dh ds.
    def add(ps):
        r = {}
        for p in ps:
            for k, c in p.items(): r[k] = r.get(k, 0) + c
        return {k: c for k, c in r.items() if c}
    def mul(a, b): return add([{i + j: Q(x) * y} for i, x in a.items() for j, y in b.items()])
    def power(p, n): return {0: Q(1)} if n == 0 else mul(p, power(p, n - 1))
    def der(p): return add([{k - 1: k * c} for k, c in p.items() if k])
    def at(p, h): return sum(c * h ** k for k, c in p.items())
    def pull(f, p, e): return mul(add([mul({0: c}, power(p, n)) for n, c in f.items()]), mul({0: e}, der(p)))
    def area(f): return sum(Q(2 * c) / (k + 1) for k, c in f.items() if k % 2 == 0)                 # total area divided by 2 pi
    cubic, bend = {1: Q(1, 2), 3: Q(1, 2)}, {0: Q(1, 3), 1: 1, 2: Q(-1, 3)}
    maps = [(p, e) for q in ({1: 1}, cubic, bend) for p in (q, mul({0: -1}, q)) for e in (1, -1)]
    for p, e in maps:                              # both poles go to poles and p is strictly monotone
        assert {at(p, 1), at(p, -1)} == {1, -1} and len({at(der(p), Q(k, 10)) > 0 for k in range(-10, 11)}) == 1
    one, two, bent = {0: 1}, {0: 2}, {0: 1, 2: 3}  # total areas 2, 4 and 4
    assert all(area(pull(f, p, e)) == e * at(p, 1) * area(f) for f in (one, two, bent) for p, e in maps)   # a sign, never another factor
    assert area(one) != area(two) and all(pull(two, p, e) != one for p, e in maps)
    assert area(bent) == area(two) and pull(two, cubic, 1) == bent           # equal areas, related by a diffeomorphism
    assert pull(one, {1: 2}, 1) == two             # on the infinite cylinder h -> 2h relates them, both total areas are infinite there


def n06_1():
    """Contact condition, Reeb field under constant and nonconstant factors, and symplectization for dz − x
    dy."""
    from fractions import Fraction as Q
    # Forms on R^4 with coordinates x, y, z, t = 0, 1, 2, 3. The entry {(I, (a, b, e)): c} stands for c x^a exp(b y + e t) dx_I.
    def norm(T):
        r = {}
        for I, k, c in T:
            if len(set(I)) == len(I):
                s = (-1) ** sum(I[a] > I[b] for a in range(len(I)) for b in range(a + 1, len(I)))
                K = (tuple(sorted(I)), k); r[K] = r.get(K, 0) + s * c
        return {K: c for K, c in r.items() if c}
    def up(k, l): return tuple(i + j for i, j in zip(k, l))
    def wedge(f, g): return norm([(I + J, up(k, l), a * b) for (I, k), a in f.items() for (J, l), b in g.items()])
    def d(f): return norm([((i,) + I, up(k, m), c * e) for (I, k), c in f.items() for i, e, m in ((0, k[0], (-1, 0, 0)), (1, k[1], (0, 0, 0)), (3, k[2], (0, 0, 0)))])
    def iota(v, f): return norm([(I[:n] + I[n + 1:], up(k, l), (-1) ** n * a * c) for (I, k), c in f.items() for (i, l), a in v.items() for n in range(len(I)) if I[n] == i])
    def is_reeb(v, f): return iota(v, f) == {((), (0, 0, 0)): 1} and iota(v, d(f)) == {}
    def times(c, k): return {((), k): c}
    o = (0, 0, 0); a = {((2,), o): 1, ((1,), (1, 0, 0)): -1}         # dz - x dy
    assert wedge(a, d(a)) == {((0, 1, 2), o): -1} and wedge({((2,), o): 1}, d({((2,), o): 1})) == {}      # dz alone is integrable
    assert is_reeb({(2, o): 1}, a) and is_reeb({(2, o): Q(1, 2)}, wedge(times(2, o), a)) and not is_reeb({(2, o): 2}, wedge(times(2, o), a))
    b = wedge(times(1, (0, 1, 0)), a)              # exp(y) times the form: same planes, but the Reeb field is not the old one over exp(y)
    assert not is_reeb({(2, (0, -1, 0)): 1}, b) and is_reeb({(2, (0, -1, 0)): 1, (0, (0, -1, 0)): -1}, b)
    W = d(wedge(times(1, (0, 0, 1)), a))           # d(exp(t) a) on R x M
    assert d(W) == {} and wedge(W, W) == {((0, 1, 2, 3), (0, 0, 2)): 2}
    assert wedge(d(a), d(a)) == {}                 # without the factor exp(t) the two-form is degenerate


def fl06_1():
    """Betti numbers and closed nondegenerate forms on the Kodaira–Thurston manifold and on S¹×S³."""
    from fractions import Fraction as Q
    from itertools import combinations as C
    # Left-invariant forms on a four-dimensional Lie group, {increasing indices: coefficient}. D[i] is the exterior derivative of e_i.
    # The invariant complex computes the cohomology of a nilmanifold (Nomizu) and of a compact connected Lie group.
    def norm(T):
        r = {}
        for I, c in T:
            if len(set(I)) == len(I):
                K = tuple(sorted(I)); r[K] = r.get(K, 0) + (-1) ** sum(a > b for a, b in C(I, 2)) * c
        return {K: c for K, c in r.items() if c}
    def wedge(f, g): return norm([(I + J, a * b) for I, a in f.items() for J, b in g.items()])
    def d(f, D): return norm([(I[:n] + J + I[n + 1:], (-1) ** n * c * b) for I, c in f.items() for n in range(len(I)) for J, b in D[I[n]].items()])
    def rank(M):
        if not any(map(any, M)): return 0
        P = next(R for R in M if any(R)); c = next(i for i, x in enumerate(P) if x)
        return 1 + rank([[a - R[c] / P[c] * b for a, b in zip(R, P)] for R in M])
    def rk(p, D): return rank([[Q(d({I: 1}, D).get(J, 0)) for J in C(range(4), p + 1)] for I in C(range(4), p)]) if 0 <= p < 4 else 0
    def betti(D): return [len(list(C(range(4), p))) - rk(p, D) - rk(p - 1, D) for p in range(5)]
    torus, kt, hopf = [{}] * 4, [{}, {}, {(0, 1): -1}, {}], [{(1, 2): -1}, {(0, 2): 1}, {(0, 1): -1}, {}]   # hopf is SU(2) x U(1)
    assert (betti(torus), betti(kt), betti(hopf)) == ([1, 4, 6, 4, 1], [1, 3, 4, 3, 1], [1, 1, 0, 1, 1])     # the last two have b1 odd
    w = {(0, 2): 1, (1, 3): 1}                      # symplectic on Kodaira-Thurston, which has no Kaehler metric because b1 = 3
    assert d(w, kt) == {} and wedge(w, w) == {(0, 1, 2, 3): -2} and d(w, hopf) != {}
    closed = [I for I in C(range(4), 2) if not d({I: 1}, hopf)]     # on S1 x S3 these span the closed invariant two-forms
    assert len(closed) == 6 - rk(2, hopf) == 3 and all(wedge({I: 1}, {J: 1}) == {} for I in closed for J in closed)   # none is nondegenerate


def n13_1():
    """Containment without equality: ℍP² and Gr₂(ℂ⁴) both have a parallel quaternionic span, with holonomy
    algebras of dimension 13 and 7."""
    from fractions import Fraction as F
    from itertools import combinations as C, product
    def mul(A, B): return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def kron(A, B): return [[a * b for a in r for b in s] for r in A for s in B]
    def minus(A, B): return [[a - b for a, b in zip(r, s)] for r, s in zip(A, B)]
    def T(A): return [list(r) for r in zip(*A)]
    def rank(M):
        M = [r for r in M if any(r)]
        if not M: return 0
        c = next(i for i, x in enumerate(M[0]) if x)
        return 1 + rank([[x - F(r[c], M[0][c]) * y for x, y in zip(r, M[0])] for r in M[1:]])
    def holonomy(m, k, units, Q):   # k-planes in F^(m+k). Tangent vectors are m x k matrices over F, written as real matrices.
        E = [[[int((r, c) == (a, b)) for c in range(k)] for r in range(m)] for a, b in product(range(m), range(k))]
        B, ops, moved = [kron(e, u) for e in E for u in units], [], []
        flat = lambda f: [x for Z in B for r in f(Z) for x in r]
        for X, Y in C(B, 2):        # symmetric space: the operators R(X,Y) at one point span the holonomy algebra
            P, S = minus(mul(X, T(Y)), mul(Y, T(X))), minus(mul(T(X), Y), mul(T(Y), X))
            R = lambda Z: minus(mul(P, Z), mul(Z, S))
            ops.append(flat(R)); moved += [flat(lambda Z: minus(R(mul(Z, q)), mul(R(Z), q))) for q in Q]
        return rank(ops), rank([flat(lambda Z: mul(Z, q)) for q in Q] + moved), rank(moved)
    one, i, s = [[1, 0], [0, 1]], [[0, -1], [1, 0]], [[1, 0], [0, -1]]
    H = [kron(one, i), kron(i, s), mul(kron(one, i), kron(i, s))]                     # quaternion units acting on the right
    assert holonomy(2, 1, [kron(one, one)] + H, H) == (10 + 3, 3, 3)                  # HP^2: all of sp(2)+sp(1), Q parallel, no vector of Q fixed
    assert holonomy(2, 2, [one, i], [kron(s, i), kron(i, one), mul(kron(s, i), kron(i, one))]) == (7, 3, 3)    # Gr_2(C^4): Q parallel, 7 < 13


def n27_1():
    """dΩ = 0 kills all torsion of an admissible four-form, a G₂ form needs both equations, and closure is
    not enough for the self-dual form ω²/2."""
    from fractions import Fraction as F; from itertools import combinations as C
    def form(T):                                    # [(indices, coefficient)] as {increasing indices: coefficient}
        r = {}
        for I, c in T:
            if len(set(I)) == len(I): K = tuple(sorted(I)); r[K] = r.get(K, 0) + (-1) ** sum(a > b for a, b in C(I, 2)) * c
        return {K: c for K, c in r.items() if c}
    def wedge(f, g): return form([(I + J, a * b) for I, a in f.items() for J, b in g.items()])
    def star(f, n): return {J: v for I, c in f.items() for J in [tuple(sorted({*range(1, n + 1)} - {*I}))] for v in form([(I + J, c)]).values()}
    def turn(f, a, b): return form([(tuple(y if t == x else t for t in I), s * c) for x, y, s in ((a, b, 1), (b, a, -1)) for I, c in f.items() if x in I])
    def rank(rows):
        P = {}
        for r in rows:
            while r:
                k = min(r)
                if k not in P: P[k] = {K: F(v) / r[k] for K, v in r.items()}; break
                r = {K: v for K in {*r, *P[k]} if (v := r.get(K, 0) - r[k] * P[k].get(K, 0))}
        return len(P)
    def torsion(n, f): return n * rank(turn(f, a, b) for a, b in C(range(1, n + 1), 2))     # dimension of the space of possible ∇f = Σ e^c ⊗ A_c f
    def seen(n, *fs): return rank({(i,) + K: v for i, f in enumerate(fs) for K, v in wedge({(c,): 1}, turn(f, a, b)).items()} for c in range(1, n + 1) for a, b in C(range(1, n + 1), 2))
    read = lambda t: form([(tuple(map(int, w[1:])), int(w[0] + '1')) for w in t.split()])
    phi, cayley = read('+123 +147 +156 +245 +267 -346 +357'), read('+1234 +1256 +1278 +1357 -1368 -1458 -1467 -2358 -2367 -2457 +2468 +3456 +3478 +5678')
    assert torsion(8, cayley) == seen(8, cayley) == 56 and star(cayley, 8) == cayley        # Spin(7): dΩ = 0 kills all of ∇Ω
    assert torsion(7, phi) == seen(7, phi, star(phi, 7)) == 49 and (seen(7, phi), seen(7, star(phi, 7))) == (35, 21)   # G2 needs both equations
    kaehler = read('+1234 +1256 +1278 +3456 +3478 +5678')                                 # ω²/2 is self-dual too, closure leaves 40 dimensions of torsion
    assert star(kaehler, 8) == kaehler and (torsion(8, kaehler), seen(8, kaehler)) == (96, 56)


def n12_1():
    """On the unit S⁶ the vector (∇ᵤJ)v is the tangent part of u×v and has norm one only for v orthogonal to
    both u and Ju."""
    from fractions import Fraction as F
    lines = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5)]      # e_a x e_b = e_c and cyclic: imaginary octonions
    def cross(u, v):
        w = [F(0)] * 7
        for t in lines:
            for a, b, c in (t, t[1:] + t[:1], t[2:] + t[:2]): w[c - 1] += u[a - 1] * v[b - 1] - u[b - 1] * v[a - 1]
        return w
    def dot(u, v): return sum(a * b for a, b in zip(u, v))
    def tangent(x, v): return [a - dot(v, x) * b for a, b in zip(v, x)]
    def D(f, x, u): return [(a - b) / 2 for a, b in zip(f([p + q for p, q in zip(x, u)]), f([p - q for p, q in zip(x, u)]))]   # exact, f has degree two
    def dJ(x, u, v):                                # (∇_u J)v on the unit S^6 with J_x v = x × v, from two derivatives of vector fields
        V = lambda y: tangent(y, v)
        JV = lambda y: cross(y, v)                  # equals y × V(y), because y × y = 0
        assert JV(x) == cross(x, V(x)) and dot(x, x) == 1 and dot(x, u) == 0
        return [a - b for a, b in zip(tangent(x, D(JV, x, u)), cross(x, tangent(x, D(V, x, u))))]
    points = [([F(k, 2) for k in (1, 1, 1, 1, 0, 0, 0)], [F(k, 2) for k in (1, -1, 1, -1, 0, 0, 0)]), ([F(k, 7) for k in (0, 2, 0, 3, 0, 6, 0)], [F(k, 7) for k in (0, 3, 0, -6, 0, 2, 0)])]
    for x, u in points:
        Ju = cross(x, u)
        for k in range(7):
            v = tangent(x, [F(int(j == k)) for j in range(7)]); w = dJ(x, u, v)
            assert w == tangent(x, cross(u, v)) and dot(w, w) == dot(v, v) - dot(u, v) ** 2 - dot(Ju, v) ** 2
            r = [a - dot(u, v) * b - dot(Ju, v) * c for a, b, c in zip(v, u, Ju)]; assert dot(dJ(x, u, r), dJ(x, u, r)) == dot(r, r)   # norm one after scaling
        assert dot(Ju, Ju) == 1 and dot(Ju, u) == 0 and dJ(x, u, u) == dJ(x, u, Ju) == [0] * 7        # so v orthogonal to u alone is not enough


def n08_1():
    """dω and N_J together determine ∇J, and closure or integrability alone misses part of it from complex
    dimension two on."""
    from fractions import Fraction as F
    from itertools import combinations as C
    def rank(rows):                                 # rows are {column: coefficient}
        P = {}
        for r in rows:
            while r:
                k = min(r)
                if k not in P: P[k] = {K: F(v) / r[k] for K, v in r.items()}; break
                r = {K: v for K in {*r, *P[k]} if (v := r.get(K, 0) - r[k] * P[k].get(K, 0))}
        return len(P)
    def ranks(m):
        n, s, rows = range(2 * m), lambda i: 1 - 2 * (i % 2), []             # J e_i = s(i) e_(i^1)
        clean = lambda T: {K: v for K, v in T if v}
        for c in n:
            for p, q in C(n, 2):
                E = lambda k, j: (k == p) * (j == q) - (k == q) * (j == p)   # a skew endomorphism, the next line makes it anticommute with J
                a = lambda i, j, k: (i == c) * (E(k, j) - s(j) * s(k) * E(k ^ 1, j ^ 1))     # possible values of g((∇_i J)e_j, e_k)
                nabla = clean((('J', i, j, k), a(i, j, k)) for i in n for j in n for k in n)
                closed = clean((('d', i, j, k), a(i, j, k) + a(j, k, i) + a(k, i, j)) for i, j, k in C(n, 3))
                nijenhuis = clean((('N', i, j, k), s(i) * a(i ^ 1, j, k) - s(j) * a(j ^ 1, i, k) + s(k) * (a(i, j, k ^ 1) - a(j, i, k ^ 1))) for i, j in C(n, 2) for k in n)
                rows.append((nabla, {**closed, **nijenhuis}, closed, nijenhuis))
        return [rank(r[t] for r in rows) for t in range(4)]
    assert ranks(1) == [0, 0, 0, 0]                 # real dimension two: every almost Hermitian pair is Kähler
    assert ranks(2) == [8, 8, 4, 4] and ranks(3) == [36, 36, 20, 18]         # dω and N_J together see all of ∇J, neither of them alone does


def n14_1():
    """Metric cones over S³ and the Heisenberg group: trivial holonomy, all of U(2), and no Kähler cone
    after a change of scale."""
    from fractions import Fraction as F
    from itertools import combinations as C
    def mul(A, B): return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def lin(A, B, t): return [[a - t * b for a, b in zip(r, s)] for r, s in zip(A, B)]
    def com(A, B): return lin(mul(A, B), mul(B, A), 1)
    def rank(M):
        M = [r for r in M if any(r)]
        if not M: return 0
        c = next(i for i, x in enumerate(M[0]) if x)
        return 1 + rank([[x - F(r[c]) / M[0][c] * y for x, y in zip(r, M[0])] for r in M[1:]])
    eps = lambda i, j, k: (i - j) * (j - k) * (k - i) // 2
    J = [[0, 0, 0, -1], [0, 0, 1, 0], [0, -1, 0, 0], [1, 0, 0, 0]]          # J∂_r = e3, the Reeb direction
    def cone(l):        # orthonormal left-invariant frame with [e_i,e_j] = Σ eps(i,j,k) l_k e_k, connection of dr² + r²g in the frame ∂_r, e_i/r
        L = []
        for i in range(3):
            M = [[F(0)] * 4 for _ in range(4)]; M[i + 1][0], M[0][i + 1] = F(1), F(-1)
            for j, k in C(range(3), 2):
                for a, b in ((j, k), (k, j)): M[b + 1][a + 1] = F(eps(i, a, b) * (l[b] - l[i] + l[a]), 2)
            L.append(M)
        H = [lin(com(L[i], L[j]), L[k], l[k]) for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1))]     # curvature
        for _ in range(2): H += [com(M, X) for M in L for X in H]           # and its derivatives, all of them lie in the holonomy algebra
        return all(com(M, J) == [[0] * 4] * 4 for M in L), rank([[x for r in X for x in r] for X in H])
    assert cone([2, 2, 2]) == (True, 0)             # round S³: the cone is flat, containment in U(2) is proper
    assert cone([0, 0, 2]) == (True, 4)             # Heisenberg group with [e1,e2] = 2e3: J is parallel and 4 = dim u(2), so equality
    assert cone([0, 0, 1]) == (False, 6)            # same contact field, other scale: the cone is not Kähler


def fl09_2():
    """The irreducible SO(3) in SO(5) gives the Berger space, the standard one gives another seven-manifold
    of the same dimension."""
    from collections import Counter
    from itertools import combinations as C, combinations_with_replacement as S
    # Representations of SO(3) as lists of weights. V is the restriction of the five-dimensional representation of SO(5).
    def ext(W, k): return sorted(sum(c) for c in C(W, k))
    def sym2(W): return [a + b for a, b in S(W, 2)]
    def trivial(W): return Counter(W)[0] - Counter(W)[1]                    # multiplicity of the trivial representation
    def isotropy(V):                                                       # tangent representation of SO(5)/SO(3): Λ²V minus so(3)
        m = Counter(ext(V, 2)); m.subtract([-1, 0, 1]); assert min(m.values()) >= 0
        return sorted(m.elements())
    irreducible, standard = [-2, -1, 0, 1, 2], [-1, 0, 1, 0, 0]             # trace-free symmetric 3x3 matrices, and R³ ⊕ R ⊕ R
    b, s = isotropy(irreducible), isotropy(standard)
    assert len(b) == len(s) == 10 - 3 == 7                                  # the dimension count of FL09 does not see the embedding
    assert b == [-3, -2, -1, 0, 1, 2, 3]                                    # Berger space: the isotropy representation is irreducible
    assert (trivial(b), trivial(sym2(b)), trivial(ext(b, 3))) == (0, 1, 1)  # one invariant metric and one invariant three-form up to scale
    assert (trivial(s), trivial(sym2(s)), trivial(ext(s, 3))) == (1, 4, 5)  # standard embedding: the unit tangent bundle of S⁴, another geometry
    index = lambda V: sum(w * w for w in V)                                 # Dynkin index, normalized to 1 for the weights ±1/2, ±1/2, 0
    assert (index(irreducible), index(standard)) == (10, 2)                 # so π₃ is Z/10 for the Berger space and Z/2 for the other quotient


def n17_1():
    """Jacobi holds for x ∂x∧∂y and for so(3)* and fails for ∂x∧(∂y+x ∂z)."""
    from itertools import combinations, product
    def D(p,i): return {k[:i]+(k[i]-1,)+k[i+1:]:c*k[i] for k,c in p.items() if k[i]}
    def add(*ps):
        r={}
        for p in ps:
            for k,c in p.items(): r[k]=r.get(k,0)+c
        return {k:c for k,c in r.items() if c}
    def mul(p,q): return add(*[{tuple(map(sum,zip(k,l))):c*d} for k,c in p.items() for l,d in q.items()])
    def neg(p): return {k:-c for k,c in p.items()}
    def bracket(pi):  # {f,g} = sum over i<j of pi_ij (f_i g_j - f_j g_i)
        return lambda f,g: add(*[mul(w,add(mul(D(f,i),D(g,j)),neg(mul(D(f,j),D(g,i))))) for (i,j),w in pi.items()])
    def jac(b,f,g,h): return add(b(f,b(g,h)),b(g,b(h,f)),b(h,b(f,g)))
    one,x,y,z={(0,0,0):1},{(1,0,0):1},{(0,1,0):1},{(0,0,1):1}
    check={(0,1):x}                       # x d_x^d_y from the Check, z is a parameter
    so3={(0,1):z,(1,2):x,(0,2):neg(y)}    # linear bracket on so(3)*
    bad={(0,1):one,(0,2):x}               # d_x^(d_y+x d_z), image not closed under brackets
    mono=[{k:1} for k in product(range(3),repeat=3) if 0<sum(k)<3]
    for pi in (check,so3):
        assert all(not jac(bracket(pi),*t) for t in combinations(mono,3))
    assert jac(bracket(bad),x,y,z)==one   # skew and Leibniz alone do not give Jacobi
    r2=add(mul(x,x),mul(y,y),mul(z,z))
    assert all(not bracket(so3)(r2,v) for v in (x,y,z)) and bracket(check)(x,y)==x


def n18_1():
    """Graphs are involutive exactly for closed two-forms and Poisson bivectors."""
    from itertools import product
    def D(p,i): return {k[:i]+(k[i]-1,)+k[i+1:]:c*k[i] for k,c in p.items() if k[i]}
    def mul(p,q,s=1): return add(*[{tuple(map(sum,zip(k,l))):s*c*d} for k,c in p.items() for l,d in q.items()])
    def add(*ps):
        r={}
        for p in ps:
            for k,c in p.items(): r[k]=r.get(k,0)+c
        return {k:c for k,c in r.items() if c}
    R=range(3)
    def dorfman(e,f):   # [X,Y] + L_X b - i_Y da
        (X,a),(Y,b)=e,f
        V=[add(*[t for i in R for t in (mul(X[i],D(Y[j],i)),mul(Y[i],D(X[j],i),-1))]) for j in R]
        A=[add(*[t for i in R for t in (mul(X[i],D(b[j],i)),mul(b[i],D(X[i],j)),mul(Y[i],D(a[j],i),-1),mul(Y[i],D(a[i],j)))]) for j in R]
        return V,A
    def skew(w): return [[w.get((i,j)) or {k:-c for k,c in w.get((j,i),{}).items()} for j in R] for i in R]
    def image(M,v): return [add(*[mul(v[i],M[i][j]) for i in R]) for j in R]
    one,x,y,z={(0,0,0):1},{(1,0,0):1},{(0,1,0):1},{(0,0,1):1}
    unit=[[one if i==j else {} for j in R] for i in R]
    def involutive(M,form):   # graph of a two-form or of a bivector, tested on its frame
        L=[(u,image(M,u)) if form else (image(M,u),u) for u in unit]
        return all((A==image(M,V)) if form else (V==image(M,A)) for V,A in (dorfman(e,f) for e,f in product(L,L)))
    assert involutive(skew({(0,1):x,(1,2):y}),True) and not involutive(skew({(0,1):z}),True)      # dw=0, dw=dx dy dz
    assert involutive(skew({(0,1):z,(1,2):x,(2,0):y}),False) and not involutive(skew({(0,1):one,(0,2):x}),False)


def n19_1():
    """The contact bracket satisfies Jacobi only with the matching sign of Λ and with its Reeb term."""
    from itertools import combinations, product
    def D(p,i): return {k[:i]+(k[i]-1,)+k[i+1:]:c*k[i] for k,c in p.items() if k[i]}
    def add(*ps):
        r={}
        for p in ps:
            for k,c in p.items(): r[k]=r.get(k,0)+c
        return {k:c for k,c in r.items() if c}
    def mul(p,q,s=1): return add(*[{tuple(map(sum,zip(k,l))):s*c*d} for k,c in p.items() for l,d in q.items()])
    one,x,y,z={(0,0,0):1},{(1,0,0):1},{(0,1,0):1},{(0,0,1):1}
    def H(f): return add(D(f,1),mul(x,D(f,2)))          # d_y + x d_z, tangent to the kernel of dz - x dy
    def bracket(s,e):    # s (d_y+x d_z)^d_x (df,dg) + e (f g_z - g f_z)
        return lambda f,g: add(mul(H(f),D(g,0),s),mul(D(f,0),H(g),-s),mul(f,D(g,2),e),mul(g,D(f,2),-e))
    def jac(b,f,g,h): return add(b(f,b(g,h)),b(g,b(h,f)),b(h,b(f,g)))
    mono=[{k:1} for k in product(range(3),repeat=3) if sum(k)<3]
    contact=bracket(1,1)
    assert all(not jac(contact,*t) for t in combinations(mono,3))
    assert contact(one,z)==one                          # E is the Reeb field and constants are not central
    assert jac(bracket(-1,1),x,y,z)                     # wrong sign of the bivector against E
    assert jac(bracket(1,0),x,y,z)==one                 # dropping E does not leave a Poisson bracket


def n23_1():
    """The Dorfman operation keeps Jacobi and loses skewness, its skew part loses Jacobi."""
    from fractions import Fraction as Q
    from itertools import product
    def D(p,i): return {k[:i]+(k[i]-1,)+k[i+1:]:c*k[i] for k,c in p.items() if k[i]}
    def add(*ps):
        r={}
        for p in ps:
            for k,c in p.items(): r[k]=r.get(k,0)+c
        return {k:c for k,c in r.items() if c}
    def mul(p,q,s=1): return add(*[{tuple(map(sum,zip(k,l))):s*c*d} for k,c in p.items() for l,d in q.items()])
    R=range(2)
    def dorfman(e,f):   # [X,Y] + L_X b - i_Y da on R^2, sections stored as X_1,X_2,a_1,a_2
        X,a,Y,b=e[:2],e[2:],f[:2],f[2:]
        return [add(*[t for i in R for t in (mul(X[i],D(Y[j],i)),mul(Y[i],D(X[j],i),-1))]) for j in R]+[
          add(*[t for i in R for t in (mul(X[i],D(b[j],i)),mul(b[i],D(X[i],j)),mul(Y[i],D(a[j],i),-1),mul(Y[i],D(a[i],j)))]) for j in R]
    def lin(*ts): return [add(*[{k:s*c for k,c in e[j].items()} for s,e in ts]) for j in range(4)]
    def courant(e,f): return lin((Q(1,2),dorfman(e,f)),(Q(-1,2),dorfman(f,e)))
    o,x,y={(0,0):1},{(1,0):1},{(0,1):1}
    S=[[o,{},x,{}],[y,x,{},mul(x,y)],[{},mul(x,x),y,o],[x,{},mul(y,y),x]]
    for a,b,c in product(S,S,S):    # left Leibniz form of the Jacobi identity
        assert dorfman(a,dorfman(b,c))==lin((1,dorfman(dorfman(a,b),c)),(1,dorfman(b,dorfman(a,c))))
    for e in S: h=add(mul(e[0],e[2]),mul(e[1],e[3])); assert dorfman(e,e)==[{},{},D(h,0),D(h,1)]
    assert dorfman(S[0],S[0])==[{},{},o,{}]    # the Check: d_x + x dx has square dx, so the operation is not skew
    a,b,c=[o,{},{},{}],[x,{},{},{}],[{},{},x,{}]    # d_x, x d_x, x dx: the skew version loses Jacobi instead, by dx/4
    assert lin((1,courant(a,courant(b,c))),(1,courant(b,courant(c,a))),(1,courant(c,courant(a,b))))==[{},{},{(0,0):Q(-1,4)},{}]


def n28_1():
    """A Kähler structure gives a positive pair with (J,−J*), and a negative one with the sign of N24."""
    from fractions import Fraction as Q
    def mul(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
    def T(A): return [list(r) for r in zip(*A)]
    def neg(A): return [[-a for a in r] for r in A]
    def inv(M): (a,b),(c,d)=M; k=Q(1,a*d-b*c); return [[d*k,-b*k],[-c*k,a*k]]
    def block(A,B,C,E): return [r+s for r,s in zip(A,B)]+[r+s for r,s in zip(C,E)]
    O=[[0,0],[0,0]]; half=[[Q(1,2),0],[0,Q(1,2)]]; minus=[[-int(i==j) for j in range(4)] for i in range(4)]
    g=[[2,1],[1,1]]; J=[[-1,-1],[2,1]]                     # columns are images, g(JX,JY)=g(X,Y)
    assert mul(mul(T(J),g),J)==g and mul(J,J)==[[-1,0],[0,-1]]
    w=mul(T(J),g)                                          # w_ij = g(J e_i, e_j)
    W=T(w)                                                 # X -> w(X,.)
    J2=block(O,neg(inv(W)),W,O)
    pair=block(O,half,half,O)
    def quadratic(J1): return mul(pair,neg(mul(J1,J2)))    # e -> <e, -J1 J2 e>
    def positive(M): return all(M[i][i]>0 for i in range(4)) and all(M[i][i]*M[i+1][i+1]>M[i][i+1]**2 for i in (0,2))
    J1=block(J,O,O,neg(T(J)))                              # (J,-J*) as in N28
    assert mul(J1,J1)==minus==mul(J2,J2) and mul(J1,J2)==mul(J2,J1)
    assert neg(mul(J1,J2))==block(O,inv(g),g,O)            # (X,a) -> (g^-1 a, g X)
    half_g=[[Q(v,2) for v in r] for r in g]; assert quadratic(J1)==block(half_g,O,O,mul(half,inv(g)))
    assert positive(quadratic(J1))
    assert positive(neg(quadratic(neg(J1))))               # (-J,J*) as in N24 with the same w is negative


def n25_1():
    """The four summands carry the weights of the 56 of E₇, and a reflection of the base lies outside E₇₍₇₎
    × ℝ⁺."""
    from fractions import Fraction as Q
    from itertools import combinations as C
    from collections import Counter
    def summands(d):   # weights of the diagonal torus of GL(d) on TM, L2 T*, L5 T* and T* x L7 T*
        v=lambda S,c: tuple(c*S.count(i) for i in range(d))
        return ([v([i],1) for i in range(d)],[v(S,-1) for S in C(range(d),2)],[v(S,-1) for S in C(range(d),5)],
                [v(list(S)+[i],-1) for S in C(range(d),7) for i in range(d)])
    def B(u,v): return sum(a*b for a,b in zip(u,v))-Q(sum(u)*sum(v),9)
    def roots(W):
        diff=(tuple(a-b for a,b in zip(u,v)) for u in W for v in W)
        return len({r for r in diff if B(r,r)==2})
    def pattern(W):    # inner products of the 56 weights after removing the scalar part
        S=[tuple(a+Q(1,2) for a in w) for w in W]
        return {tuple(sorted(Counter(B(u,v) for v in S).items())) for u in S}
    assert [sum(map(len,summands(d))) for d in range(3,9)]==[6,10,16,27,56,156]   # 156 < 248, so the formula stops at d=7
    assert [roots(sum(summands(d),[])) for d in range(3,8)]==[8,20,40,72,126]     # A1+A2, A4, D5, E6, E7
    TM,L2,L5,M=summands(7); W=TM+L2+L5+M; dual=lambda A: [tuple(-a for a in w) for w in A]
    minuscule={((Q(-3,2),1),(Q(-1,2),27),(Q(1,2),27),(Q(3,2),1))}; assert pattern(W)==minuscule
    for wrong in (TM+L2+dual(L5)+M,TM+L2+L5+dual(TM)):     # also rank 56, wrong weights
        assert len(wrong)==56 and pattern(wrong)!=minuscule
    partner=lambda w: tuple(-1-a for a in w)               # the invariant pairing has values in L7 T*
    assert {partner(w) for w in TM}==set(M) and {partner(w) for w in L2}==set(L5)
    sign=lambda w,k: (-1)**(sum(w[:k])%2)                  # reflection in the first k coordinates
    assert [{sign(w,k)*sign(partner(w),k) for w in W} for k in (1,2)]==[{-1},{1}]    # k=1 lies outside E7(7) x R+


def v01_1():
    """Whitney (b) fails on y²+x³=z²x² where (a) holds, and three rays pass both."""
    from fractions import Fraction as F
    # S = z-axis, R = the rest of y^2 + x^3 = z^2 x^2. Every point of R is x=z^2-u^2, y=xu.
    f=lambda x,y,z: y*y+x**3-z*z*x*x
    df=lambda x,y,z: (3*x*x-2*z*z*x, 2*y, -2*z*x*x)
    def unit(v): m=max(map(abs,v)); return [F(c)/m for c in v]
    dot=lambda a,b: sum(s*t for s,t in zip(a,b))
    def normal(p): assert f(*p)==0 and any(df(*p)); return unit(df(*p))
    grid=[F(s*a,b) for b in (8,30,900) for a in (1,2,3) for s in (1,-1)]+[F(0)]
    for z in grid:
        for u in grid:
            x=z*z-u*u
            if not x: continue
            n=normal((x,x*u,z)); assert dot(n,(-2*u,z*z-3*u*u,0))==0==dot(n,(2*z,2*z*u,1))  # both tangent vectors
            assert abs(n[2])<=4*abs(z)                                  # (a) at 0: T_yS lies in the limit plane
    for k in range(1,9):
        e=F(1,10**k); p,q=(e*e,0,e),(0,0,e)                             # p in R and q in S tend to 0
        secant=unit([s-t for s,t in zip(p,q)])
        assert dot(normal(p),secant)==1                                 # (b) fails at 0, so (a) is not enough
    # Three rays with their vertex: secant and tangent line agree, (b) holds. A spiral keeps an angle.
    cross=lambda a,b: a[0]*b[1]-a[1]*b[0]
    for d in ((1,0),(-1,2),(-3,-5)):
        for n in (1,10,10**6): assert cross((F(d[0],n),F(d[1],n)),d)==0
    for a,b in ((3,4),(-1,7)):                                          # tangent (1+i)p at p on exp((1+i)s)
        t=(a-b,a+b); assert 2*cross((a,b),t)**2==(a*a+b*b)*(t[0]**2+t[1]**2)


def v02_1():
    """Suspension of the seven-vertex torus: local H₂ has rank two exactly at the cone points."""
    from itertools import combinations
    def rank(M,p):
        M=[r[:] for r in M]; k=0
        for c in range(len(M[0])):
            i=next((i for i in range(k,len(M)) if M[i][c]%p),None)
            if i is None: continue
            M[k],M[i]=M[i],M[k]; q=pow(M[k][c],-1,p)
            for j in range(k+1,len(M)): M[j]=[(a-M[j][c]*q*b)%p for a,b in zip(M[j],M[k])]
            k+=1
        return k
    def local(X,v,p):      # dimensions over F_p of H_k(X, X minus the open star of v), k = 0..3
        C=[sorted({s for t in X if v in t for s in combinations(t,k+1) if v in s}) for k in range(4)]
        r=[0]*5
        for k in (1,2,3):
            face=lambda s: {s[:i]+s[i+1:]:(-1)**i for i in range(k+1)}
            r[k]=rank([[face(s).get(g,0) for g in C[k-1]] for s in C[k]],p)
        return [len(C[k])-r[k]-r[k+1] for k in range(4)]
    torus=[tuple(sorted((i,(i+a)%7,(i+3)%7))) for i in range(7) for a in (1,2)]
    X=[t+(v,) for t in torus for v in (7,8)]                      # suspension with cone points 7 and 8
    assert all(sum(set(g)<set(t) for t in X)==2 for t in X for g in combinations(t,3))  # no codimension-one stratum
    for p in (2,3,5):
        assert all(local(X,v,p)==[0,0,2,1] for v in (7,8))        # H_1 of the link in degree two
        assert all(local(X,v,p)==[0,0,0,1] for v in range(7))     # as at a point of a three-manifold
    assert local(X,7,2)[2]!=1                                     # H_2 of the link, without the shift, is wrong


def v03_1():
    """The chart ℝᵏ × C(L) has dimension k+ℓ+1, with Euclidean local homology for two points and a circle
    but not for three points."""
    from itertools import combinations
    def betti(top):        # reduced Betti numbers over F_2, entry n is degree n-1
        K={}
        for t in top:
            for n in range(len(t)+1): K.setdefault(n,set()).update(combinations(sorted(t),n))
        K=[sorted(K[n]) for n in range(len(K))]; r=[0]*(len(K)+1)
        for n in range(1,len(K)):
            ix={s:i for i,s in enumerate(K[n-1])}; B={}
            for s in K[n]:
                x=sum(1<<ix[s[:i]+s[i+1:]] for i in range(n))
                while x and x.bit_length() in B: x^=B[x.bit_length()]
                if x: B[x.bit_length()]=x
            r[n]=len(B)
        return [len(K[n])-r[n]-r[n+1] for n in range(len(K))]
    def sus(L,k):          # R^k x C(L) is the open cone on the k-fold suspension of L
        for i in range(k): L=[t+(90+2*i+e,) for t in L for e in (0,1)]
        return L
    three=[(0,),(1,),(2,)]; two=[(0,),(1,)]; circle=[(i,(i+1)%5) for i in range(5)]
    for L,l,top in ((two,0,1),(circle,1,1),(three,0,2)):
        for k in range(4):
            N=sus(L,k); dim=len(N[0])                      # dimension of the cone on N
            assert dim==k+l+1 and dim-k==l+1!=l            # the cone parameter counts, codimension is l+1
            assert betti(N)==[0]*dim+[top]                 # local homology of the chart at the tip
    assert betti([()])==[1] and betti(sus([()],2))==[0,0,1]  # empty link: C(L) is a point and the chart is R^k


def v04_1():
    """The cusp is homeomorphic to the line and keeps tangent dimension two in the analytic local ring."""
    from itertools import product
    def edim(gens,N):      # dim m/m^2 for series in t with exponents in the semigroup <gens>, modulo t^N
        S={0}
        for _ in range(N): S|={s+g for s in S for g in gens if s+g<N}
        m=S-{0}; return len(m-{a+b for a in m for b in m})
    # Same tangent dimension at every order of truncation, so also for the analytic and the completed local ring.
    assert {edim((2,3),N) for N in range(4,40)}=={2} and {edim((1,),N) for N in range(4,40)}=={1}
    sq=lambda z: (z[0]*z[0]-z[1]*z[1],2*z[0]*z[1])
    mul=lambda z,w: (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    n2=lambda z: z[0]**2+z[1]**2
    G=list(product(range(-6,7),repeat=2)); image={}
    for t in G:            # Gaussian integers t, x=t^2, y=t^3
        x,y=sq(t),mul(sq(t),t); image.setdefault((x,y),[]).append(t)
        assert sq(y)==mul(sq(x),x)
        if t!=(0,0): assert mul(t,x)==y and n2(t)**2==n2(x)     # inverse y/x with |y/x|^2=|x|, continuous at 0
        assert (any(x) or any(y))==(t!=(0,0))                   # gradient (-3x^2,2y) vanishes at the origin only
    assert all(len(v)==1 for v in image.values())               # bijective on points: topology misses the cusp
    node={}
    for t in G:            # the node y^2=x^3+x^2 is singular too, and there the topology does see it
        x=tuple(a-b for a,b in zip(sq(t),(1,0))); node.setdefault((x,mul(x,t)),[]).append(t)
    assert sorted(node[((0,0),(0,0))])==[(-1,0),(1,0)]
    assert edim((2,3),20)!=edim((1,),20)                        # homeomorphic does not mean isomorphic


def v05_1():
    """The parameter t is no smooth restriction on the real cusp, and derivations exceed the stratum
    dimension."""
    from fractions import Fraction as F
    from itertools import product
    mon=[(a,b) for a,b in product(range(6),repeat=2) if a+b<6]
    def pull(P,p,q):       # coefficients of P(t^p,t^q)
        out={}
        for (a,b),c in P.items(): out[p*a+q*b]=out.get(p*a+q*b,0)+c
        return out
    for i,m in enumerate(mon):
        P={n:(i*j)%7-3 for j,n in enumerate(mon)}; P[m]=5
        assert pull(P,2,3).get(1,0)==0           # derivative at 0 of any 5-jet pulled back to the cusp
    assert pull({(1,0):1},1,3).get(1,0)==1       # the smooth curve (t,t^3) does carry the coordinate t
    def linear_parts(t0):  # span of the differentials at the point t0 of polynomials vanishing on the cusp
        rows=set()
        for (a,b),(c,d) in product(mon,repeat=2):
            if 2*a+3*b==2*c+3*d and (a,b)!=(c,d):  # x^a y^b - x^c y^d vanishes, and these span the ideal
                x,y=F(t0)**2,F(t0)**3
                g=lambda a,b: (a*x**(a-1)*y**b if a else 0, b*x**a*y**(b-1) if b else 0)
                rows.add(tuple(u-v for u,v in zip(g(a,b),g(c,d))))
        if not any(map(any,rows)): return 0
        r=next(v for v in rows if any(v)); return 2 if any(r[0]*v[1]!=r[1]*v[0] for v in rows) else 1
    derivations=lambda t0: 2-linear_parts(t0)
    assert derivations(0)==2                     # the stratum of the origin has dimension 0
    assert all(derivations(t)==1 for t in (1,-2,F(1,3)))   # equal to the stratum dimension on the branches


def v06_1():
    """Circle length 2πr/m for the effective rotation, invariant ring ℂ[zᵐ], and which linear quotients are
    regular."""
    from fractions import Fraction as F
    from itertools import product
    def length(m,k,N=4):   # C_m acts on a circle of N*m equal arcs by k/m turns, answer = arcs in the quotient / N*m
        n=N*m; seen=set(); orbits=0
        for s in range(n):
            if s not in seen: orbits+=1; seen|={(s+j*k*N)%n for j in range(m)}
        return F(orbits,n)
    assert all(length(m,1)==F(1,m) for m in range(1,13))         # effective rotations: circumference 2 pi r/m
    assert length(6,2)==F(1,3)!=F(1,6)                           # the group order alone fails when the action is not effective
    def invariants(m,w):   # minimal monomial generators of the invariant ring of mu_m with weights w
        M=[v for v in product(range(m+1),repeat=len(w)) if any(v) and sum(a*b for a,b in zip(v,w))%m==0]
        S=set(M); return [v for v in M if not any(tuple(a-b for a,b in zip(v,u)) in S for u in M)]
    regular=lambda m,w: len(invariants(m,w))==len(w)
    assert all(invariants(m,(1,))==[(m,)] for m in range(2,9))   # C[z^m]: the coarse curve is regular at the tip
    assert regular(3,(1,0)) and not regular(2,(1,1)) and not regular(3,(1,2))  # pseudoreflections, then two singular surfaces
    d2=lambda z,w: min((z[0]-c*w[0]+s*w[1])**2+(z[1]-s*w[0]-c*w[1])**2 for c,s in ((1,0),(0,1),(-1,0),(0,-1)))
    z,o=(3,4),(0,0)        # m = 4: quotient distance is the minimum over the four rotations
    assert d2(z,(-4,3))==0 and d2(z,o)==25 and d2((1,0),(1,1))==1
    p=lambda z: (z[0]**2-z[1]**2,2*z[0]*z[1])
    assert sum(c*c for c in p(p(z)))==25**4!=25                  # the power map is no isometry


def contrast_topology():
    """Contrast. Four topologies on two points in three classes, one underlying set, and a bijection continuous one way only."""
    from itertools import permutations, product
    X = frozenset((0, 1)); empty = frozenset()
    T = [frozenset({empty, X} | {frozenset({i}) for i in X if bits[i]}) for bits in product((0, 1), repeat=2)]
    moved = lambda t, p: frozenset(frozenset(p[x] for x in s) for s in t)
    assert len(T) == 4 and len({frozenset(moved(t, p) for p in permutations((0, 1))) for t in T}) == 3
    indiscrete, discrete = min(T, key=len), max(T, key=len)
    continuous = lambda f, a, b: all(frozenset(x for x in X if f[x] in u) in a for u in b)
    for f in permutations((0, 1)):
        assert continuous(f, discrete, indiscrete) and not continuous(f, indiscrete, discrete)


def contrast_holonomy():
    """Contrast. On the round six-sphere the octonions reduce the frames to U(3), and the curvature alone generates so(6)."""
    from fractions import Fraction
    from itertools import combinations
    lines = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5)]     # e_a × e_b = e_c, cyclically
    cross = {}
    for a, b, c in lines:
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)): cross[x, y], cross[y, x] = (z, 1), (z, -1)
    def times(x, y):
        z = [0] * 8
        for (a, b), (c, sign) in cross.items(): z[c] += sign * x[a] * y[b]
        return z
    dot = lambda x, y: sum(a * b for a, b in zip(x, y))
    for x, y in (((0, 1, 2, 3, 4, 5, 6, 7), (0, 3, 1, 4, 1, 5, 9, 2)), ((0, 2, 7, 1, 8, 2, 8, 1), (0, 0, 1, 0, 1, 1, 0, 3))):
        assert dot(times(x, y), times(x, y)) == dot(x, x) * dot(y, y) - dot(x, y) ** 2 and dot(times(x, y), x) == 0
    tangent = range(2, 8)                                          # tangent space at the point e_1
    J = [[cross[1, v][1] if cross[1, v][0] == w else 0 for v in tangent] for w in tangent]
    mul = lambda A, B: [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    one = [[int(i == j) for j in range(6)] for i in range(6)]
    assert mul(J, J) == [[-x for x in r] for r in one] and [list(r) for r in zip(*J)] == [[-x for x in r] for r in J]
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
    # curvature of the unit sphere: R(x, y) z = <y, z> x - <x, z> y, for the basis pairs
    R = [[[int(i == a and j == b) - int(i == b and j == a) for j in range(6)] for i in range(6)] for a, b in combinations(range(6), 2)]
    flat = lambda A: [x for r in A for x in r]
    bracket = [flat([[p - q for p, q in zip(r, s)] for r, s in zip(mul(A, J), mul(J, A))]) for A in R]
    assert rank([flat(A) for A in R]) == 15 and 15 - rank(bracket) == 9     # so(6), and only u(3) commutes with J
