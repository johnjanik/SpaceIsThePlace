# J09–J11 and J15–J16 · Convex sets and spaces, valuations and integral geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

J-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## J09

**convex sets** · O07-009 · MSC2020 52A20

Compact convex subsets of Euclidean space · [T24](FAMILIES_16_30.md#t24) · [T15](FAMILIES_01_15.md#t15)

**Range.** In general a convex set is a subset C of a real vector space E of any dimension that contains (1−t)x+ty for all x, y ∈ C and 0 ≤ t ≤ 1. It may be empty, unbounded or not closed. Maps preserve these combinations. Two convex sets are the same if a bijection does so, and for nonempty sets it extends to an affine isomorphism of the affine hulls. The Classification row needs closed sets. For nonempty C in a locally convex Hausdorff space and continuous linear u let h(u) be the supremum of u on C, with values in (−∞,+∞]. The half-spaces u ≤ h(u) intersect in the closure of C, and an open disc has the same h as its closure. In ℝⁿ the function h is finite exactly if C is bounded, and then it is continuous. The sum of the closed sets {xy ≥ 1, x > 0} and {y=0} is not closed, while h of a sum is always the sum of both functions. In a metric space shortest paths between any two points of C must exist and all lie in C. A weaker version asks for one path in C and admits a closed hemisphere of S². For abstract mixing see [J16](OBJECTS_07_CONVEX.md#j16). The table takes nonempty compact sets in ℝⁿ.

| Principle | Model under review |
|---|---|
| Structure | Nonempty compact convex subsets of ℝⁿ with affine maps into other such sets. Include lower-dimensional sets |
| Symmetry | Affine automorphisms in the affine hull. Euclidean congruence uses a smaller group |
| Dimension | Dimension of the affine hull, possibly zero |
| Classification | In fixed coordinates the support function h(u)=max over x in K of u·x determines K by intersecting the half-spaces u·x ≤ h(u) |
| Realization | Minkowski addition becomes addition of support functions |

**G** Linear functionals test supporting hyperplanes. **T** No fiber functor fixed. **Cn** Each h is a continuous real function on the unit sphere. **Sch** No canonical coefficient theory specified.

**Check.** For a segment from a to b the support value is the larger of u·a and u·b. The two endpoints alone give the same values, so if convexity is dropped only the closed convex hull is recovered.

## J10

**valuations** · O07-010 · MSC2020 52B45 53C65

Continuous Euclidean-invariant valuations · [T24](FAMILIES_16_30.md#t24)

**Range.** In general a valuation is a function V from a family 𝒮 of sets with ∅ ∈ 𝒮 to a commutative monoid, with V(∅)=0 and V(K∪L)+V(K∩L)=V(K)+V(L) whenever K, L, K∪L and K∩L lie in 𝒮. Two are the same if they agree on 𝒮. Usual families are the compact convex sets in ℝⁿ, the convex polytopes, and their finite unions. Continuity and invariance are extra conditions, and Hadwiger’s theorem needs both. Continuous real translation-invariant valuations on compact convex sets are sums of homogeneous parts of degree 0 to n, by a theorem of McMullen. For n ≥ 2 they form a space of infinite dimension, since the widths in nonparallel directions are linearly independent. Without continuity let V(P) be the sum of ℓ(e)⊗α(e) over the edges e of a convex polytope P in ℝ³, with length ℓ and dihedral angle α, in the tensor product ℝ ⊗ ℝ/πℤ of abelian groups, and zero for dim P < 3. This Dehn invariant is a valuation invariant under motions. It is zero on all boxes and nonzero on the regular tetrahedron, so it is no combination of V₀ to V₃. The table requires continuity and invariance under all motions.

| Principle | Model under review |
|---|---|
| Structure | Real functions V on compact convex sets, zero on ∅, with V(K∪L)+V(K∩L)=V(K)+V(L) whenever the union is convex. Require Hausdorff continuity on nonempty sets and invariance under all Euclidean motions |
| Symmetry | Translations and orthogonal transformations preserve each such V |
| Dimension | The vector space of these functionals on ℝⁿ has dimension n+1. This is independent of a particular body’s dimension |
| Classification | Hadwiger’s theorem gives a unique linear combination of intrinsic volumes V₀ through Vₙ. Under positive dilation Vⱼ has degree j |
| Realization | Evaluate the tuple of intrinsic volumes to obtain shape invariants. This notion of valuation concerns convexity, distinct from field valuations |

**G** Balls of varying radius separate the coefficients by polynomial degree. **T** No tensor category specified. **Cn** Real functions on the space of bodies require no operator completion. **Sch** Inclusion–exclusion is a scalar identity without a chosen sheaf enhancement.

**Check.** For two overlapping intervals [0,2] and [1,3], length gives 3+1=2+2. Euler characteristic gives 1+1=1+1. Dilation changes length but leaves Euler characteristic unchanged.

## J11

**integral geometry** · O07-011 · MSC2020 53C65 52A22

Planar Crofton formula · [T24](FAMILIES_16_30.md#t24) · [T15](FAMILIES_01_15.md#t15)

**Range.** In general integral geometry integrates quantities of M ∩ ξ over all members ξ of a family of subsets with a measure on the family, and it studies the transform that integrates a function over each ξ. [J15](OBJECTS_07_CONVEX.md#j15) defines these data and says when two of them are the same. It states the Crofton formulas for k-planes in ℝⁿ, the kinematic formula for moving bodies and the inversion of the Radon transform. The table is the case of lines in the plane. Its measure dt dθ is π times the measure used in J15, where directions have total mass one. The interior of K is needed. For a segment of length ℓ half the integral of the count is ℓ, while the perimeters of bodies that shrink to the segment tend to 2ℓ. The table takes one convex body in the plane.

| Principle | Model under review |
|---|---|
| Structure | For a planar compact convex body K with interior, integrate the number of intersections of its boundary with an unoriented line. Write lines as x·(cos θ,sin θ)=t with 0 ≤ θ < π and t real |
| Symmetry | Euclidean motions preserve the line measure dt dθ |
| Dimension | The space of lines has dimension two. The resulting perimeter scales with degree one |
| Classification | Fix the measure normalization. Perimeter equals half the integral of the intersection count. Exceptional supporting lines do not affect the integral |
| Realization | For each direction the count is two at almost every offset in the projection interval. Integrating over offsets gives twice the width. Thus perimeter is the integral of widths over θ |

**G** A moving line probes one-dimensional slices. **T** No tensor data chosen. **Cn** The integral gives a scalar observable and loses the direction profile. **Sch** Incidence projections organize the slices. No categorical integral transform assumed.

**Check.** For a radius R disk, each angle gives an offset interval of length 2R. Half of 2·2R·π gives 2πR. In the usual planar intrinsic-volume normalization perimeter is 2V₁ in J10.

**Evidence.** See Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, on support functions, Rockafellar, *Convex Analysis* (1970), on unbounded convex sets, Hadwiger, *Vorlesungen über Inhalt, Oberfläche und Isoperimetrie*, on invariant valuations, McMullen, *Valuations and Euler-type relations on certain classes of convex polytopes* (1977), and Klain and Rota, *Introduction to Geometric Probability* (1997), on valuations in general, Neumann, [Hilbert’s 3rd Problem and invariants of 3-manifolds](https://arxiv.org/abs/math/9712226), on the Dehn invariant, and Santaló, *Integral Geometry and Geometric Probability*, on planar Crofton formulas. The chosen line measure and the disk computation fix the numerical factor.

## J15

**integral geometry** · O07-011 · MSC2020 53C65 52A22 44A12

Invariant measures, kinematic formulas and Radon transforms · [T24](FAMILIES_16_30.md#t24) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Spaces X and Ξ with an incidence relation, a measure dξ on Ξ and for each ξ a measure on the points of X incident with ξ. For M ⊂ X integrate over Ξ a quantity of M ∩ ξ, such as the Euler characteristic, a volume or a valuation of [J10](OBJECTS_07_CONVEX.md#j10). A function f on X has the transform f̂, where f̂(ξ) is the integral of f over ξ. Isomorphisms are bijections of X and of Ξ that match incidence and measures |
| Symmetry | In the homogeneous case a locally compact group G acts transitively on X and on Ξ and preserves all data. The map f ↦ f̂ then commutes with G |
| Dimension | The k-planes in ℝⁿ form a manifold of dimension (k+1)(n−k), which is two for the lines of [J11](OBJECTS_07_CONVEX.md#j11) and four for lines in ℝ³. The group of Euclidean motions has dimension n(n+1)/2 |
| Classification | The formulas depend on the normalization of the measures. In the formulas below a measure on k-planes or motions is the product of total mass one for directions or rotations and Lebesgue measure for translations |
| Realization | Crofton and kinematic formulas express the integrals by intrinsic volumes. The Radon transform returns an integrable function on ℝⁿ, n ≥ 2, from its integrals over hyperplanes |

**G** The incidence relation is a subset of X × Ξ with two projections. A function on X is pulled back to it and integrated along the fibers over Ξ. **T** In the homogeneous case the transform is an intertwining map between function representations of G. No fiber functor is fixed. **Cn** For n ≥ 2 the mean of Rf over the hyperplanes through x is the convolution of f with a multiple of 1/∥x∥, an elliptic pseudodifferential operator of order 1−n. **Sch** Pullback and proper pushforward along the two projections act in the same way on constructible functions and sheaves, with the Euler characteristic in place of the measure.

**Invariant measures.** Let Ξ=G/H for a closed subgroup H of a locally compact group G. A nonzero G-invariant Radon measure on Ξ exists exactly if the modular functions of G and H agree on H, and it is unique up to a factor. For Euclidean motions the lines of the plane have one. For all area-preserving affine maps they have none. On the lines y=ax+b the maps (x,y) ↦ (x,y+cx+d) leave only the multiples of da db, and (x,y) ↦ (sx,y/s) sends (a,b) to (a/s²,b/s) with Jacobian s⁻³.

**Formulas in ℝⁿ.** Let κᵢ be the volume of the unit ball in ℝⁱ and c(j;p,r)=p!κₚ r!κᵣ/(j!κⱼ n!κₙ). Let K and L be compact convex sets with the intrinsic volumes Vⱼ of [J10](OBJECTS_07_CONVEX.md#j10), and let 0 ≤ j ≤ k ≤ n. The Crofton formula over the k-planes E is ∫Vⱼ(K∩E)dE = c(j;p,k)Vₚ(K) with p=n+j−k. The principal kinematic formula over the motions g is ∫Vⱼ(K∩gL)dg = Σ c(j;p,r)Vₚ(K)Vᵣ(L), summed over p+r=n+j with p, r ≤ n. Both extend by additivity to finite unions of compact convex sets. On a homogeneous space G/K₀ let G be unimodular and K₀ compact, and take an invariant Riemannian metric and compact submanifolds M and N with dim M+dim N ≥ dim G/K₀. The integral of vol(M∩gN) over G is then the integral over M × N of a function of the two tangent spaces. This function is constant if K₀ acts transitively on the tangent subspaces of dimension dim M, as for spaces of constant curvature.

**Radon transform.** For an integrable function f on ℝⁿ, n ≥ 2, and a unit vector u let Rf(u,t) be the integral of f over the hyperplane u·x=t. It exists for almost all t. Its Fourier transform in t is the restriction of the Fourier transform of f to the line ℝu, so Rf determines f almost everywhere. For n=3 and smooth f with compact support f(x)=−(1/8π²)Δ∫Rf(u,u·x)du over the unit sphere. Integrability is needed. By Zalcman there is a nonzero continuous function on ℝ² that has integral zero over every line. On S² the integrals over great circles determine only the even part of a continuous function. The geodesics of a Riemannian manifold give a transform of the same kind without a group.

**Evidence.** Santaló, *Integral Geometry and Geometric Probability* (1976), for invariant measures. Schneider and Weil, *Stochastic and Integral Geometry* (2008), Section 5.1, for the formulas in ℝⁿ with this normalization. Howard, *The Kinematic Formula in Riemannian Homogeneous Spaces* (1993). Helgason, *Integral Geometry and Radon Transforms* (2011). Zalcman, *Uniqueness and Nonuniqueness for the Radon Transform* (1982). Schapira, *Tomography of constructible functions* (1995), for the transform with Euler characteristic.

**Loss.** The integrals in the Crofton and kinematic formulas depend on intrinsic volumes only, and these do not determine a convex body. The unit square has perimeter 4 and area 1. Some ellipse has the same two values, since the perimeters of the ellipses of area 1 take every value from 2√π on.

**Check.** For balls of radii r and s in ℝⁿ the motions g with rB ∩ gsB ≠ ∅ have measure κₙ(r+s)ⁿ. With Vₚ(rB)=C(n,p)κₙrᵖ/κₙ₋ₚ and the binomial coefficients C(n,p) the kinematic formula for j=0 gives the binomial expansion of this number. The indicator function of the unit ball in ℝ³ has Rf(u,t)=π(1−t²) for −1 ≤ t ≤ 1 and zero elsewhere. The integral over u is 4π²(1−r²/3) for r=∥x∥<1 and 8π²/(3r) for r>1, with Laplacians −8π² and 0, so the inversion formula returns 1 and 0.

## J16

**convex sets** · O07-009 · MSC2020 52A01 08C15 18C15

Convex spaces with an abstract operation of mixing · [T24](FAMILIES_16_30.md#t24) · [T12](FAMILIES_01_15.md#t12)

| Principle | Model under review |
|---|---|
| Structure | A set X with a binary operation +ₜ for every real t with 0 ≤ t ≤ 1, read as x +ₜ y = tx+(1−t)y. Require x +₁ y = x, x +ₜ x = x, x +ₜ y = y +₁₋ₜ x and (x +ₛ y) +ₜ z = x +ₛₜ (y +ᵣ z) with r=t(1−s)/(1−st) for st<1. Maps preserve all operations |
| Symmetry | Bijections that preserve all operations. Preserving midpoints alone is weaker, since an additive map ℝ → ℝ that is not linear does so |
| Dimension | For a convex subset of a vector space the dimension of its affine hull. For other convex spaces no dimension is fixed. The largest cancellative quotient has one, and it can be a point although X has two elements |
| Classification | X is isomorphic to a convex subset of a real vector space exactly if it is cancellative, so that x +ₜ y = x +ₜ z with 0<t<1 implies y=z. The embedding is unique up to an affine isomorphism of the affine hulls. Every set with an associative, commutative and idempotent product is a convex space with x +ₜ y = xy for 0<t<1 |
| Realization | The probability measures with finite support on a set S form the simplex on S, and its maps to X are the maps S → X. For S=X the identity gives the mean value map onto X, so every X is a quotient of a convex subset of a vector space |

**G** The interval [0,1] represents pairs of points, and the simplex with k+1 vertices represents (k+1)-tuples. **T** Maps of two variables that preserve mixtures in each variable are represented by a tensor product with the one-point space as unit. No fiber functor to vector spaces is fixed. **Cn** The states of a unital C*-algebra form a cancellative convex space, for M₂(ℂ) a closed ball in ℝ³. **Sch** The axioms are equations, so limits and sheaves of convex spaces are formed on the underlying sets. A topology is extra data.

**Cancellation.** If x +ₜ y = x +ₜ z holds for one t with 0<t<1, it holds for every such t. Mixing both sides with x gives all larger values. For smaller ones let w be the common value, s=1/(2−t) and u=st=t/(2−t)<t. Then x +ᵤ y = w +ₛ y and x +ᵤ z = w +ₛ z, and both are the mixture of x, y, z with weights u, (1−t)/(2−t), (1−t)/(2−t). So equality holds for u, and repetition reaches every smaller value.

**Embedding.** For cancellative X take 0 and the pairs (a,x) with a real and positive, and put (a,x)+(b,y)=(a+b, x +ₜ y) with t=a/(a+b). This is a commutative monoid with cancellation on which the positive real numbers act. It lies in its group of differences, a real vector space, and x ↦ (1,x) is the embedding.

**Examples.** The extended real line is a convex space if for 0<t<1 every mixture with −∞ is −∞ and every other mixture with +∞ is +∞. It is not cancellative. The algebras of the monad of Radon probability measures on compact Hausdorff spaces are the compact convex subsets of locally convex Hausdorff spaces, by a theorem of Świrszcz.

**Evidence.** Stone, *Postulates for the barycentric calculus* (1949), Neumann, *On the quasivariety of convex subsets of affine spaces* (1970), and Fritz, [Convex spaces I: Definition and examples](https://arxiv.org/abs/0903.5522) (2009), for the axioms and the embedding. Barycentric algebra is another name for the structure. Świrszcz, *Monadic functors and convexity* (1974), for the compact case. Baez, Lynch and Moeller, [Compositional Thermostatics](https://arxiv.org/abs/2111.10315) (2021), use convex spaces as spaces of thermodynamic states.

**Loss.** The family of all convex subsets of X does not determine the operations. On [0,1] the map x ↦ x² carries convex subsets to convex subsets in both directions and moves the midpoint 1/2 of 0 and 1 to 1/4. Axiomatic theories of convexity that keep only a family of subsets closed under intersections and unions of chains are therefore a different notion.

**Check.** On {0,1} put x +ₜ y = xy for 0<t<1, x +₁ y = x and x +₀ y = y. The axioms hold, and 0 +ₜ 0 = 0 +ₜ 1 = 0, so this convex space lies in no vector space. It is the quotient of [0,1] that sends 1 to 1 and every t<1 to 0. Its largest cancellative quotient is a point.
