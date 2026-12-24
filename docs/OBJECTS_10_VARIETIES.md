# Y01–Y02 and Y21 · Varieties and curves

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Y-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Dimensions are Krull unless specified. Analytic comparisons use complex points after choosing a complex realization.

Throughout these records a variety is an integral separated scheme of finite type over a field k. Geometric integrality is stated separately. Some references allow reducible varieties.

## Y01

**Affine and projective varieties** · O10-001 · MSC2020 14A10 14R05

Affine varieties · [T26](FAMILIES_16_30.md#t26)

**Range.** In general a variety over a field k is an integral separated scheme X of finite type over k. Maps are morphisms over k, and sameness is isomorphism over k. X is quasi-projective if it is an open subscheme of a projective variety as in [Y21](OBJECTS_10_VARIETIES.md#y21). The plane without the origin is quasi-projective, neither affine nor projective. Hironaka's smooth proper threefolds that are not projective are not quasi-projective either. Every nonempty open subset of X has the same dimension, the transcendence degree of the function field over k. The Classification and Realization rows need X affine: 𝔸² and 𝔸² without the origin have the same global functions, and ℙⁿ has only constants. Two other conventions are in use. Some authors allow a reduced X with several components, such as xy=0. This is a finite union of varieties in the sense above. Others ask that X stays integral over an algebraic closure, which is stronger: x²+y²=0 is integral over ℝ and splits into two lines over ℂ. The table takes X affine.

| Principle | Model under review |
|---|---|
| Structure | Affine k-varieties with regular maps, represented by finitely generated k-algebras that are integral domains |
| Symmetry | Polynomial automorphisms of the coordinate algebra act in reverse |
| Dimension | Transcendence degree of the function field over k |
| Classification | Isomorphism of coordinate k-algebras classifies abstract affine varieties |
| Realization | Choosing generators gives a closed embedding in affine space |

**G** Solutions over every k-algebra record the represented functor. **T** The module unit recovers the coordinate ring. **Cn** For complex points the algebraic functions form a distinguished subalgebra of continuous functions. **Sch** Modules yield quasi-coherent coefficients.

**Check.** The hyperbola xy=1 is isomorphic to the punctured affine line by x with inverse x ↦ (x,1/x). Its presentation uses two coordinates but its dimension is one.

## Y21

**Affine and projective varieties** · O10-001 · MSC2020 14A10 14N05

Projective varieties · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Integral closed subvarieties of projective space over k with regular maps. The embedding is optional data |
| Symmetry | Projective linear symmetries of a presentation may see only part of the abstract automorphism group |
| Dimension | Dimension equals transcendence degree of the function field |
| Classification | Distinguish abstract isomorphism, polarized isomorphism and projective equivalence |
| Realization | Standard affine opens recover an affine atlas. Global functions alone generally do not recover the variety |

**G** Families of embeddings require an invertible sheaf and generating sections. **T** Tensor powers of the polarization give a graded section ring. **Cn** Complex points are compact. **Sch** Coherent sheaves carry twists by the polarization.

**Check.** The conic [s:t] ↦ [s²:st:t²] is abstractly ℙ¹ but its hyperplane bundle pulls back to 𝒪(2), of degree two instead of one.

## Y02

**algebraic curves** · O10-002 · MSC2020 14H05 14H10

Algebraic curves · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Integral k-varieties of dimension one. Use regular maps. For the moduli comparison restrict to smooth proper geometrically connected curves, genus g≥2 |
| Symmetry | Curve automorphisms appear as stabilizers in the moduli stack |
| Dimension | Curve dimension one. Over ℂ the smooth genus g stack has dimension 3g−3 for g≥2 |
| Classification | Smooth projective curves over ℂ are determined by their function fields up to ℂ-isomorphism. Smooth proper genus g families are classified by the stack ℳ_g |
| Realization | Normalization can change a singular curve while keeping its function field |

**G** Families over a test scheme retain automorphisms. **T** Local systems with a fiber functor encode monodromy. **Cn** A compact complex curve admits many metric realizations. **Sch** Étale and coherent coefficients answer different questions.

**Check.** The [cusp V04](OBJECTS_09_SINGULARITIES.md#v04) and its normalization have the same rational functions but distinct local rings. For genus one with marked origin see [Y05](OBJECTS_10_GROUPS.md#y05).

**Evidence.** Hartshorne, *Algebraic Geometry*, I.1–I.6, II.4, II.7 and Appendix B, and Deligne–Mumford, *The irreducibility of the space of curves of given genus*. The genus restriction keeps the moduli dimension formula within the stated scope.
