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

**Evidence.** Theorem. Gelfand duality is an anti-equivalence in these categories.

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

**Evidence.** Theorem. Algebraic dualization gives a contravariant equivalence in finite dimension.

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

Mac Lane, *Categories for the Working Mathematician*, chapters I, III and IV · Munkres, *Topology*, §§29 and 38 · [Gelfand duality](CLASSIFIERS_08_DUALITIES.md#ph23) · [Weil formula](CLASSIFIERS_10_SCALING.md#sc05) · [Selberg comparison](CLASSIFIERS_10_AUTOMORPHIC.md#sc08).
