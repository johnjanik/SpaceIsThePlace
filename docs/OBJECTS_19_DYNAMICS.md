# O19 · Actions, extensions and dynamical systems

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## NQ02

**noncommutative circles** · O19-002 · MSC2020 46L55 46L85

Finite rotations of a circle · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

**Range.** In general ℤ/n with n ≥ 1 acts on S¹ by homeomorphisms, and the algebra is the crossed product C(S¹) ⋊ ℤ/n of [NQ13](OBJECTS_19_DYNAMICS.md#nq13). After a homeomorphism of S¹ the generator acts as a rotation through k/n turns, or as the reflection z ↦ z̄ if n is even. For the rotation put d = gcd(n,k), with d = n for k = 0. The algebra is a direct sum of d copies of M_{n/d}(C(S¹)), one for each character of the common stabilizer ℤ/d. For d > 1 the action is not free, the algebra is equivalent to the functions on d circles, and the orbits are the fibers of z ↦ z^(n/d), so the Symmetry, Classification and Realization rows fail, first for n = 2, k = 0. For the reflection the algebra is a direct sum of n/2 copies of {f ∈ C([0,1],M₂) : f(0), f(1) diagonal}, an interval with isotropy ℤ/2 at both ends. Each copy has K₀ = ℤ³ and K₁ = 0. Two algebras are compared up to ∗-isomorphism or up to strong Morita equivalence, see [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18), which keeps d and forgets n/d. The table takes n ≥ 2 and d = 1. Two other uses of the name are below.

| Principle | Model under review |
|---|---|
| Structure | C(S¹) crossed with a cyclic group of order n ≥ 2 acting by primitive rotations |
| Symmetry | The action is free. Retain the implementing unitaries |
| Dimension | Covering dimension one belongs to the orbit circle |
| Classification | Strong Morita equivalence to continuous functions on the quotient follows from freeness and properness |
| Realization | The map z ↦ zⁿ identifies orbits |

**G** Irreducibles are indexed by orbits with trivial stabilizer. **T** The finite symmetry has a character group. **Cn** Orbit representations give matrix fibers. **Sch** The imprimitivity module transports Hilbert modules.

**Usages.** Three kinds of C∗-algebras are called noncommutative circles.

| Use | Algebra | Irreducible representations |
|---|---|---|
| (a) orbit algebra | C(S¹) ⋊ ℤ/n | For a rotation all have dimension n/d, and they form d circles. For the reflection 2n of them have dimension one and all others have dimension two |
| (b) circle up to strong Morita equivalence | A unital C∗-algebra strongly Morita equivalent to C(S¹). These are the algebras M_m(C(S¹)) with m ≥ 1 | All have dimension m, and they form one circle |
| (c) free circle (Nagy and Nica) | The universal unital C∗-algebra of two self-adjoint elements x, y with x²+y² = 1. For z = x+iy the relation reads zz∗+z∗z = 2 | Those of dimension one form the circle x²+y² = 1, and all others have dimension two |

Every algebra of (b) belongs to (a), with n = m and a rotation through 1/n turns. The converse fails for d > 1 and for the reflection. In (c) the element x² = 1−y² commutes with x and with y, so x² and y² are scalars in an irreducible representation, and two self-adjoint unitaries have irreducible representations of dimension one and two only. The algebra of (c) has infinitely many representations of dimension one and also some of dimension two, so it is not among those of (a) and (b). Its largest commutative quotient is C(S¹). The relation in (c) is the case q = −1 of zz∗ = q z∗z + (1−q). For −1 < q < 1 this relation gives the Toeplitz algebra [NQ04](OBJECTS_19_DYNAMICS.md#nq04).

**Check.** Multiplication by the coordinate and rotation commute only up to a primitive root. Each orbit representation has dimension n even though the quotient remains a circle.

## NQ03

**quantum 1D chains** · O19-003 · MSC2020 82B10 46L06 46L55

Infinite spin chain on ℤ · [T37](FAMILIES_31_45.md#t37) · [T41](FAMILIES_31_45.md#t41)

**Range.** In general a quantum chain has a set L of sites, a finite interval of ℤ, ℕ, ℤ, or ℤ/N if it is periodic, and at each site x a Hilbert space Hₓ ≠ 0 of any dimension. For finite X ⊂ L put 𝒜_X = B(⊗Hₓ) over x ∈ X, embedded in 𝒜_Y for X ⊂ Y by a ↦ a⊗1. The observables form the norm completion 𝒜 of the union, which is 𝒜_L for finite L. An interaction assigns to each finite X a self-adjoint Φ(X) ∈ 𝒜_X, with the Hamiltonians H_X = Σ Φ(Y) over Y ⊂ X. If Φ is bounded and of finite range, a ↦ exp(itH_X)a exp(−itH_X) converges in norm to a time evolution of 𝒜 as X grows. Unbounded one-site terms need a weaker topology. In a fermion chain 𝒜_X has generators aₓ, x ∈ X, with aₓa_y+a_yaₓ = 0 and aₓa_y∗+a_y∗aₓ = δₓᵧ, so odd elements at different sites anticommute and the T and Cn readings fail, and only even Φ(X) are allowed. Two chains are the same if a bijection of the sites that keeps neighbors and a ∗-isomorphism match the 𝒜_X and the time evolution. The type of 𝒜 is coarser: fermions with one mode per site also give 2^∞. The table takes L = ℤ, dim Hₓ = d and no dynamics.

| Principle | Model under review |
|---|---|
| Structure | Place M_d(ℂ) at each site with d ≥ 2. Complete the union of finite tensor products under identity inclusions |
| Symmetry | Translations shift sites. A Hamiltonian requires extra data |
| Dimension | One lattice direction, d local state-vector coordinates, d² local algebra dimensions over ℂ |
| Classification | The quasi-local algebra is UHF of type d to the infinite power |
| Realization | A state gives a GNS representation |

**G** Compatible density matrices restrict by partial trace. **T** Disjoint regions combine by tensor product. **Cn** Local observables on disjoint supports commute. **Sch** Keep the inclusion diagram of local algebras.

**Check.** For two spin-half sites the Hilbert space has dimension four and the observable algebra has dimension sixteen. Neither count changes the lattice direction.

## NQ04

**Toeplitz algebra** · O19-004 · MSC2020 47L80 46L80

Unilateral shift extension · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | S sends eⱼ to eⱼ₊₁ on ℓ² of the nonnegative integers. Take C*(S) |
| Symmetry | Gauge rotations multiply S by a phase |
| Dimension | The symbol circle has covering dimension one. The algebra is infinite-dimensional as a vector space |
| Classification | The symbol map onto C(S¹) takes S to z with kernel the compact operators |
| Realization | The extension pairs with the winding generator |

**G** Characters annihilate the compacts and factor through the symbol. **T** No fiber functor specified. **Cn** The defining shift representation sees the defect projection. **Sch** The extension induces a boundary map in K-theory.

**Check.** I−SS* projects onto e₀. With index defined by kernel minus cokernel, the shift has index −1.

## NQ08

**quantum Riemann surfaces** · O19-008 · MSC2020 46L85 47L80

Closed orientable quantum surface from boundary identifications · [T36](FAMILIES_31_45.md#t36)

**Range.** In general take a polygon and a word w in which N ≥ 1 letters occur exactly twice each, with exponents ±1. Gluing the 2N edges by w gives a closed connected surface X_w, orientable or not, and the boundary becomes a graph Γ_w, with π: S¹ → Γ_w. The algebra consists of the elements of the Toeplitz algebra [NQ04](OBJECTS_19_DYNAMICS.md#nq04) whose symbol is f∘π with f ∈ C(Γ_w). Its K-groups are those of X_w. The word aa⁻¹ gives the sphere and Γ_w is an interval. The word aa gives the projective plane, K₀ = ℤ⊕ℤ/2, and the winding number two, so the vanishing in the Check needs an orientable surface. Without any gluing the algebra is NQ04, the quantum disc. Two algebras are compared up to ∗-isomorphism. The algebra determines Γ_w, its space of characters, so two words for one surface can give different algebras, as aba⁻¹b⁻¹ and abca⁻¹b⁻¹c⁻¹ do for the torus. The table takes the standard word of genus g ≥ 1. The name has five other uses, among them Toeplitz quantizations of the functions on a Riemann surface, see [NQ34](OBJECTS_19_DYNAMICS.md#nq34).

| Principle | Model under review |
|---|---|
| Structure | Fix g ≥ 1. Identify edges on the boundary of a 4g-gon by the standard product of commutators. Write π for the circle map onto the resulting wedge of 2g circles |
| Symmetry | Paired edges must have matching symbols with the specified orientations |
| Dimension | Two is the topological dimension of the classical surface. The symbol graph is one-dimensional |
| Classification | Take the inverse image of π* C(graph) under the Toeplitz symbol of NQ04 |
| Realization | The compact ideal survives and the quotient is the algebra of continuous functions on the graph |

**G** Characters see the identified boundary. **T** No tensor reconstruction asserted. **Cn** The extension retains the interior compact operators. **Sch** Its six-term sequence tests the attaching word.

**Check.** At g=1 the boundary word aba⁻¹b⁻¹ has zero winding in each generator. The induced index map on the two graph generators vanishes. This construction alone supplies no complex structure.

## NQ11

**foliation and groupoid algebras** · O19-011 · MSC2020 57R30 46L55

Holonomy algebra of an irrational linear foliation · [T32](FAMILIES_31_45.md#t32) · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

**Range.** [NQ30](OBJECTS_19_DYNAMICS.md#nq30) defines the full and the reduced C∗-algebra of every locally compact groupoid with Haar system and of every smooth foliation, also when the holonomy groupoid is not Hausdorff. The table is one example. For irrational α every leaf is a line without holonomy, the holonomy groupoid is the transformation groupoid ℝ ⋉ T² of the linear flow, it is Hausdorff and amenable, and both completions agree. For rational α every leaf is a circle with trivial holonomy. Then no leaf is dense, the algebra of the holonomy groupoid is strongly Morita equivalent to C(S¹), the functions on the space of leaves, and the Realization row fails. The transformation groupoid of the flow is larger in this case, because every point has the stabilizer ℤ, and its algebra is strongly Morita equivalent to C(T²).

| Principle | Model under review |
|---|---|
| Structure | On the two-torus take leaves of slope irrational α. Use the reduced holonomy groupoid algebra |
| Symmetry | The transverse circle x = 0 has return action by rotation through α turns |
| Dimension | Leaves and transversal each have real dimension one. The ambient torus has dimension two |
| Classification | Reduction to the complete transversal gives a Morita equivalent algebra |
| Realization | The transverse crossed product is the irrational rotation algebra [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) |

**G** Transverse arrows record returns between points. **T** There is no chosen neutral fiber functor. **Cn** Regular representations complete the convolution algebra. **Sch** Groupoid equivalence transports modules.

**Check.** Every leaf is dense. A continuous invariant function is constant, while the return unitary acts nontrivially on the transverse coordinate.

## NQ12

**Penrose tilings** · O19-012 · MSC2020 52C23 46L55

Penrose rhombus translation hull · [T41](FAMILIES_31_45.md#t41) · [T36](FAMILIES_31_45.md#t36)

**Range.** In general a Penrose tiling is a tiling of ℝ² by copies of two rhombs with equal sides and angles 36° and 72° that meet edge to edge and match marks on the edges. Kites and darts, or the two Robinson triangles, give the same tilings up to local rules in both directions, and homeomorphic hulls with the same action of ℝ². All tilings whose edges have the directions of one regular decagon lie in one hull Ω, and every ℝ²-orbit is dense in Ω. The algebra is C(Ω) ⋊ ℝ², see [NQ30](OBJECTS_19_DYNAMICS.md#nq30), and its full and reduced versions agree. It has K₀ = ℤ⁹ and K₁ = ℤ⁵ (Anderson and Putnam). In the table two tilings are the same if a translation carries one to the other. Up to all isometries the tilings form another space, with the algebra of Connes in [NQ33](OBJECTS_19_DYNAMICS.md#nq33). That algebra has K₀ = ℤ² and K₁ = 0, so it is not strongly Morita equivalent to the one of the table.

| Principle | Model under review |
|---|---|
| Structure | Close the translates of a matching-rule tiling in the local topology with fixed orientations and punctures |
| Symmetry | ℝ² translates tilings. A transversal marks a tile puncture at the origin |
| Dimension | Two translation directions and a zero-dimensional Cantor transversal |
| Classification | Use the reduced transformation groupoid algebra up to Morita equivalence with its puncture reduction |
| Realization | Recentring at another puncture defines a transverse arrow |

**G** Finite patches give clopen tests on the transversal. **T** Tile substitution alone supplies no Tannakian equivalence. **Cn** Convolution composes patch translations. **Sch** The transverse equivalence relates the two module categories.

**Check.** Moving the origin from puncture a to b and then c adds the two displacement vectors. Aperiodicity rules out nonzero translation stabilizers.

## NQ13

**crossed products** · O19-013 · MSC2020 46L55 46L05

Reduced crossed product for a discrete action · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

**Range.** In general a locally compact group G acts on any C∗-algebra A by automorphisms α_s such that s ↦ α_s(a) is norm continuous, or on a von Neumann algebra with σ-weak continuity. [OS24](OBJECTS_20_FACTORS.md#os24) defines the full, the reduced and the von Neumann crossed product for all these actions, with their maps and their duality. The table keeps a countable discrete group Γ, an algebra A with unit, and the reduced version. Three of its statements depend on this. If A has no unit, u_g lies in the multiplier algebra only. If G is not discrete, this holds for A as well, the crossed product is completed from functions on G in place of finite sums, and the conditional expectation of the Realization row is missing: ℂ ⋊ ℝ = C₀(ℝ) has no unit. The full version is larger for some actions of groups that are not amenable, such as the trivial action of the free group F₂ on ℂ. For A = C₀(X) see [NQ30](OBJECTS_19_DYNAMICS.md#nq30). Algebraic, twisted and other versions are compared below.

| Principle | Model under review |
|---|---|
| Structure | For a countable discrete group Γ acting on unital A by α, impose u_g a u_g* = α_g(a) |
| Symmetry | Covariance implements the action |
| Dimension | No general dimension follows from the number of group generators |
| Classification | Complete finite sums in the regular covariant representation using a faithful representation of A |
| Realization | The conditional expectation extracts the identity coefficient |

**G** Covariant representations must factor through the reduced norm to represent this completion. **T** For abelian Γ its dual acts by scaling coefficients. **Cn** Amenability suffices for full and reduced norms to agree. **Sch** Equivariant correspondences can descend to crossed products.

**Versions.** The same data have several crossed products. Write u_g for the element that implements g.

| Version | Data and construction | Example and relation |
|---|---|---|
| Full, reduced and von Neumann | The definitions in [OS24](OBJECTS_20_FACTORS.md#os24) | [S04](FOUNDATIONS.md) is a full one. The table and [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) have the reduced one. [OS09](OBJECTS_20_FACTORS.md#os09) and [OS16](OBJECTS_20_FACTORS.md#os16) are von Neumann algebras, and the one of OS09 is the weak closure of NQ06 in the representation given by its trace |
| Algebraic | A ring A and a discrete G. Finite sums Σ a_g u_g with u_g a = α_g(a) u_g | Dense in both C∗-versions if A is a C∗-algebra |
| Twisted | A discrete G and a 2-cocycle σ of G with values in the central unitaries of A, or in the central units if A is a ring, and u_g u_h = σ(g,h) u_gh | NQ06 is ℂ ⋊_σ ℤ² for a suitable σ. A finite Galois extension L/K with group G and σ with values in L∖{0} give a central simple algebra over K |
| Endomorphisms | A semigroup P acts by injective endomorphisms α_p. Isometries v_p with v_p v_q = v_pq and v_p a v_p∗ = α_p(a) | [OS11](OBJECTS_20_ARITHMETIC.md#os11), where P is the multiplicative semigroup of the positive integers |
| Hopf algebra | A Hopf algebra H acts on an algebra A. The product on A ⊗ H is (a⊗h)(b⊗k) = Σ a(h₁·b) ⊗ h₂k with the coproduct Σ h₁⊗h₂ of h | For H the group algebra of G it is the algebraic version |
| Groupoid | A groupoid acts on a bundle of C∗-algebras over its space of units | [NQ30](OBJECTS_19_DYNAMICS.md#nq30) |

Two versions agree only under a hypothesis. For finite G all untwisted versions of one action on a finite-dimensional C∗-algebra are the same algebra. For G = ℤ acting trivially on ℂ the algebraic version is ℂ[u,u⁻¹], both C∗-versions are C(S¹), and the von Neumann version is L^∞(S¹).

**Check.** For trivial action of ℤ on ℂ Fourier transform gives C(S¹). For irrational rotation on the circle one gets NQ06.

**References.** Murphy, *C∗-Algebras and Operator Theory*, Coburn, *The C∗-algebra generated by an isometry*, [Closed quantum surfaces from the Toeplitz extension](https://arxiv.org/abs/2306.05585), Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics* II, Connes, *Noncommutative Geometry*, chapter II, Kellendonk, *Noncommutative geometry of tilings and gap labelling*, Anderson and Putnam, *Topological invariants for substitution tilings and their associated C∗-algebras* (1998), Nagy and Nica, *On the “quantum disk” and a “non-commutative circle”* (1994), Nachtergaele, Sims and Young, [Quasi-locality bounds for quantum lattice systems. Part I](https://arxiv.org/abs/1810.02428), Montgomery, *Hopf Algebras and Their Actions on Rings* (1993), and Williams, *Crossed Products of C∗-Algebras*.

## NQ30

**foliation and groupoid algebras** · O19-011 · MSC2020 46L55 22A22 57R30 46L05

Full and reduced C∗-algebras of locally compact groupoids and of foliations · [T32](FAMILIES_31_45.md#t32) · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | G is a topological groupoid with source s and range r. Its space of units G⁰ is locally compact Hausdorff, and every arrow has an open neighborhood that is locally compact Hausdorff. G itself can fail to be Hausdorff. 𝒞(G) is the span of the functions that are continuous with compact support on an open Hausdorff subset and zero outside of it, so it is C_c(G) for Hausdorff G. A Haar system is a family of Radon measures λˣ with support Gˣ = r⁻¹(x), x ∈ G⁰, such that ∫f(γη)dλ^{s(γ)}(η) = ∫f(η)dλ^{r(γ)}(η) for every arrow γ and x ↦ ∫f dλˣ is continuous for f ∈ 𝒞(G) |
| Symmetry | Automorphisms of G that preserve the Haar system act on both algebras. A continuous homomorphism c: G → ℝ gives the time evolution σ_t(f)(γ) = exp(itc(γ))f(γ) |
| Dimension | The algebra alone has no dimension. A foliation of a manifold M of dimension n with leaves of dimension p has as holonomy groupoid a manifold of dimension n+p with units M. Its restriction to a transversal has units of dimension n−p |
| Classification | G and H are equivalent if a space Z has commuting free and proper actions of G and of H whose moment maps identify Z/H with G⁰ and G∖Z with H⁰. For second countable G and H with Haar systems the full algebras are then strongly Morita equivalent in the sense of [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18), and so are the reduced ones. For G = H this says that another Haar system gives strongly Morita equivalent algebras |
| Realization | 𝒞(G) has the product (f∗g)(γ) = ∫f(η)g(η⁻¹γ)dλ^{r(γ)}(η), and the involution sends f to the complex conjugate of f(γ⁻¹). The full algebra C∗(G) is its completion for the supremum of ‖π(f)‖ over all ∗-representations π on Hilbert spaces with ‖π(f)‖ ≤ ‖f‖_I. The reduced algebra C∗_r(G) is its completion for the supremum over x ∈ G⁰ of the norms of the operators ξ ↦ f∗ξ on L²(G_x), where G_x = s⁻¹(x) carries the image of λˣ under inversion |

**G** A space T is tested by principal G-bundles over T. The maps from a point to the quotient are the orbits with their isotropy groups, and for second countable Hausdorff G an irreducible unitary representation of an isotropy group induces an irreducible representation of C∗(G) (Ionescu and Williams). **T** Unitary representations of G on bundles of Hilbert spaces have a tensor product. The algebra forgets it: ℤ/4 and (ℤ/2)² both have the algebra ℂ⁴. **Cn** An elliptic operator along the leaves of a closed foliated manifold has an index in K₀ of the reduced algebra, and a holonomy invariant transverse measure turns this index into a real number (Connes). **Sch** For étale G, that is if r is a local homeomorphism, the sheaves on G⁰ with an action of G form a topos, and equivalent groupoids have equivalent topoi. No Haar system and no norm enters here.

Here ‖f‖_I is the larger one of the numbers sup ∫abs(f(γ))dλˣ(γ) and sup ∫abs(f(γ⁻¹))dλˣ(γ), taken over x ∈ G⁰. Each Gˣ is Hausdorff, also when G is not. For étale G the counting measures form a Haar system. For Lie groupoids every smooth positive density along the fibers of r that is invariant from the left gives one.

**Actions and coefficients.** For a locally compact group Γ that acts on a locally compact Hausdorff space X, the action groupoid of [ST03](OBJECTS_15_GROUPOIDS.md#st03) has the algebras C₀(X) ⋊ Γ and C₀(X) ⋊_r Γ of [OS24](OBJECTS_20_FACTORS.md#os24). A groupoid can also act on a bundle of C∗-algebras A_x over G⁰ whose norm x ↦ ‖a(x)‖ is upper semicontinuous for every continuous section a. Such an action consists of isomorphisms α_γ: A_{s(γ)} → A_{r(γ)} with α_{γη} = α_γα_η that vary continuously with γ. Functions f with f(γ) ∈ A_{r(γ)} have the product ∫f(η)α_η(g(η⁻¹γ))dλ^{r(γ)}(η) and the involution γ ↦ α_γ(f(γ⁻¹)∗), and the full and the reduced groupoid crossed product are completed as above. The bundle with fiber ℂ gives C∗(G) and C∗_r(G). If G is a group with modular function δ, the result is the crossed product of OS24. There the involution has the extra factor δ(s)⁻¹, and f ↦ δ^(−1/2)f translates the convention used here into the one of OS24.

**Foliations.** Let F be a smooth foliation of a manifold M as in [L14](OBJECTS_04_FOLIATIONS.md#l14). An arrow from x to y of the holonomy groupoid Hol(M,F) is a path from x to y in a leaf, and two paths are the same arrow if they induce the same germ of a diffeomorphism from a transversal at x to a transversal at y. The C∗-algebras of F are those of Hol(M,F) with the Haar system of a positive smooth density along the leaves. With half-densities in the place of functions no density has to be chosen.

- The arrows form a Hausdorff manifold exactly if no nontrivial holonomy germ at a point x is the identity on an open set that has x in its closure. This is the case for real analytic foliations. It fails for the Reeb foliation of [L16](OBJECTS_04_FOLIATIONS.md#l16), where 𝒞(G) is needed.
- A transversal T that meets every leaf gives an equivalent étale groupoid with units T.
- If the leaves are the fibers of a surjective submersion M → B with connected fibers, the algebras are strongly Morita equivalent to C₀(B). If M is connected and is the only leaf, they are the compact operators on L²(M).
- Homotopy classes of paths in the leaves form another groupoid. For S¹ with one leaf its algebra is strongly Morita equivalent to C∗(ℤ) = C(S¹), while the holonomy groupoid gives the compact operators.
- For p > 0 the algebra A of a foliation is isomorphic to its tensor product with the compact operators (Hilsum and Skandalis).
- Androulidakis and Skandalis define a holonomy groupoid and its C∗-algebras for singular foliations.

**Versions.** The identity of 𝒞(G) extends to a surjection C∗(G) → C∗_r(G). It is an isomorphism if G is second countable, Hausdorff and amenable, that is if there are probability measures mᵢˣ on Gˣ, continuous in x, for which the total variation of γmᵢ^{s(γ)}−mᵢ^{r(γ)} tends to zero uniformly on compact sets of arrows. For a group the converse is true. For groupoids it fails (Willett).

| Algebra | Construction | Relation |
|---|---|---|
| Convolution algebra | 𝒞(G), or smooth functions with compact support for a Lie groupoid | [ST02](OBJECTS_15_GROUPOIDS.md#st02). Dense in the C∗-algebras |
| Full and reduced | The table | [NQ11](OBJECTS_19_DYNAMICS.md#nq11), [NQ12](OBJECTS_19_DYNAMICS.md#nq12) and [NQ33](OBJECTS_19_DYNAMICS.md#nq33), where both agree |
| Essential, for étale G | The quotient of C∗_r(G) by the ideal of its elements that are, as functions on G, zero outside of a meager set | Equal to C∗_r(G) for Hausdorff G |
| Von Neumann | The weak closure of C∗_r(G) on L² of the arrows for a quasi-invariant measure on G⁰ | [OS22](OBJECTS_20_FACTORS.md#os22), with the example [OS09](OBJECTS_20_FACTORS.md#os09) |
| Steinberg algebra, for étale G with a basis of compact open sets | Functions with values in a commutative ring, spanned by the indicator functions of compact open Hausdorff sets on which r and s are injective | Defined without a norm |

**Evidence.** Renault, *A Groupoid Approach to C∗-Algebras* (1980), for the two completions. Connes, *A survey of foliations and operator algebras* (1982), for foliations and for the space 𝒞(G) without the Hausdorff condition. Winkelnkemper, *The graph of a foliation* (1983), for the holonomy groupoid. Muhly, Renault and Williams, *Equivalence and isomorphism for groupoid C∗-algebras* (1987), and Sims and Williams, [Renault's equivalence theorem for reduced groupoid C∗-algebras](https://arxiv.org/abs/1002.3093) (2012), for equivalence. Khoshkam and Skandalis, *Regular representation of groupoid C∗-algebras and applications to inverse semigroups* (2002), Tu, [Non-Hausdorff groupoids, proper actions and K-theory](https://arxiv.org/abs/math/0403071) (2004), and Muhly and Williams, [Renault's equivalence theorem for groupoid crossed products](https://arxiv.org/abs/0707.3566) (2008), for groupoids that are not Hausdorff and for coefficients. Anantharaman-Delaroche and Renault, *Amenable Groupoids* (2000), and Willett, [A non-amenable groupoid whose maximal and reduced C∗-algebras are the same](https://arxiv.org/abs/1504.05615) (2015). Hilsum and Skandalis, *Stabilité des C∗-algèbres de feuilletages* (1983). Androulidakis and Skandalis, [The holonomy groupoid of a singular foliation](https://arxiv.org/abs/math/0612370) (2009). Exel and Pitts, [Characterizing groupoid C∗-algebras of non-Hausdorff étale groupoids](https://arxiv.org/abs/1901.09683), and Kwaśniewski and Meyer, [Essential crossed products for inverse semigroup actions: simplicity and pure infiniteness](https://arxiv.org/abs/1906.06202) (2021), for the essential algebra. Ionescu and Williams, [Irreducible representations of groupoid C∗-algebras](https://arxiv.org/abs/0712.0596) (2009).

**Loss.** The algebra forgets the groupoid, as ℤ/4 and (ℤ/2)² show. Together with its subalgebra C₀(G⁰) the reduced algebra of a second countable Hausdorff étale groupoid determines G if the units with trivial isotropy group are dense (Renault, [Cartan subalgebras in C∗-algebras](https://arxiv.org/abs/0803.2284), 2008). The condition excludes the two groups, whose algebra C₀(G⁰) is ℂ.

**Check.** Let G be the line ℝ with a second origin 0′, where a neighborhood of 0′ is a neighborhood of 0 with 0 replaced by 0′. As a bundle of groups over G⁰ = ℝ it has the trivial group over x ≠ 0 and the group {0,0′} of order two over 0. It is étale and not Hausdorff. A function f ∈ 𝒞(G) is a sum of a function on ℝ and a function on G∖{0}, so F(x) = f(x) for x ≠ 0 extends to a continuous function F with F(0) = f(0)+f(0′). The map f ↦ (F, f(0)−f(0′)) turns convolution into multiplication and gives C∗(G) = C∗_r(G) ≅ C₀(ℝ)⊕ℂ. The summand ℂ consists of functions on {0,0′}, a set with empty interior, so the essential algebra is C₀(ℝ). The functions with compact support that are continuous on all of G cannot take the place of 𝒞(G). They have f(0) = f(0′), and for f(0) ≠ 0 the value (f∗f)(0) = 2f(0)² differs from the limit f(0)² of f∗f at 0, so f∗f is not continuous. If 0′ is an isolated point instead, r is not open and there is no Haar system, because x ↦ λˣ({0′}) would be continuous and nonzero only at x = 0.

## NQ33

**Penrose tilings** · O19-012 · MSC2020 46L35 52C23 46L80 19K14

Penrose tilings up to isometry and the AF algebra of Connes · [T36](FAMILIES_31_45.md#t36) · [T32](FAMILIES_31_45.md#t32) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | K is the compact space of all sequences z = (z₀,z₁,…) of zeros and ones without two consecutive ones. Two sequences are equivalent if they agree from some index on. Take a Penrose tiling by the two Robinson triangles and mark one triangle. Composing triangles n times gives a tiling by larger triangles, and zₙ is 0 or 1 if the marked triangle lies in a large or in a small one. In this way the classes of K are the Penrose tilings up to isometry, reflections included |
| Symmetry | The equivalent pairs form an étale groupoid R in the sense of [NQ30](OBJECTS_19_DYNAMICS.md#nq30). Its topology is that of the increasing union of the compact sets of pairs that agree from the index n on. Every isotropy group is trivial |
| Dimension | The tilings fill the plane. K is a Cantor set and has covering dimension zero |
| Classification | C∗(R) is a simple AF algebra with K₁ = 0 and K₀ = ℤ², where (a,b) ≠ 0 is positive exactly if φa+b > 0 for φ = (1+√5)/2, and the class of the unit is (1,1). By the theorem of Elliott these data determine it up to isomorphism, and without the class of the unit up to strong Morita equivalence |
| Realization | C∗(R) is the closure of the union of the algebras Aₙ = M_{aₙ}(ℂ) ⊕ M_{bₙ}(ℂ), n ≥ 0, where aₙ and bₙ count the words z₀…zₙ that end in 0 and in 1. So a₀ = b₀ = 1, aₙ₊₁ = aₙ+bₙ, bₙ₊₁ = aₙ, and Aₙ → Aₙ₊₁ sends (u,v) to (diag(u,v), u) |

**G** Every class gives an irreducible representation of C∗(R) on ℓ² of the class, and different classes give inequivalent ones. Every class is dense in K, so a continuous function on the quotient is constant. **T** Aₙ is the endomorphism algebra of τ^⊗(n+2) in the Fibonacci fusion category, where τ⊗τ ≅ 1⊕τ, and Aₙ → Aₙ₊₁ is f ↦ f⊗1. **Cn** C∗(R) has exactly one tracial state. Its values on projections are the numbers of ℤ+ℤφ in [0,1]. On the indicator function of z₀ = 0 the value is 1/φ, the share of large triangles in every tiling. The weak closure in the representation of this trace is the hyperfinite II₁ factor. **Sch** The quotient of K by R as a condensed set is not quasi-separated, because R is not closed in K×K. Sheaves on it are sheaves on K with an action of R.

Three algebras that belong to Penrose tilings or to the golden ratio are easily confused. No two of them are strongly Morita equivalent.

| Algebra | Two points are the same if | K₀ | K₁ |
|---|---|---|---|
| C∗(R) | an isometry carries one tiling to the other | ℤ², ordered by φa+b > 0 | 0 |
| C(Ω) ⋊ ℝ² of [NQ12](OBJECTS_19_DYNAMICS.md#nq12) | a translation carries one tiling to the other | ℤ⁹ | ℤ⁵ |
| The irrational rotation algebra [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) with α = φ | they lie on a circle, and a rotation through a multiple of φ turns carries one to the other | ℤ², the same ordered group | ℤ² |

The first two are related as follows. With the edge directions of NQ12 fixed the marked triangles have 40 positions, two shapes in 20 positions each, and the dihedral group D of order 20 permutes the positions freely. The tilings of NQ12 with a marked triangle, up to translation, form a transversal. Keep only the arrows between triangles that lie in one triangle after finitely many compositions. This is an open subgroupoid with an AF algebra B on which D acts, and B ⋊ D is the algebra of 20 by 20 matrices over C∗(R).

The dense subalgebra ∪Aₙ also belongs to algebraic geometry. Its modules are equivalent to the graded modules over ℂ⟨x,y⟩/(y²) modulo those that are unions of finite-dimensional submodules (Smith). This is use (b) of [NQ01](OBJECTS_19_CATEGORIES.md#nq01) for a ring that is not noetherian, a noncommutative curve in the words of Smith.

**Evidence.** Connes, *Noncommutative Geometry* (1994), chapter II, for the space of tilings, the algebra and its K₀. Grünbaum and Shephard, *Tilings and Patterns* (1987), for the sequences of a tiling. Elliott, *On the classification of inductive limits of sequences of semisimple finite-dimensional algebras* (1976), and Effros and Shen, *Approximately finite C∗-algebras and continued fractions* (1980), for AF algebras with this kind of K₀. Smith, [The space of Penrose tilings and the non-commutative curve with homogeneous coordinate ring k⟨x,y⟩/(y²)](https://arxiv.org/abs/1104.3811) (2014). For the action of rotations and reflections on tiling algebras compare Starling, [Finite symmetry group actions on substitution tiling C∗-algebras](https://arxiv.org/abs/1207.6301) (2014).

**Loss.** The sequence forgets position and direction of the marked triangle, its class forgets which triangle was marked. The algebra forgets the tilings: by the theorem of Elliott it is also the algebra that Effros and Shen attach to the continued fraction [1,1,1,…] of φ.

**Check.** The numbers (aₙ,bₙ) are (1,1), (2,1), (3,2), (5,3), so Aₙ has dimension 2, 5, 13, 34. A tracial state has values xₙ and yₙ on the minimal projections of the two summands of Aₙ, with xₙ = xₙ₊₁+yₙ₊₁ and yₙ = xₙ₊₁. Positivity for all n leaves only xₙ = φ^(−n−1) and yₙ = φ^(−n−2), and for n = 1 the unit has the trace 2/φ²+1/φ³ = 1. If words with two consecutive ones were allowed, both sizes would double at each step, the algebra would be the limit of the matrix algebras of size 2ⁿ, and its projections would have the traces j/2ⁿ, none of which is 1/φ.

## NQ34

**quantum Riemann surfaces** · O19-008 · MSC2020 53D55 47B35 30F35 46L87

Toeplitz quantization of the disc and of hyperbolic surfaces · [T36](FAMILIES_31_45.md#t36) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | 𝔻 is the open unit disc and r > 1 a real number. H_r is the Hilbert space of holomorphic functions on 𝔻 that are square integrable for the probability measure ((r−1)/π)(1−abs(ζ)²)^{r−2}dxdy at ζ = x+iy, and P is the projection of L² onto H_r. A bounded function f gives the Toeplitz operator T_f h = P(fh). The quantum disc is the C∗-algebra generated by z = T_ζ. Let Γ be a discrete torsion-free group of holomorphic automorphisms of 𝔻 with compact quotient X = Γ∖𝔻, of genus g ≥ 2. The quantum surface 𝒯_r(X) is the C∗-algebra generated by the T_f for f ∈ C(X), read as Γ-invariant functions on 𝔻 |
| Symmetry | The group PSU(1,1) of holomorphic automorphisms of 𝔻 has a projective unitary representation π_r on H_r with π_r(h)T_fπ_r(h)∗ = T_{f∘h⁻¹}. So 𝒯_r(X) commutes with π_r(Γ) |
| Dimension | The classical surface has real dimension two. H_r has dimension (r−1)(g−1) as a module over the von Neumann algebra generated by π_r(Γ) |
| Classification | The weak closure of 𝒯_r(X) is the commutant of π_r(Γ), a II₁ factor. The cocycle of π_r on Γ has the class exp(2πir(g−1)) in H²(Γ,U(1)) = U(1), up to the choice of the orientation, so it is trivial exactly if r(g−1) is an integer |
| Realization | The trace of the II₁ factor sends T_f to the mean of f for the hyperbolic area. As r tends to infinity the norm of T_f tends to max abs(f), and for smooth f and h the norm of T_fT_h−T_{fh} tends to zero. There is a constant c for which the norm of r(T_fT_h−T_hT_f)−cT_b tends to zero, where b is the Poisson bracket of f and h for the area form |

**G** Each point ζ of 𝔻 has a vector e_ζ in H_r with h(ζ) = ⟨h,e_ζ⟩. For T in the commutant of π_r(Γ) the function ⟨Te_ζ,e_ζ⟩/⟨e_ζ,e_ζ⟩ lives on X, and it determines T. **T** The product of holomorphic functions is an equivariant map H_r ⊗ H_{r′} → H_{r+r′}. The algebras 𝒯_r(X) have no such product. **Cn** With μ = 1/(r−1) the generator of the disc satisfies z∗z−zz∗ = μ(1−z∗z)(1−zz∗). For every r > 1 the quantum disc is the Toeplitz algebra [NQ04](OBJECTS_19_DYNAMICS.md#nq04), with z a weighted shift. **Sch** If r(g−1) is an integer, π_r lifts to a representation of Γ. The automorphic forms of weight r for a unitary multiplier system of Γ are then the sections of a line bundle of degree r(g−1) on X. For r > 2 their space has dimension (r−1)(g−1).

**Usages.** Six kinds of objects are called quantum Riemann surfaces.

| Use | Object | Properties |
|---|---|---|
| (a) Toeplitz operators on the universal cover (Klimek and Lesniewski for the disc, Rădulescu and Hawkins for surfaces) | The quantum disc and 𝒯_r(X) as in the table, for every real r > 1 | As r → ∞ the family 𝒯_r(X) gives back C(X) with the Poisson bracket of the hyperbolic area |
| (b) Toeplitz operators on sections (Bordemann, Meinrenken and Schlichenmaier) | A compact Riemann surface X of any genus g with a line bundle L of positive curvature, and the operators T_f on H⁰(X,L^m) for m = 1, 2, … | They fill the matrix algebra of size m·deg L+1−g if m·deg L > 2g−2. For g = 0 and deg L = 1 these are the matrices of size m+1, the fuzzy sphere |
| (c) Twisted group algebra | The universal C∗-algebra of unitaries u₁, v₁, …, u_g, v_g whose product of commutators uᵢvᵢuᵢ∗vᵢ∗ is the scalar exp(2πiθ), g ≥ 1 | It depends on g and θ only. For g = 1 it is the rotation algebra, for irrational θ the one of [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) with α = θ. K₀ = ℤ² and K₁ = ℤ²ᵍ |
| (d) Extension by compact operators | The algebra of a word in [NQ08](OBJECTS_19_DYNAMICS.md#nq08) | It depends on the surface and on the graph that the boundary of the polygon forms on it |
| (e) Quantum curve | An equation P(x,y) = 0 in the plane, replaced by an operator P(x̂,ŷ) with ŷx̂−x̂ŷ = ħ or ŷx̂ = qx̂ŷ that becomes P for ħ = 0 or q = 1 | An operator in place of an algebra. The order of the factors in P is an extra choice |
| (f) Toeplitz operators on a smaller cover (Klimek and Lesniewski for surfaces) | A normal subgroup N of Γ with Γ/N ≅ ℤᵏ and k ≥ 1, the covering X̃ = N∖𝔻 of X, and a unitary multiplier system of weight r for N. There is one for every real r > 1, because N is a free group. The T_f for f ∈ C(X) act on the automorphic forms of weight r for N that are square integrable over X̃, and they generate the algebra | If the multiplier system extends to Γ, so that r(g−1) is an integer, the space is a direct integral of the finite-dimensional spaces of automorphic forms for Γ, and the algebra is a direct integral of C∗-algebras of finite dimension |

For g ≥ 2 the algebra 𝒯_r(X) and the algebras in (b) and (d) are pairwise different. Those of (b) have finite dimension. The algebra in (d) contains the compact operators on an infinite-dimensional space as an ideal. 𝒯_r(X) has infinite dimension and a faithful finite trace, so it contains no such ideal. The algebra in (c) has infinite dimension. Its characters form a torus of dimension 2g for θ ∈ ℤ, and otherwise there are none, while the characters in (d) form a graph. For irrational θ it has no finite-dimensional representation at all, because a product of commutators has determinant one. The uses (a) and (c) are related: for θ = r(g−1), up to sign, π_r extends to a representation of the algebra in (c) on H_r, and the weak closure of 𝒯_r(X) is the commutant of its image. The algebra 𝒯_r(X) consists of the compact operators on a Hilbert module over the reduced twisted group algebra of Γ for this θ (Hawkins). That algebra is simple, so 𝒯_r(X) is strongly Morita equivalent to it and has no representation of finite dimension. For r > 2 the algebra in (f) is a different one. It is nuclear, which means that its algebraic tensor product with every C∗-algebra has only one C∗-norm, while 𝒯_r(X) does not have this property because Γ is not amenable. If r > 2 and the multiplier system in (f) extends to Γ, all irreducible representations of that algebra have dimension at most (r−1)(g−1).

**Evidence.** Klimek and Lesniewski, *Quantum Riemann surfaces I. The unit disc* (1992), *II. The discrete series* (1992), *III. The exceptional cases* (1994), and [Quantum Riemann surfaces for arbitrary Planck's constant](https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=96-51) (1996), for the disc and for use (f). Part II treats a discrete set of values of r, those of geometric quantization, part III surfaces with abelian fundamental group, and the last paper every r. Rieffel, [Questions on quantization](https://arxiv.org/abs/quant-ph/9712009) (1998), describes the covering used there. Rădulescu, [The Γ-equivariant form of the Berezin quantization of the upper half plane](https://arxiv.org/abs/funct-an/9502001) (1998), for operators on H_r that commute with π_r(Γ) and for the factor. Hawkins, [Quantization of multiply connected manifolds](https://arxiv.org/abs/math/0304246) (2005), for Toeplitz operators on universal covers, their limit and the twisted group algebra. Borthwick, Lesniewski and Upmeier, *Nonperturbative deformation quantization of Cartan domains* (1993), and Bordemann, Meinrenken and Schlichenmaier, [Toeplitz quantization of Kähler manifolds and gl(N), N → ∞ limits](https://arxiv.org/abs/hep-th/9309134) (1994), for the limit. Carey, Hannabuss, Mathai and McCann, [Quantum Hall effect on the hyperbolic plane](https://arxiv.org/abs/dg-ga/9704006) (1998), for the K-groups in (c). Natsume and Nest, *Topological approach to quantum surfaces* (1999), for algebras from the action of Γ on the quantum disc. Dimofte, [Quantum Riemann surfaces in Chern–Simons theory](https://arxiv.org/abs/1102.4847), for (e).

**Loss.** The C∗-algebra of the disc forgets r, which only the generator z shows. The weak closure of 𝒯_r(X) forgets the complex structure of X: for given g and r all surfaces give isomorphic factors, because the group and the class of the cocycle are the same. The Poisson bracket on C(X) comes back from the whole family as r tends to infinity.

**Check.** Let eₙ = ζⁿ/‖ζⁿ‖. From ‖ζⁿ‖² = n!Γ(r)/Γ(n+r), with Euler's Gamma function, one gets z∗z eₙ = (n+1)/(n+r)·eₙ and zz∗eₙ = n/(n+r−1)·eₙ. Both sides of the relation under Cn are (r−1)/((n+r)(n+r−1)) on eₙ. For the unweighted shift S in the place of z the left side is the projection onto e₀ and the right side is zero, so the relation is sensitive to the weights. For g = 2 and r = 4 the forms for the trivial character are the quadratic differentials, a space of dimension (4−1)(2−1) = 3. For r = 2 and the trivial character they are the one-forms, of dimension two, while (r−1)(g−1) = 1, so the condition r > 2 is needed.
