# N07–N12 and N29 · Hermitian and special unitary structures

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

**Check.** A flat quaternionic torus of real dimension eight has complex dimension four and trivial holonomy. It satisfies this metric convention but is not an irreducible holomorphic symplectic fourfold as in [MD16](OBJECTS_17_POLARIZED.md#md16).

## N11

**Calabi--Yau** · O08-011 · MSC2020 32Q25 53C29

Calabi–Yau metric with chosen volume form · [T17](FAMILIES_16_30.md#t17) · [T22](FAMILIES_16_30.md#t22)

**Range.** The name covers five conditions on a compact connected complex manifold X of dimension m that admits a Kähler metric: c₁(X)=0 in H²(X,ℝ), c₁(X)=0 in H²(X,ℤ), trivial canonical bundle, trivial canonical bundle with Hⁱ(X,𝒪_X)=0 for 0<i<m, and a Kähler metric with holonomy equal to SU(m). [N29](OBJECTS_08_HERMITIAN.md#n29) states them without a chosen metric, shows that each follows from the next and separates them. The table takes the third with a Ricci-flat Kähler metric and a normalized parallel form. Its Structure and Symmetry rows fail for the first two: a bielliptic surface satisfies both and has flat Kähler metrics, but no nonzero holomorphic two-form. Without compactness the name means a Kähler manifold, usually complete, with a parallel holomorphic volume form, or in the strict use with holonomy equal to SU(m). Flat ℂᵐ with m ≥ 2 is only of the first kind, the Eguchi–Hanson metric on T*ℂP¹ of both. A holomorphic volume form alone gives no complete metric of this kind: ℂ∖{0,1} carries dz and no complete flat metric. Yau’s theorem in the Check needs compactness.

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

## N29

**Calabi--Yau** · O08-011 · MSC2020 32Q25 14J32 53C29

Compact Kähler manifolds with vanishing first Chern class · [T17](FAMILIES_16_30.md#t17) · [T22](FAMILIES_16_30.md#t22) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Compact connected complex manifold X of dimension m ≥ 1 that admits a Kähler metric and satisfies one of the conditions (a) to (e) below. No metric and no form is chosen |
| Symmetry | Biholomorphic maps. Under (d) with m ≥ 2 every holomorphic vector field vanishes and Aut(X) is discrete. A complex torus satisfies (c) and has translations |
| Dimension | Complex m and real 2m. Threefolds have m = 3, fourfolds m = 4 |
| Classification | Up to biholomorphic maps. Each of the conditions (b) to (e) implies the one before it, and no converse holds in every dimension |
| Realization | Under (c) a Kähler class and a phase give the metric and the form of [N11](OBJECTS_08_HERMITIAN.md#n11). Every X with (a) has a finite étale cover that is a product of a complex torus, simply connected manifolds with holonomy SU(mᵢ), mᵢ ≥ 3, and simply connected hyperkähler manifolds with holonomy Sp(rⱼ) |

**G** In a smooth proper family of compact Kähler manifolds over a connected complex manifold each condition holds for all members or for none, since c₁ and the numbers h⁰(Ωⁱ) are locally constant, also on finite étale covers. **T** Holomorphic forms are parallel for a Ricci-flat Kähler metric, so they are the invariants of its holonomy group in the exterior powers. For SU(m) these are nonzero only in degrees 0 and m. **Cn** Under (c) the trivial square root of K_X is a spin structure, and its spinors are the forms of type (0,p). The kernel of the Dirac operator has dimension Σ h⁰(Ωᵖ), which is 2 under (d) and 2ᵐ for a torus. **Sch** Conditions (c) and (d) use coherent sheaves only and make sense for smooth proper varieties over any field. Conditions (b) and (e) use topology and a metric.

| Condition | Equivalent form | Satisfies it and fails the next |
|---|---|---|
| (a) c₁(X)=0 in H²(X,ℝ) | Some positive power of K_X is trivial. Also: X has a Ricci-flat Kähler metric, and then exactly one in each Kähler class | Enriques surface. K_X has order two and c₁(X) is a nonzero torsion class |
| (b) c₁(X)=0 in H²(X,ℤ) | K_X is trivial as a smooth line bundle | Bielliptic surface. K_X has order 2, 3, 4 or 6 and is pulled back from an elliptic curve, where it has degree zero |
| (c) K_X ≅ 𝒪_X | Some Ricci-flat Kähler metric has holonomy inside SU(m), and then every one has | Complex torus with m ≥ 2. Compact manifold with holonomy Sp(m/2), m ≥ 4 |
| (d) K_X ≅ 𝒪_X and Hⁱ(X,𝒪_X)=0 for 0<i<m | K_X ≅ 𝒪_X and every holomorphic i-form with 0<i<m is zero | The quotient of three elliptic curves in the Check |
| (e) Some Kähler metric has holonomy equal to SU(m) | Every connected finite étale cover of X satisfies (d) | Smooth quintic threefolds satisfy all five |

From (e) to (d) one uses that SU(m) fixes no nonzero form of type (i,0) with 0<i<m. The other steps are immediate. If all finite étale covers satisfy (d), the product cover of the Realization row has no torus factor for m ≥ 2, no second factor and no factor with a holomorphic two-form for m ≥ 3, which leaves holonomy SU(m).

For m = 1 all five conditions describe curves of genus one. For m = 2 both (d) and (e) describe K3 surfaces, projective or not. For m ≥ 3 condition (d) makes X projective because H²(X,𝒪_X)=0, so asking for a projective X restricts (d) and (e) only for m = 2. A simply connected X with (c) satisfies (e) for m = 2 and m = 3. A product S × S′ of two K3 surfaces shows that this ends at m = 4. If θ and θ′ are fixed-point-free involutions of S and S′, each changes the sign of the holomorphic two-form, and the quotient of S × S′ by θ × θ′ satisfies (d) and fails (e). Products of an Enriques surface or a bielliptic surface with an elliptic curve or a K3 surface separate (a), (b) and (c) for threefolds and fourfolds. Many authors add π₁(X)=1 to (d), which gives (e). Under (e) with m ≥ 2 the group π₁(X) is finite, and for even m it is trivial, because χ(X,𝒪_X)=2 is multiplied by the degree of a cover. The Fermat quintic modulo the free action xⱼ ↦ ζʲxⱼ of the fifth roots of unity has (e) and a fundamental group of order five.

The Kähler hypothesis matters: a primary Kodaira surface has trivial K_X and no Kähler metric, and a Hopf surface has c₁=0 in H²(X,ℝ) while no positive power of K_X is trivial.

An elliptic fibration on X is a surjective holomorphic map with connected fibers onto a normal compact complex space of dimension m−1 whose general fiber is a curve of genus one. Under (a) the genus is automatic, since K_X restricts to the canonical bundle of a general fiber. A general hypersurface of bidegree (3,4) in ℂP² × ℂP³ is a fourfold with (e), fibered over ℂP³ in plane cubics. F-theory often asks for a section in addition.

**Evidence.** Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation, I*, for the metrics. Beauville, *Variétés kähleriennes dont la première classe de Chern est nulle* (1983), for the finite cover, from which the torsion of K_X follows. Barth, Hulek, Peters and Van de Ven, *Compact Complex Surfaces*, for the surfaces named here. Oguiso and Sakurai, [Calabi–Yau threefolds of quotient type](https://arxiv.org/abs/math/9909175), for free quotients of abelian threefolds. Joyce, *Compact Manifolds with Special Holonomy*, for holonomy and parallel forms. Singular varieties with trivial canonical class need hypotheses on the singularities and stay outside.

**Check.** Let Eᵢ=ℂ/(ℤ+ℤτᵢ) for i=1,2,3 and take a(z)=(z₁+½, −z₂, −z₃) and b(z)=(−z₁, z₂+½, −z₃+½) on E₁ × E₂ × E₃. Then ab(z)=(−z₁+½, −z₂−½, z₃−½). Each of a, b and ab is an involution that translates one coordinate by a half period, so the group of order four acts freely. It multiplies dz₁, dz₂, dz₃ by (+,−,−), (−,+,−) and (−,−,+). The form dz₁∧dz₂∧dz₃ is invariant and no nonzero holomorphic form of degree one or two is. The quotient therefore satisfies (d). It fails (e), because its cover E₁ × E₂ × E₃ has holomorphic one-forms, and a flat metric has holonomy of order four. If the shift of z₃ is omitted from b, then ab fixes the points with z₁=¼ and z₂=−¼ and the quotient is singular.
