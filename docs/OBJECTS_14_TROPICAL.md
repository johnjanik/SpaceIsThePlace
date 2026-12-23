# Tropical varieties, polyhedra and idempotent arithmetic

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DG-IDs distinguish models of O14 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use the min-plus convention of [T30](FAMILIES_16_30.md#t30) for valuations. DG13 translates to the max-plus convention of the arithmetic site.

## DG01

**Tropical varieties** · O14-001 · MSC2020 14T20 14T15

Embedded tropicalization of an integral torus subvariety · [T30](FAMILIES_16_30.md#t30) · [T26](FAMILIES_16_30.md#t26)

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

**References.** Maclagan and Sturmfels, *Introduction to Tropical Geometry*, chapter 3, Payne, [Analytification is the limit of all tropicalizations](https://arxiv.org/abs/0805.1916), and Connes and Consani, [Geometry of the arithmetic site](https://arxiv.org/abs/1502.05580). DG12 uses a single embedding. The inverse-limit theorem uses a system of embeddings.
