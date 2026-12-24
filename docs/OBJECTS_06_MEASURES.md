# I01–I04 and I15 · Measures, Gaussian laws and Wiener paths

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

**Range.** In general a measure algebra is a Boolean algebra in which every sequence has a supremum, with a function μ to [0,∞] that is zero exactly at 0 and satisfies μ(sup aₙ)=Σ μ(aₙ) for pairwise disjoint aₙ. The events of any measure space of I01, compared up to null sets, form one, and every measure algebra is isomorphic to one of these. The Borel sets of ℝ modulo Lebesgue null sets have infinite total mass. Arrows are Boolean homomorphisms that preserve μ and suprema of sequences. For finite total mass the second condition follows from the first. For infinite mass it does not. Send A ⊆ ℕ to A, but to A ∪ {∗} if A lies in a fixed nonprincipal ultrafilter. This preserves counting measure, and the images of the singletons do not have supremum ℕ ∪ {∗}. The number μ(A △ B) may be ∞ and is a metric on the classes of finite measure. Some authors ask for total mass one, or only that some finite μ of this kind exists, which excludes the subsets of an uncountable set. The convolution algebra of measures on a group has the same name and is unrelated. The table keeps total mass one.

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

**Range.** In general a Gaussian space is a real vector space with a Gaussian law. On ℝⁿ these are the laws N(m,Σ) of m+Σ^(1/2)Z, where Z has independent standard normal coordinates, m is any vector and Σ any symmetric positive semidefinite matrix. For Σ=0 the law is a point mass. Arrows are affine maps x ↦ Ax+b, which send N(m,Σ) to N(Am+b,AΣAᵀ). Mean and covariance determine the law. Up to invertible affine maps only the dimension and the rank of Σ remain, and a translation leads to the case m=0 of the table. A law on ℝⁿ is Gaussian iff every linear function uᵀx is normal or constant. Normal coordinates alone do not suffice. If Z is standard normal and S an independent fair sign, the coordinates of (Z,SZ) are normal and their sum is zero with probability 1/2. Laws on infinite-dimensional spaces and Gaussian Hilbert spaces, which are closed spaces of centered normal variables in L², stand in [I15](OBJECTS_06_MEASURES.md#i15). The table keeps centered laws on ℝⁿ.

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

**Range.** In general the paths run in ℝᵈ, start at a fixed point and are defined on [0,T] or [0,∞). Subtracting the starting point leads to paths from zero. The law is standard Brownian motion, with covariance min(s,t) times the identity matrix. On [0,∞) the space carries uniform convergence on bounded intervals. One can also use the norm sup abs(ω(t))/(1+t) on the paths from zero with ω(t)/t → 0 for t → ∞, which have full measure. On [0,T] the closure of the smooth paths from zero in a Hölder norm of exponent below 1/2 also has full measure. For paths from zero the Cameron–Martin space is the same for all these norms: the absolutely continuous paths from zero with square-integrable derivative. Arrows are continuous affine maps that push law to law. An abstract Wiener space is a separable Banach space with a centered Gaussian law of full support. [I15](OBJECTS_06_MEASURES.md#i15) defines it, together with Gaussian measures on other spaces. The table keeps d=1, the interval [0,1] and the uniform norm.

| Principle | Model under review |
|---|---|
| Structure | Continuous paths on [0,1] starting at zero with the uniform norm, Borel σ-algebra and standard Brownian law. Use continuous linear isomorphisms preserving the law |
| Symmetry | Sign reversal preserves the law. Cameron–Martin translations preserve the measure class |
| Dimension | Infinite-dimensional path space. The Cameron–Martin Hilbert space consists of absolutely continuous paths starting at zero with square-integrable derivative |
| Classification | Centered Gaussian finite-dimensional distributions with covariance min(s,t) determine the law on this continuous path space |
| Realization | Evaluation at finitely many times gives I03. General abstract Wiener spaces are defined in [I15](OBJECTS_06_MEASURES.md#i15) |

**G** Rational-time evaluations generate the Borel σ-algebra. **T** No tensor reconstruction asserted. **Cn** Bounded cylinder functions act on path L². **Sch** Restriction to smaller time intervals induces compatible laws.

**Check.** At times 1/2 and 1 the covariance matrix has rows (1/2,1/2) and (1/2,1). Translating by h(t)=t gives an equivalent but different law since the endpoint mean changes to one.

**Evidence.** Fremlin, *Measure Theory*, vol. 3, chapter 32, on measure algebras, and Bogachev, *Gaussian Measures*, chapters 1–3, on Gaussian laws and Cameron–Martin spaces. For the weighted norm on paths over [0,∞) see Stroock, *Probability Theory: An Analytic View*, second edition, Ch. 8. The covariance example concerns ordinary real Gaussians. Its link to X10-034 makes no assertion about arithmetic rescaling.

## I15

**Gaussian spaces** · O06-003 · MSC2020 28C20 60G15 46G12

Gaussian measures on vector spaces, abstract Wiener spaces and Gaussian Hilbert spaces · [T12](FAMILIES_01_15.md#t12) · [T42](FAMILIES_31_45.md#t42)

| Principle | Model under review |
|---|---|
| Structure | A real locally convex Hausdorff space E with a Borel probability γ that is inner regular for compact sets, such that every continuous linear f: E → ℝ is normal or almost surely constant. On separable Fréchet spaces the regularity is automatic. Arrows are continuous affine maps that push one law to the other. Up to null sets one also uses affine maps that are measurable and defined on affine subspaces of full measure |
| Symmetry | For mean zero the invertible linear maps defined almost everywhere that preserve γ form the orthogonal group O(H) of the Cameron–Martin space H below |
| Dimension | dim H, which is finite or countably infinite. The support of γ is m plus the closure of H, for the mean m. If H has infinite dimension, the set m+H has measure zero |
| Classification | On a given E the mean and the covariance determine the law. Up to translations and linear maps defined almost everywhere dim H is the only invariant |
| Realization | On ℝⁿ these are the laws of [I03](OBJECTS_06_MEASURES.md#i03), and H is the image of Σ. Brownian path spaces are in [I04](OBJECTS_06_MEASURES.md#i04) |

**G** Finitely many continuous linear functions send γ to a law of I03, and these images determine γ. **T** For a Gaussian Hilbert space 𝓗 the space L² of the σ-algebra that it generates is the Hilbert sum of the symmetric powers of 𝓗. Orthogonal sums become tensor products. **Cn** On complex L²(γ) the multiplications by exp(ig) for g in the space K below and the translations by H, corrected by the square root of the density, satisfy the Weyl relations. **Sch** The images on finite-dimensional quotients of E form a projective system. Whether such a system comes from a countably additive law depends on E as well as on H.

**Mean, covariance and Cameron–Martin space.** There is one m in E with f(m)=∫ f dγ for every continuous linear f. The covariance is R(f,g)=∫ (f−f(m))(g−g(m)) dγ, and ∫ exp(if) dγ=exp(if(m)−R(f,f)/2). Let K be the closure of the functions f−f(m) in the real space L²(γ). For g in K the integral ∫ g(x)(x−m) dγ(x) is a vector h of E, which means f(h)=∫ g·(f−f(m)) dγ for all f. These vectors form H, and h gets the norm of g. This makes H a separable Hilbert space. Translation by h in E preserves the null sets of γ iff h lies in H. Otherwise the translated law and γ are mutually singular. If the vectors eₙ form an orthonormal basis of H, the corresponding gₙ in K are independent standard normal variables, and x=m+Σ gₙ(x)eₙ almost surely.

**Abstract Wiener spaces.** This is the case m=0 of a separable Banach space E=B with support B. Gross starts from an injective continuous linear map j: H → B with dense image, for a separable real Hilbert space H. A Borel law on B with ∫ exp(if) dγ=exp(−‖f∘j‖²/2) for all f in the dual of B exists iff the norm ‖jx‖ on H is measurable in his sense: for every ε>0 there is an orthogonal projection P₀ of finite rank such that, for every orthogonal projection P of finite rank with PP₀=0, the standard normal vector G of the space PH satisfies ‖jG‖>ε with probability below ε. The Cameron–Martin space is then j(H). If B is a Hilbert space, the condition says that j is a Hilbert–Schmidt map.

**Gaussian Hilbert spaces.** This name means a closed linear subspace 𝓗 of the real space L²(Ω,P) of a probability space in which every element is normal with mean zero, the constant 0 included. Arrows are linear isometries, and they preserve all joint laws. Two such spaces are the same iff their Hilbert dimensions agree, and every cardinal occurs. The space K above is an example of dimension dim H.

**Evidence.** Bogachev, *Gaussian Measures* (1998), Chs. 2 and 3, for the measures and their Cameron–Martin spaces, Gross, *Abstract Wiener spaces* (1967), and Dudley, Feldman and Le Cam, *On seminorms and probabilities, and abstract Wiener spaces* (1971), for the condition on the norm, and Janson, *Gaussian Hilbert Spaces* (1997), Chs. 1, 2 and 4, for spaces of random variables and symmetric powers.

**Check.** On an infinite-dimensional Hilbert space H no law satisfies ∫ exp(i⟨h,x⟩) dγ(x)=exp(−‖h‖²/2) for all h. For orthonormal eₙ the numbers ⟨eₙ,x⟩ tend to 0 for every x, so the integrals tend to 1, and the right side is exp(−1/2). For H=ℓ² let B be the completion for the norm with square Σ xₙ²/n². With independent standard normal gₙ the sum Σ gₙ²/n² has mean π²/6, so it is almost surely finite, and the law exists on B. The sum Σ gₙ² is almost surely infinite, since the mean of exp(−Σ gₙ²) over n ≤ N is 3^(−N/2).
