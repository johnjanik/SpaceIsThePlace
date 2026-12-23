# I01–I04 · Measures, Gaussian laws and Wiener paths

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

I-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## I01

**Measure spaces** · O06-001 · MSC2020 28A12 60A10

Measure spaces with pointwise maps · [T11](FAMILIES_01_15.md#t11)

| Principle | Model under review |
|---|---|
| Structure | Triples (X,Σ,μ) with a σ-algebra and a nonnegative countably additive measure vanishing on ∅. Maps are measurable with pushforward equal to the target measure |
| Symmetry | Bimeasurable measure-preserving bijections |
| Dimension | Mass μ(X) may be infinite and is independent of dimension |
| Classification | Use strict isomorphism here. Probability spaces have total mass one |
| Realization | Inverse image on events reverses arrows. Pullback induces an isometry on L² classes |

**G** Measurable indicators probe events. **T** No tensor fiber functor chosen. **Cn** Bounded measurable functions act by multiplication on L². **Sch** The σ-algebra alone supplies no distinguished open-cover site.

**Check.** The unit interval with Lebesgue measure of mass one and that interval with an extra measurable null point give identical event classes after quotienting. They are strictly isomorphic as well, by sending the extra point to x₁ and xₖ to xₖ₊₁ along a sequence of distinct points of the interval. In the finite example of I02 the event classes agree too, but counting points rules out a strict isomorphism.

## I02

**measure algebras** · O06-002 · MSC2020 28A60 06E05

Probability measure algebras · [T11](FAMILIES_01_15.md#t11) · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | Quotient events by equality up to null symmetric difference in a probability space. Use measure-preserving Boolean σ-homomorphisms |
| Symmetry | Measure-preserving algebra automorphisms |
| Dimension | The distance μ(A △ B) is a metric on classes, separate from geometric dimension |
| Classification | Compare σ-algebras modulo null sets with their measures. Underlying point counts need not agree |
| Realization | A map in I01 between probability spaces induces an inverse-image homomorphism on classes |

**G** Pairing against events measures intersections. **T** No tensor structure chosen. **Cn** Event classes correspond to projections in commutative L∞. **Sch** Boolean operations descend through the null ideal.

**Check.** One outcome of mass one and two outcomes of masses one and zero have isomorphic two-element measure algebras. There is no bijection of their sample sets.

## I03

**Gaussian spaces** · O06-003 · MSC2020 60G15 60E05

Centered finite-dimensional Gaussian spaces · [T12](FAMILIES_01_15.md#t12)

| Principle | Model under review |
|---|---|
| Structure | A real Euclidean space ℝⁿ with law N(0,Σ) for a symmetric positive semidefinite covariance. Use linear maps pushing one law to another |
| Symmetry | Invertible linear A with AΣAᵀ=Σ. For positive definite Σ they form the group Σ^(1/2) O(n) Σ^(−1/2). An orthogonal map is one of them iff it commutes with Σ |
| Dimension | Ambient dimension n and support dimension rank Σ |
| Classification | Covariance determines the centered law in fixed coordinates. Orthogonal equivalence uses the eigenvalue multiset. General invertible linear equivalence uses rank in fixed dimension |
| Realization | A linear map A gives covariance AΣAᵀ |

**G** Scalar probes u give variance uᵀΣu, recovering cross terms by polarization. **T** Tensor moments are data without a reconstruction category. **Cn** Coordinate functions act as generally unbounded multiplication operators. **Sch** No categorical comparison with motivic coefficients assumed.

**Check.** For independent standard normals U,V, the vector (U,U) has two coordinates but support rank one. Replacing its second coordinate by V gives rank two. The one-coordinate marginal laws have not changed.

## I04

**Wiener spaces** · O06-004 · MSC2020 28C20 60J65 60G15

Classical real Wiener space · [T12](FAMILIES_01_15.md#t12) · [T42](FAMILIES_31_45.md#t42)

| Principle | Model under review |
|---|---|
| Structure | Continuous paths on [0,1] starting at zero with the uniform norm, Borel σ-algebra and standard Brownian law. Use continuous linear isomorphisms preserving the law |
| Symmetry | Sign reversal preserves the law. Cameron–Martin translations preserve the measure class |
| Dimension | Infinite-dimensional path space. The Cameron–Martin Hilbert space consists of absolutely continuous paths starting at zero with square-integrable derivative |
| Classification | Centered Gaussian finite-dimensional distributions with covariance min(s,t) determine the law on this continuous path space |
| Realization | Evaluation at finitely many times gives I03. General abstract Wiener triples require additional specifications |

**G** Rational-time evaluations generate the Borel σ-algebra. **T** No tensor reconstruction asserted. **Cn** Bounded cylinder functions act on path L². **Sch** Restriction to smaller time intervals induces compatible laws.

**Check.** At times 1/2 and 1 the covariance matrix has rows (1/2,1/2) and (1/2,1). Translating by h(t)=t gives an equivalent but different law since the endpoint mean changes to one.

**Evidence.** Fremlin, *Measure Theory*, vol. 3, chapter 32, on measure algebras, and Bogachev, *Gaussian Measures*, chapters 1–3, on Gaussian laws and Cameron–Martin spaces. The covariance example concerns ordinary real Gaussians. Its link to X10-034 makes no assertion about arithmetic rescaling.
