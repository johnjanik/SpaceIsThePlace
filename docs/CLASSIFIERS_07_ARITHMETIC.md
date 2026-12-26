# Q07 · Arithmetic reciprocity and parameters

[Coverage](COVERAGE_MATRIX.md#langlands-incarnations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

A place of a number field, a closed point of a function-field curve and a leg of a shtuka play different roles. For each comparison fix the field and reciprocity convention before comparing eigenvalues. The theorem labels apply to the examples below.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LI01

**Abelian arithmetic — Number fields — Class field theory** · Q07-001 · MSC2020 11R37 11R56

Finite-order characters over a number field F · [T27](FAMILIES_16_30.md#t27) · [T23](FAMILIES_16_30.md#t23)

| Principle | Langlands incarnation |
|---|---|
| Structure | A number field F is a finite extension of ℚ. Its places are the maximal ideals of its ring of integers, the real embeddings and the conjugate pairs of nonreal complex embeddings. Use the idèle class group C_F and the abelianized absolute Galois group |
| Symmetry | Reciprocity sends local units into inertia |
| Dimension | Character rank one is independent of field degree |
| Classification | Compare continuous finite-order complex characters by pullback |
| Realization | Normalize a uniformizer at an unramified place to arithmetic Frobenius. The matches for GLₙ in the Bridge of [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) and in [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) take geometric Frobenius. For n = 1 they give the inverse of the Galois character used here |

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

**Bridge.** Theorem. Modularity identifies the good Euler polynomials 1−aₚT+pT² where aₚ = p+1−#E(𝔽ₚ) is the newform coefficient. This is a specified GL₂ instance over ℚ. In general fix an isomorphism ℚ̄_ℓ ≅ ℂ. A conjecture of Langlands, Clozel, Fontaine and Mazur matches the algebraic cuspidal automorphic representations of GLₙ over a number field F ([SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09)) with the irreducible continuous n-dimensional ℓ-adic representations of its absolute Galois group that are unramified at almost all places, so that inertia acts trivially there, and de Rham above ℓ. In Clozel’s normalization the match is the bijection for which the eigenvalues of geometric Frobenius Φᵥ are the Satake parameters times qᵥ^((n−1)/2) at almost all places v. Algebraic means that at every infinite place the L-parameter of π ⊗ ‖det‖^((1−n)/2), restricted to ℂ×, is a sum of characters z^a z̄^b with integers a and b. The irreducible constituents of the cohomology Hⁱ of smooth projective varieties over F are such Galois representations, and conjecturally all of them arise in this way up to a Tate twist. The Hasse–Weil L-function of Hⁱ, or of the part cut out by a projector as in [MA03](OBJECTS_22_MOTIVES.md#ma03), is the Euler product over the finite places v of det(1 − Φᵥqᵥ^(−s))⁻¹ on the inertia invariants, with ℓ prime to v. The factors are expected not to depend on ℓ. Completed by Γ-factors the product is expected to continue meromorphically, for Hⁱ with a functional equation that relates s to i+1−s. For E take i = 1.

**Loss.** An isogeny class need not specify a unique elliptic curve. One good prime supplies only one local test.

**Check.** For y² = x³−x at 5 the five affine fiber counts are 1,1,2,2,1. Including infinity gives 8 points, hence a₅ = −2 and polynomial 1+2T+5T².

## LI03

**Global function-field — Curves over finite fields — Drinfeld--Lafforgue shtukas** · Q07-003 · MSC2020 11G09 11F70 11R58

Split reductive G over the function field of a smooth projective geometrically connected curve over 𝔽q · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general let 𝒜 be the space of cuspidal functions of the table over ℚ̄_ℓ, Ĝ the dual group and Γ the absolute Galois group of the function field. Take a finite set I, a regular function f on Ĝ^I that is invariant under left and right translation by the diagonal, and γᵢ ∈ Γ for i ∈ I. Write f(g) = ⟨ξ,gx⟩ with a representation W of Ĝ^I and vectors x in W and ξ in its dual that are fixed by the diagonal. The excursion operator of these data creates legs by x, which leads from 𝒜 to the cohomology of shtukas with legs indexed by I and bound W, lets (γᵢ) act there through partial Frobenius maps, and annihilates the legs by ξ. It depends only on I, f and (γᵢ), and all these operators commute. On a joint generalized eigenspace there is a continuous semisimple σ: Γ → Ĝ(ℚ̄_ℓ), unique up to conjugation, such that the eigenvalues are f((σ(γᵢ))ᵢ). For I = {1,2}, f(g₁,g₂) = tr_V(g₁g₂⁻¹) and (Frob_v,1) at an unramified place v this is the Hecke operator of V at v. So σ is assigned one way, from functions to parameters. The table keeps split G.

| Principle | Langlands incarnation |
|---|---|
| Structure | Use cuspidal automorphic functions with fixed level and the central quotient in Vincent Lafforgue’s setting |
| Symmetry | Partial Frobenius and Hecke operations enter excursion operators |
| Dimension | The base curve has dimension one even with many moving legs |
| Classification | Excursion characters index summands by semisimple global parameters |
| Realization | Take ℓ-adic coefficients with ℓ invertible on the curve |

**G** Vary bounded modifications as in [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01). **T** Satake converts dual-group representations to sheaves. **Cn** Excursion operators act on the cuspidal space. **Sch** Use cohomology over the leg space.

**Bridge.** Theorem. The excursion decomposition goes from automorphic data to parameters with unramified Satake compatibility. For GLₙ Drinfeld (n = 2) and Laurent Lafforgue prove a bijection with the same compatibility between cuspidal representations with central character of finite order and irreducible continuous n-dimensional ℓ-adic representations of the absolute Galois group that are unramified at almost all places and have determinant of finite order, see [C04](review/charts/chart-04.md). Fix geometric Frobenius and the matching Satake normalization here.

**Loss.** This direction alone gives neither a converse for every parameter nor multiplicity one for general G.

**Check.** For Gₘ take a constant-field character sending geometric Frobenius to −1. A degree-d closed point has value (−1)ᵈ. Its degree-two value is +1 despite the nontrivial character.

## LI04

**Local arithmetic — Non-Archimedean local fields — Local Langlands correspondence** · Q07-004 · MSC2020 11S37 22E50

Classical local Langlands for GLₙ over a non-Archimedean local field F · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29) · [T23](FAMILIES_16_30.md#t23)

| Principle | Langlands incarnation |
|---|---|
| Structure | F is complete for a discrete valuation with finite residue field, hence a finite extension of ℚₚ or a field 𝔽_q((z)). Its inertia group is the part of the absolute Galois group that acts trivially on the residue field of a separable closure, its Weil group W_F the preimage of the integral powers of Frobenius, with the topology in which inertia is open. Use irreducible smooth complex representations, in which every vector has an open stabilizer, as in (d) of [W11](OBJECTS_11_DUALITY.md#w11), and n-dimensional Frobenius-semisimple Weil–Deligne parameters |
| Symmetry | Take parameter isomorphism under simultaneous change of basis |
| Dimension | n is the dimension of the parameter representation |
| Classification | A Weil–Deligne representation is a finite-dimensional smooth representation r of W_F with a nilpotent N such that r(w)Nr(w)⁻¹ = ‖w‖N. Retain both. Frobenius-semisimple means that r is semisimple |
| Realization | Choose uniformizer to geometric Frobenius with norm q⁻¹ for residue size q |

**G** An individual isomorphism class supplies no family. **T** GL₁ fixes reciprocity normalization. This normalization is the inverse of the one in [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01), which sends a uniformizer to arithmetic Frobenius. **Cn** Smooth representations need no chosen Hilbert completion. **Sch** Compare the semisimple invariant in [LC15](CLASSIFIERS_06_SPECTRAL.md#lc15).

**Bridge.** Theorem. For GLₙ the normalized correspondence is a bijection on these isomorphism classes. For a general reductive group the conjectural correspondence is a map with finite fibers, the L-packets, from irreducible smooth representations to parameters with values in the L-group. Enhancements of a parameter are meant to label the members of its packet. An ℓ-adic representation ρ of the Weil group with ℓ ≠ p gives a Weil–Deligne representation (r,N) by Grothendieck’s monodromy theorem. With a tame character t_ℓ and geometric Frobenius Φ one has ρ(Φᵐu) = r(Φᵐu) exp(t_ℓ(u)N) for u in inertia, and r is then made Frobenius-semisimple.

**Loss.** Forgetting N can identify distinct parameters even if the entire Weil action agrees.

**Check.** Let inertia act trivially and geometric Frobenius act by diag(q⁻¹,1). Both N = 0 and N sending e₂ to e₁ and e₁ to zero satisfy the relation. Their kernel dimensions are two and one.

### Sources and related records

Tate, *Number theoretic background*, Corvallis proceedings (1979) · Breuil, Conrad, Diamond and Taylor, *On the modularity of elliptic curves over ℚ* (2001) · [Vincent Lafforgue](https://arxiv.org/abs/1209.5352) · Harris and Taylor, *The Geometry and Cohomology of Some Simple Shimura Varieties* (2001) · Laumon, Rapoport and Stuhler, *𝒟-elliptic sheaves and the Langlands correspondence* (1993) · Clozel, *Motifs et formes automorphes* (1990) · Taylor, *Galois representations* (2004) · Neukirch, *Algebraic Number Theory*, chapter VI · Fontaine and Mazur, *Geometric Galois representations* (1995) · Drinfeld, *Langlands’ conjecture for GL(2) over functional fields* (1978) · Laurent Lafforgue, *Chtoucas de Drinfeld et correspondance de Langlands* (2002) · [Arithmetic pilot](ARITHMETIC.md).
