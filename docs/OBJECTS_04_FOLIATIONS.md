# L13–L16 · Orbifolds, foliations and leaves

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

L-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the hypotheses in each record.

## L13

**orbifolds** · O04-013 · MSC2020 57R18 58H05

Effective smooth orbifolds · [T32](FAMILIES_31_45.md#t32) · [T09](FAMILIES_01_15.md#t09)

| Principle | Model under review |
|---|---|
| Structure | Effective proper étale Lie groupoids, with morphisms of the associated differentiable stacks |
| Symmetry | Finite stabilizers act faithfully on chart germs |
| Dimension | Real chart dimension |
| Classification | Compare presentations up to Morita equivalence. Ineffective orbifolds require a larger class |
| Realization | Passing to the coarse topological space forgets isotropy |

**G** Test manifolds carry principal groupoid bundles. **T** Isotropy acts on tangent fibers. **Cn** Groupoid C*-algebras provide analytic models. **Sch** Equivariant sheaves descend along the presentation.

**Check.** For rotations of ℂ by mth roots of unity, z ↦ zᵐ induces a homeomorphism from the orbit space to ℂ. For m ≥ 2 the origin retains stabilizer order m. Different orders distinguish orbifolds on the same coarse space.

## L14

**foliations** · O04-014 · MSC2020 57R30 53C12

Regular smooth foliations · [T08](FAMILIES_01_15.md#t08) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Constant rank p involutive subbundles of TM on an n-manifold. Map distributions into distributions by the derivative |
| Symmetry | Foliated diffeomorphisms |
| Dimension | Leaf dimension p, codimension n−p |
| Classification | Frobenius identifies these distributions with regular foliations. Compare up to foliated diffeomorphism |
| Realization | Holonomy groupoids retain transverse transport lost in the leaf set |

**G** Foliation charts exhibit plaques. **T** Linear holonomy acts on normal fibers. **Cn** Foliation algebras use convolution on the groupoid. **Sch** Equivariant coefficients retain transport.

**Check.** On ℝ³ the kernel of α=dz−x dy is a plane field but α∧dα is nowhere zero. The distribution fails integrability.

## L15

**leaves** · O04-015 · MSC2020 57R30 57R42

Leaves with their immersion · [T08](FAMILIES_01_15.md#t08) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Maximal connected integral manifolds with intrinsic topology and injective immersion. Compare over the ambient space |
| Symmetry | Ambient foliation symmetries can permute leaves |
| Dimension | Intrinsic p, closure possibly larger |
| Classification | Retain the immersion and abstract leaf |
| Realization | Passing to the image with subspace topology can change the topology |

**G** Plaques cover a leaf intrinsically. **T** Leaf loops can induce transverse holonomy. **Cn** Restricted ambient functions need not exhaust intrinsic functions. **Sch** Pull back coefficients by the immersion.

**Check.** For irrational α the line t ↦ (t,αt) modulo ℤ² is injective and dense in the torus. Some integer times tend to infinity while their images approach the origin. This immersion is not an embedding.

## L16

**Reeb foliation of $S^3$** · O04-016 · MSC2020 57R30 57K30

Standard Reeb foliation on the three-sphere · [T08](FAMILIES_01_15.md#t08) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Glue two standard Reeb components along their torus leaves by the genus-one Heegaard gluing for S³ with compatible smooth collars. Boundary holonomy must be infinitely tangent to the identity |
| Symmetry | Foliated diffeomorphisms preserve the unique compact leaf |
| Dimension | Ambient 3, leaves 2, codimension 1 |
| Classification | Fix this construction up to foliated diffeomorphism. The list of leaves omits holonomy |
| Realization | Plane leaves accumulate on the shared torus |

**G** Transversals test return germs. **T** Linearization can lose nonlinear return data. **Cn** The holonomy groupoid supplies convolution operators. **Sch** Transverse coefficients can retain returns.

**Check.** A plane leaf is not closed. Its singleton in the leaf space therefore fails to be closed, so the quotient fails T₁.

**Evidence.** See Moerdijk–Mrčun, *Introduction to Foliations and Lie Groupoids*, Lee, *Introduction to Smooth Manifolds*, Ch. 19, and Calegari, [§3.1, Reeb components](https://arxiv.org/pdf/math/0210148). Compare [P06](OBJECTS_02_SEPARATION.md#p06) for the separation test.
