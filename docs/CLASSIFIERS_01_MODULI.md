# Q01 · Algebraic families and stacks

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

CL records state a classification claim with its domain and equivalence relation. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

Use schemes T over ℂ and pullback along T′ → T. CL14, CL23 and the Range lines name their own base and tests. Stack values are groupoids with descent. A represented set-valued functor retains its behavior on all tests, including nonreduced ones. A coarse space need not represent the original family problem.

## CL16

**Principal $G$-bundles — $BG$** · Q01-006 · MSC2020 14D23 18F20

Algebraic classifying stack · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Classification claim |
|---|---|
| Structure | Let G be a smooth affine algebraic group of finite type. Use fppf G-torsors, as in [ST21](OBJECTS_15_ALGEBRAIC.md#st21) |
| Symmetry | The trivial torsor has automorphism group G |
| Dimension | The smooth atlas point → BG has relative dimension dim G, so the stack has dimension −dim G |
| Classification | Maps from T to BG form the groupoid of torsors and equivariant isomorphisms |
| Realization | The tautological torsor pulls back to each classified family |

**G** Trivial torsors over a cover glue along a cocycle by descent. **T** Representations of G give vector bundles on BG. **Cn** No analytic completion is prescribed. **Sch** Quasi-coherent sheaves encode algebraic representations.

**Loss.** The map to the coarse point loses stabilizers and nontrivial families.

**Check.** For G the multiplicative group a torsor is a line bundle with zero section removed. On ℙ¹ the bundles of degrees zero and one give distinct torsors despite the same coarse map.

## CL08

**Smooth proper genus-$g$ curves — $\mathcal M_g$** · Q01-008 · MSC2020 14H10 14D23

Unmarked curves, g ≥ 2 · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | Smooth proper geometrically connected genus-g curves over T |
| Symmetry | Isomorphisms over T retain finite automorphisms of fibers |
| Dimension | Fiber dimension one. Stack dimension 3g−3 follows from H¹ of the tangent bundle by Riemann–Roch, with H⁰ and H² zero |
| Classification | The Deligne–Mumford stack of smooth curves carries the universal family. [MD07](OBJECTS_17_CURVES.md#md07) has genus 0 and 1 and the stable curves |
| Realization | Relative Jacobians give principally polarized abelian families |

**G** Pullback preserves smoothness and genus. **T** First cohomology carries a symplectic pairing. **Cn** Harmonic representatives require an analytic realization. **Sch** The stack supports higher direct images of the universal family.

**Loss.** The coarse map forgets inertia even where coarse and stack dimensions coincide.

**Check.** At genus two the parameter dimension is three. The hyperelliptic involution remains visible on the stack despite having no infinitesimal direction.

## CL09

**Elliptic curves — $\mathcal M_{1,1}$** · Q01-009 · MSC2020 14H52 14H10 14D23

Pointed genus-one curves · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | An elliptic curve is a smooth proper genus-one family with geometrically connected fibers and a chosen section, see [Y05](OBJECTS_10_GROUPS.md#y05) |
| Symmetry | Arrows preserve the section. Inversion survives |
| Dimension | Fiber, stack and coarse j-line each have dimension one over ℂ for different reasons |
| Classification | The stack, which [MD08](OBJECTS_17_CURVES.md#md08) presents by Weierstrass equations, represents the groupoid of elliptic families with origin |
| Realization | The j-invariant is the map to the coarse affine line |

**G** A pointed family is the pullback of the universal elliptic curve on the stack. **T** The Tate module carries a Weil pairing. **Cn** Complex uniformization permits a lattice description. **Sch** First relative cohomology gives a rank-two local system after analytification.

**Loss.** A single j-value cannot recover twists over a parameter scheme.

**Check.** Over the punctured affine line with coordinate t, descend a constant elliptic curve along s²=t using inversion. Its first homology has monodromy −I around zero while the constant family has I. Their j-maps coincide.

## CL10

**Principally polarized abelian varieties — $\mathcal A_g$** · Q01-010 · MSC2020 14K10 14D23

Principally polarized abelian schemes of relative dimension g ≥ 1 · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | Classify an abelian scheme A and a principal polarization λ to its dual |
| Symmetry | Group isomorphisms must preserve λ. Inversion acts on every fiber |
| Dimension | Object dimension g. Stack dimension g(g+1)/2 seen in symmetric complex period matrices |
| Classification | The stack of principally polarized abelian varieties classifies families up to compatible isomorphism. [MD09](OBJECTS_17_CURVES.md#md09) reviews the same stack, [AM05](OBJECTS_18_SHIMURA.md#am05) its coarse variety and the varieties with level, [Y04](OBJECTS_10_GROUPS.md#y04) abelian varieties over a field |
| Realization | Full symplectic level N ≥ 3 with chosen pairing gives a fine cover in this setting |

**G** Base change transports λ with A. **T** The polarization induces a perfect alternating pairing on torsion with roots-of-unity values. **Cn** No operator algebra is needed for representability. **Sch** Relative first homology with pairing varies in families.

**Loss.** Forgetting the polarization discards the chosen self-duality.

**Check.** For g=1 the canonical principal polarization recovers CL09. For g=3 the parameter dimension is six while each fiber has dimension three.

## CL11

**Line bundles — Picard schemes/stacks** · Q01-011 · MSC2020 14K30 14D23

Picard stack in degree d on a fixed smooth connected projective curve C of genus g · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

**Range.** The Picard stack of every flat and proper X → S of finite presentation is defined in [MD15](OBJECTS_17_FUNCTORS.md#md15). This includes families of curves, singular curves and varieties of higher dimension over any base. Its objects over T are line bundles on X ×_S T and its arrows are all isomorphisms. For families of curves the total degree is locally constant on T. For a single variety of higher dimension over an algebraically closed field the class in the Néron–Severi group replaces it. The inertia group consists of the units of the functions on X ×_S T. These are the units of T, as in the table, if 𝒪_S is the pushforward of 𝒪_X after every base change. Only then is the stack a gerbe with group 𝔾_m over the Picard space. For two disjoint copies of ℙ¹ over a point the inertia is 𝔾_m × 𝔾_m and each component has dimension −2. The table takes one smooth connected projective curve over ℂ, where the degree is one integer and the dimension g−1.

| Principle | Classification claim |
|---|---|
| Structure | Take line bundles on C × T of fiber degree d |
| Symmetry | Arrows are bundle isomorphisms. Scalar units on T act as automorphisms |
| Dimension | Fiber rank one. Stack dimension g−1 from g deformation directions and one scalar direction |
| Classification | The Picard stack retains the entire family groupoid |
| Realization | It maps to the degree-d Picard scheme of CL17 as a multiplicative-group gerbe |

**G** Pull back on the T factor. **T** Tensor product adds degrees across components. **Cn** No Hilbert structure is required. **Sch** The tautological line bundle lives over C times the stack.

**Loss.** The natural map to the Picard scheme kills scalar inertia.

**Check.** Over ℙ¹ a fixed degree has one geometric class. Its Picard stack is equivalent to the classifying stack of the multiplicative group, of dimension −1.

## CL17

**Line bundles — Picard schemes/stacks** · Q01-011 · MSC2020 14K30 14C22

Relative Picard scheme with a chosen normalization · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

**Range.** The Picard scheme or algebraic space of a flat proper family X → S over any base is defined in [MD04](OBJECTS_17_FUNCTORS.md#md04), with the conditions under which it exists. Let f: X → S have a section c, and let 𝒪_S = f_∗𝒪_X hold after every base change. Then line bundles on X ×_S T with a trivialization along c have only the identity as automorphism, and their isomorphism classes form the relative Picard functor, for families of curves and for varieties of higher dimension alike. So the Picard scheme or space carries a normalized universal line bundle. Without a section a point of the Picard scheme can come from no line bundle. For a conic without a rational point this happens for the point of degree one. For a disconnected X a trivialization along one section leaves automorphisms, so the condition on 𝒪_S is needed. The dimension is that of H¹(X,𝒪_X) for curves and in characteristic zero. The table takes one smooth connected projective curve over ℂ, where the degree indexes the components.

| Principle | Classification claim |
|---|---|
| Structure | Use C as in CL11 with a chosen point c. Rigidify each line bundle along c × T |
| Symmetry | Rigidification removes the scalar automorphisms |
| Dimension | Picard scheme dimension g. Components are indexed by degree |
| Classification | Represent the sheaf of relative line classes modulo pullbacks from T. With c this is equivalent to classifying normalized families up to rigidified isomorphism |
| Realization | A normalized Poincaré line bundle supplies a universal family for this functor |

**G** Normalize L by tensoring with the inverse pullback of its restriction at c. **T** The degree-zero component is the Jacobian under tensor product. **Cn** No operator model assumed. **Sch** Normalizing commutes with pullback of parameters.

**Loss.** Forgetting the unnormalized family loses twists pulled back from T.

**Check.** Over T=ℙ¹ twist a constant family by the pullback of 𝒪(1). Restriction to c detects the change in CL11 while the maps to the Picard scheme coincide.

## CL14

**Closed subschemes of fixed projective family — Hilbert schemes, chosen Hilbert polynomial** · Q01-014 · MSC2020 14C05 14D22

Embedded flat families with fixed Hilbert polynomial · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Classification claim |
|---|---|
| Structure | Fix projective X → S over any locally Noetherian scheme S, such as Spec ℤ or a curve over 𝔽_p, a relatively very ample line bundle and a polynomial P. Use locally Noetherian S-schemes T |
| Symmetry | A closed immersion has no nonidentity automorphism over its ambient scheme |
| Dimension | Fiber dimension for nonempty fibers is deg P. Dimension of the parameter scheme varies with the deformation problem |
| Classification | The relative Hilbert scheme represents closed subschemes of X ×_S T flat over T with polynomial P on geometric fibers. [MD02](OBJECTS_17_FUNCTORS.md#md02) adds quasi-projective X and algebraic spaces |
| Realization | Pull back the universal closed subscheme |

**G** Tests include dual numbers to detect first-order embedded deformations. **T** Twisting by the chosen ample bundle defines the polynomial. **Cn** No spectral interpretation assumed. **Sch** At a point with residue field κ over s ∈ S the tangent space relative to S is Hom of the ideal to the structure sheaf of the subscheme, taken on the fiber of X over κ.

**Loss.** Forgetting the embedding identifies abstractly isomorphic subschemes.

**Check.** The Hilbert scheme of one point in ℙ² is ℙ². Every geometric fiber is an abstract point of dimension zero, with two independent directions of embedded motion.

**References.** The Stacks Project, [Picard scheme of a curve](https://stacks.math.columbia.edu/tag/0B9R), [Hilbert functor](https://stacks.math.columbia.edu/tag/0CZX), [dimension of a quotient stack](https://stacks.math.columbia.edu/tag/0AFR), for BG, and [moduli of elliptic curves](https://stacks.math.columbia.edu/tag/072K), Deligne and Mumford, *The irreducibility of the space of curves of given genus*, and Faltings and Chai, *Degeneration of Abelian Varieties*, chapter I.

## CL23

**Principal $G$-bundles — $BG$** · Q01-006 · MSC2020 14D23 55R35 18F20

Classifier of a moduli problem with its universal family · [T45](FAMILIES_31_45.md#t45) · [T32](FAMILIES_31_45.md#t32) · [T06](FAMILIES_01_15.md#t06)

| Principle | Classifier review |
|---|---|
| Structure | Fix a category of test objects, such as schemes over S, or CW complexes with homotopy classes of maps. A moduli problem M gives each test T a set, a groupoid, a category or a space M(T) of families with pullback along T′ → T. A classifier of M is an object B with a family u over it such that f ↦ f^∗u is an equivalence from the maps T → B to M(T) for every T. B is itself a test or lies in a larger category, such as stacks over S or all CW complexes. The kind of equivalence is part of the statement |
| Symmetry | The automorphisms of the family f^∗u are the automorphisms of the map f: arrows from f to f in the groupoid of maps, or loops at f in the mapping space. A classifier of isomorphism classes alone does not record them |
| Dimension | The dimension is that of B in its own category. The stack B𝔾_m has dimension −1. The CW complex ℂP^∞, which classifies complex line bundles up to isomorphism, is infinite-dimensional |
| Classification | The pair (B,u) is unique up to an equivalence that carries one universal family to the other. Natural transformations M → N correspond to the elements of N(B) by the Yoneda lemma. So characteristic classes of G-bundles of degree n with coefficients in A are the elements of Hⁿ(BG,A) |
| Realization | Each family over T is the pullback f^∗u along its classifying map f |

**G** The identity of B corresponds to u. A family over T is the same as a T-point of B. **T** For an affine group scheme G of finite type over a field maps T → BG are the exact tensor functors from finite-dimensional representations of G to vector bundles on T. **Cn** The space Fred of Fredholm operators on a separable infinite-dimensional Hilbert space classifies K-theory: [T,Fred] = K⁰(T) for compact T (Atiyah, Jänich). **Sch** For a sheaf A of abelian groups the set Hⁿ(T,A) consists of the components of the space of maps from T to the object K(A,n) of [ST13](OBJECTS_15_GERBES.md#st13).

| Values of M | Two families over T count as the same if | Examples |
|---|---|---|
| Sets | they are equal or uniquely isomorphic | closed subschemes in [MD02](OBJECTS_17_FUNCTORS.md#md02), normalized line bundles in [CL17](CLASSIFIERS_01_MODULI.md#cl17), subobjects with the classifier Ω of [ST20](OBJECTS_15_TOPOI.md#st20) |
| Groupoids | an isomorphism between them is given | [CL16](CLASSIFIERS_01_MODULI.md#cl16), [CL08](CLASSIFIERS_01_MODULI.md#cl08), [CL10](CLASSIFIERS_01_MODULI.md#cl10) |
| Categories | an isomorphism between them is given, and the other maps are kept too | commutative rings in a topos T, with geometric morphisms as maps and the topos of functors from finitely presented commutative rings to sets as B |
| Sets of isomorphism classes, with homotopy classes of maps | some isomorphism between them exists | [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06), [CL07](CLASSIFIERS_01_TOPOLOGY.md#cl07) |
| Spaces | a path between them is given, and paths between paths are kept | [PR11](CLASSIFIERS_05_DESCENT.md#pr11), [ST13](OBJECTS_15_GERBES.md#st13) |

**What the statement contains.** On a site every M with values in groupoids that satisfies descent is a stack and classifies itself by the Yoneda lemma, with the identity as universal family, see [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40). A classification theorem says more: that B belongs to a smaller class, for example that it is a scheme, an algebraic stack, a CW complex or the quotient of a manifold by a group. [MD01](OBJECTS_17_FUNCTORS.md#md01) and [MD23](OBJECTS_17_FUNCTORS.md#md23) use the words moduli problem for stacks only.

**Existence.** For a topology in which representable functors are sheaves, a set-valued M with a classifier among the tests is a sheaf. The functor of isomorphism classes of line bundles is none, since every line bundle is locally trivial. Three repairs are in use. One keeps the isomorphisms, as in [CL16](CLASSIFIERS_01_MODULI.md#cl16). One adds a structure that only the identity preserves, as in [CL17](CLASSIFIERS_01_MODULI.md#cl17). One passes to homotopy classes: a contravariant functor from pointed connected CW complexes to pointed sets is represented by such a complex if it is homotopy invariant, takes wedges to products and has the Mayer–Vietoris property (Brown). Without base points or without connectedness this fails (Freyd and Heller).

**Families along X.** The problem T ↦ M(X × T) is classified by the mapping object Map(X,B) where it exists, with the pullback of u along evaluation X × Map(X,B) → B as universal family. So Bun_G(X) in [MD12](OBJECTS_17_CURVES.md#md12) is Map(X,BG). For a principal G-bundle P over a finite CW complex X the component of its classifying map in Map(X,BG) is a classifying space of the gauge group of P (Atiyah and Bott).

**Weaker notions.** A coarse space of [MD23](OBJECTS_17_FUNCTORS.md#md23) receives a map from M and in general has no universal family. An atlas U → B of an algebraic stack carries a family that induces every family locally on T, by maps T → U that need not be unique.

**Evidence.** Definition and theorems. Grothendieck, *Technique de descente et théorèmes d’existence en géométrie algébrique II* (1960), for representable functors, Milnor, *Construction of Universal Bundles II* (1956), Brown, *Cohomology theories* (1962), Atiyah, *K-Theory* (1967), appendix, Atiyah and Bott, *The Yang–Mills equations over Riemann surfaces* (1983), section 2, Freyd and Heller, *Splitting homotopy idempotents II* (1993), Laumon and Moret-Bailly, *Champs algébriques* (2000), for stacks, and Mac Lane and Moerdijk, *Sheaves in Geometry and Logic* (1992), chapter VIII, for classifying toposes.

**Loss.** B without u does not fix the classification. On ℂP^∞ both 𝒪(1) and 𝒪(−1) are universal, and the two classifications differ by L ↦ L^∨. Homotopy classes of maps forget the automorphisms of families.

**Check.** Double covers of a circle form two isomorphism classes, the trivial and the connected one, each with an automorphism group of order two. No space Y represents the set of isomorphism classes by continuous maps: over a point there is one class, so Y would be a point and there would be one class over the circle. The stack BS₂ classifies the groupoid of double covers. Up to homotopy ℝP^∞ classifies them: there are two free homotopy classes of maps from the circle to ℝP^∞, and each component of the mapping space has fundamental group ℤ/2.
