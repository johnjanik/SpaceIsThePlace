# D01–D03 · Homotopy types, homology and cohomology

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

D-IDs identify the mathematical models. O-IDs index the source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. All comparisons use the stated hypotheses.

## D01

**Homotopy types** · O03-001 · MSC2020 55P15 55P10

Weak homotopy types · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Spaces localized at weak homotopy equivalences, retaining derived mapping spaces. Use CW representatives for computations |
| Symmetry | Homotopy self-equivalences form a grouplike space under composition |
| Dimension | Cell dimension varies with the representative. Truncation bounds higher homotopy groups |
| Classification | A map inducing a bijection on path components and isomorphisms on every based homotopy group is a weak equivalence. Between CW complexes it is a homotopy equivalence |
| Realization | Singular complexes give the Kan model [D09](OBJECTS_03_STABLE.md#d09) |

**G** Derived maps from all probes determine the type by Yoneda. **T** Ordinary local systems see the fundamental groupoid. **Cn** Functions on a compact Hausdorff representative can retain more than homotopy type. **Sch** Space-valued local systems retain higher transport.

**Check.** The interval contracts to a point. Their CW dimensions differ, and their algebras of continuous complex functions differ since the interval has nonconstant functions. See [K09](OBJECTS_01_CELLS.md#k09).

## D02

**homology** · O03-002 · MSC2020 55N10 55U15

Singular homology functor · [T06](FAMILIES_01_15.md#t06)

| Principle | Model under review |
|---|---|
| Structure | Fix an abelian coefficient group A. Take singular chains over ℤ tensored with A. Composition of simplices with f induces f∗ from source to target |
| Symmetry | Self-equivalences act by graded automorphisms |
| Dimension | Degree n ≥ 0 indexes cycles modulo boundaries |
| Classification | Graded group isomorphism compares this invariant. It can identify different homotopy types |
| Realization | A cellular chain complex computes the same groups on CW spaces |

**G** Singular n-simplices are maps from the standard n-simplex. **T** No tensor fiber functor chosen. **Cn** A Hilbert chain model would require extra choices. **Sch** Derived tensor with A computes coefficients since singular chains are free and bounded below.

**Check.** The torus and S¹ ∨ S¹ ∨ S² both have integral homology ℤ, ℤ², ℤ in degrees 0, 1, 2 and zero above. Their standard cell structures have zero cellular differentials. Their fundamental groups are ℤ² and the nonabelian free group on two generators.

## D03

**cohomology** · O03-003 · MSC2020 55N10 55N45

Singular cohomology functor · [T06](FAMILIES_01_15.md#t06)

| Principle | Model under review |
|---|---|
| Structure | For constant abelian A use Hom over ℤ from singular chains to A. Precomposition gives pullback f* from target to source |
| Symmetry | Self-equivalences act by pullback, preserving cup products for commutative ring coefficients |
| Dimension | Cohomological degree n ≥ 0, separate from rank and geometric dimension |
| Classification | Compare graded groups or, for ring coefficients, the graded ring. Neither is claimed complete |
| Realization | For CW sources [D04](OBJECTS_03_CLASSIFIERS.md#d04) represents degree n by maps to K(A,n) |

**G** For CW sources classes pull back from the universal class. **T** No neutral tensor structure specified. **Cn** The cup product is a graded operation without a C*-norm here. **Sch** Derived Hom gives cochains with coefficients. For a connected X with universal cover X̃ and a module M over ℤ[π₁] the complex Hom over ℤ[π₁] from the chains of X̃ to M computes cohomology with local coefficients. For X = BG with a discrete group G this is group cohomology. Sheaf cohomology is the derived functor of global sections. For a profinite group continuous cochains with values in a discrete module compute its cohomology, and for the absolute Galois group of a field this is Galois cohomology.

**Check.** On the torus the two integral coordinate classes multiply to a generator of H². On the wedge in D02 every product of two degree-one classes vanishes by restriction to the summands. Thus the cup ring separates this pair while the groups agree.

**Evidence.** Hatcher, *Algebraic Topology*, [Chapter 2](https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf), §2.2 on cellular homology, [Chapter 3](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf), §3.2 on cup products, and [Chapter 4](https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf), Theorem 4.5 on CW complexes.
