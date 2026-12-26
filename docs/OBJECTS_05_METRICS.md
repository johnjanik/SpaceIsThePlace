# G06–G09 and G21 · Hyperbolicity, ultrametrics, fractals and trees

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

G-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## G06

**Gromov-hyperbolic spaces** · O05-006 · MSC2020 51F30 53C23

Geodesic Gromov-hyperbolic spaces · [T10](FAMILIES_01_15.md#t10)

**Range.** In general a metric space is Gromov hyperbolic if one δ ≥ 0 satisfies d(x,y)+d(z,w) ≤ max(d(x,z)+d(y,w), d(x,w)+d(y,z))+2δ for any four points. Subsets inherit the condition, for example the elements of a hyperbolic group with a word metric inside the Cayley graph. Every such space embeds isometrically into a complete geodesic one with the same δ. For geodesic spaces the condition is equivalent to that of the table, with another constant. Arrows are nonexpanding maps, or quasi-isometric embeddings if only large distances matter. The invariance under quasi-isometry in the Classification row fails without geodesics. The graph of y=abs(x) with the distance of the plane is bi-Lipschitz equivalent to ℝ and not hyperbolic. The boundary consists in general of the sequences with d(xᵢ,w)+d(xⱼ,w)−d(xᵢ,xⱼ) → ∞ for i,j → ∞, where w is any fixed point. Two sequences are identified if the same holds with yⱼ in place of xⱼ. For proper geodesic spaces this agrees with the Realization row. The table keeps geodesic spaces.

| Principle | Model under review |
|---|---|
| Structure | A single δ ≥ 0 works for every geodesic triangle, with each side lying in the closed δ-neighborhood of the other two sides together |
| Symmetry | Isometries preserve the set of admissible δ |
| Dimension | Thinness is a length bound, independent of dimension |
| Classification | Use isometry for exact geometry. Quasi-isometry preserves hyperbolicity among geodesic spaces but can change the constant |
| Realization | A proper geodesic hyperbolic space has a boundary made of the geodesic rays from a fixed basepoint, two of them identified when they stay at bounded distance from each other. [J08](OBJECTS_07_BOUNDARIES.md#j08) treats metrics on it, and [SX73](SUPPLEMENTAL_05_RELATIONS.md#sx73) compares it with other boundaries |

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

**Range.** In general let f₁,…,fₘ, m ≥ 1, be contractions of a nonempty complete metric space, that is, maps with Lipschitz constants below 1. They have exactly one nonempty compact set K with K=⋃ fᵢ(K), their attractor. The open set condition asks for a nonempty bounded open set V that contains all fᵢ(V), these being pairwise disjoint. Without it the number s of the Dimension row is only an upper bound for both dimensions. The maps x/3, (x+2)/3 and x/9 on ℝ give s=log(1+√2)/log 3 ≈ 0.80, and their attractor is the middle-thirds set of dimension log 2/log 3 ≈ 0.63. For affine contractions the two dimensions may differ, see [G21](OBJECTS_05_METRICS.md#g21). That section defines the other uses of the word: spaces whose Hausdorff dimension exceeds the covering dimension, statistically self-similar random sets, Julia sets and limit sets. Arrows are nonexpanding maps, and two fractals are the same if they are isometric. Bi-Lipschitz maps keep both dimensions and forget the similarities. The table keeps similarities of Euclidean space with the open set condition.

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

**Evidence.** Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature*, II.1, III.H.1 and III.H.3, covers comparison, hyperbolicity and the boundary of geodesic rays with its invariance under quasi-isometry. Bonk and Schramm, *Embeddings of Gromov hyperbolic spaces* (2000), §4, embed every hyperbolic space into a complete geodesic one. De Groot, *Non-Archimedean metrics in topology* (1956), shows that a metrizable space has a compatible ultrametric iff its covering dimension is zero. See Hutchinson, *Fractals and self-similarity*, §5.3, and Falconer, *Fractal Geometry*, Ch. 9, for the dimension formula under separation hypotheses.

## G21

**fractals** · O05-008 · MSC2020 28A80 28A78 54F45

Fractals by dimension and by construction · [T10](FAMILIES_01_15.md#t10) · [T11](FAMILIES_01_15.md#t11)

| Principle | Model under review |
|---|---|
| Structure | The word has no standard definition. Its common uses are the metric spaces with condition (a) below and the sets that the constructions (b), (c) and (d) produce. A statement about fractals has to say which of the four it uses. Maps are nonexpanding, or bi-Lipschitz if only dimensions matter |
| Symmetry | Isometries. Bi-Lipschitz bijections keep the covering, Hausdorff and box dimensions and condition (a). Homeomorphisms keep only the covering dimension, since [0,1] with the distance √abs(x−y) has Hausdorff dimension 2 |
| Dimension | Covering dimension ≤ Hausdorff dimension for every nonempty separable metric space, and Hausdorff dimension ≤ lower box dimension for every nonempty totally bounded one. They are defined in [ZD04](CLASSIFIERS_03_SPACES.md#zd04), [ZD05](CLASSIFIERS_03_SPACES.md#zd05) and [ZD16](CLASSIFIERS_03_SPACES.md#zd16) |
| Classification | Sets are compared by isometry or by bi-Lipschitz maps, random sets by their laws. A set does not determine the maps that produce it. The interval [0,1] is the attractor of x/2, (x+1)/2 and also of x/3, (x+1)/3, (x+2)/3 |
| Realization | Let f₁,…,fₘ, m ≥ 1, be maps of a nonempty complete metric space with Lipschitz constants below 1, called contractions. They have exactly one nonempty compact set K with K=⋃ fᵢ(K). Similarities of ℝⁿ with the open set condition give [G08](OBJECTS_05_METRICS.md#g08) |

**G** Covers by sets of one size test the box dimensions, covers by sets of varying size the Hausdorff dimension. **T** No tensor structure is given. **Cn** For compact X the algebra C(X) determines the covering dimension. The Hausdorff dimension needs the distance. **Sch** The finite words in the maps fᵢ form a projective system of finite sets. Its limit maps onto the attractor of (b).

**Usages.** None of the constructions (b), (c), (d) implies (a). The Mandelbrot set is called a fractal because of its boundary. The set has interior points, so its Hausdorff and covering dimensions are both 2, while its boundary has (a) with 2 and 1 by a theorem of Shishikura.

| Usage | Condition | Relation to (a) |
|---|---|---|
| (a) By dimension, proposed by Mandelbrot | A nonempty separable metric space whose Hausdorff dimension is larger than its covering dimension | Holds if the Hausdorff dimension is finite and no integer. The converse fails for the Sierpiński tetrahedron, with four maps of ratio 1/2 toward the corners of a regular tetrahedron and the dimensions 2 and 1. The irrational numbers have (a) with 1 and 0 |
| (b) Attractor | The nonempty compact set K with K=⋃ fᵢ(K) for finitely many contractions fᵢ of a complete metric space. It is self-similar, self-affine or self-conformal if the fᵢ are similarities, affine maps or conformal maps | [0,1] with the maps x/2 and (x+1)/2 does not have (a) |
| (c) Statistically self-similar set | A random variable K with values in the nonempty compact subsets of ℝᵈ, with the Hausdorff distance, that has the same law as ⋃ fᵢ(Kᵢ). Here (f₁,…,fₘ) is a random finite nonempty family of contractions of ℝᵈ, and the Kᵢ have the law of K and are independent of each other and of the family. The constant ones are the attractors of (b) in ℝᵈ. The path of a Brownian motion over the time interval [0,1] is counted here too. It consists of two independent copies of itself scaled by 1/√2, but the second one is moved to the end of the first, so the second map depends on the first copy | The Brownian path has almost surely the dimensions 2 and 1 for d ≥ 2. For d=1 it is an interval and does not have (a) |
| (d) Limit of a conformal dynamical system | The Julia set of a rational map f of degree at least 2, which consists of the points of the Riemann sphere without a neighborhood on which the iterates of f are equicontinuous, or the limit set of an infinite discrete group of isometries of hyperbolic space, which consists of the accumulation points of an orbit on the sphere at infinity | The Julia set of z² is the unit circle and does not have (a) |

**Affine maps.** The points (Σ xₖ3^(−k), Σ yₖ2^(−k)), summed over k ≥ 1 with all pairs (xₖ,yₖ) among (0,0), (1,1) and (2,0), form the attractor of three affine maps of the plane. Its Hausdorff dimension is log₂(1+2^(log₃2)) ≈ 1.350 and its box dimension is 2−log₃2 ≈ 1.369.

**Evidence.** Mandelbrot, *The Fractal Geometry of Nature* (1982), for (a), Hutchinson, *Fractals and self-similarity* (1981), for (b), Falconer, *Random fractals* (1986), Mauldin and Williams, *Random recursive constructions: asymptotic geometric and topological properties* (1986), and Graf, *Statistically self-similar fractals* (1987), for (c), and Falconer, *Fractal Geometry*, for self-affine sets, Brownian paths and Julia sets. The inequality between covering and Hausdorff dimension is due to Szpilrajn, *La dimension et la mesure* (1937), and the formula for the affine example to McMullen, *The Hausdorff dimension of general Sierpiński carpets* (1984). For the boundary of the Mandelbrot set see Shishikura, *The Hausdorff dimension of the boundary of the Mandelbrot set and Julia sets* (1998).

**Check.** The graph of the Cantor function is the attractor of the affine maps (x/3,y/2), ((x+1)/3,1/2) and ((x+2)/3,(y+1)/2) of the point (x,y). It is a curve of length 2, so its Hausdorff and covering dimensions are both 1. It belongs to (b) and does not have (a).
