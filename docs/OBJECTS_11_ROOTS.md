# Coxeter diagrams, roots and integral root data

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W08

**Coxeter and Dynkin diagrams** · O11-008 · MSC2020 20F55 51E24

Coxeter diagram of a finite marked reflection group · [T03](FAMILIES_01_15.md#t03) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Vertices are simple reflections. An edge records product order m ≥ 3 with 3 usually implicit. An absent edge means order two for distinct vertices. |
| Symmetry | Graph automorphisms that keep the edge labels permute the marked generators preserving relations. |
| Dimension | Vertex count gives Coxeter rank. The spherical Coxeter complex has dimension rank minus one in positive rank. |
| Classification | Recover the Coxeter presentation with involutions and relations (st)^m = 1. |
| Realization | Walls of a fundamental chamber supply the generators. See [K14](OBJECTS_01_INCIDENCE.md#k14). |

**G** Maps out of the presentation are tuples of elements with square one satisfying the relations. **T** The diagram supplies a group, with no choice of integral weights. **Cn** The finite group acts by left translation on square-summable functions. **Sch** Chamber adjacency can index diagrams of coefficient spaces.

**Check.** The rank-two edge marked 4 gives a dihedral group of order eight. It records the angle but omits which simple root is shorter.

## W15

**Coxeter and Dynkin diagrams** · O11-008 · MSC2020 17B22 20F55

Dynkin diagram of a finite reduced crystallographic root system · [T03](FAMILIES_01_15.md#t03) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Vertices are simple roots. Bond multiplicities encode products of opposite Cartan entries. Arrows on multiple bonds point to the shorter root. |
| Symmetry | Automorphisms preserve the directed diagram. |
| Dimension | Rank is vertex count. Components correspond to irreducible factors. |
| Classification | The Cartan matrix determines the reduced semisimple root type. Global central quotients require W16. |
| Realization | Replacing bond multiplicities 1,2,3 by Coxeter orders 3,4,6 and dropping arrows gives W08. |

**G** Pair simple roots, as characters, with simple coroots, as cocharacters, to read Cartan entries. **T** The diagram alone omits the allowed lattice of highest weights. **Cn** No analytic group completion is selected. **Sch** A pinning lifts diagram symmetries to automorphisms for a simply connected semisimple group, inducing pullback on representations.

**Check.** B₃ and C₃ have the same Coxeter diagram. Reversing the double bond interchanges their Dynkin types. The D₄ diagram has S₃ symmetry, giving triality for Spin(8).

## W09

**root systems** · O11-009 · MSC2020 17B22 17B05

Finite reduced crystallographic root system · [T23](FAMILIES_16_30.md#t23) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | A finite spanning set of nonzero Euclidean vectors stable under its root reflections with integral Cartan pairings. Only ±α occur on the line of α. |
| Symmetry | Reflections permute the roots. Outer symmetries may remain beyond the Weyl action. |
| Dimension | Rank is the dimension of the span. Root count is separate. |
| Classification | Use root-system isomorphisms preserving the Cartan pairings. |
| Realization | For a complex reductive group, roots are the nonzero weights of a maximal torus on the Lie algebra. |

**G** Characters evaluate on torus points and coroots give one-parameter subgroups. **T** The adjoint representation detects roots but can kill the center. **Cn** The finite root set gives a permutation representation on its square-summable functions. **Sch** Root spaces define a torus grading of the Lie algebra.

**Check.** The six differences e_i−e_j with i ≠ j for three indices span the sum-zero plane. This is A₂ with rank two.

## W16

**root systems** · O11-009 · MSC2020 20G07 17B22

Reduced integral root datum · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Dual free lattices X and Y with a perfect pairing, finitely many roots in X and corresponding coroots in Y pairing to two. The paired reflections preserve the datum and the roots are reduced. |
| Symmetry | The reflection on X sends x to x−⟨x,α∨⟩α. |
| Dimension | Rank of X includes central directions. The span of roots gives semisimple rank. |
| Classification | Over ℂ these data classify connected reductive groups. Choosing a base records a positive system. |
| Realization | For a maximal torus use its characters X and cocharacters Y. |

**G** Pair by composing a cocharacter with a character to obtain a power map. **T** Dominant elements of X label irreducible algebraic representations for the chosen base. **Cn** A bare root datum specifies no Hilbert space realization. **Sch** Weight decompositions of representations respect tensor addition.

**Check.** In dual integer bases SL₂ has simple root 2 and coroot 1. PGL₂ has root 1 and coroot 2. The two have equal Lie type and different centers. See [W12](OBJECTS_11_DUALITY.md#w12).

## W10

**Weyl groups** · O11-010 · MSC2020 20F55 17B22

Weyl group of a complex connected reductive group · [T23](FAMILIES_16_30.md#t23) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | The normalizer of a maximal torus modulo the torus acts faithfully on the character lattice. |
| Symmetry | Simple reflections generate the group. Changing the chamber conjugates the simple system. |
| Dimension | Finite, with discrete dimension zero. Coxeter length depends on the chosen simple system. |
| Classification | Use marked systems for comparisons of length or Bruhat order. |
| Realization | W indexes Borel orbits on G/B, each of complex dimension its length. |

**G** Normalizer representatives differing by torus translation induce the same lattice action. **T** Weight multiplicities in algebraic representations are constant along W-orbits. **Cn** The regular representation has dimension the group order. **Sch** Schubert closures support intersection complexes indexed by W.

**Check.** In A₂ the group is S₃. Its lengths 0,1,1,2,2,3 give six cells, with top dimension three as in [W03](OBJECTS_11_FLAGS.md#w03).

**References.** Bourbaki, *Lie Groups and Lie Algebras*, chapters IV–VI, and Milne, [Reductive Groups](https://www.jmilne.org/math/CourseNotes/RG.pdf). The passage from W16 to W09 loses central and lattice data. W15 additionally uses a choice of simple roots.
