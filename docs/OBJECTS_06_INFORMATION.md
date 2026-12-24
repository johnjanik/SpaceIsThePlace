# I07–I10 and I13 · Information, Fisher geometry and entropy

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

I-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## I07

**information geometry** · O06-007 · MSC2020 62B11 62B10

Information geometry through relative entropy · [T40](FAMILIES_31_45.md#t40) · [T12](FAMILIES_01_15.md#t12)

| Principle | Model under review |
|---|---|
| Structure | On strictly positive finite probability vectors use D(p∥q)=Σ pᵢ log(pᵢ/qᵢ) in nats. Use stochastic maps taking the interior to the interior |
| Symmetry | Outcome relabellings preserve the divergence |
| Dimension | Affine dimension n−1 for n outcomes |
| Classification | Zero divergence detects equality. A single divergence value cannot recover the pair |
| Realization | The log-sum inequality makes D nonincreasing under coarse-graining. Its diagonal second variation gives I09 |

**G** Binary questions probe event probabilities. **T** Independent products make D additive but do not specify a fiber functor. **Cn** Diagonal density matrices give the commuting quantum example. **Sch** Pushforward sums coordinates over fibers.

**Check.** Merging the first two outcomes of (1/2,1/4,1/4) and (1/4,1/2,1/4) gives the same binary vector. Their original divergence is log(2)/4. Also D can be asymmetric, so it is not a distance.

## I08

**statistical manifolds** · O06-008 · MSC2020 53B12 62B11

Regular finite statistical models · [T40](FAMILIES_31_45.md#t40) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | A smooth embedded k-dimensional submanifold of the positive n-outcome simplex. Use changes of coordinates and outcome relabellings. An abstract manifold with an independently chosen statistical connection requires further data |
| Symmetry | Model-preserving relabellings act by Fisher isometries |
| Dimension | Intrinsic real k ≤ n−1 distinct from the raw parameter count |
| Classification | Coordinate changes leave the image model unchanged. An isometry of abstract Fisher manifolds alone need not identify the statistical experiments |
| Realization | Pull the metric of I09 back along the model embedding |

**G** Parameter curves determine score vectors by differentiating log probabilities. **T** Independent samples give product models. **Cn** Each law defines an expectation state on diagonal observables. **Sch** Local likelihood functions must agree under chart changes.

**Check.** For the Bernoulli model with success probability exp(a+b)/(1+exp(a+b)), the two parameter derivatives agree. Its parameter Fisher matrix has rank one. Only a+b is identifiable, so the image is one-dimensional.

## I09

**Fisher--Rao geometries** · O06-009 · MSC2020 53B12 62B11

Fisher–Rao metric on the positive simplex · [T40](FAMILIES_31_45.md#t40) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | For tangent vectors u,v with zero coordinate sums, gₚ(u,v)=Σ uᵢvᵢ/pᵢ. Use Riemannian isometries |
| Symmetry | Outcome permutations preserve g |
| Dimension | Real and Hausdorff dimensions n−1 for the intrinsic length metric |
| Classification | The square-root map p ↦ 2√p identifies this model isometrically with the positive orthant of the radius-two sphere |
| Realization | Intrinsic distance is 2 arccos(Σ √(pᵢqᵢ)). The shorter great-circle arc stays in the positive orthant |

**G** The second derivative at t=0 of D(p+tu∥p) equals gₚ(u,u). **T** Independent observations add Fisher information. **Cn** The square roots are positive unit vectors before rescaling by two. **Sch** At every boundary face some coefficient 1/pᵢ of g blows up. In the coordinates 2√pᵢ the metric extends. For a family of laws with densities p(x;θ) the Fisher metric is g_ij = E[∂ᵢ log p ∂ⱼ log p]. The normal laws on ℝ give a hyperbolic plane. By Chentsov’s theorem the Fisher metric is, up to a factor, the only one on finite models that is invariant under sufficient statistics. The exponential and the mixture connection on the simplex are flat and dual to each other for this metric.

**Check.** For a Bernoulli parameter s, g=ds²/(s(1−s)). Integrating gives coordinate 2 arcsin √s. Thus its Hausdorff dimension is one, whereas [I06](OBJECTS_06_TRANSPORT.md#i06) gives two for W₂ on the same interval.

## I10

**entropy spaces** · O06-010 · MSC2020 94A17 62H30

Entropy spaces interpreted as finite partitions with variation of information · [T40](FAMILIES_31_45.md#t40) · [T11](FAMILIES_01_15.md#t11)

| Principle | Model under review |
|---|---|
| Structure | Fix a finite probability space with positive mass at each outcome. Use its unordered partitions with VI(P,Q)=H(P given Q)+H(Q given P). Compare via measure-preserving relabellings |
| Symmetry | Permuting equal-mass outcomes gives isometries |
| Dimension | Finite metric space of covering dimension zero |
| Classification | VI vanishes exactly for identical partitions. In the presence of null outcomes first quotient by almost-sure agreement |
| Realization | Block labels define random variables. Their joint law is represented by the common refinement |

**G** Intersection masses determine conditional entropies. **T** No tensor fiber functor selected. **Cn** Block indicators generate finite commutative subalgebras. **Sch** Refinement induces pullback of functions on blocks.

**Check.** The conditional chain rule and conditioning inequality give H(P given R) ≤ H(Q given R)+H(P given Q). Adding the reversed inequality proves the triangle bound. On four equiprobable outcomes, crossing binary partitions 12/34 and 13/24 each have entropy log 2 but VI equals 2 log 2.

## I13

**Shannon entropy** · O06-013 · MSC2020 94A17 62B10

Shannon entropy as an invariant · [T40](FAMILIES_31_45.md#t40) · [T12](FAMILIES_01_15.md#t12)

| Principle | Model under review |
|---|---|
| Structure | H(p)=−Σ pᵢ log pᵢ with natural logarithms and zero contribution from zero masses. Use finite laws and deterministic coarse-grainings |
| Symmetry | Relabelling leaves H unchanged |
| Dimension | Entropy is in nats. For a real random variable X the Rényi information dimension, when defined, is the limit of H(floor(mX))/log m as integers m tend to infinity |
| Classification | Entropy is not a complete invariant of laws or partitions. On n outcomes its maximum log n is attained only by the uniform law |
| Realization | Deterministic merging decreases or preserves H. Entropy differences along nested partitions are conditional entropies |

**G** Weighted block masses suffice for each H. **T** Independent product laws have additive H. **Cn** For diagonal states von Neumann entropy reduces to H. **Sch** Pushforward gives coarse block masses but loses within-block probabilities.

**Check.** Every finite-support real law has information dimension zero since quantized entropy is bounded. For X uniform on [0,1) the m bins each have mass 1/m, hence entropy log m and information dimension one. This is a property of a law under quantization, distinct from the dimension of its parameter space.

**Evidence and scope.** See Amari–Nagaoka, *Methods of Information Geometry*, Chs. 2–3, Cover–Thomas, *Elements of Information Theory*, Ch. 2, Meilă, *Comparing clusterings—an information based distance* (2007), and Rényi, *On the dimension and entropy of probability distributions* (1959). I10 is one explicit interpretation of the inventory label. No identification with thermodynamic state spaces or gravitational entropy is assumed.
