# Q03 · Sets, manifolds and metric spaces

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ZD records give a dimension convention, its inputs and the permissible Z-axis comparison. The first MSC2020 code is primary. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Each placement is local to its stated hypotheses.

## ZD01

**Cardinality — Sets (not geometric dimension)** · Q03-001 · MSC2020 03E10 54F45

Cardinality of an underlying set · [T01](FAMILIES_01_15.md#t01) · [T04](FAMILIES_01_15.md#t04)

| Principle | Dimension convention |
|---|---|
| Structure | Forget all structure except the elements of a set X |
| Symmetry | Arbitrary bijections preserve cardinality |
| Dimension | The cardinal of X is its size up to bijection |
| Classification | Finite counts and infinite cardinals use the same equivalence relation |
| Realization | The ternary Cantor set C is encoded by infinite strings of zeros and twos |

**G** Maps from a singleton select elements. **T** No tensor structure specified. **Cn** A counting-measure Hilbert space adds a measure convention. **Sch** The underlying set functor discards topology.

**Placement.** Use a cardinality display with a named underlying set. Never use the cardinal as a manifold height.

**Loss.** Equal cardinalities cannot recover connectedness or dimension.

**Check.** C has continuum cardinality, as does the interval. Their covering dimensions are zero and one.

## ZD02

**Manifold / complex — $\dim_{\mathbb R} S^3=3$, $\dim_{\mathbb C} K3=2$** · Q03-002 · MSC2020 58A05 32Q55 14J28

Real and complex chart dimension · [T08](FAMILIES_01_15.md#t08) · [T17](FAMILIES_16_30.md#t17)

| Principle | Dimension convention |
|---|---|
| Structure | Take a nonempty pure-dimensional smooth real or complex manifold |
| Symmetry | Diffeomorphisms preserve real dimension and biholomorphisms preserve complex dimension |
| Dimension | A complex m-chart has 2m real coordinates |
| Classification | Count local model coordinates over the stated scalar field |
| Realization | Underlying real charts give the conversion from m to 2m |

**G** A chart is a local test, distinct from an embedding into ambient space. **T** Complex tangent spaces have complex rank m. **Cn** Metric spectral comparisons need a chosen operator. **Sch** The tangent sheaf has locally constant rank in the corresponding category.

**Placement.** Double only for the underlying real manifold of the specified complex manifold. Use componentwise values when dimensions vary.

**Loss.** Realification can discard complex structure.

**Check.** S³ has real dimension three as a regular level in ℝ⁴. A smooth complex K3 surface has complex dimension two and real dimension four.

## ZD04

**Covering/topological — Cantor space 0** · Q03-004 · MSC2020 54F45 54D20

Lebesgue covering dimension · [T04](FAMILIES_01_15.md#t04) · [T05](FAMILIES_01_15.md#t05)

| Principle | Dimension convention |
|---|---|
| Structure | Use nonempty paracompact Hausdorff spaces and open covers |
| Symmetry | Homeomorphisms preserve the value |
| Dimension | Least n for which each open cover admits an open refinement of multiplicity at most n+1, infinite if no finite bound exists |
| Classification | Multiplicity counts simultaneous membership at a point |
| Realization | A countable clopen basis yields disjoint refinements by enumerating subordinate basis elements and subtracting earlier ones |

**G** Check refinements over the entire cover. **T** No tensor product enters the definition. **Cn** Clopen sets yield projections in bounded continuous functions. **Sch** The lattice of opens retains the refinement problem.

**Placement.** Record the topology and object. Do not move a space of field-valued points to the analytic dimension of its representing space.

**Loss.** This invariant ignores metric scaling and point count.

**Check.** Both the Cantor set and ℚ_p have countable clopen bases and dimension zero. The analytic affine line over ℚ_p has analytic dimension one, a different measurement on a different object.

## ZD05

**Hausdorff / Minkowski — Fractals, metric-dependent** · Q03-005 · MSC2020 28A78 28A80

Hausdorff dimension · [T10](FAMILIES_01_15.md#t10) · [T11](FAMILIES_01_15.md#t11)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a nonempty metric space with distance d. Use countable covers with diameters at most δ and costs equal to diameter raised to s |
| Symmetry | Bi-Lipschitz maps preserve the exponent |
| Dimension | Take the infimum of s ≥ 0 for which the limiting Hausdorff measure is zero as δ decreases to zero |
| Classification | Cover sizes may vary within a single cover |
| Realization | The middle-thirds set satisfies the open set condition of [G08](OBJECTS_05_METRICS.md#g08) for two similarities of ratio 1/3 |

**G** Test upper bounds by covers and lower bounds by measures with controlled ball mass. **T** Self-similar pieces alone need separation hypotheses for the similarity formula. **Cn** A spectral realization would need independent summability data. **Sch** The invariant uses metric diameters beyond the lattice of opens.

**Placement.** For d raised to α with 0<α≤1, divide the Hausdorff exponent by α. Keep the topology unchanged.

**Loss.** The homeomorphism type alone does not fix this exponent.

**Check.** At level k the cost is 2ᵏ3^(−ks). The uniform Cantor measure gives each basic interval mass 2^(−k), bounding mass on balls by a constant times radius to log 2/log 3. The two bounds agree.

## ZD16

**Hausdorff / Minkowski — Fractals, metric-dependent** · Q03-005 · MSC2020 28A80 28A78

Minkowski or box dimension · [T10](FAMILIES_01_15.md#t10) · [T04](FAMILIES_01_15.md#t04)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a nonempty totally bounded metric space. Let N(ε) be the minimum number of radius ε balls covering it |
| Symmetry | Bi-Lipschitz equivalence preserves both exponents |
| Dimension | Use liminf and limsup of log N(ε)/log(1/ε) as ε tends to zero |
| Classification | Report one box dimension only when the two exponents agree |
| Realization | For the Cantor example the scale 3^(−k) needs order 2ᵏ balls |

**G** Check scale-wise growth rather than a single finite sample. **T** No tensor structure required. **Cn** Spectral eigenvalue counting has different inputs. **Sch** Uniform finite covers probe one scale at a time.

**Placement.** Preserve both bounds in the absence of a limit. Compare with ZD05 only for the same compatible metric data.

**Loss.** The common scale can yield a larger exponent than variable-size Hausdorff covers.

**Check.** For {0} ∪ {1/n for n≥1}, countability gives Hausdorff dimension zero. The first c/√ε points are separated by more than 2ε for small fixed c. The remaining tail fits in an interval of length O(√ε). Hence N(ε) has order ε^(−1/2) and box dimension is 1/2.

**References.** Hurewicz and Wallman, *Dimension Theory*, for separable metric spaces, Engelking, *Dimension Theory*, chapter 3, for normal spaces, Falconer, *Fractal Geometry*, chapters 2–3, Hutchinson, *Fractals and Self-Similarity*. See [the Cantor examples C01 and C02](FOUNDATIONS.md) and [the earlier dimension examples](DIMENSIONS.md).
