# J06–J08 · CR manifolds, twistors and conformal boundaries

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

J-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## J06

**CR manifolds** · O07-006 · MSC2020 32V05 32V15

Hypersurface-type CR manifolds · [T17](FAMILIES_16_30.md#t17) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general a CR structure of type (m,k), m, k ≥ 0, on a smooth manifold of real dimension 2m+k is a complex rank m subbundle T¹⁰ of the complexified tangent bundle that meets its conjugate only in zero and is closed under Lie brackets of sections. Without the bracket condition it is called almost CR. CR maps have differentials that send T¹⁰ into T¹⁰. The number k is the CR codimension. For m=0 there is no further structure, and k=0 gives complex manifolds by the theorem of Newlander and Nirenberg. The Levi form takes values in a quotient bundle of rank k, so for k ≥ 2 a signature needs the choice of a real covector that vanishes on T¹⁰. A real submanifold M of codimension k in a complex manifold X is generic if TM+J(TM)=TX along M. Then it has type (dim X − k, k) with the complex dimension of X. An example is S³ × S³ in ℂ⁴, where some covectors give the signature (2,0) and others (1,1). If M is not generic, the dimension of the complex tangent spaces can jump. The unit sphere of ℂ × ℝ ⊂ ℂ² has a complex tangent line at two points only. The table takes k=1.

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

**Range.** Several constructions share the name. In the first two the points are complex structures on the tangent spaces of a manifold M. For an oriented Riemannian M of dimension 2m take all orthogonal ones compatible with the orientation. The fiber SO(2m)/U(m) has real dimension m(m−1). The space and its almost complex structure depend only on the conformal class, and for m ≥ 3 this structure is integrable exactly if M is locally conformally flat. For a quaternionic-Kähler manifold of dimension 4m, m ≥ 2, take the sphere bundle of [N13](OBJECTS_08_HOLONOMY.md#n13). It is always a complex manifold of dimension 2m+1, and for ℍPᵐ it is ℂP²ᵐ⁺¹. Maps preserve orientation and conformal class in the first case, metric and sphere bundle in the second. For Minkowski space Penrose takes ℂP³=ℙ(ℂ⁴) with a Hermitian form of signature (2,2) on ℂ⁴, and maps preserve the form. The lines of ℂP³ are the points of the complexified and compactified space. The lines on which the form vanishes are the real points, and the points on which it vanishes are the light rays. The table takes the first case with m=2.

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

**Range.** In general Ω²g only has to extend as a nondegenerate metric with finitely many derivatives, and dΩ, nonzero on the boundary, may be null there. For even d ≥ 4 the rescaled form of an Einstein metric can contain terms Ωᵈ log Ω, which a smooth extension excludes. The induced form on the boundary is defined up to positive functions. It is degenerate exactly where dΩ is null, as at null infinity. For Minkowski space put u=t−r and Ω=1/r. Then Ω²g=−Ω²du²+2du dΩ+dσ² with the round metric dσ², and Ω=0 is ℝ × S² with the degenerate form dσ². This is no class as in [J04](OBJECTS_07_CONFORMAL.md#j04), and the maps that preserve it up to positive functions form an infinite-dimensional group. For Gromov-hyperbolic spaces the boundary of [G06](OBJECTS_05_METRICS.md#g06) has this role. On a proper CAT(−1) space the metrics exp(−(ξ,η)ₓ), with the Gromov product at x, are conformal to each other for all x, so isometries act conformally. Hyperbolic space gives the round sphere of the table. In general only a class up to quasisymmetric maps remains. The table takes smooth extensions and dΩ not null.

| Principle | Model under review |
|---|---|
| Structure | Take a smooth extension to a manifold with boundary of the rescaled metric Ω²g. Require Ω positive inside, zero on the boundary with nonzero differential there and nondegenerate induced boundary metric. Use diffeomorphisms respecting the completion and conformal data |
| Symmetry | Bulk isometries extending smoothly with a smooth positive change of defining function act conformally at infinity |
| Dimension | Bulk real d+1 and boundary real d |
| Classification | For a fixed completion replacing Ω by exp(f)Ω induces a boundary rescaling by exp(2f). The resulting class does not select a unique filling |
| Realization | The ball metric 4 dx²/(1−r²)² gives round conformal infinity with Ω=(1−r²)/2 |

**G** Boundary tangent vectors test the induced class. **T** Conformal frames retain weights. **Cn** No boundary observable algebra follows from this geometry alone. **Sch** Restriction is defined for extended fields with specified boundary behavior.

**Check.** For global AdS₅ on its universal cover take g=ℓ² sec²ρ (−dt²+dρ²+sin²ρ dΩ₃²) with dΩ₃² the round sphere metric. Multiplying by cos²ρ/ℓ² and restricting at ρ=π/2 gives −dt²+dΩ₃² on ℝ × S³. This checks the geometric boundary only. Null infinity and a field-theoretic duality require other data.

**Evidence.** On CR structures see Dragomir and Tomassini, *Differential Geometry and Analysis on CR Manifolds* (2006), Chapter 1, and van Coevering, [Kähler–Einstein metrics on strictly pseudoconvex domains](https://arxiv.org/abs/1101.0186), §2. On twistor spaces see Atiyah, Hitchin and Singer, *Self-duality in four-dimensional Riemannian geometry* (1978), O’Brian and Rawnsley, *Twistor spaces* (1985), Salamon, *Quaternionic Kähler manifolds* (1982), and Ward and Wells, *Twistor Geometry and Field Theory*. On conformal infinity see Graham and Lee, *Einstein metrics with prescribed conformal infinity on the ball* (1991), Fefferman and Graham, [The Ambient Metric](https://arxiv.org/abs/0710.0919), and Ortíz, [Hawking temperature in the eternal BTZ black hole](https://arxiv.org/abs/1110.4451). On null infinity see Penrose, *Zero rest-mass fields including gravitation: asymptotic behaviour* (1965), and Geroch, *Asymptotic structure of space-time* (1977). On boundaries of CAT(−1) spaces see Bourdon, *Structure conforme au bord et flot géodésique d’un CAT(−1)-espace* (1995). The AdS₅ calculation uses the explicitly displayed metric. The Range line of [J04](OBJECTS_07_CONFORMAL.md#j04) covers the Lorentzian class of the cylinder.
