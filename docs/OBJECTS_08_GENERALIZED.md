# N23–N25, N28 and N30 · Courant, generalized and exceptional geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

N-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## N23

**Courant algebroids** · O08-023 · MSC2020 53D18 53D17

Standard exact Courant algebroid · [T21](FAMILIES_16_30.md#t21) · [T20](FAMILIES_16_30.md#t20)

**Range.** In general a Courant algebroid is a smooth real vector bundle E → M with a nondegenerate symmetric pairing, an anchor ρ: E → TM and an ℝ-bilinear operation on sections such that [a,[b,c]] = [[a,b],c] + [b,[a,c]], ρ(a)⟨b,c⟩ = ⟨[a,b],c⟩ + ⟨b,[a,c]⟩ and 2⟨[a,a],b⟩ = ρ(b)⟨a,a⟩. The Leibniz rule for [a,fb] and ρ([a,b])=[ρ(a),ρ(b)] follow. Isomorphisms are vector bundle isomorphisms over diffeomorphisms that preserve the three data. Over a point it is a Lie algebra with a nondegenerate invariant pairing, of any signature. It is exact if 0 → T*M → E → TM → 0 is exact, where the first map is the adjoint of ρ. An isotropic splitting then identifies E with the bundle of the table, with H(X,Y,·) added to the operation for a closed three-form H. The shift X+α ↦ X+α+B(X,·) replaces H by H−dB. The class of H in H³(M,ℝ) classifies exact Courant algebroids up to isomorphism over the identity of M. A diffeomorphism lifts exactly if it preserves this class, so for a nonzero class a reflection of S³ does not lift. The table is the case of class zero with a chosen splitting for which H=0.

| Principle | Model under review |
|---|---|
| Structure | E=TM ⊕ T*M with projection anchor, pairing ⟨X+α,Y+β⟩=(α(Y)+β(X))/2 and Dorfman operation [X,Y]+ℒₓβ−ιᵧdα. Use isomorphisms preserving all three |
| Symmetry | Diffeomorphisms and closed B-field shifts act |
| Dimension | Rank 2n, signature (n,n), base dimension n |
| Classification | This is the untwisted split model. Arbitrary Courant algebroids need not be exact |
| Realization | Restriction to involutive maximal isotropics gives [N18](OBJECTS_08_POISSON.md#n18) |

**G** Local vector fields and one-forms test the operation. **T** Exterior forms carry the action by contraction and wedge. **Cn** No spectral triple supplied. **Sch** The operation restricts to open sets.

**Check.** For e=X+α the Dorfman square is d(α(X)) by Cartan’s formula. On ℝ take X=∂x and α=x dx to obtain dx. Thus the full operation is not a Lie bracket.

## N24

**generalized complex and generalized Kähler manifolds** · O08-024 · MSC2020 53D18 32Q60

Generalized complex manifolds · [T21](FAMILIES_16_30.md#t21)

**Range.** In general the bundle is any exact Courant algebroid of [N23](OBJECTS_08_GENERALIZED.md#n23), so its operation may contain a closed three-form H. These structures are also called twisted generalized complex. Definition, comparison and type carry over, since every shift by a two-form fixes T*M. The two examples of the Realization row then need a condition. A complex structure is an example for H exactly if H has no part of type (0,3), which is automatic in complex dimension at most two. Type zero everywhere means that the +i eigenbundle is the graph of B+iω with ω nondegenerate. This graph is involutive exactly if dω=0 and dB=−H, so the class of H has to vanish. Let H be the volume form of S³ on S³ × S¹. The complex structure of a Hopf surface gives a generalized complex structure for H, and no structure on this bundle has type zero everywhere. Isomorphisms over a diffeomorphism φ exist only between bundles whose classes correspond under φ. The table and its Check take H=0.

| Principle | Model under review |
|---|---|
| Structure | An orthogonal endomorphism 𝒥 of N23 squaring to −Id whose +i eigenbundle is involutive after complexification. Compare by Courant isomorphisms preserving 𝒥 |
| Symmetry | Stabilizer inside the Courant automorphisms |
| Dimension | Base real 2m, bundle real rank 4m. Pointwise type is the complex dimension of the intersection of the +i eigenbundle with the complex cotangent summand |
| Classification | Type can vary and is only a partial invariant |
| Realization | Complex structures act diagonally by (−J,J*) while symplectic forms act by exchanging vector and covector components using ω and its negative inverse |

**G** Projection of the eigenbundle tests type. **T** The pure spinor line encodes the eigenbundle. **Cn** No Hilbert norm required. **Sch** Local pure spinors need not define a global generator.

**Check.** For a complex manifold the eigenbundle is T⁰¹ ⊕ T*¹⁰ and type is m. For a symplectic form it is a graph over the complexified tangent and type is zero.

## N28

**generalized complex and generalized Kähler manifolds** · O08-024 · MSC2020 53D18 32Q15

Generalized Kähler manifolds · [T21](FAMILIES_16_30.md#t21) · [T17](FAMILIES_16_30.md#t17)

**Range.** In general both structures live on one exact Courant algebroid of [N23](OBJECTS_08_GENERALIZED.md#n23), whose operation may contain a closed three-form H. Up to isomorphism over the identity the same data are a Riemannian metric g and two orthogonal complex structures I₊, I₋ such that dᶜ₊ω₊ = −dᶜ₋ω₋ and this three-form is closed. Here ω±=g(I±·,·) and dᶜ±=i(∂̄±−∂±). Up to a sign the class of this form is the class of the bundle. The pair comes from an ordinary Kähler structure exactly if I₊=I₋ or I₊=−I₋ on each component. The form is then zero, so the Realization row needs class zero. On SU(2) × U(1), which is S³ × S¹, take a bi-invariant metric with I₊ left-invariant and I₋ right-invariant. The three-form is a nonzero multiple of the volume form of S³, and there is no Kähler metric because the second Betti number is zero. The rows on symmetry, dimension and comparison hold as they stand. The table takes the untwisted bundle.

| Principle | Model under review |
|---|---|
| Structure | Two commuting integrable generalized complex structures as in [N24](OBJECTS_08_GENERALIZED.md#n24) on the same Courant bundle with −𝒥₁𝒥₂ positive in the sense that pairing a nonzero e with its image is positive |
| Symmetry | Common stabilizer of the ordered pair |
| Dimension | Base real 2m, positive and negative subbundles each rank 2m |
| Classification | Compare ordered pairs up to common Courant isomorphism. The induced generalized metric alone forgets the pair |
| Realization | An ordinary Kähler structure gives such a pair with compatible signs |

**G** Evaluate the product pairing on vectors and covectors. **T** A generalized metric reduces the split orthogonal group. **Cn** No canonical operator realization selected. **Sch** Both eigenbundles must satisfy involutivity.

**Check.** With ω(X,Y)=g(JX,Y), take 𝒥₁=(J,−J*) diagonally, the negative of the structure that N24 gives to J, and 𝒥₂(X,α)=(−ω⁻¹α,ωX) using contraction. Then −𝒥₁𝒥₂(X,α)=(g⁻¹α,gX). Pairing with (X,α) gives half the sum of the squared norms, strictly positive away from zero.

## N25

**exceptional generalized geometry** · O08-025 · MSC2020 53D18 83E50

Exceptional generalized tangent model in seven dimensions · [T21](FAMILIES_16_30.md#t21)

**Range.** Exceptional generalized geometry uses one construction for each internal dimension d from 3 to 7, with frame group G_d × ℝ⁺. The M-theory form has a base of dimension d and is glued by closed three-forms and six-forms. The type II forms have a base of dimension d−1. [N30](OBJECTS_08_GENERALIZED.md#n30) defines the bundles, their maps and their invariants. The table keeps d=7 in M-theory form with one global splitting. Its group, rank and summands do not carry over. For d=4 the group is SL(5,ℝ) and the rank is 4+6=10, for d=6 it is E₆₍₆₎ with rank 6+15+6=27. For d=8 the four summands have rank 156 and do not give the representation of dimension 248 of E₈₍₈₎.

| Principle | Model under review |
|---|---|
| Structure | Use the split local E₇₍₇₎ × ℝ⁺ model in the M-theory description on an oriented seven-manifold. Preserve the exceptional structure and anchor. Twisted patching and equations of motion are outside this model |
| Symmetry | Exceptional frame group E₇₍₇₎ × ℝ⁺, distinct from global symmetries |
| Dimension | Base 7 and generalized fiber 56 |
| Classification | Fix the exceptional model and splitting convention. Equal bundle rank does not specify its structure |
| Realization | In a splitting the summands are TM, Λ²T*M, Λ⁵T*M and T*M ⊗ Λ⁷T*M |

**G** Local sections probe the four components. **T** The fundamental 56 carries exceptional representation data. **Cn** No operator reconstruction claimed. **Sch** Gauge shifts can change splittings on overlaps.

**Check.** Ranks add as 7+21+21+7=56. On this same base N23 has rank 14. Neither number changes the seven-dimensional base or determines a spacetime dimension.

**Evidence.** See Gualtieri, [Generalized complex geometry](https://arxiv.org/abs/math/0401221), and Coimbra–Strickland-Constable–Waldram, [E_{d(d)} × ℝ⁺ Generalised Geometry, Connections and M theory](https://arxiv.org/abs/1112.3989). For the axioms and the exact case see Liu–Weinstein–Xu, [Manin triples for Lie bialgebroids](https://arxiv.org/abs/dg-ga/9508013), Uchino, [Remarks on the definition of a Courant algebroid](https://arxiv.org/abs/math/0204010), and Ševera, [Letters to Alan Weinstein about Courant algebroids](https://arxiv.org/abs/1707.00265). For the twisted pairs of N28 see Gualtieri, [Generalized Kähler geometry](https://arxiv.org/abs/1007.3485). In N28 the sign of the first structure is reversed relative to the complex example in N24 to match the chosen fundamental-form convention.

## N30

**exceptional generalized geometry** · O08-025 · MSC2020 53D18 83E50 53C10

Exceptional tangent bundles in internal dimension three to seven · [T21](FAMILIES_16_30.md#t21)

| Principle | Model under review |
|---|---|
| Structure | Vector bundle E over an oriented manifold M with a reduction of its frames to G_d × ℝ⁺, 3 ≤ d ≤ 7, an anchor E → TM and an ℝ-bilinear operation on sections. In M-theory form M has dimension d, E is locally E₀ = TM ⊕ Λ²T*M ⊕ Λ⁵T*M ⊕ (T*M ⊗ Λ⁷T*M) with the operation below, and the local copies are glued by closed three-forms and closed six-forms. The type II forms have a base of dimension d−1 |
| Symmetry | Bundle maps over orientation-preserving diffeomorphisms that preserve the three data. Closed three-forms and six-forms act locally by shifts. The group G_d × ℝ⁺ acts on fibers, and its general elements do not preserve the operation |
| Dimension | Base d, or d−1 in type II form. Rank 6, 10, 16, 27, 56 for d = 3, 4, 5, 6, 7 |
| Classification | For d ≤ 6 the gluings in M-theory form with fixed graded pieces are classified over the identity of M by the class of a closed four-form F in H⁴(M,ℝ). For d = 7 a seven-form joins F. Equal rank does not determine the frame group |
| Realization | A generalized metric is a reduction of the frames to the maximal compact subgroup H_d. In M-theory form and in a splitting it is a Riemannian metric, a three-form, a six-form and a positive function. [N25](OBJECTS_08_GENERALIZED.md#n25) is the case d = 7 in M-theory form with one global splitting |

**G** Vector fields, two-forms and five-forms test the operation separately. A shift by a three-form that is not closed changes it. **T** The fiber is an irreducible representation of G_d. It has an equivariant quadratic map to a second representation for d ≤ 5, an invariant cubic form for d = 6, and invariant symplectic and quartic forms for d = 7. **Cn** No operator algebra or spectral triple is supplied. **Sch** For d ≤ 6 the gluing in M-theory form defines a class in H¹ of the sheaf of closed three-forms, which is H⁴(M,ℝ) by the de Rham sequence.

| d | G_d | M-theory form over dimension d | Type II form over dimension d−1 | H_d | dim (G_d × ℝ⁺)/H_d |
|---|---|---|---|---|---|
| 3 | SL(3,ℝ) × SL(2,ℝ) | 3+3=6 | 2+2+2=6 | SO(3) × SO(2) | 8 |
| 4 | SL(5,ℝ) | 4+6=10 | 3+3+4=10 | SO(5) | 15 |
| 5 | Spin(5,5) | 5+10+1=16 | 4+4+8=16 | (Sp(2) × Sp(2))/ℤ₂ | 26 |
| 6 | E₆₍₆₎ | 6+15+6=27 | 5+5+16+1=27 | Sp(4)/ℤ₂ | 43 |
| 7 | E₇₍₇₎ | 7+21+21+7=56 | 6+6+32+6+6=56 | SU(8)/ℤ₂ | 71 |

The reduction on E₀ is induced from the oriented frames of TM through GL⁺(d,ℝ) ⊂ G_d × ℝ⁺ and is preserved by all shifts below. For sections V=X+ω+σ+τ and V′=Y+ω′+σ′+τ′ of E₀ the operation is [V,V′] = [X,Y] + (ℒₓω′ − ιᵧdω) + (ℒₓσ′ − ιᵧdσ − ω′∧dω) + (ℒₓτ′ − jσ′∧dω − jω′∧dσ), where (jα∧β)(Z) = ι_Zα∧β. It satisfies [U,[V,W]] = [[U,V],W] + [V,[U,W]]. For d ≤ 6 its square is [V,V] = d(ιₓω) + d(ιₓσ − ½ω∧ω), so it is not skew. A closed three-form A acts for d ≤ 6 by ω ↦ ω+ιₓA and σ ↦ σ+A∧ω+½A∧ιₓA, a closed six-form Ã by σ ↦ σ+ιₓÃ. For d = 7 both also act on τ. For d ≤ 6, writing the transition forms as differences of local three-forms Aᵢ with dAᵢ=F identifies E with E₀ on all of M, with dω−ιₓF in place of dω and dσ+F∧ω in place of dσ.

In type II form M has dimension d−1 and the fiber is TM ⊕ T*M ⊕ S ⊕ Λ⁵T*M ⊕ (T*M ⊗ Λ⁶T*M). For type IIA S consists of the forms of even degree, and the sections of E are the circle-invariant sections of the M-theory form over M × S¹ or over another principal circle bundle on M. On M × S¹ the sections X+α∧dθ, with X tangent to M, are closed under the operation and form [N23](OBJECTS_08_GENERALIZED.md#n23) over M, and F=H∧dθ gives its three-form H.

Massive type IIA has the same local bundle and a constant m, the Romans mass. An invariant section V over M × S¹ has among its parts f∂_θ, λ∧dθ, σ and dθ⊗(η∧dθ), with a function f and forms λ, σ, η on M of degree one, five and six. Expand [V,V′] in the parts of the first argument V, and write df+mλ in place of df and dσ+mη in place of dσ. The Leibniz identity still holds, m=0 is the circle reduction, and the local copies are glued by shifts that preserve the operation with m. For m ≠ 0 this is no reduction of an M-theory form. The ∂_θ-part of [V,V′]+[V′,V] is then −m(ιᵧλ+ιₓλ′), while for m=0 any two vectors of a fiber extend to local sections for which the sum vanishes.

For type IIB S consists of the forms of odd degree. Collect the one-forms and the five-forms into λ and σ with values in ℝ², and let ⟨ , ⟩ be the wedge product combined with the determinant of ℝ². The operation on X+λ+ρ+σ+τ and Y+λ′+ρ′+σ′+τ′ is [X,Y] + (ℒₓλ′ − ιᵧdλ) + (ℒₓρ′ − ιᵧdρ + ⟨dλ,λ′⟩) + (ℒₓσ′ − ιᵧdσ + dρ∧λ′ − dλ∧ρ′) + (ℒₓτ′ + ⟨jλ′,dσ⟩ − jρ′∧dρ − ⟨jσ′,dλ⟩). The gluing uses closed two-forms and six-forms with values in ℝ² and closed four-forms. In both types the reduction is again induced from the oriented frames of TM and preserved by the shifts. The equations of supergravity are conditions on a generalized metric and are no part of these definitions.

**Evidence.** Coimbra, Strickland-Constable and Waldram, [E_{d(d)} × ℝ⁺ Generalised Geometry, Connections and M theory](https://arxiv.org/abs/1112.3989), for the bundle, the operation and the twisted gluing, and [Supergravity as Generalised Geometry II](https://arxiv.org/abs/1212.1586) for generalized metrics and the equations of supergravity. Hull, [Generalised Geometry for M-Theory](https://arxiv.org/abs/hep-th/0701203), with Λ⁶TM as fourth summand, and Pires Pacheco and Waldram, [M-theory, exceptional generalised geometry and superpotentials](https://arxiv.org/abs/0804.1362), introduced the summands. Bugden, Hulík, Valach and Waldram, [G-algebroids](https://arxiv.org/abs/2103.01139), give axioms without a local model, and [Exceptional Algebroids and Type IIB Superstrings](https://arxiv.org/abs/2107.00091) treats type IIB. Hulík and Valach, [Exceptional algebroids and type IIA superstrings](https://arxiv.org/abs/2202.00355), find five local models for type IIA and relate them to two constant deformations. For the deformation by the Romans mass see Cassani, de Felice, Petrini, Strickland-Constable and Waldram, [Exceptional generalised geometry for massive IIA and consistent reductions](https://arxiv.org/abs/1605.00563). For d=8 see Hohm and Samtleben, [Exceptional field theory III: E₈₍₈₎](https://arxiv.org/abs/1406.3348).

**Check.** A generalized metric at a point has dim G_d + 1 − dim H_d parameters. A metric, a three-form, a six-form and a scale have d(d+1)/2 + C(d,3) + C(d,6) + 1. Both counts give 8, 15, 26, 43 and 71 for d = 3, 4, 5, 6 and 7. For d = 8 they differ. The group E₈₍₈₎ with maximal compact subgroup of dimension 120 gives 248+1−120=129, the fields give 36+56+28+1=121. The four summands have rank 8+28+56+64=156, and the representation of dimension 248 needs 56+28+8 more. The operation then has to be enlarged by a constrained parameter, so d = 8 lies outside this definition.
