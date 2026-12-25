# Diamonds, v-descent and Artin v-stacks

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Work on Perf, perfectoid spaces in characteristic p, in a fixed universe. Use set-valued sheaves and groupoid-valued stacks. For étale cohomological smoothness use torsion coefficients of characteristic ℓ different from p in the Fargues–Scholze convention.

## Z08

**v-sheaves** · O13-008 · MSC2020 18F20 14G45

v-sheaf of sets · [T33](FAMILIES_31_45.md#t33) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | For a v-cover every quasi-compact open of the target is the union of images of finitely many quasi-compact opens in members of the family. Require unique gluing of compatible sections. |
| Symmetry | Natural automorphisms act on sections. Individual sections have no additional arrows. |
| Dimension | A general v-sheaf carries no default geometric dimension. |
| Classification | Use natural isomorphism on all tests, including tests with nontrivial covers. |
| Realization | A perfectoid space of characteristic p represents a v-sheaf by subcanonicity. A perfectoid space over ℚ_p enters through its tilt. |

**G** Evaluate on S and compare with the equalizer on a cover and its double overlap. **T** Set-valued descent does not specify a linear tensor category. **Cn** The descent condition selects no operator algebra. **Sch** Sheafification enforces local equality and gluing.

**Check.** For S covered by two copies of itself by the identity, a matching pair must be (a,a). The equalizer is F(S) for every presheaf F, since this cover is split. For S = S₁ ⊔ S₂ with nonempty parts a v-sheaf needs F(S) = F(S₁) × F(S₂). The presheaf with two values on nonempty tests and one on ∅ fails, with two sections instead of four.

## Z07

**diamonds** · O13-007 · MSC2020 14G45 18F20

Diamond on Perf · [T29](FAMILIES_16_30.md#t29) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | A pro-étale sheaf presented as X/R for a perfectoid X with a pro-étale equivalence relation R represented by a perfectoid space. Both projections are pro-étale. Every diamond is a v-sheaf. |
| Symmetry | An equivalence relation is a subobject of X × X. Its quotient has no residual stabilizer groups at sections. |
| Dimension | For a spatial diamond one can measure chains of specializations on the underlying spectral space. |
| Classification | Compare sheaves independently of the chosen presentation. |
| Realization | A mixed-characteristic analytic adic space gives a diamond using untilts as in [Z15](OBJECTS_13_PERFECTOID.md#z15). |

**G** A point of Spd ℚ_p on S is an isomorphism class of untilts over ℚ_p with the tilt identified with S. **T** Finite étale objects over connected examples support Galois fiber functors. **Cn** Forgetting to an orbit set alone loses sheaf data. **Sch** Suitable diamonds support étale coefficient categories and pullbacks.

**Check.** The relation identifying the two copies of each point in X ⊔ X has quotient X. In contrast the trivial action of a nontrivial group on a nonempty X yields a stack with nontrivial automorphisms if the action groupoid is retained.

## Z09

**v-stacks** · O13-009 · MSC2020 14D23 18F20

v-stack in groupoids · [T32](FAMILIES_31_45.md#t32) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | Objects glue up to coherent isomorphism and arrows satisfy descent. On triple overlaps the gluing isomorphisms satisfy a cocycle condition. |
| Symmetry | An object can have an automorphism sheaf, visible in the inertia stack. |
| Dimension | Assign a dimension only after specifying extra geometric hypotheses and a convention. |
| Classification | Compare by equivalence of stacks over Perf. |
| Realization | For a finite constant group H take BH classifying H-torsors locally trivial for the v-topology. |

**G** An S-test is a torsor and an arrow is an equivariant isomorphism. **T** Linear representations of H yield associated locally constant coefficients on BH. **Cn** A finite stabilizer admits a group C*-algebra after choosing complex coefficients. **Sch** Descent along the trivializing cover imposes equivariance.

**Check.** For H of order two, the trivial torsor on a nonempty connected test has two automorphisms. The sheaf of locally defined isomorphism classes is terminal and loses both the group law and the distinction between arrows.

## Z10

**Artin v-stacks** · O13-010 · MSC2020 14G45 14D23

Artin v-stack in the sense of Fargues and Scholze · [T32](FAMILIES_31_45.md#t32) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | A small v-stack with diagonal representable in locally spatial diamonds and a surjective separated cohomologically smooth atlas from a locally spatial diamond. |
| Symmetry | Pulling back the diagonal produces the sheaf of isomorphisms between two objects. |
| Dimension | Use the ℓ-dimension d of a cohomologically smooth map f, for which f^!𝔽_ℓ is locally 𝔽_ℓ[2d]. It can vary between components. |
| Classification | Existence of a qualifying atlas is a property of the stack. Different atlases may present the same stack. |
| Realization | A locally spatial diamond itself has an identity atlas. |

**G** Pull back the atlas to a test object and compare its lifts over overlaps. **T** An atlas alone does not supply a Tannakian fiber functor. **Cn** An analytic groupoid realization would require extra data. **Sch** Cohomological smoothness controls extraordinary pullback by an invertible dualizing twist in the applicable formalism.

**Check.** Over a fixed perfectoid point S, the trivial torsor gives a finite étale surjective atlas S → S × BH for finite constant H. Its self-intersection is S × H. The relative dimension is zero although inertia can be nontrivial.

## Z19

**Artin v-stacks** · O13-010 · MSC2020 14D20 14G45 14D23

The bundle stack on the relative Fargues–Fontaine curve · [T32](FAMILIES_31_45.md#t32) · [T29](FAMILIES_16_30.md#t29) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Fix a connected reductive G over ℚ_p. On perfectoid bases S over the algebraic closure of 𝔽_p consider G-bundles on the relative curve X_S. |
| Symmetry | Each bundle has its own automorphism v-sheaf. |
| Dimension | The stack is cohomologically smooth of dimension zero in the Fargues–Scholze sense. In the same sense the stratum of b in B(G) has dimension −⟨2ρ, ν_b⟩, with 2ρ the sum of positive roots and ν_b the dominant Newton point. This is 0 exactly for basic b. Over a geometric point the schematic curve has Krull dimension one. |
| Classification | Geometric isomorphism classes over algebraically closed perfectoid fields are indexed by B(G), the set of Frobenius-conjugacy classes over the completed maximal unramified extension. |
| Realization | For GL_n use rank-n vector bundles. See [Z12](OBJECTS_13_CURVES.md#z12). |

**G** Base change S′ → S pulls bundles back to X_S′. **T** A G-bundle yields an exact tensor functor from representations to associated vector bundles. **Cn** Automorphism groups of basic bundles lead to locally profinite representation theory. **Sch** Sheaves on the stack retain stabilizer actions and admit Hecke operations.

**Check.** For GL₁, geometric line bundles are indexed by integral degree. An isocrystal of slope λ gives a bundle of slope −λ, so the class of b has degree −v(b) for the p-adic valuation v. Multiplication by ℚ_p× acts on each line, so the integer degree alone cannot describe the stack.

**References.** Scholze, [Étale cohomology of diamonds](https://arxiv.org/abs/1709.07343), §§8–12 and 15, and Fargues–Scholze, [Geometrization of the Local Langlands Correspondence](https://arxiv.org/abs/2102.13459), Definition IV.1.1 and chapters III–V. Z19 concerns the local bundle stack. The global function-field bundle stack uses a different base.
