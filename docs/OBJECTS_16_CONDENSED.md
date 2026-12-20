# Condensed sets and groups, solid modules and liquid vector spaces

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DC-IDs distinguish models of O16 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use the profinite site with finite jointly surjective covering families and fixed size bounds as in [T35](FAMILIES_31_45.md#t35). For the analytic stack model in [DC10](OBJECTS_16_ANALYTIC.md#dc10) the light convention uses a smaller site. Comparisons require specifying which probes are allowed.

## DC07

**condensed sets and groups** · O16-007 · MSC2020 18F20 18F60

Condensed set · [T35](FAMILIES_31_45.md#t35) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | A sheaf of sets on the chosen profinite site. A space X supplies the sheaf of continuous maps into X. |
| Symmetry | An automorphism must be natural in every profinite probe. |
| Dimension | Cardinality on the one-point probe is only one invariant. No intrinsic geometric dimension is specified. |
| Classification | Use isomorphisms of sheaves. The value at a point need not determine the functor. |
| Realization | For a discrete target, maps from a profinite set are locally constant with finite image. |

**G** For a profinite S the sections are maps from the representable sheaf of S. **T** Set-valued sheaf data alone supplies no linear fiber functor. **Cn** For compact Hausdorff X, C(X) is a second realization. The general sheaf has no specified C*-algebra. **Sch** Finite jointly surjective covers impose compatibility of sections on all double overlaps.

**Check.** Give the same infinite profinite set S its original topology and then the discrete topology. Their point sets agree. The identity map from profinite S is continuous only for the original target. See [P17](OBJECTS_02_COMPACT.md#p17).

## DC15

**condensed sets and groups** · O16-007 · MSC2020 18F20 46M15

Condensed groups and abelian groups · [T35](FAMILIES_31_45.md#t35) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | A group object in condensed sets. Abelian group objects form the coefficient category used below. |
| Symmetry | Automorphisms respect both the group law and all restrictions between probes. |
| Dimension | Underlying cardinality, topological dimension and homological degree play separate roles. |
| Classification | A homomorphism is a natural transformation preserving the group law. Exactness for abelian sheaves uses local lifting for epimorphisms. |
| Realization | The additive group of ℤ_p is an inverse limit of finite cyclic groups in condensed abelian groups. |

**G** A section of ℤ_p over S is a compatible system of continuous residue maps S → ℤ/pⁿ. **T** The tensor product of condensed abelian groups represents bilinear maps. **Cn** The usual compact additive group ℤ_p has a Haar probability measure, an extra analytic realization. **Sch** Limits of sheaves are computed objectwise.

**Check.** A map ℤ_p → ℤ/pⁿ reducing modulo pⁿ is locally constant. All such reductions together give an identity section of ℤ_p with infinite image. No single finite stage represents that section.

## DC08

**solid modules** · O16-008 · MSC2020 46M18 18F20

Solid modules over the solid integers · [T35](FAMILIES_31_45.md#t35) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | For a profinite S with finite quotients S_i form ℤ[S]□ as the inverse limit of the free groups ℤ[S_i] with pushforward of coefficients. A condensed abelian group M is solid if every S → M extends uniquely along the Dirac map to a homomorphism ℤ[S]□ → M. |
| Symmetry | Morphisms between solid groups respect these extensions by uniqueness. |
| Dimension | This condition concerns completeness of coefficients and gives no geometric dimension. |
| Classification | Use the full subcategory of solid abelian groups. For a solid ring take modules in the solid symmetric monoidal category. |
| Realization | The left adjoint to inclusion is solidification. The solid tensor product uses this localization. |

**G** Test extension on all profinite S. Finite probes alone cannot detect solidity. **T** The tensor unit is ℤ and tensor products must use the stated solid convention. **Cn** An integral measure object here comes without a Hilbert norm or positivity requirement. **Sch** In the derived setting the extension test compares derived Hom complexes.

**Check.** For S with two points the free solid group is ℤ². If both points map to a singleton, the induced homomorphism sends (a,b) to a+b. This fixes the direction of the transition maps in the inverse limit.

## DC09

**liquid vector spaces** · O16-009 · MSC2020 46M15 46M18

Real p-liquid vector spaces for 0 < p ≤ 1 · [T35](FAMILIES_31_45.md#t35) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Use condensed real vector spaces V. Every map S → V from a profinite set must extend uniquely to a linear map from the measure object M_{<p}(S), the filtered colimit of M_q(S) for 0 < q < p in Scholze’s notation. |
| Symmetry | Linear automorphisms preserve the extension operation. |
| Dimension | The real parameter p controls the class of measures. It is unrelated to a prime index or a dimension. |
| Classification | Equivalently require the extension property for each M_q(S) in that range. Retain the parameter in comparisons. |
| Realization | Liquidification is left adjoint to inclusion and supplies the corresponding tensor product. |

**G** Probe by profinite S and extend the given values on Dirac measures. **T** The liquid tensor product uses liquidification. Existence of this product alone gives no Tannakian reconstruction. **Cn** A condensed real vector space has no automatic involution, multiplication or C*-norm. **Sch** The derived inclusion for this liquid category is fully faithful under the cited theorem.

**Check.** On a two-point probe, δ₁ and δ₂ map to v₁ and v₂. The extension sends aδ₁+bδ₂ to av₁+bv₂ for every allowed p. Infinite probes are needed to see the role of the parameter.

**References.** Scholze, [Lectures on Condensed Mathematics](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf), lectures I–II and Definition 5.1, and [Lectures on Analytic Geometry](https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf), lectures V–VI, Theorem 6.5. The integral and real models use different measure objects.
