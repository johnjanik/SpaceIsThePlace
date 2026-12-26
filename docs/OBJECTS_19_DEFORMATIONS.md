# O19 · Deformations and spectral dimension

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

For the compact examples below spectral dimension means the abscissa of convergence of Tr((1+D²)^(−s/2)). A change of D can change the answer. A skew matrix indexing a product is deformation data. Its parameter count does not compute any moduli quotient.

## NQ05

**quantum tori** · O19-005 · MSC2020 46L87 58B34

Higher smooth quantum torus · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Fix a real skew d by d matrix Θ. Use rapidly decreasing Fourier coefficients with UⱼUₖ = exp(2πiΘⱼₖ) UₖUⱼ |
| Symmetry | The gauge torus acts by phases |
| Dimension | Flat spectral dimension d from lattice growth. There are d(d−1)/2 independent real skew entries before identifications |
| Classification | The ordered generators fix the relations. Integral skew shifts preserve the phases. The relation of [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) with U₁ = U and U₂ = V is the case d = 2 with Θ₁₂ = −α |
| Realization | Represent by left multiplication on the trace Hilbert space tensored with spinors |

**G** The coefficient at zero gives a trace state. **T** Fourier weights add under twisted multiplication. **Cn** The C∗-completion retains the gauge action. **Sch** Smooth projective modules carry connection data.

**Check.** For d=4 six skew entries control the product. The number of Fourier modes of length at most R grows as R⁴.

## NQ06

**noncommutative torus $A_\alpha$** · O19-006 · MSC2020 46L55 58B34 46L80

Irrational rotation algebra · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Take U,V unitary with VU = exp(2πiα) UV for irrational α |
| Symmetry | Independent phases rotate the generators |
| Dimension | Flat smooth triple has spectral dimension two. The inducing circle has dimension one |
| Classification | Let ℤ act on the circle with pullback z ↦ exp(2πiα)z. Isomorphism classes correspond to α up to sign and integers, strong Morita classes to GL₂(ℤ) orbits |
| Realization | The crossed product identifies U with the coordinate and V with the implementer. In [R04](FOUNDATIONS.md) U is the coordinate too and V implements the pullback along the inverse rotation, as in [OS24](OBJECTS_20_FACTORS.md#os24), so the relation there is UV = exp(2πiα)VU |

**G** A character would force the phase to equal one. **T** The gauge grading is by ℤ². **Cn** Use the trace selecting the constant mode. **Sch** The smooth algebra admits projective modules and index pairings.

**Check.** On UᵐVⁿ the flat Dirac square in normalized units has eigenvalue m²+n². Summability holds exactly for real s greater than two.

## NQ07

**Moyal planes** · O19-007 · MSC2020 53D55 58B34

Nondegenerate Moyal plane · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general θ is any real skew-symmetric n by n matrix, n ≥ 1. The algebra is the space of Schwartz functions on ℝⁿ with (f⋆g)(x) = (2π)^(−n) ∬ f(x−θu/2) g(x+v) exp(−iu·v) du dv and complex conjugation as involution. The coordinates act as unbounded multipliers with [xⱼ,xₖ] = iθⱼₖ. A linear change of coordinates y = Ax carries θ to AθAᵗ, so for fixed n only the rank 2m of θ matters for the ∗-algebra. A rotation A also keeps the flat Dirac operator. For m ≥ 1 the C∗-completion is the algebra of C₀-functions on ℝⁿ⁻²ᵐ with values in the compact operators, for θ = 0 it is C₀(ℝⁿ). So the Realization row needs 2m = n, and with θ ≠ 0 it fails first for n = 3. The localized spectral dimension of [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) is n for every rank. It belongs to the operator, because all invertible θ in all even dimensions give the same ∗-algebra of rapidly decreasing matrices. The name ℝ⁴_θ has a second use, see [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10). The table takes θ invertible and n = 2m.

| Principle | Model under review |
|---|---|
| Structure | Deform Schwartz functions on ℝ²ᵐ by a constant invertible skew form using the Moyal product. With ħθ in place of θ the products for small real ħ form a strict quantization as in [T37](FAMILIES_31_45.md#t37), with the bracket {xⱼ,xₖ} = θⱼₖ |
| Symmetry | Translations preserve the product |
| Dimension | Localized spectral dimension 2m for the flat nonunital triple |
| Classification | Fix the form and the Schwartz algebra. The operator norm closure loses smooth information |
| Realization | Weyl quantization gives compact operators after completion |

**G** Use vector states in a chosen representation. **T** Translations grade plane waves in the multiplier description. **Cn** Left Moyal multiplication acts on ordinary spinors. **Sch** Smooth modules and the completed algebra encode different regularity.

**Check.** For m=2 the Euclidean Dirac operator has continuous spectrum. Localized resolvent tests give dimension four even though the unlocalized heat trace is infinite.

## NQ09

**noncommutative 3-spheres and higher spheres** · O19-009 · MSC2020 58B34 46L87

Toric odd spheres · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general Θ is a real skew r by r matrix, r ≥ 1, and λⱼₖ = exp(2πiΘⱼₖ). The sphere of dimension 2r−1 is the universal C∗-algebra with normal generators z₁, …, zᵣ, relations zⱼzₖ = λⱼₖzₖzⱼ and zⱼzₖ∗ = λ̄ⱼₖzₖ∗zⱼ, and Σ zⱼ∗zⱼ = 1. For dimension 2r add a central x = x∗ and take Σ zⱼ∗zⱼ + x² = 1. The smooth algebra consists of the smooth functions on the classical sphere with the twisted product. Two such spheres are the same if their smooth ∗-algebras are isomorphic, and as spectral triples if a unitary map carries algebra and D over. For r = 1 the twist is trivial. All these spheres satisfy the conditions on Chern chains in [NQ25](OBJECTS_19_DEFORMATIONS.md#nq25), which have further solutions in dimension three. The q-deformed spheres of [NQ26](OBJECTS_19_QUANTUM.md#nq26) are no torus deformations: from dimension two on they have no faithful bounded trace, while here the integral over the classical sphere is one. Free spheres and Heegaard spheres are compared in NQ25. The table takes the odd spheres with r ≥ 2.

| Principle | Model under review |
|---|---|
| Structure | Deform the unit sphere in ℂʳ for r ≥ 2 by the coordinate torus and a real skew matrix |
| Symmetry | Coordinate rotations survive the twist |
| Dimension | The inherited spin Dirac spectrum gives dimension 2r−1 |
| Classification | Twist products of weights a,b by exp(πi aᵀΘb) |
| Realization | The sphere relation Σ zⱼ* zⱼ = 1 survives |

**G** A scalar character must respect all pairwise phases. **T** The twist is a bicharacter on torus weights. **Cn** Use the isospectral representation of NQ10. **Sch** The weight decomposition tracks the deformed product.

**Check.** At r=2 a nontrivial commutation phase forces one coordinate to vanish at a character. The Dirac counting exponent remains three.

## NQ10

**Connes--Landi manifolds and quantum spheres** · O19-010 · MSC2020 58B34 46L87

Connes–Landi isospectral deformation · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general M is a complete Riemannian spin manifold, compact or not, with an isometric action of a torus T that lifts to the spinors. The twist of [NQ09](OBJECTS_19_DEFORMATIONS.md#nq09) acts on the weight components of the compactly supported smooth functions, D is kept, and the localized spectral dimension of [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) is dim M. Two deformations are the same if a unitary map carries algebra and D over. Rieffel’s product f⋆g = ∬ α_(Ju)(f) α_v(g) exp(2πiu·v) du dv for an isometric action α of ℝᵈ contains this case with J = −Θ/2. Two spaces are written ℝ⁴_θ. Translations of ℝ⁴ with J = πθ give the Moyal space of [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07) with constant commutators. Rotations of ℂ² by T² give the Connes–Landi plane, with z₁, z₂ normal, z₁z₂ = λz₂z₁, z₁z₂∗ = λ̄z₂∗z₁ and abs(λ) = 1. On the second one f ↦ f(0) is a character, and the first has no character for θ ≠ 0. Both have dimension four. The quantum spheres that are q-deformations are defined in [NQ26](OBJECTS_19_QUANTUM.md#nq26). The table takes M closed and a torus of rank at least two.

| Principle | Model under review |
|---|---|
| Structure | Fix a closed spin manifold with an effective isometric action of a torus of rank at least two and a compatible spin lift, using a cover when needed |
| Symmetry | Twist the smooth weight algebra as in NQ09 |
| Dimension | The Dirac eigenvalue counting exponent stays equal to the real manifold dimension |
| Classification | Specify the torus action and cocycle along with the original spin geometry |
| Realization | Deform the representation on spinors and retain D |

**G** Test the twisted multiplication in the represented algebra. **T** Associativity follows from the cocycle identity. **Cn** A bounded commutator with D is a Lipschitz condition. Smoothness needs every iterated commutator with (1+D²)^(1/2) to be bounded. **Sch** The triple defines an analytic K-homology class for the deformed algebra.

**Check.** For S⁴ in ℂ² × ℝ the two phase rotations leave the real coordinate invariant. It stays central and the exponent stays four.

## NQ16

**quantum $G_2$ spaces (framework-dependent)** · O19-016 · MSC2020 58B34 46L87

A seven-dimensional example with invariant G₂ form · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general M is a seven-manifold with a positive three-form φ as in [N16](OBJECTS_08_HOLONOMY.md#n16) and complete metric g, and T is a torus of rank at least two that acts effectively and preserves φ. Then T acts by isometries, and [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) deforms the functions and, weight by weight, the forms. The forms φ and ⋆φ have weight zero, so they stay central in the graded sense, and dφ = 0 and d⋆φ = 0 are preserved. The spectral dimension is seven, the localized one if M is not compact. Two such spaces are the same if an isomorphism of the triples and the algebras of forms carries one three-form to the other. If g has holonomy exactly G₂, no such T exists for closed M, but one does for the metric of Bryant and Salamon on S³×ℝ⁴. Closed examples have smaller holonomy, as the flat torus of the table, or a form φ that is not parallel, as the round S⁷ with the group Spin(7) of rank three. Other uses of the name are the compact quantum group of type G₂ in [NQ24](OBJECTS_19_QUANTUM.md#nq24) and its quantum homogeneous spaces in [NQ23](OBJECTS_19_QUANTUM.md#nq23).

| Principle | Model under review |
|---|---|
| Structure | On the flat seven-torus with periodic spinors choose the constant positive form e¹²³+e¹⁴⁵+e¹⁶⁷+e²⁴⁶−e²⁵⁷−e³⁴⁷−e³⁵⁶. Twist translations in the first two directions |
| Symmetry | Translations preserve the form. Flat holonomy is trivial |
| Dimension | Seven is the flat spectral dimension |
| Classification | This project example keeps a classical invariant tensor in the torus-deformed differential calculus. It asserts no general definition of quantum G₂ holonomy |
| Realization | Use the central translation-invariant coframe with twisted coefficients |

**G** Test the deformed derivations on Fourier modes. **T** The classical tensor stabilizer is compact G₂. **Cn** Use the flat triple of NQ05. **Sch** The differential graded algebra retains a closed three-form.

**Check.** Every coframe factor has weight zero and zero exterior derivative. The displayed form and its constant Hodge dual remain closed. Compare the distinct quantum symmetry in NQ24.

**References.** Rieffel, *C∗-algebras associated with irrational rotations*, Gayral et al., [Moyal Planes are Spectral Triples](https://arxiv.org/abs/hep-th/0307241), and Connes and Landi, [Noncommutative Manifolds, the Instanton Algebra and Isospectral Deformations](https://arxiv.org/abs/math/0011194). NQ16 applies the torus construction to a chosen flat example. Toric spheres with a full matrix of parameters: Connes and Dubois-Violette, [Noncommutative finite-dimensional manifolds. I](https://arxiv.org/abs/math/0107070). Moyal planes for every skew matrix: Gayral and Iochum, [The spectral action for Moyal planes](https://arxiv.org/abs/hep-th/0402147). Actions of ℝᵈ and noncompact manifolds: Rieffel, *Deformation quantization for actions of ℝᵈ* (1993), and Gayral, Iochum and Várilly, [Dixmier traces on noncompact isospectral deformations](https://arxiv.org/abs/hep-th/0507206). The two planes written ℝ⁴_θ: Brain and van Suijlekom, [The ADHM construction of instantons on noncommutative spaces](https://arxiv.org/abs/1008.4517). Metrics with holonomy G₂ and a group of symmetries, named in NQ16: Bryant and Salamon, [On the construction of some complete metrics with exceptional holonomy](https://doi.org/10.1215/S0012-7094-89-05839-0), Duke Math. J. 58 (1989), 829–850.

## NQ25

**noncommutative 3-spheres and higher spheres** · O19-009 · MSC2020 58B34 46L87 16S37 19D55

Spheres of Connes and Dubois-Violette · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | For n ≥ 1 a unital ∗-algebra A over ℂ that is generated by the entries of one matrix of size 2ᵐ. In dimension n = 2m+1 the matrix is a unitary U, in dimension n = 2m a projection e = e∗ = e². Its Chern chains below the top one vanish and the top one does not, as written out below. Such a pair (A,U) or (A,e) is a solution, and it is a sphere if it is no proper quotient of another solution |
| Symmetry | U ↦ uUv and e ↦ ueu∗ with constant unitary u and v keep the conditions. For the algebra A(φ) of dimension three those rotations S of ℝ⁴ act by automorphisms whose entry Sⱼₖ is zero unless φⱼ−φₖ lies in πℤ. If the phases are pairwise different modulo π, these are the eight sign changes with product 1 |
| Dimension | n is the degree of the top Chern chain, a Hochschild cycle that plays the part of a volume form. The toric spheres have spectral dimension n, see [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10). For the others this section fixes no operator |
| Classification | (A,U) and (A′,U′) are the same if a ∗-isomorphism carries U to uU′v with constant unitary u and v, and for projections e to ue′u∗. In dimension three the pairs (A(φ),U) correspond to the sets of four points exp(2iφⱼ) on the circle, counted with multiplicity and up to a common rotation. Three equal points with the fourth opposite are excluded |
| Realization | In dimension one the only sphere is the algebra of Laurent polynomials in one unitary, in dimension two the algebra of polynomial functions on the classical S². In dimension three the spheres are the algebras A(φ) below. The polynomial algebras of the toric spheres in [NQ09](OBJECTS_19_DEFORMATIONS.md#nq09) are spheres in this sense in every dimension from three on |

**G** A ∗-homomorphism from A(φ) to B is a choice of four self-adjoint elements of B that satisfy the relations below. For B = ℂ these are the unit vectors x in ℝ⁴ with xⱼxₖ = 0 whenever φⱼ−φₖ is not in πℤ. **T** No tensor category and no fiber functor belong to the definition. **Cn** The sphere relation bounds every generator by 1, so the relations of A(φ) have a universal C∗-algebra. A Dirac operator is a further choice, and the top chain is the candidate for its orientation cycle in the sense of [NQ28](OBJECTS_19_DEFORMATIONS.md#nq28). **Sch** The algebras A(φ) are parameterized by a torus of phases. The quadratic relations alone give no flat family, since some of them disappear at special phases. No descent is used.

**Chern chains.** Let Ā = A/ℂ1. For a unitary U the chain ch_(k+1/2)(U) in A ⊗ Ā^(⊗(2k+1)) is the sum over all indices of U(i₀,i₁) ⊗ U∗(i₁,i₂) ⊗ U(i₂,i₃) ⊗ … ⊗ U∗(i₂ₖ₊₁,i₀) minus the same sum with U and U∗ exchanged. For a projection e the chain ch_k(e) in A ⊗ Ā^(⊗2k) is the sum of (e−½)(i₀,i₁) ⊗ e(i₁,i₂) ⊗ … ⊗ e(i₂ₖ,i₀). For n = 2m+1 the conditions are ch_(k+1/2)(U) = 0 for 0 ≤ k < m and ch_(m+1/2)(U) ≠ 0. For n = 2m they are ch_k(e) = 0 for 0 ≤ k < m and ch_m(e) ≠ 0.

**Quotients.** These conditions see only the linear relations between 1, the entries and their adjoints. So a quotient of a solution is again a solution if the top chain does not vanish in it. For example, the toric 3-sphere below with exp(−4iφ₁) ≠ 1 has the quotient by x₃ = 0. This is the commutative algebra of polynomial functions on a circle and two points, and it still has ch₁/₂(U) = 0 and ch₃/₂(U) ≠ 0. For this reason the definition of a sphere excludes proper quotients. Every solution is a quotient of a sphere, and a sphere is given by linear relations between 1, the entries and their adjoints together with UU∗ = U∗U = 1 or e = e∗ = e².

**Dimension three.** For a unitary U of size two ch₁/₂(U) = 0 holds exactly if constant unitary u and v bring U to the form x₀ + i Σₖ exp(iφₖ)σₖxₖ, with the Pauli matrices σ₁, σ₂, σ₃, real phases φ₁, φ₂, φ₃ and xⱼ = xⱼ∗ for j = 0, …, 3. Put φ₀ = 0. Such a U is unitary if and only if Σ xⱼ² = 1 and, for the cyclic permutations (k,l,m) of (1,2,3), cos φₘ (x₀xₘ−xₘx₀) = i sin(φₖ−φₗ) (xₖxₗ+xₗxₖ) and cos(φₖ−φₗ) (xₖxₗ−xₗxₖ) = −i sin φₘ (x₀xₘ+xₘx₀). These relations define the universal algebra A(φ). Σ xⱼ² is central already in the quadratic algebra without the sphere relation. Every solution of dimension three is a quotient of an A(φ). In each A(φ) the elements 1, x₀, …, x₃ are linearly independent, and the spheres of dimension three are the A(φ) with ch₃/₂(U) ≠ 0.

**Spheres of dimension three.** If all phases are 0, A(φ) is the algebra of polynomial functions on S³. If φ₁ = φ₂ and φ₃ = 0, then α = x₀+ix₃ and β = x₁+ix₂ are normal with αβ = exp(−2iφ₁)βα and αβ∗ = exp(2iφ₁)β∗α, which is the toric 3-sphere. If no sine and no cosine in the relations is zero, suitable complex multiples Sⱼ of the xⱼ satisfy the relations S₀Sₘ−SₘS₀ = iJₖₗ(SₖSₗ+SₗSₖ), SₖSₗ−SₗSₖ = i(S₀Sₘ+SₘS₀) of the algebra of Sklyanin with Jₖₗ = −tan φₘ tan(φₖ−φₗ). The six relations are linearly independent unless two phases agree modulo π and the other two differ by π/2 modulo π. If three phases agree modulo π and the fourth differs from them by π/2, three relations are left and ch₃/₂(U) = 0. Among the A(φ) this is the only case in which ch₃/₂(U) vanishes, and it is excluded. If one adds a central x = x∗ and changes the sphere relation to Σ xⱼ²+x² = 1, every other A(φ) gives a solution of dimension four.

**Families of noncommutative spheres.** Points means unital ∗-homomorphisms to ℂ.

| Family | Definition | Points |
|---|---|---|
| Toric spheres | [NQ09](OBJECTS_19_DEFORMATIONS.md#nq09), [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) | Points z of the classical sphere with zⱼzₖ = 0 whenever λⱼₖ ≠ 1 |
| Three phases, dimension 3 | A(φ) above | S³, S² and two points, two circles, a circle and four points, or eight points, by the phases that agree modulo π |
| q-deformed spheres, 0 < q < 1 | [NQ26](OBJECTS_19_QUANTUM.md#nq26), with [NQ14](OBJECTS_19_QUANTUM.md#nq14) in dimension 3 | One circle from dimension 1 on |
| Free spheres of dimension n−1 | Universal C∗-algebra with xᵢ = xᵢ∗ for i = 1, …, n and Σ xᵢ² = 1. The relations xᵢxⱼxₖ = xₖxⱼxᵢ in addition give the half-liberated spheres | The whole classical sphere |
| Heegaard spheres, dimension 3 | Universal C∗-algebra with a∗a = p aa∗+1−p, b∗b = r bb∗+1−r, (1−aa∗)(1−bb∗) = 0, ab = λba, ab∗ = λ̄b∗a, for 0 ≤ p, r < 1 and abs(λ) = 1 | None for λ ≠ 1, a torus for λ = 1 |
| Fuzzy spheres, dimension 2 | Mₙ(ℂ) for n ≥ 2 with xₖ = 2Lₖ/√(n²−1), where L₁, L₂, L₃ are the self-adjoint generators of the irreducible representation of SU(2) of dimension n, so Σ xₖ² = 1 | None |

**Evidence.** Connes and Dubois-Violette, [Noncommutative finite-dimensional manifolds. I. Spherical manifolds and related examples](https://arxiv.org/abs/math/0107070), Commun. Math. Phys. 230 (2002), 539–579, and [Moduli space and structure of noncommutative 3-spheres](https://arxiv.org/abs/math/0308275), Lett. Math. Phys. 66 (2003), 91–121. The algebra of Sklyanin: Smith and Stafford, *Regularity of the four dimensional Sklyanin algebra*, Compositio Math. 83 (1992), 259–289. Free spheres: Banica and Goswami, [Quantum isometries and noncommutative spheres](https://arxiv.org/abs/0905.3814). Heegaard spheres: Baum, Hajac, Matthes and Szymański, [The K-theory of Heegaard-type quantum 3-spheres](https://arxiv.org/abs/math/0409573). Fuzzy spheres: Madore, *The fuzzy sphere*, Class. Quantum Grav. 9 (1992).

**Check.** For the fundamental unitary of SU_q(2) in [NQ14](OBJECTS_19_QUANTUM.md#nq14) one finds ch₁/₂ = (q²−1)(c∗⊗c − c⊗c∗). So for real q ≠ 0 the condition holds only at q = 1 and q = −1, and q = −1 is the toric sphere with αβ = −βα. For 0 < abs(q) < 1 the points of SU_q(2) form a single circle, which occurs for no A(φ) in the table above. So C(SU_q(2)) is not the universal C∗-algebra of any A(φ).

## NQ28

**Connes--Landi manifolds and quantum spheres** · O19-010 · MSC2020 58B34 46L87 58J42 19D55

Noncommutative manifolds of a given dimension · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Let p ≥ 1 be an integer. Take a unital spectral triple (𝒜,H,D) as in [OS05](OBJECTS_20_SPECTRAL.md#os05) with H ≠ 0, a representation b ↦ b° of the opposite algebra on H, and for even p a grading χ. It is a noncommutative manifold of dimension p if the conditions (1) to (5) below hold. For p = 8 it is a noncommutative eight-manifold |
| Symmetry | Unitary operators on H that commute with D and χ and carry 𝒜 to 𝒜 and 𝒜° to 𝒜°. For the Dirac operator of a closed spin manifold they induce isometries |
| Dimension | The spectral dimension is exactly p. Condition (1) gives at most p. By (5) the Dixmier trace of some positive a·abs(D)^(−p) is not zero, so the exponent is not smaller |
| Classification | Two of them are the same if a unitary operator carries 𝒜, 𝒜°, D and χ to the other data. If 𝒜 is commutative and b° = b, the conditions, in a slightly stronger form, say that 𝒜 is the algebra of smooth functions on a closed oriented manifold, by a theorem of Connes |
| Realization | Closed oriented manifolds, their torus deformations in [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) for closed spin M, the quantum tori of [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05) with d = p, and the smooth functions on a closed spin manifold with values in Mₙ(ℂ) |

**G** The states of 𝒜 take the place of points, and D gives the distance sup abs(s(a)−t(a)) over all a = a∗ with ‖[D,a]‖ ≤ 1 between states s and t. **T** Finitely generated projective modules with Hermitian form take the place of vector bundles. They have no tensor product in general, because 𝒜 is not commutative. **Cn** The conditions concern the whole triple. The smooth functions on a circle also act on the spinors of a flat 2-torus. This triple has dimension two and violates (4) and (5). **Sch** All conditions are global. No open cover of 𝒜 and no descent for the cycle c or for the module of smooth vectors is used.

**Conditions.** ⨍ denotes a Dixmier trace.

(1) *Dimension.* The k-th eigenvalue of (1+D²)^(−1/2), in decreasing order, is O(k^(−1/p)).

(2) *Order one.* [a,b°] = 0 and [[D,a],b°] = 0 for all a, b in 𝒜.

(3) *Regularity.* For every a in 𝒜 the operators a and [D,a] lie in the domain of all powers of δ(T) = [abs(D),T].

(4) *Orientation.* There is a Hochschild cycle c = Σ (a₀⊗b₀°)⊗a₁⊗…⊗a_p of degree p on 𝒜 with coefficients in 𝒜⊗𝒜° such that Σ a₀b₀°[D,a₁]…[D,a_p] = χ. Here χ = 1 for odd p, and for even p χ = χ∗, χ² = 1, χ commutes with 𝒜 and 𝒜°, and χD = −Dχ.

(5) *Finiteness and absolute continuity.* The intersection of the domains of all powers of D is a finitely generated projective 𝒜-module, and it carries a Hermitian form with values in 𝒜 such that ⟨ξ,aη⟩ = ⨍ a(ξ,η)abs(D)^(−p), where abs(D)^(−p) is 0 on the kernel of D.

**Spin version.** Many texts add (6) a real structure, an antiunitary J with b° = Jb∗J⁻¹, J² = ±1, JD = ±DJ and Jχ = ±χJ with signs that depend on p modulo 8, and (7) Poincaré duality, which says that the index pairing of D on K₀(𝒜) ⊕ K₁(𝒜) is nondegenerate modulo torsion. For p = 8 all three signs are +1. Torus deformations of closed spin manifolds, quantum tori and the matrix-valued functions satisfy (6).

**Other uses.** The isospectral triples on SU_q(2), on the spheres of [NQ15](OBJECTS_19_QUANTUM.md#nq15) and on S_q⁴ in [NQ26](OBJECTS_19_QUANTUM.md#nq26) satisfy the commutation rules of (2) for a real structure only modulo an ideal of operators. For SU_q(2) and the Podleś spheres it consists of the operators whose singular values decay faster than every power of k. These triples are noncommutative manifolds in a weaker sense. For algebras without unit, such as [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07), (1) is asked after multiplication by elements of 𝒜, and the cycle of (4) and the module of (5) are formed with a larger algebra that has a unit. A category with a Serre functor that is a shift is a different notion, for which p is no spectral dimension.

**Evidence.** Connes, [Gravity coupled with matter and the foundation of non-commutative geometry](https://arxiv.org/abs/hep-th/9603053), Commun. Math. Phys. 182 (1996), 155–176, for the conditions. Connes, [On the spectral characterization of manifolds](https://arxiv.org/abs/0810.2088), J. Noncommut. Geom. 7 (2013), for the commutative case. Connes and Landi, [Noncommutative Manifolds, the Instanton Algebra and Isospectral Deformations](https://arxiv.org/abs/math/0011194), Commun. Math. Phys. 221 (2001), 141–159, for torus deformations. Dąbrowski, Landi, Sitarz, van Suijlekom and Várilly, [The Dirac operator on SU_q(2)](https://arxiv.org/abs/math/0411609), Commun. Math. Phys. 259 (2005), 729–759, for the weaker rules. Gayral, Gracia-Bondía, Iochum, Schücker and Várilly, [Moyal Planes are Spectral Triples](https://arxiv.org/abs/hep-th/0307241), for the case without unit.

**Check.** On the quantum torus of [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05) with d = p take D = Σ γʲδⱼ, where δⱼ multiplies a monomial by its exponent of Uⱼ. The chain c = Σ sgn(s) (U_s(1)…U_s(p))⁻¹ ⊗ U_s(1) ⊗ … ⊗ U_s(p) over all permutations s of 1, …, p is a Hochschild cycle. Since [D,Uⱼ] = γʲUⱼ, it represents Σ sgn(s) γ^s(1)…γ^s(p) = p! γ¹…γᵖ. For p = 8 the product γ¹…γ⁸ is self-adjoint with square 1, so c/8! is the cycle of (4). The same coefficient (U₁…U_p)⁻¹ for all s gives a cycle only if all Uⱼ commute.
