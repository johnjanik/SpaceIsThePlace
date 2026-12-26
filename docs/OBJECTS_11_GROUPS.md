# Lie groups, reductive groups and real forms

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

W-IDs distinguish models of O11 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Each comparison states the data it uses.

## W01

**Lie groups** · O11-001 · MSC2020 22E15 22E60

Connected finite-dimensional real Lie groups · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general a Lie group is a group and a smooth real manifold of finite dimension, Hausdorff and second countable, with smooth multiplication and inversion. It has at most countably many components. O(n) has two for n ≥ 1, O(p,q) has four for p, q ≥ 1, and every countable discrete group is a Lie group of dimension zero. Maps are smooth homomorphisms. A continuous homomorphism is smooth, and a bijective one is an isomorphism. Without second countability this fails for the identity from discrete ℝ to ℝ. The component G⁰ of 1 is an open normal subgroup, and G/G⁰ is countable and discrete. The Classification row needs G connected, since G⁰ and G/G⁰ do not determine G. O(2) and SO(2) × ℤ/2 agree in both, and only the second is commutative. The other rows hold for every G. Complex Lie groups are complex manifolds with holomorphic operations. Lie groups of infinite dimension and p-adic ones are further classes. [SX23](SUPPLEMENTAL_08_THREE.md#sx23) gives the universal cover of SL₂(ℝ) with a metric, its isometry group and a closed quotient. The table takes G connected.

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

**Range.** In general a compact connected Lie group is a quotient of T × K₁ × ⋯ × K_r by a finite central subgroup, with T a torus and each K_i compact and simply connected with simple Lie algebra. Each simple type has one simply connected compact group K. Its center Z is finite, and the compact connected groups of this type are the K/D, D ⊂ Z. For G₂, F₄ and E₈ the center is trivial and there is one group. For E₆ it is ℤ/3 and for E₇ ℤ/2, so there are exactly two groups of each type, the simply connected K and the adjoint group K/Z with fundamental group ℤ/3 or ℤ/2. Simply connected E₆ consists of the unitary maps of ℂ²⁷ that preserve the cubic determinant of the complexified Albert algebra, and simply connected E₇ of the unitary maps of ℂ⁵⁶ that preserve a certain symplectic form and quartic form. Z acts there by nontrivial scalars, so neither representation descends to K/Z. K/Z is the identity component of the automorphism group of the Lie algebra. The table gives rank, roots and dimension, 78 or 133, which agree for K and K/Z. The lattices of [W16](OBJECTS_11_ROOTS.md#w16) separate them.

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

**Range.** In general a connected reductive group over a field k is a smooth connected affine group scheme over k whose unipotent radical over an algebraic closure is trivial. Maps are homomorphisms over k. Over an imperfect field the closure cannot be omitted. For an extension K of k that is purely inseparable of degree p the Weil restriction of 𝔾_m from K to k has no nontrivial smooth connected unipotent subgroup over k, and it is not reductive. G is split if it has a maximal torus isomorphic over k to a power of 𝔾_m. Over every k the split groups correspond, up to isomorphism, to root data [W16](OBJECTS_11_ROOTS.md#w16), so the Classification row holds for them. Every G becomes split over a finite separable extension of k. The circle x²+y²=1 over ℝ is a torus that is not split. [W21](OBJECTS_11_ROOTS.md#w21) describes groups that are not split. The Symmetry and Dimension rows hold for split maximal tori. Over ℂ algebraic representations are semisimple, and in characteristic p this can fail, see [W11](OBJECTS_11_DUALITY.md#w11). The table takes k=ℂ, where every G is split.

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

**Range.** In general G is a connected reductive group over ℂ, tori included. A real form is a group G₀ over ℝ with an isomorphism G₀ ⊗ ℂ ≅ G, or equivalently an antiholomorphic involutive automorphism σ of G(ℂ) with fixed group G₀(ℝ). The rows of the table hold for all of them. A compact form, one with G₀(ℝ) compact, exists and is unique up to conjugation by G(ℂ), and its points form a maximal compact subgroup of G(ℂ). For σ_c compact and commuting with σ, sending σ to θ=σσ_c gives a bijection from classes of real forms to classes of algebraic θ with θ²=1. The compact form has θ=1, all others are noncompact. GL_n(ℂ) has the forms U(p,q) with p+q=n and p ≥ q, compact only for q=0, further GL_n(ℝ), and GL_{n/2}(ℍ) for even n. A real form of a complex Lie algebra is the fixed algebra of a conjugate-linear involutive automorphism. Real forms of G and of its Lie algebra correspond if G is semisimple and simply connected or adjoint. ℂˣ has two forms, U(1) and ℝˣ, and its Lie algebra one. The form 𝔰𝔩₂(ℂ) of 𝔰𝔩₂ × 𝔰𝔩₂ does not come from SL₂ × PGL₂. The table takes G semisimple.

| Principle | Model under review |
|---|---|
| Structure | Choose an antiholomorphic algebraic real structure, an involution compatible with multiplication. |
| Symmetry | Conjugation transports the real structure. The real points may have several components. |
| Dimension | Real dimension of the fixed group equals complex dimension of the original group. |
| Classification | Compare involutions up to complex algebraic group automorphisms. Record compactness and real split rank separately. |
| Realization | On SL₂(ℂ), entrywise conjugation gives SL₂(ℝ) and inverse conjugate transpose gives SU(2). The points of a compact form are a compact connected group as in [W18](OBJECTS_11_GROUPS.md#w18). |

**G** Descent from ℂ to ℝ determines points on real test algebras. **T** A complex representation requires compatible real descent to define a real representation of that form. **Cn** Compact and noncompact groups have different regular harmonic analysis. **Sch** Descent acts on the coefficient category as well as on points.

**Check.** Both examples have real dimension three. Their split ranks are one and zero respectively, and only SU(2) is compact.

**References.** Hall, *Lie Groups, Lie Algebras, and Representations*, Knapp, *Lie Groups Beyond an Introduction*, and Milne, [Reductive Groups](https://www.jmilne.org/math/CourseNotes/RG.pdf). Lee, *Introduction to Smooth Manifolds* (2013), chapter 7, treats Lie groups with several components. Conrad, Gabber and Prasad, *Pseudo-reductive Groups*, has the example of W02 over an imperfect field. Yokota, [Exceptional Lie groups](https://arxiv.org/abs/0902.0431), constructs compact E₆ and E₇. Adams and Taïbi, [Galois and Cartan cohomology of real groups](https://arxiv.org/abs/1611.05956), compare the two kinds of involutions of W13.
