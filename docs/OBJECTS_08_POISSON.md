# N17–N22 · Poisson brackets, orbits and integration

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

N-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## N17

**Poisson** · O08-017 · MSC2020 53D17 17B63

Poisson manifolds · [T20](FAMILIES_16_30.md#t20)

| Principle | Model under review |
|---|---|
| Structure | Bivector π whose bracket {f,g}=π(df,dg) on smooth functions satisfies Jacobi. Maps preserve brackets by pullback |
| Symmetry | Poisson diffeomorphisms |
| Dimension | Ambient n and possibly varying even rank |
| Classification | Poisson isomorphisms match bivectors. Leaf dimensions alone omit symplectic forms |
| Realization | Define π♯ by β(π♯α)=π(α,β). Its image integrates to symplectic leaves. The Hamiltonian field of f is X_f=−π♯df, so X_f g={g,f} as in [PH02](CLASSIFIERS_08_CLASSICAL.md#ph02). A symplectic form ω gives the π for which −π♯ is the inverse of X ↦ ι_Xω, and then {f,g}=ω(X_f,X_g) |

**G** Pairs of scalar functions test π. **T** The cotangent Lie algebroid packages the bracket. **Cn** By Kontsevich every π has a formal star product as in [T37](FAMILIES_31_45.md#t37), canonical up to gauge equivalence. A quantization by operators needs extra input. **Sch** Local Poisson brackets restrict to opens.

**Check.** On ℝ² take π=x ∂x∧∂y. The Jacobi trivector vanishes by dimension. Each open half-plane is a leaf. Every point on x=0 is a zero-dimensional leaf.

## N18

**Dirac** · O08-018 · MSC2020 53D17 53D18

Dirac structures in an untwisted exact Courant bundle · [T20](FAMILIES_16_30.md#t20) · [T21](FAMILIES_16_30.md#t21)

**Range.** The same definition applies to every exact Courant algebroid of [N23](OBJECTS_08_GENERALIZED.md#n23). In a splitting its operation contains a closed three-form H, and the subbundles are called H-twisted Dirac structures. Rank, Lie algebroid and comparison stay as in the table. The Classification row changes. The graph of a two-form B is involutive exactly if dB=−H. The graph of a bivector π is involutive exactly if {f,{g,h}}+{g,{h,f}}+{h,{f,g}} = H(X_f,X_g,X_h) for all smooth functions f, g, h, with {f,g}=π(df,dg) and X_f=−π♯df as in [N17](OBJECTS_08_POISSON.md#n17). In the Check T*M is a Dirac structure for every H, while TM is one only for H=0. Shifts by closed two-forms preserve H, and the shift by any two-form B replaces H by H−dB. So for exact H the twisted structures correspond to the untwisted ones. If the class of H in H³(M,ℝ) is nonzero, no two-form has an involutive graph. The table takes H=0, the notion of Courant.

| Principle | Model under review |
|---|---|
| Structure | A maximal isotropic subbundle of TM ⊕ T*M closed under the Dorfman operation of N23. Compare under Courant isomorphisms carrying the subbundle |
| Symmetry | Closed two-form transforms act on the family |
| Dimension | Subbundle rank n on an n-manifold |
| Classification | The graph of a two-form is involutive precisely for a closed form. A bivector graph is involutive precisely for a Poisson tensor |
| Realization | Restrict the anchor and bracket to obtain a Lie algebroid |

**G** Local sections test involutivity. **T** No tensor fiber functor fixed. **Cn** This use of Dirac refers to a subbundle, distinct from a spin Dirac operator. **Sch** Sections glue by restriction.

**Check.** The zero two-form gives TM and the zero bivector gives T*M. Both are Dirac structures but have anchor ranks n and zero, distinguishing them for n > 0.

## N19

**Jacobi manifolds** · O08-019 · MSC2020 53D17 53D10

Jacobi geometry on a trivial line bundle · [T20](FAMILIES_16_30.md#t20) · [T19](FAMILIES_16_30.md#t19)

| Principle | Model under review |
|---|---|
| Structure | Use a Lie bracket of functions of the form Λ(df,dg)+fE(g)−gE(f) for a bivector and vector field. Maps preserve the bracket by pullback |
| Symmetry | Diffeomorphisms preserving the pair |
| Dimension | Ambient dimension unrestricted |
| Classification | E is recovered as the bracket of 1 with a function. Nontrivial Jacobi line bundles require additional data |
| Realization | Setting E=0 gives Poisson geometry. A contact form supplies a Jacobi bracket with E its Reeb field |

**G** First jets suffice to evaluate the bracket. **T** The first jet bundle carries a Lie algebroid. **Cn** No Hilbert realization specified. **Sch** The bracket is a local bidifferential operator.

**Check.** For N06 with Reeb field ∂z the bracket of 1 and z is 1. A Poisson bracket always kills constants.

## N20

**symplectic groupoids** · O08-020 · MSC2020 53D17 58H05

Symplectic Lie groupoids · [T20](FAMILIES_16_30.md#t20) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | A Lie groupoid with symplectic form ω satisfying m*ω=pr₁*ω+pr₂*ω on composable pairs. Use symplectic groupoid isomorphisms |
| Symmetry | Groupoid automorphisms preserving ω |
| Dimension | Arrow manifold 2n over base n, with Lagrangian units |
| Classification | The base Poisson data determine a source-simply-connected integration up to isomorphism when integrable, allowing non-Hausdorff arrows as needed |
| Realization | Choose target Poisson and source anti-Poisson. Differentiation gives the cotangent Lie algebroid |

**G** Composable pairs test multiplicativity. **T** Groupoid representations differentiate to algebroid representations. **Cn** Convolution requires a measure convention. **Sch** Descent uses the nerve of composable arrows.

**Check.** On a symplectic M use arrows (x,y) from y to x with form pr₁*ω−pr₂*ω. Composing (x,y) with (y,z) cancels the two middle terms.

## N21

**coadjoint orbits** · O08-021 · MSC2020 17B08 53D20 53D05

Coadjoint orbits · [T18](FAMILIES_16_30.md#t18) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | For connected Lie group G take the orbit of ξ in the dual Lie algebra with its homogeneous manifold structure and Kirillov–Kostant–Souriau form |
| Symmetry | G acts transitively with stabilizer Gξ |
| Dimension | Real dimension dim G−dim Gξ is even |
| Classification | With their moment map inclusions two orbits are isomorphic only if they are the same subset. Without them an orbit and its shift by a G-fixed covector are isomorphic symplectic G-manifolds |
| Realization | With a consistent sign the form on generators X,Y evaluates to ξ([X,Y]). These orbits are leaves of the linear Poisson structure |

**G** Linear observables recover infinitesimal generators. **T** Orbit data alone do not classify all group representations. **Cn** Prequantization imposes an integral class condition. **Sch** The symplectic form defines a de Rham class.

**Check.** For SO(3) identify the dual with ℝ³ by the invariant inner product. Nonzero orbits are two-spheres and the origin is a point. The Poisson rank drops from two to zero.

## N22

**Lie algebroids** · O08-022 · MSC2020 53D17 58H05

Lie algebroids · [T20](FAMILIES_16_30.md#t20) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | A vector bundle A with a Lie bracket on sections and bracket-preserving anchor ρ to TM satisfying [a,fb]=f[a,b]+ρ(a)(f)b. Use bundle isomorphisms preserving both |
| Symmetry | Algebroid automorphisms |
| Dimension | Base dimension, bundle rank and pointwise anchor rank may differ |
| Classification | Differentiation of a Lie groupoid always gives an algebroid. The converse needs integrability conditions |
| Realization | The Chevalley–Eilenberg differential on exterior forms of A is a square-zero degree-one derivation on A[1] |

**G** Sections and functions test Leibniz. **T** Flat A-connections define representations. **Cn** A groupoid algebra requires an integration. **Sch** The differential defines a sheaf of cochain complexes.

**Check.** Over a point the anchor vanishes and only a Lie algebra remains. For A=TM with identity anchor the differential is de Rham, as in [L12](OBJECTS_04_SMOOTH.md#l12).

**Evidence.** See Courant, *Dirac manifolds*, Lichnerowicz, *Les variétés de Jacobi et leurs algèbres de Lie associées*, and Crainic–Fernandes, [Integrability of Lie brackets](https://arxiv.org/abs/math/0105033) and [Integrability of Poisson brackets](https://arxiv.org/abs/math/0210152). For the twist by a closed three-form see Ševera–Weinstein, [Poisson geometry with a 3-form background](https://arxiv.org/abs/math/0107133). For the symplectic form on coadjoint orbits, their place as symplectic leaves and the integrality condition see Kirillov, *Lectures on the Orbit Method*, chapter 1. Courant uses the skew-symmetric bracket. [N23](OBJECTS_08_GENERALIZED.md#n23) uses the Dorfman operation, and the two agree on sections of an isotropic subbundle.
