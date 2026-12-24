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

**G** Vary the spectral parameter on the unitary line. **T** The Casimir supplies archimedean data. **Cn** Use spectral projections rather than counting generalized eigenfunctions as L² vectors. **Sch** Distinguish cusp decay from moderate growth.

**Spectrum.** Mixed. Discrete eigenvalues coexist with a continuous part starting at 1/4. Write λ = s(1−s) = 1/4+r² for s = 1/2+ir. A λ below 1/4 requires imaginary r.

**Loss.** The same Laplace value can label different spectral contributions. A single λ need not determine the finite-prime eigenvalues.

**Check.** The constant is square-integrable because the area is finite. Its eigenvalue zero corresponds to r = ±i/2. It is not cuspidal.

## SC07

**$\mathrm{GL}_2$ — $\mathrm{SL}_2(\mathbb Z)\backslash\mathbb H^2$ — Hyperbolic Laplacian, Maass forms ($\lambda=1/4+r^2$), Hecke operators with normalization, Satake parameters, Selberg trace formula** · Q10-002 · MSC2020 11F25 11F37 11F66

Normalized spherical Hecke operators at level one · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Define Tₚf(z) = p^(−1/2)[f(pz)+Σ_{b=0}^{p−1} f((z+b)/p)] |
| Symmetry | Double-coset inversion and the trivial central character give self-adjointness here |
| Dimension | There are p+1 summands, independent of the surface dimension |
| Classification | The commuting operators preserve the cuspidal space and commute with Δ |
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

**Spectrum.** Regularized. The modular formula includes identity, elliptic, hyperbolic and parabolic contributions with Eisenstein scattering on the spectral side. Placement of correction terms depends on convention.

**Loss.** The primitive and repeated orbit pattern resembles [SC05](CLASSIFIERS_10_SCALING.md#sc05). The orbit weights, real-place terms and spectral spaces differ.

**Check.** The determinant-one matrix with rows (2,1) and (1,1) has trace 3. Its square has trace 7 and double the length, since cosh(2 arcosh(3/2)) = 7/2.

## SC09

**General $G$ — $G(\mathbb Q)\backslash G(\mathbb A)/K$ — Invariant differential/Casimir operators, Hecke algebra $\mathcal H(G,K)$, automorphic representations and $L$-parameters** · Q10-003 · MSC2020 22E55 11F70 11F72

Automorphic right regular representation for connected reductive G over ℚ · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Use L² on G(ℚ) ∖ G(𝔸) with the split central direction removed or a fixed unitary central character and norm modulo center |
| Symmetry | Impose compact level K by right invariance when compatible |
| Dimension | Real symmetric-space dimension does not count representation multiplicities |
| Classification | Separate discrete cuspidal and residual pieces from continuous induction |
| Realization | The enveloping algebra center acts on smooth K-finite vectors by infinitesimal characters on irreducible constituents |

**G** Vary level and central character. **T** Keep the local factors of a representation. **Cn** Use the right regular action before taking fixed vectors. **Sch** Distinguish a direct integral from a sum.

**Spectrum.** Automorphic. For a fixed invariant bilinear form the Casimir acts on an irreducible constituent by a scalar, which inequivalent constituents can share. General invariant operators need domains and a separate adjoint analysis.

**Loss.** K-fixed vectors can vanish. A fixed-vector space need not carry the full right G(𝔸) action.

**Check.** For GL₁ over ℚ the norm gives a positive real direction on the idèle class group. A constant has divergent norm there before removing that direction. No noninvertible adèle enters this quotient.

## SC10

**General $G$ — $G(\mathbb Q)\backslash G(\mathbb A)/K$ — Invariant differential/Casimir operators, Hecke algebra $\mathcal H(G,K)$, automorphic representations and $L$-parameters** · Q10-003 · MSC2020 22E50 11F70 20C08

Local convolution at a finite place · [T23](FAMILIES_16_30.md#t23) · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

| Principle | Spectral comparison |
|---|---|
| Structure | Let H = G(ℚₚ) for split reductive G with compact open Kₚ and Haar volume of Kₚ one |
| Symmetry | Bi-invariant compactly supported functions act on Kₚ-fixed vectors |
| Dimension | Level controls the fixed-vector multiplicity |
| Classification | Use (f∗g)(x) = ∫ f(y)g(y⁻¹x)dy |
| Realization | In a unitary representation the adjoint uses f*(x) = conjugate(f(x⁻¹)) |

**G** Compare different levels. **T** At hyperspecial level use normalized Satake. **Cn** Unimodularity gives the displayed involution. **Sch** Track the convolution unit.

**Spectrum.** Local. At hyperspecial level the spherical algebra is commutative and a character determines a semisimple dual conjugacy class. Other levels can give noncommutative algebras.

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
| Classification | Apply a dual-group representation before forming a determinant |
| Realization | The Rankin–Selberg inverse local factor is det(I−p^(−s) A⊗B) |

**G** Work prime by prime away from ramification. **T** Schur functors include symmetric and exterior powers. **Cn** Parameter matrices are separate from Hilbert operators. **Sch** Keep the candidate transfer and its provenance.

**Spectrum.** Local. Eigenvalues of the tensor class are pairwise products. This algebraic operation alone gives no global automorphic lift for arbitrary groups or functors.

**Loss.** An unramified calculation leaves ramified factors, analytic continuation and global existence to separate results.

**Check.** For eigenvalues α,β the tensor square has α², αβ twice and β². The symmetric square contains one αβ and the exterior square accounts for the other.

### Sources and related records

Iwaniec, *Spectral Methods of Automorphic Forms* · Hejhal, *The Selberg Trace Formula for PSL(2,ℝ)*, volume II · Satake, *Theory of spherical functions on reductive algebraic groups over p-adic fields* · Godement and Jacquet, *Zeta Functions of Simple Algebras* · Jacquet, Piatetski-Shapiro and Shalika, *Rankin–Selberg Convolutions* · [Geometric Satake](CLASSIFIERS_06_GEOMETRY.md#lc07).
