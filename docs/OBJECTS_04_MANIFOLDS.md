# L01–L06 and L23–L26 · Manifolds, branching and topology change

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

L-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the hypotheses in each record.

## L01

**Topological manifolds** · O04-001 · MSC2020 57N99 54D10

Topological manifolds · [T04](FAMILIES_01_15.md#t04)

**Range.** In general a manifold of dimension n ≥ 1 may have a boundary. Then its charts are homeomorphisms onto open subsets of ℝⁿ⁻¹ × [0,∞), and the boundary ∂M is the set of points that some chart, and then every chart, sends to ℝⁿ⁻¹ × {0}. It is an (n−1)-manifold without boundary, homeomorphisms preserve it, and it has an open neighborhood homeomorphic to ∂M × [0,1), called a collar. Two manifolds are glued along a homeomorphism between unions of components of their boundaries, and collars show that the result is a manifold. For smooth manifolds the gluing uses a diffeomorphism, and the smooth structure of the result is unique up to diffeomorphism. Reviews that use manifolds with boundary say so, as [L17](OBJECTS_04_BUNDLES.md#l17), [L21](OBJECTS_04_BUNDLES.md#l21) and [L23](OBJECTS_04_MANIFOLDS.md#l23) do. The table and every review that does not mention a boundary take manifolds without boundary, and a compact one is called closed. Some authors ask for paracompact in place of second countable. Then each component is a manifold as in the table, and there may be uncountably many components.

| Principle | Model under review |
|---|---|
| Structure | Hausdorff second-countable spaces locally homeomorphic to ℝⁿ, without boundary here. Use continuous maps |
| Symmetry | Homeomorphisms |
| Dimension | Real chart dimension n. A nonempty space determines n by invariance of dimension, the empty space is an n-manifold for every n |
| Classification | Compare up to homeomorphism. A chosen atlas is auxiliary |
| Realization | The inclusion into [P01](OBJECTS_02_SEPARATION.md#p01) is fully faithful. Being a manifold is a property of the space, so no structure is forgotten |

**G** Open chart embeddings cover the space. **T** Local systems need coefficients. **Cn** C₀(M) recovers the locally compact Hausdorff space. **Sch** Sheaves glue over chart overlaps.

**Check.** An interval endpoint has a half-interval neighborhood. Deleting the endpoint leaves a connected half-interval, unlike deleting the center of an open interval. The Range line fixes the convention for a boundary, and [SX73](SUPPLEMENTAL_05_RELATIONS.md#sx73) compares it with other uses of the word.

## L02

**PL manifolds** · O04-002 · MSC2020 57Q25 57Q15

Piecewise-linear manifolds · [T07](FAMILIES_01_15.md#t07)

| Principle | Model under review |
|---|---|
| Structure | Second-countable Hausdorff manifolds with PL chart changes. Maps are locally PL after subdivision |
| Symmetry | PL homeomorphisms |
| Dimension | Real chart dimension n |
| Classification | Compare compatible PL structures up to PL homeomorphism |
| Realization | Forget the PL structure to L01. A triangulation used here must be compatible with the PL atlas. Existence and uniqueness of PL and smooth structures stand in [L26](OBJECTS_04_MANIFOLDS.md#l26) |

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

**Range.** In general a non-Hausdorff manifold of dimension n is a space in which every point has an open neighborhood homeomorphic to an open subset of ℝⁿ, with no separation axiom required. It may carry a maximal PL or smooth atlas. Maps are continuous, PL or smooth in charts, and sameness is homeomorphism, PL homeomorphism or diffeomorphism. Such a space is T₁ and locally Hausdorff. Many authors also drop second countability, which already fails for the étalé space of the sheaf of smooth functions on ℝ. Some authors reserve the name for spaces that fail to be Hausdorff, while here Hausdorff manifolds are a special case. Theorems of low-dimensional topology need the Hausdorff axiom: two copies of ℝ glued away from 0 by x ↦ x and by x ↦ x³ are homeomorphic smooth non-Hausdorff manifolds that are not diffeomorphic, although ℝ has one smooth structure up to diffeomorphism. The table takes second-countable spaces with a smooth atlas. Its rows hold for topological and PL atlases with the maps of that category.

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

**Range.** No standard definition exists. Here a branching space of dimension n ≥ 1 is in general a Hausdorff space that admits a conical stratification as in [V03](OBJECTS_09_STRATA.md#v03) whose n-dimensional strata have dense union, such that some point has a neighborhood homeomorphic to ℝⁿ⁻¹ × C(k), where C(k) is the cone on k ≥ 3 points. The branch locus is the closure of the set of these points, and k may vary along it. Maps are continuous and sameness is homeomorphism, which preserves the locus and k, since the local homology in degree n has rank k−1 there. A locally finite simplicial complex in which every simplex lies in an n-simplex branches exactly when some (n−1)-simplex lies in at least three n-simplices. Pseudomanifolds [V02](OBJECTS_09_STRATA.md#v02) never branch. Other uses are branched manifolds [L24](OBJECTS_04_MANIFOLDS.md#l24) with a tangent space at every point, non-Hausdorff manifolds [L04](OBJECTS_04_MANIFOLDS.md#l04), and geodesic spaces in which two geodesics agree at first and then part, such as ℝ² with the maximum norm. The table takes k = 3 and n = m+1.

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

**Range.** In general take any family of connected time-oriented Lorentzian manifolds of equal dimension and any curvature, called histories. Glue them along open subsets by isometries that preserve time orientation and satisfy the cocycle law. The result is a Lorentzian manifold in the wide sense of [L04](OBJECTS_04_MANIFOLDS.md#l04). Two histories branch at a pair of points, one in each, without disjoint neighborhoods. Branching is toward the future if each shared region contains the causal past of its points. Sameness is an isometry preserving time orientation and permuting the histories. The histories belong to the data: the table's model has other maximal connected Hausdorff open subsets, such as one that enters the first copy at t = 0, x < 0 and the second at t = 0, x > 0. In Minkowski space the shared region can also be the complement of the causal future J⁺(c) of an event c, with branching along the future light cone of c. For a definition by causal order see [L25](OBJECTS_04_MANIFOLDS.md#l25). The table takes two flat histories that share t < 0, and its Realization row needs this.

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

**Range.** In general a topology change is a compact smooth manifold W of dimension d+1 whose boundary is the disjoint union of closed d-manifolds M₀ and M₁ that are not diffeomorphic. Sameness is diffeomorphism compatible with the identification of the boundary. A Morse function slices W, and the type of its level sets changes only at critical values. A connected W has a time-oriented Lorentzian metric with spacelike boundary, M₀ in the past and M₁ in the future, exactly when χ(W) = χ(M₀). This means χ(W) = 0 for odd d and χ(M₀) = χ(M₁) for even d. By Geroch's theorem such a metric without closed timelike curves forces W ≅ M₀ × [0,1]. A topology change with such a metric therefore has closed timelike curves. A metric that degenerates somewhere, for instance at a saddle, or a noncompact spacetime can avoid them. Any two closed oriented 3-manifolds bound a connected W with such a metric, since every closed oriented 3-manifold bounds and connected sums with ℂP² and S¹ × S³ change χ(W) by 1 and −2. The table takes d = 1 and one saddle and keeps the height function as part of the data.

| Principle | Model under review |
|---|---|
| Structure | Use a smooth pair of pants with one incoming and two outgoing circles and a Morse height with one index-one saddle. Compare by boundary-labelled height-preserving diffeomorphisms |
| Symmetry | Automorphisms preserve the critical level |
| Dimension | Surface dimension 2, regular level dimension 1 |
| Classification | Retain the cobordism and slicing. Boundary types alone omit the interior |
| Realization | Regular levels before and after the saddle differ in component count |

**G** Level sets probe the slicing. **T** A field theory would supply additional tensor data. **Cn** No operator dynamics specified. **Sch** Pushforward along height can track the changing fibers.

**Check.** Near the saddle the level equation is x²−y²=0 after translating height. The singular level crosses even though the total surface is smooth and Hausdorff. The Euler characteristic is −1, so no Lorentzian metric on the surface makes all three circles spacelike.

**Evidence.** See Lee, *Introduction to Smooth Manifolds*, Chs. 1–3, Rourke–Sanderson, *Introduction to Piecewise-Linear Topology*, Chs. 1–2, McCabe, [The Topology of Branching Universes](https://arxiv.org/abs/gr-qc/0505150), and Milnor, *Morse Theory*, §§2–3. On boundaries and collars see Brown, *Locally flat imbeddings of topological manifolds* (1962). On non-Hausdorff manifolds see Haefliger and Reeb, *Variétés (non séparées) à une dimension et structures feuilletées du plan* (1957), Lysynskyi and Maksymenko, [Classification of differentiable structures on the non-Hausdorff line with two origins](https://arxiv.org/abs/2406.09576), and Hájíček, *Causality in non-Hausdorff space-times* (1971). On Lorentzian metrics on cobordisms see Reinhart, *Cobordism and the Euler number* (1963), Geroch, *Topology in General Relativity* (1967), and Borde, [Topology Change in Classical General Relativity](https://arxiv.org/abs/gr-qc/9406053). The tables of L05, L06 and L23 are scoped examples rather than a classification of physical histories.

## L24

**branching spaces/manifolds (distinguish definitions)** · O04-005 · MSC2020 57N80 37C70

Nonsingular branched manifolds in the sense of Williams · [T08](FAMILIES_01_15.md#t08) · [T25](FAMILIES_16_30.md#t25)

| Principle | Model under review |
|---|---|
| Structure | A metrizable space K with closed sets Uᵢ whose interiors cover K, and maps πᵢ from Uᵢ onto closed n-disks Cᵢ of class Cᵏ, k ≥ 1. Each Uᵢ is a finite union of closed sheets, and πᵢ maps each sheet homeomorphically onto Cᵢ. Williams calls this case nonsingular. In his general definition the image of a sheet may be a smaller closed n-disk in Cᵢ, such as a half-disk. On overlaps πₘ = αₘᵢ ∘ πᵢ for a cocycle of Cᵏ diffeomorphisms αₘᵢ. There is no boundary when every point lies in the interior of some Uᵢ over the interior of Cᵢ, which is assumed here |
| Symmetry | Cᵏ diffeomorphisms. They act on the tangent bundle TK, the vector bundle of rank n glued from the pullbacks of the TCᵢ by the derivatives of the cocycle |
| Dimension | n, for every sheet and for TK. The branch set consists of the points where no sheet is a neighborhood. It is closed and nowhere dense, and the components of its complement are Cᵏ manifolds. Two disks glued along a closed set A branch along the frontier of A, so the codimension of the branch set can be any number from 1 to n |
| Classification | Cᵏ diffeomorphism. A compact connected K with n = 1 and finitely many branch points is a finite graph whose half-edges at each vertex are divided into two nonempty sides, or a circle, and this division determines K up to Cᵏ diffeomorphism. Without the nonsingular condition one side may be empty, as at a cusp of a curve |
| Realization | The underlying space forgets which sheets share a tangent direction. The inverse limit of an expanding immersion K → K can be an expanding attractor, locally a product of a Cantor set and ℝⁿ. [DY23](OBJECTS_21_SYSTEMS.md#dy23) states the conditions on the immersion and the classification |

**G** Disks in single sheets probe K, and πᵢ reads them in Euclidean coordinates. **T** Tensor bundles and differential forms are built from TK and are defined at branch points. **Cn** Continuous functions agree where sheets are glued. **Sch** Functions of class Cᵏ form a sheaf. Where two sheets meet, the two restrictions have the same derivatives up to order k.

**Evidence.** Williams, [Expanding attractors](https://www.numdam.org/item/PMIHES_1974__43__169_0/) (1974), for the axioms, the tangent bundle and the presentation of expanding attractors as inverse limits under his hypotheses. The table states his nonsingular case. The tangent bundle of his general definition is built in the same way, and there all arms at a branch point may leave on one side. Here a map between branched manifolds is of class Cᵏ if it is continuous, of class Cᵏ on every sheet, and has the same derivatives up to order k along all sheets through a common point. It is an immersion if the induced map of tangent bundles is injective on fibers. The solenoid of [DY04](OBJECTS_21_SYSTEMS.md#dy04) is the inverse limit for K a circle, where no branching occurs.

**Loss.** The underlying topological space does not determine the structure, and some branching spaces [L05](OBJECTS_04_MANIFOLDS.md#l05) have no nonsingular one, see the Check.

**Check.** Let K be the tripod with half-open arms. The chart map sends one arm to one side of the image of the vertex and the other two arms to the other side. So up to diffeomorphisms that keep each arm there are three structures, one for each choice of the single arm. All three pairs of arms cannot be sheets, because an interval has two sides. Every diffeomorphism of K fixes the vertex and keeps the single arm, so the permutation group of order six in [L05](OBJECTS_04_MANIFOLDS.md#l05) is reduced to order two. A bundle of tripods over the circle whose monodromy permutes the arms cyclically is a branching space in the sense of L05 without a nonsingular structure, since the single arm would have to be preserved. In the general definition it has a structure, in which the charts send all three half-planes to one side of the image of the branch circle.

## L25

**branching spacetimes and topology change** · O04-006 · MSC2020 06A06 83A05

Branching space-times in the sense of Belnap · [T02](FAMILIES_01_15.md#t02) · [T14](FAMILIES_01_15.md#t14)

| Principle | Model under review |
|---|---|
| Structure | A nonempty set W of point events with a strict partial order <, dense and without maximal elements. A history is a maximal directed subset. Every nonempty chain with a lower bound has an infimum, and every nonempty chain with an upper bound has a supremum in each history that contains it. Prior choice principle of 1992: if a nonempty chain with a lower bound lies in h₁ and outside h₂, some maximal element of h₁ ∩ h₂ lies below the whole chain. It is called a choice point |
| Symmetry | Order automorphisms, which permute the histories |
| Dimension | None is part of the definition. Further axioms can make every history locally Euclidean |
| Classification | Order isomorphism. Between Minkowski spaces of equal dimension at least three an order isomorphism is composed of a Poincaré transformation and a dilation, so the order fixes the metric up to a constant factor |
| Realization | Copies of Minkowski space glued along a common past, for instance along the complement of the set of events after one event c. The gluing along open sets in [L06](OBJECTS_04_MANIFOLDS.md#l06) gives manifolds and needs the axioms of 2021 |

**G** Chains and their suprema probe events. **T** No tensor category is chosen. **Cn** No algebra of observables is part of the data. **Sch** Histories are closed under passing to earlier events, so the sets of histories through e shrink as e grows and form a presheaf on the order.

**Evidence.** Belnap, *Branching space-time* (1992), and Wroński and Placek, [On Minkowskian Branching Structures](https://arxiv.org/abs/0706.1572) (2009). Belnap, Müller and Placek, [New Foundations for Branching Space-Times](https://link.springer.com/article/10.1007/s11225-020-09905-2) (2021), replace choice points by choice sets, whose elements are minimal in the difference of two histories. On order isomorphisms of Minkowski spaces see Zeeman, *Causality implies the Lorentz group* (1964).

**Loss.** The order forgets the scale of the metric and all fields on the events. A spacetime whose causal order is not directed is not a single history: in de Sitter space two antipodal events have no common later event.

**Check.** Glue two copies of Minkowski space along t ≤ 0. Each event with t = 0 is maximal in the overlap, and a chain in the first copy with t > 0 and a lower bound has one of these events below it. The principle of 1992 holds. The space is no manifold at t = 0, where three half-spaces meet. Glue instead along t < 0 as in [L06](OBJECTS_04_MANIFOLDS.md#l06). The overlap has no maximal element, so the principle of 1992 fails, while the two copies of each event at t = 0 form a choice set. This model is a non-Hausdorff manifold.

## L26

**PL manifolds** · O04-002 · MSC2020 57Q25 57R10 57R55

Comparison of topological, PL and smooth manifolds · [T07](FAMILIES_01_15.md#t07) · [T08](FAMILIES_01_15.md#t08) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | A topological manifold M of dimension n as in [L01](OBJECTS_04_MANIFOLDS.md#l01), without boundary, with the PL structures [L02](OBJECTS_04_MANIFOLDS.md#l02) and the smooth structures [L03](OBJECTS_04_MANIFOLDS.md#l03) on it. A smooth structure is a smoothing of a PL structure if some triangulation of the PL structure is smooth with injective differential on every closed simplex. Every smooth structure is a smoothing of a PL structure that is unique up to PL homeomorphism |
| Symmetry | Homeomorphisms of M act on both sets of structures. The orbits are the isomorphism classes, and the stabilizers are the PL homeomorphisms and the diffeomorphisms |
| Dimension | The answers depend on n, as listed below. From n = 4 on they also depend on the manifold |
| Classification | For n ≥ 5 a PL structure exists exactly when the class ks(M) in H⁴(M,ℤ/2) is zero, and then H³(M,ℤ/2) acts simply transitively on PL structures up to concordance. Smoothings of a PL manifold have obstructions in Hⁱ⁺¹(M,Γᵢ) and choices in Hⁱ(M,Γᵢ), with Γᵢ = 0 for i ≤ 6 and Γ₇ = ℤ/28 |
| Realization | The closed simply connected four-manifold with intersection form E₈ has no PL structure. ℝ⁴ has uncountably many smooth structures up to diffeomorphism. The 28 oriented smooth structures on S⁷ are smoothings of one PL sphere |

**G** Smooth simplices of a triangulation relate PL charts to smooth charts. **T** The tangent bundle of a smooth manifold has linear structure group. A topological manifold has a tangent microbundle. For n ≥ 5 its stable PL and linear reductions correspond to PL and smooth structures up to concordance. **Cn** The algebra C₀(M) is the same for all structures on M. **Sch** Smooth functions form a different sheaf on M for each smooth structure.

| Dimension | Existence | Uniqueness up to isomorphism |
|---|---|---|
| n ≤ 3 | Every topological manifold has PL and smooth structures | Holds for both |
| n = 4 | Every PL manifold has a smoothing. For closed M the condition ks(M) = 0 is necessary for a PL structure and not sufficient | Smoothings of a PL manifold are unique. PL structures are not, as ℝ⁴ shows |
| n = 5, 6 | A PL structure exists exactly when ks(M) = 0. Every PL manifold has a smoothing | Smoothings of a PL manifold are unique. PL structures can differ by H³(M,ℤ/2) |
| n = 7 | As for n = 5, 6 | PL structures as for n = 5, 6. Smoothings can differ by Γ₇, as on S⁷ |
| n ≥ 8 | A PL structure exists exactly when ks(M) = 0. Some PL manifolds have no smooth structure | Both kinds can fail to be unique |

**Evidence.** Radó (1925) and Moise (1952) for n ≤ 3, Whitehead, *On C¹-complexes* (1940), Cerf (1968) for Γ₄ = 0, Kervaire and Milnor, *Groups of homotopy spheres I* (1963), Hirsch and Mazur, *Smoothings of Piecewise Linear Manifolds* (1974), Freedman (1982), Donaldson (1983) and Taubes (1987) for n = 4, and Kirby and Siebenmann, *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations* (1977). Rudyak, [Piecewise linear structures on topological manifolds](https://arxiv.org/abs/math/0105047), surveys the statements on ks. Every connected noncompact four-manifold has a smooth structure (Quinn, 1982).

**Loss.** The passage from smooth to PL manifolds is defined on isomorphism classes and is no functor on maps. The smooth homeomorphism x ↦ x³ of ℝ is not PL, and a PL homeomorphism with a corner is not smooth. A simplicial complex homeomorphic to a manifold need not be a PL manifold: the double suspension of a homology three-sphere with nontrivial fundamental group is S⁵, and the link of each edge of the suspension circle is the homology sphere itself.

**Check.** The form E₈ is even, positive definite and unimodular of rank 8. For a closed simply connected four-manifold with an even form, ks is one eighth of the signature modulo 2. So the manifold with form E₈ ⊕ E₈ has ks = 0. It has no smooth structure, because Donaldson's theorem makes a definite form of a smooth closed four-manifold diagonal, and an even form is not. In dimension 8 plumb eight copies of the tangent disk bundle of S⁴ along the graph E₈ and attach the cone over the boundary, a homotopy sphere. This PL manifold has signature 8 and p₁ = 0. A smooth structure would give 8 = (7p₂ − p₁²)/45, so p₂ = 360/7, which is not an integer.
