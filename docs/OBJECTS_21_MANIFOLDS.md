# O21 · Hilbert, Banach, Fréchet and convenient manifolds

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DY-IDs distinguish models of O21 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Interpret the manuscript’s standalone “Hilbert” and “Banach” in the context of its infinite-dimensional manifold row Q04-022. Exclude the Hilbert scheme and Hilbert modular surface. Record both the model space and the chosen differential calculus.

## DY07

**Hilbert** · O21-007 · MSC2020 46C05 58B20

Unit sphere in the real Hilbert space ℓ² · [T42](FAMILIES_31_45.md#t42) · [T13](FAMILIES_01_15.md#t13)

**Range.** In general a Hilbert manifold is a Hausdorff space, usually paracompact, with charts onto open subsets of real or complex Hilbert spaces of any dimension. The transition maps are smooth in the sense of Fréchet derivatives, or holomorphic in the complex case. Their derivatives are isomorphisms, so on each connected component the model is unique up to isomorphism. Maps are the smooth or holomorphic maps, and isomorphic manifolds are the same. The inner products of the models are no part of the structure. A Riemannian metric is strong if its inner products give the topology of the tangent spaces, and weak otherwise. Paracompact Hilbert manifolds have strong metrics. As smooth manifolds, separable metrizable ones of infinite dimension are diffeomorphic to open subsets of ℓ², and two of them are diffeomorphic if they are homotopy equivalent. In finite dimension both statements fail, for Sⁿ and for the exotic spheres of [SX35](SUPPLEMENTAL_08_COMPLEX.md#sx35). The sphere of the table is contractible, hence diffeomorphic to ℓ². The table keeps the unit sphere of ℓ² with the induced metric.

| Principle | Model under review |
|---|---|
| Structure | Use the norm topology and the smooth level set ⟨x,x⟩=1 |
| Symmetry | The orthogonal group acts transitively |
| Dimension | Each tangent has countably infinite orthonormal dimension and codimension one in ℓ² |
| Classification | Use smooth Hilbert charts with bounded linear derivatives. Isometry retains the induced metric |
| Realization | At x the tangent is x-perpendicular and its normal line is spanned by x |

**G** Test a family u by the identity ⟨u,u⟩=1 and smooth dependence in norm. **T** The inner product is an invariant bilinear tensor. **Cn** The rank-one projection onto x gives the normal projection. **Sch** Tangent spaces vary as a split Hilbert subbundle.

**Check.** Near e₁ use y perpendicular to e₁ with norm below one and map to √(1−‖y‖²)e₁+y. Dropping the first coordinate inverts this chart on the positive hemisphere.

## DY08

**Banach** · O21-008 · MSC2020 46E15 58B10

Positive continuous functions as a Banach manifold · [T42](FAMILIES_31_45.md#t42) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Use strictly positive functions in C([0,1],ℝ) with the uniform norm |
| Symmetry | Multiplication by a strictly positive continuous function is a smooth automorphism of the manifold |
| Dimension | Every tangent is the infinite-dimensional sup-norm Banach space |
| Classification | Pointwise log and exp give inverse global smooth charts between the open cone of strictly positive functions and the full linear space |
| Realization | Compactness makes each strictly positive function bounded away from zero |

**G** Norm-smooth parameter dependence controls all evaluations uniformly. **T** Pointwise multiplication is continuous bilinear on the ambient space. **Cn** These functions act by bounded multiplication on Lebesgue L². **Sch** Differentiation of log gives the continuous family h ↦ h/f.

**Check.** For f(t)=1+t and g(t)=1−t the parallelogram identity fails in the ambient norm. The squared norms of f+g and f−g sum to 8, while twice the sum for f and g is 10.

## DY09

**Fréchet and convenient manifolds** · O21-009 · MSC2020 46A04 46E10 58B10

Smooth functions on the circle as a Fréchet manifold · [T42](FAMILIES_31_45.md#t42) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general a Fréchet space is a complete Hausdorff locally convex space, real or complex, whose topology comes from countably many seminorms. A map f from an open U ⊂ E to F is C¹ if the directional derivative Df(x)v exists for all x ∈ U and v ∈ E and is continuous on U × E, and smooth if this repeats for all iterated derivatives. A Fréchet manifold is a Hausdorff space with charts onto open subsets of Fréchet spaces and smooth transition maps. Maps are the smooth maps, and diffeomorphic manifolds are the same. Between Banach spaces these are the usual smooth maps, so Banach and Hilbert manifolds are included. The curve calculus of [DY17](OBJECTS_21_MANIFOLDS.md#dy17) gives the same maps. C∞(S¹,ℝ) is no Banach space, because its closed bounded sets are compact. The inverse function theorem fails: the exponential map from the vector fields on S¹ to Diff(S¹) has derivative id at 0, and its image contains no neighborhood of id. [DY11](OBJECTS_21_MAPPINGS.md#dy11) and [DY12](OBJECTS_21_MAPPINGS.md#dy12) are nonlinear examples. The table keeps one Fréchet space with its linear chart.

| Principle | Model under review |
|---|---|
| Structure | Use the complete topology of uniform convergence of every derivative on C∞(S¹,ℝ) |
| Symmetry | Rotations act by precomposition |
| Dimension | The model is infinite-dimensional and locally convex with a countable family of seminorms |
| Classification | Use the global linear chart and joint continuity of iterated directional derivatives |
| Realization | The space is the projective limit of the Cᵏ spaces under inclusions |

**G** Families can be tested against every finite derivative order for convergence. **T** Pointwise multiplication is continuous by the Leibniz rule. **Cn** Differentiation is continuous in this topology and unbounded in the uniform norm. **Sch** The inverse diagram records the regularity conditions together.

**Check.** For fixed k ≥ 0 the functions sin(nθ)/n^(k+1) tend to zero in Cᵏ while their derivatives of order k+1 have supremum one. No fixed finite stage detects smooth convergence.

## DY17

**Fréchet and convenient manifolds** · O21-009 · MSC2020 58B10 46T10

Convenient calculus on a mapping space · [T42](FAMILIES_31_45.md#t42) · [T09](FAMILIES_01_15.md#t09)

**Range.** In general a convenient vector space is a Hausdorff locally convex space E in which every smooth curve ℝ → E has an antiderivative. Equivalently every Mackey–Cauchy sequence converges. The c∞-topology of E is the finest one for which all smooth curves are continuous. For Fréchet spaces it is the given topology. For the test functions 𝒟(ℝ) it is strictly finer and no vector space topology. A map between c∞-open sets is smooth if it sends smooth curves to smooth curves. A convenient manifold is a set with an atlas of bijections from subsets onto c∞-open sets of convenient vector spaces, with c∞-open overlaps and smooth transition maps, and with the topology glued from the c∞-topologies. Often its smooth functions must separate points. Maps are those that preserve smooth curves, and diffeomorphic manifolds are the same. On ℝⁿ and on Fréchet manifolds, see [DY09](OBJECTS_21_MANIFOLDS.md#dy09), these are the usual smooth maps. For a Fréchet space E with strong dual E′ the evaluation E × E′ → ℝ is smooth, and it is continuous only if E is normable. The table keeps one Fréchet space.

| Principle | Model under review |
|---|---|
| Structure | Use convenient vector spaces with smoothness tested by smooth curves. Take C∞(ℝ,ℝ) with compact-open smooth topology |
| Symmetry | Translations of the argument act smoothly |
| Dimension | This example also has an infinite-dimensional Fréchet model. Convenient describes a calculus and allows a wider class of models |
| Classification | In this setting a smooth parameter curve corresponds to a jointly smooth function of parameter and argument |
| Realization | The exponential law exchanges smooth families and maps on products |

**G** Smooth curves are the designated probes. **T** No tensor reconstruction is assumed. **Cn** Evaluation at a fixed argument is continuous linear. **Sch** Currying is natural in the parameter space.

**Check.** For c(t)(x)=exp(tx) joint smoothness gives a smooth curve with derivative x exp(tx). The family c(t)(x)=abs(t) consists of smooth functions of x but fails the smooth curve test. Evaluation at x=0 detects the corner at t=0.

**Sources.** Lang, *Fundamentals of Differential Geometry*, Palais, *Foundations of Global Non-Linear Analysis*, and Kriegl and Michor, *The Convenient Setting of Global Analysis*, especially the smooth uniform boundedness principle and exponential law. The calculus of iterated directional derivatives in DY09 is that of Hamilton, *The inverse function theorem of Nash and Moser* (1982), part I, and of Milnor, *Remarks on infinite-dimensional Lie groups* (1984). For Hilbert manifolds up to diffeomorphism see Burghelea and Kuiper, *Hilbert manifolds* (1969), and Eells and Elworthy, *Open embeddings of certain Banach manifolds* (1970). For smooth partitions of unity on Hilbert spaces of any dimension see Toruńczyk, *Smooth partitions of unity on some non-separable Banach spaces* (1973).
