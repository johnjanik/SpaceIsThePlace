# X05 · Relations and constructions

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Codex, 2026-12-20. Human review pending. Lean unassessed.

An edge needs a source, target and meaning. For a diagram construction retain the entire diagram, including the projections or structure maps. Only compose arrows when their mathematical types permit it.

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX01

**membership** · X05-001 · MSC2020 03E20

Element membership x ∈ A · [T01](FAMILIES_01_15.md#t01)

| Principle | Supplemental review |
|---|---|
| Structure | Specify a set and a chosen element |
| Symmetry | A bijection transports the chosen element |
| Dimension | Cardinality counts possible choices |
| Classification | Use set membership in a fixed universe |
| Realization | A map from a singleton selects x |

**G** Evaluate at the single test element. **T** No tensor structure required. **Cn** No operator assigned. **Sch** A global element is a related categorical construction.

**Evidence.** Definition. This edge records an element of a particular set.

**Loss.** Membership is generally nontransitive.

**Check.** For e the empty set, e belongs to {e} and {e} belongs to {{e}}, but e does not belong to {{e}}.

## SX02

**instance-of** · X05-002 · MSC2020 18A05 18B05

Instance of a specified class · [T01](FAMILIES_01_15.md#t01) · [T45](FAMILIES_31_45.md#t45)

| Principle | Supplemental review |
|---|---|
| Structure | Check an object against the defining data of the class |
| Symmetry | Require the property to be invariant under the chosen isomorphisms |
| Dimension | The class label fixes a dimension only when its definition implies one, as for smooth surfaces |
| Classification | Record X as an object of a category or an example of a family |
| Realization | Use an explicit structure witness |

**G** Specify the tests that witness the structure. **T** A tensor category needs additional axioms. **Cn** A representation needs an action. **Sch** Keep object and ambient category separate.

**Evidence.** Convention. This editorial relation records satisfaction of a definition. The code indexes the example of categorical objects.

**Loss.** It supplies no embedding between the object and the family.

**Check.** A two-point discrete space is a topological space. Its points are elements of its underlying set.

## SX03

**inclusion** · X05-003 · MSC2020 03E20 18A20

Subset inclusion A ⊆ B · [T01](FAMILIES_01_15.md#t01) · [T02](FAMILIES_01_15.md#t02)

| Principle | Supplemental review |
|---|---|
| Structure | Require each element of A to lie in B |
| Symmetry | Transport both sets along a bijection of the ambient set |
| Dimension | Finite cardinality is monotone here |
| Classification | The canonical injection sends each element to itself |
| Realization | Compositions give nested subsets |

**G** Check the element predicate. **T** No tensor operation required. **Cn** Subalgebras require closure conditions. **Sch** A categorical subobject uses a monomorphism up to isomorphism over its target. A subcategory takes some objects and some arrows between them, with their identities and closed under composition. It is full when it takes every arrow between its objects.

**Evidence.** Definition. Literal inclusions form a partial order on subsets of a fixed set.

**Loss.** An arbitrary injection gives an image but need not be a literal inclusion.

**Check.** The identity-on-elements map {1} → {1,2} is the inclusion. Sending 1 to 2 is another injection.

## SX04

**forgetful functor** · X05-004 · MSC2020 18A22 18B05

Underlying-set functor Top → Set · [T04](FAMILIES_01_15.md#t04) · [T45](FAMILIES_31_45.md#t45)

| Principle | Supplemental review |
|---|---|
| Structure | Keep points and underlying functions |
| Symmetry | Homeomorphisms induce bijections |
| Dimension | The output omits topological dimension |
| Classification | The functor is faithful and generally not full. The discrete topology on a set gives its left adjoint, the indiscrete topology its right adjoint. A functor F is left adjoint to U when Hom(FS,X) ≅ Hom(S,UX) naturally in S and X |
| Realization | Forget the topology. In general a forgetful functor drops a structure or a condition on the objects and keeps the underlying map of each arrow. Riem → Diff drops the metric in this way, and Diff → TopMan the smooth atlas |

**G** Singleton tests survive. **T** Tensor compatibility needs separate specification. **Cn** Forgetting the norm changes the morphism test for Banach spaces and not for C*-algebras. **Sch** Check the induced map on Hom sets. A functor is faithful when these maps are injective, full when they are surjective and fully faithful when they are bijective.

**Evidence.** Example. Faithfulness follows because continuous maps are determined by their underlying functions.

**Loss.** A bijection after forgetting topology need not lift to a homeomorphism.

**Check.** The identity function from two indiscrete points to two discrete points is discontinuous.

## SX05

**anti-equivalence** · X05-007 · MSC2020 18A22 46L05

Contravariant equivalence via Gelfand duality · [T04](FAMILIES_01_15.md#t04) · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

| Principle | Supplemental review |
|---|---|
| Structure | Use compact Hausdorff spaces and commutative unital complex C*-algebras with unital ∗-homomorphisms |
| Symmetry | Automorphisms act by pullback |
| Dimension | No universal dimension shift |
| Classification | An equivalence from the opposite category reverses arrows |
| Realization | Use continuous functions and the character spectrum |

**G** Evaluate characters. **T** Tensor products represent products of compact spaces. **Cn** The norm and involution enter reconstruction. **Sch** A natural transformation from F to G is a family of arrows η_x: F(x) → G(x) with G(f)η_x = η_yF(f) for every arrow f: x → y. It is a natural isomorphism when every η_x is invertible. A functor is an equivalence when some functor back makes both composites naturally isomorphic to the identity, for ∞-categories naturally equivalent.

**Evidence.** Theorem. Gelfand duality is an anti-equivalence in these categories. This is duality in the sense (c) of [SX41](SUPPLEMENTAL_05_MEANINGS.md#sx41).

**Loss.** Removing commutativity can leave no characters.

**Check.** A point inclusion into a two-point space gives a projection from ℂ² to ℂ by restriction.

## SX06

**isomorphism** · X05-008 · MSC2020 18A20

Invertible morphism in a fixed category · [T45](FAMILIES_31_45.md#t45) · [T01](FAMILIES_01_15.md#t01)

| Principle | Supplemental review |
|---|---|
| Structure | Specify f: X → Y and its two-sided inverse. A category has for f: X → Y and g: Y → Z a composite gf: X → Z, associative and with an identity for every object |
| Symmetry | Automorphisms are isomorphisms from an object to itself |
| Dimension | Only invariants of the chosen category are preserved |
| Classification | Require both compositions to be identities |
| Realization | A functor carries the inverse to an inverse |

**G** Postcomposition gives bijections on test maps. **T** A tensor isomorphism must respect tensor data. **Cn** An invertible bounded map need not be unitary. **Sch** Use equivalence in the appropriate higher setting.

**Evidence.** Definition. In ordinary categories the inverse is unique.

**Loss.** A one-sided inverse misses one identity.

**Check.** The inclusion of a singleton into a pair has a retraction. The reverse composite is constant.

## SX07

**duality** · X05-009 · MSC2020 18M10 15A03

Duality by finite-dimensional vector-space duals · [T45](FAMILIES_31_45.md#t45) · [T01](FAMILIES_01_15.md#t01)

| Principle | Supplemental review |
|---|---|
| Structure | Fix a field and linear maps |
| Symmetry | Transpose reverses composition |
| Dimension | Duals have the same finite dimension |
| Classification | Evaluation and coevaluation satisfy the triangle identities |
| Realization | The map to the double dual is natural |

**G** Pair vectors with all linear functionals. **T** Rigid duals use evaluation and coevaluation. **Cn** Hilbert adjoints involve an inner product. **Sch** Identify the variance of the dual functor.

**Evidence.** Theorem. Algebraic dualization gives a contravariant equivalence in finite dimension. This is duality in the sense (a) of [SX41](SUPPLEMENTAL_05_MEANINGS.md#sx41).

**Loss.** There is no preferred choice of a basis identifying every vector space with its first dual.

**Check.** For dual bases eᵢ and eⁱ the sum of eⁱ(v)eᵢ equals v, independent of the chosen basis.

## SX08

**product** · X05-019 · MSC2020 18A30 18B05

Binary product with projections · [T01](FAMILIES_01_15.md#t01) · [T45](FAMILIES_31_45.md#t45)

| Principle | Supplemental review |
|---|---|
| Structure | Fix A and B and arrows from their product to each factor |
| Symmetry | Permuting factors gives a canonical isomorphism |
| Dimension | Finite cardinalities multiply in Set |
| Classification | Maps into the product correspond naturally to pairs of maps from a common source |
| Realization | For sets take ordered pairs. The pullback of B → A ← C then consists of the pairs (b,c) with equal images in A |

**G** Test with every source S. **T** Tensor products represent bilinear maps in vector spaces. **Cn** A product of Banach algebras needs a norm convention. For C*-algebras the maximum norm is forced. **Sch** Retain the limiting cone. A limit of a small diagram is an object with compatible arrows to all its members through which every other such family factors uniquely. Products are the limits of two objects without arrows, pullbacks those of B → A ← C. When the pullbacks along a fixed arrow S′ → S exist, X ↦ X ×_S S′ is a functor from objects over S to objects over S′, the base change.

**Evidence.** Universal property. Each pair of maps factors uniquely through the projections.

**Loss.** A bare object of the correct size does not specify the projections.

**Check.** Two maps from S to A and B determine the single map s ↦ (f(s),g(s)).

## SX09

**pushout** · X05-021 · MSC2020 18A30 18B05

Pushout of B ← A → C · [T01](FAMILIES_01_15.md#t01) · [T45](FAMILIES_31_45.md#t45)

| Principle | Supplemental review |
|---|---|
| Structure | For sets identify the two images of each element of A in the disjoint union |
| Symmetry | Isomorphic spans give isomorphic pushouts |
| Dimension | For finite sets with both maps injective subtract the size of A from the sum of the other sizes |
| Classification | Maps out correspond to pairs agreeing on A |
| Realization | Use the equivalence relation generated by the identifications. The quotient of X by an equivalence relation R is the colimit of the two projections R ⇉ X, so maps out of it are the maps out of X that agree on related points. In spaces it has the quotient topology, in groups and rings R comes from a normal subgroup or an ideal |

**G** Test maps to every target. **T** Module pushouts use a cokernel. **Cn** Operator-algebraic gluing needs a specified category. **Sch** Reversing all arrows in the definition of a limit in [SX08](SUPPLEMENTAL_05_RELATIONS.md#sx08) gives colimits, and pushouts are the colimits of B ← A → C. A homotopy pushout retains coherence.

**Evidence.** Universal property. The two structure maps give the universal compatible cocone.

**Loss.** A disjoint union alone omits the prescribed identifications.

**Check.** Gluing two pairs along one common singleton gives three elements.

## SX10

**compactification** · X05-026 · MSC2020 54D35 54C25

Hausdorff compactification · [T04](FAMILIES_01_15.md#t04)

**Range.** In general a compactification embeds X as a dense part of a compact object K. For spaces [P19](OBJECTS_02_COMPACT.md#p19) gives the definition. For a scheme X separated and of finite type over a quasi-compact quasi-separated base S it is an open immersion with dense image into a scheme proper over S. It exists (Nagata, Deligne, Conrad), is not unique, as 𝔸² in ℙ² and in ℙ¹ × ℙ¹ shows, and any two are dominated by a third. For a linear algebraic group H one asks in addition that left and right translations extend, as for PGLₙ in the projective space of n × n matrices. GLₙ inside all n × n matrices adds singular strata and is a partial compactification only. The map from ideles to adeles is injective with dense image, no embedding, since the ideles have a finer topology, and the adeles are not compact. The word also names a physical theory on a space with compact factor, see [LI10](CLASSIFIERS_07_DUALITIES.md#li10) for field theories and [SX74](SUPPLEMENTAL_05_RELATIONS.md#sx74) with gravity. The table takes spaces and Hausdorff K.

| Principle | Supplemental review |
|---|---|
| Structure | A dense embedding X → K with K compact Hausdorff |
| Symmetry | Compare compactifications by homeomorphisms commuting with the embeddings |
| Dimension | No universal formula for remainder dimension |
| Classification | Fix the embedding as part of the object |
| Realization | Study the remainder K ∖ X |

**G** Test which maps extend. **T** No tensor data required. **Cn** Continuous functions on K restrict to bounded functions on X. **Sch** Track the open inclusion for locally compact X.

**Evidence.** Example. A noncompact locally compact Hausdorff space has a one-point compactification.

**Loss.** The original space alone need not determine the compactification. A compact X has only itself.

**Check.** The open interval embeds densely in its closed interval and in a circle, where its image misses one point. The remainders have two points and one point respectively.

## SX11

**analogy** · X05-029 · MSC2020 11M36 11F72

Analogy between arithmetic and geodesic trace formulas · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38) · [T41](FAMILIES_31_45.md#t41)

| Principle | Supplemental review |
|---|---|
| Structure | Compare primitive events and their positive repeats |
| Symmetry | The comparison asserts no group action on both sides |
| Dimension | Logarithmic periods and geodesic lengths have different definitions |
| Classification | Record the shared pattern and failure of identification |
| Realization | Prime powers and iterated hyperbolic classes enter weighted sums |

**G** Vary the test function separately. **T** No coefficient identification follows. **Cn** Spectral operators live on different spaces. **Sch** No functor is supplied by this analogy.

**Evidence.** Analogy. Use a nondirectional annotation with the two mathematical settings as endpoints. MSC codes describe this example.

**Loss.** No theorem, map or equality may be inferred from the label alone.

**Check.** At the second repeat the prime weight contains p⁻¹. A hyperbolic orbit of primitive length ℓ has the denominator 2 sinh ℓ there, which is p − p⁻¹ for ℓ = log p. Matching lengths would still leave different weights.

### Sources and related records

Mac Lane, *Categories for the Working Mathematician*, chapters I, III and IV · Munkres, *Topology*, §§29 and 38 · Nagata, *Imbedding of an abstract variety in a complete variety* (1962) · Conrad, *Deligne’s notes on Nagata compactifications* (2007) · De Concini and Procesi, *Complete symmetric varieties* (1983) · [Gelfand duality](CLASSIFIERS_08_DUALITIES.md#ph23) · [Weil formula](CLASSIFIERS_10_SCALING.md#sc05) · [Selberg comparison](CLASSIFIERS_10_AUTOMORPHIC.md#sc08).

## SX73

**boundary** · X05-025 · MSC2020 54A05 57N65 55U15 54D35 53C18

Six readings of the word boundary · [T04](FAMILIES_01_15.md#t04) · [T06](FAMILIES_01_15.md#t06) · [T31](FAMILIES_31_45.md#t31)

| Principle | Supplemental review |
|---|---|
| Structure | The word names six constructions, defined below: (a) the frontier of a subset, (b) the boundary of a manifold, (c) the boundary of a chain, (d) the boundary of a compactification, (e) the conformal boundary, (f) the boundary at infinity |
| Symmetry | Homeomorphisms of X that preserve A preserve (a), and all homeomorphisms of M preserve (b). In (d) only the maps that extend to the compactification act on the boundary. Isometries of the interior act on (e) by conformal maps, if they extend, and on (f) by homeomorphisms |
| Dimension | (b) and (e) have one dimension less than the manifold, and (c) lowers the degree by one. A boundary divisor over ℂ in (d) has complex codimension one and real codimension two. (a) and (f) follow no such rule: the frontier of ℚ in ℝ is ℝ, and the boundary of a regular tree of finite degree at least three is a Cantor set |
| Classification | (b) depends on M alone. The others need further data: the ambient space in (a), the chain in (c), the compactification in (d), the conformal completion in (e) and the metric in (f). ∂∂M is empty in (b) if M has no corners, ∂∂ is zero in (c), and the frontier of a closed set without interior points is the set itself |
| Realization | For the open unit ball in ℝⁿ, n ≥ 2, all readings give the sphere Sⁿ⁻¹: the frontier of the ball, the boundary of the closed ball as a manifold, the boundary of its fundamental chain, the remainder of the closed ball, and the conformal boundary and the boundary at infinity of hyperbolic space in the ball model |

**G** Points of (f) are classes of geodesic rays. For a proper variety X̄ with open part X every point of X over the Laurent series k((t)) extends to a point of X̄ over k[[t]], and it reaches the boundary (d) at t = 0 if it does not extend inside X. **T** In (d) a local system on X has a monodromy around each component of a normal crossings divisor. No tensor structure belongs to the other readings. **Cn** If X is open and dense in a compact Hausdorff space K, the sequence 0 → C₀(X) → C(K) → C(K∖X) → 0 is exact. It covers (b) for compact M, (d) and (f) for hyperbolic groups. **Sch** For an open subset j: X → X̄ with closed complement i: Z → X̄ a sheaf F on X̄ is the same as a sheaf F₁ on X, a sheaf F₂ on Z and a map F₂ → i∗j_∗F₁.

(a) **Frontier.** The frontier of a subset A of a topological space X is cl(A) ∩ cl(X∖A), the set of points all of whose neighborhoods meet A and X∖A. It is empty exactly if A is open and closed in X.

(b) **Boundary of a manifold.** ∂M is the set of points that a chart sends to the edge ℝⁿ⁻¹ × {0} of the half-space ℝⁿ⁻¹ × [0,∞), see [L01](OBJECTS_04_MANIFOLDS.md#l01). It is a manifold of dimension n−1 without boundary. For manifolds with corners, locally [0,∞)ᵏ × ℝⁿ⁻ᵏ, one takes the pairs of a point and a local boundary component there (Joyce). This ∂M is a manifold with corners, ∂M → M need not be injective, and ∂∂M need not be empty: for a square ∂M consists of four closed intervals.

(c) **Boundary of a chain.** For a singular simplex σ of dimension n ≥ 1 the chain ∂σ is Σ(−1)ʲσ∘dⱼ over the faces d₀, …, dₙ, so ∂∂ = 0. The chains ∂c are the boundaries in [D02](OBJECTS_03_INVARIANTS.md#d02). If M is a compact oriented n-manifold and the chain c represents its fundamental class in Hₙ(M,∂M), then ∂c represents the fundamental class of ∂M with the induced orientation. On classes of relative cycles ∂ gives the connecting map Hₙ(X,A) → Hₙ₋₁(A).

(d) **Boundary of a compactification.** The remainder X̄∖X of an embedding as in [P19](OBJECTS_02_COMPACT.md#p19) or [SX10](SUPPLEMENTAL_05_RELATIONS.md#sx10). If X̄ is a smooth proper variety over a field and X̄∖X a divisor with normal crossings, the boundary is the union of its components. Its strata are the connected components of the sets of points on exactly r branches, r ≥ 1, and r is the rank of M̄ᵍᵖ in [DG04](OBJECTS_14_LOG.md#dg04). Over ℂ the space of [DG16](OBJECTS_14_LOG.md#dg16) replaces the divisor by the boundary of a manifold with corners whose interior is X.

(e) **Conformal boundary.** The set Ω = 0 in a conformal completion with metric Ω²g, together with the conformal class that it inherits, see [J08](OBJECTS_07_BOUNDARIES.md#j08). For the universal cover of anti-de Sitter space of dimension d+1 it is ℝ × Sᵈ⁻¹ with a Lorentzian class, the boundary on which the field theory of [PH20](CLASSIFIERS_08_GRAVITY.md#ph20) lives.

(f) **Boundary at infinity.** Classes of geodesic rays, or of sequences that tend to infinity in the same direction, see [G06](OBJECTS_05_METRICS.md#g06).

**Relations.** Let X be a subspace of X̄. The remainder X̄∖X is the frontier of X exactly if X is open and dense in X̄. A compact manifold with boundary is a compactification of its interior with remainder ∂M. Not every open manifold arises in this way: the interior of a compact manifold has finitely generated homology, and a surface of infinite genus does not. If a closed subset M of an n-manifold N without boundary is an n-manifold with boundary, its frontier in N is ∂M. For smaller dimension this fails, since a closed disc in ℝ³ is its own frontier and its manifold boundary is a circle. The complement of a complex divisor has no manifold boundary along it, because the divisor has real codimension two. (e) needs a conformal completion, which a metric need not have, and (f) needs distances, which Lorentzian metrics do not give.

**Evidence.** Definition. Munkres, *Topology* (2000), chapter 2, for (a). Hatcher, *Algebraic Topology* (2002), chapters 2 and 3, for (b) and (c). Joyce, [On manifolds with corners](https://arxiv.org/abs/0910.3518) (2009). Siebenmann, *The obstruction to finding a boundary for an open manifold of dimension greater than five* (1965), for open manifolds as interiors. For (d) to (f) see the sources of the linked reviews.

**Loss.** The bare word hides what has to be fixed: the ambient space, the compactification or the metric. A boundary as a set also forgets its collar in (b), its orientation in (c), its multiplicities and strata in (d) and its conformal class in (e).

**Check.** Take A = [0,1). Its frontier is {0,1} in ℝ, {1} in [0,∞) and empty in A. Its boundary as a manifold is {0}. Its remainder in the compactification [0,1] is {1}. A path σ from [0,1] to a space has the chain boundary σ(1)−σ(0), which is 0 for a closed path, although the interval has two boundary points.

## SX74

**compactification** · X05-026 · MSC2020 83E15 83E50 81T33 58J50

Compactification of a theory with gravity on a compact internal space · [T14](FAMILIES_01_15.md#t14) · [T13](FAMILIES_01_15.md#t13)

| Principle | Supplemental review |
|---|---|
| Structure | A theory with a metric among its fields in dimension D = d+q and a solution of its equations on M × X, where X is closed and connected of dimension q and g = e^(2A)g_M+g_X. M is Minkowski, anti-de Sitter or de Sitter space, A is a function on X, and the other fields are invariant under the connected isometry group of M up to gauge transformations. The compactification on X is the theory of the fluctuations around this solution, seen as a theory on M |
| Symmetry | Isometries of X that preserve the solution become gauge symmetries on M, and the mixed components of the metric supply the gauge fields. If A = 0 and all other fields vanish, parallel spinors of X give the supersymmetries on M |
| Dimension | M keeps d dimensions, and at distances large against X only these are seen. For A = 0 the constants satisfy 1/G_d = vol(X)/G_D and 1/g_d² = vol(X)/g_D² |
| Classification | Two compactifications are the same if a diffeomorphism of X and an isometry of M carry the solutions into each other, up to gauge transformations. For a fixed smooth manifold X the solutions form families, whose parameters are called moduli and appear on M as massless scalar fields. If all other fields vanish and there is no cosmological constant, M is flat, A is constant and X is Ricci-flat |
| Realization | Expand every field in eigenfunctions on X. For A = 0 a massless scalar field in dimension D becomes one field on M of mass squared ν for each eigenvalue ν of the Laplace operator of X, counted with multiplicity, and the zero modes give the massless fields |

**G** Metrics on X that solve the equations vary in a moduli space. At low energies the massless scalar fields that come from the metric are a map from M to this space. **T** For X = G/H the fields on M are sorted by representations of G. On S⁵ the group is SO(6), as in [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33). **Cn** The spectra of the Laplace and Dirac operators of X determine the masses on M. Isospectral manifolds X give equal masses for a scalar field. **Sch** Betti numbers of X count the massless forms on M. Torsion in the cohomology of X with integer coefficients adds flat fields, which this count omits.

**Fixed and dynamical metric.** For a field theory without gravity the compactification on Y is the theory M ↦ Z(M × Y) of [LI10](CLASSIFIERS_07_DUALITIES.md#li10). There Y and its metric are part of the definition. In a theory with gravity the metric of X is a field, it has to solve the field equations, and its deformations are fields on M.

**Zero modes.** Let A = 0, let M be Minkowski space and let all other background fields vanish, so X is Ricci-flat. A p-form field gives bⱼ(X) massless forms of degree p−j on M for each j, one for each harmonic j-form. The metric gives the metric of M, b₁(X) vector fields, one for each Killing field of X, and one scalar field for each infinitesimal Ricci-flat deformation of g_X up to diffeomorphisms, a change of scale included. A spinor field gives massless spinors from the zero modes of the Dirac operator. Dimensional reduction keeps only these fields. For a flat torus X every solution of the reduced equations gives a solution in dimension D. For other X this can fail, because products of zero modes need not be zero modes. On AdS₅ × S⁵ both factors have the same radius, so no energy separates finitely many light fields from the rest.

**Supersymmetry.** Under the same assumptions a holonomy group G₂ for q = 7 leaves 4 of the 32 supercharges of eleven-dimensional supergravity, N = 1 in dimension four, and Spin(7) for q = 8 leaves 2, N = 1 in dimension three. SU(3) for q = 6 leaves 8 of 32 for type II strings, N = 2 in dimension four. For heterotic strings it leaves 4 of 16, N = 1, if a gauge field equal to the Levi-Civita connection of X is included. For eleven-dimensional supergravity on a closed X with holonomy G₂ the massless fields on M are gravity, b₂(X) vector fields and b₃(X) complex scalars with their superpartners. F-theory on an elliptic fibration is a compactification of type IIB theory on the base of the fibration with a scalar field that varies and has monodromy, see [FL14](CLASSIFIERS_04_PHYSICS.md#fl14).

**Evidence.** Definition. Duff, Nilsson and Pope, *Kaluza–Klein supergravity* (1986), for the general method. Candelas, Horowitz, Strominger and Witten, *Vacuum configurations for superstrings* (1985), for holonomy SU(3). Papadopoulos and Townsend, [Compactification of D=11 supergravity on spaces of exceptional holonomy](https://arxiv.org/abs/hep-th/9506150) (1995). Wang, *Parallel spinors and parallel forms* (1989), and Joyce, *Compact Manifolds with Special Holonomy* (2000), for the spinors and the closed examples.

**Loss.** The massless fields on M retain finitely many numbers of X. They do not determine X, and different X can give the same theory: for closed strings the circles of radius R and α′/R do, see [PH31](CLASSIFIERS_08_CORRESPONDENCES.md#ph31).

**Check.** The metric in dimension d has d(d−3)/2 polarizations and a p-form C(d−2,p). In dimension eleven gravity and C₃ have 44+84 = 128. On a circle g, C₁, Φ, C₃ and B give 35+8+1+56+28 = 128. On a seven-torus the metric gives 2, the 7+21 vectors 56 and the 28+35 scalars 63. The seven two-forms from C₃ have one polarization each, and with them the sum is 128. Without them it is 121.
