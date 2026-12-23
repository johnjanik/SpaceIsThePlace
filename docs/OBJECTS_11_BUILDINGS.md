# Bruhat–Tits buildings and the rank-one tree

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W07

**Bruhat--Tits buildings and trees** · O11-007 · MSC2020 51E24 20G25

Reduced affine building of PGL_n over a non-Archimedean local field F, n ≥ 2 · [T23](FAMILIES_16_30.md#t23) · [T29](FAMILIES_16_30.md#t29) · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Let 𝒪 be the valuation ring and π a uniformizer. Vertices are homothety classes of full 𝒪-lattices in Fⁿ. Simplices arise from strict chains between L and πL with endpoints identified up to scale. |
| Symmetry | PGL_n(F) acts on classes. The stabilizer of the standard vertex is PGL_n(𝒪). |
| Dimension | Apartment and building dimension n−1, the split rank of PGL_n. The scalar direction has been removed. |
| Classification | Retain the action, facet incidence and apartment system. Vertex orbits alone lose adjacency. |
| Realization | In a chosen basis diagonal lattices give exponent vectors in ℤⁿ modulo common translation. Their real apartment carries the affine walls x_i−x_j = m for integral m. |

**G** Lattices give integral models of a fixed generic vector space. **T** A lattice in one representation is only part of a tensor-compatible system. **Cn** Compact open stabilizers define convolution algebras using Haar measure. **Sch** Equivariant coefficient systems on faces give cellular chain complexes.

**Check.** For n = 3 the link of a vertex records lines and planes of the three-dimensional residue vector space and their incidence. Its edges give triangles through that vertex.

## W14

**Bruhat--Tits buildings and trees** · O11-007 · MSC2020 51E24 22E50

Bruhat–Tits tree of PGL₂(F) for a non-Archimedean local field F · [T29](FAMILIES_16_30.md#t29) · [T10](FAMILIES_01_15.md#t10) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | Choose representatives with πL strictly inside L′ strictly inside L for adjacency. Use unit edge lengths in the geometric realization. |
| Symmetry | PGL₂(F) acts transitively on vertices. The pointwise stabilizer of a standard edge is an Iwahori subgroup. |
| Dimension | One-dimensional metric tree, with zero-dimensional discrete vertex set. |
| Classification | Relative elementary divisors a,b of a pair of lattices give distance abs(a−b), independent of simultaneous exponent shift. |
| Realization | Apartments are bi-infinite geodesics. Ends identify with ℙ¹(F). |

**G** The neighbors of L correspond to lines in L/πL over the residue field. **T** The lattice graph does not specify a neutral tensor category. **Cn** The characteristic function of the first spherical double coset acts by adjacency when the vertex stabilizer has volume one. **Sch** Compactly supported functions on vertices realize compact induction from the trivial vertex-stabilizer representation.

**Check.** For residue cardinality q there are (q²−1)/(q−1) = q+1 neighbors. Over ℚ₂ every vertex has three neighbors. Scaling both basis vectors by π fixes the vertex, while scaling just one moves one edge.

**References.** Serre, *Trees*, II.1, and Abramenko and Brown, *Buildings: Theory and Applications*. These are reduced type A models. Other groups and enlarged buildings with extra central directions require separate records.
