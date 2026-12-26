# O18 · Local deformation spaces

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

AM-IDs distinguish models of O18 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## AM07

**Rapoport--Zink spaces** · O18-007 · MSC2020 14L05 14D15 14G20

Rapoport–Zink space for GL_h · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | Fix k an algebraic closure of 𝔽_p and a framing p-divisible group X₀ of height h and dimension d over k |
| Symmetry | Self-quasi-isogenies J_b(ℚ_p) of X₀ act by changing the framing |
| Dimension | Formal deformation dimension d(h−d) over W(k). The reduced special fiber has its own dimension |
| Classification | On W(k)-schemes S with p locally nilpotent take X of the same type and a quasi-isogeny from X₀ to X over S mod p, up to compatible isomorphism |
| Realization | The formal scheme has an adic generic fiber. Level structures on its Tate module give a tower, the local Shimura varieties of [Z23](OBJECTS_13_PERIODS.md#z23) for G = GL_h with the b and μ of X₀. Uniformization requires a specified global problem and locus |

**G** Pullback includes the quasi-isogeny on the characteristic p base. **T** The rational Dieudonné isocrystal records the framing up to isogeny and forgets the lattice. **Cn** Changing level yields convolution operators on tower cohomology. **Sch** Use compactly supported ℓ-adic cohomology of generic stages for ℓ distinct from p.

**Check.** At the framed point, first order lifts vary the Hodge filtration of ranks d and h−d. The space of graphs of linear maps has d(h−d) parameters.

## AM12

**Rapoport--Zink spaces** · O18-007 · MSC2020 14L05 14D15 14G20

Lubin–Tate deformation component · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Model under review |
|---|---|
| Structure | Take a one-dimensional formal p-divisible group of height h over k and fix an identification on the residue field |
| Symmetry | Automorphisms change the marking. General quasi-isogenies can shift the height component of AM07 |
| Dimension | Relative formal dimension h−1 |
| Classification | The pointed deformation functor on local Artin W(k)-algebras with residue k has a noncanonical power series ring W(k)[[u₁,…,uₕ₋₁]] |
| Realization | The generic fiber of this formal neighborhood is an open unit ball over W(k)[1/p] |

**G** Continuous local maps select nilpotent parameter values on Artin tests. **T** The generic Tate module has rank h, one more than the number of deformation parameters. **Cn** On the tower over all height components use GL_h(ℚ_p) Hecke operators alongside the commuting framing action. Elements whose determinant has nonzero valuation leave this component. **Sch** The finite-level étale cohomology groups form a direct system under pullback.

**Check.** At height two there is one parameter. The formal neighborhood has a single closed residue point while the generic fiber is an open disc. At height one there are no parameters.

**References.** Rapoport and Zink, *Period Spaces for p-divisible Groups*, Theorem 2.16 for the functor of AM07, chapter 3 for additional structure, chapter 5 for period maps and level coverings and chapter 6 for uniformization, Lubin and Tate, *Formal moduli for one-parameter formal Lie groups*, and Scholze and Weinstein, [Moduli of p-divisible groups](https://arxiv.org/abs/1211.6357).
