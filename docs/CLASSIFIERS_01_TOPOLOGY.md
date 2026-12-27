# Q01 · Topology and lifting problems

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

CL records state a classification claim with its domain and equivalence relation. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

Fix a CW complex X. Write [X,Y] for unbased homotopy classes. Pullback along X′ → X acts contravariantly. For principal bundles take any topological group G and numerable locally trivial bundles. For vector bundles metrics exist and their space is contractible. A classifier for isomorphism classes records less than the full mapping space.

## CL01

**Degree-$n$ covering spaces — $BS_n$** · Q01-001 · MSC2020 55R15 55R35

Unlabelled covers with n sheets, n ≥ 1 · [T04](FAMILIES_01_15.md#t04) · [T06](FAMILIES_01_15.md#t06)

| Principle | Classification claim |
|---|---|
| Structure | A covering over X with n points in each fiber, allowing disconnected total space |
| Symmetry | Fiber labellings form an Sₙ-torsor |
| Dimension | The fiber is discrete of size n. BSₙ is a homotopy 1-type |
| Classification | Pullback of the universal associated n-point bundle gives [X,BSₙ] in bijection with isomorphism classes over X |
| Realization | On connected X use monodromy homomorphisms π₁(X) → Sₙ modulo conjugacy |

**G** Pullback transports labellings. **T** Permutation modules linearize transport. **Cn** Permutation matrices act unitarily. **Sch** Locally constant sheaves of n-element sets retain deck maps.

**Loss.** Taking classes forgets the automorphism group, the centralizer of the monodromy image for connected X.

**Check.** On the circle the identity and transposition give the disconnected and connected double covers. Pullback along the degree-two map makes both trivial.

## CL02

**Rank-$n$ real vector bundles — $BO(n)$** · Q01-002 · MSC2020 55R25 55R35

Real vector bundles of rank n · [T04](FAMILIES_01_15.md#t04) · [T06](FAMILIES_01_15.md#t06)

| Principle | Classification claim |
|---|---|
| Structure | Rank n real bundles over X with fiberwise linear isomorphisms |
| Symmetry | The orthonormal frames of a chosen metric form a principal O(n)-bundle |
| Dimension | Rank n measures the fiber. Finite Grassmannian stages Grₙ(ℝᴺ) have real dimension n(N−n) |
| Classification | Pull back the tautological bundle on the infinite Grassmannian BO(n) to classify by [X,BO(n)] |
| Realization | Taking the determinant gives the orientation character |

**G** A family over X × S restricts along every parameter map. **T** Tensor products multiply ranks, so bundles of rank n are closed under them only for n ≤ 1. **Cn** Over compact Hausdorff X sections give projective modules over real continuous functions. **Sch** The locally free sheaf retains transition maps.

**Loss.** The determinant alone misses higher characteristic classes.

**Check.** On S² the trivial plane and the real plane underlying the Hopf complex line are orientable. Their second Stiefel–Whitney classes differ by reduction of the first Chern class modulo two.

## CL03

**Rank-$n$ complex vector bundles — $BU(n)$** · Q01-003 · MSC2020 55R25 55R35 55R40

Complex vector bundles of rank n · [T04](FAMILIES_01_15.md#t04) · [T06](FAMILIES_01_15.md#t06)

| Principle | Classification claim |
|---|---|
| Structure | Complex-linear transition maps with optional Hermitian metric |
| Symmetry | Unitary frames form a U(n)-torsor |
| Dimension | Fiber dimension n over ℂ and 2n over ℝ |
| Classification | The universal complex n-plane gives [X,BU(n)] for isomorphism classes |
| Realization | Realification uses U(n) → SO(2n) |

**G** Pullback commutes with realification. **T** Tensor products of lines add first Chern classes. **Cn** For compact Hausdorff X continuous sections give finite projective C(X)-modules. **Sch** Bundle maps give maps of locally free sheaves.

**Loss.** Forgetting complex structure and orientation can identify conjugate lines.

**Check.** BU(1) is a K(ℤ,2). On S² the lines with Chern numbers 1 and −1 are distinct but conjugation identifies their unoriented real planes.

## CL04

**Oriented bundles — $BSO(n)$** · Q01-004 · MSC2020 55R15 55R40

Oriented real bundles of rank n ≥ 1 · [T04](FAMILIES_01_15.md#t04) · [T06](FAMILIES_01_15.md#t06)

| Principle | Classification claim |
|---|---|
| Structure | Supply an orientation with each real bundle and require maps preserving it |
| Symmetry | Reduce orthonormal frames to SO(n) |
| Dimension | The rank stays n. For a fixed orientable bundle on connected nonempty X there are two choices of orientation |
| Classification | Use [X,BSO(n)] for oriented isomorphism classes. For a fixed bundle choose a lift of its classifier over BO(n) |
| Realization | The obstruction to the lift is w₁ |

**G** Pullback takes the chosen orientation with it. **T** The determinant gets a positive ray. **Cn** No operator reconstruction is needed for a reduction of structure group. **Sch** The orientation double cover records local choices.

**Loss.** Forgetting the identification with the original bundle permits extra isomorphisms.

**Check.** A fixed real line over a point has two orientations. Multiplication by −1 identifies them as abstract oriented lines when allowed to change the underlying identification.

## CL05

**Spin structures — Lifts of oriented frame classifier to $B\operatorname{Spin}(n)$** · Q01-005 · MSC2020 55R37 57R15 55R40

Spin structures on a fixed oriented Euclidean bundle, n ≥ 1 · [T06](FAMILIES_01_15.md#t06) · [T13](FAMILIES_01_15.md#t13)

**Range.** In general a spin structure on an oriented Euclidean bundle E of rank n ≥ 1 over any space X is a principal Spin(n)-bundle P with a map over X from P to the bundle SO(E) of oriented orthonormal frames, equivariant along Spin(n) → SO(n). Isomorphisms commute with the maps to SO(E). Over a CW complex this is the same as a lift in the table. A spin structure on an oriented manifold is one on its tangent bundle for a Riemannian metric, and the choice of the metric does not matter. The homomorphism is {±1} → 1 for n = 1, the squaring map of the circle for n = 2 and the universal cover for n ≥ 3. In rank one a spin structure is a double cover of X, so the circle has two, and the disk induces the connected one on its boundary. In rank two one exists exactly when the Euler class is divisible by two, and a closed connected oriented surface of genus g has 2²ᵍ of them. Every row of the table holds for n ≥ 1. The loss stated below needs n ≥ 2, since for n = 1 the classes in [X,BSpin(1)] = H¹(X,ℤ/2) are the lifts.

| Principle | Classification claim |
|---|---|
| Structure | Fix f classifying the oriented frame bundle. A spin lift includes the identification after extension to SO(n) |
| Symmetry | The kernel of Spin(n) → SO(n) is central of order two |
| Dimension | The homotopy fiber of the classifying map between classifying spaces is K(ℤ/2,1). This is a homotopy degree |
| Classification | Take components of the homotopy fiber over f of Map(X,BSpin(n)) → Map(X,BSO(n)). Existence requires and is implied by w₂=0 |
| Realization | When nonempty the set of lifts up to compatible isomorphism is a torsor under H¹(X,ℤ/2) |

**G** Pull back the lift and comparison together. **T** Spin representations give associated spinor bundles. **Cn** A Dirac operator needs geometric data beyond this lift. **Sch** The lifting groupoid retains automorphisms over the fixed frame bundle.

**Loss.** Absolute homotopy classes into BSpin(n) can identify different lifts.

**Check.** A trivial oriented 3-plane over S¹ has two spin structures, while [S¹,BSpin(3)] is a singleton since Spin(3) is connected.

## CL06

**Principal $G$-bundles — $BG$** · Q01-006 · MSC2020 55R35 55R15

Topological principal bundles · [T04](FAMILIES_01_15.md#t04) · [T06](FAMILIES_01_15.md#t06)

**Range.** In general G is any topological group. A principal G-bundle over a space X is a space P over X with a continuous right action of G over X such that X is covered by open sets U over which P is equivariantly homeomorphic to U × G by a map over U. It is numerable if such a cover has a subordinate locally finite partition of unity. Over a paracompact Hausdorff space, such as a CW complex or manifold, every principal bundle is numerable. Milnor's infinite join EG = G ∗ G ∗ ⋯ is contractible and numerable over BG = EG/G, and pullback is a bijection from [X,BG] to isomorphism classes of numerable bundles over every space X. A numerable bundle has this property exactly when its total space is contractible, so BG is unique up to homotopy equivalence. Without numerability the bijection fails: two copies of ℝ glued away from 0 carry a nontrivial principal ℝ-bundle with transition function 1/x, although Bℝ is contractible. Some authors replace local triviality by a free action with continuous translation function, which is weaker. The table takes a CW complex X. Its rows hold for every G.

| Principle | Classification claim |
|---|---|
| Structure | Use principal right G-bundles with equivariant maps over X |
| Symmetry | Gauge transformations act over the identity on X |
| Dimension | The homotopy model BG has no assigned stack dimension here |
| Classification | Pullback of EG → BG gives a natural bijection from [X,BG] to bundle isomorphism classes |
| Realization | A representation G → GL(V) gives an associated vector bundle |

**G** Base change is precomposition of classifying maps. **T** Associated bundles respect tensor products of representations. **Cn** Unitary representations give Hermitian bundles. **Sch** The mapping space retains higher homotopies between classifiers.

**Loss.** Taking π₀ discards loops and higher homotopies. Compare the algebraic [CL16](CLASSIFIERS_01_MODULI.md#cl16).

**Check.** Over a point there is one class but the automorphism group of the standard torsor is G. The based loop space of BG has the homotopy type of G.

## CL07

**Ordinary degree-$n$ cohomology — $K(A,n)$ for abelian $A$** · Q01-007 · MSC2020 55P20 55N10

Ordinary cohomology with fixed abelian coefficients A, n ≥ 0 · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Classification claim |
|---|---|
| Structure | Use unreduced singular cohomology with constant coefficients as in [D03](OBJECTS_03_INVARIANTS.md#d03) and the spaces K(A,n) of [D04](OBJECTS_03_CLASSIFIERS.md#d04) |
| Symmetry | Coefficient automorphisms act on cohomology |
| Dimension | n is cohomological degree. K(A,0) is the discrete space A |
| Classification | Pulling back the universal class gives [X,K(A,n)] ≅ Hⁿ(X,A) |
| Realization | For n=1 this describes abelian monodromy |

**G** Pullback of classes agrees with precomposition. **T** Cup products require a coefficient pairing. **Cn** No operator representation enters representability. **Sch** Mapping spaces encode lower cohomology in their higher homotopy groups.

**Loss.** A cohomology class forgets a chosen cocycle representative.

**Check.** For n=0 maps from a two-point space give A × A. For n=2 and A=ℤ the isomorphism recovers the line classification in CL03.

**References.** Hatcher, [Vector Bundles and K-Theory](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf), §1.2, and *Algebraic Topology*, §§1.3 and 4.3. See Milnor, *Construction of Universal Bundles II*, Dold, *Partitions of Unity in the Theory of Fibrations* (1963), and tom Dieck, *Algebraic Topology* (2008), §14.4, for numerable bundles of a topological group, and Lawson and Michelsohn, *Spin Geometry*, chapter II.
