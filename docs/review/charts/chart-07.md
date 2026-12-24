# C07 · Bundle strata, parameters and the marked leg

Assignee OpenAI Codex · Base f61c3f557a3a2e7e37dc142a111ec31af2895cd601af4b9dca29033878bcf3dd · Reviewer pending · State published · Next dependency C13 route review

Paths refer to [localarith.json](../../../data/charts/localarith.json). The ET readings below guide R05. They do not change relation types.

## Parameters

[C06](chart-06.md) supplies the normalization and classical factor tests. **fsparam** goes from smooth to the Weil part of wd (Q07-005, [LI05](../../CLASSIFIERS_07_GEOMETRIC.md#li05), MSC 11S37). On the chart take F = ℚₚ, split connected reductive G, ℓ different from p and coefficients an algebraic closure of ℚℓ. [Fargues–Scholze I.9, Theorem I.9.6(viii–ix)](https://arxiv.org/pdf/2102.13459#page=36) attaches a continuous semisimple parameter to an irreducible smooth representation, up to dual-group conjugation. For split G fix a square root of q and suppress the Weil projection in the L-group. Compare GLₙ with classical LLC using compatible coefficient and normalization choices. This ET06 observation is neither a full WD object nor a categorical inverse.

Take trivial inertia, geometric Frobenius diag(1/q,1), and either zero monodromy or N sending the second basis vector to the first. Both satisfy ΦNΦ⁻¹=N/q. Forgetting N leaves the same Weil representation but the inverse L-polynomials on ker N are (1−T/q)(1−T) and 1−T/q. Block composition into wdeps unless full data are provided.

## Strata

**geomize** reads ff → smooth (Q06-005, [LC05](../../CLASSIFIERS_06_ARITHMETIC.md#lc05), MSC 14G45, 14H60). Use the relative curve and the stack [Z19](../../OBJECTS_13_DESCENT.md#z19). By [Fargues–Scholze, Proposition VII.7.1](https://arxiv.org/pdf/2102.13459#page=271) pullback on the b-stratum identifies its lisse derived category with the derived category of smooth G_b(F)-representations on discrete coefficient modules. Select b=1 for G(F). The ET03 equivalence has a quasi-inverse on this stratum. Extension to the whole stack needs more choices. A spectral action by endofunctors alone gives no equivalence with a category of spectral sheaves. No transfer to the complex formal disc in C08.

## Leg

**Route step 8** compares A10 with [Z20](../../OBJECTS_13_CURVES.md#z20) (Q06-002, MSC 14G45, 14F30). Keep CLM-0180. The diagram supplies no ET03 localization in either direction. Direct record claims CLM-0295–0297 use [Scholze–Weinstein, Theorem 11.4.5 and Remark 11.4.6](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf#page=107). In the untwisted convention use a geometric point with untilt C over ℚₚ. On W(𝒪_C♭) keep the integral lattice and linearized Frobenius after inverting ξ, a generator of ker θ. On the period space remove V([ϖ]) for a tilt pseudo-uniformizer. Retain the untilt divisor before the curve quotient.

A change of integral line basis multiplies the Frobenius scalar by a unit. Thus 1 and ξ give nonisomorphic modifications although both are invertible off the leg. The ET12 module comparison requires the untilt. Neither orbit length nor a return eigenvalue selects this datum. C13 must test that gap independently of the global proposal.

## Readings

Fix the bundle and Frobenius structure, intertwining symmetry, rank and leg count, stratum classification and representation realization separately. No numerical floor follows. Grothendieck tests families of bundles. Tannakian data distinguish dual-group representations. Connes supplies dynamics without an integral lattice. Scholze’s setting retains the leg and the coefficient category.

## Published evidence

Run python3 scripts/check_chart_07.py. Claims await independent review. Display support includes limitations.

| Local label | Claim | Edge | Predicate |
|---|---|---|---|
| c07-a | CLM-0291 | fsparam | parameter-attachment |
| c07-b | CLM-0292 | fsparam | comparison-scope |
| c07-c | CLM-0293 | geomize | stratum-equivalence |
| c07-d | CLM-0294 | geomize | neutral-specialization |
| c07-e | CLM-0298 | geomize | route-boundary |
