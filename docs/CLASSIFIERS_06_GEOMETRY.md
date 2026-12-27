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
| Dimension | A Schubert cell of a dominant cocharacter μ, also called a coweight, has complex dimension ⟨2ρ,μ⟩ for ρ the half sum of positive roots |
| Classification | Use the sheaf quotient of loops by positive loops |
| Realization | Bounded positions give finite-dimensional Schubert varieties, see [Y30](OBJECTS_10_INCIDENCE.md#y30) |

**G** Test families of lattices for GLₙ. **T** Coweights become dual weights. **Cn** Convolution requires coefficients. **Sch** Keep the ind-scheme filtration.

**Comparison.** Construction. A local trivialization of the incoming bundle gives the Grassmannian model for a fixed-leg Hecke fiber. For every connected reductive G over a field the étale quotient LG/L⁺G is an ind-projective ind-scheme. For a p-adic field E with residue field 𝔽_q and a reductive group over 𝒪_E the Witt vectors over 𝒪_E of perfect 𝔽_q-algebras in place of power series give the Witt vector Grassmannian (Zhu, Bhatt and Scholze). For a reductive group over E the ring B_dR⁺ of an untilt gives the B_dR⁺ Grassmannian (Scholze and Weinstein), in [AM13](OBJECTS_18_HECKE.md#am13) for GL_n over ℚ_p. A center that moves on a curve gives the Beilinson–Drinfeld Grassmannian.

**Loss.** Relative position forgets the individual lattice.

**Check.** For GL₂ colength-one sublattices containing t times the standard lattice correspond to lines in ℂ². This gives ℙ¹ and dimension one for (1,0).

## LC07

**Geometric Satake — Hecke geometry and dual-group representations** · Q06-007 · MSC2020 14D24 20G05 32S60

Classical complex geometric Satake with characteristic-zero coefficients · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands component |
|---|---|
| Structure | Use positive-loop-equivariant perverse sheaves with support in finitely many Schubert cells |
| Symmetry | Fusion supplies the symmetry with the Satake sign convention |
| Dimension | The dimension of a representation counts total cohomology |
| Classification | Simple intersection complexes correspond to irreducible representations of the dual group |
| Realization | Convolution realizes tensor product |

**G** Vary points for fusion. **T** Total cohomology is the fiber functor. **Cn** Function convolution requires a separate finite-field model. **Sch** Keep the equivariance and perverse normalization.

**Comparison.** Theorem. Geometric Satake identifies this tensor category with representations of the dual group. Mirković and Vilonen prove it over ℂ for coefficients in every commutative Noetherian ring of finite global dimension. Over other algebraically closed fields take ℓ-adic sheaves with ℓ invertible. Over 𝔽_q the trace of Frobenius turns these sheaves into functions of the spherical Hecke algebra. Fargues and Scholze prove a version for the B_dR⁺ Grassmannian.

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

**Comparison.** Construction. Fixing x and a bound gives a span on Bun_G. For the sheaf operation use ordinary pullback, tensor and !-pushforward in a compatible constructible setting. For all D-modules, as in [C09](review/charts/chart-09.md), take the external product of the D-module on the source with the kernel, twisted by the torsor of frames at x, and push it forward along the outgoing projection. This needs no constructibility, since the bounded Hecke stack is locally trivial over the source bundles and its outgoing projection is proper. A Hecke eigensheaf for a local system σ of the dual group is an object F with isomorphisms H_V(F) ≅ V(σ) ⊠ F over X × Bun_G for all representations V, compatible with tensor products, where the leg x of H_V moves over X. The same definition works over every field and for several legs, with the isomorphism given away from their union. On the formal disc alone it gives the local Hecke stack L⁺G∖LG/L⁺G.

**Loss.** The two endpoints alone can lose the identifying map off the leg.

**Check.** For Gₘ the step L ↦ L(x) raises the degree by one and its reverse lowers it by one. In the convention of [LC06](CLASSIFIERS_06_GEOMETRY.md#lc06) the lattice tᵃL₀ has type a. So L ↦ L(−x) has type 1 and belongs to the standard character, and L ↦ L(x) has type −1.

## LC09

**$\operatorname{Bun}_G$ — Automorphic moduli geometry** · Q06-009 · MSC2020 14D20 14D23 14D24

Automorphic bundle stack · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general let 𝒴 be a smooth stack over an algebraically closed field of characteristic zero, ℒ a line bundle on 𝒴 and c a constant. A D-module on 𝒴 twisted by c·ℒ is on every smooth chart a quasi-coherent sheaf with a flat connection ∇_s for each local generator s of ℒ, where ∇_(gs) = ∇_s − c·dg/g. For c = 1 these are the ℒ ⊗ N with a D-module N. A half-twisted D-module on Bun_G has c = 1/2 and ℒ = K, the canonical bundle of Bun_G, for G connected reductive and X a smooth projective connected curve. This needs no square root of K. If K^(1/2) is chosen, N ↦ K^(1/2) ⊗ N is an equivalence from all D-modules to the half-twisted ones. A square root of the canonical bundle of X gives such a K^(1/2) (Beilinson and Drinfeld). For simply connected G it is unique. Two choices differ by a line bundle with trivial square, which has a flat connection. For a torus K is constant and the half-twist changes nothing. Level or parabolic structures at marked points give other stacks with other canonical bundles. The table keeps Bun_G without them.

| Principle | Langlands component |
|---|---|
| Structure | Classify principal G-bundles on X in families |
| Symmetry | Retain gauge automorphisms |
| Dimension | Stack dimension is (g−1) dim G |
| Classification | The deformation complex at E is RΓ(X,ad E)[1] |
| Realization | The de Rham automorphic category uses D-modules with twisting convention specified |

**G** Use the groupoid of families. The same functor is an algebraic stack, locally of finite type, for every smooth affine algebraic group G over a field and every projective scheme X over it. A parabolic structure at a marked point adds a reduction of the bundle to a parabolic subgroup there. **T** Representations give associated bundles. **Cn** Function spaces require another realization. **Sch** Use sheaf categories on the stack.

**Comparison.** Construction. The Hecke span acts on coefficients. Its two projections do not define a single preferred map of bundles. A D-module on a smooth variety over ℂ is a quasi-coherent sheaf with an action of the differential operators. On a smooth stack take the limit of the DG categories of complexes of D-modules over the varieties with a smooth map to it. The half-twisted version uses the differential operators on a square root of the canonical bundle of the stack. On a closed subvariety Z of a smooth variety the D-modules are those supported on Z, and on the affine Grassmannian one takes the union over its Schubert varieties.

**Loss.** A coarse moduli space loses stabilizers and can require stability conditions.

**Check.** For Gₘ a fixed-degree Picard variety has dimension g. Scalar automorphisms account for the Picard stack dimension g−1.

## LC10

**$\operatorname{LocSys}_{\check G}$ — Derived spectral moduli geometry** · Q06-010 · MSC2020 14D24 14A30 14F10

Derived de Rham local systems for the dual group · [T34](FAMILIES_31_45.md#t34) · [T32](FAMILIES_31_45.md#t32) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands component |
|---|---|
| Structure | Use the mapping stack from the de Rham shape of X to the dual classifying stack. [MD19](OBJECTS_17_SYSTEMS.md#md19) defines it for smooth proper X of every dimension |
| Symmetry | Horizontal automorphisms survive |
| Dimension | The tangent complex at σ is de Rham cochains of ad σ shifted by one |
| Classification | Distinguish the parameter stack from a category of sheaves on it |
| Realization | Use ind-coherent sheaves with nilpotent singular support in the spectral category |

**G** Test derived families. **T** Representations evaluate local systems. **Cn** No Hilbert structure is implied. **Sch** Singular support constrains coefficients.

**Comparison.** Construction. The geometric Langlands functor compares automorphic and spectral categories. Its existence gives no pointwise bijection of the two stacks. The stack of local systems is quasi-smooth, which means that its tangent complexes have no cohomology above degree one. IndCoh is the ind-completion of the category of bounded coherent complexes on it. Locally the functions on the space of pairs (σ,A) of a local system and a horizontal section A of its coadjoint bundle act on Ext*(F,F) for such a complex F, and linear functions of A raise the degree by two. The singular support of F is the support of this module, a closed conical subset of the space of pairs. The spectral category is generated by the complexes for which A is nilpotent at every pair in this subset.

**Loss.** Classical truncation gives the stack of [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18), which is also treated there for open varieties, and can discard obstruction directions.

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
| Realization | Generic abelian fibers support duality comparisons. The word fibration has the sense (c) of [SX42](SUPPLEMENTAL_05_MEANINGS.md#sx42) |

**G** Vary the spectral curve. **T** Invariant polynomials select the base. **Cn** Quantization requires further choices. **Sch** Pushforward probes singular fibers.

**Comparison.** Theorem. Smooth spectral correspondence sends spectral line bundles to Higgs bundles by finite pushforward with tautological action. For a connected reductive group G the base is the sum of H⁰(X,Kᵈ) over the degrees d of homogeneous generators of the invariant polynomials on its Lie algebra. For poles along a divisor D replace K by K(D). The total space is then Poisson, and fixing the adjoint orbits of the residues along a reduced D gives the symplectic systems. For a simple group and its dual Donagi and Pantev identify the bases and show that over general points the fibers in the neutral components are dual abelian varieties.

**Loss.** The characteristic polynomial forgets the spectral line bundle.

**Check.** In rank one the base has dimension g and the fiber is Picᵈ(X) of dimension g. The total coarse space has dimension 2g.

## LC12

**Character varieties — Monodromy and representation geometry** · Q06-012 · MSC2020 14M35 14H30 14D20

Betti GLₙ character variety · [T26](FAMILIES_16_30.md#t26) · [T06](FAMILIES_01_15.md#t06)

| Principle | Langlands component |
|---|---|
| Structure | Use the affine quotient of representations of the fundamental group |
| Symmetry | Change of basis acts by conjugation |
| Dimension | Rank one gives the algebraic torus (ℂ×)²ᵍ of complex dimension 2g |
| Classification | Closed orbits classify semisimple representations |
| Realization | Monodromy gives the analytic Riemann–Hilbert comparison |

**G** Keep the quotient stack, defined in [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) with families, to retain stabilizers. **T** Tensor operations act on representations. **Cn** Unitarity requires extra conditions. **Sch** Distinguish Betti and de Rham algebraic structures.

**Comparison.** Theorem. Flat complex bundles correspond analytically to local systems before passing to the coarse quotient. For every finitely generated group Γ and complex reductive group G the homomorphisms form an affine scheme Hom(Γ,G), closed in Gʳ for r generators, and the character variety is its affine quotient by conjugation, the spectrum of the invariant functions. Its points are the closed orbits, the classes of homomorphisms whose image has reductive Zariski closure. For a surface group and GLₙ the central value exp(2πid/n) for the product of commutators gives the twisted variety of degree d.

**Loss.** Nonclosed orbits can have the same quotient point as their semisimplification.

**Check.** For g ≥ 1 send one handle generator to a nontrivial unipotent Jordan block of size two and all others to identity. Diagonal conjugation degenerates it to the trivial representation.

### Sources and related records

[Mirković–Vilonen](https://arxiv.org/abs/math/0401222) · [Gaitsgory and Raskin, *Proof of the geometric Langlands conjecture I*](https://arxiv.org/abs/2405.03599) · [Zhu on the Witt vector Grassmannian](https://arxiv.org/abs/1407.8519) · [Bhatt and Scholze](https://arxiv.org/abs/1507.06490) · Scholze and Weinstein, *Berkeley Lectures on p-adic Geometry* (2020) · [Fargues–Scholze](https://arxiv.org/abs/2102.13459) · [Wang on the stack of G-bundles](https://arxiv.org/abs/1104.4828) · [Drinfeld and Gaitsgory on D-modules on stacks](https://arxiv.org/abs/1108.5351) · Hotta, Takeuchi and Tanisaki, *D-Modules, Perverse Sheaves, and Representation Theory* · [Arinkin and Gaitsgory on singular support](https://arxiv.org/abs/1201.6343) · [Donagi and Pantev](https://arxiv.org/abs/math/0604617) · Markman, *Spectral curves and integrable systems* (1994) · Richardson, *Conjugacy classes of n-tuples in Lie algebras and algebraic groups* (1988) · [Character varieties and local systems](OBJECTS_17_SYSTEMS.md) · [Higgs bundles and the Hitchin system](OBJECTS_17_GAUGE.md)
