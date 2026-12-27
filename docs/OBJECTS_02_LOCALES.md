# P21–P23 and P25 · Locales, frames and formal spaces

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

P-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## P21

**locales** · O02-021 · MSC2020 18F70 06D22

Locales · [T05](FAMILIES_01_15.md#t05) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | Loc is the opposite of the category of frames of [P22](OBJECTS_02_LOCALES.md#p22). A locale map X → Y specifies inverse image ΩY → ΩX |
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

**Range.** In general a formal space is given by a formal topology, a set S of basic opens with a cover relation a ◁ U. [P25](OBJECTS_02_LOCALES.md#p25) states the axioms, the maps as relations between basic opens, the formal points and the positivity predicate that Sambin’s first definition contains. The table compares formal topologies by their frames of saturated subsets. Where power sets are available this is an equivalence with locales and loses nothing. Without them the saturated subsets need not form a set, and the relations of P25 replace frame maps. Some authors use the name for the space of formal points. Its open sets give back the frame only in the spatial case. Formal spaces of rational homotopy theory and formal schemes are other notions. The table keeps the comparison of frames.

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

## P25

**formal spaces** · O02-023 · MSC2020 18F70 03F65

Formal topologies with maps, points and positivity · [T05](FAMILIES_01_15.md#t05) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | A set S of basic opens and a relation a ◁ U between elements and subsets of S, read as a is covered by U. If a ∈ U then a ◁ U. If a ◁ U and u ◁ V for all u ∈ U then a ◁ V. If a ◁ U and a ◁ V then a ◁ U ↓ V, the set of all c with c ◁ {u} and c ◁ {v} for some u ∈ U and v ∈ V. Maps are the relations defined below |
| Symmetry | Invertible maps. They need not come from permutations of S |
| Dimension | No numerical dimension specified |
| Classification | Two formal topologies are the same if there are mutually inverse maps between them. Where power sets are available this holds exactly when the frames of saturated subsets are isomorphic |
| Realization | A subset is saturated if it contains every a that it covers. The saturated subsets form a frame. Where power sets are available this gives an equivalence with the locales of P21 |

**G** A formal point is a map from the topology on one element ∗ in which ∗ ◁ U only for ∗ ∈ U. That is an inhabited α ⊆ S that meets {a} ↓ {b} for all a, b ∈ α and meets U whenever a ∈ α and a ◁ U. **T** No tensor input. **Cn** Real functions are the maps to the formal topology of rational intervals. Constant ones exist even without formal points. **Sch** Sheaves on the presented locale glue along the covers a ◁ U, with a ◁ {b} as the order on S.

**Maps.** For a relation r between S and T and V ⊆ T let r⁻V be the set of all a with a r b for some b ∈ V. A map S → T is a relation r with four properties. Every a has a ◁ r⁻T. If a r b and a r c then a ◁ r⁻({b} ↓ {c}). If a r b and b ◁ V then a ◁ r⁻V. If a ◁ r⁻{b} then a r b. The identity relates a and b if a ◁ {b}. The composite of r: S → T with s: T → R relates a and c if a ◁ r⁻(s⁻{c}). Maps S → T correspond to frame maps in the other direction, which send a saturated V to the saturation of r⁻V.

**Positivity.** A positivity predicate is a subset Pos of S such that U meets Pos whenever a ∈ Pos and a ◁ U, and such that a ◁ {a} ∩ Pos for every a. A formal topology has at most one. Maps respect it, since a ∈ Pos and a r b give b ∈ Pos by the cover b ◁ {b} ∩ Pos. Sambin’s first definition contains it, which restricts the presented locales to the overt ones, those whose map to the point is open. Maietti and Valentini keep the name formal topology for this version and call S with the cover relation alone a formal cover. With excluded middle every formal topology has one, and a ∈ Pos means that ∅ does not cover a. Positive topologies have a relation between elements and subsets in its place, which is additional structure even then.

**Evidence.** See Sambin, *Intuitionistic formal spaces* (1987), Coquand, Sambin, Smith and Valentini, *Inductively generated formal topologies* (2003), Maietti and Valentini, *A structural investigation on formal topology* (2004), and Ciraulo and Sambin, *Embedding locales and formal topologies into positive topologies* (2018). An earlier use of the name is Fourman and Grayson, *Formal spaces* (1982). The inverse of the correspondence of maps sends a frame map φ to the relation with a r b if a lies in φ of the saturation of {b}.

**Loss.** The formal points forget every cover relation that no point detects. Let S be the regular open subsets of ℝ, with a ◁ U if a lies in the interior of the closure of the union of U. There is no formal point, and ℝ is not covered by ∅.

**Check.** On S = {a,b,c} let x ◁ U if x ∈ U or U has at least two elements. The first two laws hold. The saturated subsets ∅, {a}, {b}, {c}, S form a lattice that is not distributive, and the third law fails, since a ◁ {a} and a ◁ {b,c}, while {a} ↓ {b,c} is empty and does not cover a.
