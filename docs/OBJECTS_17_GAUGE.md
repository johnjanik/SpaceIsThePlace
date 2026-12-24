# Higgs bundles, instantons and the Hitchin system

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

For the Higgs and Hitchin records take a smooth connected projective complex curve C of genus g ≥ 2 with canonical bundle K, rank n ≥ 1, degree d and group GL_n. Allow the determinant and trace to vary. MD21 instead uses the round four-sphere and compact gauge group SU(2).

## MD06

**Higgs-bundle and instanton moduli** · O17-006 · MSC2020 14H60 14D20 53C07

Dolbeault moduli of Higgs bundles · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17) · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | Use a rank-n vector bundle E and a holomorphic map Φ:E → E ⊗ K. Test slope stability on proper nonzero invariant subbundles of smaller rank. |
| Symmetry | Bundle automorphisms must commute with the field. On the stable locus only scalars remain. Scaling the field gives an external action. |
| Dimension | Stable coarse dimension 2n²(g−1)+2 over ℂ. The corresponding stable stack dimension is one less. |
| Classification | The semistable coarse space identifies S-equivalent pairs. Each class has a polystable representative. Coprime n and d force semistability to imply stability. |
| Realization | In degree zero nonabelian Hodge theory relates polystable pairs to semisimple complex representations. This correspondence depends on the complex curve and is generally nonalgebraic. |

**G** An object over T has a bundle and relative Higgs field on C × T with stability imposed fiberwise. **T** Tensoring Higgs pairs adds their fields by the Leibniz rule. Two pairs of rank n and degree d give rank n² and degree 2dn. Fixed rank and degree are closed under this operation only for n=1 and d=0. **Cn** The harmonic metric solves the analytic equations for a polystable degree-zero pair. The corresponding flat monodromy need not be unitary. **Sch** The commutator with Φ defines the two-term deformation complex End E → End E ⊗ K.

**Check.** In rank one every line is stable and the field is a holomorphic one-form. The coarse space is Picᵈ(C) × H⁰(C,K), of dimension 2g. The zero section retains all degree-d lines.

## MD21

**Higgs-bundle and instanton moduli** · O17-006 · MSC2020 53C07 58E15 14D21

Framed and unframed SU(2) instantons on the round S⁴ · [T08](FAMILIES_01_15.md#t08) · [T13](FAMILIES_01_15.md#t13) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Fix a principal SU(2)-bundle of charge k ≥ 1 with orientation and sign chosen so the anti-self-dual equation is F_A⁺=0. Divide by smooth gauge transformations with or without a fixed frame at one point. |
| Symmetry | Based gauge transformations act freely. Irreducible connections have central unbased stabilizer {±1}. |
| Dimension | Real dimension 8k for the framed moduli and 8k−3 for the unframed moduli on the round sphere. The regularity hypothesis matters on other four-manifolds. |
| Classification | Classify smooth anti-self-dual connections up to the selected gauge group. Ideal instantons in the Uhlenbeck compactification require extra strata. |
| Realization | Stereographic projection relates the sphere model to finite-action instantons on ℝ⁴ with the appropriate condition at infinity. |

**G** A test family varies the bundle and vertical connection smoothly with a compatible framing when required. **T** A group representation gives an associated bundle and induced connection. **Cn** The elliptic deformation operator combines the gauge-fixing adjoint with the self-dual projection of the covariant derivative. **Sch** The deformation complex has adjoint-valued forms in degrees zero, one and self-dual two. Its cohomology records isotropy, deformations and obstructions.

**Check.** For k=1 four center coordinates and one positive scale account for five unframed parameters. The framing supplies three more through SU(2)/{±1}. This gauge instanton example is distinct from a gravitational instanton metric.

## MD14

**Hitchin systems** · O17-014 · MSC2020 14H70 37J35 53D30

GL_n Hitchin fibration · [T18](FAMILIES_16_30.md#t18) · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Use the characteristic coefficients of Φ to map MD06 into the direct sum of H⁰(C,K^i) for i from 1 to n. |
| Symmetry | Conjugation leaves the coefficients unchanged. Scaling Φ by λ multiplies coefficient i by λ^i. |
| Dimension | Base dimension N=n²(g−1)+1. The stable coarse total space has dimension 2N. |
| Classification | The invariant polynomial map is coarser than the isomorphism class of the pair. MD22 describes the missing data over a smooth connected spectral curve. |
| Realization | For coprime rank and degree this gives a proper algebraically completely integrable Hitchin system with generic Lagrangian fibers. |

**G** Formation of the characteristic polynomial commutes with pullback in a family. **T** Exterior powers encode characteristic coefficients through their traces. **Cn** A holomorphic Hamiltonian on moduli is not automatically a self-adjoint quantum operator. **Sch** The derived direct image of coefficients along the Hitchin map can study changes over the discriminant.

**Check.** For n=2 and g=2 the two spaces of sections have dimensions 2 and 3 by Riemann–Roch. Thus a ten-dimensional total space maps to a five-dimensional base with generic fiber dimension five.

## MD22

**Hitchin systems** · O17-014 · MSC2020 14H60 14H70 14K30

Smooth spectral fiber of the Hitchin map · [T26](FAMILIES_16_30.md#t26) · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | At a base point with smooth connected spectral curve Σ inside the total space of K, use its finite degree-n projection π to C and the tautological coordinate η. |
| Symmetry | The Jacobian of Σ acts simply transitively on the degree-fixed Picard fiber by tensoring. |
| Dimension | Adjunction gives genus g_Σ=1+n²(g−1). This is the complex dimension of the smooth coarse fiber. |
| Classification | The spectral correspondence identifies the fiber with Pic of Σ in degree d+n(n−1)(g−1). Keep the degree shift explicit. |
| Realization | A spectral line L gives E=π_*L. Multiplication by η induces Φ. The spectral curve itself is recovered from the characteristic polynomial. |

**G** For families on the smooth connected locus use the relative Picard functor. A universal line may require rigidification. **T** The action of the Jacobian uses its tensor law. The fiber has no origin specified by this torsor description. **Cn** A compact Picard torus supports Fourier analysis after choosing an origin and measure. **Sch** The degree shift follows from χ(Σ,L)=χ(C,π_*L). Singular spectral curves may require torsion-free sheaves.

**Check.** For n=2, g=2 and d=1 the spectral genus is five and the line degree is three. Both Euler characteristics equal −1. The fiber is a torsor under a five-dimensional Jacobian.

**References.** Hitchin, *The self-duality equations on a Riemann surface* and *Stable bundles and integrable systems*, Beauville, Narasimhan and Ramanan, *Spectral curves and the generalised theta divisor*, Simpson, *Higgs bundles and local systems*, and Atiyah, Hitchin and Singer, *Self-duality in four-dimensional Riemannian geometry*. Compare [MD18](OBJECTS_17_SYSTEMS.md#md18) for the degree-zero representation target and [MD04](OBJECTS_17_FUNCTORS.md#md04) for the Picard scheme.
