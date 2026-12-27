# G01–G05 and G20 · Distances, length and triangle comparison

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

**Range.** In general the measure is a nonzero Borel measure on a complete separable metric space that is finite on some ball around every point. Its total mass may be infinite, as for Lebesgue measure on ℝⁿ. Its support, the set of points all of whose balls have positive mass, carries all of the mass and may be smaller than the space. Arrows are nonexpanding maps between the supports that push one measure to the other. Two spaces are the same if a measure-preserving isometry exists between the supports. Compact sets have finite mass. A bounded set may have infinite mass, as ℕ with distance 1 between any two different points and counting measure shows, and many theorems exclude this. The exponent of the Dimension row has a meaning only at points of the support. Integration is a state, and forgetting the distance gives a probability space, only if the total mass is one. The table takes total mass one and full support.

| Principle | Model under review |
|---|---|
| Structure | Complete separable metric space with a full-support Borel probability measure. Use measure-preserving nonexpanding maps |
| Symmetry | Isometries preserving the measure |
| Dimension | Local mass exponent at x is the limit of log μ(B(x,r)) divided by log r as r decreases to zero, when it exists |
| Classification | Compare by measure-preserving isometry. Full support avoids extra invisible components |
| Realization | Forgetting the measure gives G01. Forgetting distance gives a probability space |

**G** Balls sample local mass. **T** No fiber functor chosen. **Cn** Integration defines a state on bounded continuous functions. **Sch** Ordinary topological sheaves do not retain the measure.

**Check.** On [0,1], uniform mass and density 2x give masses r and r² near zero. Their exponents there are 1 and 2 despite identical metric dimension. The total mass one of the table excludes infinite-volume examples, which the general definition allows.

## G03

**Alexandrov curvature spaces (not Alexandrov topologies)** · O05-003 · MSC2020 53C23 51K05

Alexandrov lower curvature bound · [T10](FAMILIES_01_15.md#t10)

**Range.** In general the space is a complete length space as in G05, of any dimension. Two points need not be joined by a shortest curve then, so the bound is a condition on four points. For all p, x, y, z the comparison angles at p of the pairs (x,y), (y,z) and (z,x) have sum at most 2π, unless one is undefined. The angle of (x,y) is taken in the triangle with sides d(p,x), d(p,y), d(x,y) on the surface of curvature κ. It is defined if p differs from x and y and, for κ>0, the perimeter is below 2π/√κ. If every point has a neighborhood with this property, the space has it. For the spaces of the table it is equivalent to the condition there. Every Hilbert space satisfies it for κ=0, since the pairwise angles of three vectors have sum at most 2π. For κ>0 it also holds for ℝ, half-lines, segments longer than π/√κ and circles longer than 2π/√κ, which many authors exclude. All other examples have diameter at most π/√κ. Arrows are nonexpanding maps. Upper bounds are defined in [G20](OBJECTS_05_COMPARISON.md#g20). The table keeps finite dimension.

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
| Structure | Geodesic spaces, as defined in [G16](OBJECTS_05_HOMOGENEOUS.md#g16), in which distances between points on triangle sides are at most the corresponding Euclidean comparison distances. Completeness is an additional property |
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

**Evidence.** See Sturm, *On the geometry of metric measure spaces* I (2006), for locally finite measures, Burago–Burago–Ivanov, *A Course in Metric Geometry*, Chs. 1–2 and 4, Burago–Gromov–Perelman, *A. D. Alexandrov spaces with curvature bounded below* (1992), for lower bounds in any dimension, and Alexander–Kapovitch–Petrunin, [Alexandrov geometry: foundations](https://arxiv.org/abs/1903.08539), on upper and lower triangle comparison. Compare the tripod with [G09](OBJECTS_05_METRICS.md#g09).

## G20

**Alexandrov curvature spaces (not Alexandrov topologies)** · O05-003 · MSC2020 53C23 51K05

Upper curvature bounds and CAT(κ) spaces · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Let κ be real, and D=π/√κ for κ>0, D=∞ for κ ≤ 0. A metric space is CAT(κ) if any two points at distance below D are joined by a segment, and if in every geodesic triangle of perimeter below 2D the distances between points on the sides are at most the comparison distances on the complete simply connected surface of curvature κ. It has curvature ≤ κ if every point is the center of a ball of positive radius that is CAT(κ). Maps are nonexpanding |
| Symmetry | Isometries |
| Dimension | No finite dimension assumed. Every Hilbert space is CAT(0), and a real tree is CAT(κ) for every κ |
| Classification | Compare by isometry. CAT(κ) implies CAT(κ′) for every κ′ ≥ κ. Multiplying all distances by c>0 turns the bound κ into κ/c². Completeness is an additional property |
| Realization | κ=0 gives [G04](OBJECTS_05_COMPARISON.md#g04). A connected Riemannian manifold with its path distance has curvature ≤ κ iff all sectional curvatures are ≤ κ. For κ ≤ 0 the universal covering of a complete connected space of curvature ≤ κ is CAT(κ) with the induced length metric |

**G** Geodesic triangles of perimeter below 2D test the bound. Points at distance D or more need not be joined by any curve. **T** No tensor input. **Cn** For κ ≤ 0 the distance to p is convex along segments. For κ>0 the function cos(√κ d(p,·)) is concave along segments in the open ball of radius D/2 around p. **Sch** Curvature ≤ κ can be tested on the members of an open cover. CAT(κ) cannot, as circles show.

**Evidence.** Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature*, II.1 with its appendix and II.4, has the definitions and the theorems of the table. Alexander, Kapovitch and Petrunin, [Alexandrov geometry: foundations](https://arxiv.org/abs/1903.08539), define the bound by a condition on four points. Lower bounds stand in [G03](OBJECTS_05_COMPARISON.md#g03).

**Check.** A circle of length ℓ with arc distance is locally a segment, so its curvature is ≤ κ for every κ. It is CAT(κ) exactly for κ ≥ 4π²/ℓ². For smaller κ>0 three arcs of length ℓ/3 form a triangle of perimeter below 2D, and the midpoint of one arc has distance ℓ/2 from the opposite corner, which exceeds the comparison distance. For κ ≤ 0 two segments join antipodes, which CAT(κ) excludes. Two points at distance π form a CAT(1) space, although no curve joins them.
