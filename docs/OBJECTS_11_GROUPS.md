# Lie groups, reductive groups and real forms

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W01

**Lie groups** · O11-001 · MSC2020 22E15 22E60

Connected finite-dimensional real Lie groups · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | A smooth manifold with smooth multiplication and inversion. |
| Symmetry | Left translations trivialize the tangent bundle. Differentiating conjugation gives Ad. |
| Dimension | Real dimension equals the dimension of the Lie algebra. |
| Classification | Fix the Lie algebra and its simply connected integration. Connected forms arise by discrete central quotients, modulo automorphisms of the integration. |
| Realization | The exponential map identifies neighborhoods of zero and the identity. |

**G** Smooth test manifolds see smooth families of group elements. **T** Finite-dimensional representations may miss covering data. **Cn** Haar measure defines the left regular representation and reduced group C*-algebra. **Sch** Sheaves on the differentiable classifying stack encode descent along the group action.

**Check.** The universal cover of SL₂(ℝ) has infinite cyclic covering kernel since the group deformation retracts onto SO(2). The cover and base both have dimension three.

## W18

**Lie groups** · O11-001 · MSC2020 22C05 22E15

Compact connected classical and exceptional groups · [T23](FAMILIES_16_30.md#t23) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | Use the compact convention for Sp(n), acting on quaternionic n-space. Take n ≥ 2 for SO(n). |
| Symmetry | Averaging an inner product on the Lie algebra gives a bi-invariant metric. |
| Dimension | Real dimensions for SO(n), U(n), SU(n), Sp(n) are n(n−1)/2, n², n²−1, n(2n+1). |
| Classification | A maximal torus with integral root datum retains the global isogeny type. |
| Realization | Compact simple types G₂, F₄, E₆, E₇, E₈ have ranks 2,4,6,7,8 and root counts 12,48,72,126,240. |

**G** Smooth families of matrices must preserve the specified form. **T** Compact Tannaka duality uses unitary representations with their concrete Hilbert spaces and tensor structure. **Cn** Peter–Weyl decomposes the regular representation into irreducibles. **Sch** Equivariant bundles on a point encode representations.

**Check.** Adding rank to root count gives dimensions 14,52,78,133,248. U(1), SU(3), U(3) and Sp(2) give 1,8,9 and 10. Spin(7) covers SO(7) and has dimension 21 even when it acts on an eight-dimensional spin module.

## W02

**algebraic groups** · O11-002 · MSC2020 20G07 14L17

Connected reductive algebraic groups over ℂ · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Smooth connected affine groups with trivial unipotent radical. See [Y06](OBJECTS_10_GROUPS.md#y06) for the wider class. |
| Symmetry | Conjugation on a maximal torus by its normalizer yields the Weyl action. |
| Dimension | Complex dimension equals torus rank plus number of roots by the root-space decomposition. |
| Classification | Isomorphism classes correspond to integral root data up to isomorphism. See [W16](OBJECTS_11_ROOTS.md#w16). |
| Realization | Complex points give a real Lie group of twice the complex dimension. |

**G** Evaluate on arbitrary complex algebras, using dual numbers at the identity for the Lie algebra. **T** Algebraic representations with the standard fiber functor recover the affine group. **Cn** Unitary representations of the analytic group address a separate reconstruction problem. **Sch** Quasi-coherent descent on BG gives rational representations.

**Check.** GL₂ has two torus directions and two roots. SL₂ has one torus direction and the same number of roots. Their dimensions are four and three.

## W13

**compact/noncompact real forms** · O11-013 · MSC2020 22E15 20G20

Real forms of a connected complex semisimple group · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Choose an antiholomorphic algebraic real structure, an involution compatible with multiplication. |
| Symmetry | Conjugation transports the real structure. The real points may have several components. |
| Dimension | Real dimension of the fixed group equals complex dimension of the original group. |
| Classification | Compare involutions up to complex algebraic group automorphisms. Record compactness and real split rank separately. |
| Realization | On SL₂(ℂ), entrywise conjugation gives SL₂(ℝ) and inverse conjugate transpose gives SU(2). |

**G** Descent from ℂ to ℝ determines points on real test algebras. **T** A complex representation requires compatible real descent to define a real representation of that form. **Cn** Compact and noncompact groups have different regular harmonic analysis. **Sch** Descent acts on the coefficient category as well as on points.

**Check.** Both examples have real dimension three. Their split ranks are one and zero respectively, and only SU(2) is compact.

**References.** Hall, *Lie Groups, Lie Algebras, and Representations*, Knapp, *Lie Groups Beyond an Introduction*, and Milne, [Reductive Groups](https://www.jmilne.org/math/CourseNotes/RG.pdf).
