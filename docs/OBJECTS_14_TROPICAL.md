# Tropical varieties, polyhedra and idempotent arithmetic

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DG-IDs distinguish models of O14 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use the min-plus convention of [T30](FAMILIES_16_30.md#t30) for valuations. DG13 translates to the max-plus convention of the arithmetic site.

## DG01

**Tropical varieties** · O14-001 · MSC2020 14T20 14T15

Embedded tropicalization of an integral torus subvariety · [T30](FAMILIES_16_30.md#t30) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general K is a field with a valuation v: K× → ℝ, possibly trivial, and X is a closed subscheme of a split torus 𝔾_mⁿ with ideal I. Its tropicalization is the set of w ∈ ℝⁿ such that for every nonzero Σc_u x^u in I the minimum of v(c_u)+⟨u,w⟩ occurs at least twice. Extensions of valued fields do not change the set. If K is algebraically closed and v is nontrivial, it is the closure of the coordinate valuations of the K-points. It is the support of a finite polyhedral complex with rational slopes, and of a fan if v is trivial. The multiplicity of a top cell is the sum of the lengths of the initial degeneration at its components, over an algebraically closed residue field. The Dimension row needs every component of X to have dimension d: the line 1+x+y=0 together with a point of valuation (1,1) gives three rays and an isolated point. Balanced complexes without X and abstract curves, also called tropical varieties, stand in [DG18](OBJECTS_14_TROPICAL.md#dg18), toric varieties in [DG12](OBJECTS_14_TROPICAL.md#dg12). The table keeps integral X over an algebraically closed complete K.

| Principle | Model under review |
|---|---|
| Structure | Over an algebraically closed complete nontrivially real-valued non-Archimedean field K, take the closure of coordinate valuations of the K-points and equip the top cells with tropical multiplicities. |
| Symmetry | Monomial coordinate changes with unimodular exponent matrix act integrally, and torus translation shifts valuations. |
| Dimension | For an integral d-dimensional closed subvariety the tropicalization is pure of polyhedral dimension d. |
| Classification | Compare weighted embedded complexes up to common subdivision. Balancing alone does not guarantee realizability. |
| Realization | A Laurent hypersurface gives the locus where the minimum of coefficient valuations plus exponent pairings occurs at least twice. |

**G** Test a weight by requiring that the initial ideal contain no monomial. **T** The ambient character lattice records tensor multiplication of torus characters. It omits the defining equations. **Cn** Continuous functions on the support omit cell weights. **Sch** Initial degenerations along cells carry finer geometric information than their multiplicities.

**Check.** For 1+x+y the three rays have primitive vectors (1,0), (0,1) and (−1,−1). Unit weights give sum zero. Squaring the equation as a nonreduced hypersurface keeps the support and doubles the cycle weights.

## DG12

**Tropical varieties** · O14-001 · MSC2020 14T20 14G22

Tropicalization from a Berkovich analytification · [T30](FAMILIES_16_30.md#t30) · [T29](FAMILIES_16_30.md#t29)

**Range.** In general the target is a toric variety Y with lattice N and fan Σ as in [Y08](OBJECTS_10_GROUPS.md#y08), over a complete non-Archimedean field K. For σ ∈ Σ let S_σ be the monoid of characters that are regular on the chart of σ, and give the set Hom(S_σ,ℝ∪{∞}) of monoid maps into (ℝ∪{∞},+) the topology of pointwise convergence. Faces give open subsets, and gluing gives a space Trop(Y). As a set it is the disjoint union of the vector spaces N_ℝ/span σ. Sending a seminorm to u ↦ −log|x^u| defines a continuous, proper and surjective map Y^an → Trop(Y). For a closed subscheme X of Y the image of X^an is closed. It is the union of the tropicalizations of X in the torus orbits. If X is the closure of its part in the torus, it is the closure of the tropicalization of that part. A line in ℙ² through no fixed point of the torus gives three rays with a point at infinity on each. For quasiprojective X over an algebraically closed K, X^an is the limit of these images over all closed embeddings in quasiprojective toric varieties (Payne). The table keeps a torus as target.

| Principle | Model under review |
|---|---|
| Structure | Fix the torus embedding in DG01. Evaluate each invertible coordinate at a multiplicative seminorm, then take minus its logarithm. |
| Symmetry | A monomial morphism induces the corresponding integral linear map on weights. |
| Dimension | For every closed embedding in a torus the image has dimension d, as in DG01. Projection to fewer coordinates can lower it. |
| Classification | Fibers group analytic points with equal coordinate norms. Retain the embedding when comparing maps. |
| Realization | The continuous map from the analytification has image the tropicalization in this setting. |

**G** A valued extension point gives a seminorm and hence a weight vector. **T** Products of characters give addition of weights. This retains only the values of characters. **Cn** Pullback of functions on the image gives functions constant on each fiber. **Sch** Pushforward along the continuous map can retain coefficients on inverse images of opens.

**Check.** On the analytic multiplicative group choose a nonzero a of norm less than one. The points 1 and 1+a both give weight zero. The function T−1 vanishes only at the first. Compare [Z14](OBJECTS_13_AFFINOIDS.md#z14).

## DG02

**polyhedral complexes** · O14-002 · MSC2020 52B05 14T15

Finite integral-affine polyhedral complex · [T03](FAMILIES_01_15.md#t03) · [T30](FAMILIES_16_30.md#t30)

**Range.** In general a polyhedral complex in a finite-dimensional real vector space V is a set of polyhedra, the intersections of finitely many closed half-spaces. It contains every nonempty face of its members, and two members are disjoint or meet in a common face. It may be infinite. Slopes and constants are arbitrary, and a lattice in V or a group that contains the constants is extra data. The unit cubes with integer corners in ℝⁿ form a complex. So do lattice-periodic decompositions of ℝⁿ, as in degenerations of abelian varieties. An abstract complex is glued from polyhedra by affine isomorphisms of faces, with the same condition on intersections. The unit cubes modulo (3ℤ)ⁿ give one on a torus. Some authors also glue faces of one cell. Maps are continuous and send each cell affinely into a cell. The glued topology of the Realization row is the one induced by V exactly if every point of the support has a neighborhood that meets finitely many cells. For infinitely many rays from one point it is finer. The table keeps finite complexes in ℝⁿ with integral slopes.

| Principle | Model under review |
|---|---|
| Structure | Use closed polyhedra given by integral linear inequalities with real constants. Include all faces and require pairwise intersections to be empty or common faces. |
| Symmetry | Integral-affine transformations preserving cells act on the face poset. |
| Dimension | Maximum affine dimension of a cell. Purity requires equal dimensions for all maximal cells. |
| Classification | Distinguish isomorphism of cell structures from equality after subdivision. |
| Realization | Glue the cells by their face inclusions to realize the support. |

**G** An integral-affine test on each cell must agree on intersections. **T** The face poset supplies no preferred tensor fiber functor. **Cn** Continuous functions see the compact interval in the example independently of subdivisions. **Sch** A cellular coefficient system assigns modules and compatible maps to incident faces.

**Check.** Subdivide [0,2] at 1. The number of vertices changes from two to three while the support and dimension stay fixed. The end vertices obstruct balancing as a tropical cycle in the real line.

## DG03

**idempotent semirings** · O14-003 · MSC2020 16Y60 14T10

Commutative unital idempotent semiring · [T30](FAMILIES_16_30.md#t30) · [T02](FAMILIES_01_15.md#t02)

**Range.** In general multiplication need not commute. An idempotent semiring is a set S with a commutative monoid law + with neutral element 0 and a+a=a, and a monoid law with unit 1, such that a(b+c)=ab+ac, (a+b)c=ac+bc and 0a=a0=0. Given the other laws, a+a=a for all a says that 1+1=1. Equivalently S is an ordered set in which every finite subset has a join, with a monoid law that preserves these joins in each variable. Maps preserve 0, 1 and both operations. Examples are the n×n matrices over the ℝ_max of [DG13](OBJECTS_14_TROPICAL.md#dg13), the relations on a set under union and composition, and the finite languages over an alphabet, which form the free idempotent semiring on it. They do not commute for n ≥ 2, for a set with at least two elements and for at least two letters. In the reading G finite languages then replace polynomials, and in the reading T the tensor product of a right with a left semimodule is only a commutative idempotent monoid. The semiring with 0=1 is allowed. Some authors omit 1, and a quantale has joins of all subsets. The table keeps commutative multiplication.

| Principle | Model under review |
|---|---|
| Structure | Addition and multiplication are commutative monoids with identities 0 and 1 respectively. Addition satisfies a+a=a. Multiplication distributes over addition and zero absorbs products. |
| Symmetry | Automorphisms preserve the canonical order a ≤ b when a+b=b. |
| Dimension | The order and its height are distinct from the dimension of a tropical variety. |
| Classification | Compare by maps preserving both operations and the two identities. |
| Realization | Addition is join for the canonical order. Multiplication preserves finite joins. |

**G** A homomorphism from a free commutative semiring is fixed by generator images. **T** Semimodules have tensor products. Ordinary neutral Tannakian hypotheses require additional linear structure. **Cn** An additive map to an additive group must vanish by cancellation. **Sch** Sheaves of semimodules give coefficients over local semiring charts.

**Check.** The power set of a finite set with union and intersection is idempotent. For two elements, a singleton has no multiplicative inverse, so the semiring need not be a semifield.

## DG13

**idempotent semirings** · O14-003 · MSC2020 12K10 15A80

Boolean and tropical semifields · [T30](FAMILIES_16_30.md#t30)

| Principle | Model under review |
|---|---|
| Structure | In ℝ_max use max and ordinary addition with absorbing −∞ and unit 0. The Boolean subsemifield consists of −∞ and 0. |
| Symmetry | Scaling finite coordinates by a positive real preserves both operations. |
| Dimension | The ordered multiplicative group of finite elements is ℝ under addition. Its real parameter is separate from cell dimension. |
| Classification | Negation exchanges min-plus and max-plus and carries +∞ to −∞. |
| Realization | The integer subgroup gives ℤ_max with −∞ adjoined, used in [U07](OBJECTS_12_QUOTIENTS.md#u07). |

**G** Evaluation of tropical polynomials in a semifield respects formal sums and products. **T** A change of semifield transports semimodules by extension of scalars. **Cn** The max operation is idempotent and cannot act as ordinary addition of nonzero linear operators. **Sch** The arithmetic site uses the integer semifield with the positive-integer action. Real scaling belongs to the extended setting.

**Check.** In min-plus, the sum of 2 and 5 is 2 and their product is 7. Negation gives max(−2,−5)=−2 and (−2)+(−5)=−7.

**References.** Maclagan and Sturmfels, *Introduction to Tropical Geometry*, chapter 3, Payne, [Analytification is the limit of all tropicalizations](https://arxiv.org/abs/0805.1916), and Connes and Consani, [Geometry of the arithmetic site](https://arxiv.org/abs/1502.05580). The table of DG12 uses a single embedding. The inverse-limit theorem in its Range line uses a system of embeddings. That balancing does not guarantee realizability in DG01 follows from Katz and Payne, [Realization spaces for tropical fans](https://arxiv.org/abs/0909.4582), applied to the fan of a matroid without a representation over K. For periodic decompositions see Mumford, *An analytic construction of degenerating abelian varieties over complete rings* (1972), for polyhedral complexes Ziegler, *Lectures on Polytopes*, and for semirings Golan, *Semirings and their Applications*.

## DG18

**Tropical varieties** · O14-001 · MSC2020 14T15 14T10 14T20

Tropical cycles and abstract tropical curves · [T30](FAMILIES_16_30.md#t30) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | Let N be a lattice of rank n. A weighted complex of dimension d in N_ℝ is a polyhedral complex as in [DG02](OBJECTS_14_TROPICAL.md#dg02) with rational slopes, of which every bounded set meets finitely many cells. Its maximal cells have dimension d and carry integers m(σ). For a cell τ let N_τ ⊂ N be the lattice of its directions. For a d-cell σ with a face τ of dimension d−1 let v_σ be the generator of N_σ/N_τ that points from τ into σ. The complex is balanced if Σm(σ)v_σ = 0 in N/N_τ for every such τ, with the sum over the d-cells σ that contain τ |
| Symmetry | Maps x ↦ Ax+b with A ∈ GL(N) and b ∈ N_ℝ carry cycles to cycles. An abstract curve has the group of isometries that preserve the genera |
| Dimension | A d-cycle is pure of dimension d. A stable abstract curve of genus g ≥ 2 without marked points has at most 3g−3 edges, with equality exactly if every vertex has valence three and genus zero |
| Classification | A tropical d-cycle is a balanced complex up to subdivision and up to cells of weight zero. The d-cycles in N_ℝ form an abelian group, with the union as sum and with added weights. Two abstract curves are the same if an isometry matches the genera, where a vertex of genus zero and valence two counts as an interior point of an edge |
| Realization | A closed integral subvariety of dimension d in a torus over an algebraically closed valued field gives a d-cycle with positive weights, see [DG01](OBJECTS_14_TROPICAL.md#dg01). A smooth projective connected curve of genus at least two over an algebraically closed complete non-Archimedean field gives an abstract curve, see below |

**G** A continuous map from an abstract curve Γ without its points at infinity to N_ℝ that is affine with integral slopes on every edge and has outgoing slopes with sum zero at every vertex is called a parametrized tropical curve. The image becomes a 1-cycle when every segment of it gets the sum of the lattice lengths of the slopes over it. **T** On a compact Γ with finite edges and all genera zero, divisors of degree zero modulo divisors of piecewise linear functions with integral slopes form the real torus H₁(Γ,ℝ)/H₁(Γ,ℤ) of dimension b₁(Γ). No tensor category with a fiber functor is specified. **Cn** The edge lengths give a measure and a Laplacian on Γ. The algebra of continuous functions retains neither the lengths nor the genera. **Sch** On a curve the continuous functions that are affine with integral slopes on the edges and have outgoing slopes of sum zero at every vertex form a sheaf. It takes the place of the invertible functions, and its first cohomology group classifies tropical line bundles.

**Abstract varieties.** An abstract tropical cycle is a Hausdorff space with a weighted polyhedral structure and an atlas whose charts identify open subsets with open subsets of cycles in spaces ℝⁿ. Coordinate changes are restrictions of maps x ↦ Ax+b with an integral matrix A and real b. If all weights are positive, many authors call it a tropical variety. The quotient of N_ℝ by a lattice of rank n, with weight one, is an example that has no embedding in any ℝᵐ by such maps, because affine functions on it are constant.

**Abstract curves.** An abstract tropical curve is a finite connected graph Γ with a length in (0,∞] for every edge and an integer g(v) ≥ 0 for every vertex. An edge of infinite length ends in a vertex of valence one and genus zero, its point at infinity. The genus of Γ is b₁(Γ)+Σg(v). Γ is stable if 2g(v)−2+val(v) > 0 at every other vertex, where loops count twice in the valence val(v). If g(v)=0 and val(v)=k ≥ 2, a neighborhood of v has the chart of the k rays spanned by the unit vectors in ℝᵏ/ℝ(1,…,1). So Γ without its vertices of valence one is an abstract cycle of dimension one if all genera are zero. The stable curves of genus g with n marked points at infinity form a generalized cone complex as in [DG07](OBJECTS_14_CONES.md#dg07), of dimension 3g−3+n for 2g−2+n > 0.

**From algebraic curves.** Let K be an algebraically closed field, complete for a nontrivial non-Archimedean absolute value, and X a smooth projective connected curve of genus g ≥ 2 over K. X has a unique stable model over the valuation ring. The graph with one vertex for each component of the special fiber and one edge for each node is an abstract tropical curve of genus g. Here g(v) is the genus of the normalized component, and a node with local equation uv=f gives an edge of length −log|f|.

**Evidence.** Allermann and Rau, [First steps in tropical intersection theory](https://arxiv.org/abs/0709.3705), for cycles, their sums and abstract cycles. Mikhalkin and Zharkov, [Tropical curves, their Jacobians and theta functions](https://arxiv.org/abs/math/0612267), for metric graphs and Jacobians. Brannetti, Melo and Viviani, [On the tropical Torelli map](https://arxiv.org/abs/0907.3324), and Chan, [Combinatorics of the tropical Torelli map](https://arxiv.org/abs/1012.4539), for genera at vertices. Abramovich, Caporaso and Payne, [The tropicalization of the moduli space of curves](https://arxiv.org/abs/1212.0373), for the moduli space. Katz and Payne, [Realization spaces for tropical fans](https://arxiv.org/abs/0909.4582), for the Check. For curves of genus one Speyer, [Uniformizing tropical curves I](https://arxiv.org/abs/0711.2677), studies which parametrized tropical curves come from algebraic curves.

**Check.** In ℝ⁷/ℝ(1,…,1) with the lattice ℤ⁷/ℤ(1,…,1) let e_p be the image of the unit vector for a point p of the Fano plane and e_ℓ the sum of the three e_p with p on the line ℓ. The 21 cones spanned by e_p and e_ℓ with p ∈ ℓ form a 2-cycle with weights one. Around e_ℓ the neighbors add up to e_ℓ. Around e_p the three lines through p add up to 3e_p plus the other six vectors, which is 2e_p. Both sums vanish modulo the ray. By the theorem of Katz and Payne this cycle comes from a surface over K exactly if the Fano plane has a representation over K, that is, in characteristic two. Otherwise move four points, no three on a line, to (1,0,0), (0,1,0), (0,0,1) and (1,1,1). The other three points are then (1,1,0), (1,0,1) and (0,1,1), with determinant −2, and they do not lie on a line.
