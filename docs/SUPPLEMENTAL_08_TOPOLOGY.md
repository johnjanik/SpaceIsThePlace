# X08 · Classifying spaces, periodicity and division algebras

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Codex, 2026-12-20. Human review pending. Lean unassessed.

Use connected CW bases in the three bundle examples. These records add dimension and placement rules to [CL01–CL05](CLASSIFIERS_01_TOPOLOGY.md). Preserve the source mention when consolidating aliases. A rank, a sheet count, a homotopy degree and a vector-space dimension have separate meanings.

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX15

**BU(n)** · X08-013 · MSC2020 55R35 55R25 55R40

BU(n) as an infinite Grassmannian · [T06](FAMILIES_01_15.md#t06) · [T23](FAMILIES_16_30.md#t23)

| Principle | Supplemental review |
|---|---|
| Structure | Model BU(n) by the colimit of complex Grassmannians Grₙ(ℂᴺ) for fixed positive n |
| Symmetry | Unitary changes of frame preserve the associated Hermitian bundle |
| Dimension | Finite stages have complex dimension n(N−n), while n is fiber rank |
| Classification | Homotopy classes of maps into BU(n) classify rank-n complex bundles |
| Realization | Pull back the tautological bundle |

**G** Vary the base by pullback. **T** A direct sum changes rank. **Cn** Unitary frames require a Hermitian form. **Sch** Keep the stabilization maps.

**Evidence.** Theorem. Use the complex bundle classifier [CL03](CLASSIFIERS_01_TOPOLOGY.md#cl03). The classifier has no single finite manifold dimension.

**Loss.** Placing BU(n) at height n without a rank label would confuse classifier and fiber.

**Check.** For n = 1, the stages ℂℙ¹ and ℂℙ² have different dimensions while the tautological bundle remains a line.

## SX16

**BSₙ** · X08-014 · MSC2020 55R35 55R15 20B30

Classifying space of the discrete symmetric group Sₙ · [T06](FAMILIES_01_15.md#t06) · [T04](FAMILIES_01_15.md#t04)

| Principle | Supplemental review |
|---|---|
| Structure | Use a contractible free Sₙ-CW complex modulo Sₙ, which is up to homotopy equivalence the space BG of [D05](OBJECTS_03_CLASSIFIERS.md#d05) for G = Sₙ |
| Symmetry | Relabeling a fiber conjugates monodromy |
| Dimension | n counts sheets. The fundamental group is Sₙ and higher homotopy groups vanish |
| Classification | Unbased maps up to homotopy correspond to conjugacy classes of actions of the base fundamental group on n letters |
| Realization | Form the associated covering with its n-element fiber |

**G** Pull back coverings. **T** The permutation representation gives a vector bundle after linearization. **Cn** Counting measure makes permutations unitary. **Sch** Keep the original finite set before linearization.

**Evidence.** Theorem. Use [CL01](CLASSIFIERS_01_TOPOLOGY.md#cl01) and allow disconnected total spaces. Transitivity characterizes connected covers.

**Loss.** The number of sheets forgets monodromy and connectivity.

**Check.** For n = 2 over the circle the identity permutation gives two circles. The transposition gives the connected double cover.

## SX17

**BSpin(n)** · X08-015 · MSC2020 55R35 57R15 57R20

Spin classifying space and relative lift · [T06](FAMILIES_01_15.md#t06) · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general n ≥ 1 and BSpin(n) is the classifying space of the topological group Spin(n) as in [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06). For n = 1 it is ℝP^∞ = B{±1} over the point BSO(1). For n = 2 the map BSpin(2) → BSO(2) is a map from ℂP^∞ to itself that pulls a generator of H² back to twice a generator. For n ≥ 3 the group Spin(n) is simply connected and BSpin(n) is 3-connected. This last statement fails below three, since π₁(BSpin(1)) = ℤ/2 and π₂(BSpin(2)) = ℤ. The homotopy fiber of BSpin(n) → BSO(n) is B(ℤ/2) for every n ≥ 1, so all rows of the table hold. Lifts of a given classifying map are the spin structures of [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05). The stable space BSpin is the union of the BSpin(n) over n.

| Principle | Supplemental review |
|---|---|
| Structure | For n ≥ 1 use BSpin(n) → BSO(n) induced by the double cover |
| Symmetry | The central kernel is ℤ/2 |
| Dimension | The index n is the oriented real bundle rank |
| Classification | A spin structure on a fixed bundle is a lift with a specified comparison to its frame bundle |
| Realization | The obstruction is w₂ in H² with ℤ/2 coefficients |

**G** Pull back the chosen lift. **T** Spin representations require the lift. **Cn** Spinor operators need geometric choices. **Sch** Retain the homotopy fiber B(ℤ/2).

**Evidence.** Theorem. When the obstruction vanishes the lift classes form an H¹ torsor. See [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05).

**Loss.** An absolute homotopy class of maps to BSpin(n) can forget the chosen comparison.

**Check.** The trivial oriented rank-three bundle on the two-torus has four spin lifts because H¹(T²,ℤ/2) has four elements.

## SX18

**Bott periodicity** · X08-050 · MSC2020 55R45 55N15

Stable Bott periodicity · [T06](FAMILIES_01_15.md#t06) · [T23](FAMILIES_16_30.md#t23)

| Principle | Supplemental review |
|---|---|
| Structure | Use reduced complex K-theory and real KO-theory on finite pointed CW complexes |
| Symmetry | Bott classes induce natural isomorphisms |
| Dimension | The periods in cohomological degree are two and eight respectively |
| Classification | Multiplication by the complex Bott class shifts degree by −2 and the real one by −8 |
| Realization | Suspension gives the corresponding sphere computations |

**G** Apply naturality in the space. **T** Use products in generalized cohomology. **Cn** Operator K-theory has parallel formulations. **Sch** Keep the representing spectra and grading.

**Evidence.** Theorem. The stated periodicity belongs to stable theories. No periodicity of all fixed-rank classifiers follows.

**Loss.** A periodic invariant cannot recover the underlying space.

**Check.** Reduced complex K⁰ of S² and S⁴ is ℤ in both cases. Their integral second homology groups differ.

## SX19

**real complex quaternion octonion division algebras** · X08-052 · MSC2020 17A75 17A35

Finite-dimensional unital real normed division algebras · [T23](FAMILIES_16_30.md#t23)

| Principle | Supplemental review |
|---|---|
| Structure | Use a positive definite multiplicative quadratic norm and bilinear multiplication |
| Symmetry | Norm-one elements act by orthogonal left multiplication. On 𝕆 the trilinear form Re((xy)z) does not change when x, y, z are permuted cyclically. The triples (A,B,C) in SO(8) that preserve it form Spin(8), and permuting the three entries cyclically is an automorphism of order three, the octonionic triality |
| Dimension | ℝ, ℂ, ℍ and 𝕆 have real dimensions 1, 2, 4 and 8 respectively |
| Classification | Hurwitz classification gives these four up to isomorphism under the stated assumptions |
| Realization | Unit spheres are S⁰, S¹, S³ and S⁷ |

**G** Check multiplication on pairs. **T** Preserve the multiplication tensor and norm. **Cn** Left multiplication yields real linear operators. **Sch** Associativity cannot be presumed for the octonions.

**Evidence.** Theorem. Use the positive definite unital real composition algebra case. General real division algebras require other hypotheses.

**Loss.** The unit sphere alone omits the product. The octonion unit sphere has a nonassociative multiplication.

**Check.** Quaternions satisfy ij = k and ji = −k, so multiplicativity of the norm does not imply commutativity.

### Sources and related records

Husemoller, *Fibre Bundles* · Lawson and Michelsohn, *Spin Geometry* · Bott, *The stable homotopy of the classical groups* · [Baez, The Octonions](https://arxiv.org/abs/math/0105155) · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions).
