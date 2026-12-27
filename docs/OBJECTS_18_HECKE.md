# O18 · Modification spaces and Hecke correspondences

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

AM-IDs distinguish models of O18 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## AM08

**affine Grassmannians** · O18-008 · MSC2020 14M15 14D24

Equal characteristic GL_n affine Grassmannian · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Fix a coordinate z over a field k. Take the fpqc quotient GL_n(R((z)))/GL_n(R[[z]]) after sheafification. [LC06](CLASSIFIERS_06_GEOMETRY.md#lc06) takes every connected reductive group in place of GL_n |
| Symmetry | Positive loops change ambient integral coordinates |
| Dimension | For dominant μ the Schubert cell has dimension Σ over i<j of (μᵢ−μⱼ). Bounds matter. The closure of the cell, a Schubert variety as in [Y30](OBJECTS_10_INCIDENCE.md#y30), adds the cells of all dominant λ ≠ μ with the same sum and λ₁+…+λᵢ ≤ μ₁+…+μᵢ for all i |
| Classification | Points describe lattices in the punctured trivial bundle, locally between zᴺ and z⁻ᴺ times the standard lattice |
| Realization | A trivialization of the source on the disc identifies the local modification parameter with a lattice |

**G** Use families of lattices with locally free finite truncations. **T** Geometric Satake uses positive-loop equivariant perverse sheaves with convolution and appropriate coefficients. **Cn** Over a finite field, spherical convolution acts on functions. **Sch** Intersection complexes on Schubert closures encode bounds.

**Check.** For n=2 and L₀ standard, zL₀ ⊂ L ⊂ L₀ with colength one is a line in L₀/zL₀. The (1,0) locus is ℙ¹.

## AM13

**affine Grassmannians** · O18-008 · MSC2020 14G45 14D20

Mixed characteristic de Rham Grassmannian · [T29](FAMILIES_16_30.md#t29) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Choose an algebraically closed perfectoid untilt C over ℚ_p. Write B⁺ for its positive de Rham period ring, ξ for a uniformizer, B for its fraction field |
| Symmetry | GL_n(B⁺) preserves the standard lattice |
| Dimension | For the single colength-one bound the flag variety has dimension n−1 |
| Classification | At this point take GL_n(B)/GL_n(B⁺). Families use the relative period rings and sheafification on perfectoid tests |
| Realization | Gluing across the untilt divisor modifies a bundle on the Fargues–Fontaine curve |

**G** Retain the untilt when varying tests. **T** Lattices for representations must respect tensors for a general reductive group. **Cn** No locally compact Haar model assumed for this period ring quotient. **Sch** The bounded loci admit a diamond description.

**Check.** Between ξL₀ and L₀, colength one amounts to a hyperplane over C since B⁺/ξ=C. This calculation does not describe every higher bound.

## AM09

**Hecke stacks** · O18-009 · MSC2020 14D24 14H60 14D23

One-leg Hecke stack on a smooth projective curve C · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | A section x and rank n bundles E,E′ with an isomorphism off its graph. Fix the upward elementary bound E ⊂ E′ with line quotient on the graph |
| Symmetry | Isomorphisms of both bundles commute with the modification |
| Dimension | Relative dimension n−1 over fixed source and leg, plus one if the leg moves |
| Classification | The two projections to the bundle stack remember source and target separately. [LC08](CLASSIFIERS_06_GEOMETRY.md#lc08) allows other groups and several legs |
| Realization | Over fixed (E,x), choose a line in E(x)/E and take its inverse image in E(x) |

**G** On tests the line must be a subbundle with locally free quotient. **T** The determinant gains the divisor x. **Cn** Over finite fields the correspondence gives a summation operator with chosen counting convention. **Sch** Pull back along source, tensor with a kernel and push forward along target.

**Check.** For n=1 there is a unique upward modification at x with source identified. The target is E(x), of degree one higher for a geometric point. In the convention of [AM08](OBJECTS_18_HECKE.md#am08) the upward step has type (0,…,0,−1), and its kernel belongs to the dual of the standard representation.

## AM14

**Hecke stacks** · O18-009 · MSC2020 11F32 14K02

Cyclic prime-degree isogeny span over ℚ · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Use [AM03](OBJECTS_18_MODULAR.md#am03) at prime ℓ between two level-one elliptic stacks |
| Symmetry | Automorphisms preserving the subgroup act on the quotient. Dual isogeny reverses the span |
| Dimension | Source fibers are finite étale of degree ℓ+1 |
| Classification | Send (E,H) to E and E/H respectively |
| Realization | Index-ℓ sublattices up to homothety give the adjacent vertices in the PGL₂ tree [W14](OBJECTS_11_BUILDINGS.md#w14) |

**G** An identified source keeps each subgroup separately. **T** The isogeny induces an isomorphism on rational first cohomology with polarization scaling. **Cn** Use the unnormalized sum over H. **Sch** Pullback from the target and trace to the source give an operator on constant coefficients.

**Check.** The constant function 1 goes to ℓ+1 even if two targets are isomorphic. This counts isogenies by kernel. AM09 instead changes a bundle on a fixed curve.

**References.** Yun, [Introduction to Shtukas and their moduli](https://arxiv.org/abs/2411.10248), Scholze and Weinstein, [Berkeley Lectures](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf), lectures 19–21, Mirković and Vilonen, [Geometric Langlands duality and representations of algebraic groups over commutative rings](https://arxiv.org/abs/math/0401222), for geometric Satake in AM08, and Diamond and Shurman, *A First Course in Modular Forms*, chapter 5.
