# Determinantal and Schubert varieties

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Y-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Dimensions are Krull unless specified. Analytic comparisons use complex points after choosing a complex realization.

## Y16

**determinantal varieties** · O10-016 · MSC2020 14M12 13C40

Generic matrix rank locus over a field k · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | In m by n matrix space impose all minors of size r+1 for 0 ≤ r ≤ min(m,n). |
| Symmetry | Left and right changes of basis preserve rank. |
| Dimension | Dimension r(m+n−r), obtained on the dense rank-r orbit by choosing the image and then a surjection onto it. |
| Classification | Geometric orbits are indexed by rank. Their closures use the weak rank inequality. |
| Realization | The incidence variety of an r-plane containing the image maps properly onto the locus and is an isomorphism over rank r. |

**G** Test minors in the ring itself, including nilpotents. **T** Exterior powers express the equations equivariantly. **Cn** Functions on complex points omit infinitesimal test data. **Sch** The universal matrix gives a complex of vector bundles with rank-dependent fiber cohomology.

**Check.** For 2 by 2 matrices of rank at most one, the determinant has no linear term at zero. The tangent space there has dimension four while the hypersurface has dimension three.

## Y17

**Schubert varieties** · O10-017 · MSC2020 14M15 14M12

Schubert varieties for a fixed complete flag F in kⁿ · [T26](FAMILIES_16_30.md#t26) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | In Gr(d,n) require dim(W ∩ F_{i_j}) ≥ j for strictly increasing indices 1 ≤ i₁ < … < i_d ≤ n. Use minors of W → kⁿ/F_{i_j} for scheme structure. |
| Symmetry | The Borel subgroup preserving F acts with cells as orbits. |
| Dimension | Cell and closure have dimension Σ(i_j−j). The ambient Grassmannian has dimension d(n−d). |
| Classification | Indices classify orbit closures relative to F. Componentwise order gives inclusion. |
| Realization | On the complete flag variety use permutations with dimension given by inversion number. SL₃/B has complex dimension three and real dimension six over ℂ. |

**G** Test a rank-d subbundle by the vanishing of the specified minors. **T** Plücker coordinates come from the exterior power representation. **Cn** A compact analytic flag manifold admits a continuous function algebra. **Sch** Intersection complexes extend coefficients from cells across singular closures.

**Check.** In Gr(2,4), indices (2,4) impose meeting F₂ in at least a line. On the chart of graphs from F₂ to a complement the condition is exactly the determinant equation of Y16. At F₂ the three-dimensional Schubert divisor is singular.

**Scope and evidence.** These flags are finite-dimensional. Affine Grassmannians require a separate loop-group model. See Bruns and Vetter, *Determinantal Rings*, chapter 2, and [Brion, Lectures on the geometry of flag varieties](https://arxiv.org/abs/math/0410240), §1.
