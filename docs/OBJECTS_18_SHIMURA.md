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
| Classification | For the standard free lattice with determinant pairing the analytic group is SL₂(𝒪_F), acting through both embeddings. Other lattice data may change the group |
| Realization | Keep the quotient stack and its coarse surface distinct |

**G** Pull back the surface, action and polarization together. **T** Rational first homology is rank two over F with a compatible pairing. **Cn** The arithmetic action groupoid records isotropy. **Sch** The two eigenlines of the Hodge bundle distinguish the embeddings.

**Check.** On E² with product polarization, the symmetric matrix ((0,1),(1,1)) satisfies A²=A+I. It realizes the integers of ℚ(√5) with both eigenvalues on Lie. This tests the moduli conditions before choosing a component.

## AM05

**Siegel modular varieties/stacks** · O18-005 · MSC2020 14G35 11F46 14K10

Siegel moduli over ℂ · [T27](FAMILIES_16_30.md#t27) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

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
| Structure | Take connected reductive G over ℚ and a G(ℝ)-class X of Deligne torus maps satisfying the Shimura axioms. Fix neat compact open K in G(𝔸_f) |
| Symmetry | Rational left action and right level action |
| Dimension | Complex dimension of X |
| Classification | Complex points are G(ℚ)∖(X × G(𝔸_f)/K). The canonical model is over the reflex field |
| Realization | Each finite adelic representative gives an arithmetic quotient with the corresponding stabilizer |

**G** Use maps from reflex-field schemes to the canonical model. A universal abelian family requires extra hypotheses. **T** Representations of G composed with h in X give real Hodge structures, and rational ones when the weight is defined over ℚ. **Cn** Hecke operators act on suitable automorphic Hilbert spaces. **Sch** Cohomology of the model carries a reflex-field Galois action with ℓ-adic coefficients.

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

**References.** Milne, [Introduction to Shimura Varieties](https://jmilne.org/math/xnotes/svi.pdf), Goren, *Lectures on Hilbert Modular Varieties and Modular Forms*, and Scholze, [On torsion in the cohomology of locally symmetric varieties](https://arxiv.org/abs/1306.2070), §III.
