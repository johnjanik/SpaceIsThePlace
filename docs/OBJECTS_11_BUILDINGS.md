# Bruhat–Tits buildings and the rank-one tree

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W07

**Bruhat--Tits buildings and trees** · O11-007 · MSC2020 51E24 20G25

Reduced affine building of PGL_n over a non-Archimedean local field F, n ≥ 2 · [T23](FAMILIES_16_30.md#t23) · [T29](FAMILIES_16_30.md#t29) · [T10](FAMILIES_01_15.md#t10)

**Range.** In general the building of a connected reductive group over F, reduced and enlarged, is defined in [W20](OBJECTS_11_BUILDINGS.md#w20). The table is the case PGL_n. The groups GL_n(F) and SL_n(F) act on the same space through PGL_n(F). GL_n(F) is transitive on the vertices, and SL_n(F) has n orbits, separated by the valuation modulo n of the determinant of a basis of L. The enlarged building of GL_n is the set of norms on Fⁿ, the functions α from Fⁿ to ℝ ∪ {∞} with α(x+y) ≥ min(α(x),α(y)), α(cx)=v(c)+α(x), and α(x)=∞ only for x=0. A lattice L gives the norm that sends x ≠ 0 to the largest m with x ∈ πᵐL. Norms up to an additive constant are the points of the reduced building. For n=1 this is a point and the enlarged building is a line. For a central division algebra D over F the lattices over the valuation ring of D in Dᵐ give in the same way the building of GL_m(D), of dimension m−1. The table takes the reduced building.

| Principle | Model under review |
|---|---|
| Structure | Let 𝒪 be the valuation ring and π a uniformizer. Vertices are homothety classes of full 𝒪-lattices in Fⁿ. Simplices arise from strict chains between L and πL with endpoints identified up to scale. |
| Symmetry | PGL_n(F) acts on classes. The stabilizer of the standard vertex is PGL_n(𝒪). |
| Dimension | Apartment and building dimension n−1, the split rank of PGL_n. The scalar direction has been removed. |
| Classification | Retain the action, facet incidence and apartment system. Vertex orbits alone lose adjacency. |
| Realization | In a chosen basis e_i the lattices with basis π^{k_i}e_i give exponent vectors (k_i) in ℤⁿ modulo common translation. The norm of such a lattice has the value −k_i at e_i, and x_i=−k_i are its coordinates in the apartment of [W20](OBJECTS_11_BUILDINGS.md#w20), with the affine walls x_i−x_j = m for integral m. |

**G** Lattices give integral models of a fixed generic vector space. **T** A lattice in one representation is only part of a tensor-compatible system. **Cn** Compact open stabilizers define convolution algebras using Haar measure. **Sch** Equivariant coefficient systems on faces give cellular chain complexes.

**Check.** For n = 3 the link of a vertex records lines and planes of the three-dimensional residue vector space and their incidence. Its edges give triangles through that vertex.

## W14

**Bruhat--Tits buildings and trees** · O11-007 · MSC2020 51E24 22E50

Bruhat–Tits tree of PGL₂(F) for a non-Archimedean local field F · [T29](FAMILIES_16_30.md#t29) · [T10](FAMILIES_01_15.md#t10) · [T03](FAMILIES_01_15.md#t03)

**Range.** In general the reduced building of a connected reductive group G over F ([W20](OBJECTS_11_BUILDINGS.md#w20)) has dimension one exactly if the derived group of G has F-rank one, and then it is a tree. The tree is locally finite. Its vertices have two types, neighbors have different types, and the vertices of the two types have qᵃ+1 and qᵇ+1 neighbors with integers a, b ≥ 1, where q is the number of elements of the residue field of F. The ends are the points of G(F)/P(F) for a minimal parabolic subgroup P. The pair (a,b) is (1,1) for SL₂ and PGL₂, (d,d) for SL₂(D) with a central division algebra D of dimension d², (3,1) for SU₃ of an unramified quadratic extension E, and (1,1) for a ramified one. For E unramified take a Hermitian form on E³ with unit determinant and let L^♯ be the dual of a lattice L. The vertices are the L with L=L^♯ and the L with πL^♯ ⊂ L ⊂ L^♯ and dim L^♯/L=2, joined by inclusion. SL₂(F) and SU₃ preserve the types, and elements of PGL₂(F) exchange them. The table takes PGL₂.

| Principle | Model under review |
|---|---|
| Structure | Choose representatives with πL strictly inside L′ strictly inside L for adjacency. Use unit edge lengths in the geometric realization. |
| Symmetry | PGL₂(F) acts transitively on vertices. The pointwise stabilizer of a standard edge is an Iwahori subgroup. |
| Dimension | One-dimensional metric tree, with zero-dimensional discrete vertex set. |
| Classification | Relative elementary divisors a,b of a pair of lattices give distance abs(a−b), independent of simultaneous exponent shift. |
| Realization | Apartments are bi-infinite geodesics. Ends identify with ℙ¹(F). |

**G** The neighbors of L correspond to lines in L/πL over the residue field. **T** The lattice graph does not specify a neutral tensor category. **Cn** The characteristic function of the first spherical double coset acts by adjacency when the vertex stabilizer has volume one. **Sch** Compactly supported functions on vertices realize compact induction from the trivial vertex-stabilizer representation.

**Check.** For residue cardinality q there are (q²−1)/(q−1) = q+1 neighbors. Over ℚ₂ every vertex has three neighbors. Scaling both basis vectors by π fixes the vertex, while scaling just one moves one edge.

**References.** Serre, *Trees*, II.1, and Abramenko and Brown, *Buildings: Theory and Applications* (2008). The tables of W07 and W14 are reduced buildings of type A. [W20](OBJECTS_11_BUILDINGS.md#w20) defines the buildings of all connected reductive groups and the enlarged buildings, with sources.

## W20

**Bruhat--Tits buildings and trees** · O11-007 · MSC2020 20G25 51E24 20E42

Buildings of reductive groups over local fields · [T23](FAMILIES_16_30.md#t23) · [T29](FAMILIES_16_30.md#t29) · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | G is a connected reductive group ([W02](OBJECTS_11_GROUPS.md#w02)) over a non-Archimedean local field F, S a maximal split torus, N its normalizer and C the largest split central torus. Y(S) denotes the cocharacter lattice of S. The apartment A is an affine space under V=(Y(S)/Y(C)) ⊗ ℝ with the action of N(F) given below. The reduced building 𝔅(G) is the quotient of G(F) × A by the relation (g,x) ~ (h,y) that some n ∈ N(F) has y=nx and g⁻¹hn ∈ U_x |
| Symmetry | G(F) acts by left multiplication. The translates gA are the apartments, one for each maximal split torus. Any two points lie in a common apartment, and G(F) is transitive on the pairs of an apartment and a chamber in it |
| Dimension | dim V, the F-rank of the derived group of G. If it is 0 the building is a point. The enlarged building is 𝔅(G) × (Y(C) ⊗ ℝ), and its dimension is the F-rank of G |
| Classification | Keep the action of G(F) with apartments and walls. G and its adjoint group have the same 𝔅, products of groups have products, and a group over a finite separable extension of F has the building of its Weil restriction to F. The complex alone does not determine F, as the equal trees of SL₂ over ℚ_p and 𝔽_p((t)) show |
| Realization | The walls cut A into facets. 𝔅(G) is a locally finite complex of products of simplices, and of simplices if the relative root system is irreducible. An inner product on V invariant under the relative Weyl group makes it a complete CAT(0) space, see [G20](OBJECTS_05_COMPARISON.md#g20) |

**G** The stabilizer in G(F) of a point of the enlarged building is the group of 𝒪-points of a smooth affine group scheme over the valuation ring 𝒪 with generic fiber G. **T** The enlarged building of GL(M) is the set of norms on the vector space M, see [W07](OBJECTS_11_BUILDINGS.md#w07), and that of Sp(M) the set of norms equal to their dual for the symplectic form. This form is extra data on M. **Cn** On the enlarged building the stabilizers of points are compact and open, and the points fixed by a compact subgroup of G(F) form a nonempty convex set. So it is a universal space for proper actions of G(F), and its equivariant K-homology maps to the K-theory of the reduced C*-algebra. **Sch** Schneider and Stuhler attach to a smooth complex representation of finite length an equivariant coefficient system on 𝔅(G) whose chain complex resolves it.

**Action and groups U_x.** Let v be the valuation of F with value 1 on a uniformizer π and Z the centralizer of S. Then z ∈ Z(F) acts on A as the translation by ν(z) with χ(ν(z))=−v(χ(z)) for all characters χ of Z over F that are trivial on C. This extends to an action of N(F) by affine maps whose linear parts give the relative Weyl group, unique up to a translation of A. On the factor Y(C) ⊗ ℝ of the enlarged building g ∈ G(F) acts as the translation by θ(g) with χ(θ(g))=−v(χ(g)) for all characters χ of G over F. Let U_a be the root group of a relative root a, see [W21](OBJECTS_11_ROOTS.md#w21). For u ≠ 1 in U_a(F) the set U_{−a}(F)uU_{−a}(F) contains exactly one element m(u) of N(F). It acts on A as a reflection. Let α_u be the affine function with linear part a that vanishes on its mirror. The mirrors are the walls, and U_x is generated by all such u, for all a, with α_u(x) ≥ 0.

**Facets.** The facets that are open in A, and their translates, are the chambers. A facet of codimension one lies in qᵈ+1 chambers, where q is the number of elements of the residue field and d ≥ 1 depends on the type of the facet. For split G always d=1. The elements of G(F) that fix a facet pointwise and lie in the kernel of the Kottwitz homomorphism form the parahoric subgroup of the facet, called an Iwahori subgroup for a chamber. If G is semisimple and simply connected, it is the whole stabilizer of the facet. The reflections in the walls of A generate an affine Weyl group, see [W19](OBJECTS_11_ROOTS.md#w19). The same construction works over every complete discretely valued field with perfect residue field. If the residue field is infinite, 𝔅(G) is not locally finite unless it is a point.

**Symplectic groups.** Let G=Sp₂ₙ preserve the symplectic form ω on F²ⁿ, and for a lattice L let L^♯ consist of the x with ω(x,L) ⊂ 𝒪. The vertices of 𝔅(G) are the lattices with πL^♯ ⊂ L ⊂ L^♯ and the simplices are the chains of such lattices under inclusion. The dimension of L^♯/L over the residue field is 0, 2, …, 2n and gives n+1 types.

**Change of field.** For a finite Galois extension E of F the building over F embeds in the fixed points of Gal(E/F) on the building over E. The two are equal if E is tamely ramified over F, and otherwise the fixed set can be larger.

**Buildings of Coxeter type.** For a Coxeter system (W,S) a building is a nonempty set 𝒞 of chambers with a map δ: 𝒞 × 𝒞 → W such that δ(c,d)=1 exactly for c=d and the following holds if δ(c,d)=w and s ∈ S. Every c′ with δ(c′,c)=s has δ(c′,d) ∈ {w, sw}, and δ(c′,d)=sw if sw is longer than w. Some c′ has δ(c′,c)=s and δ(c′,d)=sw. The set W with δ(v,w)=v⁻¹w is the thin example [K14](OBJECTS_01_INCIDENCE.md#k14). The chambers of 𝔅(G) form such a building for the affine Weyl group of A. The minimal parabolic subgroups over k of a connected reductive group over any field k form one for the relative Weyl group. A building for an affine Weyl group need not come from a reductive group. The tree with seven edges at each vertex is an example, since 6 is no power of a prime, and others exist in dimension two. The irreducible ones of dimension at least three with at least three chambers at each panel are classified by Tits.

**Evidence.** Bruhat and Tits, *Groupes réductifs sur un corps local*, I (1972) and II (1984). Tits, *Reductive groups over local fields* (1979), and Rémy, Thuillier and Werner, [Bruhat–Tits buildings and analytic geometry](https://arxiv.org/abs/1110.1362), are surveys with the relation of the table. Kaletha and Prasad, *Bruhat–Tits Theory: A New Approach* (2023). Goldman and Iwahori, *The space of 𝔭-adic norms* (1963), for GL_n. Prasad, [Finite group actions on reductive groups and buildings and tamely-ramified descent in Bruhat–Tits theory](https://arxiv.org/abs/1705.02906), for fixed points. Schneider and Stuhler, *Representation theory and sheaves on the Bruhat–Tits building* (1997). Baum, Connes and Higson, *Classifying space for proper actions and K-theory of group C∗-algebras* (1994). Abramenko and Brown, *Buildings: Theory and Applications* (2008), chapter 5, for the map δ, and Weiss, *The Structure of Affine Buildings* (2009), for the classification of Tits. Haines and Rapoport, [On parahoric subgroups](https://arxiv.org/abs/0804.3788) (2008), for the parahoric subgroups.

**Check.** Let G=Sp₄. At a vertex L=L^♯ the neighbors correspond to the lines and to the Lagrangian planes of the symplectic space L/πL over 𝔽_q, (q+1)(q²+1) of each, and each line lies in q+1 of the planes. At a vertex with dim L^♯/L=2 there are q+1 neighbors from the lines of L^♯/L and q+1 from those of L/πL^♯, and all pairs are joined. So the three types have two different links, and every edge lies in q+1 triangles, as d=1 requires. Without the duality all lattices between πL and L would count, and the result would be the building of GL₄ of dimension three.
