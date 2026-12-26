# Q09 · Crossed products, observers and entropy

[Coverage](COVERAGE_MATRIX.md#factor-types) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

FT08 is an operator-algebra theorem. FT09–FT11 describe applications under different physical assumptions. Treat the choices of region, state, large-N limit, gravitational constraints and accessible observables as part of the model. A local type III algebra can occur in continuum field theory without a gravitational horizon. A finite-N global algebra of all bounded operators is type I even when local algebras are not.

| Operation | Input | Output | Required choice or condition |
|---|---|---|---|
| Modular crossed product | III₁ factor M | II∞ core C | Faithful normal semifinite weight, modular action |
| Compression | II∞ factor C | II₁ factor eCe | Nonzero projection e of finite trace |
| Dual crossed product | Core with its dual action | M ⊗̄ B(L²(ℝ)) | Retain the full dual action |
| Entropy evaluation | Density in a semifinite algebra | Real number when integrable | State and trace normalization |

The first two operations can be composed mathematically. Comparing two gravitational models requires a separate physical argument.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## FT08

**$\mathrm{II}_\infty$ — No minimal projections; faithful normal semifinite trace with infinite unit trace** · Q09-003 · MSC2020 46L55 46L36

Continuous core of a III₁ factor with separable predual · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

| Principle | Factor review |
|---|---|
| Structure | Cross M by the modular action of a faithful normal state φ |
| Symmetry | Use the dual action θ on C |
| Dimension | The core trace takes extended nonnegative real values on projections |
| Classification | Scalar center of C follows from the III₁ subtype |
| Realization | Takesaki duality recovers a stabilization after crossing again |

**G** Compare choices of state by cocycles. **T** Stabilization uses the spatial tensor product. **Cn** Use θₛ with τ after θₛ equal to exp(−s) times τ. **Sch** Keep C together with θ.

**Criterion.** Core theorem. The continuous core is a II∞ factor. This uses the modular action and [FT07](CLASSIFIERS_09_MODULAR.md#ft07), beyond merely having an action of ℝ. Crossed products by locally compact groups are defined in [OS24](OBJECTS_20_FACTORS.md#os24), and the core for weights and other algebras in [OS16](OBJECTS_20_FACTORS.md#os16).

**Loss.** The bare semifinite algebra omits the specified dual action needed for the return construction.

**Check.** If τ(e) = 1 then τ(θ_{log 2}(e)) = 1/2. The unit is fixed by θ, so it cannot have finite positive trace.

## FT09

**$\mathrm{II}_1$ — No minimal projections; normalized finite faithful trace** · Q09-002 · MSC2020 46L60 81T20 83F05

Observer-dressed algebra in the de Sitter static-patch model of Chandrasekaran, Longo, Penington and Witten · [T36](FAMILIES_31_45.md#t36) · [T14](FAMILIES_01_15.md#t14)

**Range.** In general M is a factor of type III₁ of observables in a region, with a KMS state at inverse temperature β for a one-parameter group with generator H. For the static patch, defined in [SX70](SUPPLEMENTAL_09_GRAVITY.md#sx70), this is the translation of time with β = 2πℓ. An observer adds an energy q and a clock variable conjugate to it, and gravity imposes the constraint H+q = 0. The operators that commute with H+q form the crossed product of M by the group, a factor of type II∞ as in [FT08](CLASSIFIERS_09_GRAVITY.md#ft08). The condition q ≥ 0 cuts it down by a projection Π. The trace weights q with β exp(−βq) dq, and the integral over q ≥ 0 is 1, so Π has finite trace and the algebra has type II₁. Models of closed universes use other clocks. For inflation driven by a scalar field Chen and Penington obtain factors of type II, and Kudler-Flam, Leutheusser and Satishchandran find no state of largest entropy, which excludes type II₁, since there the trace is such a state. Witten proposes the Hartle–Hawking state as a universal state of largest entropy. The table keeps the patch.

| Principle | Factor review |
|---|---|
| Structure | Include the observer and the gravitational constraint |
| Symmetry | Retain observables compatible with the constraint |
| Dimension | Trace of the compressed unit can be normalized to one |
| Classification | The positive observer-energy restriction selects a finite corner in the construction |
| Realization | Use the model’s semiclassical regime |

**G** Vary the specified observer data. **T** A tensor product alone does not impose the constraint. **Cn** Use the corner trace from [FT03](CLASSIFIERS_09_SEMIFINITE.md#ft03). **Sch** Track the changed unit.

**Criterion.** Observer model. The resulting II₁ assignment uses the dressed algebra and finite projection. A static-patch region by itself does not determine this type.

**Loss.** Dropping the observer constraint changes the algebra being classified.

**Check.** If e has finite positive trace then τₑ(e) = τ(e)/τ(e) = 1. Every nonzero subprojection of e still admits a proper nonzero subprojection, so this is a diffuse finite factor.

## FT10

**$\mathrm{II}_\infty$ — No minimal projections; faithful normal semifinite trace with infinite unit trace** · Q09-003 · MSC2020 83C40 81T35 46L60

Asymptotic energy and large-N algebras in two AdS/CFT constructions · [T36](FAMILIES_31_45.md#t36) · [T14](FAMILIES_01_15.md#t14) · [T41](FAMILIES_31_45.md#t41)

| Principle | Factor review |
|---|---|
| Structure | Distinguish the canonical thermal setting from a microcanonical band |
| Symmetry | Boundary time translations have a generator whose energy origin requires a convention |
| Dimension | N is the gauge-theory parameter and the energy window has its own scale |
| Classification | Witten studies corrections to the emergent III₁ description of Leutheusser and Liu, while Chandrasekaran, Penington and Witten construct a microcanonical II∞ algebra at large N |
| Realization | In the latter setup H_L and H_R are the Hamiltonians of the left and right boundary theory, and h_R = H_R − E₀ corresponds to renormalized right ADM energy in the boundary dictionary. The energy of each end is defined in [SX71](SUPPLEMENTAL_09_GRAVITY.md#sx71) |

**G** Specify the energy window. **T** Keep left and right actions distinct. **Cn** An unbounded generator may be affiliated with the algebra. **Sch** Specify which limit defines the observables.

**Criterion.** Large-N model. The two routes to II∞ use different ensembles and limiting assumptions. Neither assigns a universal type to every finite-N theory.

**Loss.** Energy shifts disappear from conjugation on observables but affect the numerical labels of energies.

**Check.** For a scalar a the unitaries generated by H and H−a differ by a scalar phase. Their adjoint actions agree. This observation alone does not construct a large-N limit.

## FT11

**$\mathrm{II}_\infty$ — No minimal projections; faithful normal semifinite trace with infinite unit trace** · Q09-003 · MSC2020 83C57 83C47 46L60

Entropy comparison for a semiclassical black hole in the microcanonical large-N model · [T36](FAMILIES_31_45.md#t36) · [T14](FAMILIES_01_15.md#t14)

**Range.** In general σ is a compact spacelike surface of codimension two that divides a Cauchy surface of a spacetime of dimension D ≥ 3, and R is one of the two sides. The generalized entropy is S_gen(σ) = A(σ)/(4G_N)+S_bulk(R), where S_bulk(R) is the von Neumann entropy of the quantum fields in R. S_bulk diverges with a cutoff ε like A(σ)/ε^(D−2). This is absorbed in 1/G_N, terms of lower order in similar constants, and the sum is defined in an expansion for small G_N up to a constant that is the same for all states. For a stationary black hole [SX72](SUPPLEMENTAL_09_GRAVITY.md#sx72) defines the first term. If σ moves to the future on an event horizon and R is the outside, S_gen does not decrease, conjectured by Bekenstein and proved by Wall for semiclassical fields. Surfaces at which S_gen is stationary are the quantum extremal surfaces of Engelhardt and Wall. If gravity makes the algebra of R one of type II, its entropy is expected to equal S_gen up to a constant. This is shown for several horizons and for compact R under a conjecture on states. The table keeps the bifurcation surface.

| Principle | Factor review |
|---|---|
| Structure | Choose a faithful normal semifinite trace τ and positive density ρ with τ(ρ) = 1 |
| Symmetry | Rescaling the trace requires inverse rescaling of the density |
| Dimension | The scale of τ fixes projection traces and the zero of entropy together, since the density p/τ(p) has entropy log τ(p). Spacetime dimension does not enter |
| Classification | Compare algebraic entropy with generalized entropy at the bifurcation surface in the cited model |
| Realization | In natural units the leading Bekenstein–Hawking term is A/(4G_N) and the generalized expression includes bulk entropy with compatible renormalization |

**G** Fix the surface and regime. **T** Bulk and boundary identifications require a dictionary. **Cn** Use functional calculus for −τ(ρ log ρ) when integrable. **Sch** Keep the normalization attached to the state description.

**Criterion.** Entropy comparison. The semiclassical match permits an additive convention. The factor classification alone supplies no area operator or universal entropy identity.

**Loss.** Changing the trace scale can move the absolute entropy of the same state. Entropy differences under a common rescaling cancel the shift.

**Check.** With τ′ = cτ and ρ′ = ρ/c for c positive, τ′(ρ′x) = τ(ρx) and S′ = S + log c. A doubling adds log 2, even though the normal state is unchanged.

### Sources and related records

[Earlier modular checks](OBJECTS_20_FACTORS.md#os16) · [Witten, Gravity and the Crossed Product](https://arxiv.org/abs/2112.12828) · [An Algebra of Observables for de Sitter Space](https://arxiv.org/abs/2206.10780) · [Large N algebras and generalized entropy](https://arxiv.org/abs/2209.10454) · [Q08 holography](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) · Takesaki, *Duality for crossed products and the structure of von Neumann algebras of type III*, Acta Mathematica 131 (1973), 249–310 · Leutheusser and Liu, [Causal connectability between quantum systems and the black hole interior in holographic duality](https://arxiv.org/abs/2110.05497) (2021) and [Emergent times in holographic duality](https://arxiv.org/abs/2112.12156) (2021) · Bekenstein, *Generalized second law of thermodynamics in black-hole physics* (1974) · Wall, [A proof of the generalized second law for rapidly changing fields and arbitrary horizon slices](https://arxiv.org/abs/1105.3445) (2012) · Engelhardt and Wall, [Quantum extremal surfaces: holographic entanglement entropy beyond the classical regime](https://arxiv.org/abs/1408.3203) (2015) · Jensen, Sorce and Speranza, [Generalized entropy for general subregions in quantum gravity](https://arxiv.org/abs/2306.01837) (2023) · Kudler-Flam, Leutheusser and Satishchandran, [Generalized black hole entropy is von Neumann entropy](https://arxiv.org/abs/2309.15897) (2023) and [Algebraic observational cosmology](https://arxiv.org/abs/2406.01669) (2024) · Witten, [A background-independent algebra in quantum gravity](https://arxiv.org/abs/2308.03663) (2023) · Chen and Penington, [A clock is just a way to tell the time: gravitational algebras in cosmological spacetimes](https://arxiv.org/abs/2406.02116) (2024).
