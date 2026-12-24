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

**Criterion.** Core theorem. The continuous core is a II∞ factor. This uses the modular action and [FT07](CLASSIFIERS_09_MODULAR.md#ft07), beyond merely having an action of ℝ.

**Loss.** The bare semifinite algebra omits the specified dual action needed for the return construction.

**Check.** If τ(e) = 1 then τ(θ_{log 2}(e)) = 1/2. The unit is fixed by θ, so it cannot have finite positive trace.

## FT09

**$\mathrm{II}_1$ — No minimal projections; normalized finite faithful trace** · Q09-002 · MSC2020 46L60 81T20 83F05

Observer-dressed algebra in the de Sitter static-patch model of Chandrasekaran, Longo, Penington and Witten · [T36](FAMILIES_31_45.md#t36) · [T14](FAMILIES_01_15.md#t14)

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
| Classification | Witten studies corrections to an emergent III₁ description, while Chandrasekaran, Penington and Witten construct a microcanonical II∞ algebra at large N |
| Realization | In the latter setup h_R = H_R − E₀ corresponds to renormalized right ADM energy in the boundary dictionary |

**G** Specify the energy window. **T** Keep left and right actions distinct. **Cn** An unbounded generator may be affiliated with the algebra. **Sch** Specify which limit defines the observables.

**Criterion.** Large-N model. The two routes to II∞ use different ensembles and limiting assumptions. Neither assigns a universal type to every finite-N theory.

**Loss.** Energy shifts disappear from conjugation on observables but affect the numerical labels of energies.

**Check.** For a scalar a the unitaries generated by H and H−a differ by a scalar phase. Their adjoint actions agree. This observation alone does not construct a large-N limit.

## FT11

**$\mathrm{II}_\infty$ — No minimal projections; faithful normal semifinite trace with infinite unit trace** · Q09-003 · MSC2020 83C57 83C47 46L60

Entropy comparison for a semiclassical black hole in the microcanonical large-N model · [T36](FAMILIES_31_45.md#t36) · [T14](FAMILIES_01_15.md#t14)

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

[Earlier modular checks](OBJECTS_20_FACTORS.md#os16) · [Witten, Gravity and the Crossed Product](https://arxiv.org/abs/2112.12828) · [An Algebra of Observables for de Sitter Space](https://arxiv.org/abs/2206.10780) · [Large N algebras and generalized entropy](https://arxiv.org/abs/2209.10454) · [Q08 holography](CLASSIFIERS_08_CORRESPONDENCES.md#ph33).
