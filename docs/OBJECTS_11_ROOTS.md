# Coxeter diagrams, roots and integral root data

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W08

**Coxeter and Dynkin diagrams** · O11-008 · MSC2020 20F55 51E24

Coxeter diagram of a finite marked reflection group · [T03](FAMILIES_01_15.md#t03) · [T23](FAMILIES_16_30.md#t23)

**Range.** In general a Coxeter diagram on a set S is given by m(s,t)=m(t,s) in {2,3,…,∞} for s ≠ t. An edge joins s and t if m(s,t) ≥ 3, with this label unless it is 3. The Coxeter group W has generators S and relations s²=1 and (st)^{m(s,t)}=1 for finite m(s,t). Then st has order m(s,t), so isomorphisms of diagrams are isomorphisms of pairs (W,S). W alone does not fix the diagram. An edge with label 6 and an edge with a separate vertex both give the dihedral group of order 12. W is finite exactly if S is finite and the matrix with entries −cos(π/m(s,t)) and diagonal 1 is positive definite. The connected diagrams with finite W are A_n, B_n, D_n, E₆, E₇, E₈, F₄, H₃, H₄ and I₂(m). If a finite connected diagram has a singular positive semidefinite matrix, W is an affine Weyl group [W19](OBJECTS_11_ROOTS.md#w19), as for a triangle or an edge with label ∞. All other connected diagrams have infinite groups that are not affine, as PGL₂(ℤ) with a path of labels 3, ∞. The complex [K14](OBJECTS_01_INCIDENCE.md#k14) is a sphere for finite W and contractible for infinite W. The table takes W finite.

| Principle | Model under review |
|---|---|
| Structure | Vertices are simple reflections. An edge records product order m ≥ 3 with 3 usually implicit. An absent edge means order two for distinct vertices. |
| Symmetry | Graph automorphisms that keep the edge labels permute the marked generators preserving relations. |
| Dimension | Vertex count gives Coxeter rank. The spherical Coxeter complex has dimension rank minus one in positive rank. |
| Classification | Recover the Coxeter presentation with involutions and relations (st)^m = 1. |
| Realization | Walls of a fundamental chamber supply the generators. See [K14](OBJECTS_01_INCIDENCE.md#k14). |

**G** Maps out of the presentation are tuples of elements with square one satisfying the relations. **T** The diagram supplies a group, with no choice of integral weights. **Cn** The finite group acts by left translation on square-summable functions. **Sch** Chamber adjacency can index diagrams of coefficient spaces.

**Check.** The rank-two edge marked 4 gives a dihedral group of order eight. It records the angle but omits which simple root is shorter.

## W15

**Coxeter and Dynkin diagrams** · O11-008 · MSC2020 17B22 20F55

Dynkin diagram of a finite reduced crystallographic root system · [T03](FAMILIES_01_15.md#t03) · [T23](FAMILIES_16_30.md#t23)

**Range.** In general a Dynkin diagram encodes a generalized Cartan matrix. This is an integer matrix a_ij=⟨α_j,α_i∨⟩ on a finite set with a_ii=2, a_ij ≤ 0 for i ≠ j, and a_ij=0 exactly if a_ji=0. If a_ij a_ji ≤ 4, then i and j are joined by max(−a_ij,−a_ji) lines with an arrow toward i if a_ij<−1. Otherwise the edge carries both numbers. Isomorphisms are bijections of the index sets that preserve the matrix. Finite type, all principal minors positive, is the table. A connected matrix is of affine type if its determinant is 0 and all proper principal minors are positive. These diagrams come from the affine roots of [W19](OBJECTS_11_ROOTS.md#w19) and belong to the affine Kac–Moody algebras, untwisted in [PH13](CLASSIFIERS_08_QUANTUM.md#ph13). In A₁⁽¹⁾ the entries −2, −2 give two lines with arrows in both directions, so the number of lines differs from the product of the entries. In A₂⁽²⁾ the entries −4, −1 give four lines. Products ≥ 4 have Coxeter order ∞. For real forms and other nonsplit groups the diagram gets marks, see [W21](OBJECTS_11_ROOTS.md#w21). The table takes finite type.

| Principle | Model under review |
|---|---|
| Structure | Vertices are simple roots. Bond multiplicities encode products of opposite Cartan entries. Arrows on multiple bonds point to the shorter root. |
| Symmetry | Automorphisms preserve the directed diagram. |
| Dimension | Rank is vertex count. Components correspond to irreducible factors. |
| Classification | The Cartan matrix determines the reduced semisimple root type. Global central quotients require W16. |
| Realization | Replacing bond multiplicities 1,2,3 by Coxeter orders 3,4,6 and dropping arrows gives W08. |

**G** Pair simple roots, as characters, with simple coroots, as cocharacters, to read Cartan entries. **T** The diagram alone omits the allowed lattice of highest weights. **Cn** No analytic group completion is selected. **Sch** A pinning lifts diagram symmetries to automorphisms for a simply connected semisimple group, inducing pullback on representations.

**Check.** B₃ and C₃ have the same Coxeter diagram. Reversing the double bond interchanges their Dynkin types. The D₄ diagram has S₃ symmetry, giving triality for Spin(8).

## W09

**root systems** · O11-009 · MSC2020 17B22 17B05

Finite reduced crystallographic root system · [T23](FAMILIES_16_30.md#t23) · [T03](FAMILIES_01_15.md#t03)

**Range.** In general a root system in a real vector space V of finite dimension is a finite set R of nonzero vectors that spans V, such that each α ∈ R has a coroot α∨ ∈ V* with ⟨α,α∨⟩=2 for which x ↦ x−⟨x,α∨⟩α maps R to R and ⟨β,α∨⟩ ∈ ℤ for all β ∈ R. The coroot is unique, and some inner product makes all these maps orthogonal. Isomorphisms are linear bijections that carry R to R′. They preserve the pairings. R may be empty. The multiples of α in R lie among ±α/2, ±α and ±2α, and R is reduced if only ±α occur. The irreducible nonreduced systems are BC_n for n ≥ 1, with the 2n(n+1) roots ±e_i, ±2e_i and ±e_i±e_j. BC_n and B_n have the same base and the same Weyl group, so a base determines R only among reduced systems. The relative roots of SU(2,1) form BC₁, see [W21](OBJECTS_11_ROOTS.md#w21). Without integrality one obtains root systems of all finite reflection groups, such as H₃ with 30 roots. Affine root systems are in [W19](OBJECTS_11_ROOTS.md#w19). Kac–Moody algebras that are not of finite type have infinitely many roots. The table takes R reduced.

| Principle | Model under review |
|---|---|
| Structure | A finite spanning set of nonzero Euclidean vectors stable under its root reflections with integral Cartan pairings. Only ±α occur on the line of α. |
| Symmetry | Reflections permute the roots. Outer symmetries may remain beyond the Weyl action. |
| Dimension | Rank is the dimension of the span. Root count is separate. |
| Classification | Use root-system isomorphisms preserving the Cartan pairings. |
| Realization | For a complex reductive group, roots are the nonzero weights of a maximal torus on the Lie algebra. |

**G** Characters evaluate on torus points and coroots give one-parameter subgroups. **T** The adjoint representation detects roots but can kill the center. **Cn** The finite root set gives a permutation representation on its square-summable functions. **Sch** Root spaces define a torus grading of the Lie algebra.

**Check.** The six differences e_i−e_j with i ≠ j for three indices span the sum-zero plane. This is A₂ with rank two.

## W16

**root systems** · O11-009 · MSC2020 20G07 17B22

Reduced integral root datum · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Dual free lattices X and Y with a perfect pairing, finitely many roots in X and corresponding coroots in Y pairing to two. The paired reflections preserve the datum and the roots are reduced. |
| Symmetry | The reflection on X sends x to x−⟨x,α∨⟩α. |
| Dimension | Rank of X includes central directions. The span of roots gives semisimple rank. |
| Classification | Over ℂ these data classify connected reductive groups. Choosing a base records a positive system. |
| Realization | For a maximal torus use its characters X and cocharacters Y. |

**G** Pair by composing a cocharacter with a character to obtain a power map. **T** Dominant elements of X label irreducible algebraic representations for the chosen base. **Cn** A bare root datum specifies no Hilbert space realization. **Sch** Weight decompositions of representations respect tensor addition.

**Check.** In dual integer bases SL₂ has simple root 2 and coroot 1. PGL₂ has root 1 and coroot 2. The two have equal Lie type and different centers. See [W12](OBJECTS_11_DUALITY.md#w12).

## W10

**Weyl groups** · O11-010 · MSC2020 20F55 17B22

Weyl group of a complex connected reductive group · [T23](FAMILIES_16_30.md#t23) · [T03](FAMILIES_01_15.md#t03)

**Range.** In general the Weyl group of a root system R ([W09](OBJECTS_11_ROOTS.md#w09)) is the group generated by its reflections. It is finite and permutes R faithfully. For a split connected reductive group G over a field k with split maximal torus T it is N(T)(k)/T(k), and for a compact connected Lie group it is N(T)/T with a maximal torus T. For nonsplit G and a maximal split torus S the relative Weyl group N(S)(k)/Z(S)(k) is the Weyl group of the relative roots [W21](OBJECTS_11_ROOTS.md#w21). For the real form SU(2,1) of SL₃ it has order two, while SL₃ has S₃. The affine Weyl group, generated by the reflections in all hyperplanes α=m with m ∈ ℤ, is infinite for R ≠ ∅, see [W19](OBJECTS_11_ROOTS.md#w19). The Weyl group of a Kac–Moody algebra is generated by the simple reflections of its Cartan matrix [W15](OBJECTS_11_ROOTS.md#w15). All of these are Coxeter groups [W08](OBJECTS_11_ROOTS.md#w08). A finite Coxeter group is a Weyl group exactly if all orders m(s,t) lie in {2,3,4,6}, which excludes H₃. The table takes G over ℂ and its finite group.

| Principle | Model under review |
|---|---|
| Structure | The normalizer of a maximal torus modulo the torus acts faithfully on the character lattice. |
| Symmetry | Simple reflections generate the group. Changing the chamber conjugates the simple system. |
| Dimension | Finite, with discrete dimension zero. Coxeter length depends on the chosen simple system. |
| Classification | Use marked systems for comparisons of length or Bruhat order. |
| Realization | W indexes Borel orbits on G/B, each of complex dimension its length. |

**G** Normalizer representatives differing by torus translation induce the same lattice action. **T** Weight multiplicities in algebraic representations are constant along W-orbits. **Cn** The regular representation has dimension the group order. **Sch** Schubert closures, see [Y30](OBJECTS_10_INCIDENCE.md#y30), support intersection complexes indexed by W.

**Check.** In A₂ the group is S₃. Its lengths 0,1,1,2,2,3 give six cells, with top dimension three as in [W03](OBJECTS_11_FLAGS.md#w03).

**References.** Bourbaki, *Lie Groups and Lie Algebras*, chapters IV–VI, and Milne, [Reductive Groups](https://www.jmilne.org/math/CourseNotes/RG.pdf). Humphreys, *Reflection Groups and Coxeter Groups* (1990), for Coxeter groups of every type, and Kac, *Infinite-Dimensional Lie Algebras* (1990), chapters 3 and 4, for generalized Cartan matrices. The passage from W16 to W09 loses central and lattice data. W15 additionally uses a choice of simple roots.

## W19

**Weyl groups** · O11-010 · MSC2020 20F55 17B22 51F15 17B67

Affine Weyl groups and affine root systems · [T23](FAMILIES_16_30.md#t23) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | Let R be a root system in V* for a Euclidean space V on which its Weyl group W acts by isometries, see [W09](OBJECTS_11_ROOTS.md#w09). For α ∈ R and m ∈ ℤ let s_{α,m} be the reflection x ↦ x−(α(x)−m)α∨ of V. The affine Weyl group W_a is generated by all s_{α,m} |
| Symmetry | W_a=Q∨ ⋊ W, where the lattice Q∨ spanned by the coroots acts by translations. W_a permutes simply transitively the alcoves, the components of the complement of all hyperplanes α=m. The closure of an alcove is a fundamental domain |
| Dimension | V has the rank n of R as dimension. W_a is discrete, and infinite for n ≥ 1. For irreducible R an alcove is a simplex with n+1 walls, and its volume is that of V/Q∨ divided by the order of W |
| Classification | W_a with the reflections in the walls of one alcove is a Coxeter system, see [W08](OBJECTS_11_ROOTS.md#w08). For irreducible reduced R its diagram is listed below and determines R up to isomorphism. The finite group W does not, since B₃ and C₃ have the same W and different W_a |
| Realization | W_a acts on each apartment of the building of a split group with root system R over a local field, with the chambers as alcoves, see [W20](OBJECTS_11_BUILDINGS.md#w20). For PGL_n the walls are those of [W07](OBJECTS_11_BUILDINGS.md#w07) |

**G** For a split torus T over a non-Archimedean local field F with valuation ring 𝒪 the group T(F)/T(𝒪) is the lattice Y of cocharacters. So points of T over F supply the translations of the group W_e below. **T** For a split group with cocharacter lattice Y the ring ℤ[Y]^W is the representation ring of the complex dual group in [W12](OBJECTS_11_DUALITY.md#w12). **Cn** The C*-algebra of W_a is the crossed product of the continuous functions on the torus Hom(Q∨,U(1)) by W. **Sch** For split G over k((t)) with k algebraically closed the simple perverse sheaves on the affine flag variety that are equivariant for an Iwahori subgroup are indexed by W_e, compare [Y30](OBJECTS_10_INCIDENCE.md#y30).

| R | Coxeter diagram of W_a | P∨/Q∨ |
|---|---|---|
| A₁ | an edge with label ∞ | ℤ/2 |
| A_n, n ≥ 2 | a cycle of n+1 vertices | ℤ/(n+1) |
| B_n, n ≥ 3 | a path with label 4 at one end and a fork at the other | ℤ/2 |
| C_n, n ≥ 2 | a path of n edges with label 4 at both ends | ℤ/2 |
| D_n, n ≥ 4 | a path with a fork at both ends, a star of four edges for n=4 | (ℤ/2)² for even n, ℤ/4 for odd n |
| E₆, E₇, E₈ | a star with arms of 2,2,2 or 1,3,3 or 1,2,5 edges | ℤ/3, ℤ/2, 0 |
| F₄, G₂ | paths with labels 3,3,4,3 and 3,6 | 0 |

P∨ is the lattice of all x ∈ V with α(x) ∈ ℤ for every α ∈ R. A vertex of an alcove is special if its stabilizer in W_a is isomorphic to W. For irreducible reduced R the group P∨/Q∨ permutes the special vertices of an alcove simply transitively. BC_n has the same hyperplanes as C_n, with roots ±2e_i and ±e_i±e_j, and so the same W_a.

**Extended groups.** For a root datum with cocharacter lattice Y ⊃ Q∨ ([W16](OBJECTS_11_ROOTS.md#w16)) the extended affine Weyl group is W_e=Y ⋊ W. It equals W_a ⋊ Ω, where Ω ≅ Y/Q∨ is the stabilizer of an alcove in Y ⊗ ℝ. For PGL_n the group Ω is cyclic of order n and rotates the alcove. For GL_n it is infinite cyclic. If G is split over F with split maximal torus T, W_e is N(F)/T(𝒪) for the normalizer N of T. For any reductive G over F the Iwahori–Weyl group N(F)/Z(F)₁ takes this place, with N and Z the normalizer and centralizer of a maximal split torus, see [W21](OBJECTS_11_ROOTS.md#w21), and Z(F)₁ the parahoric subgroup of Z(F). Many texts call W_e the affine Weyl group. Others take Q ⋊ W with the root lattice Q, which is the group W_a of the dual system R∨. In the representation theory of characteristic p the group pQ ⋊ W acts on the weights.

**Affine roots.** An affine root system on a Euclidean affine space E of positive dimension is a set S of nonconstant affine functions with four properties. S spans the space of all affine functions on E, the reflection s_a in a=0 maps S to S for a ∈ S, the numbers 2(Da,Db)/(Da,Da) for the linear parts Da, Db of a, b ∈ S are integers, and the discrete group generated by all s_a acts properly on E. Two systems are isomorphic if an isometry of their spaces carries one to the other, and similar if this holds after multiplying one of them by a nonzero constant. For reduced R the functions α−m on V form such a system S(R). For BC_n take the α−m with m odd if α/2 ∈ R. The functions 2a/(Da,Da) form the dual system S∨ with the same group. Every irreducible S that contains no multiples of a ∈ S except ±a is similar to some S(R) or S(R)∨. The elements of such an S that vanish on the walls of an alcove and are positive inside are the simple affine roots, and their integers form a generalized Cartan matrix of affine type, see [W15](OBJECTS_11_ROOTS.md#w15). S(R) for reduced R gives the untwisted diagrams. The duals for B_n, C_n, F₄, G₂ and S(BC_n) give the twisted ones.

**Evidence.** Bourbaki, *Lie Groups and Lie Algebras*, chapter VI, §2, and Humphreys, *Reflection Groups and Coxeter Groups* (1990), chapter 4, for W_a and its alcoves. Macdonald, *Affine root systems and Dedekind's η-function* (1972), for the axioms and the classification. Kac, *Infinite-Dimensional Lie Algebras* (1990), chapters 4 and 6, for affine Cartan matrices. Iwahori and Matsumoto, *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups* (1965), for split groups, and Haines and Rapoport, [On parahoric subgroups](https://arxiv.org/abs/0804.3788) (2008), and Richarz, [On the Iwahori–Weyl group](https://arxiv.org/abs/1310.4635) (2016), for the others. Jantzen, *Representations of Algebraic Groups* (2003), part II, chapter 6, for the group in characteristic p.

**Check.** Let R have type B₃ with roots ±e_i and ±e_i±e_j in ℝ³. The coroot of e_i is 2e_i, so Q∨ consists of the integer vectors with even sum. The alcove x₁ ≥ x₂ ≥ x₃ ≥ 0, x₁+x₂ ≤ 1 has the vertices 0, (1,0,0), (½,½,0), (½,½,½) and the volume 1/24=2/48. Their stabilizers have orders 48, 48, 8, 24, so two vertices are special and P∨/Q∨=ℤ³/Q∨ has order two. The root lattice ℤ³ in place of Q∨ would give the volume 1/48, which belongs to the alcove of C₃.

## W21

**root systems** · O11-009 · MSC2020 20G15 17B22 20G20

Relative roots and indices of reductive groups over a field · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | G is a connected reductive group ([W02](OBJECTS_11_GROUPS.md#w02)) over a field k, S a maximal split torus and Z(S) its centralizer. The relative roots are the nonzero weights of S on Lie(G). They form a root system Φ in their real span, which may be nonreduced, see [W09](OBJECTS_11_ROOTS.md#w09). For a maximal torus T ⊃ S over k they are the nonzero restrictions to S of the roots of T over a separable closure |
| Symmetry | Maximal split tori are conjugate under G(k). The relative Weyl group N(S)(k)/Z(S)(k) is the Weyl group of Φ and permutes simply transitively the minimal parabolic subgroups over k that contain S |
| Dimension | dim S is the k-rank of G, and dim G=dim Z(S)+Σ m_a over a ∈ Φ with the multiplicity m_a, the dimension of the weight space of a. G is split exactly if S is a maximal torus, and anisotropic if S is trivial |
| Classification | Minimal parabolic subgroups over k are conjugate under G(k). Those that contain S have Z(S) as Levi subgroup and correspond to the bases of Φ. The parabolic subgroups over k that contain a given minimal one correspond to the subsets of its base |
| Realization | For k=ℝ these are the restricted roots of the symmetric space of G(ℝ). A minimal parabolic subgroup has the real points MAN, with Z(S)(ℝ)=MA |

**G** Extension of k can enlarge S, so Φ is not compatible with base change. SU(2,1) has four relative roots ±a, ±2a over ℝ and the six roots of A₂ over ℂ. **T** The irreducible representations of G over k correspond to the orbits of the Galois group on the dominant weights, for the action λ ↦ wσ(λ) described below. For SU(2) over ℝ the weight 1 gives ℍ, of real dimension four. **Cn** For k=ℝ an irreducible representation of the compact group M and a unitary character of A induce a unitary principal series representation of G(ℝ). Parameters in one orbit of the relative Weyl group give equivalent representations. **Sch** The forms over k of a split group G₀ are classified by H¹(k,Aut(G₀)). The image in H¹(k,Out(G₀)) records the action of the Galois group on the based root datum.

**Root groups.** For a ∈ Φ the root group U_a is the smooth connected unipotent subgroup over k that Z(S) normalizes and whose Lie algebra is the sum of the weight spaces of a and of 2a, if 2a ∈ Φ. It is commutative if 2a ∉ Φ. A minimal parabolic subgroup is generated by Z(S) and the U_a for the positive a.

**The index.** Let P be a minimal parabolic subgroup over k that contains S. Choose a base Δ of the roots of T over a separable closure whose positive root groups lie in P. Let Δ₀ ⊂ Δ be the simple roots with trivial restriction to S. For σ in the Galois group a unique w in the Weyl group has wσ(Δ)=Δ, and α ↦ wσ(α) is an action on the Dynkin diagram [W15](OBJECTS_11_ROOTS.md#w15) that preserves Δ₀. The restrictions of the other simple roots form the base of Φ that belongs to P, and two of them are equal exactly if the roots lie in one orbit. The Tits index is the Dynkin diagram with Δ₀ and this action. A semisimple G is determined up to isomorphism by its root datum over a separable closure, its index and its anisotropic kernel, the derived group of Z(S), together with the identification of the diagram of this kernel with Δ₀. The identification is needed. Let D₁ and D₂ be quaternion division algebras over k that are not isomorphic, which exist for k=ℚ. Then SL₁(D₁)² × SL₂(D₂) and SL₁(D₂)² × SL₂(D₁) are not isomorphic, and they share the root datum, the index and the kernel SL₁(D₁)² × SL₁(D₂)². G is called quasi-split if it has a Borel subgroup over k, which means Δ₀=∅. A semisimple G is split exactly if in addition the action is trivial. For k=ℝ the Satake diagram draws Δ₀ black, the other vertices white, and joins two white vertices with the same restriction by an arrow.

| G(ℝ) of real rank one | Multiplicities of a and 2a | dim Z(S) | G(ℝ)/P(ℝ) |
|---|---|---|---|
| SO(n,1), n ≥ 2 | n−1 and 0 | (n−1)(n−2)/2+1 | S^{n−1} |
| SU(n,1), n ≥ 2 | 2n−2 and 1 | (n−1)²+1 | S^{2n−1} |
| Sp(n,1), n ≥ 2 | 4n−4 and 3 | (n−1)(2n−1)+4 | S^{4n−1} |
| F₄₍₋₂₀₎ | 8 and 7 | 22 | S¹⁵ |

For p>q ≥ 1 SU(p,q) has Φ of type BC_q with multiplicities 2(p−q) for ±e_i, 1 for ±2e_i and 2 for ±e_i±e_j. SO(p,q) has type B_q with p−q for ±e_i and 1 for ±e_i±e_j. For a central division algebra D of dimension d² over any k the group SL_n(D) has type A_{n−1} with all multiplicities d², and Δ₀ contains all vertices of the diagram A_{nd−1} except every d-th one.

**Evidence.** Borel and Tits, *Groupes réductifs* (1965), and Borel, *Linear Algebraic Groups* (1991), chapter V, for tori, relative roots, root groups and parabolic subgroups over k. Tits, *Classification of algebraic semisimple groups* (1966), for the index and for theorem 2.7.1 on the determination of G, which later papers quote without the identification of the diagrams. Tits, *Représentations linéaires irréductibles d'un groupe réductif sur un corps quelconque* (1971), for representations over k. Knapp, *Lie Groups Beyond an Introduction*, chapters VI and VII, for restricted roots, and Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces* (1978), chapter X, for Satake diagrams. Petrov and Stavrova, [Tits indices over semilocal rings](https://arxiv.org/abs/0807.2140), also recall the indices over a field.

**Check.** Take the Hermitian form x₁x̄₃+x₂x̄₂+x₃x̄₁ on ℂ³. In SU(2,1) the matrices diag(t,1,1/t) form a maximal split torus, and its centralizer has dimension two. The roots e₁−e₂ and e₂−e₃ restrict to a and e₁−e₃ to 2a, so the multiplicities are 2 and 1 and 8=2+2·2+2·1. Both vertices of the diagram A₂ are white and joined by an arrow, so the group is quasi-split and not split. SL₃(ℝ) has six relative roots and SU(3) none, although all three groups have the same roots over ℂ.
