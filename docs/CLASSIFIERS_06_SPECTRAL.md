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
| Dimension | The eigencurve is one-dimensional over p-adic weight space with locally finite charts |
| Classification | Record weight, refinement and the chosen Hecke algebra |
| Realization | Classical refined eigenforms give points |

**G** Use rigid analytic families. **T** An eigencharacter need not provide a fiber functor. **Cn** Uₚ supplies a compact operator in the slope construction. **Sch** Finite-slope modules vary over weight charts.

**Comparison.** Construction. The weight map restricts the universal character to weight data. It need not be globally finite.

**Loss.** Weight forgets eigenvalues. A reduced eigenvariety also loses nilpotent Hecke structure.

**Check.** An unramified classical eigenform with two distinct nonzero roots of its p-Hecke polynomial has two p-stabilizations of the same weight distinguished by Uₚ.

## LC14

**Galois deformation spaces — Families of arithmetic representations** · Q06-014 · MSC2020 11F80 14D15

Unframed unrestricted lifts of an absolutely irreducible residual representation · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Langlands component |
|---|---|
| Structure | Fix a finite residual field k of characteristic p and a profinite group Γ satisfying Mazur finiteness |
| Symmetry | Quotient continuous lifts by strict conjugacy |
| Dimension | The tangent dimension is dim H¹(Γ,ad ρ̄) using continuous cohomology |
| Classification | Use local Artin W(k)-algebras with residue k |
| Realization | A universal complete local ring represents this deformation functor |

**G** Vary the test algebra. **T** Determinant constraints alter the problem. **Cn** No automorphic operator follows. **Sch** Obstruction classes lie in H².

**Comparison.** Theorem. Mazur representability applies under these hypotheses. An identification with a Hecke algebra requires a separate theorem.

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
| Realization | Perfect complexes on the parameter stack act on the Fargues–Fontaine bundle category |

**G** Vary cocycles with coefficients. **T** Dual-group representations supply evaluation data. **Cn** Local smooth representations enter through bundle strata. **Sch** Use the Fargues–Scholze spectral action.

**Comparison.** Theorem. The spectral action supplies an action on a category. It does not by itself assert a categorical equivalence or a bijection of individual objects.

**Loss.** A semisimple Frobenius class alone omits inertia and stabilizer data.

**Check.** An unramified GL₁ parameter is determined by the chosen geometric Frobenius value. Conjugation is trivial, so every such point still has the full dual torus as stabilizer.

## LC16

**Endoscopy — Transfer between groups** · Q06-016 · MSC2020 22E50 11F70

Local endoscopic transfer on the Lie algebra side · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27)

| Principle | Langlands component |
|---|---|
| Structure | Fix endoscopic data for H and G, measures and normalized transfer factors |
| Symmetry | Stable conjugacy can contain several rational conjugacy classes |
| Dimension | Group dimension does not count matching classes |
| Classification | Match strongly regular semisimple elements through invariant data |
| Realization | Compare stable orbital integrals on H with transfer-factor-weighted orbital integrals on G |

**G** Centralizers control rational forms. **T** The endoscopic datum involves dual groups. **Cn** Orbital integrals are distributions on test functions. **Sch** Hitchin fibers enter the geometric proof of the fundamental lemma.

**Comparison.** Theorem. In the unramified fundamental lemma setting with the required field hypotheses and compatible normalization, the hyperspecial lattice characteristic functions match.

**Loss.** Matching integrals gives no elementwise group homomorphism or unique matching test function.

**Check.** For identity endoscopy of a split torus with identical measures and normalized factor one, each orbit is a singleton and both sides evaluate the same function.

## LC17

**Trace formulas — Spectral/geometric comparison** · Q06-017 · MSC2020 11F72 22E55

Compact hyperbolic surface as a Selberg trace model · [T23](FAMILIES_16_30.md#t23) · [T38](FAMILIES_31_45.md#t38)

| Principle | Langlands component |
|---|---|
| Structure | Take a torsion-free cocompact lattice Γ in PSL₂(ℝ) and a smooth compactly supported bi-rotation-invariant test function |
| Symmetry | The kernel sums over Γ and conjugacy organizes orbital terms |
| Dimension | Surface dimension two is independent of spectral multiplicities |
| Classification | Compare the identity and nonidentity conjugacy contributions with a discrete spectral sum |
| Realization | Right convolution on the compact quotient gives a smoothing operator |

**G** Vary the test function. **T** No tensor equivalence is implied. **Cn** Compute the operator trace by integrating its diagonal kernel. **Sch** A sheaf trace requires a separate comparison.

**Comparison.** Theorem. In this compact case the spectral trace equals the volume-weighted sum of orbital integrals. Noncompact finite-volume quotients can require continuous and parabolic terms.

**Loss.** The trace sums eigenvalues with multiplicity and forgets eigenvectors.

**Check.** The identity contribution is vol(Γ∖G) f(1). Choosing support away from 1 removes that term alone as a formal consequence, without forcing all other terms to vanish.

### Sources and related records

[Hansen on eigenvarieties](https://arxiv.org/abs/1412.1533) · Mazur, *Deforming Galois representations*, in *Galois Groups over ℚ* (1989) · [Fargues–Scholze](https://arxiv.org/abs/2102.13459) · [Ngô on the fundamental lemma](https://arxiv.org/abs/0801.0446) · Selberg, *Harmonic analysis and discontinuous groups in weakly symmetric Riemannian spaces with applications to Dirichlet series* (1956).
