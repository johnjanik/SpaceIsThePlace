# Y03 and Y23–Y28 · Seven overlapping surface classes

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Y-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Dimensions are Krull unless specified. Analytic comparisons use complex points after choosing a complex realization.

All seven models are smooth connected projective surfaces over ℂ. The labels overlap and do not exhaust surface classification. Here q is the dimension of H¹(𝒪), K is the canonical line bundle, and κ denotes Kodaira dimension. The dimension of the surface itself is always two.

## Y03

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J26 14E08

Rational surfaces · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Surfaces birational to ℙ². Compare regular isomorphism and birational equivalence separately |
| Symmetry | Birational self-maps need not act everywhere regularly |
| Dimension | Complex 2, κ=−∞ |
| Classification | Function field ℂ(u,v) detects rationality in this scope |
| Realization | Blowing up a smooth point preserves birational type |

**G** Exceptional curves test the contraction. **T** The H² Hodge structure alone misses the positions of blown-up points. **Cn** Compact complex topology records Betti numbers. **Sch** The intersection form on divisor classes separates some models, but not ℙ¹ × ℙ¹ from the ruled surface ℙ(𝒪 ⊕ 𝒪(2)) over ℙ¹.

**Check.** Blowing up one point of ℙ² raises the Picard rank from one to two. The surfaces are birational and cannot be isomorphic.

## Y23

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J26 14H60

Ruled surfaces · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Surfaces birational to C × ℙ¹ for a smooth projective curve C. For a marked geometrically ruled model take ℙ(E) for a rank-two vector bundle on C |
| Symmetry | Fiber-preserving automorphisms for a marked ruling |
| Dimension | Complex 2, generic fiber dimension 1, κ=−∞ |
| Classification | The base curve determines the birational type. Distinguish isomorphism of a marked bundle from this coarser relation |
| Realization | The projection ℙ(E) → C is the ruling. A surface only birational to C × ℙ¹ need not carry one, for example ℙ² |

**G** Sections correspond to quotient line bundles in the quotient convention. **T** Twisting E by a line bundle preserves its projectivization, so the ruling alone cannot recover E. **Cn** Product topology does not specify an algebraic ruling. **Sch** Direct image of 𝒪 for the bundle recovers 𝒪 on C.

**Check.** ℙ¹ × ℙ¹ has an affine plane chart and two projections. It belongs to Y03 and Y23. For a positive-genus base the irregularity q equals its genus and rules out rationality.

## Y24

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J28 14J42

K3 surfaces · [T26](FAMILIES_16_30.md#t26) · [T22](FAMILIES_16_30.md#t22)

| Principle | Model under review |
|---|---|
| Structure | K trivial and q=0. Use algebraic isomorphisms, recording a polarization separately |
| Symmetry | Automorphisms act on H² preserving the intersection pairing |
| Dimension | Complex 2, real 4, κ=0 |
| Classification | A primitive polarization of fixed degree defines a finer moduli problem |
| Realization | Each Kähler class admits a Ricci-flat representative. Compare [N10](OBJECTS_08_HERMITIAN.md#n10) |

**G** Smooth hypersurface families test deformations. **T** H² with its rational Hodge tensors yields a Mumford–Tate group, losing the integral marking. **Cn** A Laplacian requires a metric choice. **Sch** The holomorphic two-form spans H⁰(K).

**Check.** A smooth quartic in ℙ³ has K=𝒪 by adjunction. The hypersurface exact sequence and line-bundle cohomology give H¹(𝒪)=0.

## Y25

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J28

Enriques surfaces · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Minimal surfaces with q=0 and K nontrivial of order two, over ℂ. Use algebraic isomorphisms |
| Symmetry | The canonical double cover has a free deck involution |
| Dimension | Complex 2, κ=0 |
| Classification | The canonical bundle separates this class from K3 surfaces |
| Realization | The canonical étale double cover is a K3 surface |

**G** Pullback to the cover trivializes K. **T** The sign character of the double cover detects the order-two canonical bundle. **Cn** Continuous functions alone do not specify K. **Sch** The cover uses the algebra 𝒪 ⊕ K with a trivialization of K squared.

**Check.** A nonzero section of K would square to a nonzero constant on the connected projective surface. It would trivialize K. Thus H⁰(K)=0 although H⁰(K²) has dimension one.

## Y26

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14K05 14K10

Abelian surfaces · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Two-dimensional abelian varieties. Preserve the origin for group isomorphisms |
| Symmetry | Translations act on the underlying variety, only the identity translation fixes zero |
| Dimension | Complex 2, q=2, κ=0 |
| Classification | A principal polarization gives an object of 𝒜₂. Unpolarized or isogeny classification asks a different question |
| Realization | Analytically a projective complex torus of dimension two |

**G** Pairs of elliptic curves give product families. **T** H¹ generates a rational Hodge tensor category with Betti fiber functor. **Cn** Scalar functions on the compact torus omit the polarization. **Sch** H¹ carries a rank-four integral lattice in the Betti realization.

**Check.** For E × F the two independent invariant one-forms distinguish it from a K3. Projection onto F with the zero section gives an elliptic fibration.

## Y27

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J27 14H52

Elliptic surfaces with section · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | A relatively minimal fibration onto a smooth projective curve with smooth genus-one generic fiber and a marked section. Use isomorphisms respecting fibration and section |
| Symmetry | Translations of the generic fiber need not preserve the chosen zero |
| Dimension | Total 2, base 1, generic fiber 1 |
| Classification | The fibration and zero section are extra data. A genus-one fibration can lack a section |
| Realization | Restriction to the generic point gives an elliptic curve over a function field |

**G** Pullback to closed points can reveal singular fibers. **T** The tensor category generated by the smooth fibers’ H¹ local system with evaluation at a base point recovers the algebraic monodromy group. **Cn** No distinguished metric on the total space. **Sch** Higher direct images can change at degenerate fibers.

**Check.** The projection E × ℙ¹ onto ℙ¹ has all fibers E and a section. Its other projection exhibits a ruling over E. Thus Y23 and Y27 can describe the same surface.

## Y28

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J29 14J70

Surfaces of general type · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Surfaces with big canonical bundle. Use isomorphism or explicitly marked birational comparison |
| Symmetry | Automorphisms act on the canonical ring |
| Dimension | Complex 2 and κ=2 |
| Classification | The canonical model is determined by the pluricanonical ring. Blowups can change the smooth model |
| Realization | Pluricanonical maps record asymptotic growth |

**G** Families of smooth degree-d hypersurfaces in ℙ³ supply examples for d≥5. **T** The automorphism action on H⁰(X,K^⊗m) for all m gives representations on the graded pieces. Tannaka reconstruction of the image requires the generated tensor category and a fiber functor. **Cn** Complex topology does not specify the canonical ring. **Sch** Pluricanonical sections multiply by tensor product.

**Check.** For a smooth quintic in ℙ³ adjunction gives K=𝒪(1), which is ample. A smooth quintic in ℙ⁴ instead has dimension three and trivial K. Ambient dimension matters.

**Evidence.** Beauville, *Complex Algebraic Surfaces*, chapters on birational geometry, ruled surfaces, Kodaira dimension and classification. See also Hartshorne, *Algebraic Geometry*, V.2–V.3, and Huybrechts, *Lectures on K3 Surfaces*, Ch. 1. The Enriques conventions here do not cover characteristic two.
