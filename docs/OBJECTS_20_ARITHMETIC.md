# O20 · Bost–Connes dynamics and the adèle class space

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

OS-IDs distinguish models of O20 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Three questions guide this comparison. Which observable algebra carries time evolution? Which state selects a factor? Where does a prime have a periodic scaling orbit? The answers require different data.

## OS11

**Bost--Connes system** · O20-011 · MSC2020 46L55 11M55 11R56

Rational Bost–Connes C∗-dynamical system · [T27](FAMILIES_16_30.md#t27) · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | On the finite adèles A_f use positive rationals acting by multiplication. In C₀(A_f) ⋊ ℚ₊× take the full corner cut out by e, the indicator of the profinite integers Ẑ |
| Symmetry | Time fixes functions and multiplies the implementing u_r by exp(it log r). Finite integral units act by multiplication on A_f and commute with rational scaling |
| Dimension | Time is one real parameter. The unit space Ẑ has covering dimension zero |
| Classification | Keep the corner and its time evolution together. Clearing denominators shows the rational translates of Ẑ cover A_f, giving fullness |
| Realization | For n ≥ 1 put μₙ=e uₙ e. Its range projection is the indicator of nẐ |

**G** A unit w in Ẑ× selects a representation on positive integer basis vectors δₖ with f acting by f(kw) and μₙ sending δₖ to δₙₖ. **T** Products μₘμₙ=μₘₙ encode the multiplicative semigroup. **Cn** The Hamiltonian Hδₖ=(log k)δₖ implements time by conjugation with exp(itH). **Sch** The full corner gives Morita equivalence with the finite-adèle crossed product.

**Check.** The energy difference from k to pk is log p. For real β>1 the trace of exp(−βH) equals Σ k^(−β)=ζ(β). By contrast Σ (1+log² k)^(−s/2) diverges for every positive s. The thermal threshold is not a finite spectral dimension for H.

## OS19

**Bost--Connes system** · O20-011 · MSC2020 46L30 46L36 82B26 11M55

Equilibrium states and their GNS factors over ℚ · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Fix inverse temperature β>0 and evolution α of OS11. For analytic observables require φ(ab)=φ(b α_{iβ}(a)), where the imaginary time is i times β |
| Symmetry | The unit group Ẑ× permutes the extremal low-temperature states, where u takes the state with index w to the state with index uw. It is identified with the abelian Galois group by letting u act as ζ ↦ ζᵘ on roots of unity, the inverse of its image under the reciprocity map of [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) |
| Dimension | The temperature threshold β=1 is a phase boundary. Factor type belongs to the represented weak closure |
| Classification | For 0<β≤1 there is one KMS state and its GNS factor is III₁. For β>1 extremal states indexed by Ẑ× give I∞ factors |
| Realization | For β>1 take the normalized Gibbs trace in the representation indexed by w. General equilibrium states integrate the extremal ones |

**G** For a continuous diagonal f the extremal expectation is Σ k^(−β) f(kw) divided by ζ(β). **T** On the arithmetic subalgebra, the ℚ-span of all μₙe(r)μₘ* with r rational and e(r)(z)=exp(2πirz) on Ẑ, the extremal limit states for β → ∞ have Galois equivariant values in ℚᵃᵇ once reciprocity is normalized. At β=2 this fails. **Cn** With σₜ(x)=ρ^(it)xρ^(−it) the faithful Gibbs density gives σₜ=α_(−βt) in the represented factor. **Sch** Apply [OS17](OBJECTS_20_ALGEBRAS.md#os17) before assigning type and [OS16](OBJECTS_20_FACTORS.md#os16) before comparing cores.

**Check.** Inserting μₙ and its adjoint into the KMS relation gives φ(μₙμₙ*)=n^(−β) since μₙ*μₙ=e. At β=1 the Gibbs series diverges while the KMS state exists.

## OS20

**Bost--Connes system** · O20-011 · MSC2020 11R56 11M55 46L55

From the finite-adèle action to the Riemann sector · [T27](FAMILIES_16_30.md#t27) · [T41](FAMILIES_31_45.md#t41) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | On the nonzero real-coordinate locus of ℚ× ∖ (ℝ × A_f), choose the positive sign. The remaining action is (t,a) ↦ (t+log r,ra) for r positive rational, using t=log of the positive coordinate |
| Symmetry | Translation in t commutes with this diagonal action. Passing to the Riemann sector further divides by Ẑ× on the finite coordinate |
| Dimension | A prime orbit below is a real circle of period log p. This measures an orbit, with no dimension assigned to the total quotient |
| Classification | OS11 uses the finite action reduced to Ẑ. Restoring real logarithmic position uses its cocycle r ↦ log r. This chart excludes the real-zero locus |
| Realization | Take aₚ with zero p-component and 1 elsewhere. It is a noninvertible adèle coordinate, excluded by an idèle-only model |

**G** Test a period by solving the stabilizer equation at every finite place. **T** No Frobenius representation is supplied by a positive real period. **Cn** The same logarithmic cocycle supplies the phases of OS11 and the real translation in the diagonal action. **Sch** Retain action groupoids before taking orbit sets to track the stabilizer calculation.

**Check.** Modulo finite units, r aₚ agrees with aₚ precisely if vₗ(r)=0 for every prime l different from p. Thus r=pᵐ and the orbit is ℝ/(log p)ℤ. Before dividing by units, equality at any one nonzero component forces r=1.

**Worked comparison at p=2.** The shift doubles the integer label, the Hamiltonian increment is log 2, and at β=2 the range projection has mass 1/4. In the unit quotient the return time is log 2. These calculations use the same rational number in different constructions. Neither the Gibbs weight nor the period determines a Frobenius operator on a coefficient object.

**Scope for the absolute project.** The adèle class space includes the real-zero locus and noninvertible adèles. A proposed comparison with an absolute shtuka must still specify coefficients, local modification data and specialization maps. See [AM16](OBJECTS_18_SHTUKAS.md#am16) for the local moduli target. This record asserts no absolute reconstruction theorem.

**References.** Bost and Connes, *Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory*, Laca and Raeburn, [The ideal structure of the Hecke C∗-algebra of Bost and Connes](https://arxiv.org/abs/math/9911134), Laca, Larsen and Neshveyev, [On Bost–Connes type systems for number fields](https://arxiv.org/abs/0710.3452), Neshveyev, [Von Neumann algebras arising from Bost–Connes type systems](https://arxiv.org/abs/0907.1456), and Connes and Consani, [Knots, Primes and the adèle class space](https://arxiv.org/abs/2401.08401).
