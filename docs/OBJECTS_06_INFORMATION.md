# I07–I10, I13 and I16 · Information, Fisher geometry and entropy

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

**Range.** In general a statistical model is a family of probability laws on a measurable space, indexed by the points θ of a smooth k-manifold. It is regular if the laws have densities p_θ for one σ-finite measure ν, different θ give different laws and θ ↦ √p_θ is a smooth immersion into the real space L²(ν). The Fisher metric is four times the pullback of the inner product of L²(ν), with entries ∫ ∂ᵢp ∂ⱼp/p dν. Two models are the same if a diffeomorphism of the parameters and an isomorphism of the sample spaces up to null sets match the laws. The normal laws on ℝ have the metric (dm²+2dσ²)/σ² for mean m and σ>0. The uniform laws on [0,θ] are not regular, since the squared distance from √p_θ to √p_(θ+h) is of order h. The simplex and the bound k ≤ n−1 belong to finite sample spaces. In a second meaning a statistical manifold has a metric g and a torsion-free connection ∇ with ∇g symmetric. [I16](OBJECTS_06_INFORMATION.md#i16) defines it, and models whose scores have smooth third moments give examples. The table keeps finite sample spaces and positive laws.

| Principle | Model under review |
|---|---|
| Structure | A smooth embedded k-dimensional submanifold of the positive n-outcome simplex. Use changes of coordinates and outcome relabellings. An abstract manifold with an independently chosen statistical connection is defined in [I16](OBJECTS_06_INFORMATION.md#i16) |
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

**Range.** The name has several uses, which Usages below defines. In the use of the table the points are in general the countable measurable partitions of finite entropy of a probability space, two of them being equal if their blocks agree up to null sets. The formula VI is a complete metric on them, and it is separable if the probability space is standard. Arrows are the pullbacks of partitions along measure-preserving maps. They preserve VI. Two of these spaces are the same if they correspond under an isomorphism of the measure algebras in [I02](OBJECTS_06_MEASURES.md#i02). The Dimension row needs a finite measure algebra. Otherwise the space is infinite, and its covering dimension may be zero or positive. On the integers n ≥ 1 with masses 2^(−n) the space is compact of covering dimension zero. On [0,1] with Lebesgue measure the partitions into [0,t] and (t,1] for 0 ≤ t ≤ 1/2 form an arc, so the space contains a homeomorphic copy of an interval and its covering dimension is positive. The table keeps finite spaces with positive masses.

| Principle | Model under review |
|---|---|
| Structure | Fix a finite probability space with positive mass at each outcome. Use its unordered partitions with VI(P,Q)=H(P given Q)+H(Q given P). Compare via measure-preserving relabellings |
| Symmetry | Permuting equal-mass outcomes gives isometries |
| Dimension | Finite metric space of covering dimension zero |
| Classification | VI vanishes exactly for identical partitions. In the presence of null outcomes first quotient by almost-sure agreement |
| Realization | Block labels define random variables. Their joint law is represented by the common refinement |

**G** Intersection masses determine conditional entropies. **T** No tensor fiber functor selected. **Cn** Block indicators generate finite commutative subalgebras. **Sch** Refinement induces pullback of functions on blocks.

**Usages.** The four rows are of different kinds: a metric space, a region in a vector space, a category with a function on its arrows, and a preordered set.

| Usage | Objects | Maps and sameness |
|---|---|---|
| Partitions with VI, the use of the table | The countable partitions of finite entropy of one probability space | Pullbacks along measure-preserving maps |
| Joint entropies of n random variables | The space ℝ^(2ⁿ−1) with one coordinate for every nonempty S ⊆ {1,…,n}, and in it the region of the vectors S ↦ H(X_S) for jointly distributed discrete variables X₁,…,Xₙ of finite entropy. The closure of this region is a convex cone | Permutations of the variables. Two systems give the same point iff all their joint entropies agree |
| Laws with their entropy | Finite sets with a probability law p and the number H(p) of [I13](OBJECTS_06_INFORMATION.md#i13) | Measure-preserving maps p → q with the loss H(p)−H(q) ≥ 0, which adds up under composition. The isomorphisms are the relabellings that match the masses |
| Thermodynamic state spaces | A set Γ of states with scaled copies tΓ for t>0, finite products of these and a preorder ≺, read as adiabatic accessibility. Lieb and Yngvason show that their axioms, together with the hypothesis that any two states of equal total scale are comparable, give a function S on Γ such that (t₁X₁,…) ≺ (u₁Y₁,…) iff Σ tᵢS(Xᵢ) ≤ Σ uⱼS(Yⱼ), whenever Σ tᵢ=Σ uⱼ | Bijections Γ → Γ′ that preserve and reflect ≺ after extension to scaled copies and products. The function S is unique up to aS+b with a>0 |

**Check.** The conditional chain rule and conditioning inequality give H(P given R) ≤ H(Q given R)+H(P given Q). Adding the reversed inequality proves the triangle bound. On four equiprobable outcomes, crossing binary partitions 12/34 and 13/24 each have entropy log 2 but VI equals 2 log 2.

## I13

**Shannon entropy** · O06-013 · MSC2020 94A17 62B10

Shannon entropy as an invariant · [T40](FAMILIES_31_45.md#t40) · [T12](FAMILIES_01_15.md#t12)

| Principle | Model under review |
|---|---|
| Structure | H(p)=−Σ pᵢ log pᵢ with natural logarithms and zero contribution from zero masses. Use finite laws and deterministic coarse-grainings |
| Symmetry | Relabelling leaves H unchanged |
| Dimension | Entropy is in nats. For a real random variable X the Rényi information dimension, when defined, is the limit of H(floor(mX))/log m as integers m tend to infinity, see [ZD12](CLASSIFIERS_03_GROWTH.md#zd12) for random vectors and for lower and upper values |
| Classification | Entropy is not a complete invariant of laws or partitions. On n outcomes its maximum log n is attained only by the uniform law |
| Realization | Deterministic merging decreases or preserves H. Entropy differences along nested partitions are conditional entropies |

**G** Weighted block masses suffice for each H. **T** Independent product laws have additive H. **Cn** For diagonal states von Neumann entropy reduces to H. **Sch** Pushforward gives coarse block masses but loses within-block probabilities.

**Check.** Every finite-support real law has information dimension zero since quantized entropy is bounded. For X uniform on [0,1) the m bins each have mass 1/m, hence entropy log m and information dimension one. This is a property of a law under quantization, distinct from the dimension of its parameter space.

**Evidence and scope.** See Amari–Nagaoka, *Methods of Information Geometry*, Chs. 2–3, Cover–Thomas, *Elements of Information Theory*, Ch. 2, Meilă, *Comparing clusterings—an information based distance* (2007), and Rényi, *On the dimension and entropy of probability distributions* (1959). The table of I10 works one use of the name entropy spaces, and its Usages define three others. For partitions of finite entropy see Rokhlin, *Lectures on the entropy theory of measure-preserving transformations* (1967), for joint entropies Yeung, *A framework for linear information inequalities* (1997), and Zhang and Yeung, *A non-Shannon-type conditional inequality of information quantities* (1997), for the loss of entropy Baez, Fritz and Leinster, *A characterization of entropy in terms of information loss* (2011), and for thermodynamic state spaces Lieb and Yngvason, *The physics and mathematics of the second law of thermodynamics* (1999). No identification of the four with each other or with gravitational entropy is assumed.

## I16

**statistical manifolds** · O06-008 · MSC2020 53B12 62B11 53A15

Manifolds with a metric, a connection and a symmetric cubic form · [T13](FAMILIES_01_15.md#t13) · [T40](FAMILIES_31_45.md#t40)

| Principle | Model under review |
|---|---|
| Structure | A smooth manifold M with a Riemannian metric g and a torsion-free connection ∇ on its tangent bundle such that C(X,Y,Z)=(∇_X g)(Y,Z) is symmetric in X, Y, Z. The pair (g,C) with any symmetric cubic form C is the same information, by g(∇_X Y,Z)=g(∇⁰_X Y,Z)−C(X,Y,Z)/2 with the Levi-Civita connection ∇⁰. Maps are smooth immersions that pull metric and cubic form back to metric and cubic form |
| Symmetry | Diffeomorphisms that preserve g and C, and hence ∇ and its dual |
| Dimension | Real dimension k. At a point the metrics form an open cone in dimension k(k+1)/2 and the cubic forms a space of dimension k(k+1)(k+2)/6 |
| Classification | Two are the same iff a diffeomorphism matches g and C. For C=0 this is Riemannian geometry with ∇=∇⁰. The connection ∇ is flat iff its dual is flat, and then g has the entries ∂ᵢ∂ⱼψ for a function ψ in local affine coordinates of ∇ |
| Realization | A regular model of [I08](OBJECTS_06_INFORMATION.md#i08) whose scores have smooth third moments gives g_ij=E[∂ᵢl ∂ⱼl] and C_ijk=E[∂ᵢl ∂ⱼl ∂ₖl] with l=log p. By a theorem of Lê every M is induced by an immersion into the positive laws on a countable set, and on a finite set if M is compact |

**G** Tangent vectors test g(v,v) and C(v,v,v), which determine both forms by polarization. A submanifold inherits both. **T** Products of manifolds carry the sums of the metrics and of the cubic forms, as independent experiments do. **Cn** For a model the scores are vectors in L² of the law. The forms g and C alone determine no algebra of observables. **Sch** g and C are tensor fields, so structures on the members of an open cover glue if they agree on overlaps.

**Dual connections.** The dual ∇′ of ∇ is defined by X g(Y,Z)=g(∇_X Y,Z)+g(Y,∇′_X Z). It is torsion-free, its cubic form is −C, and (∇+∇′)/2=∇⁰. The connection ∇^(α) with cubic form αC gives ∇⁰ for α=0, ∇ for α=1 and ∇′ for α=−1. For a model these are the Levi-Civita, the exponential and the mixture connection. Signs of C and α differ in the literature. In affine differential geometry g may be any nondegenerate symmetric form. For the laws equivalent to a given one Pistone and Sempi construct a Banach manifold in place of M.

**Evidence.** Lauritzen, *Statistical manifolds*, in *Differential Geometry in Statistical Inference* (1987), and Kurose, *Dual connections and affine geometry* (1990), for the definition, Amari and Nagaoka, *Methods of Information Geometry*, Chs. 2–3, for the connections of a model, Lê, [Monotone invariants and embeddings of statistical manifolds](https://arxiv.org/abs/math/0506163), and Ay, Jost, Lê and Schwachhöfer, *Information Geometry* (2017), for the realization by models, and Pistone and Sempi, *An infinite-dimensional geometric structure on the space of all the probability measures equivalent to a given one* (1995).

**Check.** For the Bernoulli laws with success probability s the moments give g=1/(s(1−s)) and C=(1−2s)/(s²(1−s)²) in the coordinate s. Here C=−dg/ds, so s is an affine coordinate for ∇^(−1). In the coordinate θ=log(s/(1−s)) they give g=s(1−s) and C=dg/dθ, so θ is an affine coordinate for ∇^(1). On the Euclidean plane let ∇ be the connection whose only nonzero derivative of constant basis fields is ∇_{e₁}e₁=e₂. It is torsion-free, but (∇_{e₁}g)(e₁,e₂)=−1 and (∇_{e₂}g)(e₁,e₁)=0, so C is not symmetric.
