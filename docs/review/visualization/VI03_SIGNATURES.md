# VI03 · Signatures for the two cohomology branches

22 December 2026 · Proposed by Claude · Independent mathematical reviewer unassigned · [Work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [Pilot 5](../PILOT_05.md) · [R05](../charts/r-05.md)

E01 → E02 and E01 → E03 have a live relation and an R05 row. E01 → E05 and E01 → E06 have neither. The records and their claims exist. The rows below propose how to read them, in R05's format, so the viewer can show the branch as a preview. They add no relation, no claim and no floor.

## Signature rows

| Relation | Display | Ordered steps | Named inputs and intermediates | Result | Scope | Evidence |
|---|---|---|---|---|---|---|
| derham | E01→E05 | ET03.apply-functor | curve=E01 | E05 | pointed/Q | 220 |
| ladic | E01→E06 | ET09.base-change ET03.apply-functor | change=E01,Q→Qbar curve=EQbar | E06 | geometric/l | 69 |

Each step is witnessed by the claim that defines the target record. Both functors are contravariant on maps of curves. A model over ℤ, a complex embedding or a period basis is not an input to either.

## What the filtered space keeps

Two filtered ℚ-vector spaces with dimensions 2 and 1 are always isomorphic: pick a basis whose first vector spans the line. So E05 alone cannot tell two elliptic curves over ℚ apart. The information sits in the comparison. After an embedding ℚ ⊂ ℂ is fixed, CLM-0224 compares E05 with Betti cohomology over ℂ. The integral Betti lattice and the line F¹ inside that complex space determine the torus E02 (Silverman, *The Arithmetic of Elliptic Curves*, chapter VI). Neither determines the form over ℚ.

## What the representation keeps

CLM-0092 recovers the ℚ-isogeny class from the full representation at one prime ℓ. Isogenous curves give isomorphic rational representations, so the isomorphism class is lost. The global chart card for `etale` records that this realization forgets the Hodge filtration that de Rham retains.

No claim records a comparison between E06 and Betti cohomology with ℚℓ coefficients, which would need an embedding of the algebraic closure into ℂ. The viewer does not draw it.

## Questions for the reviewer

1. Is ET03 with a named functor the right type, or should a single evaluation be ET06 `realization-value`, as R05 does for M04 → M05?
2. Should the two branches become live relations? That needs claims on them and a decision under the freeze procedure.
