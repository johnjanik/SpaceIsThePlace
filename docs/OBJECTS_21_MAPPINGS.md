# O21 · Paths, loops, mappings and classical fields

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DY-IDs distinguish models of O21 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use compactly generated spaces for continuous mapping objects and convenient smooth manifolds for the smooth models. Forgetting regularity changes the test families. Taking a gauge quotient changes which data count as equivalent.

## DY10

**path** · O21-010 · MSC2020 54C35 55R05

Continuous paths with variable endpoints · [T06](FAMILIES_01_15.md#t06) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Take C([0,1],M) with compact-open topology for a connected smooth manifold M |
| Symmetry | Increasing endpoint-preserving reparametrizations act by precomposition |
| Dimension | The interval has dimension one. For M=ℝ the path space is an infinite-dimensional Banach space |
| Classification | The pair of endpoint evaluations is a fibration over M × M |
| Realization | The fiber at (x,y) is the fixed-endpoint path space. For y=x it models based loops |

**G** A family over B corresponds to a continuous map B × [0,1] → M. **T** No tensor data specified. **Cn** Endpoint evaluations pull functions back to path observables. **Sch** Fixing endpoints is a pullback of the evaluation map.

**Check.** Paths starting at x contract by γ(t) ↦ γ(st) as s decreases from one to zero. This contraction generally moves the other endpoint.

## DY11

**loop $LM$** · O21-011 · MSC2020 58D15 55P35

Free smooth loop manifold LM · [T42](FAMILIES_31_45.md#t42) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Take C∞(S¹,M) for a positive-dimensional closed smooth manifold M with its smooth mapping charts |
| Symmetry | Domain rotations give a smooth circle action |
| Dimension | The domain has dimension one. At γ the tangent is the infinite-dimensional Fréchet space of smooth sections of γ*TM |
| Classification | Keep parametrized loops. Quotient by reparametrizations only when requested |
| Realization | Evaluation at 1 maps LM to M and constant loops provide a section |

**G** A smooth family over B is a smooth map B × S¹ → M. **T** Pullback of tensor fields uses the evaluation map. **Cn** Rotation-invariant observables are constant on rotation orbits. The energy of a loop for a metric on M is rotation-invariant and can change under other reparametrizations. **Sch** The fiber at a marked point x consists of smooth based loops.

**Check.** In the target circle the loop z ↦ zⁿ has stabilizer the group of abs(n)-th roots of unity for nonzero n. Constant loops have the entire circle as stabilizer.

## DY18

**loop $LM$** · O21-011 · MSC2020 55P35 55Q05

Continuous based loop space Ω(M,x) · [T06](FAMILIES_01_15.md#t06) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Fix both ends at x in DY10 |
| Symmetry | Concatenation gives multiplication up to coherent homotopy |
| Dimension | Homotopy degree shifts by one under looping. This does not compute a spatial dimension |
| Classification | Components are indexed by the fundamental group. Higher homotopy at the constant loop satisfies πₖΩM ≅ πₖ₊₁M |
| Realization | Use the fiber of evaluation at the end of the contractible based path space |

**G** Test by based maps out of a reduced suspension via adjunction. **T** Local systems supply transport along based loops. **Cn** A unitary monodromy representation acts by bounded operators. **Sch** An ordinary based loop space need not carry the coherent deloopings of an infinite loop space.

**Check.** For M=S¹ based at 1, lifting paths to ℝ starting at zero makes the endpoint an integer. Each fixed-endpoint lift space contracts linearly onto t ↦ nt.

## DY12

**mapping spaces** · O21-012 · MSC2020 58D15 46T10

Smooth maps from a compact source · [T42](FAMILIES_31_45.md#t42) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Fix a closed smooth K and finite-dimensional smooth target N with a Riemannian metric. Use C∞(K,N) |
| Symmetry | Source and target diffeomorphisms act by composition |
| Dimension | For positive-dimensional K and N the tangent at f consists of infinitely many section directions even if N has small dimension |
| Classification | A local addition gives compatible mapping charts and avoids identifying nonlinear maps with a vector space |
| Realization | Small sections v of f*TN map to x ↦ exp at f(x) of v(x) |

**G** Smoothness of a family is tested by the adjoint evaluation map on the product. **T** Pullback bundles remember the tensor type of variations. **Cn** Scalar observables can be composed with point evaluations. **Sch** The exponential law represents smooth families.

**Check.** For a discrete source with r points the mapping manifold is Nʳ of dimension r dim N. For a constant map from the circle the tangent is smooth functions valued in one tangent space.

## DY14

**field configuration spaces** · O21-014 · MSC2020 70S20 58D15

Real scalar field configurations · [T42](FAMILIES_31_45.md#t42) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | On a closed Riemannian manifold B of positive dimension use all smooth sections of the trivial real line bundle |
| Symmetry | Isometries act by pullback |
| Dimension | Base dimension d and fiber rank one coexist with an infinite-dimensional space of fields |
| Classification | Keep configurations, solutions of a specified equation and any quotient separate |
| Realization | For the Dirichlet energy the smooth critical fields satisfy the scalar Laplace equation |

**G** A parameterized field is a smooth function on the parameter space times B. **T** Products and derivatives generate local tensor expressions. **Cn** Laplace eigenmodes give finite cutoffs in L². **Sch** Smooth fields on the open subsets of B form a sheaf. Restrictions of fields from all of B give only a separated presheaf. In general a field configuration on B is a smooth section of a fiber bundle E → B, for E = B × X a map to the target X. Over a closed B these sections form a Fréchet manifold. Its tangent space at s consists of the sections of the vertical tangent bundle of E along s.

**Check.** On the circle the real Fourier cutoff at frequency n has 2n+1 coordinates. Only the constant mode solves the periodic Laplace equation. Neither count measures the dimension of the circle.

## DY20

**field configuration spaces** · O21-014 · MSC2020 53C05 58D19 70S15

Gauge fields on the trivial circle bundle over a circle · [T42](FAMILIES_31_45.md#t42) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Take smooth U(1) connections d+iA on S¹ with A a real one-form and gauge functions g from the circle to U(1) |
| Symmetry | Use A ↦ A−i g⁻¹dg. Constant phases stabilize each connection |
| Dimension | The affine connection space is infinite-dimensional. The coarse gauge quotient is a real circle and the stabilizer has real dimension one |
| Classification | Integrating A modulo 2π classifies gauge orbits. Retain automorphisms in the action groupoid |
| Realization | Holonomy exp(−i∫A) identifies the coarse quotient with U(1) |

**G** Families carry parameter-dependent connections and gauge transformations. **T** Tensoring line connections multiplies holonomies. **Cn** Holonomy acts unitarily on the fiber. **Sch** The orbit groupoid remembers constant automorphisms discarded by the coarse parameter.

**Check.** For A=a dθ the winding-n gauge transformation adds n to a. Any mean-zero difference of coefficients integrates to a periodic primitive. This proves the stated classification without subtracting infinite dimensions.

**Scope and sources.** DY20 uses the trivial principal U(1) bundle and all smooth gauge transformations. In one base dimension curvature vanishes. This example gives no general dimension formula for gauge moduli. See Hatcher, *Algebraic Topology*, chapters 1 and 4, Kriegl and Michor, *The Convenient Setting of Global Analysis*, §42, and Kobayashi and Nomizu, *Foundations of Differential Geometry* I, chapter II.
