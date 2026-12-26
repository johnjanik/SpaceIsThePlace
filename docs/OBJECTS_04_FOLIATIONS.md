# L13–L16 · Orbifolds, foliations and leaves

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

L-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the hypotheses in each record.

## L13

**orbifolds** · O04-013 · MSC2020 57R18 58H05

Effective smooth orbifolds · [T32](FAMILIES_31_45.md#t32) · [T09](FAMILIES_01_15.md#t09)

**Range.** In general an orbifold is a differentiable stack [ST04](OBJECTS_15_GROUPOIDS.md#st04) presented by a proper étale Lie groupoid. Near each point it is a quotient stack [U/Γ] with a finite group Γ acting smoothly on an open set U ⊂ ℝⁿ, and elements of Γ other than 1 may act trivially. Maps are maps of stacks with their 2-isomorphisms, and sameness is equivalence, which for presentations is Morita equivalence. The orbifold is effective if every Γ acts faithfully on connected charts. Satake requires this and excludes fixed sets of codimension one, which Thurston admits. On a connected orbifold the groups of trivially acting elements are isomorphic at all points. Dividing them out gives an effective orbifold, and the first orbifold is a gerbe over it. Faithful stabilizers, and the recovery of the orbifold from the invariant smooth functions on its quotient space, need effectiveness: a point and BC₂ have the same quotient space, and so do S³ and S³ × BC₂. The stack behind [U06](OBJECTS_12_QUOTIENTS.md#u06), where ±I acts trivially, is ineffective. The table takes effective orbifolds.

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

**G** Foliation charts exhibit plaques. **T** Linear holonomy acts on normal fibers. **Cn** Foliation algebras use convolution on the groupoid, see [NQ30](OBJECTS_19_DYNAMICS.md#nq30) for their definition. **Sch** Equivariant coefficients retain transport.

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

**G** Transversals test return germs. **T** Linearization can lose nonlinear return data. **Cn** The holonomy groupoid is not Hausdorff and supplies convolution operators as in [NQ30](OBJECTS_19_DYNAMICS.md#nq30). **Sch** Transverse coefficients can retain returns.

**Check.** A plane leaf is not closed. Its singleton in the leaf space therefore fails to be closed, so the quotient fails T₁.

**Evidence.** See Moerdijk–Mrčun, *Introduction to Foliations and Lie Groupoids*, Lee, *Introduction to Smooth Manifolds*, Ch. 19, and Calegari, [§3.1, Reeb components](https://arxiv.org/pdf/math/0210148). Álvarez López, Kordyukov and Leichtnam, [Simple foliated flows](https://arxiv.org/abs/1906.06753), glue two Reeb components with meridian and longitude exchanged. The result is a smooth foliation when the holonomy of both at the boundary leaf is infinitely tangent to the identity, which L16 requires. Horiuchi and Mitsumatsu, [Reeb components with complex leaves and their symmetries I](https://arxiv.org/abs/1605.08977), study Reeb components with this holonomy. For ineffective orbifolds see Moerdijk, [Orbifolds as groupoids: an introduction](https://arxiv.org/abs/math/0203100), Henriques and Metzler, [Presentations of noneffective orbifolds](https://arxiv.org/abs/math/0302182), and Adem, Leida and Ruan, *Orbifolds and Stringy Topology* (2007). Watts, [The Differential Structure of an Orbifold](https://arxiv.org/abs/1503.01740), recovers an effective orbifold from the smooth functions on its quotient space. Compare [P06](OBJECTS_02_SEPARATION.md#p06) for the separation test.
