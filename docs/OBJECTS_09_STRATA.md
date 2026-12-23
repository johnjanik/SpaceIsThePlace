# V01–V03 · Strata, pseudomanifolds and links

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

| Principle | Model under review |
|---|---|
| Structure | A point of a k-stratum has a stratified neighborhood modeled on ℝᵏ × C(L), with L a compact stratified link and C(L) the quotient of L × [0,1) collapsing L × {0}. Use a point as the cone on the empty link |
| Symmetry | Stratum-preserving homeomorphisms |
| Dimension | For a nonempty link of top dimension ℓ the chart has top dimension k+ℓ+1 |
| Classification | Retain stratified charts. No canonical link parametrization, cone angle or smooth structure is assumed |
| Realization | Removing the tip from the normal cone gives L × (0,1), which retracts to L |

**G** Radial slices at positive parameter exhibit the link. **T** Link monodromy requires additional transport data. **Cn** A metric cone needs a metric on the link. **Sch** Constructible coefficients can distinguish the tip from its complement.

**Check.** The cone on three points is the local [tripod model](OBJECTS_04_MANIFOLDS.md#l05). It is conical and admits V01, but its vertex has codimension one, excluded in V02. Conversely the cone on a circle is locally a plane even if its center is a marked stratum.

**Evidence.** Whitney, *Tangents to an analytic variety* (1965), Goresky–MacPherson, *Stratified Morse Theory*, Part I, and Friedman, *Singular Intersection Homology*, Chs. 2–3. The chart model uses topological cones. See [V06](OBJECTS_09_QUOTIENTS.md#v06) for a metric and isotropy refinement.
