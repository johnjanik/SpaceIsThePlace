# Q11 · Cotangent theory and compatibility tests

[Coverage](COVERAGE_MATRIX.md#absolute-candidate-components) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Use cohomological degrees −1 and 0 for a hypersurface cotangent complex. In AC11 the ring is ℤ[i], whereas AC08 uses the integral permutation lattice of the embeddings. They detect different phenomena at the same prime.

| Test at 2 in the quadratic example | Observable | Result |
|---|---|---|
| Inertia on the rational sign line | Invariant dimension | 0 |
| Integral decomposition of the permutation representation | Index of the sum of the eigensublattices | 2 |
| Relative differentials of ℤ[i] over ℤ | Cardinality of the torsion module | 4 |
| Reduction of the defining polynomial | Fiber over 𝔽₂ | One doubled root |

A single ramification flag would lose all four distinctions. The [finite checks](../scripts/check_absolute_candidate.py) use ordinary integer arithmetic. They check examples, leaving the proposed global comparisons open.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## AC10

**$L_{\mathcal X}$ — Cotangent and differential theory** · Q11-006 · MSC2020 14B10 13D03 14F10

Relative derivations and obstruction theory · [T34](FAMILIES_31_45.md#t34) · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general a cotangent theory on a category C of local models needs for A in C modules M with split square-zero extensions A ⊕ M → A. For commutative rings these are the A-modules, which are the abelian group objects over A, and one passes to simplicial objects. For a presentable ∞-category C Lurie takes spectrum objects over A, for E∞-rings the A-module spectra. An R-derivation of A into M is a section of A ⊕ M → A under R, and the cotangent complex L_{A/R} is the module with Map(L_{A/R},M) ≃ Der_R(A,M) for all M, unique and natural in R → A. The first choice gives Illusie’s complex, where H₀ is Ω_{A/R} and maps L_{A/R} → M[1] classify square-zero extensions of A by M over R. The second agrees with it if ℚ ⊂ A and differs for ℤ → ℤ[x]. A functor 𝒳 on C has a cotangent complex L_𝒳 if a module on 𝒳 corepresents, at each point of 𝒳 in A, its lifts to A ⊕ M. It depends on C: L_ℤ = 0 in commutative rings, and L_{ℤ/𝕊} ≠ 0 over the sphere spectrum 𝕊. So C, its modules and 𝒳 determine L_𝒳, whose existence is open with the base. The table states requirements. Its Check uses the first choice.

| Principle | Absolute candidate review |
|---|---|
| Structure | Specify a base R, an algebra object A, its module category and square-zero extensions |
| Symmetry | Coordinate changes must preserve the representing property |
| Dimension | Cohomological amplitude is separate from geometric dimension |
| Classification | Require the space of derived R-derivations into M to be represented by maps from L_{A/R} to M |
| Realization | Use the transitivity triangle for R → A → B |

**G** Test lifts through square-zero extensions. **T** Ask that differentiation of coefficients satisfy a Leibniz rule. **Cn** An infinitesimal flow gives at most a selected derivation. **Sch** Demand derived base change in the specified category.

**Evidence.** Open requirement. Choose the meaning of the base in the proposed absolute theory. Construct the transitivity map from B ⊗ᴸ_A L_{A/R} to L_{B/R} with cofiber L_{B/A}, and identify the intended Kodaira–Spencer and obstruction classes.

**Loss.** Setting R = A = ℤ gives zero relative cotangent complex. This alone cannot model a derivative of ℤ over a conjectural deeper base.

**Check.** For ℤ → 𝔽ₚ the relative cotangent complex is 𝔽ₚ[1] from the regular relation p. Ordinary differentials vanish even though the relation survives in degree −1.

## AC11

**$L_{\mathcal X}$ — Cotangent and differential theory** · Q11-006 · MSC2020 13N05 13D03 11S15

An ordinary integral benchmark for the proposed differential comparison · [T27](FAMILIES_16_30.md#t27) · [T34](FAMILIES_31_45.md#t34)

| Principle | Absolute candidate review |
|---|---|
| Structure | Present B = ℤ[t]/(t²+1) with t mapping to i |
| Symmetry | Complex conjugation carries t to −t |
| Dimension | Use a two-term complex of free rank-one B-modules |
| Classification | The relation maps to 2i dt by differentiation |
| Realization | The resulting relative differential module is B/(2i) times dt |

**G** Test the singular fiber using the residue map t ↦ 1 in 𝔽₂. **T** Base change the entire complex. **Cn** No spectral generator is used. **Sch** Compute derived tensor using the free presentation.

**Evidence.** Finite calculation. Since 2i is injective on B, H⁻¹ vanishes before base change and H⁰ has cardinality four. After derived pullback to the residue field at 2 the differential vanishes, leaving one dimension in each degree.

**Loss.** Rationalization erases all the torsion. A naive tensor of H⁰ alone misses the new degree −1 class.

**Check.** At every odd prime 2i is invertible locally. At 2 the relation becomes (t+1)². Sending t to 1+aε in 𝔽₂[ε]/(ε²) solves the relation for both a = 0 and a = 1.

## AC12

**$\mathcal X$ — Absolute arithmetic base** · Q11-001 · MSC2020 14A23 14C15 18M25

Common refinement and the four project criteria · [T44](FAMILIES_31_45.md#t44) · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

| Principle | Absolute candidate review |
|---|---|
| Structure | A conjectural comparison names its two sides, the relation expected between them, its hypotheses and its evidence, and only a proof turns it into a theorem. Require a common category and explicitly typed comparison functors |
| Symmetry | The comparisons must be natural in coefficient morphisms |
| Dimension | No total dimension follows from the six components |
| Classification | Distinguish existence of a realization from conservativity or reconstruction |
| Realization | Require compatible dynamical, local motivic and asymptotic numerical outputs |

**G** Supply tests and descent for families. **T** Test the unit, duals, tensor maps and inertia. **Cn** Provide a specified trace domain before comparing spectra. **Sch** Require localization compatible with base change.

**Evidence.** Conjectural comparison. The three-shadow reconstruction is the project note’s Conjecture 8.1. A coefficient-bearing prime circle, a local shtuka and a rank limit are currently different targets.

**Loss.** Even agreement on object invariants can miss morphisms, extension classes and gluing. No implication for Artin holomorphy, abc or Dedekind zeta RH is claimed.

**Check.** Replacing the unit by the sign line preserves its pure weight law but changes the return at 3. Any reconstruction using only that numerical image fails already on these two lines.

### Sources and related records

[Stacks Project, cotangent complex of a local complete intersection](https://stacks.math.columbia.edu/tag/08SH) · [MA25](OBJECTS_22_ABSOLUTE.md#ma25) · [AC05–AC09](CLASSIFIERS_11_COEFFICIENTS.md) · *Three Shadows*, Problem 7.2 and Conjecture 8.1 · Beck, *Triples, algebras and cohomology* (1967) · Quillen, *On the (co-)homology of commutative rings* (1970) · Illusie, *Complexe cotangent et déformations* I (1971) · Schwede, *Spectra in model categories and applications to the algebraic cotangent complex* (1997) · Lurie, *Higher Algebra* (2017), sections 7.3 and 7.4.

### Review against the project criteria

| Criterion | Evidence available here | Remaining obligation |
|---|---|---|
| Localize at a prime | AC02 gives the target in a crystalline regime and AC04 fixes the abelian return convention | Construct specialization with its Frobenius modification, leg, bounds and ramified comparison |
| Include motives | AC05–AC07 treat a finite Artin category and AC03 supplies Tate and elliptic benchmarks | Define the common coefficient functor, including extensions and integral comparisons at its stated places |
| Produce checkable results | AC06 proves a finite full-faithfulness criterion and AC08 and AC11 compute independent defects | Derive these from one geometry and prove the necessary numerical compatibilities |
| Support independent use | Explicit maps and the command `python3 scripts/check_absolute_candidate.py` reproduce the finite examples | Publish a definition of families, morphisms and descent usable without choosing return data by hand |

**Numerical comparison boundary.** *Shtukas over Spec Z: Definition, Calculus and Use*, Definitions 5.2–5.3, impose local lattice axioms and equality of reduction ranks under entrywise Frobenius on test matrices. For matrices over the prime field this Frobenius fixes every entry. The condition does not specify a return operator on a characteristic-zero fiber. Compare [MA18](OBJECTS_22_SHTUKAS.md#ma18) and [MA23](OBJECTS_22_GAUSSIAN.md#ma23). The general product inequality, density, coherent reductions and intrinsic entropy coordinates are separate obligations when deriving that framework from motivic inputs.
