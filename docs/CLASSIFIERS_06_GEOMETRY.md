# Q06 · Hecke geometry and spectral moduli

[Coverage](COVERAGE_MATRIX.md#langlands-components) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Fix a smooth connected complex projective curve X of genus g and a connected reductive group G. For a Hecke operator follow LC09 → LC08 → LC09 using the two projections, with kernel supplied by LC06–LC07. LC10 describes the spectral target. LC11 and LC12 require their own comparison functors.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LC06

**Affine Grassmannian — Parameterizes $G$-bundle modifications** · Q06-006 · MSC2020 14M15 14D24

Affine Grassmannian at a fixed point with coordinate t · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Langlands component |
|---|---|
| Structure | Trivialize a G-bundle off the center of the formal disc |
| Symmetry | Positive loops change integral frames |
| Dimension | A Schubert cell of dominant coweight μ has complex dimension ⟨2ρ,μ⟩ for ρ the half sum of positive roots |
| Classification | Use the sheaf quotient of loops by positive loops |
| Realization | Bounded positions give finite-dimensional Schubert varieties |

**G** Test families of lattices for GLₙ. **T** Coweights become dual weights. **Cn** Convolution requires coefficients. **Sch** Keep the ind-scheme filtration.

**Comparison.** Construction. A local trivialization of the incoming bundle gives the Grassmannian model for a fixed-leg Hecke fiber.

**Loss.** Relative position forgets the individual lattice.

**Check.** For GL₂ index-one sublattices containing t times the standard lattice correspond to lines in ℂ². This gives ℙ¹ and dimension one for (1,0).

## LC07

**Geometric Satake — Hecke geometry and dual-group representations** · Q06-007 · MSC2020 14D24 20G05 32S60

Classical complex geometric Satake with characteristic-zero coefficients · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands component |
|---|---|
| Structure | Use positive-loop-equivariant perverse sheaves of finite support in the Schubert filtration |
| Symmetry | Fusion supplies the symmetry with the Satake sign convention |
| Dimension | The dimension of a representation counts total cohomology |
| Classification | Simple intersection complexes correspond to irreducible representations of the dual group |
| Realization | Convolution realizes tensor product |

**G** Vary points for fusion. **T** Total cohomology is the fiber functor. **Cn** Function convolution requires a separate finite-field model. **Sch** Keep the equivariance and perverse normalization.

**Comparison.** Theorem. Geometric Satake identifies this tensor category with representations of the dual group.

**Loss.** Total dimension alone loses the highest weight.

**Check.** For GL₂ the shifted constant sheaf on the smooth ℙ¹ of LC06 has two total cohomology generators, agreeing with the two-dimensional standard representation.

## LC08

**Hecke stacks — Geometric correspondences between bundles** · Q06-008 · MSC2020 14D23 14D24

One-leg Hecke correspondence · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Langlands component |
|---|---|
| Structure | Record x, incoming and outgoing bundles and an isomorphism away from x |
| Symmetry | Bundle isomorphisms must respect the modification |
| Dimension | Separate the moving leg from the bounded fiber dimension |
| Classification | The two projections remember different bundles |
| Realization | Pull back along the incoming projection, apply a kernel and push forward along the outgoing projection with the leg |

**G** Track families over X. **T** Satake supplies the kernel. **Cn** A correspondence can induce an operator. **Sch** Specify shifts and pushforward convention.

**Comparison.** Construction. Fixing x and a bound gives a span on Bun_G. For the sheaf operation use ordinary pullback, tensor and !-pushforward in a compatible constructible setting.

**Loss.** The two endpoints alone can lose the identifying map off the leg.

**Check.** For Gₘ choose the convention L ↦ L(x). Degree rises by one. Reversing the modification subtracts one.

## LC09

**$\operatorname{Bun}_G$ — Automorphic moduli geometry** · Q06-009 · MSC2020 14D20 14D23 14D24

Automorphic bundle stack · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Langlands component |
|---|---|
| Structure | Classify principal G-bundles on X in families |
| Symmetry | Retain gauge automorphisms |
| Dimension | Stack dimension is (g−1) dim G |
| Classification | The deformation complex at E is RΓ(X,ad E)[1] |
| Realization | The de Rham automorphic category uses D-modules with twisting convention specified |

**G** Use the groupoid of families. **T** Representations give associated bundles. **Cn** Function spaces require another realization. **Sch** Use sheaf categories on the stack.

**Comparison.** Construction. The Hecke span acts on coefficients. Its two projections do not define a single preferred map of bundles.

**Loss.** A coarse moduli space loses stabilizers and can require stability conditions.

**Check.** For Gₘ a fixed-degree Picard variety has dimension g. Scalar automorphisms account for the Picard stack dimension g−1.

## LC10

**$\operatorname{LocSys}_{\check G}$ — Derived spectral moduli geometry** · Q06-010 · MSC2020 14D24 14A30 14F10

Derived de Rham local systems for the dual group · [T34](FAMILIES_31_45.md#t34) · [T32](FAMILIES_31_45.md#t32) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands component |
|---|---|
| Structure | Use the mapping stack from the de Rham shape of X to the dual classifying stack |
| Symmetry | Horizontal automorphisms survive |
| Dimension | The tangent complex at σ is de Rham cochains of ad σ shifted by one |
| Classification | Distinguish the parameter stack from a category of sheaves on it |
| Realization | Use ind-coherent sheaves with nilpotent singular support in the spectral category |

**G** Test derived families. **T** Representations evaluate local systems. **Cn** No Hilbert structure is implied. **Sch** Singular support constrains coefficients.

**Comparison.** Construction. The geometric Langlands functor compares automorphic and spectral categories. Its existence gives no pointwise bijection of the two stacks.

**Loss.** Classical truncation can discard obstruction directions.

**Check.** For the trivial rank-one connection the tangent cohomology dimensions in degrees −1, 0, 1 are 1, 2g, 1 by de Rham cohomology of X.

## LC11

**Hitchin fibration — Integrable system and duality** · Q06-011 · MSC2020 14H70 14H60

GLₙ Hitchin map for g ≥ 2 · [T26](FAMILIES_16_30.md#t26) · [T18](FAMILIES_16_30.md#t18)

| Principle | Langlands component |
|---|---|
| Structure | Use a vector bundle with a canonical-bundle-valued endomorphism |
| Symmetry | Conjugation preserves characteristic coefficients |
| Dimension | The base is the sum of sections of Kⁱ for i from 1 to n with K the canonical bundle |
| Classification | Over a smooth integral spectral curve the fixed-degree fiber on coarse moduli is a Picard torsor |
| Realization | Generic abelian fibers support duality comparisons |

**G** Vary the spectral curve. **T** Invariant polynomials select the base. **Cn** Quantization requires further choices. **Sch** Pushforward probes singular fibers.

**Comparison.** Theorem. Smooth spectral correspondence sends spectral line bundles to Higgs bundles by finite pushforward with tautological action.

**Loss.** The characteristic polynomial forgets the spectral line bundle.

**Check.** In rank one the base has dimension g and the fiber is Picᵈ(X) of dimension g. The total coarse space has dimension 2g.

## LC12

**Character varieties — Monodromy and representation geometry** · Q06-012 · MSC2020 14H30 14D20

Betti GLₙ character variety · [T26](FAMILIES_16_30.md#t26) · [T06](FAMILIES_01_15.md#t06)

| Principle | Langlands component |
|---|---|
| Structure | Use the affine quotient of representations of the fundamental group |
| Symmetry | Change of basis acts by conjugation |
| Dimension | Rank one gives a complex torus of algebraic dimension 2g in the sense of (ℂ×)²ᵍ |
| Classification | Closed orbits classify semisimple representations |
| Realization | Monodromy gives the analytic Riemann–Hilbert comparison |

**G** Keep the quotient stack to retain stabilizers. **T** Tensor operations act on representations. **Cn** Unitarity requires extra conditions. **Sch** Distinguish Betti and de Rham algebraic structures.

**Comparison.** Theorem. Flat complex bundles correspond analytically to local systems before passing to the coarse quotient.

**Loss.** Nonclosed orbits can have the same quotient point as their semisimplification.

**Check.** For g ≥ 1 send one handle generator to a nontrivial unipotent Jordan block of size two and all others to identity. Diagonal conjugation degenerates it to the trivial representation.

### Sources and related records

[Mirković–Vilonen](https://arxiv.org/abs/math/0401222) · [Geometric Langlands functor, Part I](https://arxiv.org/abs/2405.03599) · [Local systems](OBJECTS_17_SYSTEMS.md) · [Hitchin and character models](OBJECTS_17_GAUGE.md)
