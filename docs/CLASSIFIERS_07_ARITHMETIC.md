# Q07 · Arithmetic reciprocity and parameters

[Coverage](COVERAGE_MATRIX.md#langlands-incarnations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

A place of a number field, a closed point of a function-field curve and a leg of a shtuka play different roles. For each comparison fix the field and reciprocity convention before comparing eigenvalues. The theorem labels apply to the examples below.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LI01

**Abelian arithmetic — Number fields — Class field theory** · Q07-001 · MSC2020 11R37 11R56

Finite-order characters over a number field F · [T27](FAMILIES_16_30.md#t27) · [T23](FAMILIES_16_30.md#t23)

| Principle | Langlands incarnation |
|---|---|
| Structure | Use the idèle class group C_F and the abelianized absolute Galois group |
| Symmetry | Reciprocity sends local units into inertia |
| Dimension | Character rank one is independent of field degree |
| Classification | Compare continuous finite-order complex characters by pullback |
| Realization | Normalize a uniformizer at an unramified place to arithmetic Frobenius |

**G** Test each finite abelian extension by its norm subgroup. **T** Character products correspond to tensor products. **Cn** Unitary characters give one-dimensional actions. **Sch** Passing to coefficients requires a choice of coefficient field.

**Bridge.** Theorem. Artin reciprocity identifies C_F modulo its identity component with the profinite abelian Galois group. Pullback gives the indicated character correspondence.

**Loss.** Abelianization forgets commutators. The idèle class group excludes the noninvertible adèles used in the proposed scaling geometry.

**Check.** For ℚ(i)/ℚ the character takes −1 at 3 and +1 at 5. The Dirichlet value 0 at 2 records ramification. It cannot be an invertible transport operator.

## LI02

**Global arithmetic — Number fields — Automorphic and Galois representations** · Q07-002 · MSC2020 11G05 11F11 11F80

Modularity of elliptic curves over ℚ · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Langlands incarnation |
|---|---|
| Structure | Fix E of conductor N and its normalized weight-two newform of level N |
| Symmetry | Hecke and Galois actions supply the local coefficients |
| Dimension | Curve dimension one, Tate module rank two and modular weight two are independent labels |
| Classification | Compare the rational isogeny class with the associated rational newform |
| Realization | Use arithmetic Frobenius on the covariant ℓ-adic Tate module at good p distinct from ℓ |

**G** Isogenies induce isomorphisms on rational Tate modules. **T** The determinant is cyclotomic. **Cn** Hecke operators yield the eigenvalues. **Sch** Cohomology conventions can dualize the representation.

**Bridge.** Theorem. Modularity identifies the good Euler polynomials 1−aₚT+pT² where aₚ = p+1−#E(𝔽ₚ) is the newform coefficient. This is a specified GL₂ instance over ℚ.

**Loss.** An isogeny class need not specify a unique elliptic curve. One good prime supplies only one local test.

**Check.** For y² = x³−x at 5 the five affine fiber counts are 1,1,2,2,1. Including infinity gives 8 points, hence a₅ = −2 and polynomial 1+2T+5T².

## LI03

**Global function-field — Curves over finite fields — Drinfeld--Lafforgue shtukas** · Q07-003 · MSC2020 11G09 11F70 11R58

Split reductive G over the function field of a smooth projective geometrically connected curve over 𝔽q · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32) · [T45](FAMILIES_31_45.md#t45)

| Principle | Langlands incarnation |
|---|---|
| Structure | Use cuspidal automorphic functions with fixed level and the central quotient in Vincent Lafforgue’s setting |
| Symmetry | Partial Frobenius and Hecke operations enter excursion operators |
| Dimension | The base curve has dimension one even with many moving legs |
| Classification | Excursion characters index summands by semisimple global parameters |
| Realization | Take ℓ-adic coefficients with ℓ invertible on the curve |

**G** Vary bounded modifications as in [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01). **T** Satake converts dual-group representations to sheaves. **Cn** Excursion operators act on the cuspidal space. **Sch** Use cohomology over the leg space.

**Bridge.** Theorem. The excursion decomposition goes from automorphic data to parameters with unramified Satake compatibility. Fix geometric Frobenius and the matching Satake normalization here.

**Loss.** This direction alone gives neither a converse for every parameter nor multiplicity one for general G.

**Check.** For Gₘ take a constant-field character sending geometric Frobenius to −1. A degree-d closed point has value (−1)ᵈ. Its degree-two value is +1 despite the nontrivial character.

## LI04

**Local arithmetic — Non-Archimedean local fields — Local Langlands correspondence** · Q07-004 · MSC2020 11S37 22E50

Classical local Langlands for GLₙ over a finite extension F of ℚₚ · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29) · [T23](FAMILIES_16_30.md#t23)

| Principle | Langlands incarnation |
|---|---|
| Structure | Use irreducible smooth complex representations and n-dimensional Frobenius-semisimple Weil–Deligne parameters |
| Symmetry | Take parameter isomorphism under simultaneous change of basis |
| Dimension | n is the dimension of the parameter representation |
| Classification | Retain the Weil action r and nilpotent N with r(w)Nr(w)⁻¹ = ‖w‖N |
| Realization | Choose uniformizer to geometric Frobenius with norm q⁻¹ for residue size q |

**G** An individual isomorphism class supplies no family. **T** GL₁ fixes reciprocity normalization. **Cn** Smooth representations need no chosen Hilbert completion. **Sch** Compare the semisimple invariant in [LC15](CLASSIFIERS_06_SPECTRAL.md#lc15).

**Bridge.** Theorem. For GLₙ the normalized correspondence is a bijection on these isomorphism classes. The formulation for general groups can require packets and enhancements.

**Loss.** Forgetting N can identify distinct parameters even if the entire Weil action agrees.

**Check.** Let inertia act trivially and geometric Frobenius act by diag(q⁻¹,1). Both N = 0 and N sending e₂ to e₁ and e₁ to zero satisfy the relation. Their kernel dimensions are two and one.

### Sources and related records

Tate, *Number theoretic background*, Corvallis proceedings (1979) · Breuil, Conrad, Diamond and Taylor, *On the modularity of elliptic curves over ℚ* (2001) · [Vincent Lafforgue](https://arxiv.org/abs/1209.5352) · Harris and Taylor, *The Geometry and Cohomology of Some Simple Shimura Varieties* (2001) · [Arithmetic pilot](ARITHMETIC.md).
