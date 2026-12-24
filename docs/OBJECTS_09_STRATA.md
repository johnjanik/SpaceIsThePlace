# V01–V03 and V07 · Strata, pseudomanifolds and links

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

V-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the stated hypotheses.

## V01

**Whitney stratified spaces** · O09-001 · MSC2020 58A35 57N80

Embedded Whitney stratifications · [T25](FAMILIES_16_30.md#t25) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | A locally closed subset of a smooth manifold partitioned locally finitely into connected, locally closed smooth strata. If a distinct stratum meets the closure of another, it lies in that closure and has smaller dimension. Require Whitney (a) and (b) below |
| Symmetry | Ambient diffeomorphisms preserving the partition, allowing compatible permutations |
| Dimension | Record each real stratum dimension and its ambient codimension |
| Classification | Use ambient stratified diffeomorphism for this model. The frontier order alone omits tangent and secant limits |
| Realization | Order strata by S ≤ R when S lies in the closure of R. This gives a [poset](OBJECTS_01_INCIDENCE.md#k10) |

**G** Transverse disks probe links. **T** A local system on each stratum leaves gluing unspecified. **Cn** Continuous functions alone forget a marked partition. **Sch** Constructible sheaves can carry attachment data across strata.

**Check.** For lower S and upper R take xᵢ in R and yᵢ in S converging to y in S. In local coordinates suppose TₓᵢR tends to τ. Condition (a) requires TᵧS ⊆ τ. Condition (b) requires every simultaneous limiting secant line through xᵢ,yᵢ to lie in τ. For three straight open rays and their common vertex, each incident pair passes both tests since the secant and tangent lines agree.

## V02

**pseudomanifolds** · O09-002 · MSC2020 55N33 57N80

Stratified topological pseudomanifolds without boundary · [T25](FAMILIES_16_30.md#t25) · [T06](FAMILIES_01_15.md#t06)

**Range.** Without a chosen filtration a pseudomanifold of dimension n is a space that admits one as in the table, compared by homeomorphisms. The filtration is not unique: a point of ℝⁿ with n ≥ 2 may be declared a stratum. The older simplicial notion takes a countable locally finite simplicial complex in which every simplex lies in an n-simplex and every (n−1)-simplex lies in exactly two, n ≥ 1, often with the condition that n-simplices are joined through (n−1)-simplices. Filtered by its skeleta below dimension n−1 it is an example of the first notion. The converse fails: Freedman’s closed four-manifold with intersection form E₈ has no triangulation. With boundary one takes a closed B ⊂ X such that X∖B and B are pseudomanifolds of dimension n and n−1 and B has a neighborhood B × [0,1) respecting the filtrations. The simplicial condition “at most two” is wider. A closed disc with two boundary points identified satisfies it and has no such neighborhood at the common point. Some authors also admit strata of codimension one. The table takes a chosen filtration, no boundary and no such strata.

| Principle | Model under review |
|---|---|
| Structure | Use a locally compact second-countable Hausdorff space filtered by closed subsets with manifold strata, dense n-dimensional regular part, no codimension-one stratum and recursively conical charts V03. The links are compact pseudomanifolds. Zero-dimensional models are discrete |
| Symmetry | Filtration-preserving homeomorphisms |
| Dimension | Pure real dimension n. The link at a k-stratum has dimension n−k−1 for k below n |
| Classification | Compare filtered spaces. Connected links are an additional normality condition, not required here |
| Realization | A perversity specifies allowable chain intersections with singular strata for intersection homology |

**G** Punctured normal slices probe the link. **T** Local systems on the regular stratum require coefficient choices. **Cn** No operator domain is specified at the singular locus. **Sch** Intersection complexes require perversity and coefficient data.

**Check.** The suspension of a two-torus has regular part T² × (−1,1) and two isolated vertices with link T². At either vertex the local degree-two integral homology is H₁(T²)=ℤ² by the cone pair sequence. It vanishes at a Euclidean three-manifold point, so these vertices are genuinely singular.

## V03

**conical spaces** · O09-003 · MSC2020 57N80 58A35

Topologically conical stratified spaces · [T25](FAMILIES_16_30.md#t25) · [T04](FAMILIES_01_15.md#t04)

**Range.** In the widest topological use every point has an open neighborhood Z × C(L) with Z any space and L any stratified space, where Z × {tip} lies in the stratum of the point and the sets r<ε form a neighborhood base at the tip. For compact L this is the quotient topology of the table. For L infinite and discrete the quotient topology has no countable base at the tip. In this sense a Cantor set with one stratum is conical, and the table excludes it by Z=ℝᵏ. Isomorphisms are stratum-preserving homeomorphisms. A nonempty subset of ℝᴺ closed under multiplication by all t ≥ 0 is such a cone on its intersection with the unit sphere. The name also belongs to metric spaces, namely cones with the distance given by the law of cosines and length spaces with metric dr²+r²h(r) near isolated tips. [V07](OBJECTS_09_STRATA.md#v07) defines both. If the links are closed manifolds, forgetting the metric gives a space as in the table, and cones on circles of different lengths then agree. The table takes compact links, charts ℝᵏ × C(L) and no metric.

| Principle | Model under review |
|---|---|
| Structure | A point of a k-stratum has a stratified neighborhood modeled on ℝᵏ × C(L), with L a compact stratified link and C(L) the quotient of L × [0,1) collapsing L × {0}. Use a point as the cone on the empty link |
| Symmetry | Stratum-preserving homeomorphisms |
| Dimension | For a nonempty link of top dimension ℓ the chart has top dimension k+ℓ+1 |
| Classification | Retain stratified charts. No canonical link parametrization, cone angle or smooth structure is assumed |
| Realization | Removing the tip from the normal cone gives L × (0,1), which retracts to L |

**G** Radial slices at positive parameter exhibit the link. **T** Link monodromy requires additional transport data. **Cn** A metric cone needs a metric on the link. **Sch** Constructible coefficients can distinguish the tip from its complement.

**Check.** The cone on three points is the local [tripod model](OBJECTS_04_MANIFOLDS.md#l05). It is conical and admits V01, but its vertex has codimension one, excluded in V02. Conversely the cone on a circle is locally a plane even if its center is a marked stratum.

**Evidence.** Whitney, *Tangents to an analytic variety* (1965), Goresky–MacPherson, *Stratified Morse Theory*, Part I, and Friedman, *Singular Intersection Homology*, Chs. 2–3. For pseudomanifolds without a chosen stratification see Goresky–MacPherson, *Intersection homology II* (1983), and for boundaries Friedman–McClure, [Cup and cap products in intersection (co)homology](https://arxiv.org/abs/1106.4799). For conical charts with an arbitrary factor see Lurie, *Higher Algebra*, Appendix A.5. The chart model uses topological cones. See [V06](OBJECTS_09_QUOTIENTS.md#v06) for a metric and isotropy refinement.

## V07

**conical spaces** · O09-003 · MSC2020 53C23 58A35

Metric cones and Riemannian spaces with conical points · [T10](FAMILIES_01_15.md#t10) · [T25](FAMILIES_16_30.md#t25) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | The cone C(L) on a metric space L is L × [0,∞) with L × {0} collapsed to the tip and distance √(s²+t²−2st cos min(d(x,y),π)) between (x,s) and (y,t). A space with conical points is a length space that is a smooth Riemannian n-manifold, n ≥ 2, outside a closed discrete set. Near each point p of this set the metric is dr²+r²h(r) on (0,ε) × L, with r the distance to p, L a closed manifold and h(r) Riemannian metrics on L that are smooth up to r=0 |
| Symmetry | Isometries. They permute the conical points that are not smooth and preserve the metric h(0) of the link |
| Dimension | n = dim L + 1 |
| Classification | Up to isometry. A conical point is exactly conical if h can be taken constant, so that a neighborhood is a ball around the tip of C(L) |
| Realization | Forgetting the metric gives a conical space [V03](OBJECTS_09_STRATA.md#v03) with the conical points as strata of dimension zero |

**G** Spheres of radius r around p, rescaled by 1/r, converge to the link with metric h(0). **T** Parallel transport on the smooth part gives its holonomy group. For the cone on a circle of length θ it is generated by the rotation by θ. **Cn** On an exact cone over a closed L the Laplacian on smooth functions with compact support away from the tip is essentially self-adjoint exactly if dim L ≥ 3. In lower dimension a condition at the tip has to be chosen. **Sch** Sheaves on the space see the stratified topology and neither the length of a link nor an angle.

The cone on a circle of length θ is the plane with cone angle θ. It is flat outside the tip, and transport once around the tip rotates by θ. For θ=4π this rotation is trivial and the tip is still singular. For a closed L of dimension ℓ ≥ 2 the cone is flat outside the tip exactly if L has constant curvature 1, and Ricci-flat exactly if Ric=(ℓ−1)h. The tip of an exact cone is a smooth point exactly if L is the round unit sphere, which for ℓ=1 means length 2π.

Conical does not mean exactly conical. The unit sphere modulo rotations of order m ≥ 2 around an axis has the metric dr²+sin²r dφ² near each fixed point, with φ of period 2π/m. Here h(r)=(sin r/r)²dφ² varies with r, and the curvature is 1, while an exact cone on a circle is flat. Many authors also allow singular strata of dimension k, with local model ℝᵏ × C(L) and metric dy²+dr²+r²h up to terms that vanish at r=0.

**Evidence.** Burago, Burago and Ivanov, *A Course in Metric Geometry* (2001), for cones over metric spaces. Cheeger, *Spectral geometry of singular Riemannian spaces* (1983), for conical metrics and their Laplacian. Melrose and Wunsch, [Propagation of singularities for the wave equation on conic manifolds](https://arxiv.org/abs/math/0111255), for metrics that are conical and not exactly conical. The metric cone in [V06](OBJECTS_09_QUOTIENTS.md#v06) is the cone on the circle of length 2π/m.

**Check.** On a circle L of length 4π let y be opposite to x, so d(x,y)=2π. The points (x,1) and (y,1) have distance √(2−2cos π)=2 in C(L), the length of the path through the tip. Without the minimum the formula gives √(2−2cos 2π)=0 for two different points, so it defines no metric. On a circle of length at most 2π all distances are at most π and the minimum has no effect.
