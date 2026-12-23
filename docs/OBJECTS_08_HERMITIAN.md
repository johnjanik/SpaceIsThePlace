# N07–N12 · Hermitian and special unitary structures

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

N-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## N07

**almost Hermitian** · O08-007 · MSC2020 53B35 32Q60

Almost Hermitian manifolds · [T17](FAMILIES_16_30.md#t17) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | Choose J as in N01 and a Riemannian metric g with g(JX,JY)=g(X,Y). Compare by J-preserving isometries |
| Symmetry | Unitary frame group U(m) |
| Dimension | Real 2m |
| Classification | The pair determines the fundamental two-form ω(X,Y)=g(JX,Y). Neither integrability nor closure is imposed |
| Realization | Forgetting g gives N01 and keeping ω gives N04 |

**G** Tangent pairs test compatibility. **T** Unitary frames give Hermitian tensor bundles. **Cn** The metric gives an L² pairing on compactly supported forms. **Sch** J defines pointwise form types.

**Check.** On ℂ² take g=exp(x₁) times the Euclidean metric and standard J. The induced form has nonzero derivative from the second coordinate plane. Even integrable J does not force Kähler geometry.

## N08

**Kähler** · O08-008 · MSC2020 32Q15 53C55

Kähler manifolds · [T17](FAMILIES_16_30.md#t17) · [T18](FAMILIES_16_30.md#t18) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | N07 with integrable J and dω=0. Use holomorphic isometries |
| Symmetry | Holonomy contained in U(m) |
| Dimension | Complex m, real 2m |
| Classification | Equivalently ∇J=0 for the Levi-Civita connection |
| Realization | Forgetting to a symplectic manifold loses the chosen compatible complex structure |

**G** Holomorphic curves pull back the Kähler form. **T** Parallel transport respects complex tensor types. **Cn** Compact examples admit the Hodge Laplacian. **Sch** Holomorphic forms have a Dolbeault resolution.

**Check.** Any Hermitian metric on a Riemann surface is Kähler since three-forms vanish. The conformal rescaling in N07 shows this argument fails in complex dimension two.

## N09

**almost hyper-Hermitian** · O08-009 · MSC2020 53C26 53C10

Almost hyper-Hermitian manifolds · [T22](FAMILIES_16_30.md#t22) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | A Riemannian metric and an ordered orthogonal triple I,J,K satisfying I²=J²=K²=IJK=−Id. Isomorphisms preserve the triple and metric |
| Symmetry | Adapted frames have group Sp(m) |
| Dimension | Real 4m |
| Classification | A global ordered triple is stronger data than a local quaternionic span. Parallelism remains a separate test |
| Realization | Every unit combination aI+bJ+cK gives an N07 structure |

**G** Tangent vectors test quaternionic identities. **T** Adapted frames give quaternionic tensor bundles. **Cn** No quantization chosen. **Sch** The ordered endomorphisms define global sections.

**Check.** On flat ℍ rotate J,K by a smooth nonconstant angle while keeping I fixed. The identities survive pointwise but the rotated pair has nonzero covariant derivative somewhere.

## N10

**hyperkähler** · O08-010 · MSC2020 53C26 53C29

Hyperkähler manifolds · [T22](FAMILIES_16_30.md#t22) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | N09 with all three endomorphisms parallel for the Levi-Civita connection. Use triple-preserving isometries |
| Symmetry | Holonomy contained in Sp(m) |
| Dimension | Real 4m and complex 2m for each selected complex structure |
| Classification | Preserving the ordered triple is stricter than preserving its span |
| Realization | The sphere of unit combinations gives Kähler structures. For I the other two forms combine to a holomorphic symplectic form |

**G** The sphere parametrizes choices on the same metric. **T** Parallel tensors restrict holonomy. **Cn** The metric defines Laplacians on forms. **Sch** Each complex choice gives a holomorphic structure sheaf.

**Check.** A flat quaternionic torus of real dimension eight has complex dimension four and trivial holonomy. It satisfies this metric convention but is not an irreducible holomorphic symplectic fourfold.

## N11

**Calabi--Yau** · O08-011 · MSC2020 32Q25 53C29

Calabi–Yau metric with chosen volume form · [T17](FAMILIES_16_30.md#t17) · [T22](FAMILIES_16_30.md#t22)

| Principle | Model under review |
|---|---|
| Structure | Compact connected Kähler manifold with a normalized parallel nowhere-zero holomorphic top form. Use holomorphic isometries preserving that form |
| Symmetry | Holonomy lies in SU(m). Equality requires further tests |
| Dimension | Complex m and real 2m |
| Classification | This metric convention allows reduced holonomy. A trivialization of the canonical bundle alone does not select the metric |
| Realization | A parallel volume form gives a torsion-free SU(m) structure and Ricci-flat metric |

**G** The form evaluates on complex frames. **T** The volume tensor reduces U(m) to SU(m). **Cn** A Dirac operator requires spin data. **Sch** The volume form trivializes the canonical sheaf.

**Check.** A flat complex torus qualifies with its constant volume form. A smooth quintic hypersurface in ℂP⁴ has complex dimension three and trivial canonical bundle by adjunction. Yau’s theorem supplies a Ricci-flat representative in each Kähler class. A complex fourfold instead lies on the real eight-dimensional floor.

## N12

**nearly Kähler** · O08-012 · MSC2020 53C15 53C55

Nearly Kähler manifolds · [T17](FAMILIES_16_30.md#t17) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | An N07 pair satisfying (∇ₓJ)X=0 for every X with the Levi-Civita connection. Compare by J-preserving isometry |
| Symmetry | Pointwise unitary frame changes preserve the defining tensors |
| Dimension | Even real dimension. The standard strict sphere example has dimension six |
| Classification | Kähler examples satisfy the equation. Strict here means ∇ₓJ is nonzero for every nonzero X |
| Realization | Polarization makes (∇ₓJ)Y skew in X,Y. Its metric contraction with a third vector is a three-form |

**G** Geodesics test parallel transport of J applied to their velocity. **T** The derivative tensor measures failure of parallelism. **Cn** No operator reconstruction asserted. **Sch** The defining equation is local.

**Check.** For the unit S⁶ in imaginary octonions set Jₓv=x×v. The covariant derivative (∇ᵤJ)v is the tangent projection of u×v. It vanishes at v=u. For unit u and unit v orthogonal to u and Ju it has norm one, ruling out Kähler parallelism.

**Evidence.** See Huybrechts, *Complex Geometry*, on Kähler identities and adjunction, Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation, I*, Gray, *Nearly Kähler manifolds*, and Joyce, *Riemannian Holonomy Groups and Calibrated Geometry*. Compare [N13](OBJECTS_08_HOLONOMY.md#n13) for a parallel quaternionic span without a chosen triple.
