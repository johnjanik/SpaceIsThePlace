# C02 · The sign L-function and trace distributions

Assignee OpenAI Codex · Base 6537b5b6112d98a47055646de7ddf4e17fe1879acb4b530a8674b55e06b7bcf1 · Reviewer pending · State published · Next dependency C03 and C13

Paths refer to [abelian.json](../../../data/charts/abelian.json). The ET readings below guide R05. They do not change relation types.

## Products

**edges[3] and edges[5] are located by ID below.** [C01](chart-01.md) owns the world cards, four M04 overlay links and character orientation. The two comparisons here have no identity overlay. Keep their domains independent.

| Occurrence | Reading and source | Reverse limit |
|---|---|---|
| motL · motive → lfun | M04, the sign summand of the motive M03 that X07-001#m04 names, and X07-004#m08, 14C15 and 11M06. ET06 measures the Artin line. ET12 compares with real, reciprocity and heckeL. | No inverse from a finite list of coefficients to a motive. |
| trace · dyn → lfun | Q06-017 and Q10-001, 11M06 and 11R56. [SC05](../../CLASSIFIERS_10_SCALING.md#sc05) states the explicit formula that contains these local terms. [LC17](../../CLASSIFIERS_06_SPECTRAL.md#lc17) treats the trace formulas of Selberg and Arthur, which concern other operators. ET06 reads a distribution from a cutoff operator. | No reconstruction of the dynamical space or proof of a zero bound. |

Fix the quadratic sign character χ of conductor four. The direct route takes M04 through its complex Artin representation. The other takes M05 through M07 by C01. Compare the **same** inverse determinant on inertia invariants. At 2 inertia acts nontrivially, so the invariant space is zero and the factor is one. Odd primes give denominator 1−χ(p)p⁻ˢ. At 3 and 5 the signs are −1 and +1. See [Pilot 6](../PILOT_06.md) and [C01](chart-01.md) for the Artin calculation and reciprocity convention.

For Re(s)>1 these products equal the series over positive odd integers with alternating signs. Multiplying both by (4/π)^((s+1)/2) Γ((s+1)/2) fixes the same completion. The odd primitive character has Gauss sum 2i and root number one. Apply [DLMF §25.15(i), especially equation 25.15.5](https://dlmf.nist.gov/25.15) and analytic continuation. Removing the odd shift or inserting the trivial line at 2 changes the comparison. The full permutation representation contributes an additional zeta factor.

## Distribution

[Connes, §§V and VII, Theorems 3–4](https://arxiv.org/pdf/math/9811068#page=31). Take a finite S containing infinity, the S-adèles modulo S-units, and the corresponding multiplicative class group C_S. Use the paper’s basic additive characters, self-dual Fourier measures and normalized multiplicative measures. For compactly supported Bruhat–Schwartz h on C_S, truncate both position and Fourier variables using the paper’s RΛ. Subtract 2h(1) log′ Λ from Tr(RΛ U(h)). As Λ grows the remainder tends to the sum over v in S of the prescribed principal values of h(u⁻¹)/|1−u|ᵥ against multiplicative measure on ℚᵥ×. The normalization at 1 matters even for compact support.

This is the finite-place-set model of the local terms in the explicit formula. For a test g on ℝ as in [SC05](../../CLASSIFIERS_10_SCALING.md#sc05) put h(u) = |u|^(−1/2) g(log|u|). The term at p is then the sum over m ≥ 1 of (log p) p^(−m/2) [g(m log p)+g(−m log p)], which is minus the prime term of SC05. It is not an evaluation of M08 on the M04 overlay. Passing to all places requires separate analysis. An identity of distributions on these tests supplies no nonnegative quadratic form by itself.

## Readings

The sign representation fixes structure, conjugation and rank one. Classification uses the finite character, realization its Euler factors. Grothendieck tests the quadratic cover, Tannakian reconstruction needs its tensor data, Connes supplies a cutoff trace and Scholze’s coefficient categories would require an additional comparison. Rank, orbit period and conductor give no common dimension floor.

## Published evidence

Run python3 scripts/check_chart_02.py. Claims await independent review. Display support includes limitations.

| Local label | Claim | Edge | Predicate |
|---|---|---|---|
| c02-a | CLM-0283 | motL | finite-comparison |
| c02-b | CLM-0284 | motL | completed-comparison |
| c02-c | CLM-0285 | trace | cutoff-trace |
| c02-d | CLM-0286 | trace | positivity-scope |
