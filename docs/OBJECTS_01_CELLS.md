# K06–K09 · Simplicial, cubical and cellular models

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

K-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## K06

**abstract simplicial complexes** · O01-006 · MSC2020 05E45 55U10

Finite abstract simplicial complexes · [T03](FAMILIES_01_15.md#t03) · [T07](FAMILIES_01_15.md#t07)

**Range.** In general an abstract simplicial complex is a set V of vertices, of any size, with a family of finite subsets, the faces, that contains ∅, all singletons and with each face all its subsets. A map sends faces to faces and may identify vertices of one face. An isomorphism is a bijection that matches the faces both ways. For infinite V a permutation that preserves faces need not be one. The dimension is the supremum of card F − 1 over all faces F, which is infinite for the complex of all finite subsets of ℕ. The realization consists of the functions V → [0,1] with sum 1 whose support is a face. A set is closed if it meets the closed simplex of every face in a closed set. This weak topology comes from a metric exactly when every vertex lies in finitely many faces, so it does not for one vertex joined to infinitely many others. Infinite trees and the Coxeter complexes of infinite groups in [K14](OBJECTS_01_INCIDENCE.md#k14) are complexes with infinite V. Some authors leave out ∅, or allow elements of V that lie in no face. The table keeps V finite.

| Principle | Model under review |
|---|---|
| Structure | Downward-closed collections of subsets of a finite vertex set including ∅ and all singletons. Vertex maps must send faces to faces |
| Symmetry | Permutations preserving faces |
| Dimension | Maximum face cardinality minus one, including −1 for {∅} |
| Classification | Vertex bijections matching face families both ways |
| Realization | Glue Euclidean simplices along common faces. Ordering vertices gives a simplicial set using weakly increasing lists supported on faces |

**G** A standard simplex tests whether a list spans a face. **T** No tensor fiber functor fixed. **Cn** A face ring requires a commutative ground ring. **Sch** Face poset diagrams encode cellular data.

**Check.** For a three-element vertex set the proper subsets give dimension 1. Adding the full subset gives dimension 2. The order-based construction is functorial for order-preserving maps.

## K07

**simplicial sets** · O01-007 · MSC2020 18N50 55U10

Simplicial sets · [T06](FAMILIES_01_15.md#t06) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | Presheaves of sets on Δ, whose objects are nonempty finite ordinals and maps are monotone. Arrows are natural transformations |
| Symmetry | Compatible degreewise permutations |
| Dimension | Supremum of nondegenerate simplex degrees when nonempty, possibly infinite |
| Classification | Natural isomorphism retains simplices and operators. Weak homotopy equivalence is coarser |
| Realization | Geometric realization glues topological simplices using faces and degeneracies |

**G** Maps from Δ[n] correspond to n-simplices by Yoneda. **T** Linearization alone gives no reconstruction theorem. **Cn** Continuous functions on compact realizations lose the presentation. **Sch** Space-valued interpretation requires passage to weak equivalences.

**Check.** Δ[0] has a simplex in every degree but only one nondegenerate simplex. Δ[1] is contractible like Δ[0] and has two vertices.

## K08

**cubical sets** · O01-008 · MSC2020 55U35 18F20

Ordinary cubical sets · [T06](FAMILIES_01_15.md#t06) · [T03](FAMILIES_01_15.md#t03)

**Range.** In general a cubical set is a presheaf of sets on a category of cubes that is fixed in advance, and a map is a natural transformation. The objects are the powers Iⁿ of an interval, n ≥ 0. The maps are generated under composition and juxtaposition by the endpoints I⁰ → I, the projection I → I⁰ and a chosen list of operations, with chosen relations, usually those of functions on [0,1]. Connections are max and min from I² to I, symmetries permute coordinates, reversals send t to 1 − t, and diagonals send t to (t,t). Two cubical sets are the same if they are isomorphic over the same category of cubes. A cube obtained by a projection or a connection is degenerate. With the empty list, or with symmetries and reversals only, realization does not preserve products. The product of two 1-cubes has a diagonal edge that bounds no square and gives a loop. With connections only, it preserves products up to weak equivalence. With symmetries and diagonals the product of Iᵐ and Iⁿ is Iᵐ⁺ⁿ, and realization preserves finite products in compactly generated spaces. The table takes the empty list.

| Principle | Model under review |
|---|---|
| Structure | Set presheaves on the cube category generated by coordinate insertions of 0 or 1 and deletions. No connections, flips or permutations adjoined. Maps are natural transformations |
| Symmetry | Compatible degreewise bijections |
| Dimension | Supremum of nondegenerate cube degrees for a nonempty object |
| Classification | Natural isomorphism of presheaves on this specific cube category. Weak equivalence of realizations is coarser |
| Realization | Realize each representable n-cube by [0,1]ⁿ and glue by the indicated operators |

**G** Representables detect individual cubes. **T** No tensor input specified. **Cn** Continuous functions can forget the cubical presentation. **Sch** Presheaf operations are computed degreewise for limits and colimits.

**Check.** The representable square has four vertices and a nondegenerate 2-cell. Its boundary has those vertices and edges but no nondegenerate 2-cell. The MSC pair covers homotopy theory and presheaves since the list has no dedicated cubical entry.

## K09

**CW complexes** · O01-009 · MSC2020 57Q05 55P15

CW complexes with chosen cells · [T06](FAMILIES_01_15.md#t06) · [T07](FAMILIES_01_15.md#t07)

| Principle | Model under review |
|---|---|
| Structure | Closure-finite cell attachments with weak topology. Use cellular maps preserving skeleta |
| Symmetry | Cellular homeomorphisms with cellular inverses |
| Dimension | Supremum of cell dimensions in a nonempty presentation |
| Classification | Skeletal isomorphism is finer than underlying homeomorphism or homotopy equivalence |
| Realization | Forgetting the cells gives a space. Cellular chains compute integral homology |

**G** Characteristic maps from closed disks describe attaching data. **T** Local systems require additional coefficients. **Cn** Continuous functions on a finite complex lose the cell choices. **Sch** Regular stratifications allow cellular sheaf models.

**Check.** A circle has a one-vertex one-edge presentation and a three-vertex three-edge presentation. Their zero-skeleta differ. The first is not regular because both endpoints attach to the same vertex.

**Evidence.** See Hatcher, *Algebraic Topology*, Appendix A and Theorem 2.35, Goerss–Jardine, *Simplicial Homotopy Theory*, I.1–2, and Doherty, [Cubical models of higher categories without connections](https://www.sciencedirect.com/science/article/pii/S0022404923000567), [arXiv 2207.03636](https://arxiv.org/abs/2207.03636), for the cube convention of the table in K08. For the other categories of cubes see Grandis and Mauri, *Cubical sets and their site* (2003), and Buchholtz and Morehouse, *Varieties of cubical sets* (2017). Products of cubical sets with connections are treated in Maltsiniotis, *La catégorie cubique avec connexions est une catégorie test stricte* (2009), and in Doherty, Kapulkin, Lindsey and Sattler, *Cubical models of (∞,1)-categories*. For infinite simplicial complexes see Munkres, *Elements of Algebraic Topology* (1984), §§2–3. Compare [the triangle in K05](OBJECTS_01_SETS.md#k05).
