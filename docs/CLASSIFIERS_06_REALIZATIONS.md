# Q06 · Interpolation, realizations and the absolute proposal

[Coverage](COVERAGE_MATRIX.md#langlands-components) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

LC18 interpolates numbers. LC19 compares cohomology theories. LC20 sends a class to a regulator value. LC21 provides integral cohomological data. LC22 asks for a compatible global construction. These operations have different domains even when they concern the same motive.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LC18

**$p$-adic $L$-functions — Arithmetic interpolation** · Q06-018 · MSC2020 11R42 11R23

Kubota–Leopoldt p-adic zeta function on the trivial branch for odd p · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Langlands component |
|---|---|
| Structure | Use the meromorphic function of s in ℤₚ with the pole at 1 |
| Symmetry | The branch fixes the finite character of the unit group |
| Dimension | The analytic variable is one-dimensional |
| Classification | Specify the interpolation set and omitted Euler factor |
| Realization | At s = 1−n for positive multiples n of p−1 interpolate (1−pⁿ⁻¹)ζ(1−n) |

**G** Vary the weight. **T** Twists change interpolation factors. **Cn** A measure description requires normalization and treatment of the pole. **Sch** Cohomological constructions require additional data.

**Comparison.** Theorem. Rational special values supply the stated interpolation in ℚₚ. This uses no map taking arbitrary complex values into ℚₚ. In general a p-adic L-function is a p-adic measure, or a p-adic meromorphic function on a space of p-adic characters, whose values at the locally algebraic characters in its range of interpolation are critical values of a complex L-function, divided by a period and multiplied by a modified Euler factor at p.

**Loss.** An isolated value cannot recover the analytic family.

**Check.** For p = 3 and n = 2 the factor is −2 and ζ(−1) = −1/12, giving 1/6 in ℚ₃.

## LC19

**Periods and regulators — Motivic realizations and special values** · Q06-019 · MSC2020 14F40 14C15

Betti–de Rham comparison for a smooth variety over ℚ · [T44](FAMILIES_31_45.md#t44) · [T27](FAMILIES_16_30.md#t27)

| Principle | Langlands component |
|---|---|
| Structure | Extend both rational cohomologies to ℂ using the complex realization |
| Symmetry | Basis changes transform the period matrix |
| Dimension | Equal ranks after comparison do not fix the matrix |
| Classification | Pair de Rham classes with Betti cycles by integration |
| Realization | Record bases, degree and orientation |

**G** Pull back forms and push forward cycles. **T** Tensor compatibility constrains periods. **Cn** A cycle integral alone specifies no spectral triple. **Sch** The comparison uses extension of scalars.

**Comparison.** Theorem. Algebraic de Rham comparison identifies the complexified cohomologies. A period is an entry in chosen coordinates. The ℓ-adic étale cohomology of a variety over ℚ is the limit over n of the cohomology of the sheaves ℤ/ℓⁿ on the étale site of its base change to ℚ̄, tensored with ℚ. The coverings of this site are the jointly surjective families of étale maps. The cohomology carries a continuous Galois action, and an embedding of ℚ̄ in ℂ identifies it with Betti cohomology tensored with ℚ_ℓ. For a smooth proper variety over ℚₚ and ℓ = p it becomes isomorphic to de Rham cohomology over Fontaine’s field B_dR. Deligne’s periods c⁺ and c⁻ are determinants, in rational bases, of the comparison between an eigenspace of complex conjugation on Betti cohomology and a quotient of de Rham cohomology by a step of the Hodge filtration.

**Loss.** A single entry omits the rest of the comparison and its rational structures.

**Check.** On Gₘ integrate dz/z over the positively oriented unit circle. The period is 2πi and orientation reversal changes its sign.

## LC20

**Periods and regulators — Motivic realizations and special values** · Q06-019 · MSC2020 11R27 11R42 19F27

Dirichlet regulator of a number field F · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44)

| Principle | Langlands component |
|---|---|
| Structure | Use units modulo torsion and one coordinate per Archimedean place |
| Symmetry | Automorphisms of F permute coordinates, indexed by embeddings with conjugate pairs counted once |
| Dimension | The logarithmic hyperplane has real dimension r₁+r₂−1 |
| Classification | Use log absolute value at real places and twice log modulus at complex places |
| Realization | Take absolute determinant after deleting one coordinate from a fundamental unit log matrix |

**G** Norms explain the sum-zero constraint. **T** Multiplication becomes addition. **Cn** No operator determinant is assumed. **Sch** Beilinson’s regulators map motivic cohomology to Deligne cohomology. For the units, motivic cohomology of degree and weight one, they give these logarithms. For the higher odd K-groups of 𝒪_F Borel proves the analog of the unit theorem.

**Comparison.** Theorem. The unit theorem gives a full lattice in the hyperplane. The analytic class number formula relates its regulator to the zeta residue with additional factors.

**Loss.** Roots of unity disappear under the logarithm.

**Check.** In ℚ(√2) the unit 1+√2 has norm −1. Its real log coordinates are opposite. Squaring doubles them, so the choice of a full unit basis matters.

## LC21

**Prismatic cohomology — Integral $p$-adic realizations and Frobenius** · Q06-020 · MSC2020 14F30 14G45

Relative prismatic cohomology for a smooth p-adic formal scheme over A/I of a bounded prism (A,I) · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29) · [T34](FAMILIES_31_45.md#t34)

| Principle | Langlands component |
|---|---|
| Structure | Retain the derived complete A-complex with semilinear Frobenius |
| Symmetry | Morphisms of prisms induce base changes |
| Dimension | Cohomological degree and module rank are separate |
| Classification | Specify the prism and comparison map before taking a fiber |
| Realization | For a crystalline prism (W(k),(p)) with k perfect of characteristic p use crystalline comparison |

**G** Vary the prism with the formal scheme. **T** Products constrain comparisons. **Cn** No Archimedean dynamics follows. **Sch** Derived base change retains torsion information.

**Comparison.** Theorem. In the crystalline case compare with crystalline cohomology using the Frobenius base change of Bhatt–Scholze. Frobenius on W(k) is an automorphism here. Without a base prism use the absolute prismatic site of a p-adic formal scheme X, which is glued from the formal spectra Spf R of p-adically complete rings R as in [Y13](OBJECTS_10_LIMITS.md#y13). Its objects are the bounded prisms (B,J) with a map from Spf(B/J) to X. For singular X take the derived functor of the smooth case.

**Loss.** Inverting p can kill torsion and loses the choice of integral lattice.

**Check.** For the base point over 𝔽ₚ the complex is ℤₚ in degree zero. Its rationalization is ℚₚ, in which both ℤₚ and pℤₚ span the same line.

## LC22

**Absolute shtukas — Conjectural synthesis** · Q06-021 · MSC2020 14G25 14C15 14F30

Proposed absolute shtuka over Spec ℤ · [T27](FAMILIES_16_30.md#t27) · [T36](FAMILIES_31_45.md#t36) · [T44](FAMILIES_31_45.md#t44) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands component |
|---|---|
| Structure | Seek an assignment from motives to global coefficients with local modification data |
| Symmetry | Require tensor-compatible specialization preserving the unit and duals |
| Dimension | Leave base and classifier dimensions open |
| Classification | Specify tests, descent, morphisms, legs and bounds before asserting a moduli stack |
| Realization | Compare local shtukas where available with integral realizations and the proposed adèle class dynamics |

**G** A global family functor remains to be defined. **T** Require tensor-compatible Frobenius transport. **Cn** The scaling flow supplies a candidate orbit model. **Sch** A common coefficient category and localization maps remain open.

**Comparison.** Proposal. A prime orbit with period log p needs coefficient transport and a comparison with the chosen Frobenius convention. No construction here derives LC02 from the flow or identifies the adèle class space with the required classifier.

**Loss.** Length alone loses the return map. Rank and weight alone cannot distinguish even the two Artin lines below.

**Check.** Use arithmetic Frobenius on the unit and the sign summand of h⁰(Spec ℚ(i)). At 3 the two return scalars must be +1 and −1, with local factors 1/(1−T) and 1/(1+T). At 5 both scalars are +1. At 2 the sign line has zero inertia invariants, so its invariant factor is 1. These are necessary tests only.

### Sources and related records

Kubota–Leopoldt, *Eine p-adische Theorie der Zetawerte* (1964) · Grothendieck, *On the de Rham cohomology of algebraic varieties* (1966) · Neukirch, *Algebraic Number Theory*, Chapters I and VII · Coates and Perrin-Riou, *On p-adic L-functions attached to motives over ℚ* (1989) · Deligne, *Valeurs de fonctions L et périodes d’intégrales* (1979) · Faltings, *Crystalline cohomology and p-adic Galois-representations* (1989) · Beilinson, *Higher regulators and values of L-functions* (1985) · Borel, *Cohomologie de SLₙ et valeurs de fonctions zêta aux points entiers* (1977) · [Bhatt–Scholze, Theorem 1.8](https://arxiv.org/abs/1905.08229) · [Arithmetic pilot M01–M06](ARITHMETIC.md) · [Absolute proposal MA07](OBJECTS_22_SHTUKAS.md#ma07).
