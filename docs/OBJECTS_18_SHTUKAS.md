# O18 · Global and local shtuka moduli

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

AM-IDs distinguish models of O18 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Fix the arrow before recording the bound. In AM10 the terminal bundle is the Frobenius pullback. In AM16 we specify the lattices directly to avoid a sign ambiguity in cocharacter conventions.

## AM10

**shtuka moduli** · O18-010 · MSC2020 11G09 14G15 14D23

Global GL_n shtukas over a function field · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | Fix a smooth projective geometrically connected curve C over 𝔽_q, ordered distinct legs, bounds and no auxiliary level. Use σ = id_C × Frob_q,S |
| Symmetry | Bundle automorphisms must intertwine the modification with their σ-pullbacks |
| Dimension | For GL₁ with two moving distinct legs of orders +1 and −1 on ℙ¹ the stack has dimension two, with zero-dimensional fixed-leg fibers. For GL_n and distinct legs of exact types μᵢ whose degrees add up to zero it has dimension Σ(1+⟨2ρ,μᵢ⟩), so 2n for one elementary step up and one down |
| Classification | Take the 2-fiber product of the multi-leg [Hecke stack](OBJECTS_18_HECKE.md#am09) over Bun × Bun with the graph E ↦ (E,σ*E) |
| Realization | Completion at a rational leg gives local data as in AM15. The other legs and global gluing are lost |

**G** An S-family includes the isomorphism of the terminal bundle with σ*E. [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) has other reductive groups and level structures. **T** The determinant forces total signed degree change zero on geometric fibers since σ preserves degree. **Cn** Hecke operators away from the legs act by additional compatible modifications. **Sch** Use compactly supported ℓ-adic cohomology for ℓ prime to q with truncations specified.

**Check.** For distinct rational x,y on ℙ¹, take E trivial. The terminal line 𝒪(x−y) is trivializable. Scalar choices are identified via a ↦ a^(q−1) over an algebraic closure, leaving stabilizer 𝔽_q×. A single upward step fails the degree test. The orders here count the change of degree. In the convention of [AM08](OBJECTS_18_HECKE.md#am08) the step from E to a bundle E′ with E ⊂ E′ ⊂ E(x) and E′/E of length one has the type (0,…,0,−1).

## AM15

**shtuka moduli** · O18-010 · MSC2020 11G09 14G15

Local GL_n shtuka at a fixed function-field place · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | Fix a rational place with parameter z. On an 𝔽_q-algebra R, σ raises coefficients to q and fixes z |
| Symmetry | Integral basis changes act by b ↦ g⁻¹bσ(g) |
| Dimension | Rank and signed determinant valuation are discrete invariants. A deformation dimension needs more data |
| Classification | Classify locally free R[[z]] modules M with an isomorphism σ*M[1/z] → M[1/z] subject to a chosen relative position bound |
| Realization | For AM10 complete on the disc and invert the punctured arrow to match this convention |

**G** Pullback transports the lattice and Frobenius together. **T** Inverting z gives the associated isocrystal in equal characteristic over a perfect field. **Cn** The rational automorphism group depends on the σ-conjugacy class. **Sch** The lattice remembers integral data discarded by passage to the isocrystal.

**Check.** Rank one with Frobenius matrix z has cokernel R before inversion. It is allowed locally with this bound even though one uncompensated order cannot occur globally. In the convention of [AM08](OBJECTS_18_HECKE.md#am08) the lattice zM has type 1 with respect to M.

## AM16

**shtuka moduli** · O18-010 · MSC2020 14G45 14L05

Framed mixed characteristic local shtuka diamond, one leg · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Fix G=GL_n over ℚ_p, framing b, a minuscule modification type, compact open K in G(ℚ_p) and an untilt divisor D |
| Symmetry | J_b(ℚ_p) changes the framing. G(ℚ_p) changes level across the tower |
| Dimension | In the degree-one elementary case the ambient lattice parameter has dimension n−1. The admissible locus, which [Z23](OBJECTS_13_PERIODS.md#z23) defines for a triple (G,b,μ), can be empty for incompatible b |
| Classification | Describe a modification of the framed bundle E_b on the Fargues–Fontaine curve to a fiberwise trivial bundle with K-level on the resulting local system |
| Realization | Use [AM13](OBJECTS_18_HECKE.md#am13) and impose the target condition. For K=GL_n(ℤ_p) this is equivalent to a one-leg integral shtuka of the same type on the relative Witt space, as in [Z20](OBJECTS_13_CURVES.md#z20), framed by b. The untilt has characteristic zero, which is the rational local Shimura setting |

**G** On perfectoid tests vary the untilt, modification and level compatibly by descent. **T** The framing is an isocrystal. The target gives a rational local system. **Cn** The tower admits commuting Hecke and framing actions. **Sch** Take the v-sheaf of modifications with level over the completed unramified reflex base.

**Check.** For n=1 choose b giving 𝒪(1) and take a degree-one untilt divisor. Replacing the source lattice by ξ times itself gives 𝒪(1)(−D) ≅ 𝒪 on the geometric curve. Reversing the step gives degree two and fails triviality. By [Z19](OBJECTS_13_DESCENT.md#z19) b has valuation −1, so in [Z23](OBJECTS_13_PERIODS.md#z23) the step to 𝒪(1)(−D) belongs to μ = −1, and μ = 1 raises the degree.

**Boundary for the absolute project.** AM10 uses Frobenius on the test scheme over a finite field. AM15 keeps the disc parameter fixed. AM16 uses Frobenius descent in the construction of the curve and a chosen untilt. An adelic scaling flow alone supplies none of these moduli comparisons. A proposed absolute classifier still needs a test category, a specialization functor with compatible legs and bounds at each prime, and a proof that it recovers the required local objects. Q06-021 remains conjectural.

**References.** Yun, [Introduction to Shtukas and their moduli](https://arxiv.org/abs/2411.10248), Hartl and Viehmann, [The Newton stratification on deformations of local G-shtukas](https://arxiv.org/abs/0810.0821), and Scholze and Weinstein, [Berkeley Lectures](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf), lectures 19–25.
