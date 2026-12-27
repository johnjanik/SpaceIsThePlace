# Tensor reconstruction, Langlands duality and geometric Satake

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W11

**representation categories** · O11-011 · MSC2020 18M25 20G05

Finite-dimensional rational representations of a complex reductive group G · [T45](FAMILIES_31_45.md#t45) · [T26](FAMILIES_16_30.md#t26) · [T23](FAMILIES_16_30.md#t23)

**Range.** In general the category depends on coefficients and the class of representations, with intertwiners as maps. (a) For an affine group scheme G over a field k: finite-dimensional comodules of 𝒪(G). They form a neutral Tannakian category, which returns G ([PH27](CLASSIFIERS_08_DUALITIES.md#ph27)). It is semisimple for G reductive in characteristic 0, not for 𝔾_a, nor for SL₂ in characteristic p: xᵖ and yᵖ span a submodule without complement in the forms of degree p. (b) For a compact group: finite-dimensional continuous complex representations. Tensor automorphisms of the forgetful functor form its complexification, the unitary ones the group. (c) For a locally compact group: strongly continuous unitary representations, with bounded intertwiners. (d) For reductive groups over non-Archimedean local fields: smooth complex representations, where vectors have open stabilizers. (e) For real reductive groups with maximal compact K: admissible (𝔤,K)-modules, sums of irreducible representations of K, each finitely often, with a compatible action of 𝔤. The table takes (a) for G reductive over ℂ.

| Principle | Model under review |
|---|---|
| Structure | Rep(G) with intertwiners, symmetric tensor product, duals, unit and exact faithful complex-linear forgetful fiber functor ω is neutral Tannakian. |
| Symmetry | Tensor automorphisms of ω recover G as a group functor. |
| Dimension | Individual dimensions are dim ω(V). The category has no single manifold dimension. |
| Classification | Equivalences respecting the symmetric tensor structure and fiber functor recover isomorphic groups. |
| Realization | For connected G with a chosen Borel and torus the simples are indexed by dominant characters. |

**G** On a complex algebra R take tensor automorphisms after extending ω to R. **T** Naturality and compatibility with unit and tensor product encode the reconstruction. **Cn** Restriction to a maximal compact subgroup permits invariant Hermitian forms, an additional analytic choice. **Sch** Finite-rank vector bundles on BG model these representations by descent.

**Check.** The standard two-dimensional SL₂ representation does not descend to PGL₂ since −I acts by −1. Its symmetric square descends, illustrating the information in the weight lattice.

## W12

**Langlands dual groups** · O11-012 · MSC2020 20G07 11F70

Connected complex dual group of a split connected reductive group · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Swap X with Y and roots with coroots in the based root datum [W16](OBJECTS_11_ROOTS.md#w16). |
| Symmetry | The Weyl groups identify via corresponding reflections. A pinning lifts automorphisms of the based root datum to the dual group. |
| Dimension | Rank and root count are preserved, hence so is algebraic dimension. |
| Classification | The dual datum determines the complex dual group up to isomorphism. Dualizing twice restores the datum. |
| Realization | The full L-group, defined in [PH34](CLASSIFIERS_08_CORRESPONDENCES.md#ph34), additionally involves a Galois or Weil group with specified action, trivial on the dual group in the split convention here. |

**G** Dual torus points over ℂ are homomorphisms from Y to ℂ×. **T** Dominant cocharacters of G label irreducible representations of its dual. **Cn** Spherical convolution gives an analytic route to dual-group characters under the unramified Satake isomorphism. **Sch** W17 provides a geometric tensor category whose fiber functor reconstructs the dual.

**Check.** SL₂ and PGL₂ exchange places. GL_n is self-dual up to isomorphism. For n ≥ 3 types B_n and C_n interchange, with the isogeny type fixed by the lattices.

## W17

**Langlands dual groups** · O11-012 · MSC2020 14D24 20G05 32S60

Classical geometric Satake for complex connected reductive G · [T45](FAMILIES_31_45.md#t45) · [T26](FAMILIES_16_30.md#t26) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Use the affine Grassmannian Gr_G = G(ℂ((t)))/G(ℂ[[t]]) on complex points and its ind-scheme model. Take positive-loop-equivariant perverse sheaves with complex coefficients and support in finitely many orbits. |
| Symmetry | Positive-loop orbits are indexed by dominant cocharacters λ. |
| Dimension | Orbit dimension is ⟨2ρ,λ⟩ over ℂ for 2ρ the sum of positive roots. There is no uniform finite bound for semisimple groups of positive rank. |
| Classification | Geometric Satake identifies this convolution category with Rep of the complex dual group. Orbit closure intersection complexes correspond to irreducibles. [LC07](CLASSIFIERS_06_GEOMETRY.md#lc07) names the versions for other coefficients and base fields. |
| Realization | A point describes a G-bundle on the formal disc with a trivialization on the punctured disc, hence a local modification. |

**G** On test algebras use the fpqc sheaf quotient of loops by positive loops. **T** Total cohomology with the parity-adjusted symmetric constraint gives the ordinary tensor fiber functor. **Cn** The sheaf equivalence by itself supplies no canonical C*-norm. **Sch** Convolution uses successive modifications. Fusion supplies the commutativity constraint.

**Check.** For PGL₂ the fundamental coweight has pairing one with the positive root. The minuscule orbit is a closed ℙ¹. Its shifted constant sheaf has total cohomology of dimension two and corresponds to the standard module of dual SL₂. Compare the finite flag [W06](OBJECTS_11_FLAGS.md#w06).

**References.** Deligne and Milne, *Tannakian Categories*, Proposition 2.8 and Theorem 2.11, Milne, [Reductive Groups](https://www.jmilne.org/math/CourseNotes/RG.pdf), and Mirković and Vilonen, [Geometric Langlands duality and representations of algebraic groups over commutative rings](https://arxiv.org/abs/math/0401222). Borel, *Automorphic L-functions* (1979), defines the L-group with its Galois action and uses the Satake isomorphism in the unramified case, and Gross, *On the Satake isomorphism* (1998), treats this isomorphism for split groups, both for W12. Bernstein and Zelevinsky, *Representations of the group GL(n,F) where F is a non-Archimedean local field* (1976), define smooth representations, and Bernstein and Krötz, [Smooth Fréchet globalizations of Harish-Chandra modules](https://arxiv.org/abs/0812.1684) (2014), treat (𝔤,K)-modules, both for W11. W17 uses characteristic-zero coefficients. This example concerns local modifications and supplies no global arithmetic shtuka construction.
