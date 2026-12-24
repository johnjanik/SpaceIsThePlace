# O19 · Actions, extensions and dynamical systems

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## NQ02

**noncommutative circles** · O19-002 · MSC2020 46L55 46L85

Finite rotations of a circle · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | C(S¹) crossed with a cyclic group of order n ≥ 2 acting by primitive rotations |
| Symmetry | The action is free. Retain the implementing unitaries |
| Dimension | Covering dimension one belongs to the orbit circle |
| Classification | Strong Morita equivalence to continuous functions on the quotient follows from freeness and properness |
| Realization | The map z ↦ zⁿ identifies orbits |

**G** Irreducibles are indexed by orbits with trivial stabilizer. **T** The finite symmetry has a character group. **Cn** Orbit representations give matrix fibers. **Sch** The imprimitivity module transports Hilbert modules.

**Check.** Multiplication by the coordinate and rotation commute only up to a primitive root. Each orbit representation has dimension n even though the quotient remains a circle.

## NQ03

**quantum 1D chains** · O19-003 · MSC2020 82B10 46L06 46L55

Infinite spin chain on ℤ · [T37](FAMILIES_31_45.md#t37) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Place M_d(ℂ) at each site with d ≥ 2. Complete the union of finite tensor products under identity inclusions |
| Symmetry | Translations shift sites. A Hamiltonian requires extra data |
| Dimension | One lattice direction, d local state-vector coordinates, d² local algebra dimensions over ℂ |
| Classification | The quasi-local algebra is UHF of type d to the infinite power |
| Realization | A state gives a GNS representation |

**G** Compatible density matrices restrict by partial trace. **T** Disjoint regions combine by tensor product. **Cn** Local observables on disjoint supports commute. **Sch** Keep the inclusion diagram of local algebras.

**Check.** For two spin-half sites the Hilbert space has dimension four and the observable algebra has dimension sixteen. Neither count changes the lattice direction.

## NQ04

**Toeplitz algebra** · O19-004 · MSC2020 47L80 46L80

Unilateral shift extension · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | S sends eⱼ to eⱼ₊₁ on ℓ² of the nonnegative integers. Take C*(S) |
| Symmetry | Gauge rotations multiply S by a phase |
| Dimension | The symbol circle has covering dimension one. The algebra is infinite-dimensional as a vector space |
| Classification | The symbol map onto C(S¹) takes S to z with kernel the compact operators |
| Realization | The extension pairs with the winding generator |

**G** Characters annihilate the compacts and factor through the symbol. **T** No fiber functor specified. **Cn** The defining shift representation sees the defect projection. **Sch** The extension induces a boundary map in K-theory.

**Check.** I−SS* projects onto e₀. With index defined by kernel minus cokernel, the shift has index −1.

## NQ08

**quantum Riemann surfaces** · O19-008 · MSC2020 46L85 47L80

Closed orientable quantum surface from boundary identifications · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | Fix g ≥ 1. Identify edges on the boundary of a 4g-gon by the standard product of commutators. Write π for the circle map onto the resulting wedge of 2g circles |
| Symmetry | Paired edges must have matching symbols with the specified orientations |
| Dimension | Two is the topological dimension of the classical surface. The symbol graph is one-dimensional |
| Classification | Take the inverse image of π* C(graph) under the Toeplitz symbol of NQ04 |
| Realization | The compact ideal survives and the quotient is the algebra of continuous functions on the graph |

**G** Characters see the identified boundary. **T** No tensor reconstruction asserted. **Cn** The extension retains the interior compact operators. **Sch** Its six-term sequence tests the attaching word.

**Check.** At g=1 the boundary word aba⁻¹b⁻¹ has zero winding in each generator. The induced index map on the two graph generators vanishes. This construction alone supplies no complex structure.

## NQ11

**foliation and groupoid algebras** · O19-011 · MSC2020 57R30 46L55

Holonomy algebra of an irrational linear foliation · [T32](FAMILIES_31_45.md#t32) · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | On the two-torus take leaves of slope irrational α. Use the reduced holonomy groupoid algebra |
| Symmetry | The transverse circle x = 0 has return action by rotation through α turns |
| Dimension | Leaves and transversal each have real dimension one. The ambient torus has dimension two |
| Classification | Reduction to the complete transversal gives a Morita equivalent algebra |
| Realization | The transverse crossed product is the irrational rotation algebra NQ06 |

**G** Transverse arrows record returns between points. **T** There is no chosen neutral fiber functor. **Cn** Regular representations complete the convolution algebra. **Sch** Groupoid equivalence transports modules.

**Check.** Every leaf is dense. A continuous invariant function is constant, while the return unitary acts nontrivially on the transverse coordinate.

## NQ12

**Penrose tilings** · O19-012 · MSC2020 52C23 46L55

Penrose rhombus translation hull · [T41](FAMILIES_31_45.md#t41) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | Close the translates of a matching-rule tiling in the local topology with fixed orientations and punctures |
| Symmetry | ℝ² translates tilings. A transversal marks a tile puncture at the origin |
| Dimension | Two translation directions and a zero-dimensional Cantor transversal |
| Classification | Use the reduced transformation groupoid algebra up to Morita equivalence with its puncture reduction |
| Realization | Recentring at another puncture defines a transverse arrow |

**G** Finite patches give clopen tests on the transversal. **T** Tile substitution alone supplies no Tannakian equivalence. **Cn** Convolution composes patch translations. **Sch** The transverse equivalence relates the two module categories.

**Check.** Moving the origin from puncture a to b and then c adds the two displacement vectors. Aperiodicity rules out nonzero translation stabilizers.

## NQ13

**crossed products** · O19-013 · MSC2020 46L55 46L05

Reduced crossed product for a discrete action · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | For a countable discrete group Γ acting on unital A by α, impose u_g a u_g* = α_g(a) |
| Symmetry | Covariance implements the action |
| Dimension | No general dimension follows from the number of group generators |
| Classification | Complete finite sums in the regular covariant representation using a faithful representation of A |
| Realization | The conditional expectation extracts the identity coefficient |

**G** Covariant representations must factor through the reduced norm to represent this completion. **T** For abelian Γ its dual acts by scaling coefficients. **Cn** Amenability suffices for full and reduced norms to agree. **Sch** Equivariant correspondences can descend to crossed products.

**Check.** For trivial action of ℤ on ℂ Fourier transform gives C(S¹). For irrational rotation on the circle one gets NQ06.

**References.** Murphy, *C∗-Algebras and Operator Theory*, Coburn, *The C∗-algebra generated by an isometry*, [Closed quantum surfaces from the Toeplitz extension](https://arxiv.org/abs/2306.05585), Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics* II, Connes, *Noncommutative Geometry*, chapter II, Kellendonk, *Noncommutative geometry of tilings and gap labelling*, and Williams, *Crossed Products of C∗-Algebras*.
