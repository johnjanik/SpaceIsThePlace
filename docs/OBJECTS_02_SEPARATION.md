# P01–P07 · Topology and separation

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

P-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## P01

**Topological spaces** · O02-001 · MSC2020 54A05 18F60

Category Top · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Small sets X with opens containing ∅ and X, closed under arbitrary unions and finite intersections. Maps pull opens back to opens |
| Symmetry | Homeomorphisms |
| Dimension | No universal dimension assigned |
| Classification | Isomorphisms are bijections continuous both ways |
| Realization | Inverse image gives a contravariant functor to frames in P22 |

**G** Maps into S01 classify opens. **T** Local systems need a coefficient field and a fiber functor for reconstruction. **Cn** Complex continuous functions can miss points. **Sch** Sheaves glue over open covers.

**Check.** The identity from a discrete pair to an indiscrete pair is a continuous bijection. The inverse fails on a singleton open.

## P02

**Hausdorff and non-Hausdorff spaces** · O02-002 · MSC2020 54D10

Non-Hausdorff spaces, with the positive case in P07 · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Full subcategory of Top where some two distinct points have no disjoint open neighborhoods |
| Symmetry | Homeomorphisms preserve inseparability |
| Dimension | Failure of separation specifies no dimension |
| Classification | The complement of the Hausdorff class crosses the T₀ and T₁ boundaries |
| Realization | Every continuous map to a Hausdorff space identifies an inseparable pair |

**G** Pairs of point maps witness failure. **T** No representation category specified. **Cn** All complex continuous functions identify the pair. **Sch** Open-cover descent works without global Hausdorffness.

**Check.** If images were different, disjoint neighborhoods would pull back to disjoint neighborhoods. P04 on an infinite set shows that inseparability need not mean identical neighborhoods.

## P03

**indiscrete spaces** · O02-003 · MSC2020 54A05 54D10

Indiscrete topology · [T04](FAMILIES_01_15.md#t04) · [T01](FAMILIES_01_15.md#t01)

| Principle | Model under review |
|---|---|
| Structure | Only ∅ and X open. All functions between these spaces are continuous |
| Symmetry | All permutations |
| Dimension | Cardinality is the only size datum used |
| Classification | Homeomorphism classes correspond to cardinalities |
| Realization | Indiscrete topology is right adjoint to the underlying-set functor |

**G** All functions into an indiscrete space are continuous. **T** No tensor input. **Cn** Continuous scalar functions are constant on nonempty examples. **Sch** Every nonempty example has the same sheaf category as a point.

**Check.** On two points neither point can be distinguished by an open. The T₀ quotient collapses the pair.

## P04

**cofinite spaces** · O02-004 · MSC2020 54A05 54D10

Cofinite topology · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Opens are ∅ and complements of finite subsets. Use continuous maps |
| Symmetry | All permutations |
| Dimension | No dimension assigned |
| Classification | Cardinality determines homeomorphism type |
| Realization | Every subspace inherits the cofinite topology |

**G** A map into a cofinite space is continuous iff all point fibers are closed. **T** No tensor input. **Cn** Continuous scalar functions on infinite examples are constant. **Sch** A cofinite cover of a nonempty open admits a finite subcover.

**Check.** An infinite cofinite space is T₁ because singletons are closed. Any two nonempty opens intersect. On finite sets the same rule gives discrete topology.

## P05

**$T_0$ (Kolmogorov)** · O02-005 · MSC2020 54D10 54F05

Kolmogorov spaces · [T04](FAMILIES_01_15.md#t04) · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | For each distinct pair some open contains exactly one. Arrows are continuous |
| Symmetry | Homeomorphisms preserve specialization |
| Dimension | Order height need not measure covering dimension |
| Classification | T₀ iff x ≤ y defined by x in closure of {y} is antisymmetric |
| Realization | Identify points having identical opens to obtain the universal T₀ quotient |

**G** Maps to S01 distinguish points. **T** No fiber functor chosen. **Cn** S01 shows complex functions need not separate points. **Sch** The quotient preserves the frame of opens and hence sheaves.

**Check.** The Sierpiński pair has one proper nonempty open. It separates the two points in just one direction, so T₀ does not imply T₁.

## P06

**$T_1$ (Fréchet)** · O02-006 · MSC2020 54D10

T₁ spaces · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Singletons are closed. Use continuous maps. Fréchet here names T₁, distinct from Fréchet–Urysohn convergence |
| Symmetry | Homeomorphisms |
| Dimension | No implied numerical dimension |
| Classification | Equivalent to equality as specialization order |
| Realization | Forgetting to the specialization order loses all distinctions between T₁ topologies on the same set |

**G** Every point inclusion is closed. **T** No tensor structure chosen. **Cn** Scalar functions can still be constant as in P04. **Sch** Complements of points are opens and define subterminal sheaves.

**Check.** Discrete and cofinite topologies on an infinite set have identical specialization orders. Only the first is Hausdorff.

## P07

**$T_2$ (Hausdorff)** · O02-007 · MSC2020 54D10 54B10

Hausdorff spaces · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Distinct points admit disjoint open neighborhoods. Full subcategory of Top |
| Symmetry | Homeomorphisms |
| Dimension | Needs a separate dimension convention |
| Classification | Equivalent to closed diagonal in X × X |
| Realization | Equalizers of continuous maps into X are closed by pulling back the diagonal |

**G** Pairs of test maps detect coincidence. **T** No category of representations fixed. **Cn** A nonempty compact Hausdorff X is recovered as the character space of the algebra C(X) of all continuous complex functions, see [PH23](CLASSIFIERS_08_DUALITIES.md#ph23). **Sch** Sheaves restrict along open embeddings.

**Check.** Outside the diagonal, disjoint neighborhoods give a product rectangle missing the diagonal and conversely. Separating a point from each other point makes its complement open, hence T₂ implies T₁.

**Evidence.** See Munkres, *Topology*, §§12–13, 17–18 and 22. For the recovery of X from C(X) in P07 see Gelfand and Kolmogoroff, *On rings of continuous functions on topological spaces* (1939), and Gelfand and Naimark, *On the imbedding of normed rings into the ring of operators in Hilbert space* (1943), the source given with [PH23](CLASSIFIERS_08_DUALITIES.md#ph23). The witnesses above give T₂ ⇒ T₁ ⇒ T₀ and disprove both converses. See [S01](FOUNDATIONS.md) for the scaling quotient and [K03](OBJECTS_01_SETS.md#k03) for discrete spaces.
