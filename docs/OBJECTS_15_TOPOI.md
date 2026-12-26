# Sheaves, descent, elementary topoi and higher topoi

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ST-IDs distinguish models of O15 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## ST15

**sheaves** · O15-015 · MSC2020 18F20 18F10

Sheaf of sets on a Grothendieck site · [T33](FAMILIES_31_45.md#t33) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | A contravariant set-valued functor with unique gluing of matching sections for every covering sieve. |
| Symmetry | Natural automorphisms commute with restriction. Individual sections have no nonidentity arrows. |
| Dimension | Set-valued sheaves are 0-truncated. The base can have positive geometric dimension. |
| Classification | Isomorphism means natural bijections on every test. For sheaves on a topological space a map is an isomorphism exactly when all its stalk maps are bijective. |
| Realization | On a topological space a sheaf of sets corresponds to its étalé space of germs with local homeomorphism to the base. |

**G** On a subcanonical site, Yoneda identifies maps from the represented test h_U to F with F(U). **T** Set-valued gluing requires no linear tensor structure. **Cn** Complex-valued continuous functions on a compact Hausdorff space have a sup norm globally. Bounded continuous functions on arbitrary opens can fail gluing. **Sch** On a small site sheafification is left adjoint to inclusion into presheaves and preserves finite limits.

**Check.** On a union of two disjoint nonempty open intervals the presheaf of constant functions to {0,1} cannot glue different values on the components, although they agree on the empty overlap. Its sheafification has four sections there.

## ST23

**sheaves** · O15-015 · MSC2020 18F20 14D23

From sheaf descent to groupoid descent · [T33](FAMILIES_31_45.md#t33) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Take the stack of line bundles on schemes for the Zariski topology. Isomorphisms form sheaves and every compatible descent datum is effective. |
| Symmetry | Automorphisms of a line on T are the global units on T. |
| Dimension | This stack is 1-truncated. Its sheaf of isomorphism classes is 0-truncated. |
| Classification | Choose local frames. Transition units on double overlaps satisfy the cocycle equation on triples. Changing frames acts by coboundaries. |
| Realization | Gluing the trivial lines gives the classifying stack B𝔾_m in this topology. |

**G** A test T returns the groupoid of line bundles. Its set of components is Pic(T). **T** Tensor product adds Picard classes and the dual line gives the inverse. **Cn** For a complex Hermitian realization unitary frames reduce the structure group to the circle. **Sch** Sheafifying the presheaf of components destroys global gluing information because every line is locally trivial.

**Check.** On ℙ¹ the lines 𝒪 and 𝒪(1) become isomorphic on each standard affine chart. Their degrees differ, so they represent distinct global classes. The sheafification of the presheaf T ↦ Pic(T) is terminal.

## ST16

**topoi** · O15-016 · MSC2020 18F10 18B25

Grothendieck topos · [T33](FAMILIES_31_45.md#t33) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | A category equivalent to sheaves of sets on a small site. A geometric morphism has an inverse image left adjoint to direct image, with inverse image preserving finite limits. |
| Symmetry | Geometric autoequivalences may use different sites for the same topos. |
| Dimension | Specify coefficients for cohomological dimension. The presentation by a site has no intrinsic manifold dimension. |
| Classification | Compare by equivalence of topoi. A basis with its induced covers presents the same sheaves as all opens of a space. |
| Realization | The arithmetic site of [U07](OBJECTS_12_QUOTIENTS.md#u07) has underlying presheaf topos on the multiplicative monoid of positive integers. The structure semiring is extra data. |

**G** A point is a geometric morphism from Sets. Its inverse image is a stalk functor. In a presheaf topos points correspond to flat covariant functors on the indexing category. **T** A topos point need not be a fiber functor on a neutral Tannakian category. **Cn** A site alone determines no preferred operator completion. **Sch** Abelian group objects admit sheaf cohomology via derived global sections.

**Check.** Subterminal objects of Sh(X) are opens of X. They reconstruct the locale and, for sober X, its space. The one-object monoid presheaf topos has only two subterminals although its actions can be nontrivial.

## ST20

**topoi** · O15-016 · MSC2020 18B25 03G30

Elementary topos · [T33](FAMILIES_31_45.md#t33) · [T43](FAMILIES_31_45.md#t43) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | A category with finite limits, exponentials and a subobject classifier Ω. |
| Symmetry | Equivalences transport the classifier together with its truth arrow. |
| Dimension | The internal logic need not be Boolean. No numerical dimension follows from the axioms. |
| Classification | Every Grothendieck topos of [ST16](OBJECTS_15_TOPOI.md#st16) is elementary. The converse fails in general. |
| Realization | In Sh(X) the classifier on an open U consists of the opens of U, with restriction by intersection. |

**G** Subobjects of T correspond naturally to arrows T → Ω. **T** Classification by a truth arrow uses finite limits and differs from tensor reconstruction. **Cn** No norm or involution is specified by these logical operations. **Sch** Pullback of a subobject amounts to precomposing its classifying arrow.

**Check.** Finite sets have finite limits, finite exponentials and the two-element truth classifier. A countable coproduct of singletons would admit infinitely many maps to a two-element set. No finite set does, so this elementary topos is not Grothendieck.

## ST17

**$\infty$-topoi** · O15-017 · MSC2020 18N60 18F10

Grothendieck ∞-topos · [T34](FAMILIES_31_45.md#t34) · [T33](FAMILIES_31_45.md#t33) · [T06](FAMILIES_01_15.md#t06)

| Principle | Model under review |
|---|---|
| Structure | An accessible left-exact localization of a presheaf ∞-category of spaces on a small ∞-category. Use ordinary sheaf descent unless hyperdescent is stated. |
| Symmetry | Autoequivalences and invertible transformations between them form higher spaces of symmetries. |
| Dimension | Truncation of objects, cohomological dimension and homotopy dimension are separate invariants. |
| Classification | Compare by equivalences preserving the ∞-categorical structure. Hypercompletion is a further localization and need not be automatic. |
| Realization | Sheaves of spaces on a topological space give an example. Its 0-truncated objects recover ordinary sheaves of sets. |

**G** Evaluate by mapping spaces out of tests. A point is a geometric morphism from the ∞-topos of spaces. **T** Linearization and a fiber functor require additional data. **Cn** An operator-algebraic realization is extra structure. **Sch** For an effective epimorphism the Čech nerve computes descent by a limit of spaces. A diagram of shape J in an ∞-category is a map from the nerve of J. It carries a homotopy for each composable pair of arrows, a homotopy between these for each triple and so on, and this is its coherence. Stabilization gives spectrum-valued coefficients.

**Check.** On the point site the ∞-topos is spaces. The connected object B C₂ has the same set of components as a point but has loop space C₂. The 0-truncation forgets this distinction. See [ST13](OBJECTS_15_GERBES.md#st13).

**References.** Mac Lane and Moerdijk, *Sheaves in Geometry and Logic*, [Stacks Project, Sites and Sheaves](https://stacks.math.columbia.edu/download/sites.pdf), and Lurie, [Higher Topos Theory](https://arxiv.org/abs/math/0608040), chapters 6 and 7. For a different site with the same descent distinction see [Z08 and Z09](OBJECTS_13_DESCENT.md).
