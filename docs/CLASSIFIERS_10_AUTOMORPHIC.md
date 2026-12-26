# Q10 · Modular and adelic spectra

[Coverage](COVERAGE_MATRIX.md#spectral-comparisons) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Use the weight-zero level-one modular orbifold for SC06–SC08. Its effective group is PSL₂(ℤ). Keep the manuscript’s GL₂ heading as the automorphic context. The archimedean Laplace parameter r, a finite-place Hecke eigenvalue aₚ and the complex variable s of an L-function play different roles. SC09–SC11 explain where these operations persist for reductive groups.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## SC06

**$\mathrm{GL}_2$ — $\mathrm{SL}_2(\mathbb Z)\backslash\mathbb H^2$ — Hyperbolic Laplacian, Maass forms ($\lambda=1/4+r^2$), Hecke operators with normalization, Satake parameters, Selberg trace formula** · Q10-002 · MSC2020 11F72 11F37 58J50

Weight-zero hyperbolic Laplacian · [T13](FAMILIES_01_15.md#t13) · [T23](FAMILIES_16_30.md#t23) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Take invariant L² functions with measure dx dy/y² on the modular quotient |
| Symmetry | Use the nonnegative Δ = −y²(∂ₓ²+∂ᵧ²) |
| Dimension | The quotient has real dimension two and finite area |
| Classification | Use the self-adjoint realization from the closure of the energy form on smooth compactly supported orbifold functions |
| Realization | Separate constants, Maass cusp forms and the Eisenstein integral |

**G** Vary the spectral parameter on the unitary line. **T** The Casimir element of [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) acts here as −Δ for the invariant form that gives the metric (dx²+dy²)/y². Its eigenvalue supplies archimedean data. **Cn** Use spectral projections rather than counting generalized eigenfunctions as L² vectors. **Sch** Distinguish cusp decay from moderate growth. A Maass form of weight zero is a smooth function on ℍ that is invariant under the group, an eigenfunction of Δ and of moderate growth at the cusps. For weight k and a unitary character χ of a subgroup of finite index in SL₂(ℤ) the invariance becomes f(γz) = χ(γ)((cz+d)/abs(cz+d))ᵏ f(z), with (c,d) the lower row of γ, and Δ becomes −y²(∂ₓ²+∂ᵧ²)+iky∂ₓ.

**Spectrum.** Mixed. Discrete eigenvalues coexist with a continuous part starting at 1/4. Write λ = s(1−s) = 1/4+r² for s = 1/2+ir. A λ below 1/4 requires imaginary r.

**Loss.** The same Laplace value can label different spectral contributions. A single λ need not determine the finite-prime eigenvalues.

**Check.** The constant is square-integrable because the area is finite. Its eigenvalue zero corresponds to r = ±i/2. It is not cuspidal.

## SC07

**$\mathrm{GL}_2$ — $\mathrm{SL}_2(\mathbb Z)\backslash\mathbb H^2$ — Hyperbolic Laplacian, Maass forms ($\lambda=1/4+r^2$), Hecke operators with normalization, Satake parameters, Selberg trace formula** · Q10-002 · MSC2020 11F25 11F37 11F66

Normalized spherical Hecke operators at level one · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general let f = Σaₙexp(2πinz) be a cusp form of weight k ≥ 1 for Γ₀(N) with a character ψ modulo N, ψ(−1) = (−1)ᵏ. For a prime p not dividing N the Hecke operator Tₚ replaces the coefficient aₙ by a_{pn}+ψ(p)p^(k−1)a_{n/p}, where a_{n/p} = 0 if p does not divide n. For p dividing N it replaces aₙ by a_{pn}. A newform of level N is a joint eigenform with a₁ = 1 that is orthogonal to all g(dz) with g a cusp form of a level M < N and dM dividing N. Its Hecke polynomial at p is X²−aₚX+ψ(p)p^(k−1). The coefficients are algebraic integers in a number field, so it can be reduced modulo every prime λ of this field. If p divides neither N nor the residue characteristic of λ, it is the characteristic polynomial of arithmetic Frobenius at p on the λ-adic representation of f and of geometric Frobenius on its dual. [SX14](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx14) compares reductions for two forms. Division of the roots by p^((k−1)/2) gives αₚ and βₚ in unitary normalization with αₚβₚ = ψ(p). The table takes weight zero and level one, where Tₚ is normalized in this way from the start.

| Principle | Spectral comparison |
|---|---|
| Structure | Define Tₚf(z) = p^(−1/2)[f(pz)+Σ_{b=0}^{p−1} f((z+b)/p)] |
| Symmetry | Double-coset inversion and the trivial central character give self-adjointness here |
| Dimension | There are p+1 summands, independent of the surface dimension |
| Classification | The commuting operators preserve the cuspidal space and commute with Δ. The rule TₘTₙ = Σ T_{mn/d²} over the common divisors d of m and n, with T₁ = 1, extends them to every n. On holomorphic forms of weight k and level one the classical Tₙ divided by n^((k−1)/2) obeys the same rule. On an eigenform with a₁ = 1 its eigenvalue is the nth coefficient divided by n^((k−1)/2) |
| Realization | For a joint eigenform write Tₚf = aₚ f |

**G** Vary unramified primes. **T** The standard dual representation has two Satake eigenvalues. **Cn** Use the hyperbolic L² inner product. **Sch** Keep the normalization with the Hecke correspondence.

**Spectrum.** Spherical. In unitary normalization with trivial central character, αₚ+βₚ = aₚ and αₚβₚ = 1. The inverse local factor is 1−aₚp^(−s)+p^(−2s).

**Loss.** The unordered pair forgets a basis. Self-adjointness alone does not imply that both Satake roots have absolute value one.

**Check.** The constant gives aₚ = (p+1)/√p and roots √p and 1/√p. At p = 2 the eigenvalue exceeds two. This tests normalization outside the cuspidal spectrum.

## SC08

**$\mathrm{GL}_2$ — $\mathrm{SL}_2(\mathbb Z)\backslash\mathbb H^2$ — Hyperbolic Laplacian, Maass forms ($\lambda=1/4+r^2$), Hecke operators with normalization, Satake parameters, Selberg trace formula** · Q10-002 · MSC2020 11F72 11M36

Selberg comparison for the noncompact modular orbifold · [T13](FAMILIES_01_15.md#t13) · [T41](FAMILIES_31_45.md#t41) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Use an even admissible spectral test h, for example the Fourier transform of a smooth even compactly supported function g |
| Symmetry | Group conjugacy organizes orbital contributions |
| Dimension | Iterate number and geodesic length are separate labels |
| Classification | For primitive hyperbolic P use length ℓ(P) = 2 arcosh(abs(tr P)/2) |
| Realization | The hyperbolic contribution uses ℓ(P) g(kℓ(P))/(2 sinh(kℓ(P)/2)) per positive iterate in the conjugacy-class convention |

**G** Vary matched tests with g(u) = (2π)⁻¹∫h(r)exp(−iru)dr. **T** No arithmetic coefficient representation is implicit. **Cn** Retain the continuous scattering contribution. **Sch** Compare the compact model [LC17](CLASSIFIERS_06_SPECTRAL.md#lc17).

**Spectrum.** Regularized. The modular formula includes identity, elliptic, hyperbolic and parabolic contributions with Eisenstein scattering on the spectral side. Placement of correction terms depends on convention. With φ(s) = √π Γ(s−1/2)ζ(2s−1)/(Γ(s)ζ(2s)), the eigenvalues 1/4+rⱼ² with r₀ = i/2 for the constant, and ψ = Γ′/Γ it reads Σ h(rⱼ) − (1/4π)∫h(r)(φ′/φ)(1/2+ir)dr = (1/12)∫h(r)r tanh(πr)dr + (1/8)∫h(r)/cosh(πr)dr + (1/(3√3))∫h(r)cosh(πr/3)/cosh(πr)dr + Σ ℓ(P)g(kℓ(P))/(2 sinh(kℓ(P)/2)) + h(0)/2 − g(0)log 2 − (1/2π)∫h(r)ψ(1+ir)dr, with integrals over ℝ and the sum over primitive hyperbolic classes P and k ≥ 1. For a discrete subgroup of PSL₂(ℝ) with quotient of finite area A, κ cusps and scattering matrix Φ(s) the identity keeps its form with φ = det Φ. The integral with tanh gets the factor A/4π in place of 1/12. The next two integrals give way to one term Σ (4m sin(πl/m))⁻¹∫h(r)cosh(π(1−2l/m)r)/cosh(πr)dr over 0 < l < m for each conjugacy class of maximal elliptic subgroups of order m. The term h(0)/2 becomes (h(0)/4)tr(1−Φ(1/2)), and the last two terms get the factor κ.

**Loss.** The primitive and repeated orbit pattern resembles [SC05](CLASSIFIERS_10_SCALING.md#sc05). The orbit weights, real-place terms and spectral spaces differ.

**Check.** The determinant-one matrix with rows (2,1) and (1,1) has trace 3. Its square has trace 7 and double the length, since cosh(2 arcosh(3/2)) = 7/2.

## SC09

**General $G$ — $G(\mathbb Q)\backslash G(\mathbb A)/K$ — Invariant differential/Casimir operators, Hecke algebra $\mathcal H(G,K)$, automorphic representations and $L$-parameters** · Q10-003 · MSC2020 22E55 11F70 11F72

Automorphic right regular representation for connected reductive G over ℚ · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | A connected reductive group over ℚ is a connected linear algebraic group whose base change to ℚ̄ has no nontrivial connected normal unipotent subgroup. For a group over a number field take its restriction of scalars. Use L² on G(ℚ) ∖ G(𝔸) with the split central direction removed or a fixed unitary central character and norm modulo center |
| Symmetry | Impose compact level K by right invariance when compatible. In general K = K∞K_f with K_f compact open in G(𝔸_f) and K∞ a closed subgroup of G(ℝ) that is compact, or compact modulo the center. For GL₂, the group of invertible two by two matrices, K∞ = SO(2)ℝ>0 and K_f = GL₂(ℤ̂) give the modular quotient SL₂(ℤ)∖ℍ of [SC06](CLASSIFIERS_10_AUTOMORPHIC.md#sc06). Characters of SO(2) give the weights and smaller K_f the levels |
| Dimension | Real symmetric-space dimension does not count representation multiplicities |
| Classification | Separate discrete cuspidal and residual pieces from continuous induction. An automorphic form is a smooth function on G(ℚ) ∖ G(𝔸) of moderate growth that is finite under a maximal compact subgroup of G(𝔸) and under the center of the enveloping algebra. The group G(𝔸_f), the Lie algebra of G(ℝ) and the real part of that compact subgroup act on the space of these forms. An automorphic representation is an irreducible subquotient of this module, and a cuspidal one is an irreducible subquotient of the submodule of cuspidal forms. A form φ is cuspidal if for every proper parabolic subgroup over ℚ, with unipotent radical N, and for every g the integral of φ(ng) over n in N(ℚ) ∖ N(𝔸) vanishes |
| Realization | The enveloping algebra center acts on smooth K-finite vectors by infinitesimal characters on irreducible constituents |

**G** Vary level and central character. **T** Keep the local factors of a representation. **Cn** Use the right regular action before taking fixed vectors. **Sch** Distinguish a direct integral from a sum.

**Spectrum.** Automorphic. For a fixed invariant bilinear form the Casimir acts on an irreducible constituent by a scalar, which inequivalent constituents can share. General invariant operators need domains and a separate adjoint analysis. For a nondegenerate form the Casimir element is Σ XᵢXⁱ for dual bases of the Lie algebra of G(ℝ), and it lies in the center of the enveloping algebra. Let K∞ be maximal compact and the form positive definite on the orthogonal complement of the Lie algebra of K∞. Then the Casimir element acts on functions on G(ℝ)/K∞ as the Laplace–Beltrami operator div grad of the metric given by the form. The differential operators on G(ℝ)/K∞ that commute with G(ℝ) come from the K∞-invariant elements of the enveloping algebra, acting from the right.

**Loss.** K-fixed vectors can vanish. A fixed-vector space need not carry the full right G(𝔸) action. The space of double cosets of [U21](OBJECTS_12_QUOTIENTS.md#u21) forgets stabilizers, which the stack of [U24](OBJECTS_12_QUOTIENTS.md#u24) keeps.

**Check.** For GL₁ over ℚ the norm gives a positive real direction on the idèle class group. A constant has divergent norm there before removing that direction. No noninvertible adèle enters this quotient.

## SC10

**General $G$ — $G(\mathbb Q)\backslash G(\mathbb A)/K$ — Invariant differential/Casimir operators, Hecke algebra $\mathcal H(G,K)$, automorphic representations and $L$-parameters** · Q10-003 · MSC2020 22E50 11F70 20C08

Local convolution at a finite place · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

| Principle | Spectral comparison |
|---|---|
| Structure | Let H = G(ℚₚ) for split reductive G with compact open Kₚ and Haar volume of Kₚ one |
| Symmetry | Bi-invariant compactly supported functions act on the Kₚ-fixed vectors of a smooth representation of H, class (d) in [W11](OBJECTS_11_DUALITY.md#w11), and of a unitary one, class (c) |
| Dimension | Level controls the fixed-vector multiplicity |
| Classification | Use (f∗g)(x) = ∫ f(y)g(y⁻¹x)dy |
| Realization | In a unitary representation the adjoint uses f*(x) = conjugate(f(x⁻¹)) |

**G** Compare different levels. **T** At hyperspecial level use normalized Satake. **Cn** Unimodularity gives the displayed involution. **Sch** Track the convolution unit.

**Spectrum.** Local. At hyperspecial level the spherical algebra is commutative and a character determines a semisimple dual conjugacy class. Other levels can give noncommutative algebras. The same definition serves every reductive G over ℚₚ with every compact open Kₚ, and G(𝔸_f) with every compact open K_f. For a product K_f = ∏ Kₚ the algebra of G(𝔸_f) is the restricted tensor product of the algebras at the primes with respect to their units. A complete ℋ(G,K) has a further factor at infinity, the convolution algebra of the distributions on G(ℝ) that are supported on a maximal compact subgroup and finite under it.

**Loss.** The spherical class alone does not describe ramified inertia or monodromy. See [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04).

**Check.** For GL₁ and Kₚ = ℤₚ× the indicator of pKₚ has adjoint the indicator of p⁻¹Kₚ. Their convolution is the indicator of Kₚ. Commutativity alone does not make the first operator self-adjoint.

## SC11

**General $G$ — $G(\mathbb Q)\backslash G(\mathbb A)/K$ — Invariant differential/Casimir operators, Hecke algebra $\mathcal H(G,K)$, automorphic representations and $L$-parameters** · Q10-003 · MSC2020 11F66 11F70 20G05

Unramified L-factors and candidate transfers · [T27](FAMILIES_16_30.md#t27) · [T23](FAMILIES_16_30.md#t23) · [T45](FAMILIES_31_45.md#t45)

| Principle | Spectral comparison |
|---|---|
| Structure | Fix unitary Satake normalization and unramified GLₘ and GLₙ classes A and B |
| Symmetry | Conjugation leaves characteristic polynomials invariant |
| Dimension | The tensor representation has dimension mn |
| Classification | Apply a dual-group representation before forming a determinant. A local L-parameter of G over a local field F is an admissible homomorphism from W_F × SL₂(ℂ), or from W_F alone if F is Archimedean, to the L-group, up to conjugation by the dual group. Here W_ℂ = ℂ× and W_ℝ is generated by ℂ× and an element j with j² = −1 and jzj⁻¹ = z̄. The unramified ones are trivial on inertia and on SL₂ and are determined by the image of Frobenius. A global parameter would need the conjectural Langlands group of ℚ. Admissible means that the map is continuous, commutes with the projections to the Galois group, is algebraic on SL₂(ℂ) and sends W_F to semisimple elements. If G is not quasisplit, the image may lie in the L-group of a parabolic subgroup only if G has a parabolic subgroup of this type over F. For GLₙ the pair (r,N) of [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) is r(w) = φ(w, diag(‖w‖^(1/2), ‖w‖^(−1/2))) and N = dφ(E₁₂). See LI04 for W_F and [PH34](CLASSIFIERS_08_CORRESPONDENCES.md#ph34) for the L-group |
| Realization | The Rankin–Selberg inverse local factor is det(I−p^(−s) A⊗B) |

**G** Work prime by prime away from ramification. **T** In characteristic zero the Schur functor of a partition λ of d sends V to the space of S_d-maps from the Specht module of λ to V^⊗d and a linear map f to composition with f^⊗d. The partitions (d) and (1,…,1) give the symmetric and exterior powers. Applied to a Galois representation it gives another one. **Cn** Parameter matrices are separate from Hilbert operators. **Sch** Keep the candidate transfer and its provenance.

**Spectrum.** Local. Eigenvalues of the tensor class are pairwise products. This algebraic operation alone gives no global automorphic lift for arbitrary groups or functors. The Rankin–Selberg convolution L(s,π×π′) of unitary cuspidal automorphic representations of GLₘ and GLₙ ([SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09)) is the product over all places of local factors. At ramified finite places integrals of Jacquet, Piatetski-Shapiro and Shalika define the factor, and at an Archimedean place it is the Γ-factor of the tensor product of the two L-parameters. The product continues meromorphically with a functional equation that relates s to 1−s and both representations to their contragredients. At s = 1 it has a pole exactly if π′ is the contragredient of π.

**Twisted converse theorem.** For n = 1 these are the twists by characters. Booker recovers a newform from them without fixing root numbers. Let k ≥ 2, let ξ be a Dirichlet character modulo N with ξ(−1) = (−1)ᵏ, and let λₙ be complex numbers with λₙ = O(√n). Suppose that Σλₙn^(−s) is the product of (1−λₚp^(−s)+ξ(p)p^(−2s))⁻¹ over all primes p, where ξ(p) = 0 if p divides N, and that λₚ = ξ(p)·conjugate(λₚ) for the other p. For a primitive Dirichlet character χ of conductor q prime to N put Λ_χ(s) = Γ_ℂ(s+(k−1)/2) Σλₙχ(n)n^(−s), with Γ_ℂ as in [SC15](CLASSIFIERS_10_SCALING.md#sc15). Suppose that for all these χ the function Λ_χ continues meromorphically to ℂ and Λ_χ(s) = ε_χ(Nq²)^(1/2−s)·conjugate(Λ_χ(1−conjugate(s))) for some number ε_χ, and that for trivial χ the product of Λ_χ with some polynomial other than 0 is entire of finite order. Then Σλₙn^((k−1)/2)exp(2πinz) is a newform of weight k and level N with character ξ, as defined in [SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07). The Euler factors at the primes dividing N are needed for this. If g is a newform of weight 2 and level 11, then g(z)+2g(2z) satisfies all the other conditions with N = 22 and is no newform. Weil’s theorem in [SX13](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx13) prescribes the numbers ε_χ.

**Loss.** An unramified calculation leaves ramified factors, analytic continuation and global existence to separate results.

**Check.** For eigenvalues α,β the tensor square has α², αβ twice and β². The symmetric square contains one αβ and the exterior square accounts for the other.

### Sources and related records

Iwaniec, *Spectral Methods of Automorphic Forms* · Hejhal, *The Selberg Trace Formula for PSL(2,ℝ)*, volume II · Satake, *Theory of spherical functions on reductive algebraic groups over p-adic fields* · Godement and Jacquet, *Zeta Functions of Simple Algebras* · Borel and Jacquet, *Automorphic forms and automorphic representations* (1979) · Borel, *Automorphic L-functions* (1979) · Bump, *Automorphic Forms and Representations* (1997) · Helgason, *Groups and Geometric Analysis* · Flath, *Decomposition of representations into tensor products* (1979) · Fulton and Harris, *Representation Theory* · Cogdell, Kim and Murty, *Lectures on Automorphic L-functions* (2004) · Jacquet, Piatetski-Shapiro and Shalika, *Rankin–Selberg Convolutions* · Langlands, *On the Functional Equations Satisfied by Eisenstein Series* (1976), and Mœglin and Waldspurger, *Spectral Decomposition and Eisenstein Series* (1995), for the cuspidal, residual and continuous parts in SC09 · Booker, [A converse theorem without root numbers](https://arxiv.org/abs/1703.01834) (2019), for SC11 · Diamond and Shurman, *A First Course in Modular Forms* (2005), for newforms in SC07 · [Geometric Satake](CLASSIFIERS_06_GEOMETRY.md#lc07).
