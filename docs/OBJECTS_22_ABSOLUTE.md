# O22 · The proposed absolute base and its tests

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MA-IDs distinguish models of O22 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

**Reading rule.** MA10 and MA25 record research requirements. MA24 is a finite comparison in known categories. The records distinguish the proposed base, the coefficients expected to live over it and the invariants computed from them.

## MA10

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 14A23 14C15 18M25

Conjectural motivic dynamical Gestalt · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45)

**Scope, 1 January 2027.** [R16](review/charts/r-16.md#ma10) separates this proposed common theory from Scholze’s language of Gestalten, the proposed Weil object and the coefficient E_M. Compare the three tests on the unit and sign lines before inferring any identification.

| Principle | Model under review |
|---|---|
| Structure | Seek a base X, integral and period structure sheaves, rescaling Θ, a motivic coefficient category, lattice and norm data, and a cotangent theory |
| Symmetry | Require coherent compatibility of localization, rescaling and transport |
| Dimension | The proposed base has no assigned dimension. Period, weight, rank and normalized rank belong to different constructions |
| Classification | Existence and uniqueness are unresolved here. A tuple of requirements supplies neither descent nor a universal property |
| Realization | Compare dynamical [MA16](OBJECTS_22_SITES.md#ma16), local [MA17](OBJECTS_22_SHTUKAS.md#ma17) and numerical [MA19](OBJECTS_22_GAUSSIAN.md#ma19) through specified functors |

**G** Choose a test category and covers. Show families glue before naming a moduli stack. **T** Require a compatible tensor theory including maps between fibers and a duality convention. **Cn** Ask which action on which observable algebra implements rescaling. **Sch** Give coefficient operations and base change with their hypotheses. See [DC11](OBJECTS_16_OPERATIONS.md#dc11) for the separate categorical framework.

**Check.** A numerical functor retaining only normalized weight laws identifies the unit and the sign line. Any reconstruction claiming to distinguish them from these laws alone fails MA24.

**Six components under review**

| Matrix | Proposed component | Evidence required before promotion |
|---|---|---|
| Q11-001 | Absolute base | Define test objects, coverings and comparison with Spec ℤ. |
| Q11-002 | Integral, analytic and period structures | Give local rings or categorical replacements and comparison maps after changing coefficients. |
| Q11-003 | Arithmetic rescaling | Specify the action and how it lifts to coefficients. Record the sign of the logarithmic parameter. |
| Q11-004 | Motivic coefficients | Give tensor, duality, descent and realization functors. Test the unit and sign line. |
| Q11-005 | Lattices and norms | Check preservation of lattices, defects of reduction and positivity hypotheses. |
| Q11-006 | Cotangent theory | Specify square-zero extensions and a representing object as in MA25. |

## MA24

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 14C15 11R37 11S40

Finite Artin comparison with a ramification test · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Take rational representations of Gal(ℚ(i)/ℚ)=C₂. At odd p restrict to the cyclic return group ℤ via 1 ↦ arithmetic Frobenius at p |
| Symmetry | Equivariant maps intertwine each return. A basis change conjugates its matrix |
| Dimension | Both simple lines have rank one and pure Hodge type (0,0) |
| Classification | The direct sum of the trivial and sign lines is the permutation object. At 3 its return matrix swaps the two embeddings |
| Realization | For a representation ρ glue by ρ(Frobₚ) over the circle of length log p as in [DY16](OBJECTS_21_FLOWS.md#dy16) |

**G** Maps of representations give maps of flat bundles by acting in each fiber. **T** At odd primes restriction preserves tensor products. Taking inertia invariants at 2 does not. **Cn** Finite order transport is unitary after averaging a positive inner product. **Sch** At a ramified prime retain the inertia action before computing the local factor.

**Check.** At 2 the sign representation has zero invariants, but its tensor square is the unit with one-dimensional invariants. Thus taking invariants first would give the wrong tensor product.

**Local audit.** Use T=p^(−s) and the inverse determinant on inertia invariants for the quadratic sign line. The raw Hodge weight distribution of both lines is a point mass at zero. No nondegenerate Gaussian arises by centering these tensor powers.

| p | Arithmetic data | Sign factor | Unit factor |
|---|---|---|---|
| 2 | Ramified, no sign invariants | 1 | 1/(1−T) |
| 3 | Inert, sign −1 | 1/(1+T) | 1/(1−T) |
| 5 | Split, sign +1 | 1/(1−T) | 1/(1−T) |

**Orientation check.** Extend the test to complex coefficients and the cyclotomic field ℚ(ζ₅). Use the order-four character χ of (ℤ/5)× determined by χ(2)=i. At p=2 arithmetic Frobenius raises ζ₅ to its second power. The inverse raises it to its third power since 2·3 ≡ 1 modulo 5. Their character values are i and −i, respectively. For the positive-time lift of MA16 the raw unit 1/2 is 3 modulo 5. To use arithmetic transport with this choice of coordinates, evaluate χ on the inverse unit. Reversing both travel and character would hide a second sign change.

**Scope.** The finite construction uses an already known representation and the abelian orbit comparison. It does not solve Problem 7.2 of the project note for all abelian Artin motives inside a new absolute geometry.

## MA25

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 14B10 13D03 14F10

Cotangent and deformation test for a proposed absolute base · [T34](FAMILIES_31_45.md#t34) · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Require a notion of module M over a proposed local model A relative to R and a split extension A ⊕ M with square-zero ideal M, as defined in general in [AC10](CLASSIFIERS_11_DIFFERENTIAL.md#ac10) |
| Symmetry | Coordinate changes must transport derivations naturally |
| Dimension | A homological degree is distinct from tangent dimension and the size of an automorphism group |
| Classification | Ask for a relative cotangent complex representing derived derivations as maps from L over A relative to R into M |
| Realization | In ordinary commutative algebra degree zero gives Kähler differentials |

**G** Sections of A ⊕ M → A over R have form a ↦ (a,d(a)) for an R-derivation d. **T** A derivative of tensor coefficients requires compatibility with products. **Cn** A generator of a real scaling flow alone does not represent all derivations. **Sch** Require transitivity along changes of base and specify how to compare with local period data.

**Check.** For A=R[t], choosing d(t) arbitrarily in M determines the section, so the cotangent module is free on dt. No such representing object on the proposed absolute base has been constructed here.

**Sources.** *Three Shadows of Absolute Arithmetic Geometry: Towards a Motivic Dynamical Gestalt*, §§3, 7–8, including Problem 7.2 and Conjecture 8.1. Compare Connes and Consani, [Knots, Primes and the adèle class space](https://arxiv.org/abs/2401.08401), Theorem 1.1, the [arithmetic register](ARITHMETIC.md) and Illusie, *Complexe cotangent et déformations* I. No implication for Artin holomorphy, abc or zeros of Dedekind zeta functions is established by these checks.
