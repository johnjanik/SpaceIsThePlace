# O19 · Noncommutative schemes, categories and motives

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## NQ01

**Noncommutative schemes** · O19-001 · MSC2020 14A22 16E45

Affine differential graded model · [T36](FAMILIES_31_45.md#t36) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general a derived noncommutative scheme over a commutative ring k is a small idempotent-complete stable k-linear ∞-category that one object generates under shifts, cones and direct summands. So it is Perf(A) for a dg algebra A over k, see [ZD27](CLASSIFIERS_03_DEGREES.md#zd27). Maps are exact k-linear functors, and two objects are the same if they are equivalent. Orlov takes a field k and asks that the cohomology of A be bounded. Every quasi-compact quasi-separated scheme X over k is an example (Bondal and Van den Bergh). A map f: X → Y acts by f∗: Perf(Y) → Perf(X), so arrows reverse. Perf(X) does not determine X: an abelian variety and its dual have equivalent perfect categories. The category is proper if all its Hom complexes are perfect over k, and smooth if A is perfect as a bimodule over itself. For a separated scheme X of finite type over a field this says that X is proper, respectively smooth. The table takes a field k. Four other uses of the name are compared below.

| Principle | Model under review |
|---|---|
| Structure | For a unital dg algebra A over a field k retain the small idempotent-complete stable category Perf(A) of perfect right modules |
| Symmetry | Invert derived Morita equivalences |
| Dimension | The vector dimension of A changes under derived Morita equivalence. No geometric dimension is assigned here |
| Classification | Keep the k-linear enhancement up to equivalence, optionally marking the generator if the algebra must be recovered |
| Realization | Endomorphisms of the free rank-one right module recover A |

**G** Test by perfect modules over scalar extensions, recording the variance. **T** A general right-module category has no specified symmetric tensor product. **Cn** An analytic completion requires more data. **Sch** Tensoring with suitable bimodules implements exact functors.

**Usages.** Five kinds of objects are called noncommutative schemes. Here k is a field.

| Use | Object X | Maps Y → X, and when two objects are the same |
|---|---|---|
| (a) derived | The category Perf(A) of the table | Exact functors from the category of X to that of Y. Same if equivalent |
| (b) projective (Artin and Zhang) | The category qgr(A) of [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) for a noetherian connected graded algebra A, with the image 𝒪 of A and the shift s of the grading | Functors that respect 𝒪 and s. Same if an equivalence carries 𝒪 to 𝒪′ and s to s′ |
| (c) abelian (Gabriel, Rosenberg, Van den Bergh) | A k-linear Grothendieck category 𝒞 in the place of QCoh(X). Rosenberg asks in addition for a finite cover by localizations that are module categories | Functors from the category of X to that of Y that have a right adjoint. Same if equivalent |
| (d) scheme with an algebra | A scheme X over k with a quasi-coherent sheaf 𝒜 of 𝒪_X-algebras | A map f: Y → X of schemes with a map 𝒜 → f_∗ℬ of sheaves of 𝒪_X-algebras. Same if isomorphic |
| (e) NC scheme (Kapranov), k = ℂ | A space with a sheaf of algebras, locally the spectrum of an algebra R that is complete for its filtration by commutators. The points are those of Spec R_ab for the largest commutative quotient R_ab of R | Maps of locally ringed spaces. Same if isomorphic |

An object of (b) gives one of (c) if 𝒪 and s are forgotten and direct limits are added. An object of (d) gives one of (c), the category of quasi-coherent right 𝒜-modules. An object of (c) gives one of (a), the compact objects of the derived category of 𝒞, if one compact object generates that derived category. No step can be reversed:

- ℙ¹ with the twist by 𝒪(1) and ℙ¹ with the twist by 𝒪(2) differ in (b), since Hom(𝒪,s𝒪) has dimension two and three. They agree in (c).
- (Spec k, M₂(k)) and (Spec k, k) differ in (d) and agree in (c).
- ℙ¹ and the path algebra of the quiver with two vertices and two parallel arrows agree in (a) (Beilinson) and differ in (c). The path algebra has a simple projective module. A simple quasi-coherent sheaf on ℙ¹ is a skyscraper sheaf k(x), and it is not projective, because 𝒪 → k(x) does not split.

In (c) a quasi-separated scheme X is determined by QCoh(X) up to isomorphism (Gabriel, Rosenberg, with a proof by Gabber). In (a) and (c) the algebra M₂(ℂ) is equivalent to ℂ. In (e) it gives the empty space: its commutators generate the whole algebra as an ideal, so its completion is zero. The wider word noncommutative space has the readings in [PR19](CLASSIFIERS_05_REPRESENTATIONS.md#pr19).

**Check.** M₂(k) and k have equivalent perfect categories by the matrix idempotent e₁₁. The underlying algebra dimensions are four and one.

## NQ17

**noncommutative K3/Calabi--Yau geometries (framework-dependent)** · O19-017 · MSC2020 14F08 14J35 14J28

K3 category of a smooth complex cubic fourfold X · [T36](FAMILIES_31_45.md#t36) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general a noncommutative K3 surface over ℂ is a smooth proper dg category whose Serre functor is the shift [2] and whose Hochschild homology has the dimensions 1, 22, 1 in degrees −2, 0, 2 and is zero elsewhere, up to Morita equivalence. The second condition excludes abelian surfaces, with 1, 4, 6, 4, 1 in degrees −2 to 2. Examples are Perf(S) for a projective K3 surface S, its twists by Brauer classes of S, the table's category for every smooth cubic fourfold X, and the K3 categories of Gushel–Mukai varieties of dimension four and six (Kuznetsov and Perry). For a very general X the category is Perf(S) for no K3 surface S, twisted or not: its numerical Grothendieck group has rank two and a definite form χ, while the class v of a point of S has χ(v,v) = 0 and v ≠ 0. The table takes one example. Models by quantization, by graded algebras and by operator algebras are compared below. Calabi–Yau categories and algebras of every dimension are defined in [NQ31](OBJECTS_19_CATEGORIES.md#nq31).

| Principle | Model under review |
|---|---|
| Structure | Take the right orthogonal to 𝒪, 𝒪(1), 𝒪(2) in Perf(X) with its enhancement |
| Symmetry | Exact autoequivalences preserve Serre duality |
| Dimension | The Serre functor is shift by two. X has complex dimension four. Neither gives the dimension of a moduli space of objects |
| Classification | Keep the admissible component as a two-Calabi–Yau category. An equivalence to a geometric K3 category requires separate evidence |
| Realization | The semiorthogonal decomposition embeds the component in Perf(X) |

**G** Test membership by vanishing of derived maps from all three exceptional objects. **T** The inherited ambient tensor product need not close on the component. **Cn** No spectral triple follows from Serre duality. **Sch** A stability condition and numerical class are extra inputs for moduli.

**Frameworks.** The name is used in four settings.

| Framework | Object | What takes the part of the K3 condition |
|---|---|---|
| Categories | A dg category as in the Range line, up to Morita equivalence | Serre functor [2] and Hochschild homology 1, 22, 1 |
| Quantization | A K3 surface S, projective or not, with a holomorphic symplectic form, and a deformation quantization of it: an algebroid stack, that is a family of sheaves of algebras on the sets of an open cover of S with isomorphisms on the overlaps, which agree on triple overlaps up to conjugation by given invertible sections with a cocycle condition. Each sheaf is locally 𝒪_S[[ħ]] with a product f⋆g = fg+O(ħ) for which f⋆g−g⋆f = ħ{f,g}+O(ħ²), where ħ stands for the iħ of [T37](FAMILIES_31_45.md#t37). The objects are its good modules in the sense of Kashiwara and Schapira after ħ is inverted, up to equivalence | S is compact and symplectic of complex dimension two. Then the bounded derived category of good modules is linear over ℂ((ħ)) and has Serre functor [2] (Kashiwara and Schapira) |
| Projective schemes | qgr(A) with 𝒪 and s as in [FL08](CLASSIFIERS_04_MIDDLE.md#fl08), up to equivalences that respect both | Global dimension two, Serre functor [2] on the bounded derived category of qgr(A), and Hochschild homology 1, 22, 1. Without the last condition abelian surfaces count |
| Operator algebras | The crossed product A_Θ ⋊ ℤ/2 of the C∗-algebra of the quantum four-torus [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05) by the flip Uⱼ ↦ Uⱼ∗, up to strong Morita equivalence | For Θ = 0 it is the algebra of the orbifold T⁴/±1, whose resolution is a Kummer K3 surface. K₀ = ℤ²⁴ and K₁ = 0 hold for every Θ and agree with K3. No Serre functor is asked for |

A projective example (Kanazawa): take generators x₁, …, x₄ with xᵢxⱼ = qᵢⱼxⱼxᵢ and x₁⁴+x₂⁴+x₃⁴+x₄⁴ = 0, where qᵢⱼ are fourth roots of unity, qᵢᵢ = 1 and qᵢⱼqⱼᵢ = 1. The Serre functor is [2] exactly if the product of the qᵢⱼ over i does not depend on j, and then the Hochschild homology is 1, 22, 1. All qᵢⱼ = 1 give the Fermat quartic. The categories in the first and the third framework are linear over ℂ, those in the second over ℂ((ħ)), and the algebras in the fourth carry no category of the first kind by themselves. Kim and Lee use the name for deformations of the orbifold T⁴/±1 and of a quartic orbifold in ℙ³ in which the coordinates do not commute. The deformations of [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) give no example, because the Â-genus of a K3 surface is two and a closed spin manifold with a nontrivial smooth circle action has Â-genus zero (Atiyah and Hirzebruch).

**Check.** For a simple object E, Ext²(E,E) is dual to End(E), hence one-dimensional. The tangent space Ext¹(E,E) is a separate calculation.

## NQ18

**Landau--Ginzburg categories** · O19-018 · MSC2020 14F08 14B05 18G80

Ungraded-potential Landau–Ginzburg model with parity grading · [T34](FAMILIES_31_45.md#t34) · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general a Landau–Ginzburg model is a pair (X,W) of a space X and a function W on it, the potential, if wanted with a group that acts on X and multiplies W by a character. [NQ32](OBJECTS_19_CATEGORIES.md#nq32) defines its categories: matrix factorizations and the singularity category for a regular scheme X over a field, their graded and equivariant versions, and the Fukaya–Seidel category of a symplectic Lefschetz fibration W: X → ℂ. The table takes X the affine line over ℂ, W = x² and no group. Three of its statements depend on this choice. The critical locus has dimension zero because the critical point is isolated. For W = x²y on the plane it is the line x = 0. Two-periodicity holds without a group. With the grading by degree the double shift is the twist by the degree of W. The comparison with the singularity category needs that W vanishes on no component of X. For W = 0 on a point the factorizations are, up to homotopy, the finite-dimensional ℤ/2-graded vector spaces and the singularity category is zero.

| Principle | Model under review |
|---|---|
| Structure | Take finite-rank matrix factorizations of W=x² on the complex affine line. An odd map d on a parity-graded free module satisfies d²=W times identity |
| Symmetry | Even basis changes conjugate d |
| Dimension | The ambient line has complex dimension one, the critical locus dimension zero, and the category is two-periodic |
| Classification | Use the dg category with morphism differential given by graded commutator, then its homotopy category |
| Realization | For this hypersurface the cokernel construction relates factorizations to the singularity category of ℂ[x]/(x²) |

**G** Over tests retain the equation after scalar extension. **T** Tensoring factorizations adds the potentials. **Cn** The odd map is algebraic and need not be self-adjoint. **Sch** Keep the parity grading under derived constructions.

**Check.** Take both arrows equal to multiplication by x. Their composites give x² and the cokernel is the residue module ℂ. Two-periodicity supplies no six-dimensional placement.

## NQ19

**noncommutative motives** · O19-019 · MSC2020 18N60 14A22

Localizing noncommutative motives · [T36](FAMILIES_31_45.md#t36) · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general the noncommutative motive U(𝒜) is the image of a small stable category or dg category 𝒜 in a universal target. The base is the category of finite spectra or, for dg categories over a commutative ring k, the category Perf(k), and its image is the unit. The functor U inverts Morita equivalences and preserves filtered colimits. It is additive if split exact sequences become direct sums, and localizing if all exact sequences become cofiber sequences. A localizing functor is additive. The converse fails for connective K-theory. Maps from the unit to U(𝒜) give the nonconnective K-theory of 𝒜 in the localizing target and the connective one in the additive target. Categories with the same motive need not be Morita equivalent: ℙ¹ and two disjoint points over a field k both have the motive U(k)⊕U(k). The table takes the localizing version over finite spectra. Its Check uses the base ℂ. Chow and numerical versions for smooth proper dg categories are compared below.

| Principle | Model under review |
|---|---|
| Structure | Apply the universal localizing invariant to small stable categories with idempotent completion |
| Symmetry | Morita equivalences induce equivalences of motives |
| Dimension | Suspension degree is a grading. No intrinsic spatial dimension assigned |
| Classification | Use the stable target universal for Morita invariance, filtered colimits and exact sequences sent to cofiber sequences |
| Realization | Nonconnective algebraic K-theory factors through this target |

**G** Test by maps from the motive of finite spectra to recover K-theory. **T** The tensor unit in this setting comes from finite spectra. **Cn** Comparison with analytic operator K-theory needs an explicit functor. **Sch** A split exact sequence gives a direct sum of motives.

**Versions.** The categories of noncommutative motives in use differ in their objects and their maps. Here F is a commutative ring of coefficients, a tensor product 𝒜ᵒᵖ⊗ℬ is derived and taken over k, and the words smooth and proper are those of [NQ01](OBJECTS_19_CATEGORIES.md#nq01).

| Version | Objects | Maps from the motive of 𝒜 to that of ℬ |
|---|---|---|
| Localizing | Generated under colimits by the U(𝒜) for all small 𝒜 | A spectrum. For smooth proper 𝒜 it is the nonconnective K-theory of 𝒜ᵒᵖ⊗ℬ |
| Additive | As before, with split exact sequences only | A spectrum. For smooth proper 𝒜 it is the connective K-theory of 𝒜ᵒᵖ⊗ℬ |
| Chow (Kontsevich, Tabuada) | Smooth proper dg categories over k and their formal direct summands | K₀(𝒜ᵒᵖ⊗ℬ)⊗F, composed by the tensor product of bimodules |
| Numerical (Kontsevich, Marcolli and Tabuada) | The same, k a field | The quotient of the Chow version by the maps f such that g∘f has trace zero for every g: ℬ → 𝒜 |

The trace of a bimodule is the Euler characteristic of the Hochschild homology of 𝒜 with coefficients in it. For smooth projective schemes over a field k the Chow version forgets the Tate twist: the ℚ-linear Chow motives of [MA03](OBJECTS_22_MOTIVES.md#ma03) with ℚ(1) identified with the unit form a full subcategory (Tabuada). If F is a field of characteristic zero, the numerical version is abelian and semisimple for every field k (Marcolli and Tabuada for k of characteristic zero, Tabuada for positive characteristic).

**Check.** Applying additivity to NQ17 gives the motive of Perf(X) as the component motive plus three copies of the motive of Perf(ℂ). These summands record exceptional objects.

**References.** Keller, *On differential graded categories*, Kuznetsov, [Derived categories of cubic fourfolds](https://arxiv.org/abs/0808.3351), Orlov, *Triangulated categories of singularities and D-branes in Landau–Ginzburg models*, and Blumberg, Gepner and Tabuada, [A universal characterization of higher algebraic K-theory](https://arxiv.org/abs/1001.2282). For NQ01 also Orlov, [Smooth and proper noncommutative schemes and gluing of DG categories](https://arxiv.org/abs/1402.7364), Bondal and Van den Bergh, [Generators and representability of functors in commutative and noncommutative geometry](https://arxiv.org/abs/math/0204218), Artin and Zhang, *Noncommutative projective schemes* (1994), Rosenberg, *Noncommutative schemes* (1998), Van den Bergh, [Blowing up of non-commutative smooth surfaces](https://arxiv.org/abs/math/9809116), Kapranov, [Noncommutative geometry based on commutator expansions](https://arxiv.org/abs/math/9802041), Brandenburg, [Rosenberg's Reconstruction Theorem (after Gabber)](https://arxiv.org/abs/1310.5978), and Burban and Drozd, [Morita theory for non-commutative noetherian schemes](https://arxiv.org/abs/1911.01242). For NQ17 Macrì and Stellari, [Lectures on non-commutative K3 surfaces, Bridgeland stability, and moduli spaces](https://arxiv.org/abs/1807.06169), Kuznetsov and Perry, [Derived categories of Gushel–Mukai varieties](https://arxiv.org/abs/1605.06568), Addington and Thomas, [Hodge theory and derived categories of cubic fourfolds](https://arxiv.org/abs/1211.3758), Kashiwara and Schapira, [Deformation quantization modules](https://arxiv.org/abs/1003.3304), Kanazawa, [Non-commutative projective Calabi–Yau schemes](https://arxiv.org/abs/1409.4101), Kim and Lee, [Noncommutative K3 surfaces](https://arxiv.org/abs/hep-th/0105265), Echterhoff, Lück, Phillips and Walters, [The structure of crossed products of irrational rotation algebras by finite subgroups of SL₂(ℤ)](https://arxiv.org/abs/math/0609784), Chakraborty, [Symmetrized non-commutative tori revisited](https://arxiv.org/abs/2204.11546), and Atiyah and Hirzebruch, *Spin-manifolds and group actions* (1970). For NQ19 Cisinski and Tabuada, [Non-connective K-theory via universal invariants](https://arxiv.org/abs/0903.3717), Tabuada, [Chow motives versus noncommutative motives](https://arxiv.org/abs/1103.0200), Marcolli and Tabuada, [Noncommutative motives, numerical equivalence, and semi-simplicity](https://arxiv.org/abs/1105.2950), and Tabuada, [Noncommutative motives in positive characteristic and their applications](https://arxiv.org/abs/1707.04248).

## NQ31

**noncommutative K3/Calabi--Yau geometries (framework-dependent)** · O19-017 · MSC2020 14A22 16E45 18G80 14J32 16E65

Calabi–Yau categories and algebras of dimension n · [T36](FAMILIES_31_45.md#t36) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | k is a field, 𝒜 a small dg category over k and n an integer. 𝒜 is proper if every complex 𝒜(x,y) has finite total dimension in cohomology, and smooth if the bimodule 𝒜 is perfect over 𝒜ᵉ = 𝒜⊗𝒜ᵒᵖ. A proper 𝒜 is n-Calabi–Yau if the bimodule that sends x, y to the k-dual of 𝒜(y,x) is quasi-isomorphic to 𝒜[n]. A smooth 𝒜 is n-Calabi–Yau if the bimodule RHom(𝒜,𝒜ᵉ) over 𝒜ᵉ is quasi-isomorphic to 𝒜[−n]. For 𝒜 smooth and proper the two conditions are equivalent. An algebra is a category with one object |
| Symmetry | Both conditions are invariant under Morita equivalence. For proper n-Calabi–Yau 𝒜 and perfect E, F they give natural isomorphisms Hom(E,F)∗ ≅ Hom(F,E[n]), so the shift [n] is a Serre functor on Perf(𝒜) |
| Dimension | n is a degree. A proper 𝒜 that is not zero is n-Calabi–Yau for at most one n. The smooth algebra k[u,u⁻¹] with u in degree two is not proper, and it is n-Calabi–Yau for every odd n |
| Classification | Morita equivalence of dg categories. A Calabi–Yau structure is a finer datum that induces the isomorphism. For proper 𝒜 it is a linear form on cyclic homology that gives traces Hom(E,E[n]) → k, for smooth 𝒜 a class in negative cyclic homology whose image in HHₙ(𝒜) is an isomorphism RHom(𝒜,𝒜ᵉ) ≅ 𝒜[−n] |
| Realization | For a smooth proper connected scheme X over k the category Perf(X) has the Serre functor E ↦ E⊗ω_X[dim X]. It is n-Calabi–Yau exactly if n = dim X and ω_X ≅ 𝒪_X. For projective X over ℂ this is condition (c) of [N29](OBJECTS_08_HERMITIAN.md#n29) |

**G** Let 𝒜 be of finite type in the sense of Toën and Vaquié, which implies smooth. A Calabi–Yau structure of dimension n on 𝒜 gives the derived moduli stack of modules with finite total cohomology a symplectic form of degree 2−n (Brav and Dyckerhoff). **T** A Calabi–Yau category has in general no tensor product. Perf(X) has one, and the condition does not use it. **Cn** For n = 0 and an algebra A in degree zero a structure is a linear form τ with τ(ab) = τ(ba) for which τ(ab) is a nondegenerate bilinear form. For A = M₂(ℂ) the trace is one. No spectral dimension follows from n. **Sch** For f: X → Spec k smooth of dimension n the complex f^!k is ω_X[n], so the condition says that the dualizing complex of X is 𝒪_X up to a shift.

**Examples.** Let n ≥ 1 where variables x₁, …, xₙ occur, and let qᵢⱼ be nonzero elements of k with qᵢᵢ = 1 and qᵢⱼqⱼᵢ = 1.

| 𝒜 | Proper | Smooth | n-Calabi–Yau |
|---|---|---|---|
| Perf(X), X smooth proper connected of dimension n | yes | yes | exactly if ω_X ≅ 𝒪_X |
| Perf(X), X a plane cubic with a node or a cusp | yes | no | n = 1 |
| Functions on a smooth connected affine variety X of dimension n > 0 | no | yes | exactly if ω_X ≅ 𝒪_X |
| Generators x₁, …, xₙ with xᵢxⱼ = qᵢⱼxⱼxᵢ | no | yes | exactly if qᵢ₁qᵢ₂⋯qᵢₙ = 1 for every i, so for n = 2 only without a twist |
| The same with x₁, …, xₙ invertible | no | yes | always |
| Weyl algebra in m ≥ 1 pairs of variables | no | yes | n = 2m |
| k[x₁,…,xₙ] ⋊ Γ for a finite subgroup Γ of GLₙ(k) of order invertible in k | no | yes | exactly if Γ ⊂ SLₙ(k) |
| Group algebra of π₁(M), M a closed connected oriented manifold of dimension n > 0 with contractible universal cover | no | yes | always |
| Finite-dimensional A with A ≅ Hom(A,k) as bimodules, for example k[ε]/(ε²) and the group algebra of a finite group | yes | only if A is separable, so k[ε]/(ε²) is not | n = 0 |
| Dg algebra of Ginzburg for a finite quiver with potential | no, unless it is zero | yes | n = 3 |
| The orthogonal parts for a cubic fourfold in [NQ17](OBJECTS_19_CATEGORIES.md#nq17) and a cubic sevenfold in [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) | yes | yes | n = 2 and n = 3 |

**Weaker and stronger conditions.** If 𝒜 is smooth and n-Calabi–Yau, then Hom(E,F)∗ ≅ Hom(F,E[n]) holds for all dg modules E, F of finite total cohomology (Keller). The converse fails. The Weyl algebra over a field of characteristic zero has no such module except zero, so it has this duality for every n, and it is n-Calabi–Yau for n = 2m only. If the isomorphism RHom(𝒜,𝒜ᵉ) ≅ 𝒜[−n] is allowed to contain an automorphism of 𝒜, the algebra is called skew or twisted Calabi–Yau, and then all algebras of the table with generators xᵢ count. A smooth proper category with Serre functor S is fractionally Calabi–Yau of dimension p/q if S^q ≅ [p] with q ≥ 1. The path algebra of the quiver with two vertices and one arrow has S³ ≅ [1]. For ℤ/2-graded categories as in [NQ32](OBJECTS_19_CATEGORIES.md#nq32) n makes sense modulo two only.

**Other frameworks.** Two other kinds of objects are called noncommutative or quantum Calabi–Yau, and spectral triples need a condition of their own.

- A projective scheme qgr(A) of [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) is Calabi–Yau of dimension n if it has global dimension n and [n] is a Serre functor on its bounded derived category (Kanazawa). For five generators with xᵢxⱼ = qᵢⱼxⱼxᵢ, x₁⁵+…+x₅⁵ = 0 and fifth roots of unity qᵢⱼ this holds with n = 3 exactly if the product of the qᵢⱼ over i does not depend on j. These are the quantum Fermat quintics.
- A compact complex symplectic manifold of complex dimension 2m has a deformation quantization over ℂ((ħ)). The bounded derived category of its good modules has the Serre functor [2m] (Kashiwara and Schapira). For m = 1 see NQ17.
- A spectral triple has a dimension of its own, see [ZD09](CLASSIFIERS_03_GROWTH.md#zd09), and no Serre functor. A model with a metric is a deformation as in [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) of a closed manifold with a Ricci-flat Kähler metric. It needs an isometric action of a torus of rank at least two. On a closed Ricci-flat manifold every Killing field is parallel, so b₁ ≥ 2. Complex tori and the product of a K3 surface with an elliptic curve qualify, a quintic threefold does not.

**Evidence.** Ginzburg, [Calabi–Yau algebras](https://arxiv.org/abs/math/0612139) (2006), and Kontsevich and Soibelman, [Notes on A∞-algebras, A∞-categories and non-commutative geometry](https://arxiv.org/abs/math/0606241) (2009), for the smooth and the proper notion. Keller, [Calabi–Yau triangulated categories](https://ems.press/books/ecr/59/1184) (2008), for the passage to modules of finite total cohomology and for fractional dimensions. Brav and Dyckerhoff, [Relative Calabi–Yau structures](https://arxiv.org/abs/1606.00619) (2019) and [Relative Calabi–Yau structures II: Shifted Lagrangians in the moduli of objects](https://arxiv.org/abs/1812.11913) (2021), for structures and the symplectic form. Van den Bergh, [Calabi–Yau algebras and superpotentials](https://arxiv.org/abs/1008.0599) (2015), and Keller with an appendix by Van den Bergh, [Deformed Calabi–Yau completions](https://arxiv.org/abs/0908.3499) (2011), for dimension three and quivers with potential. An [erratum](https://arxiv.org/abs/1809.01126) adds a condition to the general theorem of this paper, and quivers with potential satisfy it. Reyes, Rogalski and Zhang, [Skew Calabi–Yau algebras and homological identities](https://arxiv.org/abs/1302.0437) (2014), for the twisted case and for finite groups. Kuznetsov, [Calabi–Yau and fractional Calabi–Yau categories](https://arxiv.org/abs/1509.07657) (2019), for parts of Perf(X). Kanazawa, [Non-commutative projective Calabi–Yau schemes](https://arxiv.org/abs/1409.4101) (2015), and Liu, [Donaldson–Thomas theory of quantum Fermat quintic threefolds I](https://arxiv.org/abs/1911.07949), for the projective case. Schapira, [Deformation quantization modules on complex symplectic manifolds](https://arxiv.org/abs/0704.3007) (2007), for good modules.

**Loss.** The number n forgets most of 𝒜. K3 surfaces and abelian surfaces both have n = 2, and their Hochschild homology separates them, see NQ17. A smooth plane cubic and a nodal one both have n = 1, and only the first is smooth. The isomorphisms Hom(E,F)∗ ≅ Hom(F,E[n]) forget the bimodule isomorphism behind them.

**Check.** Put χ(E,F) = Σ (−1)ⁱ dim Hom(E,F[i]). In a proper n-Calabi–Yau category χ(E,F) = (−1)ⁿχ(F,E). Let X be a smooth hypersurface of degree d in ℙ⁴ and P(t) the Euler characteristic of 𝒪_X(t), the polynomial C(t+4,4)−C(t+4−d,4). Then χ(𝒪,𝒪(t)) = P(t) and χ(𝒪(t),𝒪) = P(−t), so n = 3 needs an odd P. The value P(0) = 1−(d−1)(d−2)(d−3)(d−4)/24 is zero for no d ≥ 1 except d = 5, and there P(t) = (5t³+25t)/6. For a quartic surface in ℙ³ one gets P(t) = 2t²+2, an even polynomial, as n = 2 needs.

## NQ32

**Landau--Ginzburg categories** · O19-018 · MSC2020 14F08 14B05 18G80 53D37

Categories of a Landau–Ginzburg model (X,W) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | X is a regular separated noetherian scheme of finite Krull dimension over a field k, and W is a function on X. A matrix factorization E consists of vector bundles E₁ and E₀ and maps d₁: E₁ → E₀ and d₀: E₀ → E₁ such that d₀d₁ and d₁d₀ are multiplication by W. Hom(E,F) is the ℤ/2-graded complex of bundle maps f of parity abs(f) with Df = df−(−1)^{abs(f)}fd. For affine X the category MF(X,W) is the homotopy category of this dg category. In general one divides it by the total factorizations of short exact sequences |
| Symmetry | Automorphisms of X that preserve W act. The shift [1] exchanges E₁ and E₀ and changes the signs of both maps, so [2] is the identity |
| Dimension | The dimension n of X and the dimension of the critical locus are two numbers. If X is smooth over k and the critical points on W = 0 are isolated, the spaces Hom(E,F) have finite dimension and Hom(E,F)∗ ≅ Hom(F,E[n]), where only n modulo two matters |
| Classification | Equivalence of dg categories, often up to direct summands. If W vanishes on no component of X, the cokernel of d₁ gives an equivalence of MF(X,W) with the singularity category D^b(Coh X₀)/Perf(X₀) of the fiber X₀ = W⁻¹(0) (Orlov). So MF(X,W) = 0 exactly if X₀ is regular |
| Realization | MF(X,W) sees the fiber over 0 only. All fibers together give the product of the categories MF(X,W−c) over the critical values c. For X = 𝔸¹∖{0} over ℂ and W = x+x⁻¹ the category MF(X,W) is zero, and the critical values 2 and −2 contribute one copy of the category of [NQ18](OBJECTS_19_CATEGORIES.md#nq18) each |

**G** A map f: Y → X of regular schemes pulls factorizations of W back to factorizations of W∘f. For a k-algebra R the factorizations of W on X×Spec R are the families over Spec R. **T** The tensor product goes from MF(X,W) and MF(X,W′) to MF(X,W+W′), and the dual of E is a factorization of −W. For W ≠ 0 the category MF(X,W) has no tensor product of its own. **Cn** The odd map d is an algebraic square root of W. No adjoint, norm or spectrum of d is part of the data. **Sch** Let k = ℂ and X smooth and quasi-projective. The periodic cyclic homology of MF(X,W) is the cohomology of X₀ with coefficients in the sheaf of vanishing cycles of W, kept modulo two in degree and with scalars extended to ℂ((u)) (Efimov). The degrees are normalized so that W = 0 gives the cohomology of X. An isolated critical point then contributes in degree n, while the reduced cohomology of its Milnor fiber has degree n−1.

**Versions.** Four versions are in use. In the first three the objects are factorizations, in the fourth they are Lagrangian submanifolds.

| Version | Data | Category |
|---|---|---|
| Ungraded | (X,W) as in the table | ℤ/2-graded, [2] is the identity. Example NQ18 |
| Graded | X = 𝔸ⁿ and W homogeneous of degree d > 0 in variables of degree one. E₁ and E₀ are graded free modules of finite rank, d₁ has degree 0 and d₀ has degree d | ℤ-graded, and [2] is the twist (d). If W has an isolated critical point at 0, the Serre functor S is the twist by d−n followed by the shift [n−2]. So S^d = [n(d−2)], and the category is fractionally Calabi–Yau of dimension n(d−2)/d as in [NQ31](OBJECTS_19_CATEGORIES.md#nq31) |
| Equivariant | An algebraic group Γ acts on X, and W(γx) = χ(γ)W(x) for a character χ. Equivariant bundles E₁ → E₀ → E₁⊗χ | Γ trivial gives the ungraded version. Γ = 𝔾_m acting on 𝔸ⁿ by scaling with χ(t) = t^d gives the graded one |
| Symplectic (Fukaya and Seidel) | An exact symplectic manifold X with a Lefschetz fibration W: X → ℂ that has m critical points, and the vanishing cycles V₁, …, V_m in a regular fiber for an ordered system of paths, with gradings and spin structures | The directed A∞-category in which Hom(Vᵢ,Vⱼ) is the Floer complex in the fiber for i < j, k for i = j and 0 for i > j. Its derived category does not depend on the paths and has a full exceptional collection of length m. If W has isolated degenerate critical points, one perturbs it to a Lefschetz fibration first |

**Graded factorizations and hypersurfaces.** Let W have degree d in n ≥ 2 variables and let Y ⊂ ℙⁿ⁻¹ be the smooth hypersurface W = 0. For d = n the graded category is equivalent to D^b(Coh Y). For d < n it is equivalent to the part of D^b(Coh Y) that is orthogonal to the n−d line bundles 𝒪, …, 𝒪(n−d−1). For d > n it consists of D^b(Coh Y) and d−n further exceptional objects (Orlov). The formula n(d−2)/d gives three for a quintic in five variables, two and three for the cubics of [NQ17](OBJECTS_19_CATEGORIES.md#nq17) and [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) in six and nine variables, and 5/3 for a cubic in five variables.

**The algebraic and the symplectic category of one pair differ.** For X = ℂ and W = x² the symplectic category is the bounded derived category of k, with one exceptional object. The algebraic category NQ18 has an object E ≅ E[1] with endomorphisms of dimension one in both parities. For X = ℂ∖{0} and W = x+x⁻¹ a regular fiber has two points, and both vanishing cycles are equal to it. So Hom(V₁,V₂) = k², and the symplectic category is D^b(Coh ℙ¹), while the algebraic side has the two pieces in the Realization row. Mirror symmetry pairs the symplectic category of (X,W) with coherent sheaves on a mirror variety, here ℙ¹, and the algebraic category of (X,W) with Lagrangian submanifolds of a mirror. For general pairs this is a conjecture.

**Evidence.** Eisenbud, *Homological algebra on a complete intersection, with an application to group representations* (1980), for matrix factorizations. Buchweitz, *Maximal Cohen–Macaulay modules and Tate cohomology over Gorenstein rings* (1987), and Orlov, [Triangulated categories of singularities and D-branes in Landau–Ginzburg models](https://arxiv.org/abs/math/0302304) (2004), for the singularity category. Orlov, [Matrix factorizations for nonaffine LG-models](https://arxiv.org/abs/1101.4051) (2012), for regular X, and Efimov and Positselski, [Coherent analogues of matrix factorizations and relative singularity categories](https://arxiv.org/abs/1102.0261) (2015), for singular X. Orlov, [Derived categories of coherent sheaves and triangulated categories of singularities](https://arxiv.org/abs/math/0503632) (2009), for the graded version. Polishchuk and Vaintrob, [Matrix factorizations and singularity categories for stacks](https://arxiv.org/abs/1011.4544) (2011), and Ballard, Favero and Katzarkov, [A category of kernels for equivariant factorizations and its implications for Hodge theory](https://arxiv.org/abs/1105.3177) (2014), for groups. Seidel, *Fukaya Categories and Picard–Lefschetz Theory* (2008), and Auroux, Katzarkov and Orlov, [Mirror symmetry for weighted projective planes and their noncommutative deformations](https://arxiv.org/abs/math/0404281) (2008), for the symplectic side. Efimov, [Cyclic homology of categories of matrix factorizations](https://arxiv.org/abs/1212.2859) (2018). Kajiura, Saito and Takahashi, [Matrix factorizations and representations of quivers II: type ADE case](https://arxiv.org/abs/math/0511155) (2007), for the check.

**Loss.** MF(X,W) forgets X away from the critical points on W = 0: up to direct summands it depends only on the formal neighborhood of the singular locus of X₀ (Orlov, [Formal completions and idempotent completions of triangulated categories of singularities](https://arxiv.org/abs/0901.1859), 2011). It also forgets the dimension of X, since (X×𝔸², W+uv) and (X,W) have equivalent categories (Knörrer, *Cohen–Macaulay modules on hypersurface singularities I*, 1987). Without the grading only n modulo two is left of the dimension n(d−2)/d.

**Check.** Let X = 𝔸¹ and W = x^d with d ≥ 2. The indecomposable factorizations that are not zero in the homotopy category are Eᵢ = (xⁱ, x^{d−i}) with 0 < i < d. The cokernel of the first map is k[x]/(xⁱ), and Eᵢ[1] = E_{d−i}. For i = 0 or i = d one map is an isomorphism and the factorization is zero. In the graded version the twists by j modulo d give d(d−1) indecomposables up to the double shift. The graded category is the bounded derived category of the quiver of type A_{d−1}, where the indecomposables up to the shift are the d(d−1)/2 positive roots, so both counts agree. The formula gives S^d = [d−2], which is the value for A_{d−1} with Coxeter number d. For d = 2 the ungraded version has the single object E₁ = E₁[1] of NQ18.
