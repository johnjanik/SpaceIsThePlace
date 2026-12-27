# Berkovich, rigid and adic spaces, with one closed disc as an example

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

The tables fix a complete nontrivially valued non-Archimedean field K and work with strict K-affinoid algebras A. The paragraphs named Range and [Z21](OBJECTS_13_AFFINOIDS.md#z21) go beyond this. For the shared example A = K⟨T⟩ consists of series whose coefficients tend to zero. Write A° for power-bounded elements.

## Z14

**Berkovich spaces and spectra** · O13-003 · MSC2020 14G22 46S10

Berkovich affinoid spectrum ℳ(A) · [T28](FAMILIES_16_30.md#t28) · [T29](FAMILIES_16_30.md#t29)

**Range.** In general A is any commutative Banach ring, and [Z21](OBJECTS_13_AFFINOIDS.md#z21) defines its spectrum, with ℤ as example. For a Banach algebra over K a bounded multiplicative seminorm extends the absolute value of K automatically. Berkovich allows affinoid algebras with arbitrary radii, that is quotients of K{r₁⁻¹T₁,…,r_n⁻¹T_n} for real rᵢ > 0, and a trivially valued K. Then the Krull dimension in the Dimension row can be too small. If no power rᵐ with m ≥ 1 is a value of K, the series Σ aᵢTⁱ over i ∈ ℤ with |aᵢ|rⁱ → 0 for i → ±∞ form a field. Its spectrum is one point, whose completed residue field is not finite over K, and its analytic dimension is one. In general the analytic dimension is the Krull dimension after a complete extension of K that makes the algebra strict. The table takes strict affinoid algebras over a nontrivially valued K.

| Principle | Model under review |
|---|---|
| Structure | Points are bounded multiplicative real-valued seminorms extending the absolute value of K. Use the topology of pointwise evaluation. |
| Symmetry | Bounded K-algebra automorphisms act by precomposition. |
| Dimension | Analytic dimension equals the Krull dimension of A in this strict affinoid setting. The spectrum is compact Hausdorff. |
| Classification | Keep the analytic sheaf with the spectrum to recover A by global sections. |
| Realization | Each point gives a map into its completed residue field by quotient, fraction field and completion. |

**G** Bounded maps to complete valued extensions induce seminorms by pullback. **T** The seminorm alone supplies no tensor fiber functor on a category of local systems. **Cn** Complex continuous functions reconstruct the compact Hausdorff space but discard its K-analytic sheaf. **Sch** Affinoid coherent sheaves correspond to finite A-modules.

**Check.** The Gauss norm sends a series to the maximum coefficient norm. It has zero kernel on K⟨T⟩, so it cannot arise from a maximal ideal. Both it and evaluation at 1 give T norm one, but only the latter kills T−1.

## Z03

**Berkovich spaces and spectra** · O13-003 · MSC2020 14G22 12J25

Good Berkovich analytic spaces · [T28](FAMILIES_16_30.md#t28) · [T29](FAMILIES_16_30.md#t29)

**Range.** In general K is a field complete for a non-Archimedean absolute value, which may be trivial. A K-affinoid algebra is a quotient of K{r₁⁻¹T₁,…,r_n⁻¹T_n} for real rᵢ > 0. A K-analytic space, or Berkovich space, is a locally Hausdorff space X with a family τ of compact parts V = ℳ(A_V), A_V affinoid. Each x has a neighborhood V₁ ∪ … ∪ V_m with x ∈ Vᵢ ∈ τ for all i. For U, V ∈ τ the members of τ inside U ∩ V do the same for U ∩ V, and inclusions in τ are affinoid domains. A refinement of τ gives the same space. Maps are continuous maps with compatible bounded maps of these algebras on refinements. X is good if every point has an affinoid neighborhood. Analytifications of schemes locally of finite type over K are good. The closed bidisc without the open one, {|T₁| = 1} ∪ {|T₂| = 1}, is compact and not good at the Gauss point: its reduction there corresponds to the plane without the origin, which is not affine. If X is not good, coherent sheaves live on the analytic domains, since open sets do not suffice. The table takes good spaces and strict algebras over a nontrivially valued K.

| Principle | Model under review |
|---|---|
| Structure | Glue analytic domains with compatible affinoid structures. In a good space every point has an affinoid neighborhood. |
| Symmetry | Analytic isomorphisms transport completed residue fields. |
| Dimension | Use local analytic dimension. Hausdorffness of affinoid charts alone does not imply global Hausdorffness. |
| Classification | Compare analytic atlases and their sheaves under analytic isomorphisms. |
| Realization | Analytification of the affine line includes discs of different radii. |

**G** A valued extension point determines an underlying point with a compatible embedding of completed residue fields. **T** Representations of an étale fundamental group encode local systems under the relevant finiteness conditions. **Cn** On a locally compact Hausdorff realization continuous functions see the topology. **Sch** Restriction to analytic domains supplies local coefficient categories and gluing.

**Check.** Glue two closed discs by the identity on the punctured disc. Each origin has a disc neighborhood, but the two origins have no disjoint neighborhoods. This explains the Hausdorff qualification in the manuscript.

## Z04

**rigid analytic spaces** · O13-004 · MSC2020 14G22 14G20

Classical Tate rigid analytic spaces · [T29](FAMILIES_16_30.md#t29) · [T28](FAMILIES_16_30.md#t28)

| Principle | Model under review |
|---|---|
| Structure | Glue affinoids along admissible opens with the admissible Grothendieck topology. |
| Symmetry | Bounded analytic coordinate changes preserve the admissible structure. |
| Dimension | The closed disc has analytic dimension one even though all classical points are maximal ideals. |
| Classification | Affinoids are contravariantly described by their K-affinoid algebras. General spaces require descent across admissible covers. |
| Realization | Classical points have residue fields finite over K. |

**G** A bounded affinoid homomorphism A → B defines a map from the test affinoid of B. **T** A finite étale covering yields finite monodromy via a geometric base point. **Cn** On an affinoid the algebra of analytic functions is a non-Archimedean Banach algebra with no specified complex C*-structure. **Sch** Tate acyclicity supports gluing on affinoid covers.

**Check.** Over ℚ₃ the maximal ideal (T²+1) gives a degree-two point of the closed disc, splitting into two rational points over ℚ₃(i). The Gauss norm of Z14 is absent from the classical point set.

## Z05

**adic spaces (Huber)** · O13-005 · MSC2020 14G22 12J25

Huber analytic adic spaces in the affinoid finite-type case · [T29](FAMILIES_16_30.md#t29) · [T28](FAMILIES_16_30.md#t28)

**Range.** In general a Huber ring is a topological ring A with an open subring A₀ whose topology is I-adic for a finitely generated ideal I of A₀. A pair (A,A⁺) adds an open, integrally closed subring A⁺ of A°. [PR06](CLASSIFIERS_05_TESTS.md#pr06) gives the points of Spa(A,A⁺). The pair is sheafy if the completed localizations at rational subsets form a sheaf. An adic space is a space with a sheaf of complete topological rings and a valuation class on each stalk, locally Spa(A,A⁺) of a sheafy pair. Maps are continuous on sections and respect valuations. Discrete rings, rings of finite type over a Noetherian ring of definition and strongly Noetherian Tate rings are sheafy (Huber), perfectoid rings ([Z06](OBJECTS_13_PERFECTOID.md#z06)) too. Some pairs are not. No base field is needed: Spa(ℤ_p,ℤ_p) has two points, a closed one with the trivial valuation of 𝔽_p and an open one with the p-adic valuation. The Dimension and Realization rows need K. Schemes and locally Noetherian formal schemes give adic spaces by Spa(A,A). The table glues spaces Spa(A,A°) with A topologically of finite type over K.

| Principle | Model under review |
|---|---|
| Structure | Spa(A,A°) uses equivalence classes of continuous valuations bounded by one on A°. Rational subsets form a basis. Glue with the analytic and integral structure sheaves. |
| Symmetry | Isomorphisms preserve the valuation data and specialization order. |
| Dimension | The analytic disc has dimension one. Value-group rank is a different invariant. |
| Classification | Use morphisms of valued locally ringed spaces respecting the adic charts. |
| Realization | Passing to the maximal rank-one generization and normalizing on K gives the Berkovich comparison in this setting. |

**G** A valued test field with a selected open bounded valuation subring can retain higher-rank data. **T** Finite étale coefficients compare via the corresponding étale sites. **Cn** A Hausdorff function algebra cannot separate a point from its proper generization. **Sch** The integral structure sheaf records sections bounded by one.

**Check.** Over ℚ_p refine the Gauss valuation by the order at T = 0 on its residue field 𝔽_p(T). In additive lexicographic coordinates v(p) = (1,0) and v(T) = (0,1). Forgetting the second coordinate recovers the Gauss point.

**References.** Berkovich, *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*, Bosch, Güntzer and Remmert, *Non-Archimedean Analysis*, and Huber, *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*. Good spaces and the gluing along analytic domains come from Berkovich, *Étale cohomology for non-Archimedean analytic spaces*, Publ. Math. IHÉS 78 (1993). A space that is not good is an example in Temkin, [Introduction to Berkovich analytic spaces](https://arxiv.org/abs/1010.2235). For general Huber pairs see Huber, *Continuous valuations* (1993) and *A generalization of formal schemes and rigid analytic varieties* (1994), and Hübner, [Adic spaces](https://arxiv.org/abs/2405.06435). The comparison concerns points of these specified models. A change of point set alone does not describe the associated sites.

## Z21

**Berkovich spaces and spectra** · O13-003 · MSC2020 14G22 46J05 13A18

Berkovich spectrum of a commutative Banach ring · [T28](FAMILIES_16_30.md#t28) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | A is a commutative ring with 1, complete for a norm with ‖a+b‖ ≤ ‖a‖+‖b‖, ‖ab‖ ≤ ‖a‖‖b‖ and ‖1‖ ≤ 1. ℳ(A) is the set of maps x from A to ℝ≥0 with x(0) = 0, x(1) = 1, x(ab) = x(a)x(b), x(a+b) ≤ x(a)+x(b) and x(a) ≤ ‖a‖. Its topology is the weakest for which every map x ↦ x(a) is continuous. |
| Symmetry | An automorphism φ of A that is bounded together with its inverse gives the homeomorphism x ↦ x∘φ. |
| Dimension | ℳ(A) is a compact Hausdorff space, and it is nonempty if A ≠ 0. Every compact Hausdorff space X occurs, as the spectrum of the ring of complex continuous functions on X. ℳ(ℤ) has covering dimension one. |
| Classification | The kernel of x is a closed prime ideal. x extends to an absolute value on the fraction field of A modulo this ideal, with completion ℋ(x). Equivalent norms on A give the same space. The space alone does not determine A, since every field that is complete for an absolute value has a one-point spectrum. |
| Realization | A bounded homomorphism from A to a field k that is complete for an absolute value gives a point. Each point x comes from A → ℋ(x) in this way. |

**G** A bounded homomorphism A → B gives a continuous map ℳ(B) → ℳ(A), compatibly with composition. A point x comes from a homomorphism to k exactly if ℋ(x) embeds isometrically into k. **T** The category of finitely generated projective A-modules does not see the norm of A. Such a module has a fiber over every ℋ(x), and its rank is a locally constant function of x. **Cn** For a commutative complex Banach algebra with unit ℋ(x) = ℂ by the theorem of Gelfand and Mazur, and ℳ(A) is the space of characters A → ℂ. For a real Banach algebra it is the space of these characters modulo complex conjugation. **Sch** Finitely many maps A → Bᵢ for which the images of the ℳ(Bᵢ) together fill ℳ(A) form a cover for the arc-topology in [DC12](OBJECTS_16_ANALYTIC.md#dc12).

The bound x(a) ≤ C‖a‖ with any constant C gives the same points, because x(a)ⁿ = x(aⁿ) ≤ C‖a‖ⁿ for all n. If A ≠ 0, the maximum of x(a) over ℳ(A) is the spectral radius lim ‖aⁿ‖^(1/n). An element a is a unit exactly if x(a) ≠ 0 for all x. This uses that A is complete: in the ring of real polynomials in T with the maximum norm on [0,1] the element T−2 has no zero and is not a unit.

Let A be ℤ with the usual absolute value. By the theorem of Ostrowski ℳ(ℤ) has the following points: the trivial absolute value x₀, the powers of the usual absolute value with exponent ε for 0 < ε ≤ 1, the powers of the p-adic absolute value with exponent ε for 0 < ε < ∞ and each prime p, and for each p the seminorm with value 0 on pℤ and value 1 on all other integers. The last one is the limit of the p-adic powers for ε → ∞, and x₀ is the limit of each family for ε → 0. So ℳ(ℤ) consists of one segment for every place of ℚ, and all segments meet in x₀. Each neighborhood of x₀ contains all but finitely many of them. If ℤ carries the trivial norm instead, x(2) ≤ 1 holds at every point and the segment of the usual absolute value shrinks to x₀.

Affine n-space over A is the set of all multiplicative seminorms on A[T₁,…,T_n] whose restriction to A is bounded. Its topology is again the weakest for which the values x(f) are continuous. The sections of its structure sheaf are locally uniform limits of fractions of polynomials whose denominators have no zero. An analytic space over A is locally the zero set of finitely many sections in an open part of an affine space, with the quotient sheaf. For A = ℂ the definition gives the complex spaces of [Z13](OBJECTS_13_CLASSICAL.md#z13) when the space is Hausdorff. For a complete non-Archimedean field it gives the spaces of [Z03](OBJECTS_13_AFFINOIDS.md#z03) without boundary, so the closed disc does not occur. For A = ℤ the fibers over the powers of the usual absolute value are complex spaces modulo complex conjugation, and all other fibers are non-Archimedean.

**Evidence.** Berkovich, *Spectral Theory and Analytic Geometry over Non-Archimedean Fields* (1990), chapter 1, with Theorem 1.2.1 that ℳ(A) is nonempty and compact for A ≠ 0. Poineau, *La droite de Berkovich sur Z* (2010), for spaces over ℤ. Lemanissier and Poineau, [Espaces de Berkovich globaux](https://arxiv.org/abs/2010.08858), for other Banach rings.

**Loss.** ℳ(A) forgets nilpotent elements, since x(a) = 0 for each of them. The points remember exponents, so they separate the powers of one absolute value that the valuation classes of [PR06](CLASSIFIERS_05_TESTS.md#pr06) identify. Valuations of higher rank give no point.

**Check.** Take a = 6 in ℤ. At the usual absolute value x(6) = 6, at its power with exponent ε the value is 6^ε, and at all other points it is at most 1. So the maximum 6 is the spectral radius, attained at one point. The zeros of 6 are the ends of the segments of 2 and 3. An integer without zeros in ℳ(ℤ) is divisible by no prime, so it is 1 or −1, a unit. For the trivial norm the spectral radius of 6 is 1. It is attained at x₀ and on the segments of all primes p ≥ 5.
