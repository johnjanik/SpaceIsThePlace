# X01 · Sites of tests and descent

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Claude, 2026-12-24. Human review pending. Lean unassessed.

A presheaf on a category 𝒞 with values in 𝒱 is a functor from the opposite of 𝒞 to 𝒱. Limits in ∞-categories are homotopy limits. If the tests form a proper class, a size bound is fixed as in [DC07](OBJECTS_16_CONDENSED.md#dc07).

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX40

**test spaces** · X01-006 · MSC2020 18F10 18F20 18A25 18N60

General sites of test objects, functors of points and sheaves · [T33](FAMILIES_31_45.md#t33) · [T45](FAMILIES_31_45.md#t45) · [T34](FAMILIES_31_45.md#t34)

| Principle | Supplemental review |
|---|---|
| Structure | 𝒞 is a category or ∞-category of test objects with a Grothendieck topology. A sieve on T is a class of arrows into T that is closed under precomposition. Some sieves are called covering: the sieve of all arrows covers, pullbacks of covering sieves cover, and a sieve covers T if its pullbacks along all arrows of one covering sieve do. An object X has the functor of points h_X(T) = Hom(T,X), or the mapping space Map(T,X) for an ∞-category |
| Symmetry | By the Yoneda lemma maps h_X → F are the elements of F(X). So the natural automorphisms of h_X are the automorphisms of X |
| Dimension | None is attached to a site. What tests detect depends on the choice: dual numbers see tangent vectors, field-valued points do not |
| Classification | X and Y are isomorphic exactly if h_X and h_Y are, naturally in T. Bijections h_X(T) ≅ h_Y(T) for every T that ignore restriction prove nothing, see Loss |
| Realization | A presheaf F with values in a category with limits is a sheaf if F(T) is the limit of F over every covering sieve of T. For a covering family with fiber products this is the limit over its Čech nerve, the iterated fiber products of the family, and for sets the equalizer over double overlaps |

**G** F is representable if F ≅ h_X for some X. The topology is subcanonical if every h_X is a sheaf, and then sheaves contain 𝒞 as a full subcategory. Otherwise one replaces h_X by its sheafification. **T** Tensor functors can take the place of maps. For the geometric stacks of Lurie a map T → X is the same as a symmetric monoidal functor from quasi-coherent sheaves on X to those on T that preserves colimits, connective and flat objects. **Cn** Compact Hausdorff spaces T test a unital C*-algebra A by unital ∗-homomorphisms A → C(T). For A = M₂(ℂ) there are none with T nonempty, so such tests see only the commutative part of the theory. **Sch** Coefficients select covers for which they descend, see [DC21](OBJECTS_16_OPERATIONS.md#dc21). A hypercover may refine each stage of a Čech nerve by a further cover. For values in spaces the condition for all hypercovers is stronger than the one for covers, see [ST17](OBJECTS_15_TOPOI.md#st17).

| Tests | Covers | Every h_X a sheaf | Review |
|---|---|---|---|
| Affine schemes over a base | Zariski, étale, fppf or fpqc covers | yes | [PR04](CLASSIFIERS_05_TESTS.md#pr04), [PR10](CLASSIFIERS_05_DESCENT.md#pr10) |
| Open subsets of a space X, with inclusions | open covers | yes | [ST15](OBJECTS_15_TOPOI.md#st15) |
| Open subsets of all ℝⁿ, with smooth maps | open covers | yes | [L07](OBJECTS_04_SMOOTH.md#l07) |
| Profinite sets below a bound | finite jointly surjective families | yes | [DC07](OBJECTS_16_CONDENSED.md#dc07) |
| Perfectoid spaces of characteristic p | v-covers | yes | [Z08](OBJECTS_13_DESCENT.md#z08) |
| Banach rings, with arrows reversed | arc-covers | no | [DC12](OBJECTS_16_ANALYTIC.md#dc12) |
| Simplicial commutative rings, with arrows reversed | étale covers | yes | [DC02](OBJECTS_16_DERIVED.md#dc02) |
| Connective E∞-rings, with arrows reversed | étale covers | yes | [DC04](OBJECTS_16_SPECTRAL.md#dc04) |
| Analytic rings, with arrows reversed | covers for which complete modules descend | yes | [DC20](OBJECTS_16_ANALYTIC.md#dc20) |

**Diagonals and atlases.** Let 𝒞 have finite products and fiber products. A map F → G of sheaves is representable if F ×_G h_T is representable for every test T → G. The diagonal F → F × F is representable exactly if every map h_T → F is. If a property P of maps of tests is stable under base change and local on the target, a representable map has P if all its base changes to tests do. An atlas of F is a family of representable maps h_U → F with P that covers F. For algebraic stacks this is read with algebraic spaces as representing objects, see [ST05](OBJECTS_15_ALGEBRAIC.md#st05), and for higher stacks with stacks of lower level, see [DC02](OBJECTS_16_DERIVED.md#dc02). A stack is recorded by its site, topology, representable objects, diagonal and atlas.

**Fewer tests.** Let 𝒞₀ be a full subcategory such that every object of 𝒞 is covered by objects of 𝒞₀, with the induced topology. Then restriction to 𝒞₀ is an equivalence for sheaves of sets. So affine schemes suffice for schemes. For sheaves of spaces one needs more, for example that the iterated fiber products of these covers lie in 𝒞₀. For hypersheaves nothing more is needed. On a small category topologies correspond to the left exact localizations of set-valued presheaves. Presheaves of spaces have further ones, such as the localization to hypersheaves.

**Evidence.** Definition. *Théorie des topos et cohomologie étale des schémas* (SGA 4, 1972), exposés II and III, and Mac Lane and Moerdijk, *Sheaves in Geometry and Logic* (1992), chapter III. For subcategories see Johnstone, *Sketches of an Elephant* (2002), Theorem C2.2.3, for hypersheaves on a site Aoki, [Tensor triangular geometry of filtered objects and sheaves](https://arxiv.org/abs/2001.00319) (2023), appendix, and on a topological space Dyckerhoff, Heine and Schneider, [Hypersheaves and bases](https://arxiv.org/abs/2506.14007) (2025). For sheaves of spaces see Lurie, [Higher Topos Theory](https://arxiv.org/abs/math/0608040) (2009), chapter 6, and for tensor functors his *Spectral Algebraic Geometry*, chapter 9.

**Loss.** The category of sheaves forgets the site, since schemes and affine schemes have the same Zariski sheaves of sets. A collection of tests that covers too little loses information: field-valued points miss nilpotents. Counting points loses X too. For every space T there are as many continuous maps T → ℝ as T → ℝ², because the set of maps to ℝ is infinite for nonempty T and has the size of its square. Only naturality in T separates ℝ from ℝ².

**Check.** Let 𝒞 be the finite sets with finite jointly surjective families as covers. The empty family covers ∅, so F(∅) is a point, and the points of S cover S, so F(S) = F(∗)^S. Hence sheaves of sets are the functors S ↦ Maps(S,X) for arbitrary sets X, and such a sheaf is representable exactly if X is finite. The presheaf of constant maps S → {0,1} is no sheaf: on two points it has two sections, and gluing asks for four.
