# Q05 · States, representations and coefficients

[Coverage](COVERAGE_MATRIX.md#points-and-representations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Follow PR12–PR14 on the same algebra M₂(ℂ). The state selects an expectation, the representation supplies operators and the module retains an algebraic action. The passage between them must say which data survive.

The first MSC2020 code is primary. G treats test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## PR12

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 46L30

State of a unital C*-algebra A · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general A is a C∗-algebra with or without unit, and a state is a positive linear functional ω: A → ℂ of norm one. Positive functionals are bounded, and ‖ω‖ is the limit of ω(eᵢ) for every approximate unit of positive elements of norm at most one, so for unital A the condition is ω(1)=1. If A has no unit, ω extends to exactly one state of the algebra A⁺ with a unit added. For locally compact Hausdorff X the states of C₀(X) are the regular Borel probability measures, and the pure ones are the point evaluations. Norms of positive functionals add, so pure states are the extreme points in general. The state space is weak∗ compact exactly if A has a unit: on C₀(ℝ) the evaluations at n tend to 0. A state restricts to a state along ∗-homomorphisms B → A that take an approximate unit to an approximate unit. Along ℂ → M₂(ℂ), 1 ↦ e₁₁, the second coordinate vector state restricts to 0. [OS04](OBJECTS_20_FACTORS.md#os04) has the normal states of von Neumann algebras. The table takes A with unit.

| Principle | Point or representation |
|---|---|
| Structure | Choose a positive linear functional ω with ω(1) = 1 |
| Symmetry | Automorphisms act by precomposition |
| Dimension | Extremality does not measure a spatial dimension |
| Classification | Pure states are extreme points of the state space |
| Realization | For compact Hausdorff X pure states on C(X) are point evaluations |

**G** Restrict states along unital star homomorphisms. **T** A state need not preserve products. **Cn** The GNS construction of [OS17](OBJECTS_20_ALGEBRAS.md#os17) supplies a cyclic vector. **Sch** No six operations are assumed.

**Probe.** Compare states by equality on every observable of the fixed algebra.

**Loss.** One expectation functional can annihilate nonzero positive elements.

**Check.** On M₂(ℂ) the first coordinate vector state kills the second diagonal projection. The normalized trace is the average of the two coordinate states.

## PR13

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 46L05 46L30

Hilbert space representation of a unital C*-algebra A · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general a representation of a C∗-algebra A, with or without unit, is a ∗-homomorphism π: A → B(H), which has norm at most one. It is nondegenerate if the vectors π(a)ξ span a dense subspace of H. For unital A this says π(1)=1. Every representation is the orthogonal sum of a nondegenerate one and a zero one, so nondegenerate is usually part of the definition. Maps from π to ρ are the bounded operators T with Tπ(a)=ρ(a)T, and representations are the same if T can be chosen unitary. The GNS construction works for every state. Without unit the classes of an approximate unit converge to the cyclic vector. For locally compact Hausdorff X the nondegenerate representations of C₀(X) are given by the regular projection-valued Borel measures E on X with E(X)=1, and points of X give those on ℂ. Restriction along B → A keeps π nondegenerate if an approximate unit goes to an approximate unit. Those of a full crossed product are the covariant pairs of [OS24](OBJECTS_20_FACTORS.md#os24). For von Neumann algebras [OS04](OBJECTS_20_FACTORS.md#os04) adds normality. The table takes A with unit.

| Principle | Point or representation |
|---|---|
| Structure | Use a unital star homomorphism A → B(H) |
| Symmetry | Unitary intertwiners compare actions |
| Dimension | Hilbert dimension belongs to H |
| Classification | Cyclic GNS triples, defined in [OS17](OBJECTS_20_ALGEBRAS.md#os17), include a designated unit vector |
| Realization | Recover the state by the vector expectation |

**G** Precompose along unital star homomorphisms. **T** A tensor product of actions of the same A needs extra structure. **Cn** Purity corresponds to irreducibility in GNS. **Sch** An intertwiner category retains maps.

**Probe.** Require a unitary intertwiner carrying one cyclic vector to the other to compare pointed triples.

**Loss.** Forgetting the vector can merge distinct states even in an irreducible representation.

**Check.** Both coordinate vectors are cyclic for the defining action of M₂(ℂ) on ℂ². Their expectations on the first diagonal projection are 1 and 0.

## PR14

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 16D90 16D10

Algebraic left module · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general R is a ring with or without unit, and a left module is an abelian group M with a biadditive action that satisfies r(sm)=(rs)m. Maps are the additive f with f(rm)=rf(m), and two modules are the same if a bijective one exists. If R has a unit, a unital module has 1m=m, and every module is the direct sum of a unital one and one with zero action. Modules over R without unit are the unital modules over the ring R⁺=ℤ⊕R with a unit added. One often asks in addition that RM=M, which excludes nonzero modules with zero action. For algebras over a commutative ring k the action is k-linear and k takes the place of ℤ. Right modules over R are left modules over the opposite ring. Three kinds of modules carry more structure: Hilbert C∗-modules have an inner product with values in the algebra, see [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18), dg modules a grading and a differential, see [ZD27](CLASSIFIERS_03_DEGREES.md#zd27), and projective modules over a finite factor a dimension by its trace, see [ZD11](CLASSIFIERS_03_RANKS.md#zd11). The table takes unital complex algebras.

| Principle | Point or representation |
|---|---|
| Structure | Use a unital associative complex algebra and a unital action |
| Symmetry | Invertible module maps compare objects |
| Dimension | Vector dimension depends on which algebra presents the module category |
| Classification | Morita equivalence compares whole module categories |
| Realization | For a matrix algebra apply the first diagonal idempotent e to M |

**G** Restriction of scalars changes the algebra. **T** A balanced tensor product uses right and left actions. **Cn** Forgetting Hilbert structure leaves an algebraic module. **Sch** Derived module categories require an additional passage.

**Probe.** Keep action and module homomorphisms. An equivalence of module categories compares different presentations.

**Loss.** A module carries no specified cyclic unit vector or inner product.

**Check.** For A = M₂(ℂ), eℂ² is one-dimensional over eAe ≅ ℂ. The inverse equivalence sends it back via Ae tensored over ℂ.

## PR15

**Continuous geometry — Lattice elements with dimension** · Q05-009 · MSC2020 06C20 46L10

Projection in a type II₁ factor M · [T39](FAMILIES_31_45.md#t39) · [T02](FAMILIES_01_15.md#t02)

**Range.** In general an element a of an irreducible continuous geometry L with 0 ≠ 1 takes the place of p, and the normalized dimension function D of [K21](OBJECTS_01_ORDER.md#k21) takes the place of τ. Its range is [0,1] or {0,1/n,…,1} for some n ≥ 1. For the subspaces of an n-dimensional vector space over a field or skew field D is the dimension divided by n, and for the projections of a II₁ factor D=τ. D(a)=D(b) holds exactly if a and b have a common complement c, that is a∨c=b∨c=1 and a∧c=b∧c=0. For projections of a II₁ factor this is Murray–von Neumann equivalence. Lattice isomorphisms carry D over, since D is unique. If L is reducible, such a D is not unique, and continuous functions on the Stone space of the center of L take the place of numbers. For the projections of M₂(ℂ) ⊕ M₂(ℂ) these are the pairs of normalized ranks in the two blocks. The table takes a II₁ factor.

| Principle | Point or representation |
|---|---|
| Structure | Use the projection lattice and normalized trace τ |
| Symmetry | Unitaries act by conjugation |
| Dimension | τ(p) ranges through the real interval [0,1] |
| Classification | Equal trace characterizes Murray–von Neumann equivalence in this factor |
| Realization | A partial isometry witnesses equivalence by its initial and final projections |

**G** Test subobjects by inclusion. **T** No neutral fiber functor is assumed. **Cn** Use the finite factor trace. **Sch** A lattice alone supplies no coefficient theory.

**Probe.** Keep p as a lattice element and distinguish equality from equivalence.

**Loss.** Trace forgets incidence with other fixed projections.

**Check.** Choose p of trace 1/2. Then p and 1−p have equal dimension, but meeting each with p gives p and zero respectively.

## PR16

**Motivic geometry — Cohomological coefficient objects, not literally points** · Q05-010 · MSC2020 14F42 14C15

Rational motivic coefficients over a field k embedded in ℂ · [T44](FAMILIES_31_45.md#t44) · [T34](FAMILIES_31_45.md#t34)

| Principle | Point or representation |
|---|---|
| Structure | Use the geometric motives DM_gm(k,ℚ) of [MA11](OBJECTS_22_MOTIVES.md#ma11) |
| Symmetry | Isomorphisms transport objects and endomorphisms |
| Dimension | Cohomological degree and realization rank are separate |
| Classification | Compare objects in the chosen motivic category |
| Realization | Betti realization uses the embedding |

**G** A map Spec k → X is a geometric input. **T** A neutral Tannakian heart needs hypotheses, and [MA28](OBJECTS_22_MOTIVES.md#ma28) defines Nori motives without them. **Cn** Realization gives no preferred spectral triple. **Sch** The base indexes a category of coefficients, with pullbacks to its points as in [MA27](OBJECTS_22_MOTIVES.md#ma27).

**Probe.** Distinguish a section, its induced map of motives and the resulting realization. Record which arrow is under study.

**Loss.** Even the passage from sections to motivic maps can identify distinct sections.

**Check.** By affine-line homotopy invariance the projection from the affine line to Spec k induces an isomorphism of motives. Its zero and one sections both induce the inverse.

## PR17

**Gestalt — Categorified geometry associated to suitable coefficient formalisms** · Q05-011 · MSC2020 18N65 18M05

Categorical test for a Gestalt · [T45](FAMILIES_31_45.md#t45) · [T34](FAMILIES_31_45.md#t34)

| Principle | Point or representation |
|---|---|
| Structure | Use Scholze’s Gest = StRingᵒᵖ with the size conventions of DC11 |
| Symmetry | Equivalences respect the coherent monoidal tower |
| Dimension | Tower level indexes categorical structure |
| Classification | A test Gest(B) → Gest(A) corresponds to a Stefanich ring map A → B |
| Realization | A suitable six-functor formalism D supplies [X]_D over the base Gestalt |

**G** Vary B and retain composition. **T** The tower includes monoidal structure beyond any one fiber. **Cn** No operator representation is specified. **Sch** Level one gives D(X), level two includes kernels.

**Probe.** Compare maps in the relevant mapping space. For relative tests retain the structure maps to the base.

**Loss.** A single coefficient object in D(X) omits the tower. A test of [X]_D consists of compatible symmetric monoidal functors out of every level.

**Check.** The terminal object in the slice over X gives the kernel unit. Its endomorphism category is D(X ×_X X) ≃ D(X). This checks one compatibility, without constructing the conjectural arithmetic Gestalt.

### Reading

See [operator algebras](OBJECTS_20_ALGEBRAS.md), [projection dimensions](CLASSIFIERS_03_RANKS.md#zd11), [geometric motives](OBJECTS_22_MOTIVES.md#ma11), [Berkovich motives](OBJECTS_16_ANALYTIC.md#dc17), [DC11](OBJECTS_16_OPERATIONS.md#dc11) and [Scholze, Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), Definitions 1.18 and 1.26 and Lecture IX.

## PR18

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 46L08 46L05 16D90

Hilbert C∗-modules and strong Morita equivalence · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

| Principle | Classifier review |
|---|---|
| Structure | A is a complex C∗-algebra, with or without unit. A Hilbert A-module is a complex vector space E with a right action of A and a form ⟨x,y⟩ with values in A, linear in y, with ⟨x,ya⟩=⟨x,y⟩a, ⟨y,x⟩=⟨x,y⟩* and ⟨x,x⟩ ≥ 0, zero only for x=0. It is complete for the norm ‖⟨x,x⟩‖^(1/2). It is full if the values ⟨x,y⟩ span a dense subspace of A |
| Symmetry | Maps E → F are the adjointable operators T, those with an operator T*: F → E such that ⟨Tx,y⟩=⟨x,T*y⟩. They are bounded and A-linear. Two modules are the same if some T has T*T=1 and TT*=1, or equivalently if a surjective A-linear isometry exists |
| Dimension | For A=ℂ these are the Hilbert spaces with their dimension. For general A no number is defined. Projective modules over a finite factor have the trace dimension of [ZD11](CLASSIFIERS_03_RANKS.md#zd11) |
| Classification | Let K(E) be the closed span of the operators z ↦ x⟨y,z⟩ on E. B is strongly Morita equivalent to A if B ≅ K(E) for a full Hilbert A-module E. This is an equivalence relation on C∗-algebras, coarser than ∗-isomorphism |
| Realization | A with ⟨a,b⟩=a*b, the modules pAⁿ for projections p in Mₙ(A), and the sequences (aₙ) in A for which Σ aₙ*aₙ converges in norm. For compact Hausdorff X the modules pC(X)ⁿ are the sections of the complex vector bundles on X with a Hermitian metric |

**G** A ∗-homomorphism from A to the adjointable operators on a Hilbert B-module F turns E into the Hilbert B-module E ⊗_A F, the completion of the tensor product for ⟨x⊗y,x′⊗y′⟩=⟨y,⟨x,x′⟩y′⟩. **T** For A=ℂ the product E ⊗_A F is the tensor product of Hilbert spaces. Right modules over a noncommutative A have in general no product with values in right A-modules. **Cn** E ⊗_A H turns a representation of A on H into one of K(E). For full E this is an equivalence between the categories of nondegenerate representations. **Sch** For locally compact Hausdorff X the Hilbert modules over C₀(X) are the continuous fields of Hilbert spaces on X, with E the sections that vanish at infinity. They restrict to open and to closed subsets.

**Comparison with rings and with stable isomorphism.** If A and B have countable approximate units, they are strongly Morita equivalent exactly if A ⊗ K ≅ B ⊗ K for the compact operators K on ℓ² (Brown, Green and Rieffel). If A and B have units, strong Morita equivalence is the same as an equivalence of their categories of modules in the sense of [PR14](CLASSIFIERS_05_REPRESENTATIONS.md#pr14) by ℂ-linear functors (Beer).

**Difference from Hilbert spaces.** A closed submodule need not have a complement, and a bounded A-linear map need not have an adjoint. For A=C([0,1]) let E be the submodule of the functions f with f(0)=0. The only element of A orthogonal to E is 0, and the inclusion E → A has no adjoint T*, since T*(1) would be a function in E with the value 1 on (0,1].

**Probe.** Test x by the elements ⟨y,x⟩ of A for all y in E. They determine x, since y=x is allowed. For A=C₀(X) evaluation at a point gives the fiber of E there, a Hilbert space.

**Evidence.** Rieffel, *Induced representations of C∗-algebras* and *Morita equivalence for C∗-algebras and W∗-algebras* (both 1974). Brown, Green and Rieffel, *Stable isomorphism and strong Morita equivalence of C∗-algebras* (1977). Beer, *On Morita equivalence of nuclear C∗-algebras* (1982). Lance, *Hilbert C∗-Modules* (1995).

**Loss.** The Morita class forgets the size of matrix blocks. The category of Hilbert space representations forgets more. The nondegenerate representations of C([0,1]) and of C([0,1]²) are projection-valued Borel measures, and a Borel isomorphism between the interval and the square identifies the two categories. The algebras are not strongly Morita equivalent, because commutative algebras are so only if they are isomorphic.

**Check.** Let E be the space of row vectors of length two with the right action of M₂(ℂ) and ⟨x,y⟩=x*y, a matrix of rank at most one. These matrices span M₂(ℂ), so E is full. The operator z ↦ xy*z is multiplication by the number xy*, so K(E)=ℂ, and M₂(ℂ) and ℂ are strongly Morita equivalent. The module ℂ over ℂ ⊕ ℂ, on which the second summand acts by 0, is not full, and K(E)=ℂ there says nothing about the second summand.

## PR19

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 46L85 58B34 46L10 14A22

Five readings of noncommutative space · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

| Principle | Classifier review |
|---|---|
| Structure | A noncommutative space is an algebra of one of the kinds (a) to (e) below, read in the opposite direction: a map A → B stands for a map from the space of B to the space of A |
| Symmetry | Each reading has its own sameness: ∗-isomorphism in (a) and (c), strong Morita equivalence in (b), unitary equivalence in (d) and derived Morita equivalence in (e) |
| Dimension | The word fixes no dimension. A spectral triple in (d) has the exponent of [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) |
| Classification | For C∗-algebras with unit sameness in (a) implies sameness in (b), and this implies sameness in (e). M₂(ℂ) and ℂ are the same in (b) and not in (a) |
| Realization | The commutative cases are locally compact Hausdorff spaces in (a) and (b), localizable measure spaces up to null sets in (c) and, for algebras in degree 0, affine schemes in (e). In (d) they include closed Riemannian manifolds with an operator of Dirac type, and also the two points of [OS21](OBJECTS_20_SPECTRAL.md#os21). Under the further axioms of Connes’ reconstruction theorem only closed oriented manifolds remain |

**G** Commutative tests see little. For locally compact Hausdorff Y the maps A → M(C₀(Y)) of reading (a) are the continuous maps from Y to the space of characters of A, which is empty for M₂(ℂ). **T** Bimodules have a tensor product over the algebra in the middle, which composes the maps in (b) and (e). Right modules over one noncommutative algebra have in general none. **Cn** Reading (d) adds a Hilbert space and an operator D to the algebra. It is no property of the algebra alone. **Sch** Readings (b) and (e) keep a category of modules, and (a), (c) and (d) keep the algebra.

| Reading | Objects and maps from A to B | The same if | In place of points |
|---|---|---|---|
| (a) | C∗-algebras with or without unit, nondegenerate ∗-homomorphisms from A to the multiplier algebra M(B) | ∗-isomorphic, see [OS03](OBJECTS_20_ALGEBRAS.md#os03) | Pure states of [PR12](CLASSIFIERS_05_REPRESENTATIONS.md#pr12), and characters if A is commutative |
| (b) | C∗-algebras, Hilbert B-modules with a nondegenerate left action of A by adjointable operators, up to unitary equivalence | Strongly Morita equivalent, see [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18) | Irreducible representations of [PR13](CLASSIFIERS_05_REPRESENTATIONS.md#pr13) up to unitary equivalence |
| (c) | Von Neumann algebras, normal unital ∗-homomorphisms | Isomorphic, see [OS04](OBJECTS_20_FACTORS.md#os04) | Projections and normal states |
| (d) | Spectral triples, with unitary maps that carry algebra and D over | Unitarily equivalent, see [OS05](OBJECTS_20_SPECTRAL.md#os05) | States with the distance that D defines |
| (e) | Dg algebras over a field, dg bimodules in the derived category that are perfect over B | Derived Morita equivalent, see [NQ01](OBJECTS_19_CATEGORIES.md#nq01) | Perfect modules |

**Other uses.** Noncommutative projective schemes are categories of graded modules modulo finite-dimensional ones, see [FL08](CLASSIFIERS_04_MIDDLE.md#fl08). Quasi-isomorphism of dg algebras is a finer sameness than the one in (e), see [ZD27](CLASSIFIERS_03_DEGREES.md#zd27).

**What separates the readings.** M₂(ℂ) and ℂ are the same in (b) and (e) and different in (a) and (c). C([0,1]) and C([0,1]²) are different in (a), (b) and (e), and L∞ of the interval and L∞ of the square, both with Lebesgue measure, are the same in (c). The circle with D=−i d/dθ and the circle with 2D have the same algebra, and they are different in (d).

**Probe.** A point in reading (a) is a map to ℂ. In (b) a map from A to ℂ is a nondegenerate representation of A on a Hilbert space up to unitary equivalence, so M₂(ℂ) has one for each multiplicity and exactly one that is irreducible.

**Evidence.** Connes, *Noncommutative Geometry* (1994), for (a), (c) and (d), and [On the spectral characterization of manifolds](https://arxiv.org/abs/0810.2088) for the commutative case of (d). Rieffel (1974) as in PR18 for (b), and Echterhoff, Kaliszewski, Quigg and Raeburn, [A categorical approach to imprimitivity theorems for C∗-dynamical systems](https://arxiv.org/abs/math/0205322), for its maps. Woronowicz, *Unbounded elements affiliated with C∗-algebras and non-compact quantum groups* (1991), for the maps in (a). Keller, *On differential graded categories* (2006), for (e).

**Loss.** From (d) to (a) D is lost, and from (a) to (b) the size of matrix blocks. The weak closure of a C∗-algebra in a representation forgets the topology: C([0,1]) and C([0,1]²) act on L² of the interval and of the square with isomorphic weak closures.

**Check.** Compare M₂(ℂ) with ℂ. The dimensions 4 and 1 separate them in (a) and (c). Row vectors of length two give a strong Morita equivalence, see the Check of [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18), so they agree in (b), and the idempotent e₁₁ gives an equivalence of module categories, so they agree in (e). M₂(ℂ) has many pure states and one irreducible representation up to unitary equivalence. ℂ has one of each. So pure states can replace points in (a) and not in (b).
