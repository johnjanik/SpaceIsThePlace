# O21 · Paths, loops, mappings and classical fields

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DY-IDs distinguish models of O21 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use the compact-open topology for sets of continuous maps and convenient smooth manifolds for the smooth models. DY12 says where one passes to compactly generated spaces. Forgetting regularity changes the test families. Taking a gauge quotient changes which data count as equivalent.

## DY10

**path** · O21-010 · MSC2020 54C35 55R05

Continuous paths with variable endpoints · [T06](FAMILIES_01_15.md#t06) · [T04](FAMILIES_01_15.md#t04)

**Range.** In general X is any space and C([0,1],X) has the compact-open topology. The endpoint map to X × X is a Hurewicz fibration, and its image consists of the pairs of points in one path component. For a finite-dimensional smooth manifold M without boundary, the paths of class Cᵏ for finite k form a Banach manifold, the H¹ paths, which are absolutely continuous with square-integrable derivative, a Hilbert manifold, and the C∞ paths a Fréchet manifold, see [DY25](OBJECTS_21_MAPPINGS.md#dy25). Except for C⁰ their topologies are finer. Each of these spaces contracts onto the constant paths by γ(st), so the inclusions between them are homotopy equivalences. The reparametrizations of the Symmetry row must then preserve the class. Two Cᵏ paths with k ≥ 1 that meet at an end can form a corner, while H¹ paths join to an H¹ path. Moore paths [0,ℓ] → X of variable length ℓ ≥ 0 are joined without rescaling, so that composition is associative. The table keeps continuous paths in a connected manifold.

| Principle | Model under review |
|---|---|
| Structure | Take C([0,1],M) with compact-open topology for a connected smooth manifold M |
| Symmetry | Increasing endpoint-preserving reparametrizations act by precomposition |
| Dimension | The interval has dimension one. For M=ℝ the path space is an infinite-dimensional Banach space |
| Classification | The pair of endpoint evaluations is a fibration over M × M in the sense (a) of [SX42](SUPPLEMENTAL_05_MEANINGS.md#sx42) |
| Realization | The fiber at (x,y) is the fixed-endpoint path space. For y=x it models based loops |

**G** A family over B corresponds to a continuous map B × [0,1] → M. **T** No tensor data specified. **Cn** Endpoint evaluations pull functions back to path observables. **Sch** Fixing endpoints is a pullback of the evaluation map.

**Check.** Paths starting at x contract by γ(t) ↦ γ(st) as s decreases from one to zero. This contraction generally moves the other endpoint.

## DY11

**loop $LM$** · O21-011 · MSC2020 58D15 55P35

Free smooth loop manifold LM · [T42](FAMILIES_31_45.md#t42) · [T41](FAMILIES_31_45.md#t41)

**Range.** In general LX = C(S¹,X) with the compact-open topology for any space X. For a finite-dimensional smooth manifold M without boundary, compact or not, the loops of class Cᵏ for finite k ≥ 0 form a Banach manifold, the H¹ loops, which are absolutely continuous with square-integrable derivative, a Hilbert manifold, and the C∞ loops a Fréchet manifold, see [DY25](OBJECTS_21_MAPPINGS.md#dy25). The tangent space at γ consists of the sections of γ∗TM of the same class. All inclusions between these spaces are homotopy equivalences. Rotations act continuously on each of them. For dim M ≥ 1 the action is smooth only on C∞ loops: the orbit t ↦ γ(·+t) is differentiable in Cᵏ only for γ of class Cᵏ⁺¹, and in H¹ only for γ of class H². The energy is a smooth function on H¹ loops and is infinite for some continuous loops. For dim M = 0 every loop is constant and LM = M. Loops with a fixed base point are in [DY18](OBJECTS_21_MAPPINGS.md#dy18). The table keeps C∞ loops in a closed manifold of positive dimension.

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

**G** Test by based maps out of a reduced suspension via adjunction. **T** Local systems supply transport along based loops. **Cn** A unitary monodromy representation acts by bounded operators. **Sch** An ordinary based loop space need not carry the coherent deloopings of an infinite loop space, see [D08](OBJECTS_03_STABLE.md#d08).

**Check.** For M=S¹ based at 1, lifting paths to ℝ starting at zero makes the endpoint an integer. Each fixed-endpoint lift space contracts linearly onto t ↦ nt.

## DY12

**mapping spaces** · O21-012 · MSC2020 58D15 46T10

Smooth maps from a compact source · [T42](FAMILIES_31_45.md#t42) · [T08](FAMILIES_01_15.md#t08)

**Range.** The name has three general meanings. (a) For topological spaces C(X,Y) is the set of continuous maps with the compact-open topology. If X is locally compact Hausdorff, continuous maps T → C(X,Y) are the same as continuous maps T × X → Y for all T and Y. For X = ℚ this fails, since the evaluation C(ℚ,ℝ) × ℚ → ℝ is discontinuous, and one passes to compactly generated spaces. Homotopy equivalences in X and Y induce homotopy equivalences. (b) For a compact manifold K, with or without boundary, and a finite-dimensional N without boundary, the maps of class Cᵏ, of a Sobolev class of continuous maps, or C∞ form a Banach, Hilbert or Fréchet manifold by [DY25](OBJECTS_21_MAPPINGS.md#dy25), which also treats noncompact sources. The inclusion into C(K,N) is a homotopy equivalence. (c) In an ∞-category Map(X,Y) is a homotopy type. For spaces, with X a CW complex, it is that of C(X,Y). Functors of points in higher geometry use T ↦ Map(T,X), see [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40), and mapping stacks T ↦ Map(T × X,Y). The table keeps (b) for closed K and C∞ maps.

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

**Scope and sources.** DY20 uses the trivial principal U(1) bundle and all smooth gauge transformations. In one base dimension curvature vanishes. This example gives no general dimension formula for gauge moduli. See Hatcher, *Algebraic Topology*, chapters 1 and 4, Kriegl and Michor, *The Convenient Setting of Global Analysis*, §42, and Kobayashi and Nomizu, *Foundations of Differential Geometry* I, chapter II. For the coherent homotopies of concatenation in DY18 see Stasheff, *Homotopy associativity of H-spaces* I and II (1963), and May, *The Geometry of Iterated Loop Spaces* (1972). For the Dirichlet energy of DY14 and its critical points see Jost, *Riemannian Geometry and Geometric Analysis*, chapter on the Laplace operator and harmonic forms.

## DY25

**mapping spaces** · O21-012 · MSC2020 58D15 46T10 46E35 58B05

Manifolds of maps of class Cᵏ, of Sobolev class and of class C∞ · [T42](FAMILIES_31_45.md#t42) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | K is a compact smooth manifold of dimension d, with or without boundary, and N a finite-dimensional smooth manifold without boundary. 𝔉 is one of three classes: Cᵏ with finite k ≥ 0, the Sobolev class W^(k,p) with an integer k ≥ 1, 1 < p < ∞ and kp > d, or C∞. All these maps are continuous. 𝔉(K,N) is the set of maps that have class 𝔉 in charts. For smooth f and a Riemannian metric on N a chart around f sends a uniformly small section v of f∗TN of class 𝔉 to x ↦ exp at f(x) of v(x) |
| Symmetry | A smooth map N → N′ induces a smooth map 𝔉(K,N) → 𝔉(K,N′). Every diffeomorphism of K acts by a diffeomorphism. The action of the whole group Diff(K) is smooth for C∞ and in general only continuous for the other classes. For closed K, Diff(K) is open in C∞(K,K) and is a Fréchet Lie group |
| Dimension | The tangent space at g is the space of sections of g∗TN of class 𝔉. It is a Banach space for Cᵏ and W^(k,p), a Hilbert space for W^(k,2) and a Fréchet space for C∞, and it is infinite-dimensional if d ≥ 1 and dim N ≥ 1. If K consists of r points, 𝔉(K,N) = Nʳ |
| Classification | Another metric on N gives the same manifold. The inclusions C∞(K,N) → 𝔉(K,N) → C(K,N) have dense image and are homotopy equivalences, so the components are the homotopy classes of maps K → N. For W^(k,2) with d ≥ 1 and dim N ≥ 1 the homotopy type determines the manifold up to diffeomorphism, see [DY07](OBJECTS_21_MANIFOLDS.md#dy07) |
| Realization | For a closed embedding N ⊂ ℝᵐ the space 𝔉(K,N) is the closed submanifold of the linear space 𝔉(K,ℝᵐ) that consists of the maps with values in N |

**G** For finite-dimensional T without boundary, smooth maps T → C∞(K,N) are the smooth maps T × K → N. For the other classes a smooth map T × K → N gives a smooth map T → 𝔉(K,N). The converse fails there, as a constant map to a nonsmooth f shows. **T** 𝔉(K,ℝ) is an algebra under pointwise multiplication. For a Lie group G the space 𝔉(K,G) is a Lie group with Lie algebra 𝔉(K,𝔤), and evaluation at a point of K turns representations of G into representations of 𝔉(K,G). **Cn** In infinite dimension no point has a compact neighborhood, so every continuous function that vanishes at infinity is zero. Functions of finitely many point evaluations take their place. **Sch** Class 𝔉 is local on K, so maps glue along covers of K by open sets. Over two intervals with a common end, C⁰ and H¹ paths glue if they agree there, and C¹ paths only if their derivatives agree as well.

**Special cases.** K = [0,1] gives the paths of [DY10](OBJECTS_21_MAPPINGS.md#dy10), K = S¹ the loops of [DY11](OBJECTS_21_MAPPINGS.md#dy11), and closed K with 𝔉 = C∞ the manifold of [DY12](OBJECTS_21_MAPPINGS.md#dy12). For d = 1 the class H¹ = W^(1,2) is allowed.

**Below the range.** For kp ≤ d one defines W^(k,p)(K,N) through a closed embedding N ⊂ ℝᵐ. Its members can be discontinuous, and small sections need not be uniformly small, so the charts are lost. For d ≥ 2 the map x/abs(x) from the unit ball of ℝᵈ to S^(d−1) lies in W^(1,p) exactly if p < d. For d−1 ≤ p < d it is no limit of smooth maps into the sphere, since on almost every sphere around 0 the degree would pass to the limit. The condition kp > d is sufficient for continuity and at p = 1 not necessary, since W^(d,1) consists of continuous functions.

**Noncompact sources.** Let M be a noncompact manifold without boundary. With uniform convergence of all derivatives on compact sets C∞(M,ℝᵐ) is a Fréchet space, as in [DY17](OBJECTS_21_MANIFOLDS.md#dy17). For other targets this topology need not give a manifold. For M = ℕ and N = S¹ it gives the product of countably many circles, which is not locally contractible. Kriegl and Michor make C∞(M,N) a convenient manifold modeled on the sections of f∗TN with compact support. Two maps in one component then agree outside a compact set. For M = N = ℝ the constant maps c form a smooth curve in the Fréchet space, and in the manifold they lie in different components.

**Evidence.** Palais, *Foundations of Global Non-Linear Analysis* (1968), for the classes with continuous maps, and Eliasson, *Geometry of manifolds of maps* (1967). For C∞ see Hamilton, *The inverse function theorem of Nash and Moser* (1982), for noncompact sources Kriegl and Michor, *The Convenient Setting of Global Analysis* (1997), Theorem 42.1, and for sources with corners Michor, [Manifolds of mappings for continuum mechanics](https://arxiv.org/abs/1909.00445) (2019). For homotopy types see Palais, *Homotopy theory of infinite dimensional manifolds* (1966), for homeomorphism types Henderson, *Infinite-dimensional manifolds are open subsets of Hilbert space* (1969), and Henderson and Schori, *Topological classification of infinite dimensional manifolds by homotopy type* (1970), and for density below the range Bethuel, *The approximation problem for Sobolev maps between two manifolds* (1991).

**Loss.** The homotopy type is that of C(K,N) and forgets the class. The underlying topological space forgets it as well: for d ≥ 1 and dim N ≥ 1 these spaces are separable metrizable manifolds modeled on Fréchet spaces of infinite dimension, and by Anderson, Kadec, Henderson and Schori such manifolds are homeomorphic if they are homotopy equivalent. The smooth structure keeps the model space up to isomorphism, because derivatives of diffeomorphisms are invertible.

**Check.** Every map S¹ → S¹ of class 𝔉 has the form z ↦ czⁿexp(iv(z)) with one c ∈ S¹, one n ∈ ℤ and one real v ∈ 𝔉(S¹,ℝ) with v(1)=0. So 𝔉(S¹,S¹) is S¹ × ℤ × E for the linear space E of these v, a Banach space for C⁰, a Hilbert space for H¹ and a Fréchet space for C∞. All three are homotopy equivalent to S¹ × ℤ. Rotating the source is not smooth on H¹: let v(x)=abs(x) on [−1,1] be the tent function with period 2. The derivative of (v(x+t)−v(x))/t is ±2/t on two intervals of length t and zero elsewhere. Its squared L² norm is 8/t, so the curve t ↦ v(·+t) has no derivative at t = 0.
