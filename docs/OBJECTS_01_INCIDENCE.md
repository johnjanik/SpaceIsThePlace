# K10–K16 · Orders, incidence and fans

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript inventory](SpaceIsThePlace.tex) · Draft definitions and comparisons, 2026-12-19. Human review pending. Lean unassessed.

K-IDs identify models. O-IDs preserve manuscript mentions. Family links give context. The first MSC2020 code is primary. Dimensions use the stated convention. G denotes test objects, T tensor reconstruction, Cn operator or function data and Sch categorical coefficients. A missing ingredient limits that comparison to the stated scope.

## K10

**posets** · O01-010 · MSC2020 06A06 18B35

Partially ordered sets · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | Reflexive, antisymmetric, transitive relations with monotone maps |
| Symmetry | Order automorphisms |
| Dimension | Height counts strict steps, not order dimension |
| Classification | A bijective monotone map must also reflect order to be an isomorphism |
| Realization | View a poset as a thin category. Its nerve has weak chains as simplices in [K07](OBJECTS_01_CELLS.md#k07) |

**G** Maps from a two-element chain probe comparison. **T** No tensor category chosen. **Cn** Finite incidence algebras require coefficients. **Sch** Poset diagrams describe systems of coefficients.

**Check.** A bijection from a two-element antichain to a two-element chain is monotone but its inverse fails. For a nonempty poset, height is the supremum of the degrees of nondegenerate nerve simplices, possibly infinite.

## K11

**matroids** · O01-011 · MSC2020 05B35

Finite matroids · [T03](FAMILIES_01_15.md#t03) · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | Finite ground set with hereditary independent subsets including ∅ and satisfying augmentation. Use isomorphisms |
| Symmetry | Permutations preserving independence |
| Dimension | Rank equals basis cardinality |
| Classification | Rank functions on all subsets up to relabelling determine the matroid |
| Realization | Independent sets form a complex of dimension rank minus one on nonloop elements |

**G** Restrictions to subsets test rank. **T** Linear representations require a field and may fail to exist. **Cn** No canonical operator model chosen. **Sch** Face diagrams on the independence complex omit loops.

**Check.** U₂,₃ has the triangle boundary as independence complex. Adding a loop leaves that complex unchanged and increases ground-set size.

## K12

**quivers** · O01-012 · MSC2020 18A10 16G20

Finite quivers · [T03](FAMILIES_01_15.md#t03) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Vertices and arrows with source and target maps. Morphisms commute with both maps. Loops and parallel arrows allowed |
| Symmetry | Compatible vertex and arrow permutations |
| Dimension | Separate vertex and arrow counts from the dimension vector of a representation |
| Classification | Isomorphism preserves arrow multiplicities for every ordered vertex pair |
| Realization | Path category is free on the quiver. A representation over k is a functor to k-vector spaces |

**G** Vertex and one-arrow probes recover the two underlying sets. **T** A representation category alone supplies no specified neutral fiber functor. **Cn** Path operators need Hilbert spaces. **Sch** Diagrams in a coefficient category assign maps to arrows.

**Check.** Two parallel arrows and a single arrow have the same simple underlying graph. Scalar representations of the former specify two linear maps.

## K13

**incidence geometries** · O01-013 · MSC2020 51E30 05B30

Finite point-line incidence structures · [T03](FAMILIES_01_15.md#t03) · [T15](FAMILIES_01_15.md#t15)

| Principle | Model under review |
|---|---|
| Structure | Finite point and line sets with incidence relation. Use type-preserving incidence isomorphisms |
| Symmetry | Separate permutations of the two types preserving incidence |
| Dimension | Two types, no ambient geometric dimension implied |
| Classification | Incidence matrices modulo independent row and column permutations |
| Realization | The bipartite Levi graph with named colors retains both types |

**G** One incident pair probes the relation. **T** No tensor data specified. **Cn** The matrix maps line functions to point functions. **Sch** Incidence diagrams admit coefficients.

**Check.** A single line through three points and its dual have the same uncolored star graph. Keeping colors distinguishes them.

## K14

**Coxeter complexes** · O01-014 · MSC2020 51E24 20F55

Coxeter complexes · [T03](FAMILIES_01_15.md#t03) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | For a Coxeter system (W,S) of finite positive rank, take cosets wWⱼ of standard parabolics for J ⊆ S ordered by reverse inclusion. W is the empty face. Use type-preserving simplicial isomorphisms |
| Symmetry | W acts by left multiplication, simply transitively on chambers |
| Dimension | Simplicial dimension card(S)−1 |
| Classification | Retain types and face incidences up to compatible bijections |
| Realization | Chambers w and ws share a panel of cotype s. This gives K15 |

**G** Cosets test residues of faces. **T** The reflection representation is extra linear data. **Cn** Simple reflections permute the chamber basis of ℓ²(W). **Sch** Face diagrams store local coefficients.

**Check.** Type A₂ has W=S₃ and two generators. Six chambers each have two adjacent chambers, making the hexagon.

## K15

**chamber systems** · O01-015 · MSC2020 51E24

Typed chamber systems · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | A nonempty chamber set with one equivalence relation per type in a finite set I. Maps preserve each relation |
| Symmetry | Permutations preserving the named relations in both directions |
| Dimension | Rank card(I), distinct from a simplicial dimension |
| Classification | Isomorphisms identify all typed panels, the equivalence classes |
| Realization | Convert each panel to a colored clique on its chambers |

**G** Pairs of chambers test typed adjacency. **T** Tensor comparison needs a representation category. **Cn** Finite panels give averaging operators on chamber functions. **Sch** Panel diagrams carry coefficients.

**Check.** A three-chamber panel is allowed. It cannot occur in K14 where every panel has two chambers. Building axioms would impose further conditions.

## K16

**fans of cones** · O01-016 · MSC2020 14M25

Rational polyhedral fans · [T03](FAMILIES_01_15.md#t03) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Finite collections of strongly convex rational polyhedral cones in a realified lattice, closed under faces, with intersections common faces. Lattice maps must send each cone into a target cone |
| Symmetry | Lattice automorphisms permuting cones |
| Dimension | Maximum cone dimension for a nonempty fan, distinct from ambient lattice rank |
| Classification | Lattice isomorphism carrying one fan onto the other |
| Realization | Over a field glue affine toric charts from dual cone monoids using the dual lattice |

**G** Torus one-parameter subgroups correspond to lattice vectors. **T** Characters of the split torus form the dual lattice. **Cn** No operator completion chosen. **Sch** Face inclusions control chart restrictions.

**Check.** The zero cone alone in rank two gives the two-dimensional torus. The fan has maximum cone dimension zero. Subdivision can change the toric variety even with unchanged support.

**Evidence.** See Oxley, *Matroid Theory*, §1.1, Assem–Simson–Skowroński, *Elements of the Representation Theory of Associative Algebras* I, Ch. II, [Chambers and the Coxeter complex](https://www.maths.usyd.edu.au/u/gaston/buildingsI.pdf), and Cox–Little–Schenck, *Toric Varieties*, §§3.1–3.3. The Levi graph and nerve comparisons follow directly from the indicated constructions.
