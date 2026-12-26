# P08–P10 and P24 · Sobriety and order topologies

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

P-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## P08

**sober and spectral spaces** · O02-008 · MSC2020 54D10 18F70

Sober spaces · [T04](FAMILIES_01_15.md#t04) · [T05](FAMILIES_01_15.md#t05)

| Principle | Model under review |
|---|---|
| Structure | Each nonempty irreducible closed subset is the closure of exactly one point. Arrows are continuous |
| Symmetry | Homeomorphisms preserve generic points |
| Dimension | Chains of irreducible closed subsets give a Krull convention |
| Classification | The natural map to the point space of the frame of opens is a homeomorphism |
| Realization | Sobrification adjoins missing generic points and identifies indistinguishable points |

**G** Frame maps from opens to the two-element frame recover points. **T** No tensor input. **Cn** Sobriety does not guarantee separating continuous scalar functions. **Sch** The localic sheaf topos retains the frame.

**Check.** In an infinite cofinite space the whole space is irreducible and closed but every point closure is a singleton. Thus even T₁ need not imply sober. The real line is Hausdorff and sober but fails quasi-compactness in P24.

## P24

**sober and spectral spaces** · O02-008 · MSC2020 54A05 14A15

Spectral spaces and spectral maps · [T04](FAMILIES_01_15.md#t04) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Quasi-compact spaces that are sober in the sense of [P08](OBJECTS_02_ORDER.md#p08), with a basis of quasi-compact opens stable under finite intersections. Spectral maps are continuous and pull quasi-compact opens back to quasi-compact opens |
| Symmetry | Homeomorphisms |
| Dimension | Krull dimension via strict irreducible closed chains |
| Classification | The bounded distributive lattice of quasi-compact opens recovers the space by prime spectrum in classical mathematics |
| Realization | A ring map induces a spectral map of prime spectra in reverse, since basic opens pull back to basic opens |

**G** Maps to S01 are spectral exactly for quasi-compact opens. **T** No tensor reconstruction assumed. **Cn** A prime spectrum can be non-Hausdorff. **Sch** Finite covers on the quasi-compact basis suffice for sheaf descent.

**Check.** In a Cantor space remove one point. The open complement is not compact because the point is not isolated and compact subsets are closed. Its characteristic map to S01 is continuous but not spectral.

## P09

**Alexandrov topologies** · O02-009 · MSC2020 54F05 06A06

Alexandrov spaces · [T02](FAMILIES_01_15.md#t02) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Arbitrary intersections of opens are open. Use continuous maps |
| Symmetry | Preorder automorphisms |
| Dimension | Height of the quotient order is a separate datum |
| Classification | Equivalent to preorders with monotone maps using x ≤ y iff x belongs to the closure of {y} |
| Realization | Open sets are upper sets. The T₀ subcategory corresponds to posets |

**G** The smallest open around x is ↑x. **T** No representation input. **Cn** Comparable points have identical scalar values for continuous functions. **Sch** A sheaf restricts to a covariant diagram on minimal neighborhoods indexed by ≤, with maps from a point to its generizations.

**Check.** If x ≤ y then ↑y lies in ↑x, giving restriction from x to y. On ℝ the opens (−1/n,1/n) intersect in a nonopen singleton. Alexandrov curvature is a separate notion.

## P10

**Scott topology** · O02-010 · MSC2020 06B35 54F05

Scott topology on dcpos · [T02](FAMILIES_01_15.md#t02) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Use directed-complete posets and monotone maps preserving nonempty directed suprema. Scott opens are upper sets meeting every nonempty directed set whose supremum they contain |
| Symmetry | Order automorphisms |
| Dimension | No numerical dimension implied |
| Classification | Scott specialization recovers the order since the complement of ↓y is Scott open |
| Realization | Identity from upper Alexandrov topology to Scott topology is continuous |

**G** Directed approximations test openness. **T** No tensor data fixed. **Cn** Scott-continuous scalar maps to Hausdorff targets identify comparable elements. **Sch** Scott opens define a sheaf site.

**Check.** On subsets of ℕ ordered by inclusion, sets containing a fixed finite subset form Scott opens. The singleton containing ℕ is upper but fails the directed finite-subset test. See [K20](OBJECTS_01_ORDER.md#k20).

**Evidence.** See Gierz et al., *Continuous Lattices and Domains*, Ch. II, and the [Stacks Project on spectral spaces](https://stacks.math.columbia.edu/tag/08YF). Johnstone, *Stone Spaces*, Ch. II, treats sober spaces and recovers a spectral space from its lattice of quasi-compact opens, as P24 states. P08 and P24 share O02-008 because their hypotheses and morphisms differ.

