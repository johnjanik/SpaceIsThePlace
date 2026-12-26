# X10 · Spectra, unitary groups and the xp model

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Claude, 2026-12-26. Human review pending. Lean unassessed.

Hilbert spaces are complex, and inner products are linear in the second variable. An operator has a dense domain. Two operators are equal if they have the same domain and the same values. An operator is self-adjoint if it equals its adjoint, domain included.

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX50

**continuous spectrum** · X10-021 · MSC2020 47A10 47B25 47B15

Spectral theorem and the parts of the spectrum of a self-adjoint operator · [T42](FAMILIES_31_45.md#t42) · [T38](FAMILIES_31_45.md#t38)

| Principle | Supplemental review |
|---|---|
| Structure | Let A be a self-adjoint operator on a Hilbert space H. There is exactly one projection-valued measure E on the Borel sets of ℝ with A = ∫λ dE(λ). The domain of A consists of the v with ∫λ² dμ_v < ∞, where μ_v(B) = ⟨v,E(B)v⟩. The spectrum σ(A) is the support of E |
| Symmetry | H is the orthogonal sum of closed subspaces H_pp, H_ac and H_sc. A vector v lies in one of them if μ_v is a sum of point masses, is absolutely continuous, or is singular without point masses. Bounded operators that commute with all E(B) preserve the three subspaces |
| Dimension | For separable H the measure class of E and the multiplicity function on ℝ with values 0, 1, 2, … and ∞ determine A up to unitary equivalence |
| Classification | The *continuous spectrum* of A is the spectrum of A on H_c = H_ac ⊕ H_sc. The spectrum of A on H_pp is the closure of the set of eigenvalues. The union of the two is σ(A), and they can overlap |
| Realization | A is unitarily equivalent to multiplication by a real measurable function f on a space L²(M,μ). There E(B) is multiplication by the indicator function of f⁻¹(B) |

**G** The continuous spectrum of a direct sum of operators is the closure of the union of their continuous spectra. **T** Finitely many self-adjoint operators whose spectral projections commute have a joint measure E on ℝⁿ, and the same definitions apply to it. **Cn** Projection-valued measures on ℝ are the same as nondegenerate representations of C₀(ℝ), by φ ↦ φ(A) = ∫φ dE. Here φ(A) = 0 holds exactly if φ vanishes on σ(A). **Sch** The parts are unstable in families. For every self-adjoint A on a separable H there are self-adjoint Hilbert–Schmidt operators T of arbitrarily small norm such that A+T has an orthonormal basis of eigenvectors. A self-adjoint trace class perturbation leaves A on H_ac unchanged up to unitary equivalence.

**Neighboring notions.** Four notions are in use under this name or close to it.

(a) The spectrum of A on H_c, the definition above.

(b) The points of σ(A) that are no eigenvalues. Many textbooks give the name continuous spectrum to this set. For such a λ the operator A−λ is injective, and its range is dense and not closed.

(c) The essential spectrum, the set of all λ such that E(U) has infinite rank for every neighborhood U of λ. It is σ(A) without the isolated eigenvalues of finite multiplicity.

(d) For a unitary representation of a group on H, the orthogonal complement of the closed sum of all irreducible subrepresentations. This is a subspace and no set of numbers. For the group exp(itA) of [SX51](SUPPLEMENTAL_10_SPECTRA.md#sx51) it is H_c. [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) speaks of the continuous part in this sense. For the operator Δ of [SC06](CLASSIFIERS_10_AUTOMORPHIC.md#sc06) the set (a) is the half-line from 1/4 to ∞.

The sets (a) and (b) are contained in (c). No two of the three agree in general:

| Operator | (a) | (b) | (c) |
|---|---|---|---|
| diagonal, with the rational numbers of [0,1] as eigenvalues | empty | the irrational numbers of [0,1] | [0,1] |
| multiplication by x on L²([0,1],dx), plus the eigenvalue 1/2 on ℂ | [0,1] | [0,1] without 1/2 | [0,1] |
| 0 on a space of infinite dimension | empty | empty | {0} |

**Evidence.** Theorem. von Neumann, *Allgemeine Eigenwerttheorie Hermitescher Funktionaloperatoren* (1930), for the spectral measure of an unbounded operator. Reed and Simon, *Functional Analysis* (1980), chapters VII and VIII, for the three parts and the definition (a). Kato, *Perturbation Theory for Linear Operators* (1966), chapter X, for the two statements on perturbations.

**Loss.** The set σ(A) does not determine the parts. Multiplication by x on L²([0,1],μ) has the spectrum [0,1] if μ is Lebesgue measure, and also if μ is the distribution of a random number whose binary digits are independent and equal to 1 with probability 1/3. The first operator has H = H_ac and the second H = H_sc. The diagonal operator of the table has the same spectrum and H = H_pp.

**Check.** Let μ be the Cantor measure on [0,1]. After n steps its mass lies on 2ⁿ intervals of mass 2⁻ⁿ and length 3⁻ⁿ. So no point has positive mass, and the support of μ, the Cantor set, has length lim (2/3)ⁿ = 0. Multiplication by x on L²(μ) therefore has H = H_sc, and its continuous spectrum is the Cantor set. A definition that admits only absolutely continuous measures would give the empty set here. The coefficients cₙ = ∫exp(2πinx)dμ satisfy c₃ₙ = cₙ and c₁ ≈ 0.371, so they do not tend to 0, as the coefficients of every absolutely continuous measure do.

## SX51

**Stone theorem** · X10-026 · MSC2020 47D03 47B25 22D10

Stone’s theorem on one-parameter unitary groups and self-adjoint operators · [T41](FAMILIES_31_45.md#t41) · [T38](FAMILIES_31_45.md#t38)

| Principle | Supplemental review |
|---|---|
| Structure | A strongly continuous one-parameter unitary group on a Hilbert space H is a family of unitary operators Uₜ for t ∈ ℝ with U_(s+t) = U_sUₜ such that t ↦ Uₜv is continuous for every v ∈ H |
| Symmetry | Let A and A′ be the generators of two such groups on H and H′. A unitary map W: H → H′ satisfies WUₜ = U′ₜW for all t if and only if WA = A′W, where W maps one domain onto the other |
| Dimension | One real parameter. A strongly continuous unitary representation of ℝⁿ has n generators, and their spectral projections commute |
| Classification | Stone’s theorem. The map that sends A to the group exp(itA) is a bijection from the self-adjoint operators on H to the strongly continuous one-parameter unitary groups on H |
| Realization | The generator of the group is Av = lim (Uₜv−v)/(it) for t → 0. Its domain consists of all v for which this limit exists. Conversely Uₜ = ∫exp(itλ) dE(λ) with the spectral measure E of A in [SX50](SUPPLEMENTAL_10_SPECTRA.md#sx50) |

**G** If a closed subspace is invariant under all Uₜ, so is its orthogonal complement, and A is the orthogonal sum of the generators on the two. **T** The group Uₜ ⊗ U′ₜ on H ⊗ H′ is generated by the closure of A⊗1+1⊗A′ on the algebraic tensor product of the two domains. **Cn** These groups are the same as the nondegenerate representations of the group C∗-algebra of ℝ, which the Fourier transform identifies with C₀(ℝ). **Sch** For a locally compact abelian group in place of ℝ the strongly continuous unitary representations correspond to projection-valued measures on the dual group.

**Continuity.** Weak continuity is enough, because ‖Uₜv−v‖² = 2‖v‖²−2Re⟨v,Uₜv⟩. For separable H it is enough that all functions ⟨v,Uₜw⟩ are measurable. For other H this fails. On ℓ²(ℝ) the operators with Uₜδₓ = δ_(x+t) form a group. Every ⟨v,Uₜw⟩ vanishes for all but countably many t, and ‖Uₜδ₀−δ₀‖² = 2 for t ≠ 0. The map t ↦ Uₜ is continuous in the operator norm if and only if A is bounded.

**Conventions.** In quantum mechanics Uₜ = exp(−itĤ/ℏ) with the Hamiltonian Ĥ, so A = −Ĥ/ℏ. In the theory of semigroups iA is called the generator.

**Domains.** Let 𝒟 be a dense subspace of the domain of A with Uₜ𝒟 ⊂ 𝒟 for all t. Then A is the closure of its restriction to 𝒟, so the values on 𝒟 determine A. A symmetric operator gives a group only after the choice of a self-adjoint extension. It can have none, one or many.

**Several generators.** exp(isA) and exp(itB) commute for all s and t if and only if the spectral projections of A and B commute. It is not enough that A and B preserve a common dense domain, satisfy AB = BA on it and are essentially self-adjoint there. Nelson gave an example in which the groups do not commute.

**Evidence.** Theorem. Stone, *Linear transformations in Hilbert space, III* (1930) and *On one-parameter unitary groups in Hilbert space* (1932), for the bijection. von Neumann, *Über einen Satz von Herrn M. H. Stone* (1932), for measurable groups. Reed and Simon, *Functional Analysis* (1980), sections VIII.4, VIII.5 and VIII.10, for invariant domains, Nelson’s example and tensor products.

**Loss.** A formula for A without a domain does not determine the group, see the Check. The spectrum of A does not determine the group up to unitary equivalence, because it forgets the measure class and the multiplicities.

**Check.** Take −i d/dx on the smooth functions with compact support. On L²(ℝ) its closure is self-adjoint and (Uₜf)(x) = f(x+t). On L²(0,∞) it has no self-adjoint extension. The equation −iu′ = iu has the square-integrable solution exp(−x), and the solutions of −iu′ = −iu are the multiples of exp(x). On L²(0,1) the self-adjoint extensions are given by f(1) = exp(iθ)f(0) for real θ, with the eigenvalues θ+2πk for integers k. So one formula gives one group on the line, none on the half-line and a circle of groups on the interval.

## SX52

**Berry–Keating xp** · X10-024 · MSC2020 81Q50 11M26 81Q20

The Berry–Keating Hamiltonian xp, its quantization and the mean count of zeros · [T18](FAMILIES_16_30.md#t18) · [T38](FAMILIES_31_45.md#t38) · [T41](FAMILIES_31_45.md#t41)

| Principle | Supplemental review |
|---|---|
| Structure | The classical Hamiltonian is the function xp on the phase space ℝ² with position x and momentum p. Its flow is x(t) = eᵗx(0), p(t) = e⁻ᵗp(0) |
| Symmetry | The flow commutes with (x,p) ↦ (−x,−p). Time reversal (x,p) ↦ (x,−p) changes the sign of xp, so it is no symmetry of the system |
| Dimension | One degree of freedom. In semiclassical counting one state takes the area 2πℏ of phase space |
| Classification | For E ≠ 0 the hyperbola xp = E consists of two orbits. For E = 0 the orbits are the origin and the four open half-axes. The origin is the only periodic orbit |
| Realization | The symmetric ordering of xp is the operator −iℏ(x d/dx+1/2). On L²(ℝ₊,dx) it is ℏD with the operator D of [SC01](CLASSIFIERS_10_SCALING.md#sc01), so its spectrum is ℝ, absolutely continuous and without eigenvalues. On L²(ℝ) the even and the odd functions give two copies of it |

**G** The canonical map (x,p) ↦ (ax,p/a) changes the cutoffs ℓₓ and ℓₚ below into aℓₓ and ℓₚ/a. Only the product ℓₓℓₚ enters the count. **T** For the zeros of the L-function of a primitive Dirichlet character modulo N the leading terms of the mean count come from ℓₓℓₚ = 2πℏ/N. **Cn** The flow does not preserve the region cut out by ℓₓ and ℓₚ. The region defines neither a subspace of L²(ℝ₊) nor an operator on it. **Sch** No prime number enters the model. In [SC03](CLASSIFIERS_10_SCALING.md#sc03) the primes enter through the adeles.

**The count.** Berry and Keating restrict phase space to x ≥ ℓₓ and p ≥ ℓₚ with ℓₓℓₚ = 2πℏ. The part with xp ≤ E has the area E log(E/2πℏ)−E+2πℏ. With E = ℏT and one state for each area 2πℏ this gives (T/2π)(log(T/2π)−1)+1 states. A Maslov phase adds −1/8, so the constant becomes 7/8. The number N(T) of zeros of ζ with imaginary part between 0 and T satisfies the Riemann–von Mangoldt formula N(T) = (T/2π)(log(T/2π)−1)+7/8+S(T)+O(1/T), where πS(T) is the argument of ζ(1/2+iT). The model has the mean number of zeros below T as its number of states below E = ℏT.

**Primes and orbits.** The Euler product gives formally S(T) = −(1/π)Σₚ Σ_{m≥1} sin(mT log p)/(m p^(m/2)). This has the form of a sum over periodic orbits with the primitive periods log p. The flow of xp has no such orbits. What the analogy lacks is a system with these orbits and a self-adjoint operator that belongs to it.

**Variants.** Sierra and Rodríguez-Laguna take x(p+ℓₚ²/p) on the half-line x ≥ ℓₓ. An orbit that returns to x = ℓₓ with momentum p goes on with ℓₚ²/p. So all orbits are periodic, and the semiclassical spectrum has the same mean count. Connes bounds x and p from above, by abs(x) ≤ Λ and abs(p) ≤ 2πΛ with ℏ = 1. In the quadrant with x ≥ 0 and p ≥ 0 the number of states with xp ≤ E is then (E/2π)·2 log Λ−(E/2π)(log(E/2π)−1). The mean number of zeros appears with a minus sign, as states missing from a continuous spectrum. This leads to the absorption spectrum of [SC03](CLASSIFIERS_10_SCALING.md#sc03).

**Evidence.** Construction. Berry and Keating, *H = xp and the Riemann zeros* and *The Riemann zeros and eigenvalue asymptotics* (both 1999), for the flow, the operator, the cutoff and the count. Connes, [Trace formula in noncommutative geometry and the zeros of the Riemann zeta function](https://arxiv.org/abs/math/9811068) (1999), for the bounds from above. Sierra and Rodríguez-Laguna, [The H = xp model revisited and the Riemann zeros](https://arxiv.org/abs/1102.5356) (2011). Titchmarsh, *The Theory of the Riemann Zeta-Function* (1986), chapter IX, for N(T).

**Loss.** The comparison concerns mean values. The exact position of the zeros lies in S(T), about which the model says nothing, and no state, orbit or operator is attached to a single zero.

**Check.** At T = 100 the count with the constant 7/8 is 29.00. ζ has exactly 29 zeros with imaginary part between 0 and 100, the last at 98.83, and the next one is at 101.32. The average of N(T) minus the count over T from 10 to 100 is 0.001 with the constant 7/8 and −0.124 with the constant 1. The cutoff ℓₓℓₚ = ℏ would give 57.5 states below T = 100.
