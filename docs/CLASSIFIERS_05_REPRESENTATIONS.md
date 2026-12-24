# Q05 · States, representations and coefficients

[Coverage](COVERAGE_MATRIX.md#points-and-representations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Follow PR12–PR14 on the same algebra M₂(ℂ). The state selects an expectation, the representation supplies operators and the module retains an algebraic action. The passage between them must say which data survive.

The first MSC2020 code is primary. G treats test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## PR12

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 46L30

State of a unital C*-algebra A · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Point or representation |
|---|---|
| Structure | Choose a positive linear functional ω with ω(1) = 1 |
| Symmetry | Automorphisms act by precomposition |
| Dimension | Extremality does not measure a spatial dimension |
| Classification | Pure states are extreme points of the state space |
| Realization | For compact Hausdorff X pure states on C(X) are point evaluations |

**G** Restrict states along unital star homomorphisms. **T** A state need not preserve products. **Cn** GNS supplies a cyclic vector. **Sch** No six operations are assumed.

**Probe.** Compare states by equality on every observable of the fixed algebra.

**Loss.** One expectation functional can annihilate nonzero positive elements.

**Check.** On M₂(ℂ) the first coordinate vector state kills the second diagonal projection. The normalized trace is the average of the two coordinate states.

## PR13

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 46L05 46L30

Hilbert space representation of a unital C*-algebra A · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Point or representation |
|---|---|
| Structure | Use a unital star homomorphism A → B(H) |
| Symmetry | Unitary intertwiners compare actions |
| Dimension | Hilbert dimension belongs to H |
| Classification | Cyclic GNS triples include a designated unit vector |
| Realization | Recover the state by the vector expectation |

**G** Precompose along unital star homomorphisms. **T** A tensor product of actions of the same A needs extra structure. **Cn** Purity corresponds to irreducibility in GNS. **Sch** An intertwiner category retains maps.

**Probe.** Require a unitary intertwiner carrying one cyclic vector to the other to compare pointed triples.

**Loss.** Forgetting the vector can merge distinct states even in an irreducible representation.

**Check.** Both coordinate vectors are cyclic for the defining action of M₂(ℂ) on ℂ². Their expectations on the first diagonal projection are 1 and 0.

## PR14

**Noncommutative space — States, representations, modules (framework dependent)** · Q05-008 · MSC2020 16D90 16D10

Algebraic left module · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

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
| Structure | Use geometric motives with rational coefficients |
| Symmetry | Isomorphisms transport objects and endomorphisms |
| Dimension | Cohomological degree and realization rank are separate |
| Classification | Compare objects in the chosen motivic category |
| Realization | Betti realization uses the embedding |

**G** A map Spec k → X is a geometric input. **T** A neutral Tannakian heart needs hypotheses. **Cn** Realization gives no preferred spectral triple. **Sch** The base indexes a category of coefficients.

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
