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
| Realization | Lecture IX constructs A_{D,X} from D on the slice over X. Its first levels are D(X) and the presentable version of the category of kernels on that slice. Write [X]_D for Gest(A_{D,X}). |

**G** A map Gest(B) → Gest(A) corresponds to A → B in StRing. The test is itself categorical. **T** The monoidal structure enters at every level. This construction does not assume a neutral fiber functor. **Cn** The unit-endomorphism construction supplies no canonical C*-completion. **Sch** In Proposition 9.5 the assignment X ↦ [X]_D preserves finite limits over the base Gestalt. The first level recovers monoidal coefficients and pullback. The stronger recovery of all exceptional operations needs separate justification.

**Check.** In the kernel category on the slice over X the unit is the terminal base X over itself. Its endomorphism category is $D(X \times_X X) \simeq D(X)$. This directly checks the first compatibility.

## DC19

**Gestalten** · O16-011 · MSC2020 14F42 18N65 14C15

The motivic Gestalt [Spec ℤ]_SH · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Use Morel–Voevodsky stable motivic homotopy theory SH on separated finite-type schemes over Spec ℤ as in lecture IX. Apply DC11 at the terminal base. |
| Symmetry | The construction retains compatible pullbacks and tensor structures. No particular real scaling action is specified here. |
| Dimension | Spec ℤ has Krull dimension one. The 2-affineness statement in Proposition 9.9 is a categorical property. |
| Classification | Proposition 9.9 identifies this Gestalt with the one generated from the SH kernel category. Theorem 9.10 supplies a moduli interpretation with additional conditions on ring objects. |
| Realization | Keep the coefficient label SH on the geometric output. See [U08](OBJECTS_12_POINTS.md#u08) for the ordinary arithmetic scheme. |

**G** Theorem 9.10 tests ring objects over a test Gestalt, including affineness, smoothness, contractibility and complementary zero and unit loci as specified there. **T** Monoidal coefficients belong to the construction. Extracting a motivic Galois group needs additional data. **Cn** An identification with the adèle class space or with a particular operator algebra has not been established by this comparison. **Sch** The base value SH(Spec ℤ) occurs as the first categorical level. It is distinct in type from the whole Gestalt.

**Check.** The terminal base has self-product over itself equal to itself. DC11 therefore returns SH(Spec ℤ) as the endomorphism category of the kernel unit. This calculation says nothing about a self-product over a conjectural field with one element.

**Research boundary.** The project’s motivic dynamical Gestalt (X10-031) would require specified dynamics and comparison maps. Neither the word Gestalt nor the endomorphism calculation produces the prime return maps of [A08–A10](ARITHMETIC.md) or the marked untilt of [Z20](OBJECTS_13_CURVES.md#z20). Keep [A12](ARITHMETIC.md) outside theorem paths.

**References.** Scholze, [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), Definitions 1.18 and 1.26, lecture IX, Propositions 9.5 and 9.9, the discussion following Remark 9.6 and Theorem 9.10. For an example with restrictions on exceptional maps see [Berkovich Motives](https://people.mpim-bonn.mpg.de/scholze/BerkovichMotives.pdf), §9.
