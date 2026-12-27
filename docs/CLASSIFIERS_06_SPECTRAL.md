# Q06 · Eigenvalues, parameters and trace comparisons

[Coverage](COVERAGE_MATRIX.md#langlands-components) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Use separate arrows for a map of parameter spaces, an action on a coefficient category and equality of distributions. A proposed comparison between LC13 and LC14 must specify residual data, local conditions and an actual family of representations or pseudorepresentations.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LC13

**Eigenvarieties — $p$-adic automorphic eigensystem families** · Q06-013 · MSC2020 11F85 14G22

Reduced Coleman–Mazur eigencurve at fixed tame level prime to p · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Langlands component |
|---|---|
| Structure | Use finite-slope overconvergent modular Hecke eigensystems with a Uₚ refinement |
| Symmetry | Commuting Hecke operators supply eigenvalues |
| Dimension | The eigencurve has dimension one. Over the one-dimensional p-adic weight space it has relative dimension zero, with local charts finite over affinoids |
| Classification | Record weight, refinement and the chosen Hecke algebra |
| Realization | Classical refined eigenforms give points |

**G** Use rigid analytic families. **T** An eigencharacter need not provide a fiber functor. **Cn** Uₚ supplies a compact operator in the slope construction. **Sch** Finite-slope modules vary over weight charts.

**Comparison.** Construction. The weight map restricts the universal character to weight data. It need not be globally finite. For a reductive group over a number field a Hecke eigensystem is the character by which a commutative algebra of Hecke operators acts on a common eigenvector in automorphic forms or in the cohomology of its arithmetic quotients. If the group splits at the places v above p, its eigenvarieties parametrize finite-slope systems in overconvergent cohomology over a space of p-adic weights. These are continuous characters of the product of the groups T(𝒪_v) for a split maximal torus T, see Hansen.

**Loss.** Weight forgets eigenvalues. A reduced eigenvariety also loses nilpotent Hecke structure.

**Check.** An eigenform of positive weight and of level prime to p with two distinct nonzero roots of its Hecke polynomial at p, as in [SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07), has two p-stabilizations of the same weight distinguished by Uₚ.

## LC14

**Galois deformation spaces — Families of arithmetic representations** · Q06-014 · MSC2020 11F80 14D15

Unframed unrestricted lifts of an absolutely irreducible residual representation · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Langlands component |
|---|---|
| Structure | Fix a finite residual field k of characteristic p and a profinite group Γ satisfying Mazur finiteness |
| Symmetry | Quotient continuous lifts by strict conjugacy |
| Dimension | The tangent dimension is dim H¹(Γ,ad ρ̄) using continuous cohomology |
| Classification | Use local Artin W(k)-algebras with residue k |
| Realization | A universal complete Noetherian local W(k)-algebra prorepresents this functor on Artin tests |

**G** Vary the test algebra. **T** Determinant constraints alter the problem. **Cn** No automorphic operator follows. **Sch** Obstruction classes lie in H².

**Comparison.** Theorem. Mazur representability applies under these hypotheses. An identification with a Hecke algebra requires a separate theorem. For an arbitrary residual representation the functor of lifts as matrices, the framed deformation functor, is still prorepresentable. Pseudo-representations, which record traces only, have a deformation ring as well. The absolute Galois group of a finite extension of ℚ_ℓ, for every prime ℓ, and the Galois group of the maximal extension of a number field unramified outside a finite set satisfy the finiteness condition. Local conditions give quotients of these rings. The deformation space is the formal spectrum of the ring or its rigid generic fiber.

**Loss.** Residual reduction loses infinitesimal directions. Tangent dimension alone misses relations.

**Check.** For Γ = ℤₚ and the trivial residual character a lift to dual numbers sends 1 to 1+εa. Every a in k works, giving one tangent dimension.

## LC15

**$L$-parameter stacks — Local spectral parameters** · Q06-015 · MSC2020 11S37 22E50 14D24

Local Weil parameter stack for split G over a p-adic field F · [T29](FAMILIES_16_30.md#t29) · [T32](FAMILIES_31_45.md#t32) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands component |
|---|---|
| Structure | Use continuous ℓ-adic cocycles of W_F with ℓ distinct from p and the dual group over algebraically closed coefficient field of characteristic zero |
| Symmetry | Dual-group conjugation acts on parameters |
| Dimension | Stabilizers are centralizers and can vary |
| Classification | Retain the quotient stack and distinguish its semisimple classes |
| Realization | Perfect complexes on the parameter stack act on the lisse derived category of Bun_G, the stack of G-bundles on the Fargues–Fontaine curve |

**G** Vary cocycles with coefficients. **T** Dual-group representations supply evaluation data. **Cn** Local smooth representations enter through bundle strata. **Sch** Use the Fargues–Scholze spectral action.

**Comparison.** Theorem. The spectral action supplies an action on a category. It does not by itself assert a categorical equivalence or a bijection of individual objects. For every connected reductive G over a non-Archimedean local field use continuous cocycles for the action of W_F on the dual group. Over ℤ_ℓ with ℓ ≠ p they form a disjoint union of affine schemes of finite type, flat complete intersections of relative dimension dim G, and the stack is the quotient by the dual group, see Fargues and Scholze, chapter VIII.

**Loss.** A semisimple Frobenius class alone omits inertia and stabilizer data.

**Check.** An unramified GL₁ parameter is determined by the chosen geometric Frobenius value. Conjugation is trivial, so every such point still has the full dual torus as stabilizer.

## LC16

**Endoscopy — Transfer between groups** · Q06-016 · MSC2020 22E50 11F70

Local endoscopic transfer on the Lie algebra side · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27)

| Principle | Langlands component |
|---|---|
| Structure | An endoscopic datum consists of a quasisplit group H, a semisimple s in the dual group of G and, in the usual case, an embedding of L-groups whose image centralizes s and which identifies the dual group of H with the identity component of the centralizer of s. Fix measures and normalized transfer factors |
| Symmetry | Stable conjugacy can contain several rational conjugacy classes |
| Dimension | Group dimension does not count matching classes |
| Classification | Match strongly regular semisimple elements through invariant data |
| Realization | Compare stable orbital integrals on H with transfer-factor-weighted orbital integrals on G |

**G** Centralizers control rational forms. **T** The endoscopic datum involves the dual groups of [W12](OBJECTS_11_DUALITY.md#w12) and the L-groups of [PH34](CLASSIFIERS_08_CORRESPONDENCES.md#ph34). **Cn** Orbital integrals are distributions on test functions. **Sch** Hitchin fibers enter the geometric proof of the fundamental lemma.

**Comparison.** Theorem. In the unramified fundamental lemma setting with the required field hypotheses and compatible normalization, the hyperspecial lattice characteristic functions match. Over local fields of characteristic zero the transfer also holds on the group, where its transpose turns stable distributions on H into invariant distributions on G. Globally Arthur writes the trace formula of G as a weighted sum of stable trace formulas of its elliptic endoscopic groups. Endoscopic transfer is a case of Langlands functoriality, which asks that a homomorphism ᴸH → ᴸG over the Weil group carry automorphic representations of H to those of a quasisplit G, with matching Satake parameters at almost all places. Cyclic base change for GLₙ by Arthur and Clozel is a proved case.

**Loss.** Matching integrals gives no elementwise group homomorphism or unique matching test function.

**Check.** For identity endoscopy of a split torus with identical measures and normalized factor one, each orbit is a singleton and both sides evaluate the same function.

## LC17

**Trace formulas — Spectral/geometric comparison** · Q06-017 · MSC2020 11F72 22E40

Compact hyperbolic surface as a Selberg trace model · [T23](FAMILIES_16_30.md#t23) · [T38](FAMILIES_31_45.md#t38)

| Principle | Langlands component |
|---|---|
| Structure | Take a torsion-free cocompact lattice Γ in PSL₂(ℝ) and a smooth compactly supported bi-rotation-invariant test function |
| Symmetry | The kernel sums over Γ and conjugacy organizes orbital terms |
| Dimension | Surface dimension two is independent of spectral multiplicities |
| Classification | Compare the identity and nonidentity conjugacy contributions with a discrete spectral sum |
| Realization | Right convolution on the compact quotient gives a smoothing operator |

**G** Vary the test function. **T** No tensor equivalence is implied. **Cn** Compute the operator trace by integrating its diagonal kernel. **Sch** A sheaf trace requires a separate comparison.

**Comparison.** Theorem. In this compact case the spectral trace equals the volume-weighted sum of orbital integrals. Noncompact finite-volume quotients can require continuous and parabolic terms. For a reductive group G over ℚ let G(𝔸)¹ be the subgroup of G(𝔸) on which every rational character has absolute value one. If G is anisotropic modulo its center and f is smooth with compact support on G(𝔸)¹, the formula reads Σ m(π) tr π(f) = Σ vol(G_γ(ℚ)∖G_γ(𝔸)¹) ∫ f(x⁻¹γx) dx, over the irreducible representations π in L²(G(ℚ)∖G(𝔸)¹) with multiplicity m(π) and over conjugacy classes γ in G(ℚ) with centralizer G_γ, with x in G_γ(𝔸)∖G(𝔸). For every reductive G Arthur truncates the kernel, obtains weighted orbital integrals and weighted characters, and derives an invariant and a stable form, see [LC16](CLASSIFIERS_06_SPECTRAL.md#lc16). Relative trace formulas integrate the kernel over two subgroups in place of the diagonal. For the compact surface with area A, eigenvalues 1/4+rⱼ² and the test pair of [SC08](CLASSIFIERS_10_AUTOMORPHIC.md#sc08) the formula is Selberg’s identity Σ h(rⱼ) = (A/4π) ∫ h(r) r tanh(πr) dr + Σ ℓ(P) g(kℓ(P))/(2 sinh(kℓ(P)/2)), with the integral over ℝ and the last sum over k ≥ 1 and primitive hyperbolic classes P, two for each closed geodesic.

**Loss.** The trace sums eigenvalues with multiplicity and forgets eigenvectors.

**Check.** The identity contribution is vol(Γ∖G) f(1). Choosing support away from 1 removes that term alone as a formal consequence, without forcing all other terms to vanish.

### Sources and related records

Coleman and Mazur, *The eigencurve* (1998) · Buzzard, *Eigenvarieties* (2007) · [Hansen on eigenvarieties](https://arxiv.org/abs/1412.1533) · Mazur, *Deforming Galois representations*, in *Galois Groups over ℚ* (1989) · [Fargues–Scholze](https://arxiv.org/abs/2102.13459) · [Ngô on the fundamental lemma](https://arxiv.org/abs/0801.0446) · Waldspurger, *Le lemme fondamental implique le transfert* (1997) and *Endoscopie et changement de caractéristique* (2006) · Selberg, *Harmonic analysis and discontinuous groups in weakly symmetric Riemannian spaces with applications to Dirichlet series* (1956) · Arthur, *An introduction to the trace formula* (2005) · Arthur and Clozel, *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula* (1989).
