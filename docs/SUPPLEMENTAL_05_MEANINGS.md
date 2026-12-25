# X05 · Readings of duality and fibration

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Claude, 2026-12-24. Human review pending. Lean unassessed.

Each section lists the definitions that share one word, says what implies what, and separates them by examples. Rings are commutative with unit, k is a field, and spaces are topological spaces.

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX41

**duality** · X05-009 · MSC2020 18M10 18A22 43A40 55M05

Six readings of the word duality · [T45](FAMILIES_31_45.md#t45) · [T04](FAMILIES_01_15.md#t04) · [T23](FAMILIES_16_30.md#t23)

| Principle | Supplemental review |
|---|---|
| Structure | The word names six kinds of data, defined below: (a) dual objects, (b) reflexive objects, (c) antiequivalences of categories, (d) perfect pairings, (e) exchanged halves of combinatorial data, (f) dualities of physical theories |
| Symmetry | In (b) to (e) the double dual is the object again, by an isomorphism that belongs to the data, and in (a) this holds in symmetric monoidal categories. In (f) the square can act as a nontrivial symmetry, such as (−1)ⁿ⁺ʷ on the vertex operators of [PH31](CLASSIFIERS_08_CORRESPONDENCES.md#ph31) at the self-dual radius |
| Dimension | Dual vector spaces have equal finite dimension. Pontryagin duals need not: ℤ has dimension 0 and the circle 1. Poincaré duality pairs degrees k and n−k |
| Classification | Record the category, the dualizing object or target, the variance and the double dual map. Readings (a) to (d) reverse arrows, (e) reverses isogenies and inclusions of faces, and (f) identifies two descriptions without reversing arrows |
| Realization | One object can have different duals. For ℤ/2 there is none in abelian groups with ⊗, the dual in D(ℤ) is ℤ/2[−1], and the Pontryagin dual is ℤ/2 |

**G** In (c) the dual can be a functor of maps. The Cartier dual of a finite locally free commutative group scheme X over S has the T-points Hom(X_T,𝔾_m), homomorphisms of group schemes over T. **T** A monoidal category is rigid if every object has duals in the sense of (a). Tannakian categories are rigid. **Cn** The inner product identifies a Hilbert space antilinearly with its continuous dual. For compact Hausdorff X the dual of C(X) consists of the complex regular Borel measures, and C(X) is reflexive only if X is finite. **Sch** Verdier duality is reading (c) for constructible complexes, and exceptional pullback from a point supplies the dualizing complex, see [PH26](CLASSIFIERS_08_DUALITIES.md#ph26).

(a) **Dual object.** In a monoidal category with unit 1 a left dual of X is an object X^∨ with maps ev: X^∨ ⊗ X → 1 and coev: 1 → X ⊗ X^∨ for which the composites X → X ⊗ X^∨ ⊗ X → X and X^∨ → X^∨ ⊗ X ⊗ X^∨ → X^∨ are identities. The triple is unique up to a unique isomorphism. Over a commutative ring R the modules with a dual are the finitely generated projective ones, and in D(R) they are the perfect complexes. See [SX07](SUPPLEMENTAL_05_RELATIONS.md#sx07) for vector spaces.

(b) **Reflexive object.** Fix an object ω in a closed symmetric monoidal category, often ω = 1, and put X∗ = Hom(X,ω). X is reflexive if the map X → X∗∗ is an isomorphism.

(c) **Antiequivalence.** An equivalence of the opposite of a category 𝒞 with a category 𝒟, as in [SX05](SUPPLEMENTAL_05_RELATIONS.md#sx05), [PH22](CLASSIFIERS_08_DUALITIES.md#ph22) and [PH23](CLASSIFIERS_08_DUALITIES.md#ph23). If 𝒟 = 𝒞, a duality on 𝒞 is such a functor D together with a natural isomorphism X ≅ D(D(X)), which an equivalence of the opposite of 𝒞 with 𝒞 need not have.

(d) **Perfect pairing.** A bilinear map V × W → L for which V → Hom(W,L) and W → Hom(V,L) are isomorphisms, as cup product with integration in [PH24](CLASSIFIERS_08_DUALITIES.md#ph24). For L = ω this says that V is reflexive and W ≅ V∗.

(e) **Dual data.** An involution that exchanges two halves of a combinatorial object: roots and coroots with their lattices in [PH34](CLASSIFIERS_08_CORRESPONDENCES.md#ph34), or the faces of a convex polytope with the opposite order.

(f) **Duality of theories.** An identification of two descriptions of a physical theory that matches states, operators and correlation functions and changes the parameters. For the free boson of [PH31](CLASSIFIERS_08_CORRESPONDENCES.md#ph31) it is a theorem. The one in [LI10](CLASSIFIERS_07_DUALITIES.md#li10) is a prediction.

**Relations.** (a) in a closed symmetric monoidal category gives (b) with ω = 1, gives (d) by ev, and X ↦ X^∨ gives (c) on the full subcategory of objects with a dual. (b) does not give (a): over R = k[ε]/(ε²) the module k is reflexive and not projective. (c) does not give (a): Hom(−,ℚ/ℤ) is an antiequivalence of finite abelian groups with themselves, and ℤ/2 has no dual in abelian groups with ⊗. No general implication joins (f) to the others.

**Evidence.** Definition. For (a) Dold and Puppe, *Duality, trace, and transfer* (1980), and Mac Lane, *Categories for the Working Mathematician* (second edition, 1998), chapter IV, for equivalences in (c). Atiyah, [Duality in mathematics and physics](https://fme.upc.edu/ca/arxius/butlleti-digital/riemann/071218_conferencia_atiyah-d_article.pdf) (lecture, 2007), surveys the uses and calls duality a principle and no theorem. For (f) see the sources of PH31 and LI10.

**Loss.** The bare word hides the variance, the dualizing object and the double dual map. Self-dual needs an isomorphism X ≅ DX, and its symmetry matters: a vector space of dimension 2m is identified with its dual by symmetric forms and by alternating ones, and these have different automorphism groups.

**Check.** Compute the duals of ℤ/2. In abelian groups Hom(ℤ/2,ℤ) = 0, and an object with a dual whose dual is 0 is 0, so ℤ/2 has none. In D(ℤ) the complex ℤ → ℤ, multiplication by 2 in degrees −1 and 0, resolves ℤ/2. Its dual ℤ → ℤ lies in degrees 0 and 1, so the dual is ℤ/2[−1]. The group Hom(ℤ/2,ℚ/ℤ) is ℤ/2. The last two agree up to the shift: Hom(ℤ/2,ℚ) and Ext¹(ℤ/2,ℚ) vanish, so the sequence 0 → ℤ → ℚ → ℚ/ℤ → 0 gives Hom(ℤ/2,ℚ/ℤ) = Ext¹(ℤ/2,ℤ).

## SX42

**fibration** · X05-024 · MSC2020 55R05 14D06 18D30 18N40

Five readings of the word fibration · [T06](FAMILIES_01_15.md#t06) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Supplemental review |
|---|---|
| Structure | The word names five kinds of maps, defined below: (a) maps with homotopy lifting, (b) fibrations of a model category, (c) algebraic or holomorphic fibrations, (d) fibered categories, (e) fiber bundles |
| Symmetry | Paths in the base give homotopy equivalences between fibers in (a) for Hurewicz fibrations. Arrows of the base give pullback functors between fibers in (d). In (c) monodromy exists over the smooth locus only |
| Dimension | In (c) dim X = dim B + dim F for a general fiber F. Special fibers can be larger unless the map is flat. For manifolds in (e) all fibers have the dimension of F |
| Classification | Sameness is fiber homotopy equivalence over B in (a), a chain of weak equivalences over B in (b), isomorphism over B in (c) and (e), and equivalence over B in (d) |
| Realization | Paths with their two endpoints give (a), elliptic surfaces (c), modules over varying rings (d), and tangent bundles (e) |

**G** In (d) a moduli problem is a category fibered in groupoids over its tests. Descent makes it a stack, see [PR10](CLASSIFIERS_05_DESCENT.md#pr10). **T** The cohomology of the fibers is a representation of the fundamental group of the base in (a), and of the smooth locus in (c). **Cn** For a map p: E → B of locally compact Hausdorff spaces C₀(E) is an algebra over C₀(B) with fibers C₀(E_b). It is a continuous field of C*-algebras exactly if p is open. **Sch** Higher direct images of a constant sheaf are locally constant for (e) over a locally contractible base. In (c) they are so over the smooth locus and can jump at singular fibers.

(a) **Homotopy lifting.** A continuous map p: E → B is a Hurewicz fibration if for every space T each homotopy T × [0,1] → B, with a lift given on T × {0}, lifts to E with this start. It is a Serre fibration if this holds for all cubes T, equivalently for all CW complexes T. See [DY10](OBJECTS_21_MAPPINGS.md#dy10) and [DY18](OBJECTS_21_MAPPINGS.md#dy18). Over a path-connected base any two fibers are homotopy equivalent for Hurewicz fibrations and weakly homotopy equivalent for Serre fibrations.

(b) **Model categories.** The fibrations are the maps with the right lifting property for all cofibrations that are weak equivalences. For spaces they are the Serre fibrations in the structure of Quillen and the Hurewicz fibrations in that of Strøm, and for simplicial sets the Kan fibrations.

(c) **Algebraic and holomorphic fibrations.** A proper surjective morphism f: X → B of normal varieties, or holomorphic map of normal irreducible complex spaces, with f_∗𝒪_X = 𝒪_B and dim B < dim X. All fibers are connected, and singular and multiple ones are allowed. An adjective describes the general fiber: genus one for elliptic fibrations, see [Y27](OBJECTS_10_SURFACES.md#y27), and a torsor under an abelian variety for the Hitchin fibration on moduli of semistable Higgs bundles, see [LC11](CLASSIFIERS_06_GEOMETRY.md#lc11).

(d) **Fibered categories.** Let p: E → B be a functor. An arrow φ: e′ → e over u: b′ → b is cartesian if every arrow g: e″ → e with p(g) = u∘w is φ∘h for exactly one h over w. The functor p is a Grothendieck fibration if each arrow u: b′ → p(e) has a cartesian arrow over it that ends at e. Choices of pullbacks identify fibrations over B with contravariant pseudofunctors from B to categories. The ∞-categorical version is called a cartesian fibration.

(e) **Fiber bundles.** Locally trivial maps, see [L17](OBJECTS_04_BUNDLES.md#l17).

**Relations.** Every fiber bundle is a Serre fibration, and over a paracompact Hausdorff base it is a Hurewicz fibration. Every Hurewicz fibration is a Serre fibration. No converse holds. The projection (x,y) ↦ x of the triangle 0 ≤ y ≤ x ≤ 1 is a Hurewicz fibration and no bundle. Let T = {0} ∪ {1, 1/2, 1/3, …}, and let E be T × [0,1] with {0} × (0,1] declared open as well. The identity E → T × [0,1] is a Serre fibration, since cubes meet only one point of T, and no Hurewicz fibration. A map as in (c) between complex manifolds is a fiber bundle over the open set of B over which it is submersive, by the theorem of Ehresmann. For groupoids (d) says that isomorphisms lift with given target, and this holds exactly if the nerve is a Kan fibration.

**Evidence.** Definition. For (a) Serre, *Homologie singulière des espaces fibrés* (1951), and Hurewicz, *On the concept of fiber space* (1955). For (b) Quillen, *Homotopical Algebra* (1967), and Hovey, *Model Categories* (1999). For (c) Barth, Hulek, Peters and Van de Ven, *Compact Complex Surfaces* (2004), chapters III and V. For (d) Grothendieck, *Revêtements étales et groupe fondamental* (SGA 1, 1971), exposé VI, and Vistoli, [Notes on Grothendieck topologies, fibered categories and descent theory](https://arxiv.org/abs/math/0412512) (2005), chapter 3.

**Loss.** The word hides which maps lift and over which part of the base the fibers agree. In (c) the general fiber forgets the singular fibers and the monodromy around them. In (d) a list of the fiber categories forgets the pullback functors.

**Check.** Blow up the nine base points of a general pencil of plane cubics. The result X → ℙ¹ is an elliptic fibration with twelve nodal fibers. A smooth fiber has Euler number 0 and a nodal one 1, so X has 12, and the count 3+9 for the blow-up agrees. If f were a Serre fibration, all fibers would have equal homology, which the numbers 0 and 1 exclude. For the ordered set 0 < 1 as a category the inclusion of {0} is a Grothendieck fibration. Its realization, a point in an interval, is no Serre fibration. The inclusion of {1} is no Grothendieck fibration, since no arrow over 0 → 1 ends at 1.
