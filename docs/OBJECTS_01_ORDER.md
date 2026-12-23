# K17–K21 · Lattices, domains and continuous geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

K-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## K17

**Boolean algebras** · O01-017 · MSC2020 06E05 06E15

Boolean algebras · [T02](FAMILIES_01_15.md#t02) · [T05](FAMILIES_01_15.md#t05)

| Principle | Model under review |
|---|---|
| Structure | Bounded distributive lattices with complements and bounded lattice maps |
| Symmetry | Boolean automorphisms |
| Dimension | For finite examples record atom count, distinct from size |
| Classification | Finite algebras are power sets of their atoms up to isomorphism |
| Realization | Stone duality sends a homomorphism to inverse image on ultrafilters. For infinite cases assume the Boolean prime ideal theorem |

**G** Maps to the two-element algebra detect ultrafilters. **T** No fiber functor chosen. **Cn** Clopens give characteristic projections on the Stone space. **Sch** Clopens form a basis for sheaf descent.

**Check.** A finite algebra with three atoms has eight elements and three ultrafilters. An element corresponds exactly to the atoms below it.

## K18

**Heyting algebras** · O01-018 · MSC2020 06D20 03G25

Heyting algebras · [T02](FAMILIES_01_15.md#t02) · [T05](FAMILIES_01_15.md#t05)

| Principle | Model under review |
|---|---|
| Structure | Bounded distributive lattices with implication characterized by c ≤ (a ⇒ b) iff c ∧ a ≤ b. Maps preserve all these operations |
| Symmetry | Heyting automorphisms |
| Dimension | No uniform numerical dimension |
| Classification | Isomorphism of the underlying ordered sets determines the operations via their universal properties |
| Realization | Opens of a space give an example with implication interior of the union of the complement of a with b |

**G** The adjunction tests implication against arbitrary c. **T** No fiber functor chosen. **Cn** Clopen projections alone miss noncomplemented opens. **Sch** Subterminal sheaves on a space encode opens.

**Check.** For 0 < a < 1 in the three-element chain, ¬a=0, so a ∨ ¬a is below 1. This is the open lattice of [S01](FOUNDATIONS.md).

## K19

**modular lattices** · O01-019 · MSC2020 06C05

Modular lattices · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | Lattices satisfying x ∨ (y ∧ z) = (x ∨ y) ∧ z for x ≤ z, with meet- and join-preserving maps |
| Symmetry | Lattice automorphisms |
| Dimension | Height for finite-length examples |
| Classification | Order isomorphism recovers joins and meets |
| Realization | Subspaces of a finite-dimensional vector space give intersection and sum as meet and join |

**G** Intervals test the modular identity. **T** Linear automorphisms act on subspaces but scalars act trivially. **Cn** Orthogonal projections require an inner product. **Sch** Coefficient diagrams can use inclusions.

**Check.** Three distinct lines in a plane violate distributivity since each pair spans the plane and intersects in zero. Modularity follows by writing a vector in (X+Y) ∩ Z as x+y and using X ⊆ Z to infer y ∈ Z.

## K20

**domains** · O01-020 · MSC2020 06B35 68Q55

Continuous domains · [T02](FAMILIES_01_15.md#t02) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Continuous dcpos with Scott-continuous maps. Directed sets are nonempty. Each x is the directed supremum of elements way below it. No least element required |
| Symmetry | Order automorphisms |
| Dimension | No imposed dimension |
| Classification | Order isomorphism preserves directed suprema and approximation |
| Realization | Scott opens are upper sets inaccessible by directed suprema. This differs from the Alexandrov topology in general |

**G** a ≪ x means every directed family with supremum ≥ x has a member ≥ a. **T** No tensor category selected. **Cn** Scott opens need not be recovered by Hausdorff observables. **Sch** Sheaves use Scott opens.

**Check.** In the inclusion order on subsets of ℕ, finite subsets approximate each set by directed union. The upper singleton {ℕ} is not Scott open because the directed finite subsets miss it.

## K21

**continuous geometries** · O01-021 · MSC2020 06C20 46L10

Continuous geometries · [T39](FAMILIES_31_45.md#t39) · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | Complete complemented modular lattices with meet continuous over increasing directed joins and the dual continuity for decreasing meets. Irreducibility, von Neumann’s Axiom VI, is not assumed. Use complete lattice isomorphisms |
| Symmetry | Order automorphisms, including conjugations in the projection example |
| Dimension | For a type II₁ factor normalized trace gives projection dimensions in [0,1] |
| Classification | Compare whole lattices by isomorphism. Trace instead classifies individual projections up to Murray–von Neumann equivalence in the fixed factor |
| Realization | The projection lattice of a type II₁ factor supplies a model. No inverse reconstruction of the factor asserted |

**G** Subintervals below a projection test corners. **T** No neutral tensor structure specified. **Cn** For orthogonal projections τ(p+q)=τ(p)+τ(q). **Sch** Comparison with categorical rank requires a specified coefficient category.

**Check.** For p of trace 1/2, its orthogonal complement has the same trace but is a different projection. The trace is a dimension function on elements. It does not put the lattice itself on a fractional-dimensional floor.

**Evidence.** See Davey–Priestley, *Introduction to Lattices and Order*, sections on Boolean algebras and Stone duality, Gierz et al., *Continuous Lattices and Domains*, Chs. I–II, and von Neumann, *Continuous Geometry*, Part I. For the operator model see [Introduction to von Neumann Algebras and Continuous Geometry](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/49A6FF4CC9DD8FDD8237F6BA3BE11980/S0008439500050621a.pdf/introduction-to-von-neumann-algebras-and-continuous-geometry.pdf). K20 uses order-theoretic approximation. K21 uses lattice continuity and complementation.
