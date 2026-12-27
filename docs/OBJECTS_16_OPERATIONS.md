# Six operations, kernels and Gestalten

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DC-IDs distinguish models of O16 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Fix a universe and the presentability cutoff used in Scholze’s lectures. In DC14 the exceptional operations have a specified domain. For DC13 and DC11 use the lecture IX setting with a small category C with finite limits and a compatible six-functor formalism on correspondences, with the maps in the formulas allowed. Symbols with a subscript ! denote exceptional pushforward. Symbols with a superscript ! denote exceptional pullback.

## DC14

**six-functor formalisms** · O16-014 · MSC2020 14F08 18D15 18A40

Six-functor formalism · [T45](FAMILIES_31_45.md#t45) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Assign a closed symmetric monoidal coefficient category D(X) to each base. For f from X to Y use $f^* \dashv f_*$ and $f_! \dashv f^!$. The remaining adjunction is $(-\otimes M)\dashv\underline{\mathrm{Hom}}(M,-)$. |
| Symmetry | An equivalence must respect the operations and their coherence, including base change and projection formulas. |
| Dimension | A cohomological shift determined by a dualizing object requires a normalization and hypotheses. Six counts operations only. |
| Classification | Record the bases, coefficient categories, allowed maps and compatibility data. Equal lists of functor names do not identify theories. |
| Realization | For a span X ← S → Y with maps a,b use pullback by a followed by exceptional pushforward by b. A correspondence from X to Y is such a span, and two spans count as the same when an isomorphism of the middle objects commutes with the maps to X and Y. |

**G** After base change by g into Y the Cartesian square with induced maps f′,g′ gives $g^* f_! \simeq f'_! (g')^*$ in the applicable formalism. **T** For M on X and N on Y the projection formula identifies $f_!(M \otimes f^*N)$ with $f_!M \otimes N$. **Cn** Compact support in a sheaf theory supplies no choice of operator norm. **Sch** Composition of spans uses fiber products. The comparison of their operations uses coherent base change. With coefficients on the apexes, tensored in before the pushforward, it also uses the projection formula.

**Check.** For sheaves of vector spaces on the discrete natural numbers mapped to a point, ordinary pushforward takes a product and compactly supported pushforward takes a direct sum. The constant sequence of ones belongs only to the product. The two operations agree for a finite discrete fiber.

## DC13

**categories of kernels** · O16-013 · MSC2020 18N65 18M05 14F08

The category of kernels of D · [T45](FAMILIES_31_45.md#t45) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Objects are bases. The category of arrows X → Y is D(X × Y). Maps of kernels give the next level of morphisms. |
| Symmetry | An invertible kernel has a two-sided convolution inverse. An arbitrary kernel may lack one. |
| Dimension | Categorical level two records morphisms between morphisms. It assigns no geometric dimension to X. |
| Classification | Keep source, target, coefficients and the composition rule. Identification with all functors between coefficient categories requires additional theorems. |
| Realization | For K on X × Y and L on Y × Z the composite is $(p_{13})_! (p_{12}^*K \otimes p_{23}^*L)$ on the triple product. |

**G** Its action on M in D(X) is $(p_2)_!(p_1^*M \otimes K)$. **T** The diagonal pushforward $\Delta_!$ of the unit is the identity kernel. **Cn** Passing from abstract integral transforms to bounded Hilbert operators requires analytic hypotheses. **Sch** The middle base Y indexes the coefficients contracted by exceptional pushforward. Associativity uses coherent comparison maps.

**Check.** A graph kernel for f from X to Y acts by $f_!$ in this convention. The diagonal acts as the identity. Base change and the projection formula also show that composing with it on either side preserves the kernel.

## DC18

**categories of kernels** · O16-013 · MSC2020 18M05 18D20

Finite-set kernel calculation · [T01](FAMILIES_01_15.md#t01) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Use families of perfect complexes over a field k indexed by finite sets. Take all displayed entries in degree zero. |
| Symmetry | Bijections act by permutation kernels. Transposing the support alone need not give an inverse. |
| Dimension | The test measures dimensions of vector spaces in the matrix entries. For these degree-zero examples, direct sums add dimensions and tensor products multiply them. |
| Classification | Compare kernels entrywise up to isomorphism. Dimension matrices cease to classify general complexes. |
| Realization | Write rows for inputs and columns for outputs. The matrix for K followed by L is K times L. |

**G** On input at a single x the output is row x. **T** The tensor unit k on the diagonal and zero elsewhere gives the identity matrix. **Cn** Replacing dimensions by scalar amplitudes would discard the underlying coefficient objects. **Sch** At (x,z) take the direct sum over y of K(x,y) ⊗ L(y,z).

**Check.** Take the two rows of K to be (1,2,0) and (0,1,1). Let L have rows (1,0), (0,1) and (2,1). The composite has rows (1,2) and (2,2). Its lower right entry gets one contribution from each of the last two middle points.

## DC11

**Gestalten** · O16-011 · MSC2020 18N65 18M05

Gestalt of a Stefanich ring · [T45](FAMILIES_31_45.md#t45) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Use Gest = StRingᵒᵖ. A Stefanich ring has symmetric monoidal presentable categories A_n of level (∞,n) for n ≥ 1 with coherent identifications of A_n with endomorphisms of the tensor unit at level n+1. Follow Definitions 1.18 and 1.26 with their size convention. |
| Symmetry | Automorphisms preserve the whole compatible sequence. |
| Dimension | The index n is a categorical level. The tower is not an infinite-dimensional manifold. |
| Classification | An equivalence must respect the monoidal levels and their unit-endomorphism comparisons. The first category alone is insufficient data in this definition. |
| Realization | Lecture IX constructs A_{D,X} from D on the slice over X. Its first levels are D(X) and the presentable version of the category of kernels on that slice. Write [X]_D for its Gestalt. |

**G** A map Gest(B) → Gest(A) corresponds to A → B in StRing. The test is itself categorical. **T** The monoidal structure enters at every level. This construction does not assume a neutral fiber functor. **Cn** The unit-endomorphism construction supplies no canonical C*-completion. **Sch** By lecture IX the assignment X ↦ [X]_D preserves finite limits over the base Gestalt. The first level recovers monoidal coefficients and pullback. The stronger recovery of all exceptional operations needs separate justification.

**Check.** In the kernel category on the slice over X the unit is the terminal base X over itself. Its endomorphism category is $D(X \times_X X) \simeq D(X)$. This directly checks the first compatibility.

## DC19

**Gestalten** · O16-011 · MSC2020 14F42 18N65 14C15

The motivic Gestalt [Spec ℤ]_SH · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Use Morel–Voevodsky stable motivic homotopy theory SH ([MA27](OBJECTS_22_MOTIVES.md#ma27)) on separated finite-type schemes over Spec ℤ as in lecture IX. Apply DC11 at the terminal base. |
| Symmetry | The construction retains compatible pullbacks and tensor structures. No particular real scaling action is specified here. |
| Dimension | Spec ℤ has Krull dimension one. The 2-affineness statement in Proposition 9.9 is a categorical property. |
| Classification | Proposition 9.9 identifies this Gestalt with the one generated from the SH kernel category. Theorem 9.10 supplies a moduli interpretation with additional conditions on ring objects. |
| Realization | Keep the coefficient label SH on the geometric output. See [U08](OBJECTS_12_POINTS.md#u08) for the ordinary arithmetic scheme. |

**G** Theorem 9.10 tests ring objects over a test Gestalt, including affineness, smoothness, contractibility and complementary zero and unit loci as specified there. **T** Monoidal coefficients belong to the construction. Extracting a motivic Galois group needs additional data. **Cn** An identification with the adèle class space or with a particular operator algebra has not been established by this comparison. **Sch** The base value SH(Spec ℤ) occurs as the first categorical level. It is distinct in type from the whole Gestalt.

**Check.** The terminal base has self-product over itself equal to itself. DC11 therefore returns SH(Spec ℤ) as the endomorphism category of the kernel unit. This calculation says nothing about a self-product over a conjectural field with one element.

**Research boundary.** The project’s motivic dynamical Gestalt (X10-031) would require specified dynamics and comparison maps. Neither the word Gestalt nor the endomorphism calculation produces the prime return maps of [A08–A10](ARITHMETIC.md) or the marked untilt of [Z20](OBJECTS_13_CURVES.md#z20). Keep [A12](ARITHMETIC.md) outside theorem paths.

**References.** Scholze, [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), Definitions 1.18 and 1.26, and lecture IX with Proposition 9.9, the discussion following Remark 9.6 and Theorem 9.10. These numbers were compared with search excerpts in December 2026. The statement on finite limits in [DC11](OBJECTS_16_OPERATIONS.md#dc11) is cited without a number. Notes of a seminar talk on lecture IX state it as Theorem 3.4: [Six functors and Gestalten](https://ou-liu-red-sugar.github.io/papers/notes/six-functors-and-gestalten.pdf) (2026). For an example with restrictions on exceptional maps see [Berkovich Motives](https://people.mpim-bonn.mpg.de/scholze/BerkovichMotives.pdf), §9.

## DC21

**six-functor formalisms** · O16-014 · MSC2020 18F20 14F08 18N60 18A40

Descent of coefficient categories with their six operations · [T45](FAMILIES_31_45.md#t45) · [T33](FAMILIES_31_45.md#t33) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | D is a six-functor formalism as in [DC14](OBJECTS_16_OPERATIONS.md#dc14) with presentable stable ∞-categories D(X). For f: Y → X let Yₙ be the product of n+1 copies of Y over X, with maps fₙ: Yₙ → X. D satisfies ∗-descent along f if M ↦ (fₙ^∗M) is an equivalence from D(X) to lim D(Yₙ). If f_! exists, D satisfies !-descent along f if the same holds for M ↦ (fₙ^!M). Descent is universal if it holds after every base change |
| Symmetry | A descent datum is M on Y with an equivalence p₁^∗M ≅ p₂^∗M on Y₁, a homotopy for its cocycle condition on Y₂, and so on. Automorphisms of a datum are automorphisms of M with compatible homotopies |
| Dimension | No number is attached. For étale sheaves with coefficients ℤ/ℓⁿ, ℓ invertible, and f smooth of relative dimension d one has f^! = f^∗(d)[2d], and the two kinds of descent agree |
| Classification | Under ∗-descent a map in D(X) is an equivalence if its pullback to Y is one. This conservativity is weaker than descent, see the Check. Isomorphism classes and homotopy classes of maps do not glue |
| Realization | Open covers of locally compact Hausdorff spaces have both kinds of universal descent for sheaves of complexes, and so do smooth surjections between separated schemes of finite type over a field for étale sheaves with coefficients ℤ/ℓⁿ, ℓ invertible |

**G** For a topology whose covers have ∗-descent X ↦ D(X) is a sheaf of ∞-categories. Sheaves of sets, groupoids and spaces satisfy the same condition with values of lower level, see [ST15](OBJECTS_15_TOPOI.md#st15), [ST23](OBJECTS_15_TOPOI.md#st23) and [ST17](OBJECTS_15_TOPOI.md#st17). **T** The limit is taken with tensor products under ∗-pullback, so D(BG) for a finite group G and D(Spec k) = D(k) is D(k[G]) with the tensor product over k. **Cn** Hilbert spaces with descent data need unitary gluing maps. The conditions here are algebraic and fix no norm. **Sch** Kernels glue as well: D(X × Z) is the limit of the D(Yₙ × Z) if descent along f is universal.

**Which operations glue.** Let g: Z → X be a map and let W be the fiber product of Y and Z over X, with projections h: W → Z and q: W → Y. The formulas f^∗(M ⊗ N) = f^∗M ⊗ f^∗N, h^∗g^∗ = q^∗f^∗ and f^∗g_! = q_!h^∗ show that under universal ∗-descent the tensor product, g^∗ and g_! on X are determined by the same operations on the Yₙ. The adjoint formulas f^!Hom(M,N) = Hom(f^∗M,f^!N), h^!g^! = q^!f^! and f^!g_∗ = q_∗h^! show the same for internal Hom, g^! and g_∗ under universal !-descent. With both kinds all six operations glue.

With ∗-descent alone internal Hom need not be local. For a field extension K of k of infinite degree quasi-coherent complexes satisfy ∗-descent along Spec K → Spec k. Pullback sends Hom(⊕ₙk,k) = ∏ₙk to K ⊗ ∏ₙk, and this is a proper subspace of ∏ₙK = Hom(⊕ₙK,K), because the entries of each of its elements span a finite-dimensional k-space.

**Criteria.** Call f *suave* if f^!M = f^∗M ⊗ f^!1 for all M, for f and its base changes, and if f^!1 commutes with base change, as for smooth maps in étale cohomology. If f is suave and f^∗ is conservative, both kinds of universal descent hold (Heyer and Mann). They also hold if f_! = f_∗ after every base change and the algebra f_∗1 is *descendable*: the unit of D(X) is a retract of a finite iterated extension of f_∗1-modules.

**Stacks.** If the covers of a topology on the bases have universal ∗-descent, D extends to stacks by D(X) = lim D(S) over all maps S → X from bases S. With universal !-descent the exceptional functors extend to a larger class of maps between stacks. This gives the coefficients of [DC20](OBJECTS_16_ANALYTIC.md#dc20) and of higher Artin stacks.

**Topologies.** Quasi-coherent complexes on derived schemes satisfy ∗-descent for fpqc covers. SH of [MA27](OBJECTS_22_MOTIVES.md#ma27) satisfies Nisnevich descent and no étale descent: inverting 2 and η in the unit of SH(ℝ) gives an object with endomorphism ring W(ℝ)[1/2] = ℤ[1/2] in degree 0, and its pullback to ℂ is zero, because W(ℂ)[1/2] = 0.

**Evidence.** Scholze, [Six-Functor Formalisms](https://arxiv.org/abs/2510.26269) (2025), appendices on suave or prim descent and on passage to stacks. Heyer and Mann, [6-Functor Formalisms and Smooth Representations](https://arxiv.org/abs/2410.13038) (2024), sections 4.4, 4.5 and 4.7. Liu and Zheng, [Enhanced six operations and base change theorem for higher Artin stacks](https://arxiv.org/abs/1211.5948) (2012). Mathew, [The Galois group of a stable homotopy theory](https://arxiv.org/abs/1404.2156) (2016), for descendable algebras. Morel, *On the motivic π₀ of the sphere spectrum* (2004), for the Witt rings.

**Loss.** Homotopy categories lose descent. Cover S² by two open discs U and V. A nonzero class in H²(S²,ℤ) = ℤ is a nonzero map ℤ → ℤ[2] in D(S²) that vanishes on U and on V. The mapping spaces do glue, and the class comes from H¹(U ∩ V,ℤ) = ℤ. Underived fiber products lose it as well: k[ε]/(ε²) is an extension of k by k, so quasi-coherent complexes descend along Spec k → Spec k[ε]/(ε²) with derived fiber products, while all underived ones are Spec k and give D(k).

**Check.** Let Y be the disjoint union of {0} and (0,1], mapped to X = [0,1], and let D be sheaves of complexes of abelian groups. Pullback to Y is conservative, since every point of X is hit. The map is injective, so every Yₙ is Y and the limit is D({0}) × D((0,1]). The constant sheaf ℤ on X and the sum of its extensions by zero from {0} and from (0,1] have the same image there. They are not isomorphic, because ℤ has the endomorphism ring ℤ and the sum has nontrivial idempotents. So ∗-descent fails. For the open cover [0,1) ∪ (0,1] the overlap (0,1) supplies the missing gluing map.
