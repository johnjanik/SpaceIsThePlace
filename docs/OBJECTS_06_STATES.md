# I11, I12 and I14 · Quantum states and Gibbs equilibrium

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

I-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## I11

**spaces of quantum states** · O06-011 · MSC2020 81P16 46L30

Finite-dimensional quantum state spaces · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37)

| Principle | Model under review |
|---|---|
| Structure | Density matrices ρ ≥ 0 of trace one on ℂᵈ. Arrows are completely positive trace-preserving linear maps on matrix algebras acting on states, the channels of [PH11](CLASSIFIERS_08_QUANTUM.md#ph11) |
| Symmetry | Unitary conjugation preserves the spectrum |
| Dimension | Hilbert dimension d, full state space affine real dimension d²−1, pure-state manifold ℂP^(d−1) of real dimension 2d−2 |
| Classification | Unordered eigenvalues classify unitary orbits. The entire matrix is needed for a state in a fixed basis |
| Realization | Restriction to a chosen diagonal algebra yields a classical probability vector |

**G** Expectations of all Hermitian matrices determine ρ by trace pairing. **T** Tensor products compose systems. Joint states need not be products. **Cn** A ↦ Tr(ρA) is a positive normalized functional on M_d(ℂ). **Sch** Partial trace gives marginals. No sheaf reconstruction from marginals is assumed.

**Check.** For a qubit, the pure state of the vector (1,1)/√2 and the maximally mixed state both have diagonal (1/2,1/2). The matrix exchanging basis vectors has respective expectations 1 and 0. A single measurement basis loses coherence.

## I12

**Gibbs states** · O06-012 · MSC2020 82B05 94A17

Classical finite Gibbs laws · [T12](FAMILIES_01_15.md#t12) · [T40](FAMILIES_31_45.md#t40)

| Principle | Model under review |
|---|---|
| Structure | On n labelled outcomes with real energies Eᵢ and fixed β > 0 use pᵢ=exp(−βEᵢ)/Z, with Z the sum of the weights. Transport energies by relabelling |
| Symmetry | Permutations within equal-energy levels preserve the law |
| Dimension | At fixed β varying energies gives n−1 independent probability coordinates. At fixed energies the temperature family has dimension at most one |
| Classification | At fixed β equal labelled laws determine energies up to a common additive constant by log ratios |
| Realization | With H the Shannon entropy in nats, as in [I13](OBJECTS_06_INFORMATION.md#i13), the law uniquely minimizes mean energy minus H/β. The excess functional at q is D(q∥p)/β |

**G** Varying β tests energy fluctuations through the second derivative of log Z. **T** Independent noninteracting systems multiply partition functions. **Cn** A diagonal Hamiltonian gives the commuting instance of I14. **Sch** Marginalization over hidden outcomes sums Gibbs weights.

**Check.** For energies 0 and Δ the excited-to-ground ratio is exp(−βΔ) when Δ>0. Shifting both levels by c multiplies Z by exp(−βc) and preserves the ratio and law.

## I14

**Gibbs states** · O06-012 · MSC2020 82B10 46L55

Finite matrix Gibbs states and KMS condition · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37)

| Principle | Model under review |
|---|---|
| Structure | For self-adjoint H on ℂᵈ use ρ=exp(−βH)/Tr(exp(−βH)) at β > 0. Observable dynamics are αₜ(A)=exp(itH)A exp(−itH). Use unitary changes of basis |
| Symmetry | Unitaries commuting with H fix the state |
| Dimension | At fixed β the family over all H is the full-rank locus of real dimension d²−1 |
| Classification | At fixed β a faithful state determines H up to a scalar identity shift by taking the matrix logarithm |
| Realization | For φ(A)=Tr(ρA) the KMS identity in this convention is φ(A α(iβ)(B))=φ(BA), with complex time iβ. It holds for every matrix by cyclicity |

**G** Matrix units test all pairs by linearity. **T** Noninteracting Hamiltonians on tensor factors yield product states. **Cn** The state and dynamics refer to the full matrix algebra. General infinite systems need an algebraic KMS formulation. **Sch** No comparison with arithmetic coefficient categories established.

**Check.** At imaginary time α(iβ)(B)=ρBρ⁻¹. Cyclicity turns Tr(ρAρBρ⁻¹) into Tr(AρB)=φ(BA). A rank-one pure state for d>1 cannot arise at finite β from a finite Hamiltonian.

**Evidence.** See Nielsen–Chuang, *Quantum Computation and Quantum Information*, §2.4 for density operators and partial trace and §8.2 for completely positive trace-preserving maps, and Bratteli–Robinson, *Operator Algebras and Quantum Statistical Mechanics* II, §5.3. I14 verifies a finite-dimensional identity. The arithmetic Bost–Connes system and its KMS states are treated in [OS11](OBJECTS_20_ARITHMETIC.md#os11) and [OS19](OBJECTS_20_ARITHMETIC.md#os19).
