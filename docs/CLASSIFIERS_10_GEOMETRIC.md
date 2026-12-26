# Q10 · Analytic geometric Langlands and Baxter operators

[Coverage](COVERAGE_MATRIX.md#spectral-comparisons) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Start with square-integrable half-densities on a specified stable or very stable bundle locus, including parabolic data when required. A half-density pairs with its conjugate to give an integrable density for an L² section. This is different from choosing an abstract category of twisted D-modules as in [LI06](CLASSIFIERS_07_GEOMETRIC.md#li06).

SC12–SC13 specialize to the PSL₂(ℂ) genus-zero setting of [Ambrosino–Teschner](https://arxiv.org/abs/2510.06991), §§2.1–2.3. Take n > 3 marked points and the paper’s principal-series data jᵣ = −1/2 + i sᵣ with real nonzero sᵣ. Do not silently substitute the separate zero-parameter case from earlier work. SC14 compares a different integrable model.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## SC12

**Analytic geometric Langlands — $\operatorname{Bun}_G(X)$ / suitable open loci — Half-densities, integral Hecke operators, quantum Hitchin Hamiltonians, opers, spectral questions** · Q10-004 · MSC2020 22E57 47B07 14D24

Integral Hecke correspondence and a bounded Baxter family · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32) · [T38](FAMILIES_31_45.md#t38)

| Principle | Spectral comparison |
|---|---|
| Structure | Use the two Hilbert spaces Hᵢ in the punctured-sphere model with indices modulo two |
| Symmetry | A modification at an unmarked y induces H_y from Hᵢ to Hᵢ₊₁ |
| Dimension | A joint eigenspace is finite-dimensional even if Hᵢ is infinite-dimensional |
| Classification | Compose with the paper’s unitary identification K back to Hᵢ |
| Realization | Q_y = K H_y acts on one Hilbert space |

**G** Vary the insertion point away from punctures. **T** The modification type is part of the datum. **Cn** Use the normalized integral operators. **Sch** Keep both projections of the Hecke span.

**Spectrum.** Compact family. In the cited setting the Q_y are commuting compact self-adjoint operators with an orthogonal joint decomposition. Compare [LI07](CLASSIFIERS_07_GEOMETRIC.md#li07) for the earlier parabolic model.

**Loss.** A map between distinct spaces has no intrinsic eigenvalue equation of this form. Dropping K changes the problem.

**Check.** For a unit joint eigenvector ψ with Q_y ψ = χ(y)ψ, unitarity gives ‖H_y ψ‖ = abs(χ(y)). The eigenvalue itself requires the identification.

## SC13

**Analytic geometric Langlands — $\operatorname{Bun}_G(X)$ / suitable open loci — Half-densities, integral Hecke operators, quantum Hitchin Hamiltonians, opers, spectral questions** · Q10-004 · MSC2020 14D24 14H70 22E57

Quantum Hitchin Hamiltonians and real opers · [T17](FAMILIES_16_30.md#t17) · [T18](FAMILIES_16_30.md#t18) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general let X be a smooth projective connected curve over ℂ, K its canonical bundle and D a finite set of marked points. A tame parabolic Higgs bundle is a vector bundle E on X with a filtration of the fiber at each point of D, with weights in [0,1), and a section Φ of End(E) ⊗ K(D) whose residues preserve the filtrations. The parabolic degree is deg E plus all weights with multiplicity, and stability compares its quotient by the rank on Φ-invariant subbundles. Simpson’s correspondence relates the polystable ones of parabolic degree zero to the local systems on X∖D with weighted filtrations at D that are polystable of degree zero. For trivial filtrations this means semisimple. In the wild case there are poles of higher order with fixed irregular parts, and Stokes data join the monodromy (Biquard and Boalch). For D empty this is [MD06](OBJECTS_17_GAUGE.md#md06). On ℙ¹ with n ≥ 4 marked points, rank two and fixed nonscalar residue classes the moduli space has complex dimension 2(n−3), and the n−3 free coefficients of tr Φ² are the classical Hamiltonians, which the table quantizes.

| Principle | Spectral comparison |
|---|---|
| Structure | Use unbounded differential Hamiltonians Hᵣ in the paper’s common eigenproblem |
| Symmetry | Monodromy controls single-valuedness of the paired holomorphic and antiholomorphic solutions |
| Dimension | There are n−3 independent Hamiltonians in the stated model |
| Classification | In a local coordinate set T(y) = Σᵣ [−jᵣ(jᵣ+1)/(y−zᵣ)² + Hᵣ/(y−zᵣ)] over the finite marked points |
| Realization | The differential relation (∂ᵧ² + T(y))Q_y = 0 yields a scalar oper equation on a joint eigenstate |

**G** Fix the allowed singular behavior at punctures. **T** Use dual-group oper data. **Cn** Domain control for Hᵣ is separate from boundedness of Q_y. **Sch** An oper includes extra structure on a local system. For a reductive group an oper on a smooth curve over ℂ is a principal bundle with a flat connection and a reduction to a Borel subgroup that the connection moves in the simple root directions only, with every simple root component nowhere zero. The same data over ℂ((t)) give the opers on a punctured formal disc.

**Spectrum.** Scoped result. Ambrosino–Teschner, Theorem 1, reports one-dimensional joint eigenspaces and a bijection with real opers under those hypotheses. Reality concerns monodromy. The general [Etingof–Frenkel–Kazhdan formulation](https://arxiv.org/abs/1908.09677) is broader. For a smooth projective connected curve over ℂ of genus at least two and a simple simply connected group G Beilinson and Drinfeld quantize the Hitchin map. The global differential operators on a square root of the canonical bundle of Bun_G commute and form the algebra of functions on the space of opers on the curve for the dual group.

**Loss.** A local differential equation alone supplies neither global single-valuedness nor the Hilbert-space norm bound. No all-ranks extension is inferred.

**Check.** For n = 4 one independent Hamiltonian remains. With sᵣ = 1 the fixed double-pole coefficient −jᵣ(jᵣ+1) is 5/4 and the local exponents at zᵣ are 1/2 ± i. The simple-pole terms carry the eigenvalue data.

## SC14

**Analytic geometric Langlands — $\operatorname{Bun}_G(X)$ / suitable open loci — Half-densities, integral Hecke operators, quantum Hitchin Hamiltonians, opers, spectral questions** · Q10-004 · MSC2020 81R12 82B23

Comparison model outside bundle geometry, the twisted spin-1/2 XXX chain · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38) · [T45](FAMILIES_31_45.md#t45)

| Principle | Spectral comparison |
|---|---|
| Structure | Use L sites with a generic nonzero twist in the convention of Bazhanov and collaborators |
| Symmetry | Transfer matrices commute with the Baxter family |
| Dimension | The spin space has dimension 2ᴸ |
| Classification | Use the twist-dressed Q functions of their equation (2.29) |
| Realization | On a common eigenvector t(u)q(u) = (u+i/2)ᴸ q(u−i) + (u−i/2)ᴸ q(u+i) |

**G** Vary the spectral parameter u. **T** Tensor the site spaces. **Cn** The twist and normalization affect the operators. **Sch** Keep the difference equation distinct from the differential equation in SC13.

**Spectrum.** Comparison. This TQ relation constrains eigenvalues of a finite chain. A common name for Q is insufficient to identify the two operator families. In general a Baxter operator of a quantum integrable system is a family Q(u) that commutes with itself and with the transfer matrices at all parameters and solves a linear difference or differential equation in u with the transfer matrices as coefficients. For spin chains it is a difference equation. For the Gaudin and quantum Hitchin systems it is a differential equation, as for the Q_y of [SC12](CLASSIFIERS_10_GEOMETRIC.md#sc12) and [SC13](CLASSIFIERS_10_GEOMETRIC.md#sc13). For a 𝔤𝔩ₙ spin chain the equation has order n and its coefficients are the transfer matrices of the exterior powers.

**Loss.** Dividing by q(u) at its zeros loses the cancellation condition. A zero-twist limit needs separate analysis.

**Check.** If q(u₀) = 0 with finite t(u₀), the two shifted terms must sum to zero. This follows from the undivided equation without assuming the root is simple.

### Sources and related records

[Analytic correspondence for complex curves](https://arxiv.org/abs/1908.09677) · Beilinson and Drinfeld, *Quantization of Hitchin’s integrable system and Hecke eigensheaves* · Krichever, Lipan, Wiegmann and Zabrodin, *Quantum integrable models and discrete classical Hirota equations* (1997) · Beilinson and Drinfeld, *Opers* (2005) · [A general framework for the analytic Langlands correspondence](https://arxiv.org/abs/2311.03743) · [Hecke operators over local fields](https://arxiv.org/abs/2103.01509) · [Parabolic PGL₂](https://arxiv.org/abs/2106.05243) · [Separation of variables, equations (2.7)–(2.10) and Theorem 1](https://arxiv.org/abs/2510.06991) · [A Shortcut to the Q-Operator, equation (2.29)](https://arxiv.org/abs/1005.3261).
