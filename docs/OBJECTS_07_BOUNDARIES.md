# J06–J08 · CR manifolds, twistors and conformal boundaries

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

J-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## J06

**CR manifolds** · O07-006 · MSC2020 32V05 32V15

Hypersurface-type CR manifolds · [T17](FAMILIES_16_30.md#t17) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | On a real (2m+1)-manifold choose a complex rank m subbundle T¹⁰ of the complexified tangent, disjoint from its conjugate and closed under Lie bracket of sections. Use CR diffeomorphisms |
| Symmetry | Automorphisms preserve complex tangencies |
| Dimension | Real 2m+1, CR dimension m, CR codimension one |
| Classification | Compare T¹⁰ up to CR diffeomorphism. The Levi form i[Z, conjugate(W)] on T¹⁰, modulo T¹⁰ and its conjugate, has a pointwise signature (p,q) invariant up to exchanging p and q. An embedding into a complex manifold is additional data |
| Realization | A smooth real hypersurface in ℂᵐ⁺¹ inherits the complex tangent structure |

**G** Tangential Cauchy–Riemann equations test CR functions. **T** Complex frame changes preserve the type decomposition. **Cn** Hardy space constructions require additional analytic data. **Sch** Local CR functions form a sheaf.

**Check.** At a unit vector z on S²ᵐ⁺¹, complex tangents satisfy Σ conjugate(zⱼ)vⱼ=0. This leaves m complex directions. The remaining real tangent direction iz is not complex tangent.

## J07

**twistor spaces** · O07-007 · MSC2020 53C28 32L25

Positive twistor space of an oriented Riemannian four-manifold · [T13](FAMILIES_01_15.md#t13) · [T16](FAMILIES_16_30.md#t16) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | At each point take the orientation-compatible orthogonal complex structures on its tangent space. Orientation-preserving conformal maps act by conjugation |
| Symmetry | SO(4) acts transitively on the fiber with stabilizer U(2) |
| Dimension | Base real 4, fiber SO(4)/U(2) ≅ S² real 2, total real 6 |
| Classification | Retain the projection and chosen orientation. The standard twistor almost complex structure is integrable exactly when the self-dual Weyl part W₊ vanishes. Atiyah–Hitchin–Singer use the complex structures of the opposite orientation, where the condition is W₋=0 |
| Realization | The round four-sphere has complex twistor space ℂP³, projecting to ℍP¹ ≅ S⁴ with ℂP¹ fibers |

**G** Sections select compatible almost complex structures on the base. **T** The oriented frame bundle constructs the associated sphere bundle. **Cn** No distinguished operator model fixed. **Sch** Holomorphic sheaves on the total space require integrability.

**Check.** A complex line in ℂ⁴ ≅ ℍ² spans a quaternionic line. The complex lines in that quaternionic line constitute ℂP¹. Thus complex dimension three upstairs and real dimension four downstairs refer to different spaces.

## J08

**conformal boundaries** · O07-008 · MSC2020 53C18 53C50

Non-null conformal infinity · [T16](FAMILIES_16_30.md#t16) · [T14](FAMILIES_01_15.md#t14)

| Principle | Model under review |
|---|---|
| Structure | Take a smooth extension to a manifold with boundary of the rescaled metric Ω²g. Require Ω positive inside, zero on the boundary with nonzero differential there and nondegenerate induced boundary metric. Use diffeomorphisms respecting the completion and conformal data |
| Symmetry | Bulk isometries extending smoothly with a smooth positive change of defining function act conformally at infinity |
| Dimension | Bulk real d+1 and boundary real d |
| Classification | For a fixed completion replacing Ω by exp(f)Ω induces a boundary rescaling by exp(2f). The resulting class does not select a unique filling |
| Realization | The ball metric 4 dx²/(1−r²)² gives round conformal infinity with Ω=(1−r²)/2 |

**G** Boundary tangent vectors test the induced class. **T** Conformal frames retain weights. **Cn** No boundary observable algebra follows from this geometry alone. **Sch** Restriction is defined for extended fields with specified boundary behavior.

**Check.** For global AdS₅ on its universal cover take g=ℓ² sec²ρ (−dt²+dρ²+sin²ρ dΩ₃²) with dΩ₃² the round sphere metric. Multiplying by cos²ρ/ℓ² and restricting at ρ=π/2 gives −dt²+dΩ₃² on ℝ × S³. This checks the geometric boundary only. Null infinity and a field-theoretic duality require other data.

**Evidence.** See [§2 on hypersurface CR geometry](https://arxiv.org/abs/1101.0186), Atiyah–Hitchin–Singer, *Self-duality in four-dimensional Riemannian geometry*, and [global coordinates and conformal infinity](https://arxiv.org/abs/1110.4451). The AdS₅ calculation uses the explicitly displayed metric. [J04](OBJECTS_07_CONFORMAL.md#j04) uses positive signature, whereas the cylinder here is Lorentzian.
