# K01–K05 · Sets, points and graphs

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

K-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## K01

**Sets** · O01-001 · MSC2020 18B05 03E20

Category of small sets · [T01](FAMILIES_01_15.md#t01)

| Principle | Model under review |
|---|---|
| Structure | Fix a universe. Objects are its sets and arrows are all functions |
| Symmetry | Permutations of X |
| Dimension | Cardinality, with no geometric dimension imposed |
| Classification | Bijection classes are cardinals |
| Realization | The discrete-space functor into Top, with values in K03, is left adjoint to forgetting topology on arbitrary spaces |

**G** Maps 1 → X recover elements. **T** No tensor fiber functor chosen. **Cn** Bounded complex functions pull back along functions. **Sch** Discrete sets yield condensed sets using locally constant maps.

**Check.** Every function from discrete X to a space Y is continuous, since every inverse image is open. Functions into X need not be continuous, and a nonconstant map from a connected interval to a discrete set never is.

## K02

**finite sets** · O01-002 · MSC2020 18B05 03E20

Full finite-set category · [T01](FAMILIES_01_15.md#t01)

| Principle | Model under review |
|---|---|
| Structure | Full subcategory of K01 on finite sets, including ∅ |
| Symmetry | Sₙ for cardinality n |
| Dimension | Cardinality n ≥ 0 |
| Classification | A skeleton has one set of each finite cardinality |
| Realization | On the nonempty subcategory use the contravariant function algebra in [F01–F02](FOUNDATIONS.md) |

**G** Maps ∅ → X form a singleton. **T** Permutation modules need a chosen group action and field. **Cn** Functions on ∅ give the zero algebra, outside F02. **Sch** Finite fibers permit summation of coefficients.

**Check.** There is one function ∅ → ∅ and no function 1 → ∅. Deleting the empty object loses the initial object of FinSet.

## K03

**discrete spaces** · O01-003 · MSC2020 54A05 54F45

Discrete topological spaces · [T04](FAMILIES_01_15.md#t04) · [T01](FAMILIES_01_15.md#t01)

| Principle | Model under review |
|---|---|
| Structure | All subsets open, with continuous maps |
| Symmetry | All permutations |
| Dimension | Covering dimension 0 for nonempty examples |
| Classification | Homeomorphism iff equal cardinality |
| Realization | Restricted to discrete spaces, forgetting topology is an equivalence with K01 |

**G** Maps into X are locally constant. **T** No tensor category fixed. **Cn** C₀(X) uses functions vanishing at infinity. **Sch** Sheaves of sets are families indexed by points.

**Check.** Singletons give a disjoint open refinement of every open cover. For infinite X the singleton cover has no finite subcover, so compactness is independent of this zero dimension.

## K04

**points** · O01-004 · MSC2020 54A05 18B05

Terminal object in ordinary spaces · [T04](FAMILIES_01_15.md#t04) · [T01](FAMILIES_01_15.md#t01)

| Principle | Model under review |
|---|---|
| Structure | One-point space 1 with all continuous maps in Top |
| Symmetry | Trivial automorphism group |
| Dimension | Covering dimension 0 |
| Classification | Terminality determines 1 up to unique isomorphism |
| Realization | Top(1,X) gives the underlying set, forgetting topology |

**G** A generalized element has arbitrary test domain U. **T** No representation input. **Cn** C(1) is ℂ. **Sch** Sheaves on 1 reduce to their values there.

**Check.** Discrete and indiscrete two-point spaces have the same point set. Neither bijection from the indiscrete pair to the discrete pair is continuous, while both inverses are. Scheme-valued and topos points require separate tests.

## K05

**graphs** · O01-005 · MSC2020 05C60 05C50

Finite simple undirected graphs · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | Finite vertex sets with edges given by two-element subsets, maps sending edges to edges |
| Symmetry | Adjacency-preserving permutations |
| Dimension | One-dimensional realization when any edge exists, zero for nonempty edgeless graphs |
| Classification | Adjacency matrices up to simultaneous permutation of rows and columns |
| Realization | Add singleton faces and the empty face to obtain a complex in K06. General simplicial maps may collapse edges |

**G** Maps from a single edge pick ordered adjacent pairs. **T** Vertex permutation representations require a field. **Cn** Adjacency acts on ℓ² of vertices. **Sch** Cellular coefficients can be placed on vertices and edges.

**Check.** A triangle graph has three edges and no filled face. Adding the 2-simplex changes the circle into a disk despite the identical 1-skeleton.

**Evidence.** The checks use the definitions of terminal objects, discrete topology and simple graphs. For categorical conventions see Mac Lane, *Categories for the Working Mathematician*, I.5 and IV.1. For graph conventions see Diestel, *Graph Theory*, §1.1. For the geometry of the last example see [K06–K09](OBJECTS_01_CELLS.md).
