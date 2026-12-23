# J03–J05 · Cartan geometry, conformal classes and Weyl connections

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

J-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## J03

**Cartan geometries** · O07-003 · MSC2020 53C05 53C10

Cartan geometry of fixed type (G,H) · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | For a Lie group G and closed subgroup H, take a principal H-bundle P over M with a Lie(G)-valued one-form ω. Require a linear isomorphism at every tangent space of P, right equivariance by the inverse adjoint action, and reproduction of the fundamental fields of Lie(H) |
| Symmetry | Bundle isomorphisms preserving ω |
| Dimension | Real base dimension dim G−dim H |
| Classification | Compare the bundle and form together. Curvature is dω + ½[ω,ω]. Vanishing gives a local model on G/H |
| Realization | Reduction modulo Lie(H) identifies TM with the associated bundle with fiber Lie(G)/Lie(H) |

**G** A local section pulls ω back to a local form. **T** H-representations give associated bundles. **Cn** No operator completion specified. **Sch** Local forms obey gauge change on overlaps.

**Check.** On G → G/H the left Maurer–Cartan form has zero curvature. For the affine group and its linear subgroup the model is affine space. For PGL and a line stabilizer it is projective space. If dim H < dim G, a principal H-connection alone lacks the full tangent-space isomorphism.

## J04

**conformal manifolds** · O07-004 · MSC2020 53C18

Riemannian conformal manifolds · [T16](FAMILIES_16_30.md#t16) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | Smooth n-manifolds for n ≥ 2 with a positive-definite metric class [g] under g′=exp(2f)g for smooth real f. Maps are conformal diffeomorphisms |
| Symmetry | Conformal frame group ℝ₊ × O(n). Global conformal maps depend on the class |
| Dimension | Real n |
| Classification | Compare by pullback of metric classes. A representative chooses a scale |
| Realization | Forgetting scale preserves angles and loses the chosen metric distance |

**G** Pairs of nonzero tangent vectors test angles. **T** Frame representations give weighted tensor bundles. **Cn** A Dirac operator requires spin data and a scale for the usual metric construction. **Sch** Local representatives glue up to positive rescaling.

**Check.** Numerator and denominator in the normalized inner product acquire the same factor exp(2f). A constant rescaling by four doubles every length without changing any angle.

## J05

**Weyl structures** · O07-005 · MSC2020 53C18 53B05

Weyl connections in conformal geometry · [T16](FAMILIES_16_30.md#t16) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Take a torsion-free connection D on TM satisfying Dg=−2θ⊗g in a chosen scale. Morphisms preserve the conformal class and D |
| Symmetry | Changing scale keeps D fixed and sends θ to θ−df under J04 |
| Dimension | Base dimension n. Weyl connections on the fixed class form an affine space modeled on one-forms |
| Classification | Exact means Levi-Civita for a global scale. Closed means locally exact. This convention concerns conformal geometry only |
| Realization | Forget D to obtain J04. The two-form dθ is scale invariant |

**G** Loop integrals detect periods of a closed θ. **T** Parallel transport preserves conformal frames. **Cn** A preferred self-adjoint operator is not part of the data. **Sch** Local exact gauges may differ by constant scale factors on connected overlaps.

**Check.** On S¹ × ℝ with product metric choose the pullback θ of the angular form of period 2π. Define DₓY=∇ₓY+θ(X)Y+θ(Y)X−g(X,Y)θ♯ with ∇ the Levi-Civita connection. This gives the displayed sign convention. Since θ is closed with nonzero period, D is locally metric but no global scale makes θ vanish.

**Evidence.** See Sharpe, *Differential Geometry: Cartan’s Generalization of Klein’s Erlangen Program*, Ch. 5, for the Cartan geometries of J03, and [Geodesics and submanifold structures in conformal geometry](https://arxiv.org/abs/1411.4404) for Weyl connections. The sign of θ is fixed by the equation in J05. Compare [the flat atlas cases](OBJECTS_07_AFFINE.md) and [principal connections](OBJECTS_04_BUNDLES.md#l22).
