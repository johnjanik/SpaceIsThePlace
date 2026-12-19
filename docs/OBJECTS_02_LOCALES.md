# P21–P23 · Locales, frames and formal spaces

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

P-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## P21

**locales** · O02-021 · MSC2020 18F70 06D22

Locales · [T05](FAMILIES_01_15.md#t05) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | Loc is the opposite of the category of frames. A locale map X → Y specifies inverse image ΩY → ΩX |
| Symmetry | Invertible locale maps dualize to frame automorphisms |
| Dimension | No point-set dimension inferred |
| Classification | Isomorphism is equivalent to isomorphism of frames. A locale is spatial when points distinguish its opens |
| Realization | A space yields its locale of opens. Taking points afterwards gives its sobrification |

**G** A point 1 → X corresponds to a frame map ΩX → 2. **T** Reconstruction from tensor coefficients needs a chosen category. **Cn** Point evaluations may omit information on nonspatial locales. **Sch** Localic sheaves use covers by joins.

**Check.** An indiscrete pair and a singleton have isomorphic two-element frames. Passing to locales loses the multiplicity of indistinguishable points. The sober-space restriction in [P08](OBJECTS_02_ORDER.md#p08) rules this out.

## P22

**frames** · O02-022 · MSC2020 06D22 18F70

Frames · [T05](FAMILIES_01_15.md#t05) · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | Complete lattices with finite meets distributing over arbitrary joins. Maps preserve arbitrary joins and finite meets, including empty operations |
| Symmetry | Frame automorphisms |
| Dimension | Order height is separate from topological dimension |
| Classification | Frame isomorphism is equivalent to order isomorphism since extrema are determined by order |
| Realization | The frame of opens has unions for joins and interiors of intersections for arbitrary meets |

**G** A map to 2 corresponds to a completely prime filter. **T** No tensor category stipulated. **Cn** A projection algebra of clopens need not capture all opens. **Sch** Subterminal sheaves on a space recover its frame.

**Check.** In ℝ the opens (−1/n,1/n) for n ≥ 1 have intersection {0} but meet ∅. Finite meets are literal intersections. This separates the frame law from the Alexandrov condition.

## P23

**formal spaces** · O02-023 · MSC2020 18F70 03F65

Formal covers and formal points · [T05](FAMILIES_01_15.md#t05) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | Use a set B of basic opens and a cover a ◁ U. Work with a frame presentation where saturation j(U)={a ∈ B such that a ◁ U} is a closure operator whose fixed sets form a frame under intersections and saturated unions. Maps here are opposite frame maps on saturations |
| Symmetry | Frame automorphisms need not preserve a named basis |
| Dimension | No numerical dimension specified |
| Classification | Compare presentations by their presented frames. Formal points mean completely prime filters of this frame. Additional positivity data in positive formal topologies are outside this comparison |
| Realization | The formal point space has basic opens consisting of filters containing j({a}). Recovering the entire locale requires spatiality |

**G** A formal point tests a cover by meeting its covering family whenever it contains the covered basic open. **T** No tensor input. **Cn** Pointwise functions see only the point space. **Sch** Presented covers specify gluing on the localic site.

**Check.** Take a basis B of a classical space and let a ◁ U mean a is contained in the union of U. Saturation collects all basic opens inside that union. Sending a saturated set to its union identifies the frame with all opens. Changing basis need not change the frame.

**Evidence and convention.** See Johnstone, *Stone Spaces*, Ch. II, and Sambin’s [introduction to formal topology](https://www.math.unipd.it/~sambin/maths-formaltopology-introduction.html). P23 separates the cover presentation from its formal points. The frame-level convention does not claim a constructive equivalence with all versions of formal topology.
