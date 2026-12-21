# C06 · Local arithmetic Langlands

Assignee OpenAI Codex · Base 3c2c11888f39553522c378bbc3823d8edc01d77982920365aa8f4fd0b1fea0dd · Reviewer pending · State published · Next dependency independent review and C07 handoff

## Normalization

Fix a finite extension F of ℚₚ, residue cardinality q and uniformizer ϖ with |ϖ| = q⁻¹. The drawing specializes to ℚₚ. Work over ℂ. Use the normalized correspondence for which a character χ of F× gives the Weil character taking geometric Frobenius Φ to χ(ϖ) when unramified. Reciprocity sends ϖ to Φ modulo inertia. A twist by χ∘det corresponds to tensoring with the matching Weil character. Use the same normalization in both paths. For ε choose nontrivial additive ψ and its self-dual additive Haar measure. For the Tate integral give the multiplicative units volume one.

The statement concerns isomorphism classes. It affords no automatic descent on Hom spaces. Keep the Weil action r with open inertia kernel and the nilpotent N up to simultaneous conjugacy, with r(w)Nr(w)⁻¹ = |w|N and Φ semisimple. The pair twist on the parameter side uses monodromy N₁⊗1 + 1⊗N₂.

## Occurrences

Paths are in [localarith.json](../../../data/charts/localarith.json). The shared input [LI04](../../CLASSIFIERS_07_ARITHMETIC.md#li04), Q07-004#gl-n, uses 11S37 for local parameters and 22E50 for p-adic representations. The example [M09](../../ARITHMETIC.md) at X07-012#factor uses 11S40 for local factors and 11S15 for inertia. World cards frame the claims below. This chart has no operations or identity overlays.

| Path and label | Scope, direction and evidence | Reverse reading and boundary |
|---|---|---|
| worlds.smooth · Smooth representations | Ambient p-adic group representations. Restrict to irreducible smooth GLₙ(F) on llc and smeps. | A reducible representation does not enter this bijection. |
| worlds.wd · Weil–Deligne representations | The pair above with dimension n. | Forgetting N can change L. C07 must distinguish semisimple parameters. |
| worlds.eps · Local factors | The scalar functions in s include dependence on ψ for ε. M09 supplies only L. | One fixed pair of factors does not specify a reconstruction procedure. |
| worlds.ff · Fargues–Fontaine geometry and chart note | Context for C07, [LI05](../../CLASSIFIERS_07_GEOMETRIC.md#li05), Z19 and Z20. | The phrase “whole correspondence” needs qualification. Defer note and geometrization arrows to C07. |
| edges[0].card · local Langlands for GL(n) | c06-a,b · two-sided class bijection and twist compatibility. | Inverse on classes only. C07 cannot transfer this to all reductive groups. |
| edges[3].card · local ε-factors | c06-c,d,e · evaluate the parameter with its monodromy and auxiliary data. | Do not invert scalar evaluation. See the two choices of N below. |
| edges[4].card · local factors of representations | c06-f,g,h,i · take Rankin–Selberg factors of a pair, using the trivial GL₁ partner for standard factors. | Compare with wdeps after llc using that same partner. No converse theorem from one test. |

## Comparison

The normalized classical correspondence preserves pair L and ε factors. Use Harris–Taylor, *The Geometry and Cohomology of Some Simple Shimura Varieties*, Theorem A, and Henniart, *Une preuve simple des conjectures de Langlands pour GL(n) sur un corps p-adique*, Inventiones 139 (2000), 439–455. [Scholze, Theorem 1.2(c,d)](https://arxiv.org/pdf/1010.1540#page=3) verifies the supercuspidal normalization including twists and pairs. Part (b) by itself retains only the semisimple Weil representation. For the full pair statement see also [Cogdell–Shahidi–Tsai, introduction](https://arxiv.org/pdf/1412.1448#page=1). Use [Disegni §§5.1, 5.3](https://arxiv.org/pdf/1807.10488#page=25) for the determinant and the role of monodromy, with s introduced by an unramified twist. For analytic factors see Jacquet–Piatetski-Shapiro–Shalika, *Rankin–Selberg convolutions*, Amer. J. Math. 105 (1983), 367–464.

Write T = q⁻ˢ. On an inertia-trivial two-space let Φ = diag(q⁻¹,1). Both N = 0 and N(e₂) = e₁, N(e₁) = 0 satisfy the relation. The respective inverse L polynomials are (1−q⁻¹T)(1−T) and 1−q⁻¹T. A procedure that replaces both by the first has lost monodromy.

## Rank one

For F = ℚ₃, take χ trivial on units with χ(3) = −1 and ψ trivial on ℤ₃ but nontrivial on 3⁻¹ℤ₃. Via llc and wdeps the unramified Frobenius eigenvalue is −1. Via smeps the Tate integral of the indicator of ℤ₃ sums the geometric series with ratio −3⁻ˢ. Each gives L = 1/(1+3⁻ˢ) in Re s > 0 and then by continuation. Compare CLM-0217. Arithmetic Frobenius in M09 gives the same sign because its inverse agrees here. Replace χ(3) by i as a separate test. Reversing Φ then changes i to −i.

The indicator is self-dual for ψ, so ε is 1 by Tate's local functional equation (*Fourier analysis in number fields and Hecke’s zeta-functions*, §2). For ψₐ(x) = ψ(ax), self-dual measure becomes |a|¹ᐟ² dx and the transform becomes |a|¹ᐟ² times the old transform at ay. Substitute u = ay in the dual integral against χ⁻¹(y)|y|¹⁻ˢ. Its multiplier is χ(a)|a|ˢ⁻¹ᐟ². Neither L factor changes. Thus for a = 3 and s = ½, ε switches from +1 to −1 on both paths. Holding the measure or additive character implicit would make the check ambiguous.

## Five principles and four readings

**Structure** retains r and N. **Symmetry** uses simultaneous change of basis. **Dimension** is parameter rank n, with no spatial placement. **Classification** compares isomorphism classes under the chosen reciprocity. **Realization** evaluates factors with controlled choices.

**Grothendieck** requires a separate family construction to upgrade a class bijection. **Tannakian** tensor products supply the parameter-side pair. This asserts no tensor equivalence of the two worlds. **Connes** would need additional analytic representation and completion data. **Scholze** provides the comparison point for C07, where a semisimple output alone cannot determine N.

## Published evidence

[Claim ledger](../../../data/claims/claims.jsonl) · reviewer-ready, independent review pending. See the [coverage matrix](../../COVERAGE_MATRIX.md) and [inventory](../CHART_INVENTORY.md).

| Local label | Claim | Edge | Predicate |
|---|---|---|---|
| c06-a | CLM-0267 | llc | class-bijection |
| c06-b | CLM-0268 | llc | twist |
| c06-c | CLM-0269 | wdeps | local-factor |
| c06-d | CLM-0270 | wdeps | epsilon-construction |
| c06-e | CLM-0271 | wdeps | monodromy-loss |
| c06-f | CLM-0272 | smeps | pair-L-compatibility |
| c06-g | CLM-0273 | smeps | pair-epsilon-compatibility |
| c06-h | CLM-0274 | smeps | epsilon-at-center |
| c06-i | CLM-0275 | smeps | epsilon-at-center |
