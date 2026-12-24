# Arithmetic spectra, specialization and residue fields

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

U-IDs distinguish models of O12 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions are Krull unless qualified.

## U08

**$\operatorname{Spec}\mathbb Z$** · O12-008 · MSC2020 14G40 13F05

Spectrum of the integers · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | The initial unital commutative ring gives the terminal scheme. Nonzero primes are the finite closed points. |
| Symmetry | Every scheme automorphism is the identity. |
| Dimension | Dimension one with generic point (0) and closed points (p). |
| Classification | The structure sheaf retains arithmetic lost by the underlying cofinite topology on closed points. |
| Realization | Localizing at (p) gives ℤ localized at p. Completing that local ring gives ℤ_p. |

**G** Every scheme has exactly one structure map to Spec ℤ. **T** Finite étale covers see only everywhere finite-unramified extensions, excluding ramified examples from the full base. **Cn** See [A05–A09](ARITHMETIC.md) for a separate adelic construction. **Sch** Restriction to an open obtained by inverting N permits coefficients ramified at primes dividing N.

**Check.** The maps ℤ → ℚ and ℤ → 𝔽_p select the generic and a closed point. There is no unital map ℚ → 𝔽_p. Specialization takes place in the spectrum.

## U09

**$\operatorname{Spec}\mathbb Z[x]$** · O12-009 · MSC2020 14A15 13C15

Arithmetic affine line · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Spec ℤ[x] over Spec ℤ. Compare [Y19](OBJECTS_10_SCHEMES.md#y19). |
| Symmetry | Automorphisms over ℤ send x to ±x+b with b integral. |
| Dimension | Total dimension two, relative dimension one. |
| Classification | An affine line with a chosen coordinate represents the underlying-element functor on rings. |
| Realization | The p-fiber is Spec 𝔽_p[x]. The generic fiber is Spec ℚ[x]. |

**G** An R-point is an element of R. **T** Tensor invariants of the generic fiber alone cannot locate vertical divisors. **Cn** The complex plane forgets reduction at p. **Sch** The coordinate ring pulled back to a residue field gives the corresponding polynomial ring.

**Check.** Both (0) ⊊ (p) ⊊ (p,x) and (0) ⊊ (x) ⊊ (p,x) have length two. The first passes through a vertical divisor and the second through a horizontal one.

## U10

**$\operatorname{Spec}k$** · O12-010 · MSC2020 14A15 14F20

Spectrum of a field k · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | One point with local ring k. Only fields of finite type as ℤ-algebras qualify for [U03](OBJECTS_12_MODELS.md#u03) in this affine case. |
| Symmetry | Scheme automorphisms correspond contravariantly to field automorphisms. |
| Dimension | Zero even for fields of positive transcendence degree. |
| Classification | An isomorphism of spectra recovers an isomorphism of the fields. |
| Realization | A separable closure supplies a geometric base point. |

**G** A map from Spec R corresponds to a unital homomorphism k → R. **T** Finite étale covers with a geometric fiber functor recover the absolute Galois group by Galois theory. **Cn** The underlying singleton gives only scalar complex functions. **Sch** Perfect complexes are bounded complexes of finite-dimensional k-vector spaces up to quasi-isomorphism.

**Check.** Spec 𝔽_p and Spec ℚ are homeomorphic. Their local rings have different characteristics.

## U14

**residue fields** · O12-014 · MSC2020 14A15 13B30

Residue field κ(x) · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Quotient the local ring at x by its maximal ideal. On Spec A at a prime P this is Frac(A/P). |
| Symmetry | Choosing a separable closure introduces the absolute Galois group of κ(x). |
| Dimension | Its spectrum has dimension zero regardless of the height of P. |
| Classification | Retain the map Spec κ(x) → X as well as the abstract field. |
| Realization | Fiber formation uses base change along this map. |

**G** A field-valued point over x is an embedding of κ(x) into the test field. **T** The geometric fiber sees a Galois action on étale coefficients. **Cn** A residue field alone supplies no canonical spectral triple. **Sch** Derived restriction can retain Tor terms lost by ordinary reduction.

**Check.** At (p) in ℤ[x] the residue field is 𝔽_p(x). At (3,x²+1) it is 𝔽₉ since −1 has no square root modulo 3.

## U15

**generic and closed points** · O12-015 · MSC2020 14A15 13C15

Generic point of an irreducible closed subset · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | In an affine scheme the point P has closure V(P) and is its unique generic point. |
| Symmetry | Scheme automorphisms transport irreducible components and their generic points. |
| Dimension | Distinguish the dimension of V(P) from the height of P and the zero dimension of Spec κ(P). |
| Classification | Irreducible closed subsets correspond to points for schemes. |
| Realization | Prime inclusion P ⊆ Q means Q specializes from P. |

**G** The spectrum of a local domain maps its generic and closed points to a specialization pair. **T** A generic representation needs extension conditions at boundary points. **Cn** Continuous scalar functions to a Hausdorff target coincide on specialization pairs. **Sch** Restriction to the generic point kills complexes supported on proper closed subsets of an integral scheme.

**Check.** In Spec ℤ[x], (x) is generic in its horizontal section and specializes to (p,x) for every prime p. It is closed in the generic fiber.

## U18

**generic and closed points** · O12-015 · MSC2020 14G15 14A15

Closed point of an arithmetic scheme of finite type over ℤ · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

**Range.** In general a point x of a scheme X is closed if the set {x} is closed. Equivalently x corresponds to a maximal ideal in every affine open part that contains it. One such part is not enough: the generic point of the spectrum of a discrete valuation ring is itself an affine open part. One part is enough for Jacobson schemes, for example if X is locally of finite type over a field or over ℤ. Let X be locally of finite type over a field k with algebraic closure k̄. Then x is closed exactly if κ(x) is finite over k, and the closed points correspond to the orbits of Aut(k̄/k) on X(k̄). For k = k̄ they are the k-points. For a curve over ℚ each one is a Galois orbit of points over ℚ̄. The size of the orbit is the separable degree of κ(x) over k. It can be smaller than the degree: over k = 𝔽_p(t) the equation T^p = t defines a closed point of degree p with one geometric point. A nonempty quasi-compact scheme has a closed point, and some other schemes have none. The table takes X of finite type over ℤ, where the residue fields of closed points are finite.

| Principle | Model under review |
|---|---|
| Structure | On an affine chart a closed point corresponds to a maximal ideal. Finite type over the Jacobson ring ℤ ensures its residue field is finite. |
| Symmetry | The geometric points above a degree-f closed point form a Frobenius orbit of size f over 𝔽_p. |
| Dimension | Closure dimension zero. Local dimension can be positive. |
| Classification | Closed points over p correspond to Frobenius orbits of points of the p-fiber with values in an algebraic closure of 𝔽_p. |
| Realization | A closed immersion of the residue spectrum marks the point. |

**G** Embeddings of the residue field into an algebraic closure split the orbit into geometric points. **T** A lisse sheaf gives a Frobenius conjugacy class after choosing a convention. **Cn** Counting measure on an orbit gives a finite permutation representation. **Sch** A skyscraper sheaf extends coefficients from the closed point.

**Check.** Over 𝔽₃ the two roots of x²+1 in 𝔽₉ are exchanged by cubing. They give one closed point of degree two in the affine line.

**References.** [Stacks Project, Schemes](https://stacks.math.columbia.edu/download/schemes.pdf) and [Commutative Algebra](https://stacks.math.columbia.edu/download/algebra.pdf), especially the Jacobson ring results. Schwede, *Gluing schemes and a scheme without closed points*, gives a scheme without closed points. The theorem of Minkowski that every number field other than ℚ has a ramified prime is proved in Neukirch, *Algebraic Number Theory*, chapter III, §2. It shows that Spec ℤ in [U08](OBJECTS_12_POINTS.md#u08) has no connected finite étale cover of degree greater than one. U15 and U18 describe roles. A singleton irreducible closed subset has a point serving both roles.
