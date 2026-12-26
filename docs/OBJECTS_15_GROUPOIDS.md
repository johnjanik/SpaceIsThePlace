# Groupoids, Lie groupoids and differentiable stacks

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ST-IDs distinguish models of O15 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## ST01

**Groupoids** · O15-001 · MSC2020 18B40 55U10

Small groupoid · [T32](FAMILIES_31_45.md#t32) · [T06](FAMILIES_01_15.md#t06)

| Principle | Model under review |
|---|---|
| Structure | A small category in which every arrow is invertible. Composition and identities are part of the structure. |
| Symmetry | The loops at x form Aut(x). An arrow x → y identifies the two automorphism groups by conjugation. |
| Dimension | The nerve is a homotopy 1-type. Its connected components and fundamental groups have separate roles. |
| Classification | Up to equivalence choose one representative per component and retain its automorphism group up to isomorphism. |
| Realization | Geometric realization of the nerve gives a classifying space. |

**G** A functor from the terminal groupoid picks an object. Natural isomorphisms between two such functors are the arrows between the chosen objects, loops included. **T** A representation assigns vector spaces to objects and invertible linear maps to arrows. **Cn** Finite groupoids admit convolution of complex functions on arrows using counting measure. **Sch** Functors to a coefficient category encode transport along arrows.

**Check.** The pair groupoid on two points is equivalent to the terminal groupoid. Its convolution algebra is the two-by-two matrix algebra, Morita equivalent to the scalars. A one-object groupoid with group C₂ also has one orbit but has nontrivial fundamental group.

## ST02

**Lie groupoids** · O15-002 · MSC2020 58H05 22A22

Lie groupoid of smooth manifolds · [T32](FAMILIES_31_45.md#t32) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Use smooth arrow and object manifolds with source and target submersions, smooth composition, units and inversion. |
| Symmetry | The isotropy group at an object is a Lie group. The tangent spaces along source fibers at the units form the Lie algebroid. |
| Dimension | For constant dimensions write d₀ and d₁ for object and arrow dimensions. The source fiber dimension is d₁−d₀. |
| Classification | Distinguish isomorphism of Lie groupoids from Morita equivalence of presentations. |
| Realization | A surjective submersion U → M gives the Čech groupoid U ×_M U ⇉ U. |

**G** Smooth maps into the object manifold select local objects and maps into the arrows supply changes of lift. **T** Representations are vector bundles with compatible transport over the arrows. **Cn** A smooth Haar system on a Hausdorff Lie groupoid supports convolution on compactly supported functions. [NQ30](OBJECTS_19_DYNAMICS.md#nq30) defines the C∗-completions, also for groupoids that are not Hausdorff. **Sch** Equivariant vector bundles on the Čech presentation descend to M.

**Check.** For U = M × ℝ the arrows are M × ℝ². The groupoid presents M, although its object manifold has one extra dimension.

## ST03

**action groupoids** · O15-003 · MSC2020 22A22 46L55

Smooth action groupoid G ⋉ M · [T32](FAMILIES_31_45.md#t32) · [T23](FAMILIES_16_30.md#t23) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | A group G acts on M by a map G × M → M with ex = x and (hg)x = h(gx), which is smooth, continuous or algebraic when G and M are. The action is free when every stabilizer is trivial and proper when (g,x) ↦ (gx,x) is a proper map. Arrows (g,x) go from x to gx. Compose (h,gx) after (g,x) to obtain (hg,x). |
| Symmetry | The isotropy at x is G_x. Its conjugacy class is constant along an orbit. |
| Dimension | The arrow dimension is dim G + dim M. The orbit dimension is dim G − dim G_x. |
| Classification | An equivariant diffeomorphism induces an isomorphism of the corresponding presentations for fixed G. |
| Realization | Passing to the orbit set forgets isotropy. Compare the scaling and irrational rotation models [S02 and R02](FOUNDATIONS.md). |

**G** A smooth test can record both x and a group-valued change of representative. **T** The stabilizer acts on the fiber of every equivariant vector bundle. **Cn** For a Lie group G acting smoothly on M the full transformation groupoid C∗-algebra of [NQ30](OBJECTS_19_DYNAMICS.md#nq30) identifies with the full crossed product of C₀(M) by G. **Sch** An equivariant sheaf carries an isomorphism between its two pullbacks to the arrows, with the cocycle identity on composable pairs.

**Check.** For S¹ rotating ℂ, zero has isotropy S¹ and every other point has trivial isotropy. The orbit space is the closed half-line via the radius. The action groupoid still has every loop at zero.

## ST04

**differentiable stacks** · O15-004 · MSC2020 58H05 18F20

Differentiable stack presented by a Lie groupoid · [T32](FAMILIES_31_45.md#t32) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Work on smooth manifolds with descent for surjective submersions. Require a representable surjective submersion atlas from a manifold. |
| Symmetry | Automorphisms of a test object form a sheaf on its base. |
| Dimension | For a pure-dimensional presentation use 2d₀−d₁, equivalently atlas dimension minus relative atlas dimension. |
| Classification | Morita-equivalent Lie groupoids present equivalent differentiable stacks. |
| Realization | An atlas U → X gives arrows U ×_X U using the 2-fiber product. |

**G** For [M/G] a test T carries a right principal G-bundle P → T with map f to M satisfying f(pg)=g⁻¹f(p). **T** Associated bundles turn representations into vector bundles on the classifying stack. **Cn** Under the usual locally compact Hausdorff and Haar hypotheses equivalent groupoids give Morita-equivalent full groupoid C∗-algebras, see [NQ30](OBJECTS_19_DYNAMICS.md#nq30). **Sch** Pullback along the atlas and the cocycle on its overlaps describe descent of vector bundles.

**Check.** The free Hopf circle action on S³ presents S². The identity test of S² uses the nontrivial Hopf bundle. A global lift to S³ would trivialize that bundle. The presentation gives stack dimension 3−1=2.

**References.** Behrend and Xu, [Differentiable Stacks and Gerbes](https://arxiv.org/abs/math/0605694), Moerdijk and Mrčun, *Introduction to Foliations and Lie Groupoids*, and Muhly, Renault and Williams, *Equivalence and Isomorphism for Groupoid C∗-Algebras*. ST01 uses ordinary categorical equivalence. ST04 uses smooth presentations and descent.
