# O18 · Hilbert, Siegel and Shimura geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

AM-IDs distinguish models of O18 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## AM04

**Hilbert modular surfaces/stacks** · O18-004 · MSC2020 14G35 11F41

Real quadratic multiplication over ℂ · [T27](FAMILIES_16_30.md#t27) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Fix a real quadratic field F. Use polarized abelian surfaces with a self-adjoint action of its integers, each embedding occurring once on Lie. Fix polarization type and compatible lattice |
| Symmetry | Isomorphisms preserve all data. Without level, inversion survives |
| Dimension | Two upper half-planes give complex dimension 2 and real dimension 4 |
| Classification | For the standard free lattice with determinant pairing the analytic group is SL₂(𝒪_F), acting through both embeddings. Other lattice data may change the group, see [AM19](OBJECTS_18_SHIMURA.md#am19) for the general case |
| Realization | Keep the quotient stack and its coarse surface distinct |

**G** Pull back the surface, action and polarization together. **T** Rational first homology is rank two over F with a compatible pairing. **Cn** The arithmetic action groupoid records isotropy. **Sch** The two eigenlines of the Hodge bundle distinguish the embeddings.

**Check.** On E² with product polarization, the symmetric matrix ((0,1),(1,1)) satisfies A²=A+I. It realizes the integers of ℚ(√5) with both eigenvalues on Lie. This tests the moduli conditions before choosing a component.

## AM05

**Siegel modular varieties/stacks** · O18-005 · MSC2020 14G35 11F46 14K10

Siegel moduli over ℂ · [T27](FAMILIES_16_30.md#t27) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general let g ≥ 1 and let Γ ⊂ Sp₂g(ℚ) be commensurable with Sp₂g(ℤ). The Siegel modular stack of Γ is [Γ∖ℌ_g] and the Siegel modular variety is the quotient Γ∖ℌ_g, a normal quasi-projective variety over ℂ. For g = 2 it is a threefold. For Γ = Sp₂g(ℤ) they are 𝒜_g over ℂ ([MD09](OBJECTS_17_CURVES.md#md09)) and its coarse space ([MD01](OBJECTS_17_FUNCTORS.md#md01)), whose points are the isomorphism classes of principally polarized abelian varieties of dimension g. A family and its twist by inversion along a double cover of the base give the same map to the coarse space. If Γ ⊂ Sp₂g(ℤ) contains the principal congruence subgroup Γ(N), a point also carries a symplectic basis of the N-torsion up to Γ. For g ≥ 2 every subgroup of finite index is of this kind, for g = 1 not. The minimal compactification at level one adds the varieties of genus g−1, …, 0. Models over number fields come from GSp₂g as in [AM06](OBJECTS_18_SHIMURA.md#am06). The table takes the stack at level one and the fine scheme at full level N ≥ 3.

| Principle | Model under review |
|---|---|
| Structure | Principally polarized abelian g-folds, optionally with full symplectic level N ≥ 3 for a chosen primitive root of unity |
| Symmetry | Sp₂g(ℤ) acts on symmetric complex matrices with positive definite imaginary part. Full level restricts to the principal congruence subgroup |
| Dimension | Complex g(g+1)/2 from symmetric entries |
| Classification | Level one gives the analytic stack quotient. Full level as specified gives a fine scheme |
| Realization | Forgetting the basis gives the map to [MD09](OBJECTS_17_CURVES.md#md09) |

**G** Test families carry an isomorphism of paired N-torsion with the standard module at full level. **T** The polarization supplies the symplectic form, with similitudes when its scale varies. **Cn** Double cosets act by Hecke convolution. **Sch** The universal family on the stack supplies first étale cohomology.

**Check.** For g=2 there are three independent entries, hence six real dimensions. The modeled abelian surface itself has four.

## AM06

**Shimura varieties and towers** · O18-006 · MSC2020 14G35 11G18

Finite level Shimura datum · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Take connected reductive G over ℚ and a G(ℝ)-class X of Deligne torus maps satisfying the Shimura axioms. Fix neat compact open K in G(𝔸_f). For every compact open K [MD11](OBJECTS_17_POLARIZED.md#md11) has the quotient stack and [LC03](CLASSIFIERS_06_ARITHMETIC.md#lc03) the normal quasi-projective variety |
| Symmetry | Rational left action and right level action |
| Dimension | Complex dimension of X |
| Classification | Complex points are G(ℚ)∖(X × G(𝔸_f)/K). The canonical model is over the reflex field |
| Realization | Each finite adelic representative gives an arithmetic quotient with the corresponding stabilizer |

**G** Use maps from reflex-field schemes to the canonical model. A universal abelian family requires extra hypotheses. **T** Representations of G composed with h in X give real Hodge structures, and rational ones when the weight is defined over ℚ. By the axioms only the types (−1,1), (0,0) and (1,−1) occur on the Lie algebra of G. The period domains of [Z22](OBJECTS_13_PERIODS.md#z22) allow others. **Cn** Hecke operators act on suitable automorphic Hilbert spaces. **Sch** Cohomology of the model carries a reflex-field Galois action with ℓ-adic coefficients.

**Check.** A torus datum has a singleton conjugacy class and dimension zero even when the adelic quotient has several points.

## AM11

**Shimura varieties and towers** · O18-006 · MSC2020 14G35 22E55

Varying compact open level · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Fix AM06 and order neat levels by inclusion with maps from smaller to larger subgroups |
| Symmetry | Right translation by a sends K to a⁻¹Ka |
| Dimension | Finite level transition maps are finite étale and preserve dimension |
| Classification | The inverse system retains every level and transition |
| Realization | At K use the two maps from level K ∩ aKa⁻¹ given by forgetting and by translating by a |

**G** A compatible family of maps to the stages tests the pro-object. **T** Level changes transport the same rational tensors. **Cn** With volume of K one, the characteristic function of KaK acts on right K-invariant functions by summing over the cosets bK in KaK. **Sch** Pullback followed by trace realizes the span on cohomology.

**Check.** For a in K both maps agree with the identity. A general translation need not preserve K.

## AM17

**Shimura varieties and towers** · O18-006 · MSC2020 14G45 14G35

Perfectoid modular tower · [T29](FAMILIES_16_30.md#t29) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Base change the open modular tower to ℂ_p, fix sufficiently small tame level and vary full p-power level |
| Symmetry | GL₂(ℚ_p) acts at infinite level. Its subgroup GL₂(ℤ_p) of integral basis changes already acts on every finite stage |
| Dimension | Finite stages are curves. The integer m in pᵐ measures level |
| Classification | Use the perfectoid tilde-limit of the adic stages in this modular case |
| Realization | The Hodge–Tate period map lands in the projective line |

**G** On perfectoid tests retain compatible bases at all p-power levels. **T** The rationalized trivialization identifies the Hodge–Tate line in a two-dimensional space after scalar extension. **Cn** Prime-to-p Hecke correspondences remain available. **Sch** The associated diamond represents the limit of the stage diamonds.

**Check.** Reduction of a basis modulo pᵐ forgets higher digits. The period line alone cannot specify the tame level.

**References.** Milne, [Introduction to Shimura Varieties](https://jmilne.org/math/xnotes/svi.pdf), Goren, *Lectures on Hilbert Modular Varieties and Modular Forms*, Scholze, [On torsion in the cohomology of locally symmetric varieties](https://arxiv.org/abs/1306.2070), §III, and Scholze and Weinstein, [Moduli of p-divisible groups](https://arxiv.org/abs/1211.6357), §2.4, for inverse limits of adic spaces in AM17.

## AM19

**Hilbert modular surfaces/stacks** · O18-004 · MSC2020 11F41 14G35 14K10 11R80

Hilbert modular varieties and stacks of a totally real field, with levels, units, cusps and integral models · [T27](FAMILIES_16_30.md#t27) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | F is a totally real field of degree n with integers 𝒪, different 𝔡 and discriminant D. The group GL₂⁺(F) of matrices with totally positive determinant acts on ℍⁿ through the n embeddings of F. Let Γ ⊂ GL₂⁺(F)/F^× be commensurable with the image of SL₂(𝒪). The Hilbert modular variety of Γ is Γ∖ℍⁿ, for n = 2 a Hilbert modular surface |
| Symmetry | The stack of Γ is [Γ∖ℍⁿ]. For a subgroup of SL₂(F) that contains −1 the quotient stack has {±1} in every stabilizer. An element of finite order other than 1 in Γ has exactly one fixed point. For n ≥ 2 the variety is singular exactly at the finitely many images of these points |
| Dimension | Complex dimension n and real dimension 2n. The abelian varieties that it parametrizes have complex dimension n too |
| Classification | For a fractional ideal 𝔠 the stack ℳ_𝔠 classifies abelian schemes A of relative dimension n with a ring homomorphism 𝒪 → End(A) and an 𝒪-linear map ψ from 𝔠 to the symmetric 𝒪-linear homomorphisms A → A^∨. Every totally positive c ∈ 𝔠 gives a polarization ψ(c), and the induced map A ⊗ 𝔠 → A^∨ is an isomorphism |
| Realization | Over ℂ the stack ℳ_𝔠 is [SL(L)∖ℍⁿ], where L = 𝒪 ⊕ (𝔠𝔡)⁻¹ and SL(L) is the group of 𝒪-linear automorphisms of determinant one. The group SL₂(𝒪) of [AM04](OBJECTS_18_SHIMURA.md#am04) belongs to 𝔠 = 𝔡⁻¹ |

**G** A family over S consists of A, the action of 𝒪 and ψ over S. Pullback transports all three. **T** H₁(A,ℚ) is a plane over F with an alternating F-bilinear form. Over ℂ the n embeddings split its local system into n parts of rank two. **Cn** Functions on Γ∖ℍⁿ carry n commuting hyperbolic Laplacians, one for each factor. **Sch** The open variety, its Baily–Borel compactification and a resolution have different cohomology.

**Units.** Two groups are in use. The image of GL₂⁺(𝒪) in GL₂⁺(F)/F^× contains the image of SL₂(𝒪) as a normal subgroup, and the quotient is the group of totally positive units modulo squares of units. For n = 2 its order is one if the fundamental unit has norm −1, as for ℚ(√5), and two otherwise, as for ℚ(√3). A totally positive unit ε maps the pair of A and ψ to the pair of A and ε⁻¹ψ. For n ≥ 2 the group GL₂⁺(𝒪) itself has the infinite group 𝒪^× in every stabilizer, so the scalars are divided out first. The Shimura variety of Res_{F/ℚ}GL₂ at level GL₂(𝒪̂) is the disjoint union of the varieties of the groups GL⁺(𝒪 ⊕ 𝔟), with one 𝔟 from every narrow ideal class. The Shimura variety of its subgroup of elements with determinant in 𝔾ₘ has quotients by groups of determinant one as components, and these parametrize the abelian varieties above. Both Shimura varieties have models over ℚ.

**Level.** Where the norm of a nonzero ideal 𝔫 is invertible, Γ₀(𝔫) adds a subgroup scheme that is stable under 𝒪 and étale locally isomorphic to 𝒪/𝔫, Γ₁(𝔫) an 𝒪-linear embedding of 𝒪/𝔫 into A, and Γ(𝔫) an 𝒪-linear isomorphism of L/𝔫L with A[𝔫] that respects the pairings for a chosen root of unity. For 𝔫 = N𝒪 with an integer N ≥ 3 the stack at level Γ(𝔫) is a scheme.

**Integral models.** ℳ_𝔠 is defined over ℤ. It is smooth of relative dimension n over ℤ[1/D]. At a prime dividing D it is flat and a relative complete intersection with normal fibers, and the singular points of the fiber form a closed subset of codimension at least two. It is smooth at the points where Lie A is locally free over 𝒪 ⊗ 𝒪_S.

**Cusps.** The Baily–Borel compactification Γ∖(ℍⁿ ∪ ℙ¹(F)) is a normal projective variety with finitely many cusps. For SL₂(𝒪) they correspond to the ideal classes of F. For n ≥ 2 every cusp is a singular point. For n = 2 Hirzebruch resolves it by a cycle of rational curves, and the images of fixed points by chains of rational curves. The smooth projective surface that results is also called a Hilbert modular surface. For n = 1 the field is ℚ and [AM18](OBJECTS_18_MODULAR.md#am18) applies.

**Evidence.** Deligne and Pappas, *Singularités des espaces de modules de Hilbert, en les caractéristiques divisant le discriminant* (1994), Theorem 2.2, for ℳ_𝔠 over ℤ. Rapoport, *Compactifications de l’espace de modules de Hilbert–Blumenthal* (1978). Hirzebruch, *Hilbert modular surfaces* (1973), and van der Geer, *Hilbert Modular Surfaces* (1988), for cusps, fixed points and resolutions. Goren, *Lectures on Hilbert Modular Varieties and Modular Forms* (2002). The group SL(L) comes from one computation. Let L = H₁(A,ℤ). An alternating form on L with values in ℤ and E(ax,y) = E(x,ay) for a ∈ 𝒪 is the trace of an 𝒪-bilinear alternating form with values in 𝔡⁻¹. So the symmetric 𝒪-linear homomorphisms A → A^∨ form the module Hom(∧²L,𝔡⁻¹) over 𝒪, and this module is 𝔠 if ∧²L ≅ (𝔠𝔡)⁻¹.

**Check.** For F = ℚ(√3) the unit ε = 2+√3 is totally positive, and 2ε = (1+√3)². Since 2 is no square in F, ε is no square. So (τ₁,τ₂) ↦ (ετ₁,ε′τ₂) belongs to the image of GL₂⁺(𝒪) and not to that of SL₂(𝒪). The lattices 𝒪τ+𝒪 and 𝒪ετ+𝒪 are equal, so both points carry the same abelian surface with the same action of 𝒪, and only ψ differs. All units of F have norm 1, and the generator 1/(2√3) of 𝔡⁻¹ has norm −1/12. So no generator is totally positive, and no abelian surface in the family of SL₂(𝒪) has a principal polarization that commutes with 𝒪. For ℚ(√5) the generator (1+√5)/(2√5) of 𝔡⁻¹ is totally positive, and such polarizations exist.
