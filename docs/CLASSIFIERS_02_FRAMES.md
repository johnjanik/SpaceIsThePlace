# Q02 · Frame reductions and metric signatures

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

SG records distinguish pointwise frame reductions from differential conditions. Dimensions are real. For a fixed tangent space of dimension n the space of reductions has dimension n² minus the stabilizer dimension. This count precedes any differential equation or quotient by diffeomorphisms. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

Fix a smooth paracompact n-manifold M, n ≥ 1. For a closed subgroup H of GL(n,ℝ), an H-reduction is a principal H-subbundle of the frame bundle F. Equivalently it is a smooth section of F/H. The corresponding lift of the tangent classifier through BH → BGL(n,ℝ) describes the topological problem up to homotopy. Keep the section itself for derivatives. Compare geometric structures by diffeomorphisms carrying their reductions to one another.

For an H-connection its torsion changes under a connection change by alternation of a one-form valued in the Lie algebra of H. The resulting quotient class is intrinsic torsion. Vanishing means that some adapted connection is torsion-free. Curvature is a separate test. See [CL04](CLASSIFIERS_01_TOPOLOGY.md#cl04) for the fixed-bundle distinction.

## SG01

**$\mathrm{GL}^+(n,\mathbb R)$ — Orientation — None** · Q02-001 · MSC2020 53C10 55R40

Positive determinant frames · [T08](FAMILIES_01_15.md#t08) · [T06](FAMILIES_01_15.md#t06)

| Principle | Classification claim |
|---|---|
| Structure | Choose one of the two components of each frame fiber continuously |
| Symmetry | GL⁺(n,ℝ) preserves the orientation. Orientation-preserving diffeomorphisms preserve the section |
| Dimension | The group has dimension n². The pointwise choice is discrete with two elements |
| Classification | A section of the orientation double cover exists precisely when the first Stiefel–Whitney class vanishes |
| Realization | With an additional metric the oriented orthonormal frames have group SO(n) |

**G** Test the signs of transition determinants on overlaps. **T** A ray in the determinant line fixes orientation without fixing scale. **Cn** Integration of top forms uses this choice of sign. **Sch** The orientation local system becomes trivialized.

**Condition.** No differential equation is needed. The first Stiefel–Whitney class is the only global obstruction.

**Loss.** Forgetting the orientation loses the sign of integration of top forms.

**Check.** On the Möbius band the transverse line reverses around the central circle. Its tangent orientation double cover has nontrivial monodromy although the band has metrics.

## SG02

**$\mathrm O(n)$ — Riemannian metric — None** · Q02-002 · MSC2020 53C10 53B20 53C20

Positive definite metric · [T08](FAMILIES_01_15.md#t08) · [T13](FAMILIES_01_15.md#t13)

| Principle | Classification claim |
|---|---|
| Structure | Choose a smooth symmetric positive definite bilinear form g on each tangent space |
| Symmetry | O(n) preserves a chosen model form. The global isometry group depends on g |
| Dimension | Group dimension n(n−1)/2 and pointwise metric dimension n(n+1)/2 |
| Classification | Orthonormal frames give the reduction. Partitions of unity give global metrics and convex interpolation connects any two |
| Realization | The metric gives lengths as in [G10](OBJECTS_05_TENSORS.md#g10) and a Levi-Civita connection |

**G** Pull back by local diffeomorphisms to preserve nondegeneracy automatically. **T** Contraction with g identifies tangent and cotangent bundles. **Cn** The scalar Laplacian uses g and its volume density. **Sch** The sheaf of metrics glues compatible local forms.

**Condition.** The unique torsion-free metric connection always exists. A locally Euclidean metric additionally requires zero Riemann curvature.

**Loss.** A homotopy class of reductions loses lengths and curvature.

**Check.** The unit round sphere and its metric multiplied by four are joined through metrics. Geodesic distances double and Gaussian curvature becomes one quarter on the round two-sphere.

## SG03

**$\mathrm O(p,q)$ — Pseudo-Riemannian — None** · Q02-003 · MSC2020 53B30 53C50 53C10

Indefinite metric of fixed signature · [T08](FAMILIES_01_15.md#t08) · [T14](FAMILIES_01_15.md#t14)

| Principle | Classification claim |
|---|---|
| Structure | Use p positive and q negative directions with p+q=n and both positive |
| Symmetry | O(p,q) preserves the form. An orientation or a time orientation in Lorentz signature requires further choices |
| Dimension | Group dimension n(n−1)/2 and pointwise choice dimension n(n+1)/2, as in SG02 |
| Classification | Existence is equivalent to a splitting into subbundles of ranks p and q. An auxiliary positive metric supplies the spectral splitting for a given indefinite form |
| Realization | With q=1 the negative cone has two components in each tangent space |

**G** A family must keep signature constant. **T** The bilinear form identifies tangent vectors with covectors. **Cn** The inverse form gives the wave operator principal symbol in Lorentz signature. **Sch** Local negative lines may fail to admit a global choice of future direction.

**Condition.** No further differential equation defines a pseudo-Riemannian metric as in [G11](OBJECTS_05_TENSORS.md#g11). Einstein equations are extra conditions.

**Loss.** Passing to the null cones forgets positive conformal scale, and for p=q also the sign of the form.

**Check.** A Lorentz metric on S² would give a line subbundle. Every real line bundle there is trivial, contradicting the hairy ball theorem. The torus has a global frame and admits signature (1,1).

## SG12

**$\mathrm O(n)$ — Riemannian metric — None** · Q02-002 · MSC2020 53C29 53C05

Restricted and full metric holonomy · [T13](FAMILIES_01_15.md#t13) · [T22](FAMILIES_16_30.md#t22)

| Principle | Classification claim |
|---|---|
| Structure | Fix a connected Riemannian manifold and an orthonormal frame at one point. Transport around loops using the Levi-Civita connection |
| Symmetry | Frame changes conjugate holonomy in O(n) |
| Dimension | Restricted and full holonomy have the same Lie algebra. The component group is invisible to Lie dimension |
| Classification | Restricted holonomy uses null-homotopic loops. Full holonomy uses all loops. A fixed tensor extends by parallel transport precisely when full holonomy fixes it |
| Realization | On the universal cover restricted holonomy controls parallel tensors |

**G** Probe both contractible loops and generators of the fundamental group. **T** Invariants of full holonomy yield global parallel tensors. **Cn** Parallel transport acts by orthogonal matrices. **Sch** Deck transformations test descent of parallel sections.

**Condition.** Berger’s list concerns restricted holonomy under irreducibility and nonsymmetry hypotheses. The flat example illustrates the distinction outside that scope.

**Loss.** Keeping only restricted holonomy can lose a global orientation obstruction.

**Check.** Take the Euclidean plane modulo (x,y) ↦ (x+1,y) and (x,y) ↦ (−x,y+1). The flat Klein bottle has trivial restricted holonomy and full holonomy generated by a reflection.

**Classifying maps for SG01 and SG02.** The inclusions O(n) → GL(n,ℝ) and SO(n) → GL⁺(n,ℝ) are homotopy equivalences by polar decomposition. Thus the underlying real tangent bundle has a classifier f in BO(n), in the sense of [CL02](CLASSIFIERS_01_TOPOLOGY.md#cl02). An orientation gives a lift of f through BSO(n) → BO(n), with the comparison to f retained. Its fiber is modeled by the two-element orientation set. The metric choices for a fixed orientation are contractible. Neither classifier distinguishes the radii of round spheres.

**References.** Kobayashi and Nomizu, *Foundations of Differential Geometry* I, chapters II–IV, Milnor and Stasheff, *Characteristic Classes*, O’Neill, *Semi-Riemannian Geometry*, chapter 5, for Lorentz signature, and Berger, *Sur les groupes d’holonomie homogène des variétés à connexion affine et des variétés riemanniennes*.
