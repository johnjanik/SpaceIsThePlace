# Logarithmic structures, nodal degeneration and analytic boundary

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DG-IDs distinguish models of O14 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## DG04

**log schemes** · O14-004 · MSC2020 14A21 14D06

Fine saturated log scheme · [T31](FAMILIES_31_45.md#t31) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | On the étale site use a monoid sheaf M → (𝒪_X,·) inducing an isomorphism over units. Étale locally use charts by finitely generated integral saturated monoids. Write M̄ = M/𝒪_X×. |
| Symmetry | Log automorphisms respect the monoid map and the units. |
| Dimension | Record Krull dimension and the rank of the group completion of M̄ at each geometric point independently. |
| Classification | Log isomorphisms compare the full sheaves. Strict maps identify the pulled-back log structure with that of the source. |
| Realization | A smooth pair with simple normal crossings boundary uses functions invertible off the boundary. |

**G** A test arc with t mapping to u sⁿ for a unit u records contact order n on characteristic monoids. **T** Boundary monodromy requires chosen local systems beyond the characteristic monoid. **Cn** Continuous functions on the underlying scheme alone omit the marked boundary. **Sch** Log differentials admit dlog t at a marked coordinate, with dt = t dlog t.

**Check.** On the affine line with the origin marked, the chart ℕ → k[t] sends 1 to t. The characteristic rank jumps from zero to one at the origin. The trivial log structure on the same scheme has rank zero everywhere.

## DG14

**log schemes** · O14-004 · MSC2020 14D06 14A21 14B05

Semistable nodal family xy = t · [T31](FAMILIES_31_45.md#t31) · [T25](FAMILIES_16_30.md#t25) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Over a field k take Spec k[x,y,t]/(xy−t) over Spec k[t]. Mark t=0 on the base and xy=0 on the total space with divisorial log structures. |
| Symmetry | The action (x,y) ↦ (ux,u⁻¹y) preserves the fibers. Swapping x and y exchanges the branches. |
| Dimension | Total dimension two, fiber dimension one. At the node characteristic ranks are one on the base and two on the source. |
| Classification | The log chart ℕ → ℕ² sends 1 to (1,1). In general a degeneration is a flat family over a base with a marked point. Its fibers over the other points degenerate to the fiber there, the special fiber. Retain the map to the base when comparing degenerations. |
| Realization | Each nonzero fiber over a k-rational parameter is a multiplicative group as a variety. The special fiber is two affine lines crossing transversely. |

**G** For a test arc with finite orders a and b on x and y the order of t is a+b. **T** Over ℂ the two boundary loops map to the same generator of the fundamental group of the punctured base. **Cn** The circle action given by unit complex u preserves the product and acts on the nearby annulus. **Sch** Relative log differentials satisfy dlog x + dlog y = 0, giving a free rank-one module in this chart.

**Check.** As a k[t]-module the coordinate ring has basis 1 and the positive powers of x or y since every mixed monomial reduces by xy=t. This proves flatness. At t=0 both fiber partial derivatives vanish at the origin. The total space is smooth because t can be eliminated.

## DG05

**log stacks** · O14-005 · MSC2020 14A21 14D23

Algebraic stack equipped with a fine saturated log structure · [T31](FAMILIES_31_45.md#t31) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Use a smooth atlas with a fine saturated log structure and compatible descent isomorphisms over its groupoid. Include the cocycle on triple overlaps. |
| Symmetry | Automorphisms of an object carry actions on the pulled-back log structure. |
| Dimension | Track stack dimension and characteristic ranks separately. Positive-dimensional stabilizers can occur. |
| Classification | Compare by stack equivalence preserving log structures. No minimality convention for a moduli problem is implicit. |
| Realization | An invariant boundary on a smooth quotient atlas can give a descending divisorial log structure. |

**G** Tests are objects over schemes with compatible log morphisms when testing in log schemes. **T** Representations of stabilizers yield coefficient data at residual gerbes. **Cn** A complex analytic groupoid realization needs a topology and a choice of analytic completion. **Sch** Equivariant descent on a quotient atlas gives quasi-coherent coefficients.

**Check.** Over ℂ let the order-two group swap the axes of the plane. The invariant cross descends to the quotient stack. At the origin the stabilizer permutes the two generators of ℕ². A set of orbits forgets this action.

## DG08

**logarithmic analytic spaces** · O14-008 · MSC2020 14A21 32C15

Complex analytic space with fine saturated log structure · [T31](FAMILIES_31_45.md#t31) · [T28](FAMILIES_16_30.md#t28) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Use the analytic topology, a sheaf of monoids mapping to holomorphic functions under multiplication and the log condition on units. |
| Symmetry | Analytic log isomorphisms preserve characteristic monoids and holomorphic units. |
| Dimension | Separate complex dimension from boundary rank. In a coordinate normal crossings chart the latter counts vanishing boundary coordinates. |
| Classification | Compare log analytic spaces with their structure maps. Several markings can lie on the same complex space. |
| Realization | Analytification of the marked algebraic line gives the analytic log line. |

**G** A map of marked discs z ↦ zⁿ induces multiplication by n on characteristic monoids at the origin for n positive. **T** A local system on the punctured disc yields a representation of its fundamental group ℤ. **Cn** The circle of arguments supports the regular rotation representation. **Sch** Holomorphic logarithmic forms allow simple boundary poles generated locally by dz/z.

**Check.** For w = zⁿ, pulling back dw/w gives n dz/z. Thus the differential remembers contact order even when the image point is fixed.

## DG16

**logarithmic analytic spaces** · O14-008 · MSC2020 14A21 14F25

Kato–Nakayama realization of a simple normal crossings pair · [T31](FAMILIES_31_45.md#t31) · [T04](FAMILIES_01_15.md#t04) · [T28](FAMILIES_16_30.md#t28)

| Principle | Model under review |
|---|---|
| Structure | A point is a pair (x,h) with a character h from the group completion of M_x to S¹ agreeing with the phase of each unit at x. Use the topology given by projection and evaluation on local sections. |
| Symmetry | Log maps induce maps on characters by precomposition. |
| Dimension | Over a rank-r point the fiber is a torsor for (S¹)^r. A smooth complex d-fold with this boundary gives real dimension 2d with corners. |
| Classification | This topological realization forgets some holomorphic information. |
| Realization | In a marked disc the projection sends (r,u) to ru with r ≥ 0 and u in S¹. |

**G** Above a nonzero point phase is forced. At zero it is a free choice. **T** A representation of a boundary loop supplies monodromy coefficients. **Cn** Haar measure on the phase circle supports Fourier decomposition. **Sch** Pullback of local systems along a degree-n circle map raises the monodromy operator to its nth power.

**Check.** For DG14 over ℂ the node has phase torus (S¹)² mapping to the base circle by (u,v) ↦ uv. Fixing the base phase gives a circle, complementary to the interval in [DG07](OBJECTS_14_CONES.md#dg07).

**References.** Kato, *Logarithmic structures of Fontaine–Illusie*, Olsson, *Logarithmic geometry and algebraic stacks*, and Kato and Nakayama, *Log Betti cohomology, log étale cohomology, and log de Rham cohomology of log schemes over ℂ*. The affine family in DG14 describes a local smoothing. No properness hypothesis or global assertion about nearby cohomology is made.
