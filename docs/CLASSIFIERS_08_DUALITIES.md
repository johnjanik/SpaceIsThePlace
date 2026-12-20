# Q08 · Duality, reconstruction and harmonic representatives

[Coverage](COVERAGE_MATRIX.md#physics-theories-and-structures) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Read each direction with its domain. An inverse transform, a contravariant equivalence, a perfect pairing and a choice of harmonic representative are different operations. The loss statements identify a weaker operation or a missing hypothesis.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## PH21

**Position--momentum Fourier — Representations in position and momentum** · Q08-021 · MSC2020 42B10 81S05

Schrödinger representation on L²(ℝⁿ) with ℏ = 1 · [T38](FAMILIES_31_45.md#t38) · [T42](FAMILIES_31_45.md#t42)

| Principle | Physics review |
|---|---|
| Structure | Use kernel exp(−ip·x) and factor (2π)^(−n/2) |
| Symmetry | Plancherel preserves norm |
| Dimension | Both coordinate spaces have dimension n |
| Classification | Position and momentum describe the same vector in different representations |
| Realization | On Schwartz functions −i∂x becomes multiplication by p |

**G** Vary test functions. **T** Products separate independent coordinates. **Cn** Use the unitary extension. **Sch** Keep operator domains.

**Scope.** Theorem. The inverse uses the positive phase and the same normalization.

**Loss.** Squared modulus loses phase.

**Check.** Applying the forward transform twice sends ψ(x) to ψ(−x).

## PH22

**Pontryagin — Locally compact abelian groups** · Q08-022 · MSC2020 43A40 22B05

Locally compact Hausdorff abelian groups · [T23](FAMILIES_16_30.md#t23) · [T04](FAMILIES_01_15.md#t04)

| Principle | Physics review |
|---|---|
| Structure | Use continuous circle characters with compact-open topology |
| Symmetry | Homomorphisms induce pullback of characters |
| Dimension | Dimension need not be preserved |
| Classification | Evaluation identifies the group with its double dual |
| Realization | Compact and discrete groups exchange |

**G** Test characters. **T** Multiply characters pointwise. **Cn** Characters act on complex lines. **Sch** Record topology on both sides.

**Scope.** Theorem. Pontryagin duality is contravariant with evaluation as bidual identification.

**Loss.** Abstract group duals without continuity can add unwanted characters.

**Check.** The circle has characters z ↦ zⁿ indexed discretely by ℤ. The dual of discrete ℤ is the circle.

## PH23

**Gelfand — Commutative algebras and suitable spaces** · Q08-023 · MSC2020 46L05 46J10

Compact Hausdorff spaces and unital commutative complex C*-algebras · [T04](FAMILIES_01_15.md#t04) · [T36](FAMILIES_31_45.md#t36)

| Principle | Physics review |
|---|---|
| Structure | Use continuous functions and the character spectrum |
| Symmetry | Unital star homomorphisms reverse continuous maps |
| Dimension | Finite algebra dimension counts points only for finite spectra |
| Classification | Recover X by evaluation and A by its Gelfand transform |
| Realization | Character topology is weak star |

**G** Test points by functions. **T** Products use the spatial tensor product. **Cn** Keep the C*-norm and involution. **Sch** Functions pull back.

**Scope.** Theorem. The two contravariant constructions are inverse up to natural isomorphism.

**Loss.** Characters cannot reconstruct arbitrary noncommutative algebras.

**Check.** ℂ² has two characters. M₂(ℂ) has none since a unital character would be injective by simplicity.

## PH24

**Poincaré — Homology and cohomology with orientation hypotheses** · Q08-024 · MSC2020 55N10 55N45

Closed connected oriented n-manifold with field coefficients · [T04](FAMILIES_01_15.md#t04) · [T06](FAMILIES_01_15.md#t06)

| Principle | Physics review |
|---|---|
| Structure | Cap with the fundamental class |
| Symmetry | Orientation-preserving maps of degree one preserve the fundamental class |
| Dimension | Degree k pairs with n−k |
| Classification | Identify Hᵏ with Hₙ₋ₖ |
| Realization | Cup product and integration give the perfect pairing |

**G** Choose an orientation. **T** Dualize finite-dimensional spaces. **Cn** No metric is required. **Sch** Track degree reversal.

**Scope.** Theorem. Cap product is an isomorphism here. Its inverse assigns the Poincaré dual cohomology class.

**Loss.** Boundaries require a relative formulation and nonorientability can require local coefficients.

**Check.** On an oriented two-torus the two coordinate circles intersect with signed number one in positive order.

## PH25

**Serre — Algebraic/complex cohomology** · Q08-025 · MSC2020 14F06 14F08

Vector bundle E on a smooth projective n-fold X over a field · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

| Principle | Physics review |
|---|---|
| Structure | Use the canonical bundle ω_X |
| Symmetry | Pairings are natural under bundle isomorphisms |
| Dimension | Cohomological degrees sum to n |
| Classification | Hⁱ(E) is dual to Hⁿ⁻ⁱ(E∨ ⊗ ω_X) |
| Realization | Cup product followed by trace gives the pairing |

**G** Vary the bundle. **T** Use the tensor dual. **Cn** No Hilbert completion is required. **Sch** The canonical twist is essential.

**Scope.** Theorem. Perfectness and finite-dimensional biduality give the reverse identification.

**Loss.** Omitting the canonical twist changes the dual.

**Check.** On ℙ¹ the one-dimensional H⁰(O) pairs with H¹(O(−2)), whereas H¹(O) vanishes.

## PH26

**Verdier — Sheaf categories** · Q08-026 · MSC2020 55N30 18F20

Bounded constructible complexes over a field on a finite triangulated space · [T33](FAMILIES_31_45.md#t33) · [T06](FAMILIES_01_15.md#t06)

| Principle | Physics review |
|---|---|
| Structure | Use finite-dimensional stalks and the dualizing complex |
| Symmetry | Duality interchanges stalk and costalk with linear dualization |
| Dimension | The dualizing shift depends on local geometry |
| Classification | D(F) is derived internal Hom into the dualizing complex |
| Realization | Compactly supported sections dualize to ordinary sections of D(F) |

**G** Test locally closed inclusions. **T** Use derived Hom. **Cn** No spectral measure is needed. **Sch** Keep exceptional pullback.

**Scope.** Theorem. Constructible biduality identifies F with D(D(F)) under these hypotheses.

**Loss.** Naive stalkwise dualization misses support conditions.

**Check.** On an oriented n-manifold the constant sheaf dualizes to the constant sheaf shifted by n. Applying duality again cancels the shift.

## PH27

**Tannakian — Tensor category and affine group scheme** · Q08-027 · MSC2020 18M05 14L15

Neutral Tannakian category over a field k · [T45](FAMILIES_31_45.md#t45) · [T23](FAMILIES_16_30.md#t23)

| Principle | Physics review |
|---|---|
| Structure | Fix an exact faithful k-linear symmetric tensor fiber functor to finite-dimensional vector spaces |
| Symmetry | Take its tensor automorphism group functor |
| Dimension | Object rank is the fiber dimension |
| Classification | Recover an affine group scheme and its finite-dimensional representations |
| Realization | Evaluation gives the comparison functor |

**G** Test automorphisms after scalar extension. **T** Retain the fiber functor. **Cn** No positivity is assumed. **Sch** Use tensor naturality over all k-algebras.

**Scope.** Theorem. Neutral reconstruction gives a tensor equivalence compatible with the fiber functor. Representations with the forgetful functor recover the group.

**Loss.** Forgetting the tensor constraints changes the automorphism problem.

**Check.** On finite-dimensional ℤ-graded vector spaces a tensor automorphism scales degree n by uⁿ for a unit u. The reconstructed group is Gₘ.

## PH28

**Hodge theory — Forms, topology and harmonic analysis** · Q08-028 · MSC2020 58A14 58A12

Closed oriented Riemannian manifold · [T13](FAMILIES_01_15.md#t13) · [T38](FAMILIES_31_45.md#t38)

| Principle | Physics review |
|---|---|
| Structure | Use the de Rham complex and Hodge Laplacian |
| Symmetry | Isometries preserve harmonic forms |
| Dimension | Kernel dimension in degree k equals the kth Betti number |
| Classification | Map a harmonic form to its real de Rham class |
| Realization | Solve the elliptic representative problem |

**G** Vary the metric. **T** Use the form pairing. **Cn** Zero modes realize cohomology. **Sch** Retain the differential.

**Scope.** Theorem. The inverse assigns the unique harmonic representative for the chosen metric.

**Loss.** A cohomology class alone does not select a metric.

**Check.** On the unit circle the class of dθ has harmonic representative dθ with integral 2π.

## PH29

**Koszul — Related algebraic/categorical structures** · Q08-029 · MSC2020 16S37 18G15

Quadratic Koszul algebra A = Sym(V) for finite-dimensional V over a characteristic-zero field k · [T45](FAMILIES_31_45.md#t45) · [T34](FAMILIES_31_45.md#t34)

| Principle | Physics review |
|---|---|
| Structure | Use generators in internal degree one |
| Symmetry | Linear coordinate changes act contragrediently on dual generators |
| Dimension | Track internal and Ext degrees |
| Classification | The quadratic dual is the exterior algebra on V∨ |
| Realization | The Koszul resolution computes Ext_A(k,k) |

**G** Vary V by isomorphism. **T** Use annihilators of quadratic relations. **Cn** No operator dual is assumed. **Sch** Retain grading conventions.

**Scope.** Theorem. Quadratic double duality returns A here. A derived equivalence of module categories would require further specifications.

**Loss.** An ungraded presentation loses degree information.

**Check.** For one variable the resolution by multiplication by x gives one generator in Ext degree one and zero Ext in degree two.

### Sources and related records

Rudin, *Fourier Analysis on Groups* · Gelfand and Naimark, *On the imbedding of normed rings into the ring of operators in Hilbert space* · Hatcher, *Algebraic Topology*, §3.3 · Hartshorne, *Algebraic Geometry*, III.7 · Kashiwara and Schapira, *Sheaves on Manifolds* · Deligne and Milne, *Tannakian Categories* · Warner, *Foundations of Differentiable Manifolds and Lie Groups* · Beilinson, Ginzburg and Soergel, *Koszul duality patterns in representation theory*.
