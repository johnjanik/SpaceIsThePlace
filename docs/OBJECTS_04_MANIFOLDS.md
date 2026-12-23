# L01–L06 and L23 · Manifolds, branching and topology change

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

L-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the hypotheses in each record.

## L01

**Topological manifolds** · O04-001 · MSC2020 57N99 54D10

Topological manifolds · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Hausdorff second-countable spaces locally homeomorphic to ℝⁿ, without boundary here. Use continuous maps |
| Symmetry | Homeomorphisms |
| Dimension | Real chart dimension n. A nonempty space determines n by invariance of dimension, the empty space is an n-manifold for every n |
| Classification | Compare up to homeomorphism. A chosen atlas is auxiliary |
| Realization | The inclusion into [P01](OBJECTS_02_SEPARATION.md#p01) is fully faithful. Being a manifold is a property of the space, so no structure is forgotten |

**G** Open chart embeddings cover the space. **T** Local systems need coefficients. **Cn** C₀(M) recovers the locally compact Hausdorff space. **Sch** Sheaves glue over chart overlaps.

**Check.** An interval endpoint has a half-interval neighborhood. Deleting the endpoint leaves a connected half-interval, unlike deleting the center of an open interval. Boundary requires its own convention.

## L02

**PL manifolds** · O04-002 · MSC2020 57Q25 57Q15

Piecewise-linear manifolds · [T07](FAMILIES_01_15.md#t07)

| Principle | Model under review |
|---|---|
| Structure | Second-countable Hausdorff manifolds with PL chart changes. Maps are locally PL after subdivision |
| Symmetry | PL homeomorphisms |
| Dimension | Real chart dimension n |
| Classification | Compare compatible PL structures up to PL homeomorphism |
| Realization | Forget the PL structure to L01. A triangulation used here must be compatible with the PL atlas |

**G** Linear simplex maps probe charts. **T** No tensor data specified. **Cn** Continuous functions lose the distinguished PL maps. **Sch** Cellular diagrams require chosen cells.

**Check.** On the standard PL line x ↦ x³ is a homeomorphism but fails to be affine on any nonempty open interval. Subdivision cannot make it PL.

## L03

**smooth $C^\infty$ manifolds** · O04-003 · MSC2020 58A05 58C25

Smooth manifolds · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | L01 with a maximal smooth atlas and smooth maps |
| Symmetry | Diffeomorphisms |
| Dimension | Real chart dimension n |
| Classification | Compatible charts define one smooth structure. Isomorphisms require smooth inverses |
| Realization | Forgetting smoothness gives L01. The derivative gives [L19](OBJECTS_04_BUNDLES.md#l19) |

**G** Euclidean plots detect smooth maps. **T** Frame changes act on tensor bundles. **Cn** Smooth functions distinguish the calculus from the C₀ completion. **Sch** The smooth structure sheaf satisfies open descent.

**Check.** The smooth bijection x ↦ x³ on ℝ has no smooth inverse at zero. Its derivative there vanishes, contradicting invertibility by the chain rule.

## L04

**non-Hausdorff manifolds** · O04-004 · MSC2020 54D10 58A05

Locally Euclidean spaces allowing failure of Hausdorffness · [T04](FAMILIES_01_15.md#t04) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Second-countable smooth atlases without imposing global Hausdorffness. Use smooth maps |
| Symmetry | Diffeomorphisms preserve inseparable pairs |
| Dimension | Real chart dimension n |
| Classification | Compare by diffeomorphism with this relaxed convention |
| Realization | Forgetting the atlas gives a locally Hausdorff space as in P11 |

**G** Chart embeddings distinguish local sheets. **T** No fiber functor fixed. **Cn** Continuous scalar functions identify inseparable points. **Sch** Sections on overlapping charts retain local germs.

**Check.** The [doubled-origin line](OBJECTS_02_LOCAL.md#p13) has smooth identity transitions off zero and two distinct origins that no continuous real function separates.

## L05

**branching spaces/manifolds (distinguish definitions)** · O04-005 · MSC2020 58A35 57N80

Hausdorff branching model · [T25](FAMILIES_16_30.md#t25) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Glue three closed half-lines at their endpoints to form a tripod Y. Use products Y × ℝᵐ with stratum-preserving homeomorphisms |
| Symmetry | Permutations of the three arms act |
| Dimension | Open strata m+1, branch stratum m |
| Classification | Preserve the branch locus and incidence. This models one local branching type |
| Realization | Forgetting labels leaves a Hausdorff stratified space. No smooth branched atlas is implicit |

**G** Transverse slices detect the tripod. **T** No tensor coefficients fixed. **Cn** Continuous functions on arms must agree at the vertex. **Sch** Constructible sheaves can carry separate branch data.

**Check.** Removing the vertex of a small connected tripod neighborhood gives three components. An interval gives two and a half-interval at its endpoint gives one. L04 instead permits multiple origins.

## L06

**branching spacetimes and topology change** · O04-006 · MSC2020 53C50 54D10

Branching histories with a shared past · [T14](FAMILIES_01_15.md#t14) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Glue two copies of Minkowski space along t < 0 by identity, keeping both t=0 slices. Use time-oriented local metrics with history-preserving isomorphisms |
| Symmetry | Interchanging histories preserves the gluing when labels are forgotten |
| Dimension | Each chart has dimension 1+d with one time direction |
| Classification | Compare the glued histories and their shared region. This is a non-Hausdorff model, outside standard Hausdorff spacetime conventions |
| Realization | Identifying the two t=0 slices pointwise gives the Hausdorff branching model L05 with m=d |

**G** Each history is an open chart domain. **T** No tensor reconstruction specified. **Cn** Scalar observables agree on paired boundary events. **Sch** Local metric tensors agree on the shared past.

**Check.** Any two neighborhoods of paired events at t=0 meet at negative time. The same local Minkowski metric on each sheet does not establish a physical branching law.

## L23

**branching spacetimes and topology change** · O04-006 · MSC2020 57R70 57Z05

Change of spatial topology via a cobordism · [T08](FAMILIES_01_15.md#t08) · [T14](FAMILIES_01_15.md#t14)

| Principle | Model under review |
|---|---|
| Structure | Use a smooth pair of pants with one incoming and two outgoing circles and a Morse height with one index-one saddle. Compare by boundary-labelled height-preserving diffeomorphisms |
| Symmetry | Automorphisms preserve the critical level |
| Dimension | Surface dimension 2, regular level dimension 1 |
| Classification | Retain the cobordism and slicing. Boundary types alone omit the interior |
| Realization | Regular levels before and after the saddle differ in component count |

**G** Level sets probe the slicing. **T** A field theory would supply additional tensor data. **Cn** No operator dynamics specified. **Sch** Pushforward along height can track the changing fibers.

**Check.** Near the saddle the level equation is x²−y²=0 after translating height. The singular level crosses even though the total surface is smooth and Hausdorff. The Euler characteristic is −1, so no Lorentzian metric on the surface makes all three circles spacelike.

**Evidence.** See Lee, *Introduction to Smooth Manifolds*, Chs. 1–3, Rourke–Sanderson, *Introduction to Piecewise-Linear Topology*, Chs. 1–2, McCabe, [The Topology of Branching Universes](https://arxiv.org/abs/gr-qc/0505150), and Milnor, *Morse Theory*, §§2–3. L05, L06 and L23 are scoped examples rather than a classification of physical histories.
