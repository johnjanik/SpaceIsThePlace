# Galois covers, ramification and Frobenius

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

U-IDs distinguish models of O12 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions are Krull unless qualified.

## U16

**Galois coverings** · O12-016 · MSC2020 14F35 14F20

Connected finite étale Galois cover Y → X of a connected locally Noetherian scheme · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | A finite étale surjection with connected source whose deck group acts simply transitively on a geometric fiber. |
| Symmetry | After marking a lift of a geometric base point the cover corresponds to a finite quotient of the étale fundamental group. |
| Dimension | Relative dimension zero. Geometric fiber cardinality equals degree and deck group order. |
| Classification | Open normal subgroups classify connected Galois covers up to isomorphism over X. Naming the quotient group requires additional identification. |
| Realization | The torsor identity identifies the fiber product Y ×_X Y with a disjoint union of copies of Y indexed by deck transformations. |

**G** Test lifts of a map by sections of the pulled-back cover. **T** Linearizing finite monodromy gives representations. Recovery of the profinite group uses the finite-set fiber functor. **Cn** Deck transformations act by permutation matrices on the finite geometric fiber. **Sch** Descent along the cover produces local systems from representations of the deck group.

**Check.** Over ℤ[1/2], adjoining i with i² = −1 gives a connected double cover. Its derivative 2i is invertible, and conjugation interchanges the two geometric lifts. See [M01–M05](ARITHMETIC.md).

## U20

**Galois coverings** · O12-016 · MSC2020 11R32 11S15

Normalization in a finite Galois extension of number fields · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | For L/K use Spec 𝒪_L → Spec 𝒪_K, finite and generically étale. Remove the ramified primes to obtain a cover as in [U16](OBJECTS_12_COVERS.md#u16). |
| Symmetry | The stabilizer D of a prime above p maps onto the residue Galois group with inertia kernel I. |
| Dimension | For a prime of K, degree equals efg with ramification index e, residue degree f and number of primes above it g. |
| Classification | Retain the extension over K and decomposition and inertia groups up to conjugacy. |
| Realization | At an unramified prime with residue cardinality q, arithmetic Frobenius induces x ↦ x^q. A different lift of the prime conjugates the element. |

**G** At a branch prime the geometric fiber may have nilpotents despite constant scheme-theoretic length. **T** A representation recovers Frobenius action on inertia invariants even when the lift is ambiguous. **Cn** A unitary deck action distinguishes fixed vectors from the sign component. **Sch** Direct image of constant coefficients is lisse on the étale locus. Inertia controls extension across its boundary.

**Check.** For ℚ(i)/ℚ the fiber at 2 is 𝔽₂[t]/((t+1)²), with e=2, f=g=1. At 3 Frobenius sends i to −i and at 5 it fixes i. Thus the sign representation has values −1 and +1 at these unramified primes.

**Comparison with the prime orbit.** [A08–A10](ARITHMETIC.md) distinguish the period log p from coefficient monodromy. At the same prime 3 the constant and sign lines have the same return time and respective return maps +1 and −1. A period alone cannot select the coefficient representation. The sign character is self-inverse, so use [U11](OBJECTS_12_FIELDS.md#u11) to test the Frobenius convention.

**References.** [Stacks Project, Fundamental Groups of Schemes](https://stacks.math.columbia.edu/download/pione.pdf), sections on finite étale covers and Galois covers, and Neukirch, *Algebraic Number Theory*, chapter I.
