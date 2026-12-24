# O21 · Solenoids, symbolic dynamics and ergodicity

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DY-IDs distinguish models of O21 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## DY04

**solenoids** · O21-004 · MSC2020 22C05 22D35 54F15

p-adic solenoid for a prime p · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Take the inverse limit of circles under z ↦ zᵖ. Write coordinates x₀,x₁,… with xⱼ=xⱼ₊₁ᵖ |
| Symmetry | Coordinatewise multiplication gives a compact abelian group. Translate by the one-parameter subgroup with coordinates exp(2πit/pʲ) |
| Dimension | Covering dimension one. Projection to the first circle has zero-dimensional fiber ℤₚ |
| Classification | The compact connected group is classified by its discrete Pontryagin dual ℤ[1/p] |
| Realization | The dense real orbit through the identity meets the fiber at integer times, with first return adding one in ℤₚ |

**G** A map into the limit is a compatible sequence of circle maps. **T** Characters of the stages form the direct system of integers under multiplication by p. **Cn** Translation acts unitarily on Haar L² with the characters as eigenvectors. **Sch** The inverse diagram retains every root choice.

**Check.** Returning to the identity requires t divisible by pʲ for all j, hence t=0. Every finite projected orbit is periodic. The full orbit has no positive period.

## DY05

**symbolic dynamical systems** · O21-005 · MSC2020 37B10 37B40

Full two-sided shift on q symbols, q ≥ 2 · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Use the product topology on bi-infinite words and the shift sending x to the word with nth entry xₙ₊₁ |
| Symmetry | Translations of the index give a ℤ-action |
| Dimension | The phase space has covering dimension zero. Entropy log q is measured per iterate using natural logs |
| Classification | Use topological conjugacy. Entropy is an invariant and need not classify general subshifts |
| Realization | The itinerary relative to the coordinate-zero partition recovers the word |

**G** Finite-coordinate cylinders test continuous observations. **T** Independent copies of one single-site law give a shift-invariant Bernoulli measure. **Cn** The pullback acts on continuous functions. A Koopman Hilbert representation requires a measure. **Sch** Compatible finite windows determine a point by inverse limit.

**Check.** There are qⁿ words of length n and qⁿ points fixed by the nth iterate, including shorter periods. For q=2 the second iterate fixes four words, only two of least period two.

## DY06

**ergodic systems** · O21-006 · MSC2020 37A25 37A05 37A30 37A46

Irrational circle rotation with Lebesgue probability · [T41](FAMILIES_31_45.md#t41) · [T11](FAMILIES_01_15.md#t11)

| Principle | Model under review |
|---|---|
| Structure | Rotate ℝ/ℤ by irrational α and retain normalized Lebesgue measure |
| Symmetry | The generated ℤ-action preserves this probability |
| Dimension | The circle has topological dimension one. The invariant part of complex L² has Hilbert dimension one |
| Classification | Ergodicity means invariant measurable sets have measure zero or one modulo null sets. Compare by measure-preserving conjugacy modulo null sets |
| Realization | The first return of [DY01](OBJECTS_21_FLOWS.md#dy01) on the vertical circle realizes this map |

**G** Invariant indicators test ergodicity. **T** Fourier characters multiply by adding frequencies. **Cn** The Koopman operator f ↦ f ∘ R has eigenvalues exp(2πikα) in the Fourier basis. **Sch** [OS09](OBJECTS_20_FACTORS.md#os09) passes to the measured action groupoid and its von Neumann algebra.

**Check.** Only k=0 has eigenvalue one. The first nonconstant character has zero mean but its autocorrelation has modulus one for every iterate, so the system is ergodic without being mixing.

**Comparison.** The return map of DY04 on ℤₚ is an odometer. In DY05 finite windows describe points but truncating a window does not give an autonomous shift on that window. Record whether transition maps respect the dynamics before taking a limit of systems.

**Sources.** Hewitt and Ross, *Abstract Harmonic Analysis* I, Walters, *An Introduction to Ergodic Theory*, and Lind and Marcus, *An Introduction to Symbolic Dynamics and Coding*. For the distinct all-primes solenoid see [Adelic solenoid I](https://arxiv.org/abs/1603.05676).
