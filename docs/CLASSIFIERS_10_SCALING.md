# Q10 · Scaling, prime orbits and the explicit formula

[Coverage](COVERAGE_MATRIX.md#spectral-comparisons) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Fix additive Haar measure on the adèles of ℚ and multiplicative Haar measure on the idèle class group C = 𝔸×/ℚ×. Use a(g) for the idèlic norm. The abelian adèle class space also has noninvertible classes. Its quotient by finite unit idèles is the Riemann sector of [A05–A10](ARITHMETIC.md). These distinctions change what a spectral coordinate means.

| Test | Space | Spectral output |
|---|---|---|
| Real dilation | L² of the positive half-line with dx | Real continuum |
| Return at p | Periodic functions on the orbit in logarithmic time | Integer multiples of 2π/log p |
| Theta quotient | Weighted idèle class functions modulo a closed image | Critical-line zero parameters in a character sector |
| Explicit formula | Admissible test functions | Identity of distributions with local terms |

Only the second row uses a single prime orbit. None of these statements establishes the Riemann hypothesis.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## SC01

**$\mathrm{GL}_1$ — $X_{\mathbb Q}^{\rm ab}$ and Riemann sector — Scaling/dilation, explicit formulas, zeta and $L$-functions** · Q10-001 · MSC2020 47B25 47D03 81Q10

Real-coordinate dilation before passing to a quotient · [T38](FAMILIES_31_45.md#t38) · [T41](FAMILIES_31_45.md#t41) · [T42](FAMILIES_31_45.md#t42)

| Principle | Spectral comparison |
|---|---|
| Structure | Take Uₜf(x) = exp(t/2) f(exp(t)x) on L²(ℝ₊,dx) |
| Symmetry | The Jacobian cancels the squared amplitude factor |
| Dimension | One real time parameter gives no spatial floor for the adèle quotient |
| Classification | Stone convention Uₜ = exp(itD) as in [SX51](SUPPLEMENTAL_10_SPECTRA.md#sx51) |
| Realization | D = −i(x∂ₓ+1/2) is the symmetric ordering of xp with ℏ = 1 |

**G** Vary a compactly supported smooth input. **T** Tensor with the identity on the finite-adèle coordinates. Then Uₜ is exp(t/2) times the pullback along the scaling by exp(t) of [MA16](OBJECTS_22_SITES.md#ma16). **Cn** The logarithmic unitary Wf(u) = exp(u/2)f(exp u) transports D to −i∂ᵤ. **Sch** Keep the domain W⁻¹H¹(ℝ).

**Spectrum.** Continuous. The self-adjoint closure from smooth compact support has purely absolutely continuous spectrum ℝ. The Berry–Keating analogy alone imposes no arithmetic boundary conditions.

**Loss.** The differential expression alone omits the measure and domain. The same argument on the full real line gives two half-line copies.

**Check.** W Uₜ W⁻¹ sends g(u) to g(u+t). A formal mode x^(−1/2+ir) has squared norm integral ∫dx/x and is no L² eigenvector.

## SC02

**$\mathrm{GL}_1$ — $X_{\mathbb Q}^{\rm ab}$ and Riemann sector — Scaling/dilation, explicit formulas, zeta and $L$-functions** · Q10-001 · MSC2020 37C27 11R56 11M55

Periodic scaling orbit in the Riemann sector · [T27](FAMILIES_16_30.md#t27) · [T41](FAMILIES_31_45.md#t41) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Set the p-coordinate to zero with all other coordinates initially one |
| Symmetry | Scaling at infinity by exp(t) has stabilizer p^ℤ after passage to finite units |
| Dimension | The return period is L = log p |
| Classification | Use L²(ℝ/Lℤ,dt) for the scalar orbit |
| Realization | The translation generator is −i∂ₜ with periodic H¹ domain |

**G** Check the stabilizer place by place as in [OS20](OBJECTS_20_ARITHMETIC.md#os20). **T** A character supplies additional transport. **Cn** Use periodic Fourier modes. **Sch** Keep the quotient and coefficient system separate.

**Spectrum.** Discrete. The scalar frequencies are 2πk/L for integers k. A chosen unitary boundary phase exp(iθ) changes them to (2πk+θ)/L in the convention f(t+L) = exp(iθ)f(t). For a line glued with forward return A as in [DY03](OBJECTS_21_FLOWS.md#dy03) this phase is A⁻¹.

**Loss.** The period leaves θ undetermined. The shift illustrates transport and supplies no construction of a Frobenius functor.

**Check.** At p = 3 the unit line has a zero mode. Imposing the quadratic sign from [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) instead gives antiperiodic modes with smallest absolute frequency π/log 3.

## SC03

**$\mathrm{GL}_1$ — $X_{\mathbb Q}^{\rm ab}$ and Riemann sector — Scaling/dilation, explicit formulas, zeta and $L$-functions** · Q10-001 · MSC2020 11M55 11R56 47A10

Connes’s weighted quotient in characteristic zero · [T27](FAMILIES_16_30.md#t27) · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Start with Schwartz–Bruhat f on 𝔸 satisfying f(0) = 0 and ∫f = 0 |
| Symmetry | Define E(f)(g) = a(g)^(1/2) Σ_{q∈ℚ×} f(qg) |
| Dimension | δ > 1 controls the completion and multiplicity cutoff |
| Classification | Take L²(C,(1+log² a(g))^(δ/2)d×g) modulo the closure of the E-image |
| Realization | Split by characters of the compact norm-one subgroup using the positive real section |

**G** Rational rescaling reindexes the sum. **T** Choose a character sector before naming the L-function. **Cn** Use the induced translation representation with Connes’s derivative convention. **Sch** Record the image closure and quotient topology.

**Spectrum.** Absorption. In [Connes, §III, Theorem 1](https://arxiv.org/abs/math/9811068) the quotient generator in the trivial sector has discrete spectral values iγ for real γ with ζ(1/2+iγ) = 0. For zero order m the recorded multiplicity is the largest integer n ≤ m with n < (1+δ)/2.

**Loss.** The weighted translation need not be unitary. The generator convention and quotient differ from SC01. An unweighted orthogonal complement is not justified by this theorem.

**Check.** At δ = 3 the strict inequality n < 2 caps even a hypothetical double zero at one. At δ = 4 the same hypothetical zero would count twice.

## SC04

**$\mathrm{GL}_1$ — $X_{\mathbb Q}^{\rm ab}$ and Riemann sector — Scaling/dilation, explicit formulas, zeta and $L$-functions** · Q10-001 · MSC2020 11M26 11M55

Possible off-line zeros in the resonance interpretation · [T27](FAMILIES_16_30.md#t27) · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Use the centered parameter ρ−1/2 for a nontrivial zero ρ |
| Symmetry | The functional equation and conjugation pair zeros |
| Dimension | Real displacement from the critical line is a spectral coordinate |
| Classification | Separate poles of continued data from point spectrum of Hilbert operators |
| Realization | Connes discusses possible noncritical zeros as resonances |

**G** Test a hypothetical ρ without assuming existence. **T** Fix the trivial character for ζ. **Cn** In Connes’s trace formula an off-line zero enters through its harmonic measure on the critical line, a critical zero through a point mass. **Sch** Retain the test space and topology.

**Spectrum.** Conditional. If Re ρ differs from 1/2 then ρ−1/2 lies outside the imaginary-axis spectrum of SC03. No off-line zero is asserted, and a resonance interpretation requires more than that exclusion.

**Loss.** Reading only the imaginary part loses the real displacement.

**Check.** A hypothetical ρ = 1/2+ε+iγ with real nonzero ε has reflected partner 1−conjugate(ρ) = 1/2−ε+iγ. Both have the same ordinate.

## SC05

**$\mathrm{GL}_1$ — $X_{\mathbb Q}^{\rm ab}$ and Riemann sector — Scaling/dilation, explicit formulas, zeta and $L$-functions** · Q10-001 · MSC2020 11M06 11M26 11M55

Weil explicit formula in a fixed zeta normalization · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38) · [T41](FAMILIES_31_45.md#t41)

| Principle | Spectral comparison |
|---|---|
| Structure | Take h smooth of compact support on ℝ and H(s) = ∫ h(u) exp((s−1/2)u)du |
| Symmetry | Reflection exchanges h(u) and h(−u) under s ↦ 1−s |
| Dimension | The integer m indexes prime powers |
| Classification | Use the completion π^(−s/2) Γ(s/2) ζ(s) |
| Realization | Pair zeros counted with multiplicity against H |

**G** Vary the test function. **T** Unramified character twists weight prime powers. **Cn** A distributional trace need not be an ordinary operator trace. **Sch** Retain the poles and Archimedean term.

**Spectrum.** Distributional. In the zero sum Σρ H(ρ) the finite-prime contribution is −Σₚ Σ_{m≥1}(log p)p^(−m/2)[h(m log p)+h(−m log p)]. Add H(0)+H(1) and the Archimedean logarithmic-derivative term below.

**Loss.** Keeping primitive lengths alone loses repeats, coefficients, poles and the real place. This identity holds unconditionally and by itself does not prove the positivity required for RH. Connes’s global cutoff trace formula would imply both.

**Check.** For support inside (log 3,log 5) only 4 contributes among positive prime powers. Its term is −(log 2)h(log 4)/2, with log 2 rather than log 4 as primitive weight.

### Sources and related records

For SC05 put g(s) = π^(−s/2) Γ(s/2). The Archimedean term is $(2π)^{-1}∫_{ℝ} H(1/2+it)\,[g'/g(1/2+it)+g'/g(1/2-it)]\,dt$, where g'/g denotes the logarithmic derivative evaluated at the displayed arguments.

[Connes, §§III and Appendix II](https://arxiv.org/abs/math/9811068) · Stone, *On one-parameter unitary groups in Hilbert space* · Berry and Keating, *H = xp and the Riemann zeros* · [Bost–Connes states](OBJECTS_20_ARITHMETIC.md#os19) · [Factor types](COVERAGE_MATRIX.md#factor-types).

## SC15

**$\mathrm{GL}_1$ — $X_{\mathbb Q}^{\rm ab}$ and Riemann sector — Scaling/dilation, explicit formulas, zeta and $L$-functions** · Q10-001 · MSC2020 11R42 11M26 11R56

Hecke characters as automorphic representations of GL₁, their L-functions and explicit formulas · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38) · [T23](FAMILIES_16_30.md#t23)

| Principle | Classifier review |
|---|---|
| Structure | GL₁ is the group scheme over ℤ with GL₁(R) = R^× for every commutative ring R. For a number field F the group GL₁(𝔸_F) = 𝔸_F^× is the idele group, and C_F = 𝔸_F^×/F^× is the idele class group. The automorphic representations of GL₁ over F in the sense of [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) are the continuous characters χ: C_F → ℂ^×, the Hecke characters |
| Symmetry | χ ↦ χ⁻¹ together with s ↦ 1−s. The completed function of a unitary χ satisfies Λ(s,χ) = ε(χ)Λ(1−s,χ⁻¹) with a number ε(χ) of absolute value one, the root number of χ |
| Dimension | Let ‖·‖ be the idele norm, which the introduction writes a(g) for F = ℚ. C_F is the product of its compact subgroup of norm one and a copy of ℝ>0. So the characters come in families with one continuous parameter λ, given by χ‖·‖^(iλ) |
| Classification | Every Hecke character is a unitary one times a real power of the norm. Over ℚ the unitary ones are ω‖·‖^(iλ) with ω of finite order. The ω correspond to the primitive Dirichlet characters: the value of ω at the idele with component p at the prime p and 1 elsewhere is the value at p of the Dirichlet character, for p prime to the conductor |
| Realization | Let χ be unitary with conductor 𝔣, and let χ(𝔭) be its value at a uniformizer of a prime 𝔭 that does not divide 𝔣. Then L(s,χ) is the product of (1−χ(𝔭)N𝔭^(−s))⁻¹ over these 𝔭. With the factors at infinity below it gives Λ(s,χ) |

**G** For a finite extension E of F the composition of χ with the norm C_E → C_F is a Hecke character of E. **T** Characters multiply. By class field theory those of finite order correspond to the continuous complex characters of the absolute Galois group of F, as in [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01), and χ(𝔭) is the value at arithmetic Frobenius. **Cn** Translation on L²(C_F) is a unitary representation of C_F, the direct integral of all unitary χ. **Sch** The adele class space of [MA09](OBJECTS_22_SITES.md#ma09) also contains classes of adeles that are not invertible. No such adele lies in GL₁(𝔸_F).

**Factors at infinity.** Put Γ_ℝ(s) = π^(−s/2)Γ(s/2) and Γ_ℂ(s) = 2(2π)^(−s)Γ(s). At a real place v let χ_v(x) = sgn(x)^a abs(x)^(iλ) with a = 0 or 1. The factor is γ_v(s,χ_v) = Γ_ℝ(s+iλ+a). At a complex place let χ_v(z) = (z/abs(z))^k abs(z)^(2iλ) with an integer k. The factor is γ_v(s,χ_v) = Γ_ℂ(s+iλ+abs(k)/2). With the discriminant d of F the completed function is Λ(s,χ) = (abs(d)N𝔣)^(s/2) L(s,χ) ∏γ_v(s,χ_v), the product over all infinite places. It is entire unless χ = ‖·‖^(iλ), and then it has two simple poles, at −iλ and 1−iλ.

**Dirichlet characters.** For F = ℚ and a primitive Dirichlet character χ modulo N > 1 with χ(−1) = (−1)^a the formula below reads Σ_ρ H(ρ) = h(0)log N − Σₚ Σ_{m≥1}(log p)p^(−m/2)[χ(p)ᵐh(m log p)+χ̄(p)ᵐh(−m log p)] + (1/2π)∫H(1/2+it)[g′/g(1/2+it)+g′/g(1/2−it)]dt with g(s) = Γ_ℝ(s+a). The primes dividing N drop out, because χ(p) = 0.

**Other L-functions.** The same contour integral applies to L(s,π) for a unitary cuspidal automorphic representation π of GLₙ. At unramified primes χ(𝔭)ᵐ becomes the sum of the mth powers of the n Satake parameters, and χ⁻¹ becomes the contragredient of π. For n ≥ 2 there are no poles.

**Spectrum.** Distributional. Let h be a smooth function of compact support on ℝ and H(s) = ∫h(u)exp((s−1/2)u)du as in [SC05](CLASSIFIERS_10_SCALING.md#sc05). The sum Σ_ρ H(ρ) over the zeros of Λ(s,χ), counted with multiplicity, is equal to h(0)log(abs(d)N𝔣) − Σ_𝔭 Σ_{m≥1}(log N𝔭)N𝔭^(−m/2)[χ(𝔭)ᵐh(m log N𝔭)+χ(𝔭)^(−m)h(−m log N𝔭)] + Σ_v(1/2π)∫H(1/2+it)[γ_v′/γ_v(1/2+it,χ_v)+γ_v′/γ_v(1/2−it,χ_v⁻¹)]dt. Here 𝔭 runs over the primes that do not divide 𝔣, v over the infinite places and t over ℝ. For χ = ‖·‖^(iλ) add H(−iλ)+H(1−iλ).

**Evidence.** Theorem. Weil, *Sur les « formules explicites » de la théorie des nombres premiers* (1952), for Hecke characters of number fields. Tate, *Fourier analysis in number fields and Hecke’s zeta-functions* (1950, printed in 1967), for the continuation and the functional equation. Iwaniec and Kowalski, *Analytic Number Theory* (2004), Theorem 5.12, for general L-functions.

**Loss.** The formula is an identity of distributions in h. It holds wherever the zeros lie and gives no operator that has them as eigenvalues.

**Check.** Let χ be the character modulo 5 with χ(2) = i. It is odd, since χ(−1) = χ(2)² = −1. If h vanishes outside the interval (0,log 3), the only prime power that contributes is 2, with the term −i(log 2)2^(−1/2)h(log 2). For the reflected function h(−u) the term is +i(log 2)2^(−1/2)h(log 2). A formula with χ(𝔭)ᵐ in both places would give the same term twice. For the character modulo 4 and h supported in (−log 3,log 3) no prime contributes, because χ(2) = 0, and only h(0)log 4 and the term at infinity remain.
