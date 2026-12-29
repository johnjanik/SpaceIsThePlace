# Q07 · Quantum, physical and absolute comparisons

[Coverage](COVERAGE_MATRIX.md#langlands-incarnations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

One row can contain comparisons with different evidence. LI08 and LI09 deliberately share Q07-008. The local theorem concerns categories attached to a formal disc. The global statement concerns categories on bundle stacks over a complete curve.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LI08

**Quantum geometric — Deformed coefficient categories — Quantum geometric Langlands** · Q07-008 · MSC2020 22E57 17B67 14D24

Fundamental local equivalence at irrational level for a simple complex group · [T45](FAMILIES_31_45.md#t45) · [T37](FAMILIES_31_45.md#t37) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general let G be connected reductive over ℂ, N the unipotent radical of a Borel subgroup, Gr = G((z))/G[[z]] as in [LC06](CLASSIFIERS_06_GEOMETRY.md#lc06), κ a noncritical level and ψ the character of N((z)) that adds the residues of the simple root coordinates. The spherical twisted Whittaker category consists of the κ-twisted D-modules M on Gr that are equivariant for N((z)) against ψ, so that the pullback of M under the action map is the exterior product of exp(ψ) and M. On the other side stand the smooth modules of level κ̌ over the affine Kac–Moody algebra of the dual Lie algebra on which its subalgebra over ℂ[[z]] integrates to an action of the group Ǧ[[z]]. Here κ̌ is the dual level of the table, and both are DG categories. The equivalence is conjectured by Gaitsgory and Lurie, proved by Gaitsgory at irrational levels and by Campbell, Dhillon and Raskin at good levels. At an irrational level both sides are semisimple, and their simple objects correspond to the dominant coweights of G, which are the dominant weights of Ǧ. The table keeps simple G and irrational κ.

| Principle | Langlands incarnation |
|---|---|
| Structure | Fix a noncritical irrational level κ, the dual level and a nondegenerate Whittaker character. Twisted D-modules of level κ on the affine Grassmannian have global sections of level κ. Counted from the critical levels of [PH13](CLASSIFIERS_08_QUANTUM.md#ph13), the two levels are inverse forms on the Cartan subalgebras, without a sign. In the notation of [C11](review/charts/chart-11.md) this is u ↦ 1/(mu) |
| Symmetry | Use positive-loop equivariance on the dual affine Lie algebra side |
| Dimension | Level specifies the twist and carries no spatial dimension |
| Classification | Compare the spherical twisted Whittaker category on the affine Grassmannian with dual affine Kac–Moody modules integrable under positive loops |
| Realization | Work with the DG categories of the fundamental local equivalence |

**G** A formal disc fixes the local geometry. **T** Keep the dual root datum and level together. **Cn** A DG equivalence gives no Hilbert norm. **Sch** The twist changes the local coefficient category.

**Bridge.** Theorem. At the stated levels the spherical fundamental local equivalence holds. See [the local theorem](https://arxiv.org/abs/1907.03204), §1.3 and Proposition 3.4.5.

**Loss.** Discarding the twist can change the category. Passing from a disc to a complete curve needs compatibility with gluing.

**Check.** For G = SL₂ the dual is PGL₂. An irrational level satisfies the good-level condition. The dual module side therefore uses the positive loops of PGL₂, even though the two finite-dimensional Lie algebras are isomorphic.

## LI09

**Quantum geometric — Deformed coefficient categories — Quantum geometric Langlands** · Q07-008 · MSC2020 14D24 14F10 22E57

Global unramified quantum comparison in Gaitsgory’s convention · [T45](FAMILIES_31_45.md#t45) · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general let G be connected reductive over ℂ with Cartan algebra 𝔱 and κ a nondegenerate symmetric bilinear form on 𝔱 invariant under the Weyl group. It is counted from the critical level. So κ = 0 is the half-twist of [LC09](CLASSIFIERS_06_GEOMETRY.md#lc09), and κ adds the twist of Bun_G that comes from the central extension of the loop algebra of G by κ. For simple G this is a complex multiple of a line bundle as there. The dual parameter is κ̌ = −κ⁻¹, a form on the Cartan algebra 𝔱* of Ǧ. For simple G write κ = c·b, where b(α,α) = 2 for the short coroots α, and likewise κ̌ = č·b̌ for Ǧ. Then č = −1/(rc) with the lacing number r ∈ {1,2,3} of G. The conjecture asserts an equivalence of categories between κ-twisted D-modules on Bun_G and κ̌-twisted ones on Bun_Ǧ, compatible with the local equivalence [LI08](CLASSIFIERS_07_DUALITIES.md#li08), where the dual level is written without the sign. For rational c the categories may need a modification, and for c → 0 the expected limit is [LI06](CLASSIFIERS_07_GEOMETRIC.md#li06). The table keeps simply laced G with r = 1 and irrational c.

| Principle | Langlands incarnation |
|---|---|
| Structure | Take a smooth complete complex curve, a simple simply laced group and an irrational twisting parameter c counted from the critical level |
| Symmetry | Pass to the dual group and the dual twisting parameter |
| Dimension | The parameter changes the coefficients at fixed curve dimension |
| Classification | Compare twisted D-module categories on the two bundle stacks. For every complex c the twist by c uses a sheaf of twisted differential operators on Bun_G whose relations are polynomial in c. For integral c and simply connected G these are the differential operators on K^(1/2) ⊗ ℒᶜ, with K the canonical bundle of Bun_G and ℒ the line bundle of level one. An ℓ-adic version uses factorization gerbes on the affine Grassmannian, see Gaitsgory and Lysenko |
| Realization | Write the twist transform as c ↦ −1/c in the normalization of Conjecture 4.2 |

**G** Use the full curve to classify bundles. **T** Check the root datum before comparing twists. **Cn** No bounded operator is specified. **Sch** A global equivalence must relate global categories.

**Bridge.** Conjecture. [Gaitsgory’s formulation](https://arxiv.org/abs/1601.05279), §§4.1–4.5, proposes the global twisted equivalence and additional compatibilities. This record tracks that formulation separately from LI08. A proof of the equivalence for connected simple G, every irrational c and every smooth projective connected complex curve was announced by OpenAI in October 2026 and is not refereed as of December 2026. The developers of the AI system OSVerify report that it found mistakes in the manuscript, that experts confirmed these and that the main conclusion survived revision.

**Loss.** A scalar twist transformation omits the functor and its compatibilities. Substitution of c = 0 into this expression is undefined.

**Check.** For c = √2 the transformed parameter is −1/√2. Applying the rule again returns √2. Involutivity of the parameter change supplies only a consistency check.

## LI10

**Physical — Gauge theories — Electric-magnetic duality** · Q07-009 · MSC2020 81T13 81T45 81T60

Kapustin–Witten interpretation using twisted four-dimensional N = 4 super Yang–Mills theory · [T18](FAMILIES_16_30.md#t18) · [T23](FAMILIES_16_30.md#t23) · [T37](FAMILIES_31_45.md#t37)

**Range.** In general the compactification of a field theory Z in dimension d+k on a closed manifold Y of dimension k is the theory Z_Y in dimension d with Z_Y(M) = Z(M × Y). Y carries the structure that Z needs, for example a spin structure or a metric. For a theory that is a functor on bordisms this is a definition, because M ↦ M × Y respects gluing. For a theory given by fields one expands in eigenfunctions on Y. A scalar field of mass m on M × Y becomes one field on M for each eigenvalue ν of the Laplace operator of Y, counted with multiplicity, with mass squared m²+ν. On a circle of radius R the values are ν = n²/R² for integers n. At energies whose square is far below the first positive ν only the fields with ν = 0 remain, and they form an effective theory on M, which can keep parameters of Y as further scalar fields. Without other background fields supersymmetry survives as far as Y has parallel spinors or a topological twist provides constant ones. A compactification of a space, as in [SX10](SUPPLEMENTAL_05_RELATIONS.md#sx10), is another notion. The table has d = 2, k = 2 and Y = C.

| Principle | Langlands incarnation |
|---|---|
| Structure | Compactify on a closed Riemann surface C of genus at least two with the choice of topological twist recorded |
| Symmetry | Electric and magnetic charge lattices exchange under duality |
| Dimension | Compactification relates four-dimensional gauge theory to a two-dimensional sigma model with Hitchin target. For theories with gravity see [SX74](SUPPLEMENTAL_05_RELATIONS.md#sx74) |
| Classification | Record the global gauge group, allowed line operators and duality frame |
| Realization | Wilson and ’t Hooft line operators motivate the electric and Hecke descriptions |

**G** Gauge fields form families modulo gauge transformations. **T** Weights and coweights exchange under dual root data. **Cn** Line defects need a specified representation before discussing operator spectra. **Sch** Brane categories enter through the proposed physical correspondence.

**Bridge.** Physical prediction. Electric–magnetic duality, a duality of theories in the sense (f) of [SX41](SUPPLEMENTAL_05_MEANINGS.md#sx41), motivates the comparison of categories in the compactified theory. [LI06](CLASSIFIERS_07_GEOMETRIC.md#li06) has independent mathematical hypotheses and proof. The twist is the block-diagonal homomorphism (A,B) ↦ diag(A,B) from Spin(4) = SU(2) × SU(2) to the R-symmetry group Spin(6) = SU(4). It leaves one supercharge of each chirality invariant. Their combinations form a family with parameter t in ℂℙ¹, and the twisted theory depends on the coupling τ of [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) and on t through Ψ = Re τ + i Im τ (t²−1)/(t²+1) only. The twist turns four of the six scalars into a one-form φ, and a Wilson line may use the gauge connection ∇ plus a multiple of φ. Such a line is invariant only for ∇ ± iφ at t = ±i, where Ψ = ∞. Pure ’t Hooft lines are invariant only at Ψ = 0, where they act by the Hecke correspondences of [LC08](CLASSIFIERS_06_GEOMETRY.md#lc08).

**Loss.** A Lie algebra alone omits the global form and therefore the lattice of allowed charges.

**Check.** A fundamental SU(2) Wilson representation has central element −I acting by −1. It cannot descend to SO(3). Changing the global form changes the available Wilson lines.

## LI11

**Absolute — Speculative absolute arithmetic geometry — Shtukas over $\operatorname{Spec}\mathbb Z$** · Q07-010 · MSC2020 14G25 14C15 14F30

Candidate global coefficient geometry over Spec ℤ · [T27](FAMILIES_16_30.md#t27) · [T36](FAMILIES_31_45.md#t36) · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands incarnation |
|---|---|
| Structure | Keep the proposed adèle class scaling model, motivic input and local shtuka targets distinct |
| Symmetry | Seek tensor-compatible transport around prime orbits |
| Dimension | Neither the global classifier dimension nor any universal floor is established |
| Classification | Require a test category, descent and a rule for specializing objects and morphisms |
| Realization | At good p compare realized return maps with Frobenius and specify integral local data separately |

**G** Define how the candidate varies in families. **T** Transport must respect tensor products and duals. **Cn** Scaling periods encode log p. **Sch** The required localization and comparison functors remain open.

**Bridge.** Proposal. Seek a tensor functor from a specified motivic category to absolute coefficients and specialization at p compatible with [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) in its range. [LC22](CLASSIFIERS_06_REALIZATIONS.md#lc22) gives a necessary Artin test.

**Loss.** A period gives no coefficient endomorphism. Even matching all the displayed scalar checks leaves descent, integral lattices and local modifications unresolved.

**Check.** At 3 let χ be the sign line from [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01). Its return scalar must be −1. The scalar on χ ⊗ χ must be +1 and agree with the unit under a chosen identification. The checks concern the same orbit of length log 3.

### Sources and related records

[Quantum program](https://arxiv.org/abs/1601.05279) · Bogdanova, [Whittaker coefficients in quantum geometric Langlands at irrational level (after OpenAI)](https://www.math.upenn.edu/events/whittaker-coefficients-quantum-geometric-langlands-irrational-level-after-openai), abstract of a talk (2026), [OpenAI Math index](https://kisonecat.github.io/openai-math/all.html), No. 069, and Liu, [Notes on generative AI for mathematical research](https://arxiv.org/abs/2611.29811) (2026), §6.4.1, for the announced proof in LI09 · Gaitsgory, [Twisted Whittaker model and factorizable sheaves](https://arxiv.org/abs/0705.4571) (2008), for irrational levels in LI08 · [Fundamental local equivalences](https://arxiv.org/abs/1907.03204) · [Kapustin–Witten](https://arxiv.org/abs/hep-th/0604151) · Gaitsgory and Lysenko, *Parameters and duality for the metaplectic geometric Langlands theory* (2018) · [Hitchin system](CLASSIFIERS_06_GEOMETRY.md#lc11) · [Absolute proposal](OBJECTS_22_SHTUKAS.md#ma07).
