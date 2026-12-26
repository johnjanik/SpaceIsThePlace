# O20 · Hochschild and cyclic cohomology

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

OS-IDs distinguish models of O20 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Specify coefficients and topology before comparing records. Algebraic Hochschild cohomology with values in A and continuous cyclic cohomology with scalar-valued multilinear cochains answer different questions.

## OS10

**Hochschild and cyclic cohomology** · O20-010 · MSC2020 16E40 16S80

Algebraic Hochschild cohomology · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general A is an algebra over a commutative ring k and M a bimodule on which k acts in the same way from both sides. The cochains Hom(A⊗ⁿ,M), k-linear and with ⊗ over k, and the same b define HHⁿ(A,M). It is covariant in M, and an algebra map A → B gives HHⁿ(B,M) → HHⁿ(A,M). The Ext description holds if A has a unit and is projective over k, as over a field. If A has no unit, the same cochains compute HHⁿ(A⁺,M) for the algebra A⁺ with a unit added. For a Banach or Fréchet algebra the continuous theory takes jointly continuous multilinear maps into a Banach or Fréchet bimodule, and for values in the dual of A the jointly continuous forms in n+1 arguments. For a closed manifold X the continuous HHⁿ(C∞(X),C∞(X)) consists of the smooth fields of n-vectors on X. The two theories differ. For A=C([0,1]) the continuous groups with values in the dual Banach space of A vanish for n ≥ 1, while the algebraic HH¹(A,Hom(A,ℂ)) is not zero. The table keeps unital complex algebras without topology.

| Principle | Model under review |
|---|---|
| Structure | For a unital associative complex algebra A and bimodule M use cochains Hom(A⊗ⁿ,M) with Hochschild differential b |
| Symmetry | Algebra isomorphisms transport the bimodule and operations |
| Dimension | n is cochain degree. HH⁰(A,A) has vector dimension equal to that of the center |
| Classification | Compute Extⁿ over A ⊗ Aᵒᵖ from A to M using the bar resolution |
| Realization | HH¹(A,A) describes derivations modulo inner ones. HH²(A,A) governs first-order associative deformations modulo equivalence |

**G** Test a new multiplication over dual numbers with square-zero parameter ε. **T** Tensor powers here encode inputs to multilinear operations. **Cn** For normed algebras a continuity requirement changes the cochain problem. **Sch** Derived bimodule maps represent these groups.

**Check.** For A=Mₙ(ℂ) the separability element (1/n)Σᵢⱼ eᵢⱼ ⊗ eⱼᵢ splits multiplication as a bimodule map. Consequently positive Hochschild cohomology vanishes and HH⁰(A,A)=ℂ.

## OS18

**Hochschild and cyclic cohomology** · O20-010 · MSC2020 19D55 46L80 58B34

Continuous cyclic cocycle on the smooth circle · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | On the Fréchet algebra C∞(S¹) use continuous scalar multilinear cochains with cyclic symmetry up to the sign (−1)ⁿ in degree n and differential b |
| Symmetry | Orientation-preserving reparametrizations preserve the integral |
| Dimension | Degree one is a cohomological grading. Periodic cyclic theory retains parity |
| Classification | Take ψ(f₀,f₁)=(1/2πi)∫ f₀ df₁ on the positively oriented circle |
| Realization | The cocycle on invertible functions computes winding with the displayed normalization |

**G** Evaluate on (u⁻¹,u) for a smooth nowhere-zero function. **T** Products of cochains require a specified cohomology theory. **Cn** Compression of the coordinate multiplier to nonnegative modes gives the shift of [NQ04](OBJECTS_19_DYNAMICS.md#nq04). **Sch** Connes’ mixed complex uses b and B to connect Hochschild and cyclic theories. [OS23](OBJECTS_20_COHOMOLOGY.md#os23) defines cyclic cohomology for every algebra over a field of characteristic zero, with periodicity and the pairing with K₀.

**Check.** Integration of d(f₀f₁) gives antisymmetry and the Leibniz rule gives bψ=0. For u(z)=z the value is +1. The compressed shift has Fredholm index −1 in the kernel-minus-cokernel convention.

**References.** Loday, *Cyclic Homology*, chapters 1–2, and Connes, *Noncommutative Geometry*, chapter III. For continuous Hochschild cohomology Johnson, *Cohomology in Banach Algebras* (1972), Haagerup, *All nuclear C∗-algebras are amenable* (1983), and Pflaum, *On continuous Hochschild homology and cohomology groups* (1998). See also the periodic circle in [OS05](OBJECTS_20_SPECTRAL.md#os05).

## OS23

**Hochschild and cyclic cohomology** · O20-010 · MSC2020 19D55 16E40 46L80 58B34

Cyclic cohomology of an algebra with periodicity and values on K₀ · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | k is a field of characteristic zero and A an associative k-algebra, with or without unit. An n-cochain is a function φ(a₀,…,aₙ) with values in k that is k-linear in each argument. It is cyclic if φ(aₙ,a₀,…,aₙ₋₁)=(−1)ⁿφ(a₀,…,aₙ). The differential b below preserves cyclic cochains, and HCⁿ(A), n ≥ 0, is the cohomology of their complex |
| Symmetry | Algebra maps A → B pull cochains back. If A has a unit, inner automorphisms act as the identity, and φ ↦ φ#Tr below is an isomorphism from HCⁿ(A) to HCⁿ(M_q(A)) |
| Dimension | n is a cohomological degree. The map S raises it by 2, and the periodic groups HP⁰(A) and HP¹(A) keep its parity |
| Classification | Cyclic cocycles that differ by b of a cyclic cochain have the same class. HC⁰(A) is the space of traces, the forms with φ(ab)=φ(ba) |
| Realization | On a closed oriented manifold M of dimension n the form ∫f₀ df₁∧…∧dfₙ is a cyclic cocycle on C∞(M), and [OS18](OBJECTS_20_COHOMOLOGY.md#os18) has the case of the circle. With continuous cochains HP⁰ and HP¹ of C∞(M) are the sums of the homology groups of M with complex coefficients in even and in odd degrees |

**G** Two maps A → B that are the values at t=0 and t=1 of one map A → B[t] agree on HP⁰ and HP¹. **T** Connes’ cup product goes from HCᵐ(A) ⊗ HCⁿ(B) to HCᵐ⁺ⁿ(A ⊗ B). S is the product with the generator of HC²(k) that has the value 1 at (1,1,1). **Cn** A Fredholm module over A whose commutators [F,a] lie in a Schatten class has a character in these groups. Its value on K₀(A) or K₁(A) is an index. **Sch** For unital A the group HCⁿ(A) is Extⁿ in the abelian category of cyclic k-vector spaces, from the cyclic vector space of A to the one of k (Connes).

**Formulas.** For 0 ≤ j < m let dⱼ(a₀,…,aₘ)=(a₀,…,aⱼaⱼ₊₁,…,aₘ), and let dₘ(a₀,…,aₘ)=(aₘa₀,a₁,…,aₘ₋₁). For an n-cochain φ put bφ=Σ (−1)ʲ φ∘dⱼ, the sum over 0 ≤ j ≤ n+1, and Sφ=−Σ (−1)^(i+j) φ∘dᵢ∘dⱼ, the sum over 0 ≤ i < j ≤ n+2, where dⱼ is applied first. If φ is a cyclic cocycle, so is Sφ, and this gives the periodicity map S: HCⁿ(A) → HCⁿ⁺²(A). For a trace τ it is Sτ(a₀,a₁,a₂)=τ(a₀a₁a₂). HP⁰(A) and HP¹(A) are the direct limits of the groups HCⁿ(A) with n even and with n odd under S. Some authors multiply S by a nonzero factor, such as 2πi or one that depends on n, and change the pairing below to match.

**Relation to Hochschild cohomology.** If A has a unit and A*=Hom(A,k), the groups HHⁿ(A,A*) of [OS10](OBJECTS_20_COHOMOLOGY.md#os10) stand in a long exact sequence … → HCⁿ⁻¹(A) → HCⁿ⁺¹(A) → HHⁿ⁺¹(A,A*) → HCⁿ(A) → HCⁿ⁺²(A) → …, with the maps S, the map that forgets that a cocycle is cyclic, Connes’ map B, and S again. If A has no unit, let A⁺=A ⊕ k be the algebra with a unit added. Then HCⁿ(A⁺)=HCⁿ(A) ⊕ HCⁿ(k), where HCⁿ(k) is k for even n and 0 for odd n.

**Values on K₀.** Let A have a unit, let e be an idempotent in M_q(A) and φ a cyclic cocycle of degree 2m. Put ⟨e,φ⟩=(1/m!)(φ#Tr)(e,…,e), where (φ#Tr)(a₀⊗x₀,…)=φ(a₀,…,a₂ₘ)Tr(x₀⋯x₂ₘ) for aᵢ in A and matrices xᵢ over k. The value depends only on the class of e in K₀(A) and the class of φ, and ⟨e,Sφ⟩=⟨e,φ⟩, so HP⁰(A) and K₀(A) have a pairing. Without unit take K₀(A) as the kernel of K₀(A⁺) → K₀(k) and extend φ by 0 to arguments in k. The pairing of HP¹(A) with K₁(A) in degree one is the one of [OS18](OBJECTS_20_COHOMOLOGY.md#os18).

**Topology and characteristic.** For a Fréchet algebra or a C∗-algebra one takes jointly continuous cochains, and the choice of the algebra matters. For a unital nuclear C∗-algebra the continuous HCⁿ is the space of bounded traces if n is even and 0 if n is odd. So the class of OS18 needs the smooth algebra, and no continuous cyclic cocycle on C(S¹) restricts to it. In characteristic p the cyclic cochains can give other groups than the theory with the exact sequence: over 𝔽₂ they give HC²(k)=0. There one uses the double complex of b and B.

**Evidence.** Connes, *Non-commutative differential geometry* (1985), *Cohomologie cyclique et foncteurs Extⁿ* (1983) and *Noncommutative Geometry*, chapter III. Loday, *Cyclic Homology*, chapter 2. Goodwillie, *Cyclic homology, derivations, and the free loopspace* (1985), for maps A → B[t] and for nilpotent ideals. Khalkhali, [A short survey of cyclic cohomology](https://arxiv.org/abs/1008.1212), for the pairing with the factor 1/m!. Christensen and Sinclair, *On the vanishing of Hⁿ(𝒜,𝒜∗) for certain C∗-algebras* (1989), for nuclear C∗-algebras.

**Loss.** The periodic groups forget nilpotent elements. For A=k[ε]/(ε²) the traces x+yε ↦ x and x+yε ↦ y span HC⁰(A). S sends the second one to bψ for the cyclic form ψ(x+yε,x′+y′ε)=yx′−xy′, so its class in HP⁰(A) is 0, and HP⁰(A)=k.

**Check.** Let e be an idempotent and φ a cyclic cocycle of degree 2m. All faces of (e,…,e) are (e,…,e), so Sφ(e,…,e) is −φ(e,…,e) times the sum of (−1)^(i+j) over 0 ≤ i < j ≤ 2m+2. The square of the sum of (−1)ⁱ over 0 ≤ i ≤ 2m+2 is 1, and it equals 2m+3 plus twice the first sum, which is therefore −(m+1). Hence Sφ(e,…,e)=(m+1)φ(e,…,e), and the factor 1/m! makes the pairing invariant under S. For the trace τ of M₂(k) and the idempotent with rows (3,−2) and (3,−2) the values of τ, Sτ, S²τ and S³τ are 1, 1, 2 and 6, and all four pairings are 1, the rank.
