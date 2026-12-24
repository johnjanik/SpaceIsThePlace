# V04–V05 · Singular varieties and differentiable stratifications

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

V-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the stated hypotheses.

## V04

**singular varieties** · O09-004 · MSC2020 14B05 14H20

Singular complex algebraic varieties · [T26](FAMILIES_16_30.md#t26) · [T25](FAMILIES_16_30.md#t25)

**Range.** In general X is a reduced separated scheme of finite type over a field k, irreducible or not, with k-morphisms, and it is singular if some local ring is not regular. At a closed point x the test is dim m/m² over the residue field κ(x) against the Krull dimension of the local ring. A point on two components is always singular, as on xy=0, because a regular local ring is a domain. The singular points form a closed set without interior points. If X is smooth over k then it is regular, and the converse holds for perfect k. For k=𝔽_p(t) the curve y²=xᵖ−t is regular at the closed point y=0, where y generates m, and is not smooth there. Over such fields one has to say which test is meant. For reduced complex analytic spaces use the analytic local rings. The Realization row needs k=ℂ, and the normalization of a reducible X is the disjoint union of those of its components. The table keeps the word variety for integral X, as [Y01](OBJECTS_10_VARIETIES.md#y01) does, and takes k=ℂ.

| Principle | Model under review |
|---|---|
| Structure | Use reduced irreducible finite-type separated schemes over ℂ, with regular maps. A singular point has a nonregular local ring. At a closed point with maximal ideal m compare dimℂ(m/m²) with local Krull dimension |
| Symmetry | Algebraic automorphisms preserve the singular locus |
| Dimension | Local Krull dimension, Zariski tangent dimension and real stratum dimension are distinct data |
| Classification | Compare by scheme isomorphism over ℂ. Normalization gives a finite birational morphism and need not resolve all singularities in higher dimensions |
| Realization | Analytification preserves and reflects regularity at closed points. Passing on to the underlying topological space can hide a singular point |

**G** Maps from dual numbers over a fixed point test tangent vectors. **T** The local ring alone gives no specified neutral fiber functor. **Cn** Continuous scalar functions can lose the algebraic distinction. **Sch** The structure sheaf retains local rings. Constructible sheaves require a choice of coefficients. A suitable stratification only has to exist and may vary with the sheaf.

**Check.** For y²=x³ the origin has Krull dimension one and tangent dimension two because the relation has no linear term. The map t ↦ (t²,t³) normalizes the curve. It is a homeomorphism on complex points in the analytic topology. Away from zero the inverse is y/x and its absolute value is √abs(x), so it extends continuously at zero. The inverse cannot be regular there since regularity of the local ring is preserved by isomorphism.

## V05

**differentiable stratified spaces** · O09-005 · MSC2020 58A35 58A40

Differentiable stratified spaces in a reduced local model · [T25](FAMILIES_16_30.md#t25) · [T09](FAMILIES_01_15.md#t09)

**Range.** In general the functions may contain nilpotents. A differentiable space (X,𝒪) is locally the zero set of a closed ideal 𝔞 of C∞(ℝᴺ) with the functions C∞(ℝᴺ)/𝔞. It is a differentiable stratified space if X is Hausdorff and second countable with a locally finite partition into connected locally closed smooth manifolds, the closure of each stratum is its union with strata of lower dimension, and each stratum S is embedded, that is, functions of 𝒪 restrict to smooth functions on S and locally give all of them. Isomorphisms are isomorphisms of differentiable spaces that map strata diffeomorphically onto strata. If 𝔞 contains every function that vanishes on its zero set, the space is reduced and this is the definition of the table. In general the map of points does not determine the isomorphism, so the Symmetry row changes. The line with functions C∞(ℝ²)/(y²) has the automorphism y ↦ 2y, which fixes every point. Its point derivations have dimension two, while the reduced line has dimension one. The table takes the reduced case.

| Principle | Model under review |
|---|---|
| Structure | Use a locally finite frontier stratification with a sheaf locally given by restrictions of smooth functions from Euclidean neighborhoods to a locally closed subset. Each stratum is a smooth submanifold in those charts with the induced smooth structure |
| Symmetry | Stratum-preserving homeomorphisms pulling back the smooth sheaves isomorphically |
| Dimension | Record smooth stratum dimensions separately from the dimension of point derivations |
| Classification | Require compatibility of germs across strata. Whitney conditions and a conical atlas are additional tests in this convention |
| Realization | Forget the function sheaf to keep the stratified topology. Compare [L08–L09](OBJECTS_04_SMOOTH.md#l08) for other differential conventions |

**G** Smooth curves and point derivations probe allowed germs. **T** No tensor reconstruction assumed. **Cn** Continuous functions omit which germs admit smooth extensions. **Sch** Smooth sections must extend locally across adjacent strata.

**Check.** Use the real cusp with strata the origin and the two punctured branches. The parametrization t ↦ (t²,t³) is a stratified homeomorphism from the real line marked at zero, smooth on each stratum in both directions. Any smooth ambient germ F pulls back to a function with derivative zero at t=0. Hence the inverse coordinate t cannot be an ambient smooth restriction.

**One comparison across V04 and V05.** The complex algebraic calculation tests the local ring. The real calculation tests a sheaf of smooth functions on the real locus. The same polynomial parametrization permits both checks, with different scalar fields and different notions of map.

**Evidence.** Hartshorne, *Algebraic Geometry*, I.5, on nonsingularity. For the normalization, t is integral over ℂ[t²,t³] and belongs to its fraction field, while ℂ[t] is integrally closed. For differentiable stratifications see [Farsi–Pflaum–Seaton, appendix on stratified spaces](https://arxiv.org/pdf/1511.00371). For a regular point that is not smooth over a nonperfect field see Exercise III.10.1 of Hartshorne’s book. For the definition with nilpotents see Crainic and Mestre, [Orbispaces as differentiable stratified spaces](https://doi.org/10.1007/s11005-017-1011-6) (2018), Definition 48. The table of V05 takes the reduced case and excludes nilpotent thickenings.
