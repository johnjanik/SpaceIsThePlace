# G06–G09 · Hyperbolicity, ultrametrics, fractals and trees

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

G-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## G06

**Gromov-hyperbolic spaces** · O05-006 · MSC2020 51F30 53C23

Geodesic Gromov-hyperbolic spaces · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | A single δ ≥ 0 works for every geodesic triangle, with each side lying in the closed δ-neighborhood of the other two sides together |
| Symmetry | Isometries preserve the set of admissible δ |
| Dimension | Thinness is a length bound, independent of dimension |
| Classification | Use isometry for exact geometry. Quasi-isometry preserves hyperbolicity among geodesic spaces but can change the constant |
| Realization | A proper geodesic hyperbolic space has a boundary made of the geodesic rays from a fixed basepoint, two of them identified when they stay at bounded distance from each other |

**G** Large triangles probe uniform thinness. **T** No tensor data chosen. **Cn** Distance observables measure deviations from a tripod. **Sch** Boundary sheaves require the boundary topology.

**Check.** Real trees have δ=0. Equilateral triangles in the Euclidean plane have side midpoints at unbounded distance from the other sides under dilation. Thus even global CAT(0) does not imply Gromov hyperbolicity.

## G07

**ultrametric spaces** · O05-007 · MSC2020 54E35 12J25

Ultrametric spaces · [T10](FAMILIES_01_15.md#t10) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | Use nonexpanding maps and the strong inequality d(x,z) ≤ max(d(x,y),d(y,z)). Fields with a non-Archimedean absolute value provide examples |
| Symmetry | Surjective isometries |
| Dimension | Every nonempty example, separable or not, has covering dimension zero, while Hausdorff dimension may vary |
| Classification | Compare up to isometry. Distance values and nested balls both matter |
| Realization | Intersecting open balls are nested. Each positive-radius open ball is clopen |

**G** Triples test the strong inequality. **T** No tensor structure required. **Cn** Indicators of clopen balls are continuous. **Sch** Ball covers support local gluing.

**Check.** On ℚₚ use d(x,y)=p raised to minus the p-adic valuation of x−y for distinct points. The strong inequality follows from the valuation bound. A clopen ball separating any two points prevents a continuous path between them.

## G08

**fractals** · O05-008 · MSC2020 28A80 28A78

Self-similar fractal model · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Compact attractor of finitely many contracting Euclidean similarities satisfying the open set condition. Use the inherited distance |
| Symmetry | Isometries of the attractor need not preserve a chosen presentation |
| Dimension | Hausdorff and Minkowski dimensions both equal s solving Σ rᵢˢ=1 for contraction ratios rᵢ in this model |
| Classification | Compare metric attractors by isometry. There is no single criterion for all uses of the word fractal |
| Realization | Symbolic coding maps infinite words onto the attractor. Overlap can identify codes |

**G** Small-radius covers test box dimension. **T** No tensor reconstruction chosen. **Cn** Continuous function algebras alone retain only compact topology. **Sch** Cylinder data live on the coding space.

**Check.** The [middle-thirds example C02](FOUNDATIONS.md) has s=log 2/log 3. Retaining the two outer quarters instead gives s=1/2. Both spaces are homeomorphic to Cantor space. The equality of dimensions here does not extend to arbitrary sets, as the reciprocals in [ZD16](CLASSIFIERS_03_SPACES.md#zd16) show.

## G09

**$\mathbb R$-trees** · O05-009 · MSC2020 51K05 53C23

Real trees · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Between distinct points there is a unique embedded arc, isometric to a real interval. Use isometries |
| Symmetry | Branch permutations must respect lengths and subtrees |
| Dimension | A nontrivial finite metric tree has Hausdorff dimension 1. No such restriction is imposed on all real trees |
| Classification | Geodesic spaces with tripod triangles are precisely real trees |
| Realization | These spaces satisfy G06 with δ=0 and [G04](OBJECTS_05_COMPARISON.md#g04) by tripod comparison |

**G** Branch points of triples test tree structure. **T** No representation input. **Cn** Distance to a root supplies a height observable. **Sch** Subtree covers can support sheaves.

**Check.** The unit tripod satisfies CAT(0) and fails CBB(0) by [G03](OBJECTS_05_COMPARISON.md#g03). The Euclidean plane has unique geodesics but many embedded arcs between two points, so unique geodesics alone do not suffice.

**Evidence.** Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature*, II.1 and III.H.1, covers comparison and hyperbolicity. See Hutchinson, *Fractals and self-similarity*, §5.3, and Falconer, *Fractal Geometry*, Ch. 9, for the dimension formula under separation hypotheses.
