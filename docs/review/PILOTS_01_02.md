# Pilots 1 and 2 · Finite objects and Cantor models

20 December 2026 · [Matrix](../COVERAGE_MATRIX.md) · [Assertions](../../data/claims/claims.jsonl) · [Crosswalk](../../data/review/crosswalk.jsonl)

Use the record ID to find the corresponding source and MSC row in [Foundations](../FOUNDATIONS.md). The calculations below support individual assertions. Presentation approval, Lean and the remaining derived lane values are outside this packet. No merges are proposed.

## F01

**03E20 · CLM-0001–0005.** Distinguish the nonempty family from the n = 3 example. A bijection matches two enumerations exactly for equal cardinalities. Every permutation is allowed, hence 3! = 6 automorphisms. With the discrete topology the singleton partition refines every open cover and has multiplicity one. Pullback sends a function g on Y to g composed with f for f from X to Y. Function composition gives the reversed composition law immediately. Keep the empty set in K02. It would produce the zero function algebra, excluded by F02.

## F02

**46L05 · CLM-0006–0011.** By the finite-dimensional decomposition in the [manuscript](../SpaceIsThePlace.tex) at lines 435–437, commutativity forces every matrix block to have size one. Equivalently the commuting normal multiplication operators in a faithful finite-dimensional representation diagonalize simultaneously. Group equal joint characters together. Interpolation on the distinct joint eigenvalues supplies every block indicator. This gives ℂⁿ, with n the number of indicators. A unital character sends exactly one of these orthogonal projections to 1 because they sum to the unit. Evaluating a unital *-map at each output coordinate therefore picks a unique input coordinate. This recovers precisely the reversed set map, including all permutations for automorphisms. A matrix algebra M₂(ℂ) has no unital character since a nonzero map from a simple algebra would inject it into ℂ.

**Open measurement.** LN-D08 requires additional choices. For a concrete comparison, the diagonal action on ℂⁿ with D = 0 has finite trace of (1 + D²) raised to −s/2 for every positive s, giving infimum 0. A faithful diagonal representation on ℂⁿ tensored with ℓ² of the positive integers and D acting by the integer index has compact resolvent and zero commutators. Its trace converges exactly for s > 1. The algebra alone does not determine which example was intended. Keep CLM-0011 blocked for the algebra alone. [R04](charts/r-04.md#finite-model) selects the first model for the display under CLM-0315.

## F03

**14F20, 11R32 · CLM-0012–0016.** Restrict [Stacks Project, Lemma 58.2.2](https://stacks.math.columbia.edu/tag/03QR) to nonempty finite objects. Over a field a finite étale algebra is a product of finite separable extensions. Its prime ideals are maximal, so the scheme has Krull dimension zero. Its geometric points form a finite continuous Galois set. Equivariant bijections classify it and equivariant permutations give its automorphisms.

Over ℝ, the two points of the split degree-two scheme are fixed and the two embeddings of ℂ are exchanged. Forgetting the action identifies the underlying sets. The functor is faithful because equivariant maps are functions with a constraint. It is not full because a constant map to one element of the exchanged pair from a fixed nonempty source is not equivariant. An equivariant bijection has equivariant inverse. This is a conservative, faithful example failing essential injectivity. After linearization over ℚ the exchanged pair has eigenlines spanned by (1,1) and (1,−1). An intertwiner from the trivial to the sign line satisfies c = −c, hence is zero. The vector-space Hom has dimension one. This recovers the [signed amendment](AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md) without declaring a new functor edge.

## C01

**54F45, 54D30 · CLM-0017–0022.** A compatible family of finite prefixes determines a unique infinite binary sequence. The cylinder sets give the inverse-limit topology. Compactness gives a finite refining cover by cylinders, and a common depth gives a disjoint clopen refinement. This proves covering dimension zero. The positions of the ones encode an arbitrary subset of the positive integers. Coordinatewise XOR by a fixed sequence is a homeomorphism taking any given sequence to any other with the appropriate choice of mask.

Send a sequence to the sum of twice its nth bit divided by 3ⁿ for n ≥ 1. After k digits the tail is at most 3⁻ᵏ. A first differing digit at k contributes twice this bound, proving injectivity. Nested retained intervals give surjectivity onto C02. The continuous bijection from compact to Hausdorff is a homeomorphism. This witnesses SN03 after forgetting distance. No SN05 comparison is possible without choosing a metric on C01.

## C02

**28A80, 54F45 · CLM-0023–0028.** The two similarities preserve the union of the retained branches in the attractor equation. Their union operator contracts Hausdorff distance on nonempty compact subsets by at most 1/3, giving uniqueness. The images of (0,1) are disjoint and contained in it. The open set condition gives 2·3⁻ˢ = 1 by Hutchinson, *Fractals and self-similarity*, Indiana Univ. Math. J. 30 (1981), §5.3. Thus s = log(2)/log(3). The unique diameter pair is {0,1}. An isometry fixing 0 fixes every point by distance to 0. Reflection swaps the endpoints, so these exhaust the isometries. The same binary construction with first and last quarters is homeomorphic but has Hausdorff dimension 1/2. This separates the metric invariant from covering dimension.

## Four language checks

| Scope | Grothendieck | Tannakian | Connes | Scholze |
|---|---|---|---|---|
| F01/F02 | Maps from finite test sets recover the set by evaluation at a singleton and naturality. | A bare permutation group or a single algebra does not supply a tensor category with fiber functor. | Characters recover the finite space. A spectral triple needs extra data. | The finite discrete space represents the functor of continuous maps on profinite tests. |
| F03 | Evaluate on k-schemes, retaining descent. | Permutation representations retain a Galois action. Reconstruction requires a specified tensor category and fiber functor. | Complex functions on the geometric points alone forget the action. | On a split geometric fiber sheaves are indexed by the points. Retain descent to return to k. |
| C01/C02 | Continuous test maps are compatible prefix maps. | No tensor reconstruction input specified. | The compact Hausdorff function algebra recovers topology but omits the chosen distance. | On the profinite site with finite jointly surjective covers the represented sheaf retains the underlying profinite space. |

## Presentation and rerun

F01, C01 and C02 store covering zero in LN-D01 under a combined UI selector. The claims use LN-D06. C02 retains LN-D07 independently. Its stored 0.6309 is a display approximation. Review the selector and pinned fixtures together before migrating any value. F02 needs the spectral choice above. F03 should say “non-separably closed” if the intention is to allow nontrivial Galois action. All five need presentation review. No chart or relation in this batch is promoted by the arithmetic checks.

Run `python3 scripts/check_first_pilots.py` along with the four [baseline commands](BASELINE.md). Finite tests check examples and the correspondence of records to claims. The proofs above carry the infinite and general statements.
