# Analytic stacks, arc-descent and Berkovich motives

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DC-IDs distinguish models of O16 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

DC10 fixes the light condensed convention for analytic rings. DC12 uses the Banach-ring arc-site of Scholze’s Berkovich motives. These tests differ from the v-site in [Z08](OBJECTS_13_DESCENT.md#z08). Neither occurrence of the word analytic by itself selects a site.

## DC10

**analytic stacks** · O16-010 · MSC2020 18F20 46M15 18N60

Affine analytic stacks in the Clausen–Scholze setting · [T35](FAMILIES_31_45.md#t35) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general an analytic ring is a pair A = (A^▷, D(A)). Here A^▷ is a light condensed commutative ring, animated or a connective E∞-ring, and D(A) is a full subcategory of the derived category of condensed A^▷-modules, the complete modules. It is closed under limits, colimits and internal Hom(K,−) for every condensed K, it contains A^▷, and the left adjoint of its inclusion, the completion, preserves connective objects. A map A → B is a map of rings A^▷ → B^▷ for which complete B-modules are complete over A. Such maps form a space. Two analytic rings are the same if an isomorphism of rings identifies their complete modules. A ring can have several structures. All condensed modules give one. On ℤ[T] the modules solid over ℤ and those solid over ℤ[T] give two more, see [DC08](OBJECTS_16_CONDENSED.md#dc08). On ℝ there is a p-liquid one for each 0 < p ≤ 1, see [DC09](OBJECTS_16_CONDENSED.md#dc09). The affine stack AnSpec A is the functor B ↦ Map(A,B). The stacks glued from affine ones are defined in [DC20](OBJECTS_16_ANALYTIC.md#dc20). The table keeps the affine case.

| Principle | Model under review |
|---|---|
| Structure | Use an analytic ring A with its underlying light condensed ring and the specified symmetric monoidal localization onto complete modules D(A). Record both pieces. Use the associated analytic affine as the stack example. |
| Symmetry | Equivalences respect the analytic structure, including the class of complete modules. |
| Dimension | The analytic coefficient category supplies no automatic Krull or manifold dimension. |
| Classification | Compare affine presentations by equivalences of analytic rings in this convention. A general stack also requires the chosen analytic descent theory. |
| Realization | For an affine, the assignment of complete coefficients gives the first categorical level in the comparison to [DC11](OBJECTS_16_OPERATIONS.md#dc11). |

**G** On an analytic affine test B use the space of analytic ring maps from A to B. **T** The completed tensor product and unit belong to the input. A field-valued fiber functor is extra data. **Cn** Completeness in this sense does not provide a complex C*-norm. **Sch** Pullback along an analytic ring map uses extension of scalars and the target completion.

**Check.** Completion for the solid structure on ℤ sends ℝ to 0. In a solid group every null sequence has a sum, given by the extension to ∏ℤ, and adding consecutive terms in pairs does not change it. The sequence 1, 1/2, 1/2, 1/4, 1/4, 1/4, 1/4, … with 2ᵏ terms 2⁻ᵏ tends to 0 in ℝ. Let S be its sum in the completion of ℝ. The terms after the first, added in pairs, give the same sequence again, so S = 1+S and 1 = 0 in this ring. For the p-liquid structure ℝ is complete, and a null sequence need not have a sum, as this one shows.

## DC12

**arc-stacks** · O16-012 · MSC2020 18F10 14G22 18N60

Small arc-stacks on Banach rings · [T33](FAMILIES_31_45.md#t33) · [T28](FAMILIES_16_30.md#t28) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Use small sheaves of spaces for the arc-topology on opposite Banach rings. A family A → B_i covers if finitely many induced maps of the Berkovich spectra of [Z21](OBJECTS_13_AFFINOIDS.md#z21) jointly surject onto ℳ(A). Fix size bounds for tests. |
| Symmetry | Self-equivalences respect all restriction maps and coherent descent. |
| Dimension | Distinguish the topology of ℳ(A) from cohomological dimensions of coefficient functors. |
| Classification | Use equivalence after arc-sheafification. This topology is not subcanonical. |
| Realization | The affine arc-sheaf ℳ_arc(A) is the sheafification of the functor of bounded ring maps out of A. The ordinary spectrum ℳ(A) supplies the cover test. |

**G** On Banach field probes one may extend the field to lift a map through a covering family. **T** A lift of a seminorm does not determine a tensor fiber functor on motivic coefficients. **Cn** A multiplicative seminorm is different from a state on a complex operator algebra. **Sch** Arc-hypersheaves of complexes on the slice over X supply the ambient coefficients of DC17.

**Check.** Let A be a Banach field with an added square-zero variable ε, using the sum norm on the two coefficients. Every multiplicative seminorm kills ε. The quotient by ε is an arc-cover, although its map on rings has a nonzero kernel.

## DC17

**arc-stacks** · O16-012 · MSC2020 14F42 14C15 18G80

Berkovich motivic coefficients on a small arc-stack X · [T44](FAMILIES_31_45.md#t44) · [T35](FAMILIES_31_45.md#t35) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Begin with arc-hypersheaves valued in the derived category of abelian groups. Take the finitary, ball-invariant objects as effective coefficients, then tensor-invert the Tate object ℤ(1). |
| Symmetry | Equivalences of the base induce equivalences of the resulting coefficient categories. |
| Dimension | Cohomological degree and Tate twist are separate indices. Neither determines the analytic dimension of X. |
| Classification | Finitary here tests filtered colimits of strictly totally disconnected Banach rings. Ball invariance compares a test Y over X with its relative closed unit ball. |
| Realization | The result is the presentable stable category D_mot(X). Record the transition from effective to stabilized coefficients. |

**G** Evaluate a candidate effective object on Y and pull back along its ball projection. **T** The invertible Tate twist supplies a tensor operation. A motivic Galois group would require additional reconstruction data. **Cn** No spectral triple is extracted by the ball-invariance condition. **Sch** In the six-functor formalism of the cited paper, exceptional operations use the allowed class of maps. For an open immersion j, extension by zero is left adjoint to restriction.

**Check.** For a ball-invariant coefficient, the two sections zero and one of the unit ball give homotopic restriction maps because both invert pullback along the projection. The two sections themselves are still distinct on an ordinary nontrivial field.

**References.** Clausen and Scholze, [Analytic Stacks](https://people.mpim-bonn.mpg.de/scholze/AnalyticStacks.html), and Scholze, [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), lecture IX, on the analytic-ring comparison. DC10 covers the affine input and [DC20](OBJECTS_16_ANALYTIC.md#dc20) the stacks glued from it. For DC12 and DC17 see Scholze, [Berkovich Motives](https://people.mpim-bonn.mpg.de/scholze/BerkovichMotives.pdf), Definitions 1.1–1.2, 1.11, 3.1 and Proposition 9.4.

## DC20

**analytic stacks** · O16-010 · MSC2020 18F20 14A30 18N60 14G22

General analytic stacks glued from analytic affines · [T35](FAMILIES_31_45.md#t35) · [T34](FAMILIES_31_45.md#t34) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | An analytic stack is an accessible functor X from the analytic rings of [DC10](OBJECTS_16_ANALYTIC.md#dc10) to spaces that respects finite products and satisfies X(A) = lim X(Aₙ) for every hypercover AnSpec A• → AnSpec A by !-able maps along which complete modules glue, so that D(A) ≅ lim D(Aₙ) under exceptional pullback. Maps are natural transformations |
| Symmetry | The A-points form a space X(A), so a point can have automorphisms. The trivial point of BG for a finite group G has the automorphism group G over every test A ≠ 0 without nontrivial idempotents |
| Dimension | None in general. Dimensions belong to classes of examples such as adic spaces and complex manifolds |
| Classification | X and Y are the same if some map is an equivalence on every analytic ring. The category D(X) alone is not enough: over ℂ both BC₂ and two points have D(ℂ) × D(ℂ), and only the tensor products differ |
| Realization | D(X) is the limit of D(A) over all maps AnSpec A → X. It carries pullback, pushforward, tensor product and internal Hom, and exceptional functors for the !-able maps of stacks as in [DC21](OBJECTS_16_OPERATIONS.md#dc21) |

**G** X(A) is the space of maps AnSpec A → X. Affine stacks embed the opposite of the category of analytic rings fully faithfully, because complete modules glue along the covers, and with them the unit A^▷. **T** Pullback along a point AnSpec A → X is a symmetric monoidal functor D(X) → D(A). Recovering X from such functors needs further hypotheses. **Cn** A light profinite set S gives AnSpec C(S,ℤ), with the locally constant functions as ring and all condensed modules complete. Gluing gives a stack for each compact metrizable space. No norm on functions and no Hilbert space enters. **Sch** The coefficients decide which families cover. One scheme gives several analytic stacks, according to the complete modules chosen on its rings: all condensed modules, those solid over ℤ, or those solid over the ring itself.

**Maps of affines.** Let A → B be a map of analytic rings and f: AnSpec B → AnSpec A. Pullback f^∗ sends M to the completion over B of M ⊗ B^▷, with the tensor product over A^▷, and f_∗ is restriction of scalars. The map f is *proper* if B has the induced structure: a B^▷-module is complete over B as soon as it is complete over A. It is an *open immersion* if f^∗ is a localization with a left adjoint f_! that satisfies f_!(N ⊗ f^∗M) = f_!N ⊗ M. Then there is an idempotent algebra C in D(A), the functions on the closed complement, and D(B) consists of the M with Hom(C,M) = 0. It is *!-able* if f = p∘j with j an open immersion and p proper. In this case f_! = p_∗j_!, and f^! is its right adjoint.

**Covers.** A cover of AnSpec A is a finite family of !-able maps for which complete modules glue along the Čech nerve. For finitely many open immersions into AnSpec A with complementary algebras C₁, …, Cₙ the pullbacks are jointly conservative exactly if C₁ ⊗ … ⊗ Cₙ = 0, and then complete modules glue. A proper map A → B gives a cover too if A^▷ is a retract of a finite iterated extension of complete B-modules in D(A). Such maps are called descendable.

**Conventions.** Four conditions are in use. The weakest asks for the limit along Čech nerves of covers only. The strongest asks for it along all hypercovers by covers, see [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40), whether or not complete modules glue along them. The condition of the Structure row lies between them. So does the one of Anschütz, Bosco, Le Bras, Rodríguez Camargo and Scholze, who ask that X sends every countably presented !-equivalence to an equivalence. A map of functors on the category of affines with !-able maps is a !-equivalence if every base change of every iterated diagonal of it induces an equivalence of complete modules under exceptional pullback. All four agree for functors whose values are n-truncated for some n. Accessible is a condition of size: X commutes with κ-filtered colimits for some cardinal κ. Rings are light condensed as in [DC10](OBJECTS_16_ANALYTIC.md#dc10). Schemes, adic spaces, complex-analytic spaces and light condensed sets all give examples.

**Evidence.** Clausen and Scholze, [Analytic Stacks](https://people.mpim-bonn.mpg.de/scholze/AnalyticStacks.html) (lecture course, 2023–24). The definition by hypercovers is written down by Kedlaya, [Notes on condensed mathematics](https://kskedlaya.org/condensed/sec_analytic_stacks2.html), section 21, after lecture 19 of this course, for functors with values in sets. For the definition by !-equivalences see Anschütz, Bosco, Le Bras, Rodríguez Camargo and Scholze, [Analytic de Rham stacks of Fargues–Fontaine curves](https://arxiv.org/abs/2510.15196) (2025). For solid coefficients and the six operations see Rodríguez Camargo, [The analytic de Rham stack in rigid geometry](https://arxiv.org/abs/2401.07738) (2024) and [Notes on Solid Geometry](https://arxiv.org/abs/2603.03012) (2026).

**Loss.** The ring of functions forgets the complete modules: AnSpec(ℤ[T],ℤ)□ and AnSpec ℤ[T]□ both have the ring ℤ[T], and the second is an open part of the first, the unit disc. Rings with all condensed modules complete are too few as tests: AnSpec ℤ□ has no point with values in such a ring other than 0.

**Check.** In AnSpec(ℤ[T,T⁻¹],ℤ)□ the unit disc of T, where modules are solid over ℤ[T], and the unit disc of T⁻¹, where they are solid over ℤ[T⁻¹], are open with complementary algebras ℤ((T⁻¹)) and ℤ((T)). Write V = T⁻¹ in the first and U = T in the second. The solid tensor product over ℤ is ℤ[[U,V]][1/UV], and over ℤ[T,T⁻¹] one divides by 1−UV. This is a unit with inverse ΣUⁿVⁿ, so the product is 0 and the two discs cover. One disc alone does not cover, because ℤ((T⁻¹)) is not 0.
