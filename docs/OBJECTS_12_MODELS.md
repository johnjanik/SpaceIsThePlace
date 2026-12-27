# Arithmetic schemes, integral models and Arakelov data

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

U-IDs distinguish models of O12 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions are Krull unless qualified.

## U03

**arithmetic schemes** · O12-003 · MSC2020 14G40 14A15

Arithmetic scheme over Spec ℤ · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Use separated schemes of finite type over ℤ. State flatness, regularity and properness independently. |
| Symmetry | Isomorphisms commute with the structural map. |
| Dimension | For a nonempty integral flat model the total dimension is one plus the generic fiber dimension. Vertical components need a separate calculation. |
| Classification | Use isomorphisms over the base. A generic fiber alone cannot classify models. |
| Realization | Base change to ℚ and to each 𝔽_p gives generic and special fibers. |

**G** Ring-valued points distinguish reduction from extension of scalars. **T** A fiber functor on local systems sees monodromy within its chosen category. **Cn** A complex realization alone discards purely vertical schemes. **Sch** Derived pullback records failure of flatness.

**Check.** Spec 𝔽_p has empty generic fiber. Its derived self-intersection over ℤ has Tor₁ equal to 𝔽_p by the two-term resolution using multiplication by p.

## U01

**Arithmetic curves and surfaces** · O12-001 · MSC2020 14G40 11R04

Arithmetic curve of a number field K · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general an arithmetic curve is an integral scheme X of dimension one, separated and of finite type over ℤ. Maps are maps of schemes. Its function field K is a global field. If X dominates Spec ℤ, then K is a number field and X is an open part of Spec R for an order R of K, hence affine. Otherwise X is an affine or projective curve over a finite field. Authors often ask in addition that X is regular, flat over ℤ or equal to Spec 𝒪_K. Regular and normal mean the same in dimension one. A regular X is a Dedekind scheme as in [Y11](OBJECTS_10_LIMITS.md#y11), determined by K and the set of places at its closed points. This set contains all but finitely many non-Archimedean places of K. Spec ℤ[1/2] is regular and not finite over ℤ. Spec ℤ[√−3] is finite over ℤ, and the Realization row fails at the prime (2,1+√−3), whose local ring is no discrete valuation ring. The normalization of Spec ℤ[√−3] is Spec 𝒪_K for K = ℚ(√−3). Infinite places are no points of X. The table takes X = Spec 𝒪_K for a number field K.

| Principle | Model under review |
|---|---|
| Structure | Take Spec 𝒪_K, finite flat over Spec ℤ, with fraction field K. |
| Symmetry | Field automorphisms permute primes above each rational prime. |
| Dimension | Total dimension one and relative dimension zero. |
| Classification | The normal finite model is obtained by integral closure of ℤ in K. |
| Realization | Localize at a nonzero prime to obtain a discrete valuation ring. |

**G** Ring maps from 𝒪_K to an algebraically closed field mark a prime and an embedding of its residue field. **T** Finite monodromy representations see the quotients of the absolute Galois group unramified at every finite prime. Real places may ramify. **Cn** The adèle ring assembles completions including infinite places. **Sch** Étale sheaves restrict to generic and closed points.

**Check.** In ℤ[i], 5 splits as (2+i)(2−i), 3 stays prime and 2 ramifies. All primes above them have codimension one.

## U17

**Arithmetic curves and surfaces** · O12-001 · MSC2020 14G40 11G30

Regular proper arithmetic surface · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general let S be an integral Dedekind scheme of dimension one with function field K, as in [Y11](OBJECTS_10_LIMITS.md#y11), such as Spec ℤ, Spec 𝒪_K or Spec ℤ_p. An arithmetic surface over S is an integral scheme X of dimension two, separated, flat and of finite type over S, whose generic fiber is a curve over K. Maps are maps over S. Liu asks in addition that X is regular and projective over S, Silverman that X is normal and excellent with a smooth connected projective generic fiber. For a prime p ≥ 5 the projective closure of y² = x³+p² over ℤ_p is normal. It is not regular at p = x = y = 0, since the equation lies in the square of the maximal ideal. Spec ℤ[x] in [U09](OBJECTS_12_POINTS.md#u09) is regular and not proper. The point x = 1/p of its generic fiber extends to no section, so the reading G needs properness. If S is excellent, some regular arithmetic surface has a proper birational map to X. [U22](OBJECTS_12_MODELS.md#u22) defines the standard models of one curve. The table takes X regular and proper over Spec 𝒪_K with smooth geometrically connected generic fiber.

| Principle | Model under review |
|---|---|
| Structure | Regular integral proper flat model of a smooth projective geometrically connected curve over a number field, over its ring of integers. |
| Symmetry | Distinguish automorphisms of the model from generic automorphisms that may fail to extend. |
| Dimension | Total dimension two. Fibers have dimension one. |
| Classification | Keep the generic identification when comparing marked models. A birational modification can change a special fiber. |
| Realization | Horizontal divisors dominate the base. Vertical divisors lie over closed points. |

**G** A rational point of the generic curve extends uniquely to a section by properness over the Dedekind base. **T** The generic H¹ realization alone misses exceptional components. **Cn** Complex fibers see the archimedean curves. **Sch** Nearby cycles at a prime compare generic coefficients with the special fiber.

**Check.** On ℙ¹ over ℤ, a section meets a prime fiber once with multiplicity one. In a local coordinate vanishing on the section the quotient by (p,t) is 𝔽_p.

## U02

**arithmetic threefolds** · O12-002 · MSC2020 14G40 14J20

Arithmetic threefold over Spec ℤ · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general an arithmetic threefold is an integral scheme X, separated, flat and of finite type over ℤ, whose generic fiber has dimension two, as in [FL05](CLASSIFIERS_04_LOW.md#fl05). Then X and all its nonempty open parts have dimension three. Maps are maps of schemes. Properness, regularity and a smooth generic fiber are extra conditions. The affine scheme Spec ℤ[x,y] is regular and not proper. Models of surfaces over the ring of integers 𝒪_L of a number field L are included, because 𝒪_L is flat and of finite type over ℤ. Their generic fiber over ℚ need not be geometrically integral: the complex points of the projective plane over ℤ[i] form two projective planes. For integral X flatness means that X dominates Spec ℤ. It excludes three-dimensional schemes over a finite field, such as 𝔸³ over 𝔽_p. The complex fiber can be singular, so the last sentence of the Dimension row needs a smooth generic fiber. The table takes X projective over ℤ with a smooth geometrically integral generic fiber.

| Principle | Model under review |
|---|---|
| Structure | Integral projective flat model of a geometrically integral smooth projective surface over ℚ. |
| Symmetry | Automorphisms over ℤ act on every fiber. |
| Dimension | Total dimension three, generic dimension two. The smooth complex fiber has real dimension four. |
| Classification | Record the model and its generic surface separately. |
| Realization | The projective plane over ℤ has projective planes as fibers. |

**G** Test the projective plane by rank-one locally free quotients of the trivial rank-three bundle. **T** The generic cohomology representation does not determine the integral model. **Cn** A metric on the complex fiber is an extra choice and determines a scalar Laplacian. **Sch** The projective bundle formula computes the cohomology of each projective-plane fiber.

**Check.** On the affine chart ℤ[x,y], the chain (0) ⊊ (p) ⊊ (p,x) ⊊ (p,x,y) witnesses total dimension three.

## U04

**integral models** · O12-004 · MSC2020 14G40 14D06

Marked integral model · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | A flat separated finite-type scheme over a Dedekind base with a specified isomorphism of its generic fiber to X. Regularity and properness are extra conditions. |
| Symmetry | Model automorphisms respecting the marking are trivial by schematic density and separatedness. |
| Dimension | For an irreducible model with a nonempty closed fiber over the one-dimensional base, total dimension is dim X + 1. Over ℤ dominance gives such a fiber, over a discrete valuation ring it need not. |
| Classification | Compare by marked isomorphism. Also record proper birational morphisms inducing the marked generic identity. |
| Realization | Blow up a closed point in a special fiber. |

**G** The universal property of the blowup tests invertibility of the pulled-back center ideal. **T** Galois representations on generic cohomology agree across these modifications. **Cn** The analytic generic fiber at infinity misses the center. **Sch** The exceptional divisor supports additional coherent sheaves.

**Check.** Blow up ℙ¹ over ℤ at an 𝔽_p-rational point of its p-fiber. The regular proper flat surface retains generic ℙ¹ but the special fiber now has two projective lines meeting transversely.

## U05

**Arakelov varieties** · O12-005 · MSC2020 14G40 11G50

Arakelov model with Hermitian line bundle · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Use a regular projective flat arithmetic variety with smooth generic fiber and a line bundle with smooth conjugation-invariant Hermitian metric on complex points. |
| Symmetry | Require isometries on the metrized bundle. |
| Dimension | Archimedean data add metric information without changing Krull dimension. |
| Classification | Track isometry classes under tensor product in the arithmetic Picard group with the chosen smooth metric convention. |
| Realization | Finite orders of vanishing and archimedean log norms enter the arithmetic degree. |

**G** Pull back along integral sections to metrized lines on the base. **T** Tensor product multiplies norms and adds degrees. This alone gives no neutral fiber functor. **Cn** Spectral operators on complex fibers require further geometric choices. **Sch** Forgetting the metric gives an invertible object in perfect complexes.

**Check.** On Spec ℤ a generator e of a free line has degree −log ‖e‖. Replacing the rational section e by pe adds log p at the finite place and subtracts log p at infinity, leaving the degree unchanged.

**References.** Liu, *Algebraic Geometry and Arithmetic Curves*, chapters 8–10, Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, chapter IV, and Lipman, *Desingularization of two-dimensional schemes* (1978), for arithmetic surfaces, and Soulé et al., *Lectures on Arakelov Geometry*. The entry U05 chooses one metrized line bundle as a concrete example. [U23](OBJECTS_12_MODELS.md#u23) defines Arakelov varieties with a Kähler metric, Green currents and the degree of a Hermitian bundle, and it names adelic metrics.

## U22

**integral models** · O12-004 · MSC2020 14G40 14H25 11G07

Standard models of a curve over a Dedekind base · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | S is an integral Dedekind scheme of dimension one with function field K, as in the table of [Y11](OBJECTS_10_LIMITS.md#y11), and C a smooth projective geometrically connected curve of genus g over K. The models below are marked models of C as in [U04](OBJECTS_12_MODELS.md#u04) with one extra condition each. |
| Symmetry | For g ≥ 1 every automorphism of C extends to the minimal regular model and to the Néron model. A Weierstrass model has a marked point O. Translation of an elliptic curve by another point need not extend to it. |
| Dimension | The minimal regular, semistable and Weierstrass models have dimension two and fibers of pure dimension one. A fiber of a Néron model is smooth of dimension one or empty. |
| Classification | Maps respect the identification of the generic fiber with C. For g ≥ 1 the minimal regular model X and the Néron model N exist, and each is unique up to a unique isomorphism. For g ≥ 2 a stable model is unique if it exists. |
| Realization | For g ≥ 1 all others come from X. Its smooth locus is N. For an elliptic curve contracting the components of fibers that miss O gives the minimal Weierstrass model. C has a semistable model over S exactly if X is semistable. Then, for g ≥ 2, contracting the smooth rational components that meet the others in two points gives the stable model. |

**G** Maps from a smooth S-scheme Y to N are the maps Y_K → C over K. For g ≥ 2 a stable model is a map from S to the stack of stable curves that extends the point of C. **T** Let ℓ be a prime other than the residue characteristic. For an elliptic curve inertia acts trivially on H¹ with ℚ_ℓ coefficients exactly at good reduction and unipotently exactly at semistable reduction. For g ≥ 2 a trivial action does not imply good reduction. **Cn** An infinite place has no model of this kind. A metric on the complex points takes its place, see [U23](OBJECTS_12_MODELS.md#u23). **Sch** Nearby cycles on a semistable model give the inertia action on H¹. A node xy = a counts with the valuation of a.

| Model | Conditions | Existence | Change of base |
|---|---|---|---|
| Minimal regular model X | Regular and proper over S. No curve in a fiber can be contracted so that the image is regular. | For g ≥ 1 unique, and every regular proper model of C maps to it. For g = 0 there can be several, and ℙ¹ has infinitely many as marked models. | Kept by étale maps S′ → S. After ramified ones the pullback can be singular. |
| Semistable model | Proper and flat over S. Over an algebraic closure of the residue field each fiber is reduced and has at most ordinary double points. | After a finite separable extension of K, over the normalization of S in it. | Kept by all dominant maps S′ → S of Dedekind schemes. |
| Stable model, g ≥ 2 | Semistable, and every smooth rational component of a geometric fiber meets the other components in at least three points. | In the same way, and then unique. | Kept in the same way. |
| Weierstrass model W of an elliptic curve with zero point O | Proper and flat over S. The geometric fibers are integral of arithmetic genus one, and O extends to a section through smooth points. Locally W is a cubic y²+a₁xy+a₃y = x³+a₂x²+a₄x+a₆. | Always. It is minimal if its discriminant has the least valuation at every closed point of S, and the minimal one is unique. | Kept by all dominant maps. Minimality can be lost after ramified ones. |
| Néron model N | Smooth, separated and of finite type over S. For every smooth Y over S each map Y_K → C over K extends to a unique map Y → N. | For g ≥ 1. None for ℙ¹. At a closed point with uniformizer π it would be ℙ¹ over the local ring, and the automorphism x ↦ πx of the generic fiber does not extend to it. | Kept by étale maps, in general lost after ramified ones. |

Some authors ask in addition that a smooth rational component of a fiber of a semistable model meets the others in at least two points. Near a node a semistable model is étale locally xy = a with a in the base, and it is regular there exactly if a has valuation one. A node with v(a) = n is replaced by a chain of n−1 projective lines when the singularity is resolved. [DG14](OBJECTS_14_LOG.md#dg14) treats the case xy = t over a field.

For a prime p ≥ 5 the four equations below are minimal over ℤ_p. They show that regular and semistable are independent conditions on W.

| Equation over ℤ_p | Valuation of the discriminant | W regular | W semistable | Closed fiber of X | Closed fiber of N |
|---|---|---|---|---|---|
| y² = x³+x²+p | 1 | yes | yes | nodal cubic | one copy of 𝔾_m |
| y² = x³+x²+p² | 2 | no | yes | two projective lines meeting in two points | two copies of 𝔾_m |
| y² = x³+p | 2 | yes | no | cuspidal cubic | one copy of 𝔾_a |
| y² = x³+p² | 4 | no | no | three projective lines through one point | three copies of 𝔾_a |

**Evidence.** Liu, *Algebraic Geometry and Arithmetic Curves* (2002), chapters 8–10. Stacks Project, tag 0C2R, for minimal models. Lichtenbaum, *Curves over discrete valuation rings* (1968), and Shafarevich, *Lectures on minimal models and birational transformations of two dimensional schemes* (1966), for uniqueness. Deligne and Mumford, *The irreducibility of the space of curves of given genus* (1969), for stable curves and semistable reduction. Bosch, Lütkebohmert and Raynaud, *Néron Models* (1990). Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves* (1994), chapter IV, for elliptic curves and the algorithm of Tate. Liu and Tong, [Néron models of algebraic curves](https://arxiv.org/abs/1312.4822), for the Néron model as the smooth locus of X.

**Loss.** N forgets the points of X at which the map to S is not smooth. The minimal W forgets the components of fibers that miss O. For g = 0 the curve C alone singles out no regular model in general.

**Check.** Let p ≥ 5 and E: y² = x³+p² over ℚ_p. The discriminant is −432p⁴, so the equation is minimal. At p = x = y = 0 put u = y−p and v = y+p. The equation becomes uv = x³, where u, v and x generate the maximal ideal of the ambient regular ring, so W is not regular. Resolving this point adds two projective lines. The closed fiber of X consists of three lines through one point, each with self-intersection −2, and is not semistable. The points (0,p) and (0,−p) have order three. Both reduce to the cusp of W, and in N they lie on the two components that do not contain O. Over ℤ_p[p^(1/3)] put x = p^(2/3)x′ and y = py′. Then y′² = x′³+1 has good reduction, and its Néron model is proper. So it is not the base change of N.

## U23

**Arakelov varieties** · O12-005 · MSC2020 14G40 11G50 11H06

Arithmetic varieties with a Kähler metric at infinity, and degrees of Hermitian bundles · [T27](FAMILIES_16_30.md#t27) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | An Arakelov variety over the ring of integers 𝒪_F of a number field F is a pair (X,ω₀). X is a regular scheme, projective and flat over 𝒪_F. ω₀ is the Kähler form of a metric on X(ℂ), the disjoint union of the complex manifolds X_σ(ℂ) for all embeddings σ : F → ℂ, and complex conjugation is an isometry. |
| Symmetry | Automorphisms of X over 𝒪_F that are isometries on X(ℂ). For ℙ¹ over ℤ with the Fubini–Study metric they form a group of order four in PGL₂(ℤ). |
| Dimension | If the fibers of X over 𝒪_F have dimension n, then X has Krull dimension n+1 and X(ℂ) has complex dimension n. The metric does not change these numbers. |
| Classification | Two pairs are the same if an isomorphism over 𝒪_F is an isometry on complex points. For n ≥ 1 the metrics on one X form a convex cone of infinite dimension. |
| Realization | Cycles of codimension p with Green currents form the arithmetic Chow group ĈHᵖ(X), which does not use ω₀. The metric selects the subgroup CHᵖ(X,ω₀) of classes with harmonic curvature. |

**G** A point of X over the ring of integers of a finite extension F′ of F pulls a Hermitian line bundle on X back to Spec 𝒪_F′. Its degree divided by [F′ : ℚ] is the height of the point. **T** Hermitian bundles have tensor products and duals. The maps of norm at most one between two of them over Spec 𝒪_F form a finite set that is in general not closed under addition. So they give no linear tensor category over a field. **Cn** The metric gives Laplace operators on X(ℂ) with values in Hermitian bundles. Their regularized determinants, together with the L² metric on harmonic forms, define the metric of Quillen on the determinant of cohomology. **Sch** No site with the infinite places as points is used. The data at infinity are metrics and currents on complex manifolds.

A Green current for a cycle Z of codimension p is a real current g of type (p−1,p−1) on X(ℂ), multiplied by (−1)^(p−1) under complex conjugation, such that dd^c g + δ_Z is a smooth form. This form is the curvature of the pair (Z,g). ĈHᵖ(X) is the group of all pairs modulo the pairs (div f, −log |f|²) for rational functions f ≠ 0 on integral subschemes of codimension p−1 and the pairs (0, ∂u+∂̄v). These groups have products after tensoring with ℚ. After the same step the subgroups CHᵖ(X,ω₀) are closed under these products if products of harmonic forms are harmonic, for example on arithmetic surfaces. In general this fails.

A Hermitian vector bundle on Spec 𝒪_F is a projective 𝒪_F-module E of finite rank r with a Hermitian scalar product on E ⊗_σ ℂ for every σ, compatible with complex conjugation. For F = ℚ this is a Euclidean lattice. Its degree is log #(E/Σ 𝒪_F sᵢ) − ½ Σ_σ log det(⟨sᵢ,sⱼ⟩_σ) for elements s₁,…,s_r of E that form a basis over F. By the product formula the choice of the sᵢ does not matter. For F = ℚ the degree is minus the logarithm of the covolume. It is additive in exact sequences with the induced metrics, and deg(E⊗E′) = rk E′·deg E + rk E·deg E′. A submodule E″ of finite index with the same metric has deg E″ = deg E − log #(E/E″). So the lattice of [AC08](CLASSIFIERS_11_COEFFICIENTS.md#ac08) with orthonormal e₁ and e₂ has degree 0, and the sublattice spanned by e₁+e₂ and e₁−e₂ has degree −log 2. The isometry classes of rank one form the group ĈH¹(Spec 𝒪_F), an extension of the class group of F by ℝ^(r₁+r₂) modulo the logarithms of units.

The name has further uses. [U05](OBJECTS_12_MODELS.md#u05) fixes one Hermitian line bundle and no Kähler metric. If the curvature form of the line bundle is positive, it is a possible ω₀. On arithmetic surfaces Arakelov and Faltings take ω₀ of volume one on every X_σ(ℂ) and line bundles whose curvature is a multiple of ω₀. Zhang replaces X and the smooth metrics by an adelic metric on a line bundle over the generic fiber: a continuous norm at every place of F that comes from one model at almost all finite places.

**Evidence.** Gillet and Soulé, *Arithmetic intersection theory* (1990), for Green currents, arithmetic Chow groups and Arakelov varieties, as quoted in Tamvakis, [Bott–Chern forms and arithmetic intersections](https://arxiv.org/abs/alg-geom/9611005). Arakelov, *Intersection theory of divisors on an arithmetic surface* (1974), and Faltings, *Calculus on arithmetic surfaces* (1984). Soulé et al., *Lectures on Arakelov Geometry* (1992). Bost, Gillet and Soulé, *Heights of projective varieties and positive Green forms* (1994). Zhang, *Small points and adelic metrics* (1995).

**Loss.** X without metrics has no degrees. Every line bundle on Spec ℤ is trivial, while Hermitian line bundles on Spec ℤ are classified by their degree, which can be any real number. The complex manifold X(ℂ) alone forgets all finite places.

**Check.** On ℙ¹ over ℤ give 𝒪(1) the Fubini–Study metric with ‖x₀‖² = |x₀|²/(|x₀|²+|x₁|²). The divisor of x₀ is the integral point (0:1). There ‖x₁‖ = 1, so 𝒪(1) has degree 0 on it. For the curvature form of 𝒪(1) the function t = ‖x₀‖² is uniformly distributed on [0,1], so the integral of −log ‖x₀‖ is −½∫₀¹ log t dt = ½. The arithmetic self-intersection number of 𝒪(1) is 0+½ = ½. If the norm is multiplied by e^(−c), both terms grow by c and the number becomes ½+2c. So it belongs to the metric and not to ℙ¹ over ℤ alone.
