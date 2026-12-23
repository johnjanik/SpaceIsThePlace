# N23–N25 and N28 · Courant, generalized and exceptional geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

N-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## N23

**Courant algebroids** · O08-023 · MSC2020 53D18 53D17

Standard exact Courant algebroid · [T21](FAMILIES_16_30.md#t21) · [T20](FAMILIES_16_30.md#t20)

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

| Principle | Model under review |
|---|---|
| Structure | Two commuting integrable generalized complex structures on the same Courant bundle with −𝒥₁𝒥₂ positive in the sense that pairing a nonzero e with its image is positive |
| Symmetry | Common stabilizer of the ordered pair |
| Dimension | Base real 2m, positive and negative subbundles each rank 2m |
| Classification | Compare ordered pairs up to common Courant isomorphism. The induced generalized metric alone forgets the pair |
| Realization | An ordinary Kähler structure gives such a pair with compatible signs |

**G** Evaluate the product pairing on vectors and covectors. **T** A generalized metric reduces the split orthogonal group. **Cn** No canonical operator realization selected. **Sch** Both eigenbundles must satisfy involutivity.

**Check.** With ω(X,Y)=g(JX,Y), take 𝒥₁=(J,−J*) diagonally and 𝒥₂(X,α)=(−ω⁻¹α,ωX) using contraction. Then −𝒥₁𝒥₂(X,α)=(g⁻¹α,gX). Pairing with (X,α) gives half the sum of the squared norms, strictly positive away from zero.

## N25

**exceptional generalized geometry** · O08-025 · MSC2020 53D18 83E50

Exceptional generalized tangent model in seven dimensions · [T21](FAMILIES_16_30.md#t21)

| Principle | Model under review |
|---|---|
| Structure | Use the split local E₇₍₇₎ × ℝ⁺ model in the M-theory description on an oriented seven-manifold. Preserve the exceptional structure and anchor. Twisted patching and equations of motion are outside this model |
| Symmetry | Exceptional frame group E₇₍₇₎ × ℝ⁺, distinct from global symmetries |
| Dimension | Base 7 and generalized fiber 56 |
| Classification | Fix the exceptional model and splitting convention. Equal bundle rank does not specify its structure |
| Realization | In a splitting the summands are TM, Λ²T*M, Λ⁵T*M and T*M ⊗ Λ⁷T*M |

**G** Local sections probe the four components. **T** The fundamental 56 carries exceptional representation data. **Cn** No operator reconstruction claimed. **Sch** Gauge shifts can change splittings on overlaps.

**Check.** Ranks add as 7+21+21+7=56. On this same base N23 has rank 14. Neither number changes the seven-dimensional base or determines a spacetime dimension.

**Evidence.** See Gualtieri, [Generalized complex geometry](https://arxiv.org/abs/math/0401221), and Coimbra–Strickland-Constable–Waldram, [E_{d(d)} × ℝ⁺ Generalised Geometry, Connections and M theory](https://arxiv.org/abs/1112.3989). In N28 the sign of the first structure is reversed relative to the complex example in N24 to match the chosen fundamental-form convention.
