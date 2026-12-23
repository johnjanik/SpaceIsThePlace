# Complex and p-adic period domains

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## Z11

**period domains** · O13-011 · MSC2020 32G20 14D07

Polarized weight-one complex period domain · [T17](FAMILIES_16_30.md#t17) · [T23](FAMILIES_16_30.md#t23) · [T28](FAMILIES_16_30.md#t28)

| Principle | Model under review |
|---|---|
| Structure | Fix a unimodular integral symplectic lattice of rank 2g. Parametrize polarized Hodge filtrations with Hodge numbers (g,g) by positive complex Lagrangian g-planes. |
| Symmetry | Sp(2g,ℝ) acts transitively with stabilizer U(g). Integral changes of marking act through Sp(2g,ℤ). |
| Dimension | The Siegel upper half-space has complex dimension g(g+1)/2 and twice that real dimension. |
| Classification | Marked filtrations lie in the domain. Dividing by the integral group forgets the marking. The stack quotient retains isotropy. |
| Realization | Use complex symmetric g by g matrices with positive definite imaginary part. |

**G** Locally marked families of principally polarized abelian varieties yield holomorphic period maps. **T** Rational Hodge tensors constrain the Mumford–Tate group. The integral lattice retains extra information. **Cn** An invariant metric supports an L² Laplacian on the domain. **Sch** The tautological Hodge subbundle varies inside the fixed complexified lattice.

**Check.** For g = 1 a point τ in the upper half-plane gives ℂ/(ℤ+τℤ). Replacing τ by τ+1 changes the basis and leaves the lattice fixed. Compare [U06](OBJECTS_12_QUOTIENTS.md#u06) at level one.

## Z16

**period domains** · O13-011 · MSC2020 14F30 14G22 14M15

Weakly admissible p-adic period domain for a filtered isocrystal · [T29](FAMILIES_16_30.md#t29) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Fix D over ℚ_p with invertible linear Frobenius, and a filtration type. Use the weakly admissible open in the analytic flag variety. Here the residue base is 𝔽_p. |
| Symmetry | Automorphisms of D commuting with Frobenius act on filtrations. |
| Dimension | A nonempty open in this flag variety has its analytic dimension. In the example it is one. |
| Classification | Require t_H(D) = t_N(D) and t_H(D′) ≤ t_N(D′) for each stable subspace with induced filtration. Use the sum of graded indices with multiplicity and the normalized p-valuation of the Frobenius determinant. |
| Realization | For filtration lines in dimension two the ambient flag space is the analytic projective line. |

**G** For a finite extension L of ℚ_p put the filtration on D tensor L and test every subspace of D tensor L₀ stable under the semilinear Frobenius, where L₀ is the largest unramified subfield of L. **T** Weakly admissible filtered modules over the classical finite-extension setting correspond to crystalline representations via the admissibility theorem. **Cn** A filtration alone selects no complex Hilbert norm. **Sch** On the flag variety the universal filtration restricts to this open. Existence of a relative local system is a separate question.

**Check.** Take Frobenius diag(1,p) and Fil⁰ = D_L, Fil¹ a line, Fil² = 0. Both totals equal one. The first eigenline violates the inequality exactly when it equals Fil¹. The second has Newton number one and always passes. Thus precisely the first eigenline is excluded.

**Scope and references.** The weakly admissible and admissible loci need separate tests beyond classical points. See Griffiths, *Periods of integrals on algebraic manifolds*, Rapoport and Zink, *Period Spaces for p-divisible Groups*, chapter 1, and Colmez and Fontaine, *Construction des représentations p-adiques semi-stables*. The two records share the use of filtrations. Their positivity and slope conditions have different meanings.
