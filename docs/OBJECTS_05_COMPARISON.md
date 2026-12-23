# G01–G05 · Distances, length and triangle comparison

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

G-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## G01

**Metric spaces** · O05-001 · MSC2020 54E35 51F30

Finite-valued metric spaces · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Symmetric nonnegative distance satisfying the triangle inequality and vanishing precisely on the diagonal. Use nonexpanding maps |
| Symmetry | Surjective isometries |
| Dimension | Hausdorff dimension uses distance. Covering dimension uses topology |
| Classification | Isomorphisms preserve every distance since both directions are nonexpanding |
| Realization | Balls give a topology and pairs of nearby points give the [P20 uniformity](OBJECTS_02_COMPACT.md#p20) |

**G** Maps from a pair at distance r detect d(x,y) ≤ r. **T** No tensor input fixed. **Cn** On compact spaces the supremum of differences of real 1-Lipschitz functions recovers distance. **Sch** Sheaves on opens forget metric scale.

**Check.** The Lipschitz condition bounds each observable difference by d(x,y). The triangle inequality makes z ↦ d(x,z) 1-Lipschitz, and its values at x and y differ by d(x,y). Doubling the metric preserves opens while changing the Lipschitz constraint.

## G02

**metric measure spaces** · O05-002 · MSC2020 54E35 28A12

Metric measure spaces · [T10](FAMILIES_01_15.md#t10) · [T11](FAMILIES_01_15.md#t11)

| Principle | Model under review |
|---|---|
| Structure | Complete separable metric space with a full-support Borel probability measure. Use measure-preserving nonexpanding maps |
| Symmetry | Isometries preserving the measure |
| Dimension | Local mass exponent at x is the limit of log μ(B(x,r)) divided by log r as r decreases to zero, when it exists |
| Classification | Compare by measure-preserving isometry. Full support avoids extra invisible components |
| Realization | Forgetting the measure gives G01. Forgetting distance gives a probability space |

**G** Balls sample local mass. **T** No fiber functor chosen. **Cn** Integration defines a state on bounded continuous functions. **Sch** Ordinary topological sheaves do not retain the measure.

**Check.** On [0,1], uniform mass and density 2x give masses r and r² near zero. Their exponents there are 1 and 2 despite identical metric dimension. This convention excludes infinite-volume examples.

## G03

**Alexandrov curvature spaces (not Alexandrov topologies)** · O05-003 · MSC2020 53C23 51K05

Alexandrov lower curvature bound · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Use complete locally compact finite-dimensional geodesic spaces with global lower comparison bound κ. Compare triangles with the complete simply connected surface of constant curvature κ, restricting perimeter to below 2π/√κ for positive κ |
| Symmetry | Isometries |
| Dimension | Hausdorff dimension. The curvature bound is a separate parameter |
| Classification | CBB(κ) requires distances between points on triangle sides at least their comparison distances. Use isometry as equivalence |
| Realization | Forget the bound to G05. [P09](OBJECTS_02_ORDER.md#p09) concerns closure of opens under intersections |

**G** Triples with chosen minimizing sides test the bound. **T** No representation input. **Cn** Distance observables test comparison. **Sch** Open-set descent alone cannot encode κ.

**Check.** In a tripod with three unit arms the leaf triangle has side lengths two. Two side midpoints coincide at the branch point, whereas the Euclidean comparison midpoints are one unit apart. Thus it fails CBB(0).

## G04

**CAT(0) spaces** · O05-004 · MSC2020 53C23 51K05

Global CAT(0) comparison · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Geodesic spaces in which distances between points on triangle sides are at most the corresponding Euclidean comparison distances. Completeness is an additional property |
| Symmetry | Isometries |
| Dimension | No finite dimension assumed |
| Classification | Global comparison is invariant under isometry. Local comparison alone is weaker |
| Realization | Every CAT(0) space is uniquely geodesic and hence a length space |

**G** Midpoint tests detect squared-distance convexity. **T** No tensor input. **Cn** Squared distances to fixed points are convex along geodesics. **Sch** Topological coefficients alone omit comparison inequalities.

**Check.** Euclidean space satisfies both G03 at zero and G04 with equality. A circle with arc distance is locally an interval but has two minimizing arcs between antipodes, ruling out global CAT(0).

## G05

**length spaces** · O05-005 · MSC2020 51K05 53C23

Intrinsic length spaces · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Distance equals the infimum of lengths of joining curves, each length defined by a supremum of partition sums. Use nonexpanding maps |
| Symmetry | Surjective isometries |
| Dimension | No dimension fixed by the length property |
| Classification | Compare by isometry. An infimum need not be attained |
| Realization | Passing from a distance to its path distance can enlarge distances. It gives infinity whenever no curve of finite length joins two points, even in a connected space |

**G** Rectifiable curves test approximate attainment. **T** No fiber data. **Cn** Lengths can be tested using distance functions and partitions. **Sch** Path transport needs additional coefficient data.

**Check.** The punctured Euclidean plane with restricted distance is a length space. Opposite points across zero admit arbitrarily short detours above the straight-line distance but no minimizer because the only Euclidean minimizing segment crosses zero.

**Evidence.** See Burago–Burago–Ivanov, *A Course in Metric Geometry*, Chs. 1–2 and 4, and Alexander–Kapovitch–Petrunin, [Alexandrov geometry: foundations](https://arxiv.org/abs/1903.08539), on upper and lower triangle comparison. Compare the tripod with [G09](OBJECTS_05_METRICS.md#g09).
