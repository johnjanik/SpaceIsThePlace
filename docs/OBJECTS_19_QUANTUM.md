# O19 · Quantum symmetry and homogeneous spaces

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Throughout the compact deformations take 0 < q < 1, unless a Range line names other values. Use minimal C∗ tensor products for compact quantum groups and algebraic tensor products for Hopf cores. Q04-005 groups the Podleś sphere with its ambient quantum group. For placement follow NQ15 and Q04-004 for the specified sphere triple. Preserve Q04-005 as a source association only.

## NQ14

**quantum $\operatorname{SU}_q(2)$** · O19-014 · MSC2020 46L67 20G42 58B32

Compact quantum SU(2) · [T37](FAMILIES_31_45.md#t37) · [T36](FAMILIES_31_45.md#t36)

**Range.** In general q is real with 0 < abs(q) ≤ 1, and for each value the relations give a compact quantum group as in [NQ22](OBJECTS_19_QUANTUM.md#nq22). Maps are unital ∗-homomorphisms that respect Δ. For q = 1 this is C(SU(2)). The same relations with abs(q) > 1 give nothing new, because a ↦ a∗, c ↦ qc∗ identifies the quantum groups for 1/q and q. No other two nonzero real values give isomorphic quantum groups: on the entries of the only irreducible corepresentation of dimension two the antipode has the eigenvalues 1, −1, −q and −1/q. The C∗-algebras without Δ are isomorphic for all q with 0 < abs(q) < 1. The Check needs q² ≠ 1. For q = −1 the characters form two circles, c = 0 and a = 0. The polynomial core exists for every complex q ≠ 0 as the Hopf algebra O_q(SL₂) of [NQ27](OBJECTS_19_QUANTUM.md#nq27), and the involution needs real q. The table takes 0 < q < 1.

| Principle | Model under review |
|---|---|
| Structure | Take the universal C∗-algebra making the matrix with rows (a,−q c*) and (c,a*) unitary, with c normal |
| Symmetry | Coproduct is matrix multiplication across tensor legs |
| Dimension | Three is the real dimension of the classical group at q=1. The fundamental corepresentation has vector dimension two |
| Classification | Retain the coproduct and polynomial Hopf core |
| Realization | A diagonal circle subgroup sets c to zero and a to the circle coordinate |

**G** Characters form the maximal classical subgroup, the diagonal circle. **T** The fundamental unitary generates the corepresentation category under tensor operations and subobjects. **Cn** Use the invariant Haar state. **Sch** Intertwiners form a rigid C∗ tensor category.

**Check.** Subtracting aa*+q²cc*=1 from a*a+c*c=1 in a scalar representation forces c=0, so the characters form a circle.

## NQ15

**Podleś spheres** · O19-015 · MSC2020 58B32 46L67 58B34

Standard Podleś sphere · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general let 0 < q < 1 and 0 ≤ κ ≤ ∞. S²_(q,κ) is the universal unital C∗-algebra with generators A = A∗ and B and BA = q²AB, B∗B = A−A²+κ, BB∗ = q²A−q⁴A²+κ, where Podleś writes c for κ. For κ = ∞ take B∗B = 1−A², BB∗ = 1−q⁴A². Only q² enters, so −q gives the same algebra, and q = 1 gives the classical S². In [NQ14](OBJECTS_19_QUANTUM.md#nq14) put A = c∗c+√κ q⁻¹(ac+c∗a∗) and B = ac∗+√κ(a²−qc∗²), for κ = ∞ only the factors of √κ. So every S²_(q,κ) is a left coideal, on which SU_q(2) coacts with each integral spin once. Equivariant isomorphisms exist only for equal κ. The table is the case κ = 0. For κ > 0 no quantum subgroup gives the sphere, so the rows Structure and Realization and the readings G, T and Cn, which use the circle, fail. For κ = 0 the algebra is ℂ1 plus the compact operators, for κ > 0 it consists of the pairs of elements of the Toeplitz algebra [NQ04](OBJECTS_19_DYNAMICS.md#nq04) with equal symbols. Every κ has an equivariant triple of spectral dimension two. For κ = −q²ⁿ/(1+q²ⁿ)², n ≥ 1, the same relations give the finite members Mₙ(ℂ).

| Principle | Model under review |
|---|---|
| Structure | Take the right circle fixed subalgebra of NQ14 via the diagonal subgroup |
| Symmetry | Left quantum SU(2) coacts |
| Dimension | The classical quotient has real dimension two. Choose an equivariant Dirac model with linear eigenvalue growth in spin and linear multiplicities, giving spectral dimension two |
| Classification | Fix the standard quotient member of the Podleś family |
| Realization | The spectral subspaces of the circle action yield associated line modules |

**G** The fixed point condition tests descent. **T** Circle weights select the associated modules. **Cn** Haar averaging projects onto the invariant algebra. **Sch** Equivariant modules retain the left coaction.

**Check.** Both a and c have weight one, so ac* has weight zero. The summability series behaves as Σ n^(1−s), converging for s > 2.

## NQ20

**quantum groups** · O19-020 · MSC2020 17B37 16T20

Drinfeld–Jimbo enveloping algebra for sl₂ · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general let 𝔤 be a complex semisimple Lie algebra with Cartan matrix (aᵢⱼ), dᵢ the smallest positive integers that make (dᵢaᵢⱼ) symmetric, q ≠ 0 complex, qᵢ = q^(dᵢ) and qᵢ² ≠ 1. U_q(𝔤) has generators Eᵢ, Fᵢ and commuting invertible Kᵢ with KᵢEⱼKᵢ⁻¹ = qᵢ^(aᵢⱼ)Eⱼ, KᵢFⱼKᵢ⁻¹ = qᵢ^(−aᵢⱼ)Fⱼ, EᵢFⱼ−FⱼEᵢ = δᵢⱼ(Kᵢ−Kᵢ⁻¹)/(qᵢ−qᵢ⁻¹) and, for i ≠ j, Σᵣ (−1)ʳ [1−aᵢⱼ choose r] Eᵢ^(1−aᵢⱼ−r)EⱼEᵢʳ = 0 and the same for F, with q-binomials, Laurent polynomials in qᵢ built from (qᵢⁿ−qᵢ⁻ⁿ)/(qᵢ−qᵢ⁻¹). The coproduct of the table holds for each i. Sameness is isomorphism of Hopf algebras as in [NQ21](OBJECTS_19_QUANTUM.md#nq21). If q is no root of unity, the finite-dimensional type-one modules are semisimple, with the highest weights and dimensions known from 𝔤. At roots of unity this fails, and the versions with divided powers or of finite dimension are other algebras. Over ℂ[[ħ]] one puts q = exp(ħ/2), Kᵢ = exp(ħdᵢHᵢ/2) and completes the tensor products. This is one of five uses of the name quantum group, see [NQ27](OBJECTS_19_QUANTUM.md#nq27). The table takes sl₂.

| Principle | Model under review |
|---|---|
| Structure | Over ℂ with q nonzero and not a root of unity, use K invertible with KEK⁻¹=q²E, KFK⁻¹=q⁻²F and EF−FE=(K−K⁻¹)/(q−q⁻¹) |
| Symmetry | K is group-like. Set ΔE=E⊗1+K⊗E and ΔF=F⊗K⁻¹+1⊗F |
| Dimension | Finite-dimensional simple type-one modules of highest weight n ≥ 0 have vector dimension n+1 |
| Classification | Use the Hopf algebra with the displayed coproduct convention |
| Realization | Matrix coefficients give a quantized function algebra with additional choices for a compact form |

**G** Test relations on weight modules. **T** The coproduct defines tensor products. **Cn** No operator norm completion assumed. **Sch** Keep the tensor category of type-one modules.

**Check.** The two-dimensional simple tensored with itself splits into highest weights two and zero, accounting for 3+1 dimensions.

## NQ21

**Hopf algebras** · O19-021 · MSC2020 16T05 18M05

Group Hopf algebra · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general let k be a commutative ring. A Hopf algebra over k is an associative unital k-algebra H with algebra homomorphisms Δ: H → H⊗H and ε: H → k that are coassociative and counital, and a k-linear map S: H → H with Σ S(h₁)h₂ = ε(h)1 = Σ h₁S(h₂), where Δh = Σ h₁⊗h₂. The antipode S is unique and reverses products and coproducts. Maps are algebra homomorphisms that respect Δ and ε, and then they respect S. The bijective ones are the isomorphisms. Some authors also ask that S be bijective. S² is the identity for commutative and for cocommutative H, and in [NQ20](OBJECTS_19_QUANTUM.md#nq20) S²(E) = q⁻²E. If H is finitely generated and projective over k, its dual is a Hopf algebra, and over a field the finite dual is one for every H. Over a field the group-like elements span the Hopf algebra only if it is a group algebra, so the Classification row holds for group algebras alone. Commutative Hopf algebras are the function algebras of affine group schemes. In the graded version the product of H⊗H carries signs. The table takes k = ℂ and the group algebra of a finite group.

| Principle | Model under review |
|---|---|
| Structure | For finite H take ℂ[H] with Δh=h⊗h, ε(h)=1 and antipode h⁻¹ |
| Symmetry | Hopf automorphisms permute group-like elements compatibly with multiplication |
| Dimension | Vector dimension equals the order of H |
| Classification | The group-like elements recover H |
| Realization | The dual Hopf algebra is the function algebra on H |

**G** Algebra maps to endomorphisms are linear representations. **T** The coproduct induces diagonal tensor actions. **Cn** The regular representation gives a finite C∗ model with h*=h⁻¹. **Sch** Finite-dimensional modules have duals via the antipode.

**Check.** For H=S₃ the product is noncommutative but Δ is cocommutative on every basis element.

## NQ22

**compact quantum groups** · O19-022 · MSC2020 46L67 18M25

Woronowicz compact quantum group · [T37](FAMILIES_31_45.md#t37) · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | A nonzero unital C∗-algebra A with coassociative unital coproduct such that Δ(A)(1⊗A) and Δ(A)(A⊗1) have dense linear spans |
| Symmetry | Left and right invariance specify the Haar state |
| Dimension | Intrinsic tensor dimension can differ from underlying Hilbert dimension |
| Classification | Distinguish universal and reduced completions of the polynomial Hopf algebra. [NQ27](OBJECTS_19_QUANTUM.md#nq27) compares this use of the name quantum group with four others |
| Realization | Unitary coefficient spaces span a dense subalgebra |

**G** Characters detect only classical symmetries. **T** Use rigid unitary representations with their concrete fiber functor for reconstruction of the core. **Cn** The Haar GNS representation defines the reduced completion. **Sch** The forgetful tensor functor is extra data beyond fusion rules.

**Check.** For NQ14 with 0 < q < 1 the fundamental intrinsic dimension q+q⁻¹ exceeds its ordinary dimension two. At q = 1 both are two.

## NQ23

**quantum homogeneous spaces** · O19-023 · MSC2020 46L67 58B32

Right subgroup quotient · [T37](FAMILIES_31_45.md#t37) · [T36](FAMILIES_31_45.md#t36)

**Range.** In general G = (A,Δ) is a compact quantum group as in [NQ22](OBJECTS_19_QUANTUM.md#nq22). A quantum homogeneous space is a unital C∗-algebra B ≠ 0 with an injective unital ∗-homomorphism δ: B → A⊗B such that (Δ⊗id)δ = (id⊗δ)δ, (A⊗1)δ(B) has dense span in A⊗B and δ is ergodic: δ(b) = 1⊗b only for scalars b. Maps are unital ∗-homomorphisms that respect δ. Two uses are narrower. B is embeddable if it is isomorphic to a left coideal, a unital C∗-subalgebra B of A with Δ(B) ⊂ A⊗B. B is a quotient if a quantum subgroup gives it as in the table. Quotients are embeddable, and embeddable spaces are ergodic. No converse holds: the spheres of [NQ15](OBJECTS_19_QUANTUM.md#nq15) with κ > 0 are embeddable and no quotients, and M₂(ℂ) with conjugation by SU(2) is ergodic and does not embed into the commutative C(SU(2)). For a classical group and commutative B all three give G/H with H closed. For noncompact G ergodicity is too weak: ℤ acts ergodically on the circle by an irrational rotation, without a closed orbit. [NQ27](OBJECTS_19_QUANTUM.md#nq27) treats that case. The table takes quotients.

| Principle | Model under review |
|---|---|
| Structure | Given compact quantum G and a surjective compatible map π to the functions of H, take elements x with (id⊗π)Δx=x⊗1 |
| Symmetry | The left G coaction restricts by coassociativity |
| Dimension | No general dimension subtraction for this C∗ construction |
| Classification | Keep the fixed algebra with its coaction. General ergodic coactions need not arise this way |
| Realization | Average the right coaction with the Haar state of H |

**G** Invariant elements solve an equalizer condition. **T** H corepresentations supply associated modules in the principal setting. **Cn** Averaging gives a conditional expectation. **Sch** Equivariant modules form a module category.

**Check.** For H=G apply Haar averaging to see the quotient consists of scalars. For trivial H the quotient retains all of A.

## NQ24

**quantum $G_2$ spaces (framework-dependent)** · O19-016 · MSC2020 20G42 46L67

Compact quantum group of type G₂ · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general 0 < q < 1 and K is a compact, connected and simply connected Lie group with complexified Lie algebra 𝔤. The matrix coefficients of the finite-dimensional type-one modules of U_q(𝔤) in [NQ20](OBJECTS_19_QUANTUM.md#nq20) span a Hopf algebra. With the involution Kᵢ∗ = Kᵢ, Eᵢ∗ = FᵢKᵢ of U_q(𝔤) these modules become unitary, and the coefficients form the polynomial core of a compact quantum group K_q as in [NQ22](OBJECTS_19_QUANTUM.md#nq22). For 𝔤 = sl₂ it is [NQ14](OBJECTS_19_QUANTUM.md#nq14). For type G₂ there is one group K, since the simply connected one has trivial center. A quantum space of K_q is a unital C∗-algebra with a coaction of K_q, and the homogeneous ones are the ergodic ones of [NQ23](OBJECTS_19_QUANTUM.md#nq23). An example is the quotient of K_q by its maximal torus T², with the classical limit K/T² of dimension twelve. No quotient of the classical G₂ has dimension seven, because G₂ has no closed subgroup of dimension seven. The table takes K_q itself for type G₂.

| Principle | Model under review |
|---|---|
| Structure | Use representative functions of the compact real form of the Drinfeld–Jimbo deformation in type G₂ |
| Symmetry | The quantum group acts on itself by coproduct |
| Dimension | Fourteen is the classical compact Lie group dimension. Seven is the vector dimension of the smaller fundamental representation |
| Classification | Fix root datum, deformation parameter and reduced completion |
| Realization | Matrix coefficients of type-one modules generate the polynomial core |

**G** Test the coaction on finite-dimensional coefficient spaces. **T** Highest weights index irreducible corepresentations. **Cn** Complete in the Haar representation. **Sch** The tensor category retains the exceptional root datum through its representation theory.

**Check.** Twelve roots plus rank two give the classical dimension fourteen. A seven-dimensional representation does not give this group a seven-dimensional base. See [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16) for a different reading.

**References.** Woronowicz, *Compact matrix pseudogroups*, Podleś, *Quantum spheres*, [Dirac operators on all Podleś quantum spheres](https://arxiv.org/abs/math/0606480), Neshveyev and Tuset, *Compact Quantum Groups and Their Representation Categories*, and Chari and Pressley, *A Guide to Quantum Groups*. The generators and relations of NQ14 go back to Woronowicz, [Twisted SU(2) group. An example of a non-commutative differential calculus](https://doi.org/10.2977/prims/1195176848), Publ. RIMS 23 (1987), 117–181. Quantum subgroups and their quotients in NQ23: Podleś, [Symmetries of quantum spaces. Subgroups and quotient spaces of quantum SU(2) and SO(3) groups](https://arxiv.org/abs/hep-th/9402069), Commun. Math. Phys. 170 (1995), 1–20. Ergodic coactions: De Commer, [Actions of compact quantum groups](https://arxiv.org/abs/1604.00159). Hopf algebras in general: Montgomery, *Hopf Algebras and Their Actions on Rings* (1993).

## NQ26

**Connes--Landi manifolds and quantum spheres** · O19-010 · MSC2020 58B32 46L67 20G42 46L80

q-deformed spheres of all dimensions · [T37](FAMILIES_31_45.md#t37) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | For 0 < q < 1 and n ≥ 1 the sphere S_q^(2n−1) is the universal C∗-algebra with generators z₁, …, zₙ and relations zⱼzᵢ = q zᵢzⱼ for i < j, zⱼ∗zᵢ = q zᵢzⱼ∗ for i ≠ j, zᵢ∗zᵢ = zᵢzᵢ∗+(1−q²) Σ zⱼzⱼ∗ with the sum over j > i, and Σ zᵢzᵢ∗ = 1. For n ≥ 0 the sphere S_q^(2n) is the quotient of S_q^(2n+1) by zₙ₊₁ = zₙ₊₁∗ |
| Symmetry | Phases zᵢ ↦ λᵢzᵢ act, with λₙ₊₁ = ±1 on an even sphere. The quantum group SU_q(n) of [NQ24](OBJECTS_19_QUANTUM.md#nq24) coacts on S_q^(2n−1) for n ≥ 2, and quantum orthogonal groups coact on the even spheres |
| Dimension | N = 2n−1 or N = 2n is the real dimension at q = 1. A spectral dimension belongs to a chosen operator. The isospectral triple of D'Andrea, Dąbrowski and Landi on S_q⁴ has the value four |
| Classification | Maps are unital ∗-homomorphisms, for quantum homogeneous spaces those that respect the coaction. For fixed N the C∗-algebras of all q in (0,1) are isomorphic. For N ≥ 2 the ∗-algebra of polynomials determines q |
| Realization | S_q³ is SU_q(2) with z₁ = a∗ and z₂ = c∗ in [NQ14](OBJECTS_19_QUANTUM.md#nq14). In general zᵢ = uᵢ₁∗ for the fundamental unitary u of SU_q(n), and for n ≥ 2 the sphere S_q^(2n−1) is the quotient of SU_q(n) by SU_q(n−1) in the sense of [NQ23](OBJECTS_19_QUANTUM.md#nq23) |

**G** For N ≥ 1 a character sends z₁ to a number of absolute value 1 and all other generators to 0. So the points form one circle. S_q⁰ has two points. **T** The coaction splits the polynomials on S_q^(2n−1) into the same irreducible corepresentations of SU_q(n), with the same multiplicities, as on the classical sphere. **Cn** K₀ and K₁ are those of the classical sphere, ℤ and ℤ for odd N, ℤ² and 0 for even N. From N = 2 on the algebra contains the compact operators, so it has no faithful bounded trace. **Sch** S_q^(2n) is a quotient of S_q^(2n+1) by definition, and S_q^(2n−1) is the quotient of S_q^(2n) by zₙ₊₁ = 0. So the chain S⁰ ⊂ S¹ ⊂ S² ⊂ … of classical spheres survives. No descent is used.

**Representations.** For k = (k₁, …, kₙ₋₁) with integers kⱼ ≥ 0 and for abs(λ) = 1 let zⱼ send the basis vector e_k to q^(k₁+…+kⱼ₋₁) √(1−q^(2kⱼ+2)) times the basis vector with kⱼ raised by 1, for j < n, and let zₙ multiply e_k by λq^(k₁+…+kₙ₋₁). These operators satisfy the relations of S_q^(2n−1), and all λ together give a faithful representation. For S_q^(2n) take n+1 generators and λ = ±1.

**Extensions.** Let 𝒦 be the compact operators. The ideal generated by the last generator gives exact sequences 0 → 𝒦⊗C(S¹) → C(S_q^(2n−1)) → C(S_q^(2n−3)) → 0 for n ≥ 2 and 0 → 𝒦⊕𝒦 → C(S_q^(2n)) → C(S_q^(2n−1)) → 0 for n ≥ 1.

**Comparison with torus deformations.** The integral over the classical sphere stays a faithful trace on every sphere of [NQ09](OBJECTS_19_DEFORMATIONS.md#nq09). So for N ≥ 2 none of the algebras C(S_q^N) is one of them. Landi calls the q-deformed ones quantum spheres and the toric ones noncommutative spheres. Where a text uses one name for both, the relations decide.

**Other q-deformed four-spheres.** Dąbrowski, Landi and Masuda take the suspension of SU_q(2), which consists of the continuous maps from [0,1] to C(SU_q(2)) with scalar values at both ends. Its center contains the continuous functions on [0,1], while the center of the algebra C(S_q⁴) above is ℂ. Landi, Pagani and Reina construct a four-sphere from a quantum symplectic group. A text has to say which four-sphere it means.

**Evidence.** Vaksman and Soibelman, *Algebra of functions on the quantum group SU(n+1) and odd-dimensional quantum spheres*, Leningrad Math. J. 2 (1991), 1023–1042. Hong and Szymański, *Quantum spheres and projective spaces as graph algebras*, Commun. Math. Phys. 232 (2002), for both parities and the independence of q. D'Andrea, [Quantum spheres as graph C∗-algebras: a review](https://arxiv.org/abs/2312.16481), and [Isomorphisms of quantum spheres](https://arxiv.org/abs/2406.17288) for the polynomial algebras in odd dimension. Hawkins and Landi, [Fredholm modules for quantum Euclidean spheres](https://arxiv.org/abs/math/0210139), for the quantum orthogonal groups. D'Andrea, Dąbrowski and Landi, [The isospectral Dirac operator on the 4-dimensional orthogonal quantum sphere](https://arxiv.org/abs/math/0611100). Dąbrowski, Landi and Masuda, [Instantons on the quantum 4-spheres S⁴_q](https://arxiv.org/abs/math/0012103). Landi, Pagani and Reina, [A Hopf bundle over a quantum four-sphere from the symplectic group](https://arxiv.org/abs/math/0407342). For the two names Landi, [Noncommutative spheres and instantons](https://arxiv.org/abs/math/0307032).

**Check.** For N = 2 put B = z₁∗ and A = z₂ = z₂∗. The relations become BA = qAB, B∗B = 1−A² and BB∗ = 1−q²A². These are the relations of the Podleś sphere with κ = ∞ in [NQ15](OBJECTS_19_QUANTUM.md#nq15) for √q in place of q. So S_q² is the equatorial Podleś sphere, a left coideal of the quantum SU(2) with parameter √q that no quantum subgroup gives.

## NQ27

**quantum groups** · O19-020 · MSC2020 16T20 17B37 20G42 46L67

Five uses of the name quantum group · [T37](FAMILIES_31_45.md#t37) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | The name stands for five kinds of data, defined below: (a) quantized enveloping algebras, (b) quantized function algebras, (c) Hopf algebras, (d) compact quantum groups, (e) locally compact quantum groups |
| Symmetry | In all five a coassociative coproduct takes the place of the group law. In (d) and (e) an invariant state or invariant weights take the place of Haar measure |
| Dimension | There is no common dimension. In (a) and (b) for 𝔤 and q no root of unity the algebra grows like polynomials in dim 𝔤 variables. In (c) and (d) finite-dimensional examples exist, such as the functions on a finite group |
| Classification | Say which data are kept: an algebra with coproduct over a field or over ℂ[[ħ]], an involution, a C∗-completion or a von Neumann algebra. Isomorphisms respect the coproduct, and in (d) and (e) also the involution |
| Realization | The quantum group SU_q(2) is the Hopf algebra O_q(SL₂) with involution in (b), the C∗-algebra of [NQ14](OBJECTS_19_QUANTUM.md#nq14) in (d), and the von Neumann algebra that it generates in the Haar representation in (e). In (a) U_q(sl₂) belongs to it, as the enveloping algebra belongs to SU(2) |

**G** Algebra maps from a Hopf algebra H to a commutative algebra form a group under convolution. They see only the largest commutative quotient of H, for O_q(SL₂) with q² ≠ 1 the diagonal torus. **T** The finite-dimensional modules in (a) and comodules in (b) and (c) form tensor categories with a fiber functor to vector spaces. In (d) the rigid C∗-tensor category of unitary corepresentations with its fiber functor reconstructs the polynomial core. **Cn** Only (d) and (e) carry a norm. There the algebra acts on the GNS space of the Haar state or of the invariant weight. **Sch** The version of (a) over ℂ[[ħ]] is a family over a formal disc with fiber U(𝔤) at ħ = 0. No descent is used in the other uses.

(a) **Quantized enveloping algebras.** The Hopf algebras U_q(𝔤) of [NQ20](OBJECTS_19_QUANTUM.md#nq20) for a complex semisimple Lie algebra 𝔤 and a complex number q, and the version over ℂ[[ħ]] with completed tensor products.

(b) **Quantized function algebras.** Let q be no root of unity and G the connected, simply connected group with Lie algebra 𝔤. O_q(G) is the Hopf algebra of linear forms on U_q(𝔤) that the matrix coefficients of the finite-dimensional type-one modules span. For every q ≠ 0 the algebra O_q(SL₂) has generators a, b, c, d with ab = qba, ac = qca, bd = qdb, cd = qdc, bc = cb, ad−qbc = 1 and da−q⁻¹bc = 1. Faddeev, Reshetikhin and Takhtajan define the classical series by relations of this kind.

(c) **Hopf algebras.** Every Hopf algebra H as in [NQ21](OBJECTS_19_QUANTUM.md#nq21), read as the functions on a quantum group. The category of quantum groups is then the opposite of the category of Hopf algebras. This is the use of Drinfeld. Narrower uses ask that H be neither commutative nor cocommutative, or that H be quasitriangular: there is an invertible R in H⊗H with RΔ(h)R⁻¹ = Δ^op(h) for all h, (Δ⊗id)R = R₁₃R₂₃ and (id⊗Δ)R = R₁₃R₁₂.

(d) **Compact quantum groups.** The C∗-algebras with coproduct of [NQ22](OBJECTS_19_QUANTUM.md#nq22). Their polynomial cores are the Hopf ∗-algebras that are spanned by the matrix coefficients of finite-dimensional unitary corepresentations.

(e) **Locally compact quantum groups.** A von Neumann algebra M ≠ 0 with an injective normal unital ∗-homomorphism Δ: M → M⊗̄M, (Δ⊗id)Δ = (id⊗Δ)Δ, for which normal semifinite faithful weights φ and ψ exist that are invariant from the left and from the right: φ((ω⊗id)Δ(x)) = ω(1)φ(x) and ψ((id⊗ω)Δ(x)) = ω(1)ψ(x) for all normal positive functionals ω and all positive x of finite weight. This is the definition of Kustermans and Vaes.

**Relations.** (a) for complex q and (b) are cases of (c). For 0 < q < 1 the algebra O_q(G) with the involution of [NQ24](OBJECTS_19_QUANTUM.md#nq24) is the core of a compact quantum group. Every core of (d) is a case of (c), and every (d) gives a case of (e) through its Haar state. A quantum group (e) comes from (d) exactly if φ(1) is finite. The commutative cases of (e) are the algebras L^∞(G) of locally compact groups G. No converse holds: the algebra of Sweedler in the Check is in (c) and is no core, and L^∞(ℝ) is in (e) and not compact. For one 𝔤 the uses (a) and (b) differ: U_q(sl₂) has the group-like elements Kⁿ, and O_q(SL₂) has only 1. Over ℂ[[ħ]] the algebras (a) are quasitriangular in the completed sense. U_q(sl₂) with q no root of unity is not quasitriangular, since its R exists only in a completion.

**Homogeneous spaces.** For compact quantum groups see [NQ23](OBJECTS_19_QUANTUM.md#nq23). For a Hopf algebra H over a field a quantum homogeneous space is a left coideal subalgebra B, Δ(B) ⊂ H⊗B, over which H is faithfully flat. For the function algebra of an affine algebraic group G these are the function algebras of the affine quotients G/K. For a locally compact quantum group it is a von Neumann subalgebra N ⊂ M with Δ(N) ⊂ M⊗̄N. For M = L^∞(G) these are the algebras L^∞(G/K) with K closed. Kasprzak and Sołtan compare several definitions and single out spaces of this kind, which they call embeddable.

**Evidence.** Drinfeld, *Quantum groups* (ICM 1986), for (a) and (c). Jimbo, *A q-difference analogue of U(g) and the Yang–Baxter equation*, Lett. Math. Phys. 10 (1985), 63–69. Faddeev, Reshetikhin and Takhtajan, *Quantization of Lie groups and Lie algebras*, Leningrad Math. J. 1 (1990), 193–225, for (b). Dijkhuizen and Koornwinder, [CQG algebras: a direct algebraic approach to compact quantum groups](https://arxiv.org/abs/hep-th/9406042), for the cores in (d). Kustermans and Vaes, [Locally compact quantum groups in the von Neumann algebraic setting](https://arxiv.org/abs/math/0005219), for (e). Homogeneous spaces: Müller and Schneider, *Quantum homogeneous spaces with faithfully flat module structures*, Israel J. Math. 111 (1999), 157–190, Kasprzak and Sołtan, [Embeddable quantum homogeneous spaces](https://arxiv.org/abs/1210.2221), and Takesaki and Tatsuuma, *Duality and subgroups* (1971).

**Check.** The algebra of Sweedler over ℂ has the basis 1, g, x, gx with g² = 1, x² = 0, xg = −gx, Δg = g⊗g and Δx = x⊗1+g⊗x. The span of x and gx is an ideal with square 0. A core of finite dimension is a C∗-algebra, and a C∗-algebra has no nilpotent ideal except 0. So this Hopf algebra belongs to (c) and is the core of no compact quantum group. The group algebra ℂ[H] of [NQ21](OBJECTS_19_QUANTUM.md#nq21) belongs to (c), and with h∗ = h⁻¹ it gives cases of (d) and (e).
