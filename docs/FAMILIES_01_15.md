# T01–T15 · Sets, spaces and metrics

[Matrix](COVERAGE_MATRIX.md) · [Review rules](ONTOLOGY.md) · [Manuscript, master families](SpaceIsThePlace.tex) · Draft, 2026-12-19

Each T-ID indexes an overlapping family. The chosen model fixes the scope of the primary MSC2020 code and any secondary codes. A model can use only the invertible maps. The dimension refers to that model. A comparison is limited to its stated hypotheses. For the language notes, G uses test objects, T uses tensor reconstruction, Cn uses observables and Sch uses categorical coefficients. “Open” means unassessed here. Examples are local to their family, with no automatic approval or propagation of codes to other records.

## T01

**Set-theoretic geometry** · MSC2020 18B05 03E20

| Principle | Working scope |
|---|---|
| Structure | Small sets and functions in a fixed universe |
| Symmetry | All bijections of a set |
| Dimension | Cardinality, including zero |
| Classification | Bijections identify exactly equinumerous sets |
| Realization | Discrete topology embeds sets fully faithfully into T04, see F01 for nonempty finite sets |

**G** Maps from a singleton recover elements. **T** Linearization needs a chosen commutative ring. **Cn** Complex functions on a nonempty finite set give F02. **Sch** A discrete set gives a condensed set via locally constant maps.

## T02

**Order and lattice geometry** · MSC2020 06A06 06B05

| Principle | Working scope |
|---|---|
| Structure | Posets with monotone maps, lattice homomorphisms additionally preserve binary joins and meets |
| Symmetry | Order automorphisms |
| Dimension | Finite height here counts strict steps in a longest chain |
| Classification | Order isomorphism preserves and reflects comparison |
| Realization | Upper sets define an Alexandrov topology in T04 with x ≤ y iff x lies in the closure of {y} |

**G** Maps from a two-element chain test comparison. **T** No fiber functor chosen. **Cn** Open for non-Hausdorff examples. **Sch** Sheaves on upper sets give diagram data.

## T03

**Combinatorial geometry** · MSC2020 05C60 51A05

| Principle | Working scope |
|---|---|
| Structure | Finite simple graphs and adjacency-preserving vertex maps, with incidence geometries a separate branch |
| Symmetry | Vertex permutations preserving edges |
| Dimension | A nonempty graph with edges has a 1-dimensional simplicial model |
| Classification | Adjacency matrices agree up to simultaneous row and column permutation |
| Realization | Geometric realization in T07 forgets bivalent subdivisions up to homeomorphism |

**G** Maps from an edge detect adjacency. **T** Representation of the symmetry group alone omits the graph. **Cn** Adjacency acts on square-summable vertex functions. **Sch** Cellular sheaves use vertex and edge data.

## T04

**Topological geometry** · MSC2020 54A05 54D10

| Principle | Working scope |
|---|---|
| Structure | Topological spaces and continuous maps |
| Symmetry | Homeomorphisms |
| Dimension | Covering dimension for compact metric examples, C01 has 0 |
| Classification | Homeomorphism preserves opens in both directions |
| Realization | Inverse image of opens gives a frame map in reverse, see T05 |

**G** Maps to S01 classify opens. **T** No tensor input specified. **Cn** Continuous functions reconstruct compact Hausdorff spaces. **Sch** Open-cover descent gives sheaves.

## T05

**Point-free geometry** · MSC2020 18F70 06D22

| Principle | Working scope |
|---|---|
| Structure | Locales, with arrows opposite to frame maps preserving arbitrary joins and finite meets |
| Symmetry | Frame automorphisms |
| Dimension | No uniform dimension assigned |
| Classification | Isomorphic frames determine isomorphic locales |
| Realization | Points are frame maps to the two-element frame. Recover a space from its opens by points for sober spaces |

**G** Test locales avoid requiring enough points. **T** No coefficient category fixed. **Cn** Pointwise observables may miss nonspatial data. **Sch** Sheaves give a localic topos in T33.

## T06

**Homotopy geometry** · MSC2020 55P15 18N60

| Principle | Working scope |
|---|---|
| Structure | CW complexes and continuous maps localized at homotopy equivalences |
| Symmetry | Self-equivalences up to homotopy |
| Dimension | Truncation degree is separate from CW dimension |
| Classification | Homotopy type, so an interval and a point coincide |
| Realization | Singular complexes retain higher homotopy data, unlike passage to connected components |

**G** Mapping spaces retain homotopies. **T** Fundamental group representations see only part of the type. **Cn** Continuous functions can distinguish the interval from a point. **Sch** Local systems are functors from the fundamental ∞-groupoid.

## T07

**Piecewise-linear geometry** · MSC2020 57Q05 57Q25

| Principle | Working scope |
|---|---|
| Structure | Finite simplicial polyhedra with maps linear on suitable subdivisions |
| Symmetry | PL homeomorphisms |
| Dimension | Maximum simplex dimension for nonempty finite complexes |
| Classification | PL homeomorphism permits subdivision |
| Realization | Forgetting the PL structure gives T04 and then a homotopy type in T06 |

**G** Affine simplices probe gluing. **T** No tensor category specified. **Cn** Continuous functions lose triangulation. **Sch** Face diagrams encode cellular coefficients.

## T08

**Differential geometry** · MSC2020 58A05 58C25

| Principle | Working scope |
|---|---|
| Structure | Hausdorff second-countable smooth real manifolds and smooth maps |
| Symmetry | Diffeomorphisms |
| Dimension | Real chart dimension n on each component |
| Classification | Maximal atlases of compatible charts, modulo diffeomorphism |
| Realization | Tangent functor sends a smooth map to its derivative on tangent bundles |

**G** Smooth plots on Euclidean opens. **T** Frame representations produce associated bundles. **Cn** Smooth functions pull back contravariantly. **Sch** Sheaf of smooth functions satisfies open descent.

## T09

**Generalized smooth geometry** · MSC2020 58A40 18F20

| Principle | Working scope |
|---|---|
| Structure | Diffeological spaces with plot-preserving maps. Plots on Euclidean opens contain constants, glue locally and admit smooth precomposition |
| Symmetry | Smooth bijections with smooth inverse |
| Dimension | Plot domain dimension varies even on a line |
| Classification | A bijection must transport the complete plot family both ways |
| Realization | Final topology for all plots gives T04. Generalized functions need a separate model |

**G** Plots themselves are tests. **T** No fiber functor fixed. **Cn** Smooth real observables test plots in one direction. **Sch** Plots form a concrete sheaf on Euclidean opens.

## T10

**Metric geometry** · MSC2020 54E35 51F30

| Principle | Working scope |
|---|---|
| Structure | Metric spaces with nonexpanding maps |
| Symmetry | Surjective isometries |
| Dimension | Hausdorff dimension uses the distance, see C02 |
| Classification | Isometry preserves all pairwise distances |
| Realization | Open balls define a topology. Distinct metrics can induce it |

**G** Two-point metrics test distance bounds. **T** No tensor input chosen. **Cn** For compact spaces the Lipschitz seminorm recovers distances by a supremum. **Sch** Sheaves on opens alone forget the metric.

## T11

**Measure-theoretic geometry** · MSC2020 28A12 28A25

| Principle | Working scope |
|---|---|
| Structure | Finite measure spaces with measurable maps pushing source measure to target |
| Symmetry | Measure-preserving bimeasurable bijections |
| Dimension | Total mass is separate from dimension |
| Classification | Strict isomorphism here retains null points, unlike mod-zero equivalence |
| Realization | Pullback gives an isometry on L², losing null-set data |

**G** Indicators test measurable subsets. **T** No tensor reconstruction chosen. **Cn** L∞ acts by multiplication on L². **Sch** Comparison with sheaf coefficients open.

## T12

**Probability geometry** · MSC2020 60A10 60A05

| Principle | Working scope |
|---|---|
| Structure | Finite nonempty probability spaces with full power set and deterministic law-preserving maps |
| Symmetry | Permutations of equally weighted outcomes |
| Dimension | On n labelled outcomes the law simplex has affine dimension n−1 |
| Classification | Unlabelled spaces correspond to multisets of weights including zeros |
| Realization | Pushforward sums weights over fibers. A statistical submodel leads to T40 |

**G** Maps to a binary outcome give event probabilities. **T** No fiber functor fixed. **Cn** Expectation gives a state on functions. **Sch** Finite pushforward sums weighted contributions.

## T13

**Riemannian geometry** · MSC2020 53C20 53B20

| Principle | Working scope |
|---|---|
| Structure | Connected Riemannian manifolds with isometries |
| Symmetry | Metric-preserving diffeomorphisms |
| Dimension | Real dimension n, signature (n,0) |
| Classification | Isometry requires pullback equality of metrics |
| Realization | Infimum of lengths of joining curves yields T10 |

**G** Curves measure tangent lengths. **T** Orthonormal frames turn representations of O(n) into associated bundles. **Cn** Scalar Laplacian on closed manifolds leads to T38. **Sch** Metric ball sheaves require the distance as input.

## T14

**Pseudo-Riemannian geometry** · MSC2020 53C50 53B30

| Principle | Working scope |
|---|---|
| Structure | Pseudo-Riemannian manifolds with isometries, both signs present |
| Symmetry | Frame group O(p,q), distinct from global isometries |
| Dimension | Real p+q with p positive and q negative directions |
| Classification | Signature classifies tangent forms over ℝ, global isometry needs more |
| Realization | Null cones survive positive conformal rescaling. Indefinite lengths do not give T10 distances |

**G** Tangent vectors probe the quadratic form. **T** Frame representations give tensor bundles. **Cn** Positive Hilbert spectral data need extra choices. **Sch** Causal sheaf comparison open.

## T15

**Affine and projective geometry** · MSC2020 51A05 51A15

| Principle | Working scope |
|---|---|
| Structure | Real affine n-space and real projective n-space with invertible affine and projective maps respectively |
| Symmetry | Affine group and PGL(n+1,ℝ) |
| Dimension | Both real n for n≥1 |
| Classification | Within each standard model dimension fixes the isomorphism class |
| Realization | Removing a hyperplane gives an affine chart. Preserving that hyperplane preserves parallelism |

**G** Projective points are vector lines. **T** Linear frame changes descend modulo scalars. **Cn** Continuous functions alone forget incidence. **Sch** Sheaves restrict along an open chart.
