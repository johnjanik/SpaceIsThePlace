# X06 · Three directions in the Langlands diagram

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Codex, 2026-12-20. Human review pending. Lean unassessed.

Follow a single example through three different operations. Let q = exp(2πiz) and Δ(z) = q ∏_{m≥1}(1−qᵐ)²⁴ = Σ τ(n)qⁿ. Use the classical weight-12 normalization throughout. To center the functional equation at 1/2, replace the classical argument s by s+11/2.

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX12

**explicit constructions** · X06-005 · MSC2020 11F66 11F11 11F30

Explicit construction from a modular eigenform to an L-function · [T27](FAMILIES_16_30.md#t27) · [T28](FAMILIES_16_30.md#t28) · [T23](FAMILIES_16_30.md#t23)

| Principle | Supplemental review |
|---|---|
| Structure | Choose the normalized weight-12 cusp eigenform Δ of level one |
| Symmetry | Hecke eigenvalues determine multiplicative coefficients |
| Dimension | Weight 12 differs from Euler polynomial degree two |
| Classification | Send Δ to L(s,Δ) = Σ τ(n)n^(−s) in the half-plane of absolute convergence |
| Realization | The inverse Euler factor at p is 1−τ(p)T+p¹¹T² with T = p^(−s) |

**G** Test each prime. **T** The quadratic polynomial records trace and determinant. **Cn** Hecke operators act on the source. **Sch** The Mellin transform uses analytic input.

**Evidence.** Construction. Integrating Δ(iy)y^(s−1) over y > 0 gives Λ(s) = (2π)^(−s)Γ(s)L(s,Δ), initially by termwise integration. The weight-12 transformation gives Λ(s) = Λ(12−s). In general use the centered variable, in which the classical argument for Δ is s+11/2 and the argument of [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) for cohomology in degree m is s+m/2. For a cuspidal automorphic representation of GLₙ over a number field ([SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09)) Godement and Jacquet define the factor at every finite place as the greatest common divisor of zeta integrals of its matrix coefficients. At an unramified place with residue field of size q it is det(1 − Aq^(−s))⁻¹ for the Satake class A. The product, completed by Γ-factors, continues meromorphically to ℂ and is entire for n ≥ 2. A functional equation relates s to 1−s and the representation to its contragredient.

**Loss.** A single Euler polynomial omits data at other primes. The complete normalized Dirichlet series retains all Fourier coefficients.

**Check.** The q² coefficient is −24. The inverse Euler factor at 2 is 1+24T+2048T².

## SX13

**converse theorems** · X06-006 · MSC2020 11F66 11F11

Hecke converse theorem at full level and weight 12 · [T28](FAMILIES_16_30.md#t28) · [T27](FAMILIES_16_30.md#t27)

| Principle | Supplemental review |
|---|---|
| Structure | Take F(s) = Σ aₙ n^(−s) with polynomially bounded coefficients |
| Symmetry | Assume the completed function Λ_F(s) = (2π)^(−s)Γ(s)F(s) satisfies Λ_F(s) = Λ_F(12−s) |
| Dimension | The target cusp space for level one and weight 12 has dimension one |
| Classification | Require entire continuation and boundedness of the completion in every closed vertical strip |
| Realization | Recover f(z) = Σ aₙ exp(2πinz) on the upper half-plane |

**G** Check analytic hypotheses on the whole series. **T** No tensor lift is asserted. **Cn** Hecke eigenvectors are not hypotheses here. **Sch** Mellin inversion returns a function.

**Evidence.** Theorem. Under these hypotheses f is a weight-12 cusp form for SL₂(ℤ). Periodicity gives translation invariance and the functional equation gives inversion with the weight factor. For Γ₀(N) Weil’s theorem makes the same analytic hypotheses, with the matching functional equations, also for the twists by primitive Dirichlet characters of conductor prime to N. It gives a modular form for Γ₀(N), which is a cusp form if the series converges absolutely at a real s below the weight. For GLₙ with n ≥ 3 Cogdell and Piatetski-Shapiro start from an irreducible admissible representation of GLₙ(𝔸) with automorphic central character whose L-function converges absolutely in a half-plane. It is cuspidal automorphic if its Rankin–Selberg twists ([SC11](CLASSIFIERS_10_AUTOMORPHIC.md#sc11)) by all cuspidal representations of GLₘ with 1 ≤ m ≤ n−2 continue to entire functions, are bounded in vertical strips and satisfy the functional equation.

**Loss.** A few local polynomials cannot verify the analytic hypotheses. Other levels and groups can require additional twisted equations.

**Check.** If a₁ = 1 the one-dimensional target forces f = Δ, recovering a₂ = −24.

## SX14

**congruences** · X06-010 · MSC2020 11F33 11F80

Ramanujan’s congruence and a residual Galois comparison · [T27](FAMILIES_16_30.md#t27) · [T23](FAMILIES_16_30.md#t23)

| Principle | Supplemental review |
|---|---|
| Structure | Reduce integral Fourier coefficients modulo 691 |
| Symmetry | Arithmetic Frobenius at p ≠ 691 acts on the mod-691 cyclotomic character by p |
| Dimension | Compare two-dimensional residual semisimplifications |
| Classification | τ(n) ≡ Σ_{d dividing n} d¹¹ modulo 691 |
| Realization | The residual representation of Δ has semisimplification 1 ⊕ χ_cyc¹¹ |

**G** Exclude the coefficient prime in the Frobenius test. **T** The determinant is the eleventh cyclotomic power. **Cn** Compare Hecke traces after reduction. **Sch** Separate lattice choice from semisimplification.

**Evidence.** Theorem. Use the attached Galois representation, the congruence at all good primes and Chebotarev with Brauer–Nesbitt. The congruence alone does not construct that representation. In general two eigenforms whose Hecke polynomials agree modulo a prime λ of the coefficient field at almost all primes have residual representations with isomorphic semisimplifications. A congruence modulo a power of λ gives equal traces of Frobenius modulo that power.

**Loss.** Traces and determinants do not determine a residual extension class or imply characteristic-zero splitting.

**Check.** At 2 the difference (1+2¹¹)−(−24) is 2073 = 3·691. Both inverse local polynomials reduce to (1−T)(1−2¹¹T).

### Sources and related records

[Hecke converse theorem, opening statement](https://arxiv.org/abs/math/9502209) · [Ramanujan’s congruence primes](https://arxiv.org/abs/2403.03345) · Deligne, *Formes modulaires et représentations ℓ-adiques*, Séminaire Bourbaki 355 · Godement and Jacquet, *Zeta Functions of Simple Algebras* · Weil, *Über die Bestimmung Dirichletscher Reihen durch Funktionalgleichungen* (1967) · Cogdell and Piatetski-Shapiro, *Converse theorems for GLₙ II* (1999) · [Unitary Hecke normalization](CLASSIFIERS_10_AUTOMORPHIC.md#sc07).
