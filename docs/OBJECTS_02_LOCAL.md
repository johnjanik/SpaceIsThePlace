# P11–P14 · Local separation and sheaves

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

P-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## P11

**locally Hausdorff spaces** · O02-011 · MSC2020 54D10 54B05

Locally Hausdorff spaces · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Every point lies in an open Hausdorff neighborhood. Use continuous maps |
| Symmetry | Homeomorphisms carry Hausdorff charts to Hausdorff charts |
| Dimension | Charts need not have a common dimension |
| Classification | This is equivalent to admitting a cover by Hausdorff open subspaces |
| Realization | Gluing Hausdorff charts along open subsets can lose global separation |

**G** Open inclusions probe the condition. **T** No tensor input chosen. **Cn** Local functions may fail to extend globally. **Sch** Sheaf descent tests compatibility on chart overlaps.

**Check.** Given different x and y, choose a Hausdorff chart at y. If it contains x, remove x inside the chart. This always gives an open around y missing x, proving T₁. P13 disproves the converse implication from local to global Hausdorffness.

## P12

**Sierpiński space** · O02-012 · MSC2020 54D10 54B30

Open-subset classifier on the S01 model · [T04](FAMILIES_01_15.md#t04) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | Use the pair Σ={0,1} with {1} the only proper nonempty open. Review the natural correspondence between continuous maps to Σ and opens |
| Symmetry | The point 1 is fixed by every homeomorphism |
| Dimension | Two points, specialization chain length one |
| Classification | The represented contravariant functor is X ↦ opens of X. This classifies open subspaces, not arbitrary subobjects of Top |
| Realization | Identify 1 with the nonzero orbit in [S01](FOUNDATIONS.md). An open U yields its indicator χᵤ |

**G** Pullback along f gives χᵤ composed with f. **T** No tensor reconstruction input. **Cn** Every continuous complex function on Σ is constant. **Sch** Opens of X correspond to subterminal sheaves on X.

**Check.** On ℝ the indicator of (0,1) into Σ is continuous. Exchanging the two target labels gives a discontinuous map since the complement is not open.

## P13

**line with two origins** · O02-013 · MSC2020 54B17 54D10

Real line with two origins · [T04](FAMILIES_01_15.md#t04) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Glue two copies of ℝ by identity off zero. Give the result the quotient topology and use continuous maps |
| Symmetry | Swapping the origins fixes the punctured line |
| Dimension | Locally Euclidean of real dimension one |
| Classification | Topological isomorphism preserves the unique inseparable pair |
| Realization | The projection to ℝ is a local homeomorphism identifying both origins |

**G** Two local sections agree on the punctured line and differ at zero. **T** No tensor data chosen. **Cn** Continuous scalar functions cannot distinguish the origins. **Sch** The sheaf of sections has two germs over zero.

**Check.** Both charts are open copies of ℝ. Any neighborhoods of the two origins share nonzero points. Under T08’s Hausdorff convention the glued space falls outside that manifold category.

## P14

**étalé spaces of sheaves** · O02-014 · MSC2020 54B40 18F20

Étalé spaces over a fixed topological base X · [T04](FAMILIES_01_15.md#t04) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | Local homeomorphisms E → X with maps over X, without a surjectivity assumption |
| Symmetry | Automorphisms over X correspond to sheaf automorphisms |
| Dimension | Local chart dimension is inherited wherever X has one |
| Classification | Equivalent to sheaves of sets on X via sections and the space of germs |
| Realization | The fiber over x identifies with the stalk. Basic opens in the germ space are images of sections |

**G** Maps from opens over X recover sections. **T** Locally constant finite-dimensional coefficients would add tensor data. **Cn** Global functions alone can lose stalk distinctions. **Sch** Restriction and gluing implement descent.

**Check.** The doubled-origin projection has fiber size two at zero and one elsewhere. It is étalé but is not a covering map since no neighborhood of zero is evenly covered.

**Evidence.** See Mac Lane–Moerdijk, *Sheaves in Geometry and Logic*, Ch. II, and the [manuscript on quotients and points](SpaceIsThePlace.tex). The local Hausdorff and doubled-origin conclusions follow from the chart arguments above.
