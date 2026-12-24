# One closed disc in Berkovich, rigid and adic geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Fix a complete nontrivially valued non-Archimedean field K. Work with strict K-affinoid algebras A. For the shared example A = K⟨T⟩ consists of series whose coefficients tend to zero. Write A° for power-bounded elements.

## Z14

**Berkovich spaces and spectra** · O13-003 · MSC2020 14G22 46S10

Berkovich affinoid spectrum ℳ(A) · [T28](FAMILIES_16_30.md#t28) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | Points are bounded multiplicative real-valued seminorms extending the absolute value of K. Use the topology of pointwise evaluation. |
| Symmetry | Bounded K-algebra automorphisms act by precomposition. |
| Dimension | Analytic dimension equals the Krull dimension of A in this strict affinoid setting. The spectrum is compact Hausdorff. |
| Classification | Keep the analytic sheaf with the spectrum to recover A by global sections. |
| Realization | Each point gives a map into its completed residue field by quotient, fraction field and completion. |

**G** Bounded maps to complete valued extensions induce seminorms by pullback. **T** The seminorm alone supplies no tensor fiber functor on a category of local systems. **Cn** Complex continuous functions reconstruct the compact Hausdorff space but discard its K-analytic sheaf. **Sch** Affinoid coherent sheaves correspond to finite A-modules.

**Check.** The Gauss norm sends a series to the maximum coefficient norm. It has zero kernel on K⟨T⟩, so it cannot arise from a maximal ideal. Both it and evaluation at 1 give T norm one, but only the latter kills T−1.

## Z03

**Berkovich spaces and spectra** · O13-003 · MSC2020 14G22 12J25

Good Berkovich analytic spaces · [T28](FAMILIES_16_30.md#t28) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | Glue analytic domains with compatible affinoid structures. In a good space every point has an affinoid neighborhood. |
| Symmetry | Analytic isomorphisms transport completed residue fields. |
| Dimension | Use local analytic dimension. Hausdorffness of affinoid charts alone does not imply global Hausdorffness. |
| Classification | Compare analytic atlases and their sheaves under analytic isomorphisms. |
| Realization | Analytification of the affine line includes discs of different radii. |

**G** A valued extension point determines an underlying point with a compatible embedding of completed residue fields. **T** Representations of an étale fundamental group encode local systems under the relevant finiteness conditions. **Cn** On a locally compact Hausdorff realization continuous functions see the topology. **Sch** Restriction to analytic domains supplies local coefficient categories and gluing.

**Check.** Glue two closed discs by the identity on the punctured disc. Each origin has a disc neighborhood, but the two origins have no disjoint neighborhoods. This explains the Hausdorff qualification in the manuscript.

## Z04

**rigid analytic spaces** · O13-004 · MSC2020 14G22 14G20

Classical Tate rigid analytic spaces · [T29](FAMILIES_16_30.md#t29) · [T28](FAMILIES_16_30.md#t28)

| Principle | Model under review |
|---|---|
| Structure | Glue affinoids along admissible opens with the admissible Grothendieck topology. |
| Symmetry | Bounded analytic coordinate changes preserve the admissible structure. |
| Dimension | The closed disc has analytic dimension one even though all classical points are maximal ideals. |
| Classification | Affinoids are contravariantly described by their K-affinoid algebras. General spaces require descent across admissible covers. |
| Realization | Classical points have residue fields finite over K. |

**G** A bounded affinoid homomorphism A → B defines a map from the test affinoid of B. **T** A finite étale covering yields finite monodromy via a geometric base point. **Cn** On an affinoid the algebra of analytic functions is a non-Archimedean Banach algebra with no specified complex C*-structure. **Sch** Tate acyclicity supports gluing on affinoid covers.

**Check.** Over ℚ₃ the maximal ideal (T²+1) gives a degree-two point of the closed disc, splitting into two rational points over ℚ₃(i). The Gauss norm of Z14 is absent from the classical point set.

## Z05

**adic spaces (Huber)** · O13-005 · MSC2020 14G22 12J25

Huber analytic adic spaces in the affinoid finite-type case · [T29](FAMILIES_16_30.md#t29) · [T28](FAMILIES_16_30.md#t28)

| Principle | Model under review |
|---|---|
| Structure | Spa(A,A°) uses equivalence classes of continuous valuations bounded by one on A°. Rational subsets form a basis. Glue with the analytic and integral structure sheaves. |
| Symmetry | Isomorphisms preserve the valuation data and specialization order. |
| Dimension | The analytic disc has dimension one. Value-group rank is a different invariant. |
| Classification | Use morphisms of valued locally ringed spaces respecting the adic charts. |
| Realization | Passing to the maximal rank-one generization and normalizing on K gives the Berkovich comparison in this setting. |

**G** A valued test field with a selected open bounded valuation subring can retain higher-rank data. **T** Finite étale coefficients compare via the corresponding étale sites. **Cn** A Hausdorff function algebra cannot separate a point from its proper generization. **Sch** The integral structure sheaf records sections bounded by one.

**Check.** Over ℚ_p refine the Gauss valuation by the order at T = 0 on its residue field 𝔽_p(T). In additive lexicographic coordinates v(p) = (1,0) and v(T) = (0,1). Forgetting the second coordinate recovers the Gauss point.

**References.** Berkovich, *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*, Bosch, Güntzer and Remmert, *Non-Archimedean Analysis*, and Huber, *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*. The comparison concerns points of these specified models. A change of point set alone does not describe the associated sites.
