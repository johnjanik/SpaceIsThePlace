# Q05 · Locales, topoi and descent

[Coverage](COVERAGE_MATRIX.md#points-and-representations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The test can return a truth value, a stalk functor, a groupoid or a space. Keep the output type when following a comparison. In particular, asking whether points detect isomorphisms differs from asking whether they recover every morphism.

The first MSC2020 code is primary. G treats test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## PR07

**Locale — Frame; points may not suffice** · Q05-004 · MSC2020 06D22

Point of a locale with frame L · [T05](FAMILIES_01_15.md#t05) · [T02](FAMILIES_01_15.md#t02)

| Principle | Point or representation |
|---|---|
| Structure | The frame stores opens and their operations, see [P22](OBJECTS_02_LOCALES.md#p22) |
| Symmetry | Frame isomorphisms transport points |
| Dimension | No dimension follows from two truth values |
| Classification | A frame map L → 2 preserves finite meets and arbitrary joins |
| Realization | The inverse image of true is a completely prime filter |

**G** Reverse the frame arrow to obtain a locale point. **T** No tensor target required. **Cn** A character needs additional algebra. **Sch** Localic sheaves use covers by joins.

**Probe.** Evaluate each open at every point. The resulting map into subsets of the point set is injective exactly for a spatial locale.

**Loss.** Without spatiality distinct opens can have identical point evaluations. The regular open subsets of ℝ, those U equal to the interior of their closure, form a nontrivial complete Boolean algebra and hence a frame without points: a point p of a Boolean frame gives an atom, the complement of the join of all x with p(x) = 0, and every nonempty regular open set contains a smaller nonempty one. So every open has the empty evaluation. The same frame appears in [P25](OBJECTS_02_LOCALES.md#p25).

**Check.** In the chain 0 < u < 1 either truth value for u gives a frame map. These two tests separate the three opens.

## PR08

**Topos — Geometric morphism from a point topos, where available** · Q05-005 · MSC2020 18F10 18B25

Point of a Grothendieck topos E · [T33](FAMILIES_31_45.md#t33)

| Principle | Point or representation |
|---|---|
| Structure | Take a geometric morphism Set → E as defined in [ST16](OBJECTS_15_TOPOI.md#st16) |
| Symmetry | Compare points by isomorphism of geometric morphisms |
| Dimension | Cohomological bounds need coefficients |
| Classification | The inverse image E → Set preserves finite limits and has a right adjoint |
| Realization | On sheaves of a space a point yields a stalk functor |

**G** The geometric arrow and the inverse image run in opposite directions. **T** A set-valued stalk needs enrichment for Tannakian use. **Cn** No canonical state results. **Sch** Check conservativity for the chosen family.

**Probe.** A family gives enough points if its inverse images jointly detect isomorphisms.

**Loss.** One stalk can miss changes elsewhere. Even enough points need not retain gluing in an unstructured list of fibers. Sheaves on the locale of regular open subsets of ℝ in [PR07](CLASSIFIERS_05_DESCENT.md#pr07) form a nondegenerate Grothendieck topos without points, since the points of the topos of sheaves on a locale are the points of the locale. There no family of stalks detects isomorphisms.

**Check.** On a discrete pair the inclusion of the first singleton into the whole space gives a map of subterminal sheaves invertible at the first stalk only.

## PR09

**Groupoid; stack — Object and invertible arrows; test-space objects with descent and automorphisms** · Q05-006 · MSC2020 18B40

Object of a small groupoid H · [T32](FAMILIES_31_45.md#t32)

| Principle | Point or representation |
|---|---|
| Structure | Keep objects and all invertible arrows, as in [ST01](OBJECTS_15_GROUPOIDS.md#st01) |
| Symmetry | Loops at x form Aut(x) |
| Dimension | Isotropy size is separate from dimension |
| Classification | Functors from the terminal groupoid and natural transformations recover H |
| Realization | Components give isomorphism classes |

**G** Evaluate at the sole object. **T** Representations restrict to isotropy. **Cn** Groupoid algebras need a construction. **Sch** The nerve retains loops.

**Probe.** Compare chosen objects by arrows, retaining their full set.

**Loss.** Components discard automorphisms.

**Check.** The one-object groupoids for the trivial group and C₂ have one component each and different loop groups.

## PR10

**Groupoid; stack — Object and invertible arrows; test-space objects with descent and automorphisms** · Q05-006 · MSC2020 14D23 18F20

Stack in groupoids on a site · [T32](FAMILIES_31_45.md#t32)

| Principle | Point or representation |
|---|---|
| Structure | Use pullbacks and effective descent for objects and arrows |
| Symmetry | Automorphisms form a sheaf over the test |
| Dimension | Stack dimension needs geometric hypotheses |
| Classification | For a group scheme G use the fppf stack BG of locally trivial G-torsors, see [ST21](OBJECTS_15_ALGEBRAIC.md#st21) for smooth affine G |
| Realization | Pullback changes the base of a torsor |

**G** Evaluate on T. **T** Representations give associated bundles. **Cn** A quotient algebra needs more choices. **Sch** Descent identifies compatible local data.

**Probe.** Keep the groupoid BG(T) with equivariant isomorphisms.

**Loss.** Isomorphism classes alone can lose both stabilizers and gluing data.

**Check.** For G = Gₘ on the projective line, the frame torsors of O and O(1) are locally isomorphic and globally distinct.

## PR11

**Higher stack — Objects with higher morphisms** · Q05-007 · MSC2020 18N60 55P20

Space-valued higher stack F · [T34](FAMILIES_31_45.md#t34) · [T33](FAMILIES_31_45.md#t33) · [T06](FAMILIES_01_15.md#t06)

| Principle | Point or representation |
|---|---|
| Structure | Specify a site and descent convention |
| Symmetry | Paths identify objects and higher paths identify identifications |
| Dimension | Truncation level measures homotopy |
| Classification | Use equivalences of mapping spaces that are natural in the test |
| Realization | Evaluate a representable test via Yoneda |

**G** Use Map(yT,F) with sheafified representable yT. **T** Monoidal coefficients need a separate choice. **Cn** There is no preferred operator. **Sch** State separately if hyperdescent is required.

**Probe.** Keep F(T) as a space including its based higher homotopy groups.

**Loss.** Even the fundamental groupoid can miss a higher symmetry.

**Check.** On the one-point site with trivial topology, K(ℤ,2) and a point have equivalent fundamental groupoids. Their second homotopy groups differ.

### Reading

See [topoi](OBJECTS_15_TOPOI.md), [groupoids](OBJECTS_15_GROUPOIDS.md), [higher classifying stacks](OBJECTS_15_GERBES.md) and the Stacks Project on [torsors and quotient stacks](https://stacks.math.columbia.edu/download/examples-stacks.pdf).
