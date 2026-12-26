# Y03 and Y23–Y29 · Algebraic surfaces and seven overlapping classes

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Y-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Dimensions are Krull unless specified. Analytic comparisons use complex points after choosing a complex realization.

The tables of Y03 and Y23 to Y28 take smooth connected projective surfaces over ℂ. The Range lines state the definitions over other fields and, where it is in use, for compact complex surfaces. Abelian surfaces over every field are the case g=2 of [Y04](OBJECTS_10_GROUPS.md#y04). The seven labels overlap and do not exhaust surface classification. [Y29](OBJECTS_10_SURFACES.md#y29) defines surfaces in general and says what the labels leave out. Here q is the dimension of H¹(𝒪), K is the canonical line bundle, and κ denotes Kodaira dimension. The dimension of the surface itself is always two.

## Y03

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J26 14E08

Rational surfaces · [T26](FAMILIES_16_30.md#t26)

**Range.** Over any field k an integral separated surface X of finite type is rational if it is birational to ℙ² over k, that is if its function field is isomorphic to k(u,v) over k. It may be singular, affine or nonprojective. It is geometrically rational if it becomes rational over an algebraic closure, and much of the literature over nonclosed fields calls this rational. The first property implies the second. The converse fails over ℝ. A proper surface that is rational over k has a k-point, and the quadric x²+y²+z²+w²=0 in ℙ³ has none. A k-point is not enough: a smooth projective model of y²+z²=(x²−1)(4−x²) has a real locus with two components, while the real locus of a smooth projective rational surface over ℝ is connected. Over ℂ both surfaces are rational. For smooth projective X the table holds over every field with k(u,v) in place of ℂ(u,v), except that Hodge structure and complex topology need k=ℂ. The table takes X smooth and projective over ℂ.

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

**Range.** Over any field k an integral surface is ruled if it is birational over k to C × ℙ¹ for a curve C over k, which can be taken smooth and projective if k is perfect. A narrower use reserves the word for the bundles ℙ(E) of the table. They are ruled, and ℙ² shows that the converse fails. In a wider use X is ruled if it becomes so over an algebraic closure. For smooth projective X this is equivalent to κ=−∞, in every characteristic. Over ℝ let A be an elliptic curve and Q the conic x²+y²+z²=0 without real points. Then κ(A × Q)=−∞. The rational curves of A × Q lie in fibers over A, so a ruling over ℝ would have base A and give Q a point over the function field of A. This field embeds in ℝ((t)), where x²+y²+z²=0 has no nonzero solution. So A × Q is ruled only in the wider sense. The map A × Q → A is smooth with fibers ℙ¹ over ℂ and is no bundle ℙ(E). Over an algebraically closed field every smooth proper map onto C with fibers ℙ¹ has the form ℙ(E) → C. The table takes k=ℂ.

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

**Range.** Over any field k a K3 surface is a smooth proper geometrically connected surface with K trivial and H¹(𝒪)=0, up to isomorphism over k. It is automatically projective. A complex K3 surface is a compact connected complex manifold of dimension two with the same two properties, up to biholomorphism. It is simply connected and Kähler, so Yau's theorem gives the Realization row. It is projective exactly if some line bundle L has L²>0, and these are the algebraic K3 surfaces over ℂ. The Kummer surface of a complex two-torus that is not projective is a complex K3 surface without this property. It has no polarization, so the Classification row does not apply to it. All complex K3 surfaces depend on 20 parameters, those with a polarization of fixed degree on 19. Over other fields H² means ℓ-adic cohomology of rank 22. In characteristic p there is no Hodge structure and no Kähler metric, and the Picard number can be 22, while in characteristic zero it is at most 20. The table takes projective surfaces over ℂ.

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

**Range.** Over an algebraically closed field an Enriques surface is a smooth projective surface with K numerically trivial and second Betti number 10, taken in ℓ-adic cohomology. Over any field k it is a smooth proper surface that becomes one over an algebraic closure. Outside characteristic two this says q=0, K nontrivial and K⊗K ≅ 𝒪, as in the table. Compact complex surfaces with these properties are projective. In characteristic two the group scheme of numerically trivial line bundles has order two, and there are three types. For ℤ/2, called classical, K has order two and q=0. For μ₂, called singular, and for α₂, called supersingular, K is trivial and q=1, so the Structure and Classification rows fail. The value b₂=10 still excludes K3 surfaces, where it is 22. The double cover is a torsor under the Cartier dual group scheme. In characteristic two it is étale, with a K3 surface above, only for μ₂. For the other two types it is inseparable. Over a field with nonsquares the étale cover of the table depends on the trivialization of K⊗K up to squares. The table takes k=ℂ.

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

**Range.** In general an elliptic surface over a field k is a smooth projective surface X with a map f onto a smooth projective curve C whose generic fiber is a smooth geometrically connected curve of genus one. Maps respect f. Some authors ask only that f exists. No section is required, and (−1)-curves may lie in the fibers. Contracting them in turn gives the unique relatively minimal model. A section excludes multiple fibers. The converse fails: divide E × E′ by a point (p,p′) with p and p′ of order two, for elliptic curves E and E′ that are not isogenous. The map to E′/p′ has smooth fibers and no section. Every Enriques surface over an algebraically closed field of characteristic other than two is elliptic over ℙ¹, with exactly two double fibers and hence no section. Without a section the generic fiber is a nontrivial torsor under its Jacobian, so the Realization row needs one. If the generic fiber has arithmetic genus one and is not smooth, f is quasi-elliptic, which occurs only in characteristics two and three. Holomorphically X is any compact complex surface. The table marks a section.

| Principle | Model under review |
|---|---|
| Structure | A relatively minimal fibration, in the sense (c) of [SX42](SUPPLEMENTAL_05_MEANINGS.md#sx42), onto a smooth projective curve with smooth genus-one generic fiber and a marked section. Use isomorphisms respecting fibration and section |
| Symmetry | Translations of the generic fiber need not preserve the chosen zero |
| Dimension | Total 2, base 1, generic fiber 1 |
| Classification | The fibration and zero section are extra data. A genus-one fibration can lack a section |
| Realization | Restriction to the generic point gives an elliptic curve over a function field |

**G** Pullback to closed points can reveal singular fibers. **T** The tensor category generated by the smooth fibers’ H¹ local system with evaluation at a base point recovers the algebraic monodromy group. **Cn** No distinguished metric on the total space. **Sch** Higher direct images can change at degenerate fibers.

**Check.** The projection E × ℙ¹ onto ℙ¹ has all fibers E and a section. Its other projection exhibits a ruling over E. Thus Y23 and Y27 can describe the same surface.

## Y28

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J29 14J70

Surfaces of general type · [T26](FAMILIES_16_30.md#t26)

**Range.** Over any field k a surface of general type is a smooth proper geometrically connected surface whose canonical bundle K is big. This means that dim H⁰(K^m) grows like m², or κ=2, and it does not change under extensions of k. Over a perfect field a singular or nonproper geometrically integral surface gets the name from a smooth projective surface birational to it. A compact complex surface with κ=2 is projective. The canonical ring is finitely generated over every field. Over an algebraically closed field its Proj, the canonical model, has at most rational double points. The rows of the table hold over every k, with isomorphism and birational equivalence taken over k. Two facts over ℂ do not carry over to characteristic p. Kodaira vanishing can fail. A surface dominated by ℙ² need not be rational: for p≥5 the Fermat surface of degree p+1 in ℙ³ has K=𝒪(p−3) ample and is dominated by ℙ² over an algebraic closure. The table takes k=ℂ.

| Principle | Model under review |
|---|---|
| Structure | Surfaces with big canonical bundle. Use isomorphism or explicitly marked birational comparison |
| Symmetry | Automorphisms act on the canonical ring |
| Dimension | Complex 2 and κ=2 |
| Classification | The canonical model is determined by the pluricanonical ring. Blowups can change the smooth model |
| Realization | Pluricanonical maps record asymptotic growth |

**G** Families of smooth degree-d hypersurfaces in ℙ³ supply examples for d≥5. **T** The automorphism action on H⁰(X,K^⊗m) for all m gives representations on the graded pieces. Tannaka reconstruction of the image requires the generated tensor category and a fiber functor. **Cn** Complex topology does not specify the canonical ring. **Sch** Pluricanonical sections multiply by tensor product.

**Check.** For a smooth quintic in ℙ³ adjunction gives K=𝒪(1), which is ample. A smooth quintic in ℙ⁴ instead has dimension three and trivial K. Ambient dimension matters.

**Evidence.** Beauville, *Complex Algebraic Surfaces*, chapters on birational geometry, ruled surfaces, Kodaira dimension and classification. See also Hartshorne, *Algebraic Geometry*, V.2–V.3, and Huybrechts, *Lectures on K3 Surfaces*, Ch. 1. The Ricci-flat metrics of Y24 are due to Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation, I* (1978). They exist on every complex K3 surface by Siu, *Every K3 surface is Kähler* (1983). For other base fields see Bombieri and Mumford, *Enriques' classification of surfaces in char. p, II* (1977) and *III* (1976), with Enriques surfaces in characteristic two, Cossec and Dolgachev, *Enriques Surfaces I* (1989), and Martin, Mezzedimi and Veniani, [Enriques surfaces of zero entropy](https://arxiv.org/abs/2406.18407) (2024), for the double fibers in Y27, Shioda, *An example of unirational surfaces in characteristic p* (1974), for the Fermat surfaces in Y28, and Mangolte, [Real rational surfaces](https://arxiv.org/abs/1503.01248), for ℝ.

## Y29

**algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type)** · O10-003 · MSC2020 14J10 14E30 14J25 14G17

Algebraic surfaces over a field and their Kodaira dimension · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | An integral separated scheme of finite type and dimension two over a field k, with morphisms over k. It may be singular, affine or proper. Smooth proper surfaces are projective, normal proper ones need not be |
| Symmetry | Automorphisms over k, and the larger group of birational self-maps, as for ℙ². For a minimal surface with κ ≥ 0 over an algebraically closed field the two groups agree |
| Dimension | Always two, the transcendence degree of the function field. The Kodaira dimension κ of a smooth projective surface is −∞, 0, 1 or 2 and depends only on the function field over k |
| Classification | Up to isomorphism, or up to birational equivalence over k. If k is algebraically closed and κ ≥ 0, a birational class of smooth projective surfaces contains exactly one minimal surface up to isomorphism. For κ=−∞ this fails |
| Realization | Every surface is birational to a regular projective one, which is smooth if k is perfect. A compact connected complex manifold of dimension two is algebraic exactly if it has two algebraically independent meromorphic functions |

**G** In a smooth projective family over a connected base the geometric fibers have the same κ, while h⁰(K) can jump. An Enriques surface in characteristic two with trivial K lifts to characteristic zero, where K has no section. **T** Blowing up a k-point adds a summand ℚ_ℓ(−1) to H². The part of H² orthogonal to the classes of all curves over an algebraic closure is a birational invariant. **Cn** The algebra of continuous functions does not determine κ. A Dolgachev surface with fibers of multiplicity 2 and 3 has κ=1 and is homeomorphic to ℙ² blown up in nine points, where κ=−∞. **Sch** On a smooth projective surface tensoring with K and shifting by two is the Serre functor of the derived category. An equivalence of these categories preserves the canonical ring and κ. An abelian surface and its dual are equivalent and need not be isomorphic.

| Kodaira dimension | Minimal smooth projective surfaces over an algebraically closed field |
|---|---|
| κ = −∞ | ℙ² and the bundles ℙ(E) over a smooth projective curve, except the one that is a blowup of ℙ² in a point. All are ruled, see [Y23](OBJECTS_10_SURFACES.md#y23). The first and those over ℙ¹ are rational, see [Y03](OBJECTS_10_SURFACES.md#y03) |
| κ = 0 | K is numerically trivial. The second Betti number separates K3 surfaces with 22 in [Y24](OBJECTS_10_SURFACES.md#y24), Enriques surfaces with 10 in [Y25](OBJECTS_10_SURFACES.md#y25), abelian surfaces with 6 in [Y26](OBJECTS_10_SURFACES.md#y26) and bielliptic surfaces with 2 |
| κ = 1 | K is nef and not numerically trivial, with K²=0. A multiple of K defines a map onto a curve whose general fiber has arithmetic genus one. It is elliptic as in [Y27](OBJECTS_10_SURFACES.md#y27) or quasi-elliptic |
| κ = 2 | K is nef with K²>0. General type in [Y28](OBJECTS_10_SURFACES.md#y28) |

A bielliptic surface over ℂ is a quotient (A × B)/G with elliptic curves A and B and a finite group G. It acts freely on the product, by translations on A, and B/G is ℙ¹. In characteristics two and three G can be a nonreduced finite group scheme, and B can be a cuspidal cubic. In every case the projection to B/G is elliptic. So each smooth projective surface over an algebraically closed field is birational to a member of one of the seven classes, unless κ=1 and the fibration is quasi-elliptic.

The classes overlap. Every rational surface is ruled. Rational surfaces, K3 surfaces and abelian surfaces can be elliptic. No surface with κ=2 is elliptic, since K has degree zero on the fibers. Compact complex surfaces that are not algebraic, such as Hopf surfaces and general complex two-tori, lie outside this notion. So do the arithmetic surfaces of [U17](OBJECTS_12_MODELS.md#u17) over ℤ, over the integers of a number field or over ℤ_p, which have dimension two and no base field. Some authors allow several components, or ask that X stays integral over an algebraic closure, as for varieties in [Y01](OBJECTS_10_VARIETIES.md#y01).

**Evidence.** Beauville, *Complex Algebraic Surfaces*, and Barth, Hulek, Peters and Van de Ven, *Compact Complex Surfaces*, for k=ℂ. Mumford, *Enriques' classification of surfaces in char p: I* (1969), and Bombieri and Mumford, *Enriques' classification of surfaces in char. p, II* (1977) and *III* (1976), for every algebraically closed field. Lipman, *Desingularization of two-dimensional schemes* (1978), for the regular model. Schröer, *On non-projective normal surfaces* (1999). Katsura and Ueno, *On elliptic surfaces in characteristic p* (1985), and Liedtke, [Arithmetic moduli and lifting of Enriques surfaces](https://arxiv.org/abs/1007.0787), for families. Donaldson, *Irrationality and the h-cobordism conjecture* (1987). Orlov, *Derived categories of coherent sheaves and equivalences between them* (2003).

**Check.** For smooth projective curves C and D one has H⁰(K^m) of C × D equal to the tensor product of the spaces for C and D, so κ(C × D)=κ(C)+κ(D). Genus 0, 1 and at least 2 give −∞, 0 and 1. So ℙ¹ × D has κ=−∞, two elliptic curves give 0, an elliptic curve and a curve of genus two give 1, and two curves of genus two give 2. A smooth surface of degree d in ℙ³ over an algebraically closed field has K=𝒪(d−4). It is rational for d ≤ 3, a K3 surface for d=4 and of general type for d ≥ 5. The value κ=1 does not occur there.
