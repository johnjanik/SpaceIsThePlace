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

**Range.** In general g is a nondegenerate metric of fixed signature, with p positive and q negative directions and p+q=n, and [g] consists of the metrics exp(2f)g. Maps are the diffeomorphisms φ with φ*g′ in [g]. The conformal frame group becomes ℝ₊ × O(p,q). [SG03](CLASSIFIERS_02_FRAMES.md#sg03) treats the metrics themselves, and the boundary of AdS₅ in [J08](OBJECTS_07_BOUNDARIES.md#j08) carries a Lorentzian class. Angles need a definite metric, so the Realization row changes. For p, q ≥ 1 the class retains the null vectors, and they determine it up to sign: a metric with the same null vectors as g is hg with a smooth function h without zeros. On a connected manifold it therefore lies in [g] or in [−g]. For p ≠ q the signature tells these two apart. For p=q it does not, as dx dy and −dx dy on ℝ² show. For n=1 all metrics of one sign form one class. The table takes positive-definite metrics and n ≥ 2.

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

**Range.** The definition applies to classes of any signature, see the Range line of [J04](OBJECTS_07_CONFORMAL.md#j04). For a fixed metric g in the class every one-form θ belongs to exactly one D, given by the formula in the Check. Authors who write Dg=2φ⊗g or Dg=φ⊗g have φ=−θ or φ=−2θ for the same D. Čap and Slovák use the name more widely. Take a Cartan geometry P → M of [J03](OBJECTS_07_CONFORMAL.md#j03) whose type is a semisimple Lie group G with a parabolic subgroup Q, let Q₊ be the unipotent radical of Q and G₀ ≅ Q/Q₊ a Levi subgroup. A Weyl structure is a smooth G₀-equivariant section of P → P/Q₊. Maps are isomorphisms of Cartan geometries that carry section to section. Such sections always exist, they form an affine space modeled on the one-forms of M, and each defines a linear connection on TM. For the normal Cartan geometry of a conformal class with n ≥ 3 one gets the connections D of the table. For a projective structure with n ≥ 2 one gets the connections in its class, see [J13](OBJECTS_07_AFFINE.md#j13). The table takes positive-definite conformal classes.

| Principle | Model under review |
|---|---|
| Structure | Take a torsion-free connection D on TM satisfying Dg=−2θ⊗g in a chosen scale. Morphisms preserve the conformal class and D |
| Symmetry | Changing scale keeps D fixed and sends θ to θ−df under J04 |
| Dimension | Base dimension n. Weyl connections on the fixed class form an affine space modeled on one-forms |
| Classification | Exact means Levi-Civita for a global scale. Closed means locally exact. This convention concerns conformal geometry only |
| Realization | Forget D to obtain J04. The two-form dθ is scale invariant |

**G** Loop integrals detect periods of a closed θ. **T** Parallel transport preserves conformal frames. **Cn** A preferred self-adjoint operator is not part of the data. **Sch** Local exact gauges may differ by constant scale factors on connected overlaps.

**Check.** On S¹ × ℝ with product metric choose the pullback θ of the angular form of period 2π. Define DₓY=∇ₓY+θ(X)Y+θ(Y)X−g(X,Y)θ♯ with ∇ the Levi-Civita connection. This gives the displayed sign convention. Since θ is closed with nonzero period, D is locally metric but no global scale makes θ vanish.

**Evidence.** See Sharpe, *Differential Geometry: Cartan’s Generalization of Klein’s Erlangen Program*, Ch. 5, for the Cartan geometries of J03. For Weyl connections see Folland, *Weyl manifolds* (1970), and Belgun, [Geodesics and submanifold structures in conformal geometry](https://arxiv.org/abs/1411.4404). The wider definition of Weyl structures is due to Čap and Slovák, [Weyl structures for parabolic geometries](https://arxiv.org/abs/math/0001166) (2003). The sign of θ is fixed by the equation in J05. Compare [the flat atlas cases](OBJECTS_07_AFFINE.md) and [principal connections](OBJECTS_04_BUNDLES.md#l22).
