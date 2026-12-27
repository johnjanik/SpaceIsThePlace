# T01–T15 · Sets, spaces and metrics

[Matrix](COVERAGE_MATRIX.md) · [Review rules](ONTOLOGY.md) · [Manuscript, master families](SpaceIsThePlace.tex) · Draft, 2026-12-19

Each T-ID indexes an overlapping family. Where a line named Range stands above a table, it defines the wider class for which the family stands, and the table works one model of it. The chosen model fixes the scope of the primary MSC2020 code and any secondary codes. A model can use only the invertible maps. The dimension refers to that model. A comparison is limited to its stated hypotheses. For the language notes, G uses test objects, T uses tensor reconstruction, Cn uses observables and Sch uses categorical coefficients. “Open” means unassessed here. Examples are local to their family, with no automatic approval or propagation of codes to other records.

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

**Range.** In general the family holds sets of any size with a relation of adjacency or incidence. Each review fixes its maps and isomorphisms. Graphs may be infinite and have loops and parallel edges ([K05](OBJECTS_01_SETS.md#k05)). Incidence geometries have elements of several types ([K13](OBJECTS_01_INCIDENCE.md#k13)), and [J14](OBJECTS_07_AFFINE.md#j14) adds axioms on points and lines. A simplicial complex names the finite vertex sets that span a face ([K06](OBJECTS_01_CELLS.md#k06)). Simplicial and cubical sets stand in [K07 and K08](OBJECTS_01_CELLS.md), matroids, quivers, Coxeter complexes, chamber systems and fans in [K11 to K16](OBJECTS_01_INCIDENCE.md), root systems in [W09](OBJECTS_11_ROOTS.md#w09), buildings in [W20](OBJECTS_11_BUILDINGS.md#w20), polyhedral and cone complexes in [DG02](OBJECTS_14_TROPICAL.md#dg02) and [DG07](OBJECTS_14_CONES.md#dg07). The rows Dimension and Classification are about simple graphs. The Realization row needs finitely many edges at each vertex, and an automorphism of an infinite graph preserves edges both ways. The table keeps finite simple graphs.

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

**Range.** In general a locale is given by its frame, a complete lattice in which finite meets distribute over all joins ([P22](OBJECTS_02_LOCALES.md#p22)), or by basic opens with a relation of covering ([P23](OBJECTS_02_LOCALES.md#p23), [P25](OBJECTS_02_LOCALES.md#p25)). Where power sets are available the two are equivalent. The frames are the complete Heyting algebras ([K18](OBJECTS_01_ORDER.md#k18)), with a ⇒ b the join of all c with c ∧ a ≤ b. The isomorphisms agree and the maps differ, since a frame map need not preserve ⇒. In the chain 0 < a < 1 one has ¬a = 0, the point with a ↦ 0 sends it to 0, and ¬0 = 1. The ideals of a Boolean algebra B ([K17](OBJECTS_01_ORDER.md#k17)) form a frame whose complemented elements form B. The points of this frame are the ultrafilters of B, and by the Boolean prime ideal theorem it is the frame of opens of the Stone space ([P16](OBJECTS_02_COMPACT.md#p16)). The regular open sets of ℝ form a frame without points ([PR07](CLASSIFIERS_05_DESCENT.md#pr07)). The table holds for all locales.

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

**Range.** In general a homotopy type is a topological space up to weak homotopy equivalence ([D01](OBJECTS_03_INVARIANTS.md#d01)). By CW approximation and Whitehead’s theorem the table describes all of them. Simplicial and cubical sets ([K07 and K08](OBJECTS_01_CELLS.md)) present homotopy types by their realizations, and Kan simplicial sets are the ∞-groupoids of [D09](OBJECTS_03_STABLE.md#d09). The types without homotopy groups above degree one are those of groupoids ([ST01](OBJECTS_15_GROUPOIDS.md#st01)). Groups and small categories have classifying spaces ([D05](OBJECTS_03_CLASSIFIERS.md#d05), [D10](OBJECTS_03_CLASSIFIERS.md#d10)), and [X,BG] classifies principal G-bundles on a CW complex X. A spectrum ([D07](OBJECTS_03_STABLE.md#d07)) consists of pointed spaces Eₙ with equivalences Eₙ ≃ ΩEₙ₊₁ and can have homotopy groups in negative degrees. Sheaves of homotopy types on a site form an ∞-topos ([ST17](OBJECTS_15_TOPOI.md#st17)). In the (∞,n)-categories of [PH14](CLASSIFIERS_08_QUANTUM.md#ph14) arrows of degree at most n need not be invertible. The table keeps single homotopy types.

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

**Range.** In general a piecewise-linear space is the realization of a simplicial complex ([K06](OBJECTS_01_CELLS.md#k06)) in which every vertex lies in finitely many faces, and a subdivision of the complex gives the same space. It need not be compact, so ℝⁿ and every open subset of a polyhedron are included. A map is PL if it sends every simplex of some subdivision of the source linearly into a simplex of the target. Two spaces are the same if a PL homeomorphism exists, equivalently if they have isomorphic subdivisions. PL manifolds, locally PL homeomorphic to ℝⁿ, stand in [L02](OBJECTS_04_MANIFOLDS.md#l02), and [L26](OBJECTS_04_MANIFOLDS.md#l26) compares them with topological and smooth ones. Without compactness the dimension is a supremum, infinite for the disjoint union of one simplex of each dimension, and a PL bijection need not be a homeomorphism, as [0,1) wound once around the boundary of a triangle shows. Simplicial sets and CW complexes, glued more freely, stand in [K07](OBJECTS_01_CELLS.md#k07) and [K09](OBJECTS_01_CELLS.md#k09). The table keeps finite complexes.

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

**Range.** In general the objects are smooth manifolds, with or without boundary, and data on them such as bundles, foliations, metrics or almost complex structures, which maps then respect. Some reviews change the class. [L04](OBJECTS_04_MANIFOLDS.md#l04) drops the Hausdorff condition: on the line with two origins ([P13](OBJECTS_02_LOCAL.md#p13)) every continuous real function has equal values at both. [N26](OBJECTS_08_INTEGRABILITY.md#n26) asks for transition maps given by convergent power series, and [Z01](OBJECTS_13_CLASSICAL.md#z01) admits singular zero sets of such series. [L24](OBJECTS_04_MANIFOLDS.md#l24) lets sheets branch. Lie groupoids ([ST02](OBJECTS_15_GROUPOIDS.md#st02)) present orbifolds and differentiable stacks ([ST04](OBJECTS_15_GROUPOIDS.md#st04)), whose points can have automorphisms. Spaces of maps such as C∞(S¹,N) are manifolds of infinite dimension if dim N > 0 ([DY25](OBJECTS_21_MAPPINGS.md#dy25)), and [L12](OBJECTS_04_SMOOTH.md#l12) adds coordinates of nonzero degree. The table keeps Hausdorff second-countable manifolds of finite dimension without boundary.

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

**Range.** In general the smooth structure of a space is given by plots into it or by functions on it. Plots define diffeological spaces and Chen spaces. Algebras or sheaves of functions define differential spaces, differentiable spaces, supermanifolds, graded manifolds and Q-manifolds. All stand in [L07 to L12](OBJECTS_04_SMOOTH.md) with maps and isomorphisms. [V05](OBJECTS_09_SINGULARITIES.md#v05) adds strata, and [DY17](OBJECTS_21_MANIFOLDS.md#dy17) tests by smooth curves. The Symmetry row needs maps given on points. The supermanifold with one odd coordinate θ is one point with the automorphisms θ ↦ cθ, c ≠ 0. Conversely the smooth functions on ℝ/(ℤ+√2ℤ) are constant, as on a point. A generalized function, or distribution, on a smooth manifold M is a continuous linear functional on the compactly supported smooth densities of M. A smooth function f gives ρ ↦ ∫fρ. Generalized functions form a sheaf and pull back along submersions. Evaluation at a point does not extend continuously: exp(−n²x²) tends to zero as a generalized function on ℝ and is 1 at x = 0. The table keeps diffeological spaces.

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

**Range.** In general a distance is symmetric and finite, satisfies the triangle inequality and is zero exactly between equal points ([G01](OBJECTS_05_COMPARISON.md#g01)). Length spaces, trees, hyperbolic spaces, spaces with curvature bounds and fractals are metric spaces with extra conditions, and [G02](OBJECTS_05_COMPARISON.md#g02) adds a measure. Some reviews use fewer maps, such as the isometries of [G10](OBJECTS_05_TENSORS.md#g10). By Myers and Steenrod the surjective isometries between connected Riemannian manifolds are the diffeomorphisms that preserve the metric tensor. A uniform structure ([P20](OBJECTS_02_COMPACT.md#p20)) is weaker and only says which pairs of points are close. A separated one comes from a distance exactly if it has a countable base of entourages. The distances d, 2d and min(d,1) give the same one. A Finsler function F ([G13](OBJECTS_05_TENSORS.md#g13)) gives the infimum of the lengths of curves from x to y. This satisfies the triangle inequality and is symmetric exactly if F(−v)=F(v) for all v. The table keeps metric spaces.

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

**Range.** In general a measure is a countably additive function μ with μ(∅)=0 from a σ-algebra of events to [0,∞] ([I01](OBJECTS_06_MEASURES.md#i01)). On ℝⁿ Lebesgue measure has mass ∞. The integral of a measurable g ≥ 0 is the supremum of Σcᵢμ(Aᵢ) over finitely many disjoint events Aᵢ and numbers cᵢ > 0 with g ≥ cᵢ on Aᵢ. A measurable f pushes μ to ν exactly if ∫g∘f dμ = ∫g dν for all such g. Sameness has three strengths: the strict isomorphism of the table, the same after removing null sets, and isomorphism of the measure algebras of [I02](OBJECTS_06_MEASURES.md#i02). Each implies the next. A null point added to finitely many points breaks only the first. Two points of total mass one with only the events ∅ and everything have the measure algebra of one point and no null set to remove. Metric spaces and groupoids with measures stand in [G02](OBJECTS_05_COMPARISON.md#g02) and [OS22](OBJECTS_20_FACTORS.md#os22). The action of L∞ on L² is faithful exactly if every event of positive mass contains one of finite positive mass. A point of infinite mass has L²=0. The table keeps strict isomorphism.

| Principle | Working scope |
|---|---|
| Structure | Measure spaces with measurable maps pushing source measure to target |
| Symmetry | Measure-preserving bimeasurable bijections |
| Dimension | Total mass is separate from dimension |
| Classification | Strict isomorphism here retains null points, unlike mod-zero equivalence |
| Realization | Pullback gives an isometry on L², losing null-set data |

**G** Indicators test measurable subsets. **T** No tensor reconstruction chosen. **Cn** L∞ acts by multiplication on L². **Sch** Comparison with sheaf coefficients open.

## T12

**Probability geometry** · MSC2020 60A10 60A05

**Range.** In general a probability space is a measure space of total mass one. Maps push law to law, and sameness has the three strengths of [T11](FAMILIES_01_15.md#t11). A probability distribution is a law on a measurable space E, such as the law of an E-valued random variable. [I05](OBJECTS_06_TRANSPORT.md#i05) defines the space of all laws on E, [I06](OBJECTS_06_TRANSPORT.md#i06) transport distances, [I03](OBJECTS_06_MEASURES.md#i03) and [I15](OBJECTS_06_MEASURES.md#i15) Gaussian laws, [I04](OBJECTS_06_MEASURES.md#i04) the law of Brownian paths, [I12](OBJECTS_06_STATES.md#i12) Gibbs laws, [PH11](CLASSIFIERS_08_QUANTUM.md#ph11) density matrices in place of laws. The rows Symmetry and Realization also hold for countable spaces with all subsets as events, the Dimension row only for finite ones. The uniform law on [0,1] gives every point weight zero, but x ↦ x² does not preserve it and a constant map has an image of mass one. The Classification row holds for Borel laws on Polish spaces and not for all laws. The table keeps finite spaces with all subsets as events.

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

**Range.** In general a Riemannian metric is a smoothly varying inner product on the tangent spaces of a smooth manifold ([SG02](CLASSIFIERS_02_FRAMES.md#sg02)). If the manifold is not connected, the Realization row holds on each component. Some reviews add data, such as an almost complex structure ([N07](OBJECTS_08_HERMITIAN.md#n07)) or a cubic form ([I16](OBJECTS_06_INFORMATION.md#i16)), and [J04](OBJECTS_07_CONFORMAL.md#j04) keeps the metric only up to positive functions. Others change the class. A Finsler function F ([G13](OBJECTS_05_TENSORS.md#g13)) comes from a Riemannian metric exactly if F² is a quadratic form on every tangent space. The unit sphere of ℓ² ([DY07](OBJECTS_21_MANIFOLDS.md#dy07)) has infinite dimension. [V07](OBJECTS_09_STRATA.md#v07) admits conical points, where the metric need not extend. The quotient of the hyperbolic plane by the modular group ([SC08](CLASSIFIERS_10_AUTOMORPHIC.md#sc08)) has two points with cone angles π and 2π/3. The table keeps connected Riemannian manifolds of finite dimension.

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

**Range.** In general a pseudo-Riemannian metric is a smoothly varying nondegenerate symmetric form of constant signature (p,q) on the tangent spaces of a manifold ([G11](OBJECTS_05_TENSORS.md#g11)). It is Lorentzian if p ≥ 1 and q = 1, and a time orientation is then a continuous choice of one of the two cones of vectors v with g(v,v) < 0 ([G12](OBJECTS_05_TENSORS.md#g12)). Nets of observables ([PH12](CLASSIFIERS_08_QUANTUM.md#ph12)) are indexed by regions of such a spacetime, and [J08](OBJECTS_07_BOUNDARIES.md#j08) keeps only the conformal class of a metric on the boundary at infinity. Some reviews leave the class. [L06](OBJECTS_04_MANIFOLDS.md#l06) glues Lorentzian manifolds along open sets without the Hausdorff condition. [L25](OBJECTS_04_MANIFOLDS.md#l25) starts from a partial order of events without a metric. The curves whose tangents are future-directed with g(v,v) ≤ 0 give such an order if none of them is closed. Among Minkowski spaces of dimension at least three this order determines the metric up to a constant factor. The table keeps metrics with both signs present.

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

**Range.** In general the spaces are taken over any field or skew field K and in any dimension, with affine maps in [J01](OBJECTS_07_AFFINE.md#j01) and projective maps in [J12](OBJECTS_07_AFFINE.md#j12), ℍP³ among them. [J14](OBJECTS_07_AFFINE.md#j14) starts from axioms on points, lines and parallels, and its planes include 𝕆P², which comes from no K. [K13](OBJECTS_01_INCIDENCE.md#k13) keeps an incidence relation without axioms. The maps of J14 are the bijections that carry lines onto lines and, for affine spaces, keep parallelism. Over ℝ, from dimension two on, these are the affine and projective maps. Conjugation on ℂP² is one and is not projective, so the Symmetry row depends on the choice of maps. The Dimension row counts over K. The dimension fixes the class for each K, and not among the planes of J14. Over a base scheme one takes 𝔸ⁿ of [Y19](OBJECTS_10_SCHEMES.md#y19) and ℙⁿ of [Y20](OBJECTS_10_SCHEMES.md#y20) with all morphisms. Affine and projective manifolds stand in [J02](OBJECTS_07_AFFINE.md#j02) and [J13](OBJECTS_07_AFFINE.md#j13). The table keeps real spaces of finite dimension.

| Principle | Working scope |
|---|---|
| Structure | Real affine n-space and real projective n-space with invertible affine and projective maps respectively |
| Symmetry | Affine group and PGL(n+1,ℝ) |
| Dimension | Both real n for n≥1 |
| Classification | Within each standard model dimension fixes the isomorphism class |
| Realization | Removing a hyperplane gives an affine chart. Preserving that hyperplane preserves parallelism |

**G** Projective points are vector lines. **T** Linear frame changes descend modulo scalars. **Cn** Continuous functions alone forget incidence. **Sch** Sheaves restrict along an open chart.
