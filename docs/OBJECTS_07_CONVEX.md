# J09–J11 · Convex sets, valuations and integral geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

J-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## J09

**convex sets** · O07-009 · MSC2020 52A20

Compact convex subsets of Euclidean space · [T24](FAMILIES_16_30.md#t24) · [T15](FAMILIES_01_15.md#t15)

| Principle | Model under review |
|---|---|
| Structure | Nonempty compact convex subsets of ℝⁿ with affine maps into other such sets. Include lower-dimensional sets |
| Symmetry | Affine automorphisms in the affine hull. Euclidean congruence uses a smaller group |
| Dimension | Dimension of the affine hull, possibly zero |
| Classification | In fixed coordinates the support function h(u)=max over x in K of u·x determines K by intersecting the half-spaces u·x ≤ h(u) |
| Realization | Minkowski addition becomes addition of support functions |

**G** Linear functionals test supporting hyperplanes. **T** No fiber functor fixed. **Cn** Each h is a continuous real function on the unit sphere. **Sch** No canonical coefficient theory specified.

**Check.** For a segment from a to b the support value is the larger of u·a and u·b. The two endpoints alone give the same values, so if convexity is dropped only the closed convex hull is recovered.

## J10

**valuations** · O07-010 · MSC2020 52B45 53C65

Continuous Euclidean-invariant valuations · [T24](FAMILIES_16_30.md#t24)

| Principle | Model under review |
|---|---|
| Structure | Real functions V on compact convex sets, zero on ∅, with V(K∪L)+V(K∩L)=V(K)+V(L) whenever the union is convex. Require Hausdorff continuity on nonempty sets and invariance under all Euclidean motions |
| Symmetry | Translations and orthogonal transformations preserve each such V |
| Dimension | The vector space of these functionals on ℝⁿ has dimension n+1. This is independent of a particular body’s dimension |
| Classification | Hadwiger’s theorem gives a unique linear combination of intrinsic volumes V₀ through Vₙ. Under positive dilation Vⱼ has degree j |
| Realization | Evaluate the tuple of intrinsic volumes to obtain shape invariants. This notion of valuation concerns convexity, distinct from field valuations |

**G** Balls of varying radius separate the coefficients by polynomial degree. **T** No tensor category specified. **Cn** Real functions on the space of bodies require no operator completion. **Sch** Inclusion–exclusion is a scalar identity without a chosen sheaf enhancement.

**Check.** For two overlapping intervals [0,2] and [1,3], length gives 3+1=2+2. Euler characteristic gives 1+1=1+1. Dilation changes length but leaves Euler characteristic unchanged.

## J11

**integral geometry** · O07-011 · MSC2020 53C65 52A22

Planar Crofton formula · [T24](FAMILIES_16_30.md#t24) · [T15](FAMILIES_01_15.md#t15)

| Principle | Model under review |
|---|---|
| Structure | For a planar compact convex body K with interior, integrate the number of intersections of its boundary with an unoriented line. Write lines as x·(cos θ,sin θ)=t with 0 ≤ θ < π and t real |
| Symmetry | Euclidean motions preserve the line measure dt dθ |
| Dimension | The space of lines has dimension two. The resulting perimeter scales with degree one |
| Classification | Fix the measure normalization. Perimeter equals half the integral of the intersection count. Exceptional supporting lines do not affect the integral |
| Realization | For each direction the count is two at almost every offset in the projection interval. Integrating over offsets gives twice the width. Thus perimeter is the integral of widths over θ |

**G** A moving line probes one-dimensional slices. **T** No tensor data chosen. **Cn** The integral gives a scalar observable and loses the direction profile. **Sch** Incidence projections organize the slices. No categorical integral transform assumed.

**Check.** For a radius R disk, each angle gives an offset interval of length 2R. Half of 2·2R·π gives 2πR. In the usual planar intrinsic-volume normalization perimeter is 2V₁ in J10.

**Evidence.** See Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, on support functions, Hadwiger, *Vorlesungen über Inhalt, Oberfläche und Isoperimetrie*, on invariant valuations, and Santaló, *Integral Geometry and Geometric Probability*, on planar Crofton formulas. The chosen line measure and the disk computation fix the numerical factor.
