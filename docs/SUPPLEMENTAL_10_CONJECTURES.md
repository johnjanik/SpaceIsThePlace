# X10 · Arithmetic claims and evidence boundaries

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Codex, 2026-12-20. Human review pending. Lean unassessed.

The manuscript and the note *Shtukas over Spec Z: Definition, Calculus and Use* by Ulam.ai (15 December 2026) distinguish statements reported from a formal source from results proved in the exposition. These entries register the target statements and illustrative cases. None of the three statements is marked verified by this project. The labels describe the evidence reviewed here, without adjudicating external proof claims.

The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## SX20

**Artin holomorphy** · X10-046 · MSC2020 11R42 11R39 11R32

Artin holomorphy for nontrivial irreducible complex representations · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44)

| Principle | Supplemental review |
|---|---|
| Structure | Fix a finite Galois extension L/K of number fields and a nontrivial irreducible complex representation ρ of its Galois group |
| Symmetry | Isomorphic representations give the same local polynomials |
| Dimension | The local degree is the dimension of inertia invariants |
| Classification | The target is entire continuation of the finite Artin L-function L(s,ρ) |
| Realization | Use inverse determinants of arithmetic Frobenius on inertia invariants, as in [DY16](OBJECTS_21_FLOWS.md#dy16), for the Euler product in Re s > 1. Geometric Frobenius, as in the Bridge of [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02), gives the L-function of the dual of ρ |

**G** Vary the finite extension and representation. **T** Direct sums multiply L-functions. **Cn** Local unitary matrices alone imply no global pole cancellation. **Sch** Keep the representation with its inertia action.

**Evidence.** Unverified target. The one-dimensional nontrivial case follows from abelian class field theory and Hecke L-functions. For two-dimensional ρ the target is proved when the image is solvable (Langlands, Tunnell) and, for totally real K, when every complex conjugation has determinant −1 (Khare and Wintenberger for K = ℚ, Pilloni and Stroh in general). General meromorphic continuation does not by itself establish holomorphy. Proofs for every nontrivial irreducible ρ were announced in December 2026, in the proof assistant Lean by Alpöge with an anonymous collaborator and Claude, and in preprints, among them one by Liu and one by OpenAI. None of them is refereed as of December 2026.

**Loss.** The trivial representation gives the Dedekind zeta function of K, with a pole at 1. Omitting the nontriviality hypothesis changes the claim.

**Check.** The sign line of ℚ(i)/ℚ gives L(s,χ₋₄), the Dirichlet beta function. Its factor at 2 is 1 as in [AC07](CLASSIFIERS_11_COEFFICIENTS.md#ac07).

## SX21

**abc** · X10-047 · MSC2020 11J25 11D75 14G40

abc over the rational integers · [T27](FAMILIES_16_30.md#t27)

| Principle | Supplemental review |
|---|---|
| Structure | Take coprime positive integers a,b with c = a+b and let rad(abc) be the product of the distinct prime divisors |
| Symmetry | Interchanging a and b preserves the data |
| Dimension | The relevant measurements are logarithmic height and prime support |
| Classification | For every ε > 0 seek a constant Cε such that c ≤ Cε rad(abc)^(1+ε) for every such triple |
| Realization | Compare log c with the sum of log p over primes dividing abc |

**G** Vary the triple while holding ε fixed. **T** Tensor estimates need a separate uniformity argument. **Cn** No trace formula is assumed. **Sch** Keep the dependence of constants explicit.

**Evidence.** Unverified target. A proof by the proposed numerical route would have to establish uniform estimates over triples and justify every limiting step. The restricted split inequality in [MA23](OBJECTS_22_GAUSSIAN.md#ma23) has different hypotheses. A proof claimed by Mochizuki was published in 2021. Scholze and Stix reported a gap in it in 2018, and Mochizuki rejects their reading. Two proofs of the target in the proof assistant Lean were announced in December 2026, one by Alpöge with an anonymous collaborator and Claude, and one by OpenAI. Neither of these two is refereed as of December 2026.

**Loss.** The radical discards valuation multiplicities. A bound with a separate constant for each triple is vacuous.

**Check.** For 1+8=9 the product is 72 and the radical is 6. This refutes c ≤ rad(abc) with constant one and exponent one, without refuting the stated estimate.

## SX22

**Dedekind zeta RH** · X10-048 · MSC2020 11R42 11M26

Riemann hypothesis for Dedekind zeta functions · [T27](FAMILIES_16_30.md#t27) · [T38](FAMILIES_31_45.md#t38)

| Principle | Supplemental review |
|---|---|
| Structure | For each number field K form ζ_K by summing inverse powers of nonzero integral ideal norms in Re s > 1 |
| Symmetry | The completed functional equation pairs s and 1−s |
| Dimension | Field degree and the real part of a zero measure different things |
| Classification | The target puts every zero in 0 < Re s < 1 on Re s = 1/2 |
| Realization | Use meromorphic continuation and keep the pole at 1 separate |

**G** Specialize first to ℚ and quadratic fields. **T** The regular representation explains the quadratic factorization. **Cn** A spectral realization of critical zeros alone cannot exclude other zeros. **Sch** Retain the field and completion convention.

**Evidence.** Unverified target. Any deduction from prime-counting estimates requires the precise error bounds and analytic implication. [SC03–SC05](CLASSIFIERS_10_SCALING.md#sc03) separate the weighted spectral quotient from such a deduction. Proofs for all number fields were announced in December 2026, in the proof assistant Lean by Alpöge with an anonymous collaborator and Claude and by OpenAI, and in a preprint by Liu. For K abelian over ℚ, where ζ_K is a product of Dirichlet L-functions, the target also follows from the Riemann hypothesis for these functions, for which Alpöge with Claude released a Lean proof on 20 November 2026. None of these proofs is refereed as of December 2026.

**Loss.** Functional-equation symmetry allows a reflected pair off the line. Pole removal alone cannot locate zeros.

**Check.** For K = ℚ(i), ζ_K(s) = ζ(s)L(s,χ₋₄). At an inert p the product of the two local factors is 1/(1−p^(−2s)), agreeing with one prime of norm p².

### Sources and related records

Ulam.ai, [Shtukas over Spec Z: Definition, Calculus and Use](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf) (15 December 2026), introduction, §§11–13 and Appendix D · [Manuscript](SpaceIsThePlace.tex), discussion of the arithmetic Gaussian reconstruction · [AC12 and research criteria](CLASSIFIERS_11_DIFFERENTIAL.md#ac12) · Neukirch, *Algebraic Number Theory*, chapter VII · Tate, *Number theoretic background*, Corvallis proceedings · Langlands, *Base Change for GL(2)* (1980) · Tunnell, *Artin’s conjecture for representations of octahedral type* (1981) · Khare and Wintenberger, *Serre’s modularity conjecture* (2009) · Pilloni and Stroh, [Surconvergence, ramification et modularité](https://smf.emath.fr/publications/surconvergence-ramification-et-modularite) (2016), Théorème 0.3 · Sasaki, [Integral models of Hilbert modular varieties in the ramified case, deformations of modular Galois representations, and weight one forms](https://link.springer.com/article/10.1007/s00222-018-0825-x) (2019) · Calegari, [Reciprocity in the Langlands program since Fermat’s Last Theorem](https://arxiv.org/abs/2109.14145) (2021), section 4 · Sutherland, [Verification files for Lean proofs of the Alpöge–Anonymous–Claude results](https://math.mit.edu/~drew/alpoge-anon-claude/index.html) (2026) · Liu, [Two alternative proofs of Artin holomorphy and the extended Riemann hypothesis, with applications](https://arxiv.org/abs/2612.28560) (2026) · OpenAI, *Artin holomorphy and positive interpolation* (2026) · Granville and Tucker, *It’s as easy as abc* (2002) · Mochizuki, *Inter-universal Teichmüller theory* I to IV (2021) · Scholze and Stix, [Why abc is still a conjecture](https://www.math.uni-bonn.de/people/scholze/WhyABCisStillaConjecture.pdf) (2018) · Sutherland, [Verification files for a Lean proof of the ABC conjecture](https://math.mit.edu/~drew/abc/) (2026) · Bombieri and Gubler, *Heights in Diophantine Geometry*, chapter 12 · Sutherland, [Verification files for a Lean proof of the Riemann Hypothesis for Dedekind zeta functions](https://math.mit.edu/~drew/erh/) and [Bridges to Formal Conjectures statements](https://math.mit.edu/~drew/bridges/index.html) (2026) · Banks, [The Alpöge–Claude proof of the Riemann hypothesis](https://arxiv.org/abs/2612.09198) (2026), section 10.
