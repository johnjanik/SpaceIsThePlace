# Perfectoid spaces, tilting and untilts

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## Z06

**perfectoid spaces** · O13-006 · MSC2020 14G45 14G22

Perfectoid spaces over a perfectoid field K · [T29](FAMILIES_16_30.md#t29) · [T28](FAMILIES_16_30.md#t28)

| Principle | Model under review |
|---|---|
| Structure | Take K complete of rank one with nondiscrete valuation, residue characteristic p and surjective Frobenius on 𝒪_K/p. Use uniform Banach K-algebras R with surjective Frobenius on R°/p. Glue Spa(R,R⁺) for open integrally closed R⁺ in R°. |
| Symmetry | Automorphisms preserve bounded functions and the chosen integral subring. |
| Dimension | Use the underlying adic space for topological dimension. Tower height counts stages and supplies no dimension formula. |
| Classification | Compare perfectoid spaces over K by adic isomorphisms. K is never discretely valued, which excludes ℚ_p itself. |
| Realization | Complete the union of K⟨T^(1/pⁿ)⟩ with the compatible Gauss norms to obtain the perfectoid closed disc. |

**G** A map to this disc over K on an affinoid test with full power-bounded integral subring specifies compatible bounded p-power roots. **T** On a connected space a geometric point gives a fiber functor for finite étale local systems. **Cn** Uniformity concerns bounded powers in a non-Archimedean Banach algebra. **Sch** Completed rational localizations supply the sheaf on affinoid charts.

**Check.** In the ordinary disc T has no pth root modulo p because pth powers contain only exponents divisible by p. In the completed tower T^(1/p) maps to T and every fractional exponent can be divided by p again.

## Z15

**perfectoid spaces** · O13-006 · MSC2020 14G45 14F20

Tilting equivalence over a fixed base and the untilt problem · [T29](FAMILIES_16_30.md#t29) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | The tilt K♭ is a characteristic-p perfectoid field with multiplicative monoid the inverse limit of K under pth powers. Its addition uses limits. |
| Symmetry | Tilting is functorial and carries K-automorphisms of a space to K♭-automorphisms of the tilt. |
| Dimension | The homeomorphism of underlying adic spaces preserves specialization chains. |
| Classification | Perfectoid spaces over K and K♭ are equivalent. For an absolute characteristic-p space S an untilt includes an identification of its tilt with S. |
| Realization | Tilting the disc in Z06 gives the analogous tower over K♭. |

**G** In the diamond of a mixed-characteristic space an S-test includes an untilt S♯ and a map from S♯ to that space. **T** Finite étale categories correspond and hence the associated profinite fundamental groups agree for connected spaces with matched base points. **Cn** Topological agreement alone cannot recover addition on the untilt. **Sch** The étale sites correspond under tilting. The structure sheaves can have different characteristics.

**Check.** Take K = ℂ_p. The map x ↦ x♯ from its tilt preserves multiplication and sends 1 to 1. If it preserved addition, the equation p·1 = 0 would hold in ℂ_p. Thus the point comparison is stronger than a bare analogy and weaker than a ring isomorphism.

**References.** Scholze, [Perfectoid spaces](https://arxiv.org/abs/1111.4914), §§3–7, and [Étale cohomology of diamonds](https://arxiv.org/abs/1709.07343), §15. See [Z07](OBJECTS_13_DESCENT.md#z07) for the test category and [Z17](OBJECTS_13_CURVES.md#z17) for untilts on the curve.
