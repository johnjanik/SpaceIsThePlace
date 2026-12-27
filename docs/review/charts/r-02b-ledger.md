# R02b · Ledger

One line per family of [R02b](r-02b.md): its codes, the working scope, the main relation it proposes and its status.

### T01 to T15 · Sets, spaces and metrics

| Row | Review | MSC2020 | Scope | Main link | Status |
|---|---|---|---|---|---|
| T01 | [T01](../../FAMILIES_01_15.md#t01) | 18B05 03E20 | Small sets and all functions in a fixed universe, the empty set included | ET03.functor → T04 | resolved |
| T02 | [T02](../../FAMILIES_01_15.md#t02) | 06A06 06B05 | Posets with monotone maps, lattices with maps preserving binary joins and meets | ET03.functor → T04 | resolved |
| T03 | [T03](../../FAMILIES_01_15.md#t03) | 05C60 51A05 | Finite simple graphs with maps sending edges to edges, incidence geometries only named | ET03.functor → T07 | resolved |
| T04 | [T04](../../FAMILIES_01_15.md#t04) | 54A05 54D10 | All topological spaces with continuous maps | ET03.functor → T05 | resolved |
| T05 | [T05](../../FAMILIES_01_15.md#t05) | 18F70 06D22 | Locales, the opposite of the category of frames | ET03.functor → T33 | resolved |
| T06 | [T06](../../FAMILIES_01_15.md#t06) | 55P15 18N60 | CW complexes localized at homotopy equivalences | ET03.functor → D09 | resolved |
| T07 | [T07](../../FAMILIES_01_15.md#t07) | 57Q05 57Q25 | Finite simplicial polyhedra with piecewise linear maps | ET03.forget-structure → T04 | resolved |
| T08 | [T08](../../FAMILIES_01_15.md#t08) | 58A05 58C25 | Smooth real manifolds, Hausdorff and second countable, with smooth maps | ET01.full-subcategory-of → T09 | resolved |
| T09 | [T09](../../FAMILIES_01_15.md#t09) | 58A40 18F20 | Diffeological spaces with maps carrying plots to plots | ET03.functor → T04 | resolved |
| T10 | [T10](../../FAMILIES_01_15.md#t10) | 54E35 51F30 | Metric spaces with nonexpanding maps | ET03.functor → T04 | resolved |
| T11 | [T11](../../FAMILIES_01_15.md#t11) | 28A12 28A25 | Measure spaces of finite total mass with maps pushing one measure to the other | ET01.full-subcategory-of → I01 | resolved |
| T12 | [T12](../../FAMILIES_01_15.md#t12) | 60A10 60A05 | Probability laws on finite nonempty sets with maps pushing one law to the other | ET01.full-subcategory-of → T11 | resolved |
| T13 | [T13](../../FAMILIES_01_15.md#t13) | 53C20 53B20 | Connected Riemannian manifolds with isometries | ET03.functor → T10 | resolved |
| T14 | [T14](../../FAMILIES_01_15.md#t14) | 53C50 53B30 | Manifolds with a nondegenerate metric of both signs, with isometries | ET03.forget-structure → T08 | resolved |
| T15 | [T15](../../FAMILIES_01_15.md#t15) | 51A05 51A15 | Real affine and real projective n-space with invertible affine and projective maps | ET01.instance-of → T23 | resolved |

### T16 to T30 · Differential, algebraic and arithmetic families

| Row | Review | MSC2020 | Scope | Main link | Status |
|---|---|---|---|---|---|
| T16 | [T16](../../FAMILIES_16_30.md#t16) | 53C18 | Positive-definite conformal classes in dimension n ≥ 2 with conformal diffeomorphisms | ET07.choose-model → T13 | resolved |
| T17 | [T17](../../FAMILIES_16_30.md#t17) | 32Q99 32C15 | Complex manifolds with holomorphic maps | ET03.forget-structure → T08 | resolved |
| T18 | [T18](../../FAMILIES_16_30.md#t18) | 53D05 | Symplectic manifolds with symplectomorphisms | ET01.subclass-of → T20 | resolved |
| T19 | [T19](../../FAMILIES_16_30.md#t19) | 53D10 | Cooriented contact manifolds with coorientation-preserving contactomorphisms | ET03.functor → T18 | resolved |
| T20 | [T20](../../FAMILIES_16_30.md#t20) | 53D17 | Smooth Poisson manifolds with maps whose pullback preserves brackets | ET07.choose-model → T18 | resolved |
| T21 | [T21](../../FAMILIES_16_30.md#t21) | 53D18 53C15 | Untwisted generalized complex manifolds up to diffeomorphisms and closed two-form shifts | ET03.forget-structure → N23 | resolved |
| T22 | [T22](../../FAMILIES_16_30.md#t22) | 53C29 53C10 | Riemannian manifolds with chosen parallel tensors and isometries preserving them | ET03.forget-structure → T13 | resolved |
| T23 | [T23](../../FAMILIES_16_30.md#t23) | 22F30 22E15 | Homogeneous spaces G/H of a fixed Lie group G, H closed, with smooth equivariant maps | ET03.forget-structure → T08 | resolved |
| T24 | [T24](../../FAMILIES_16_30.md#t24) | 52A20 53C65 | Nonempty compact convex sets in ℝⁿ with Euclidean congruences | ET06.measurement → J10 | resolved |
| T25 | [T25](../../FAMILIES_16_30.md#t25) | 58A35 32S60 | Whitney stratified subsets of smooth manifolds with stratum-preserving ambient diffeomorphisms | ET03.functor → T02 | resolved |
| T26 | [T26](../../FAMILIES_16_30.md#t26) | 14A15 | Schemes over a fixed base S with S-morphisms | ET03.functor → T28 | resolved |
| T27 | [T27](../../FAMILIES_16_30.md#t27) | 14G40 14G25 | Schemes of finite type over Spec ℤ, flatness required only of integral models | ET09.base-change → T26 | resolved |
| T28 | [T28](../../FAMILIES_16_30.md#t28) | 32C15 32A10 | Hausdorff complex analytic spaces, nilpotents allowed, with analytic morphisms | ET03.forget-structure → T04 | resolved |
| T29 | [T29](../../FAMILIES_16_30.md#t29) | 14G22 12J25 | Affinoid spaces over a complete nontrivially valued non-Archimedean field K | ET03.functor → Z14 | resolved |
| T30 | [T30](../../FAMILIES_16_30.md#t30) | 14T10 15A80 | Min-plus tropical hypersurfaces in ℝⁿ with weights, up to integral affine changes | ET04.sameness-witness → DG01 | resolved |

### T31 to T45 · Combinatorial, categorical and operator families

| Row | Review | MSC2020 | Scope | Main link | Status |
|---|---|---|---|---|---|
| T31 | [T31](../../FAMILIES_31_45.md#t31) | 14A21 14D06 | Fine saturated log schemes with log morphisms | ET03.forget-structure → T26 | resolved |
| T32 | [T32](../../FAMILIES_31_45.md#t32) | 14D23 22A22 | Algebraic stacks for the fppf topology with 1-morphisms and 2-isomorphisms | ET03.functor → T01 | resolved |
| T33 | [T33](../../FAMILIES_31_45.md#t33) | 18F10 18B25 | Grothendieck topoi with geometric morphisms | ET12.adjunction → T05 | resolved |
| T34 | [T34](../../FAMILIES_31_45.md#t34) | 14A30 18N60 | Derived affine schemes over a field k, dual to simplicial commutative k-algebras | ET03.functor → T26 | resolved |
| T35 | [T35](../../FAMILIES_31_45.md#t35) | 18F20 46M15 | Condensed sets below a fixed size bound | ET12.adjunction → T04 | resolved |
| T36 | [T36](../../FAMILIES_31_45.md#t36) | 58B34 46L05 | Unital complex C*-algebras with unital *-homomorphisms, read in the opposite direction | ET03.functor → T04 | resolved |
| T37 | [T37](../../FAMILIES_31_45.md#t37) | 46L67 20G42 | Compact quantum groups as nonzero unital C*-algebras with coproduct | ET03.forget-structure → T36 | resolved |
| T38 | [T38](../../FAMILIES_31_45.md#t38) | 58J50 58J53 | Closed Riemannian manifolds with the scalar Laplacian and isometries | ET06.invariant-of → T13 | resolved |
| T39 | [T39](../../FAMILIES_31_45.md#t39) | 06C20 46L10 | Projection lattices of type II₁ factors with maps induced by normal *-isomorphisms | ET01.subclass-of → K21 | resolved |
| T40 | [T40](../../FAMILIES_31_45.md#t40) | 53B12 62B11 | Strictly positive probability laws on n ≥ 2 labelled outcomes with relabellings | ET08.embedding → T13 | resolved |
| T41 | [T41](../../FAMILIES_31_45.md#t41) | 37B02 37C27 | Continuous flows of the real line on topological spaces with equivariant maps | ET03.forget-structure → T04 | resolved |
| T42 | [T42](../../FAMILIES_31_45.md#t42) | 58B10 46T05 | Smooth Banach manifolds with smooth maps | ET02.bind-parameters → T08 | resolved |
| T43 | [T43](../../FAMILIES_31_45.md#t43) | 18F40 51K10 | Synthetic differential geometry in a topos with a line R satisfying Kock–Lawvere for D | ET03.forget-structure → ST20 | resolved |
| T44 | [T44](../../FAMILIES_31_45.md#t44) | 14C15 18M25 | Rational Artin motives over ℚ as finite-image Galois representations | ET04.sameness-witness → MA01 | resolved |
| T45 | [T45](../../FAMILIES_31_45.md#t45) | 18A25 18M25 | Small categories, functors and natural transformations, seen through set-valued presheaves | ET03.functor → T33 | resolved |

## Proposed links

One main relation per review, in the vocabulary of the registry. None of them is live.

| From | Type | To | Map or construction | What the way back needs |
|---|---|---|---|---|
| T01 | ET03.functor | T04 | discrete topology, fully faithful and left adjoint to the underlying set | nothing is lost on discrete spaces, a general space loses its topology |
| T02 | ET03.functor | T04 | upper sets as open sets, a fully faithful functor from posets to spaces | the order returns as x ∈ closure of {y}, a space that is not T₀ gives only a preorder |
| T03 | ET03.functor | T07 | geometric realization as a polyhedron of dimension at most one, faithful and not full | vertices of valence two are forgotten, triangle and square both give a circle |
| T04 | ET03.functor | T05 | open sets with inverse image, covariant into locales and left adjoint to points | the points of the frame give the sobrification, so exactly the sober spaces come back |
| T05 | ET03.functor | T33 | sheaves on the locale, a localic topos | the frame returns as the lattice of subterminal sheaves, most topoi are not localic |
| T06 | ET03.functor | D09 | singular complex, an equivalence onto ∞-groupoids after localization | geometric realization is inverse up to weak equivalence |
| T07 | ET03.forget-structure | T04 | underlying compact space of the polyhedron | a PL structure must be chosen, and it need not be unique up to PL homeomorphism |
| T08 | ET01.full-subcategory-of | T09 | all smooth maps from Euclidean opens as plots | a diffeological space comes back if it is locally diffeomorphic to ℝⁿ, Hausdorff and second countable |
| T09 | ET03.functor | T04 | final topology for all plots, called the D-topology | plots are lost, ℝ/(ℤ+θℤ) with θ irrational becomes an indiscrete space |
| T10 | ET03.functor | T04 | topology of open balls | distances are lost, d and 2d give the same topology, and a topology need not come from a metric |
| T11 | ET01.full-subcategory-of | I01 | the spaces of finite total mass, with the same maps | spaces of infinite mass are left out, for example ℝⁿ with Lebesgue measure |
| T12 | ET01.full-subcategory-of | T11 | finitely many points, all subsets measurable, total mass one | infinite spaces and other total masses are left out |
| T13 | ET03.functor | T10 | distance as infimum of the lengths of joining curves | bijections preserving the distance are smooth and preserve g, so the metric tensor comes back |
| T14 | ET03.forget-structure | T08 | underlying smooth manifold | the tangent bundle must split into ranks p and q, S² has no metric of signature (1,1) |
| T15 | ET01.instance-of | T23 | Aff(n)/GL(n,ℝ), and PGL(n+1,ℝ) modulo the stabilizer of a point | one line has to be chosen, its images under the group are all lines |
| T16 | ET07.choose-model | T13 | choice of a metric g in the class | the map g ↦ [g] forgets a smooth positive factor |
| T17 | ET03.forget-structure | T08 | underlying smooth manifold of real dimension 2n | a complex structure may be missing or not unique, the square and the hexagonal torus are diffeomorphic |
| T18 | ET01.subclass-of | T20 | inverse bivector, a Poisson structure because ω is closed | a bracket comes from a form iff its bivector is nondegenerate everywhere |
| T19 | ET03.functor | T18 | symplectization ℝ×M with d(eᵗα) for a chosen contact form α | contraction with ∂ₜ at t = 0 returns α |
| T20 | ET07.choose-model | T18 | choose a point and take its symplectic leaf | all leaves together with their forms give back the bracket |
| T21 | ET03.forget-structure | N23 | forgets the square root of −1 and keeps TM ⊕ T*M with pairing and bracket | an orthogonal square root of −1 with involutive eigenbundle must be chosen, and it need not exist |
| T22 | ET03.forget-structure | T13 | forgets the parallel tensors and keeps the metric | the holonomy group returns the tensors, those it fixes at one point extend by parallel transport |
| T23 | ET03.forget-structure | T08 | underlying smooth manifold of G/H, of dimension dim G − dim H | the action is lost, the three-sphere is a quotient of SU(2) and of SO(4) |
| T24 | ET06.measurement | J10 | an invariant valuation attaches a number to the body, for example volume, surface area or mean width | one value does not return the body, the disc and the Reuleaux triangle of width 1 both have perimeter π |
| T25 | ET03.functor | T02 | strata ordered by frontier, X ≤ Y if X lies in the closure of Y | the links are lost, a marked point in ℝ³ and the cone over a torus give the same order |
| T26 | ET03.functor | T28 | analytification X ↦ Xᵃⁿ for separated X of finite type over S = Spec ℂ | an open disc is no Xᵃⁿ, and nonisomorphic schemes can have isomorphic analytic spaces |
| T27 | ET09.base-change | T26 | X ↦ X_ℚ along Spec ℚ → Spec ℤ, a scheme of finite type over S = Spec ℚ | all closed fibers are lost, ℤ[i] and ℤ[3i] have the same generic fiber |
| T28 | ET03.forget-structure | T04 | underlying Hausdorff space of a complex analytic space | nilpotents and the analytic functions are lost, z² = 0 in ℂ has the space of a point |
| T29 | ET03.functor | Z14 | the same algebra A gives the Berkovich spectrum ℳ(A) of bounded multiplicative seminorms | the maximal ideals return as the seminorms with completed residue field finite over K |
| T30 | ET04.sameness-witness | DG01 | Kapranov: for one equation f the corner locus of its tropical polynomial is the tropicalization of its zero set | with several equations the corner loci can meet in a larger set than the tropicalization |
| T31 | ET03.forget-structure | T26 | (X,M) ↦ X, the underlying scheme | the boundary is lost, the affine line with and without a marked origin has one underlying scheme |
| T32 | ET03.functor | T01 | X ↦ set of isomorphism classes of its points over one algebraically closed field | inertia is lost, a point and BG for a finite group G both give one element |
| T33 | ET12.adjunction | T05 | a topos goes to the locale of its subterminal objects, left adjoint to the sheaf topos of a locale | only the localic part returns, sets with an action of a group of order two give the locale of a point |
| T34 | ET03.functor | T26 | classical truncation, the derived spectrum of A goes to Spec π₀(A) | the higher homotopy is lost, the self-intersection of 0 in the affine line has truncation Spec k |
| T35 | ET12.adjunction | T04 | X ↦ X(∗) with the quotient topology from all probes, left adjoint to Y ↦ (S ↦ continuous maps S → Y) | the sheaf is lost, ℝ modulo the discrete group ℚ goes to an indiscrete space |
| T36 | ET03.functor | T04 | commutative A ↦ compact Hausdorff space of its characters, an equivalence on the commutative part | C(X) returns a commutative A, a matrix algebra M₂(ℂ) has no character at all |
| T37 | ET03.forget-structure | T36 | forget the coproduct and keep the unital C*-algebra | the group law is lost, the dihedral and the quaternion group of order 8 have isomorphic algebras |
| T38 | ET06.invariant-of | T13 | Laplace spectrum with multiplicities, an isometry invariant of closed Riemannian manifolds | incomplete, the two 16-dimensional tori of OS08 share it and are not isometric |
| T39 | ET01.subclass-of | K21 | the projection lattice of a II₁ factor is a continuous geometry with the trace as its rank | the class is wider, the subspaces of 𝔽_q³ form a continuous geometry that comes from no such factor |
| T40 | ET08.embedding | T13 | p ↦ (2√p₁,…,2√pₙ) embeds the open simplex isometrically in the sphere of radius two | only the open positive orthant of the sphere is reached |
| T41 | ET03.forget-structure | T04 | phase space with the time action forgotten | the motion is lost, a circle carries the rotations of every speed and the constant flow |
| T42 | ET02.bind-parameters | T08 | the model space ℝⁿ gives the manifolds of T08, once Hausdorff and second countable are added | a general model space has no finite coordinates and no local compactness |
| T43 | ET03.forget-structure | ST20 | forget the line R and keep the topos in which it lives | the line is extra data, in the topos of sets only the zero ring satisfies the axiom |
| T44 | ET04.sameness-witness | MA01 | the same category, MA01 starts from finite étale schemes and T44 from the representations | nothing is lost on Artin motives, a motive of nonzero weight lies outside both models |
| T45 | ET03.functor | T33 | 𝒞 ↦ the topos of set-valued presheaves on 𝒞 | 𝒞 returns only up to splitting idempotents, as the projective indecomposable presheaves |

## Implications read in both directions

| Review | If | Then | On | Converse | Witness |
|---|---|---|---|---|---|
| T01 | two discrete spaces are homeomorphic | their underlying sets have the same cardinality | small sets with the discrete topology | holds | Every bijection between discrete spaces is continuous in both directions. |
| T01 | the finite set X is nonempty | the algebra ℂ^X of all complex functions on X is nonzero | finite sets | holds | The constant function 1 differs from 0 as soon as there is a point. On ∅ there is only one function, so 1 = 0. |
| T02 | f preserves binary joins | f is monotone | maps between lattices | fails | x ≤ y gives f(y) = f(x∨y) = f(x)∨f(y). For the converse send the square 0, a, b, 1 to the chain 0<1<2 by 0 ↦ 0, a ↦ 1, b ↦ 1, 1 ↦ 2. This is monotone, and f(a∨b) = 2 differs from f(a)∨f(b) = 1. |
| T02 | f is monotone | f is continuous for the topologies of upper sets | maps between posets | holds | The preimage of an upper set is an upper set. Conversely x ≤ y says that x lies in the closure of {y}, and continuous maps keep this relation. |
| T03 | two graphs are isomorphic | their geometric realizations are homeomorphic | finite simple graphs | fails | An isomorphism extends linearly over the edges. The triangle and the square both realize as a circle and have 3 and 4 vertices. |
| T03 | a permutation of the vertices sends edges to edges | it is an automorphism, so it also sends nonedges to nonedges | finite simple graphs | holds | It is injective on the finite set of edges and therefore bijective on it. An automorphism preserves edges by definition. |
| T04 | X and Y are homeomorphic | their frames of open sets are isomorphic | topological spaces | fails | Inverse image along a homeomorphism is an isomorphism of frames. A point and an indiscrete space with two points both have the frame {0,1}. |
| T04 | X and Y are homeomorphic | C(X) and C(Y) are isomorphic algebras of complex functions with conjugation | compact Hausdorff spaces | holds | Pull functions back. Conversely the points of X are the characters of C(X), with the weakest topology for which all evaluations are continuous (Gelfand). |
| T05 | the frame L has a point | 0 differs from 1 in L | frames | fails | A point sends 0 to 0 and 1 to 1. The regular open subsets of ℝ form a nonzero complete Boolean algebra without atoms, and points of a complete Boolean algebra are its atoms. |
| T06 | X and Y are homeomorphic | X and Y are homotopy equivalent | CW complexes | fails | A homeomorphism is a homotopy equivalence. The interval [0,1] contracts to a point and has more than one point. |
| T06 | X has CW dimension at most one | X is 1-truncated | connected CW complexes | fails | The universal covering of a graph is a tree, so πₙ = 0 for n ≥ 2. The torus is 1-truncated because its universal covering is the plane, and H₂ = ℤ excludes a graph. |
| T07 | two finite simplicial complexes have isomorphic subdivisions | their polyhedra are homeomorphic | finite simplicial complexes | fails | The simplicial isomorphism is a homeomorphism of the polyhedra. Milnor (1961) gave homeomorphic finite complexes without isomorphic subdivisions. |
| T08 | M and N are diffeomorphic | M and N are homeomorphic | smooth manifolds | fails | A diffeomorphism is a homeomorphism. Milnor (1956) found smooth manifolds that are homeomorphic and not diffeomorphic to S⁷. |
| T09 | f: X → Y carries plots to plots | smooth real functions on Y pull back to smooth functions on X | maps between diffeological spaces | fails | Composites of smooth maps are smooth. For irrational θ let Y = ℝ/(ℤ+θℤ), where all smooth functions are constant, and let f: ℝ → Y be 0 for t ≤ 0 and a class [c] ≠ 0 for t > 0. Every smooth function on Y pulls back to a constant. A smooth local lift of f near 0 would take values in the countable set {0,c}+ℤ+θℤ and be constant. |
| T09 | f carries plots to plots | f is continuous for the final topologies of all plots | maps between diffeological spaces | fails | If U is open in Y and p is a plot of X, then fp is a plot of Y and p⁻¹(f⁻¹(U)) is open. The map t ↦ \|t\| on ℝ is continuous and not smooth. |
| T10 | f is nonexpanding | f is continuous for the topologies of open balls | maps between metric spaces | fails | The ball of radius r around x goes into the ball of radius r around f(x). The map x ↦ 2x on ℝ is continuous and expands distances. |
| T10 | f is a surjective isometry | f is a homeomorphism | maps between metric spaces | fails | f and its inverse are nonexpanding. The map x ↦ 2x on ℝ is a homeomorphism and doubles distances. |
| T11 | two measure spaces are strictly isomorphic | they are isomorphic modulo null sets | measure spaces of finite mass | fails | A strict isomorphism is one modulo null sets. For the converse compare one point of mass 1 with two points of masses 1 and 0. They agree after removing a null set and have different numbers of points. |
| T11 | f pushes μ to ν | g ↦ g∘f is an isometry from L²(ν) into L²(μ) | measurable maps between measure spaces of finite mass | holds | Integrate \|g\|² against the image measure. Conversely apply the norm to the indicator of B: ν(B) = μ(f⁻¹(B)). |
| T12 | two finite probability spaces are isomorphic | their positive weights agree as multisets | finite nonempty probability spaces | fails | An isomorphism carries weights to equal weights. The laws (1) and (1,0) have the same positive weights and different numbers of outcomes. |
| T12 | all outcomes have the same weight | the automorphism group acts transitively on the outcomes | finite nonempty probability spaces | holds | Then every permutation preserves the law. Conversely automorphisms preserve weights, so a transitive group forces equal weights. |
| T13 | M is connected | the infimum of lengths of joining curves is finite for every pair of points | nonempty Riemannian manifolds | holds | Connected manifolds are joined by piecewise smooth curves of finite length. Points in different components are joined by no curve, and the infimum over the empty set is ∞. |
| T13 | f is a diffeomorphism preserving the metric tensor | f is a bijection preserving the length distance | maps between connected Riemannian manifolds | holds | Lengths of curves are preserved. The converse is the theorem of Myers and Steenrod, Ann. of Math. 40 (1939). |
| T14 | g′ = f g for a smooth function f > 0 | g and g′ have the same null cones | indefinite nondegenerate metrics on one manifold | fails | g′(v,v) = f g(v,v). The metrics g and −g have the same null cones and no positive factor relates them. |
| T15 | a projective automorphism preserves the removed hyperplane | it carries parallel lines of the affine chart to parallel lines | real projective n-space, n ≥ 2 | holds | Two lines of the chart are parallel iff they meet in the hyperplane. If a point of the hyperplane moves out of it, two lines through that point are parallel before and meet in the chart afterwards. |
| T16 | f is an isometry of g onto g′ | f is conformal from [g] to [g′] | diffeomorphisms of Riemannian manifolds of dimension n ≥ 2 | fails | Take the factor 1. The map x ↦ 2x on ℝⁿ is conformal and doubles lengths. |
| T17 | X and Y are biholomorphic | their underlying smooth manifolds are diffeomorphic | complex manifolds | fails | ℂ/ℤ[i] and ℂ/ℤ[ζ₃] are diffeomorphic to the torus. A biholomorphism lifts to z ↦ az+b with aℤ[i] = ℤ[ζ₃], and the lattices have 4 and 6 shortest vectors. |
| T17 | M is compact | every global holomorphic function on M is constant | connected complex manifolds | fails | The absolute value attains its maximum, so the function is constant by the maximum principle. On ℂP² without a point all holomorphic functions extend over the point by Hartogs, so they are constant although the manifold is not compact. |
| T18 | the two-form ω is closed | the bracket of its inverse bivector satisfies the Jacobi identity | nondegenerate two-forms on a manifold | holds | The Jacobiator of the functions f, g, h is ± dω evaluated on their Hamiltonian fields, and these fields span every tangent space. |
| T18 | M carries a symplectic form | every component of M has even dimension | smooth manifolds | fails | A nondegenerate skew form has even rank. On S⁴ a closed two-form is exact, so ω² is exact and vanishes somewhere by Stokes. |
| T18 | two symplectic manifolds are symplectomorphic | they are diffeomorphic | symplectic manifolds | fails | Spheres with total area 1 and 2 are diffeomorphic. A symplectomorphism would preserve the area. |
| T19 | α is a contact form on M | d(eᵗα) is a symplectic form on ℝ×M | one-forms on manifolds of dimension 2n+1 | holds | The form is closed, and its power n+1 is (n+1)e^{(n+1)t} dt∧α∧(dα)ⁿ, because (dα)^{n+1} = 0 on M for reasons of dimension. |
| T19 | β = fα for a smooth function f > 0 | α and β define the same cooriented hyperplane field | contact forms on one manifold | holds | Kernel and positive side agree. Conversely f = β(v)/α(v) for any local field v outside the kernel is smooth and positive. |
| T20 | the bracket vanishes | every symplectic leaf is a point | Poisson manifolds | holds | The dimension of the leaf through a point is the rank of the bivector there. |
| T20 | the bivector is nondegenerate at every point | the symplectic leaves are the connected components | Poisson manifolds | holds | Full rank makes every leaf open. Conversely an open leaf has the dimension of the manifold, which is the rank. |
| T21 | M carries a generalized complex structure | every component of M has even dimension | smooth manifolds | fails | The structure preserves some maximal positive subbundle of TM ⊕ T*M, which is isomorphic to TM and thus carries an almost complex structure. S⁴ has even dimension and no almost complex structure. |
| T21 | M carries a complex structure or a symplectic form | M carries a generalized complex structure | smooth manifolds | fails | Use the two examples of the section. The connected sum of 3 copies of ℂP² and 19 copies with reversed orientation carries a generalized complex structure and neither of the two (Cavalcanti and Gualtieri, J. Differential Geom. 76 (2007), 35–43). |
| T22 | M carries a Riemannian metric with holonomy in G₂ | M is orientable and spin | closed seven-manifolds | fails | The reduction lifts to Spin(7). S⁷ is spin, and a parallel three-form would be harmonic and nonzero, while H³(S⁷;ℝ) = 0. |
| T22 | a tensor at the point p is fixed by the holonomy group at p | it extends to a parallel tensor field | connected Riemannian manifolds | holds | Transport it along curves, the result does not depend on the curve. Conversely a parallel field is fixed by transport around loops. |
| T23 | H and K are conjugate in G | G/H and G/K are isomorphic by a smooth G-equivariant map | closed subgroups of a fixed Lie group G | holds | For K = a⁻¹Ha the map gH ↦ gaK is well defined with inverse gK ↦ ga⁻¹H. Conversely an isomorphism sends H to a coset aK with the same stabilizer, so H = aKa⁻¹. |
| T23 | H and K are conjugate in G | H and K are isomorphic Lie groups | closed subgroups of a fixed Lie group G | fails | In S₄ the groups {1,(12)(34),(13)(24),(14)(23)} and {1,(12),(34),(12)(34)} are both products of two groups of order two. The first is normal and the second is not, so they are not conjugate. |
| T23 | a lies in the normalizer of H | gH ↦ gaH is a well-defined G-map from G/H to itself | a closed subgroup H and an element a of a Lie group G | fails | In the affine group of ℝ let H be the translations by integers and a⁻¹ the map x ↦ 2x. Then a⁻¹Ha is the group of translations by even integers. It lies in H, so the map is defined. It is two to one, and a does not normalize H. |
| T24 | K and L have the same support function | K = L | nonempty compact convex subsets of ℝⁿ | holds | A point outside K is separated from K by a hyperplane, so K is the intersection of the half-spaces ⟨x,u⟩ ≤ h(u). Conversely h is defined by K. |
| T24 | K and L are congruent | an orthogonal map carries the projection volumes of K to those of L | convex bodies in ℝⁿ, volumes of the projections onto hyperplanes | fails | In the plane the triangle T with vertices (0,0), (1,0), (0,1) and the hexagon of all (a−b)/2 with a, b in T have the same width in every direction. Their areas are 1/2 and 3/4. |
| T25 | an ambient diffeomorphism carries the strata of X onto the strata of Y | the frontier orders of X and Y are isomorphic | Whitney stratified subsets of smooth manifolds | fails | ℝ³ with the origin as a stratum and the cone x²+y² = z²+w² in ℝ⁴ both consist of one point in the closure of one connected three-dimensional stratum. The links are a sphere and a torus, so the spaces are not even homeomorphic. |
| T26 | X and Y are isomorphic over S | their underlying spaces are homeomorphic | schemes over a fixed base S | fails | Spec k and Spec k[x]/(x²) over a field k both have one point. Over the dual numbers of k the first has one point and the second one for every element of k. |
| T26 | X and Y are isomorphic over S | their functors of points on S-schemes are isomorphic | schemes over a fixed base S | holds | By Yoneda every natural map between the two functors comes from one morphism X → Y, and a natural isomorphism comes from an isomorphism. |
| T27 | X and Y are isomorphic over ℤ | their fibers over ℚ are isomorphic | schemes of finite type over Spec ℤ | fails | Spec ℤ[i] and Spec ℤ[3i] have the generic fiber Spec ℚ(i). Over 3 the fibers are Spec 𝔽₉ and Spec 𝔽₃[t]/(t²). |
| T27 | X is flat over ℤ | the fiber of X over ℚ is nonempty | nonempty schemes of finite type over Spec ℤ | fails | A nonzero flat ring is torsion-free and embeds into its tensor product with ℚ. Conversely Spec(ℤ × 𝔽_p) has the generic fiber Spec ℚ, and multiplication by p kills the second factor, so it is not flat. |
| T28 | X and Y are isomorphic analytic spaces | their underlying spaces are homeomorphic | complex analytic spaces | fails | A point and the subspace z² = 0 of ℂ both have one point. The local rings are ℂ and ℂ{z}/(z²). |
| T28 | X and Y are isomorphic over ℂ | their analytifications are isomorphic | separated schemes of finite type over ℂ | fails | Serre’s example is the nontrivial extension of an elliptic curve by the additive group. Its analytification is ℂ^× × ℂ^×. It has only constant regular functions, while the algebraic torus of rank two has the monomials. |
| T29 | A and B are isomorphic K-algebras | the affinoid spaces of A and B are isomorphic | strictly affinoid algebras over a complete nontrivially valued non-Archimedean field K | holds | Every K-algebra map between strictly affinoid algebras is bounded, so an algebraic isomorphism induces an analytic one. Conversely A is the algebra of functions on its affinoid space by Tate acyclicity. |
| T30 | F and G differ by an integral affine function | their tropical hypersurfaces agree with all weights | minima F, G of finitely many functions ⟨m,x⟩+c on ℝⁿ with m integral and c real | holds | Across a facet with primitive normal u and weight w the gradient of such a minimum jumps by wu, with the sign fixed by concavity. Equal weighted hypersurfaces give equal jumps, so the gradient of F−G is the same in all regions. |
| T30 | two tropical hypersurfaces agree with all weights | they agree as subsets of ℝⁿ | min-plus tropical hypersurfaces in ℝⁿ | fails | min(0,x,y) and min(0,2x,2y) have the same three rays, with weights 1 and 2. |
| T31 | the structure map from M to 𝒪 is injective | an automorphism of the log scheme is determined by its automorphism of the scheme | fine saturated log schemes | fails | For injective α the relation α(f♭(m)) = f♯(α(m)) fixes f♭. Conversely the standard log point over 𝔽₂ has a structure map with many values 0, and its automorphisms over the identity correspond to the units of 𝔽₂, so there is only one. |
| T32 | the stacks X and Y over k are equivalent | their sets of isomorphism classes of K-points are in bijection | algebraic stacks over a field k, K an algebraically closed extension of k | fails | For a finite group G with at least two elements, Spec k and BG both have one class of K-points. The point of BG has the automorphism group G. |
| T33 | the spaces X and Y are homeomorphic | their topoi of sheaves of sets are equivalent | topological spaces | fails | A point and a pair of points with the indiscrete topology both give the topos of sets. For sober spaces the converse holds, because the subterminal sheaves return the frame of opens. |
| T34 | A and B are equivalent | π₀(A) and π₀(B) are isomorphic | simplicial commutative algebras over a field k | fails | k and the derived tensor product of k with itself over k[x] both have π₀ = k. The first has π₁ = 0 and the second π₁ = k. |
| T35 | X and Y are isomorphic condensed sets | X(∗) and Y(∗) have the same cardinality | condensed sets below one size bound | fails | The p-adic integers with their usual and with the discrete topology have the same points. The first is quasicompact, since it is represented by a profinite set. A continuous map from a profinite set to the second has finite image. |
| T36 | A and B are ∗-isomorphic | A and B are strongly Morita equivalent | unital complex C*-algebras | fails | The bimodule ℂ² of column vectors makes M₂(ℂ) and ℂ equivalent. Their dimensions are 4 and 1. |
| T36 | A is commutative | the characters of A separate its elements | unital complex C*-algebras | holds | The Gelfand transform is injective on commutative A. Conversely every character kills ab−ba, so separation gives ab = ba. |
| T37 | two compact quantum groups are isomorphic | their C*-algebras are isomorphic | compact quantum groups with coproduct-preserving ∗-isomorphisms | fails | The group algebras of the dihedral and the quaternion group of order 8 are both ℂ⁴ ⊕ M₂(ℂ). With Δ(g) = g⊗g the group-like elements return the groups, which have five and one elements of order two. |
| T37 | the quantum group is C(G) for a compact group G | its C*-algebra is commutative | compact quantum groups with A ≠ 0 | holds | Gelfand duality writes a commutative A as C(S), and the coproduct makes S a compact semigroup. The density conditions give cancellation on both sides, and a nonempty compact semigroup with cancellation is a group. |
| T38 | two manifolds are isometric | their Laplace spectra agree with multiplicities | closed Riemannian manifolds | fails | An isometry intertwines the Laplacians. Conversely the 16-dimensional flat tori of the lattices E₈ ⊕ E₈ and D₁₆⁺ of OS08 have equal spectra and are not isometric. |
| T38 | two manifolds have the same Laplace spectrum with multiplicities | they have the same dimension and volume | nonempty closed Riemannian manifolds of pure dimension | fails | The heat trace begins with vol·(4πt)^(−n/2), which gives n and vol. Conversely the tori ℝ²/ℤ² and ℝ²/(2ℤ ⊕ ½ℤ) have area 1 and first nonzero eigenvalues 4π² and π². |
| T39 | p and q are Murray–von Neumann equivalent | τ(p) = τ(q) | projections of one type II₁ factor with normalized trace τ | holds | For p = v*v and q = vv* the trace property gives equal values. Conversely comparison makes one of them, say p, equivalent to a projection q₀ ≤ q. Then τ(q−q₀) = 0, and faithfulness gives q₀ = q. |
| T39 | q = upu* for a unitary u of the factor | p and q are Murray–von Neumann equivalent | projections of one type II₁ factor | holds | Use v = up. Conversely 1−p and 1−q have equal trace and are equivalent too, and the sum of the two partial isometries is a unitary that carries p to q. |
| T40 | q arises from p by a permutation of the outcomes | Σpᵢᵏ = Σqᵢᵏ for k = 1,…,n | strictly positive laws on n labelled outcomes | holds | Newton’s identities turn the first n power sums into the coefficients of ∏(t−pᵢ), and this polynomial has the unordered vector as its roots. For n = 3 two power sums are not enough: (1,4,4)/9 and (2,2,5)/9 agree for k = 1 and 2. |
| T41 | the equivariant map h is injective | h(x) and x have the same stabilizer in ℝ for every x | continuous equivariant maps between continuous real flows | fails | If t fixes h(x), then h(t·x) = h(x) and injectivity gives t·x = x. Conversely two copies of the translation flow on ℝ/ℤ map onto one copy with all stabilizers equal to ℤ, two to one. |
| T41 | two flows are conjugate by a time-preserving homeomorphism | they are orbit equivalent | continuous real flows on topological spaces | fails | x+t and x+2t on ℝ/ℤ have the same single orbit. The least periods are 1 and 1/2. |
| T42 | the model space of M is finite-dimensional | M is locally compact | nonempty smooth Banach manifolds with one model space | holds | Conversely local compactness gives a compact ball in the model space, and by Riesz a normed space with a compact ball is finite-dimensional. |
| T42 | f is a diffeomorphism | f is a smooth homeomorphism | maps between smooth Banach manifolds | fails | x ↦ x³ on ℝ is smooth and bijective with continuous inverse. The inverse is not differentiable at 0. |
| T43 | R is the zero ring | R satisfies the Kock–Lawvere axiom for D | commutative rings in the topos of sets | holds | For R = 0 there is one map D → R and one pair (a,b). Conversely let g(0) = 0 and g(d) = 1 for d ≠ 0 in D. The axiom gives g(d) = bd, so some d ≠ 0 would give 1 = (bd)² = 0. If D = {0}, every b gives the same map, and uniqueness forces R = 0. |
| T44 | V and W are isomorphic | Frobenius has the same trace on V and on W at every prime where both are unramified | rational Artin motives over ℚ as Galois representations | holds | Conversely both factor through one finite Galois group. By Chebotarev every conjugacy class there is a Frobenius class, so the characters agree, and in characteristic zero they determine the representation. |
| T44 | X and Y are isomorphic | their Artin motives are isomorphic | finite étale ℚ-schemes | fails | ℚ(√2) × ℚ(√3) × ℚ(√6) and ℚ(√2,√3) × ℚ × ℚ both give three trivial characters and the three sign characters of the biquadratic field. |
| T45 | X and Y are isomorphic in 𝒞 | the presheaves Hom(−,X) and Hom(−,Y) are isomorphic | objects of a small category 𝒞 | holds | By Yoneda a natural map between them is composition with one arrow X → Y, and an inverse of the natural map comes from an inverse of the arrow. |
| T45 | 𝒞 and 𝒟 are equivalent | their categories of set-valued presheaves are equivalent | small categories | fails | Take the monoid {1,e} with e² = e and the category in which e is split by an object B. Every idempotent on a set splits through its image, so both have the same presheaves. In the monoid e does not split. |
