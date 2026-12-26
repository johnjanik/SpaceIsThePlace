# The Fargues–Fontaine curve, modifications and a local shtuka

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Fix E = ℚ_p and an algebraically closed complete perfectoid field F of characteristic p containing an algebraic closure of 𝔽_p. Choose a pseudo-uniformizer ϖ of F. A mixed-characteristic untilt C comes with an identification C♭ ≅ F. Write [ϖ] for the Teichmüller lift.

## Z12

**Fargues--Fontaine curves** · O13-012 · MSC2020 14G45 14H60

Schematic Fargues–Fontaine curve X for F and E · [T26](FAMILIES_16_30.md#t26) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | Use Proj of the graded ring with degree d ≥ 0 piece the analytic functions on Y of Z17 satisfying φ(f) = p^d f. [LC05](CLASSIFIERS_06_ARITHMETIC.md#lc05) takes every p-adic field E in place of ℚ_p. |
| Symmetry | Frobenius on the period space determines the grading. Automorphisms of F act functorially. |
| Dimension | Regular Noetherian scheme of Krull dimension one. The usual finite-type curve hypothesis over E is absent. |
| Classification | For this F, vector bundles split into stable rational-slope summands. Multiplicities and slopes classify isomorphism classes. A reduced slope a/b with b positive gives rank b and degree a. |
| Realization | A characteristic-zero untilt gives a closed point x on X and a completed local ring B_dR⁺(C). |

**G** A relative construction over perfectoid tests yields the curves used in [Z19](OBJECTS_13_DESCENT.md#z19). **T** A G-bundle gives compatible vector bundles for representations of G. **Cn** The slope decomposition itself carries no Hilbert norm. **Sch** GAGA compares vector bundles and their cohomology on the schematic and adic models.

**Check.** The stable bundle of slope 1/2 and the sum 𝒪 ⊕ 𝒪(1) both have rank two and degree one. The latter has slopes 0 and 1, so these bundles are inequivalent.

## Z17

**Fargues--Fontaine curves** · O13-012 · MSC2020 14G45 14G22

Adic Fargues–Fontaine curve · [T29](FAMILIES_16_30.md#t29) · [T28](FAMILIES_16_30.md#t28)

| Principle | Model under review |
|---|---|
| Structure | In Spa of W(𝒪_F) with (p,[ϖ])-adic topology remove V(p[ϖ]) to form Y. Divide Y by the integer powers of Witt-vector Frobenius φ. |
| Symmetry | Frobenius moves points on Y, and its orbits descend to the quotient. |
| Dimension | The corresponding schematic curve has Krull dimension one. No dimension is inferred from the number of Frobenius iterates. |
| Classification | Keep the adic structure sheaf on the quotient. A comparison of vector bundles does not identify the two underlying point sets. |
| Realization | The untilt map θ from W(𝒪_F) to 𝒪_C gives a point on Y and hence on its quotient. |

**G** A marked untilt distinguishes a lift before passing to the Frobenius orbit. **T** Equivariant tensor data descend along the quotient. **Cn** A discrete Frobenius action alone supplies no continuous real-time dynamics. **Sch** Vector bundles downstairs correspond to bundles on Y with Frobenius descent isomorphism.

**Check.** Replacing the chosen lift by its Frobenius translate gives the same image on the curve. A divisor at one particular lift on the larger integral space must still be specified for Z20.

## Z18

**Fargues--Fontaine curves** · O13-012 · MSC2020 14H60 14G45 14D20

Single-point bundle modification at x on the curve · [T29](FAMILIES_16_30.md#t29) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Choose bundles V and V′ and an isomorphism away from x, meromorphic at x. On the schematic curve this condition is automatic. Fixing V and the identification on the complement leaves a lattice in the completed meromorphic fiber. |
| Symmetry | After a frame choice the positive loop group GL_n(B_dR⁺) changes an integral basis. |
| Dimension | Record rank, degree change and relative position separately from curve dimension. |
| Classification | Writing B⁺ = B_dR⁺(C) and B = Frac(B⁺), framed lattice choices form GL_n(B)/GL_n(B⁺). Double cosets record elementary divisors. |
| Realization | The B_dR⁺ affine Grassmannian of [AM13](OBJECTS_18_HECKE.md#am13) parametrizes these local choices in families. A Hecke correspondence remembers both endpoint bundles. |

**G** An untilt in a family supplies the Cartier divisor for the modification. **T** Representations of G transport a G-modification to compatible vector bundle modifications. **Cn** A lattice in a period field does not specify a complex Hilbert space. **Sch** Gluing the bundle off x to a new lattice at x constructs V′.

**Check.** For a uniformizer ξ, enlarge B⁺ to ξ⁻¹B⁺. The quotient has length one and gives 𝒪 → 𝒪(x) with cokernel the residue skyscraper. The degree rises by one.

## Z20

**Fargues--Fontaine curves** · O13-012 · MSC2020 14G45 14F30

One-leg integral local shtuka over the geometric perfectoid point · [T29](FAMILIES_16_30.md#t29) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | Use the integral period space Spa W(𝒪_F) with V([ϖ]) removed. Keep the divisor D at the chosen untilt before quotienting. A vector bundle 𝓔 has an isomorphism φ*𝓔 → 𝓔 off D, meromorphic along D. |
| Symmetry | An isomorphism must intertwine the Frobenius maps and preserve the marked leg. |
| Dimension | Rank, leg count and modification type are separate invariants. |
| Classification | Use the untwisted convention of Scholze–Weinstein, Theorem 11.4.5. At this geometric point finite free Breuil–Kisin–Fargues modules give the corresponding algebraic description. |
| Realization | For ξ generating ker θ, the module description gives a linearized Frobenius isomorphism after inverting ξ. Other conventions shift the divisor by Frobenius. |

**G** A test with a marked untilt supplies the leg. Forgetting it loses the specified divisor. [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) defines shtukas over every perfectoid test and for other groups. **T** Tensor products carry induced Frobenius comparisons. **Cn** Neither a return time nor a unitary operator specifies the integral lattice and divisor. **Sch** Away from the leg the comparison is invertible. At the leg its relative position records the modification.

**Check.** Take the trivial line and compare linearized Frobenius given by 1 or by ξ. Both are invertible off D. At D their orders are zero and one. In the second case the comparison has a length-one cokernel, so the two shtukas cannot be isomorphic.

**Scope and references.** Z18 describes a modification with two endpoints. Z20 prescribes a Frobenius-related endpoint on a different base. Neither provides the global object in [A12](ARITHMETIC.md). See Fargues and Scholze, [Geometrization of the Local Langlands Correspondence](https://arxiv.org/abs/2102.13459), chapters II–III, and Scholze and Weinstein, [Berkeley Lectures on p-adic Geometry](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf), lectures 11–15, particularly Remark 11.4.6 on the twist.
