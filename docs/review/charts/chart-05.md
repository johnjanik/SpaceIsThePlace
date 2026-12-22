# C05 · From sheaves to unramified factors

Assignee OpenAI Codex · Base 52d547087bcf4e54510638fe3d944b772cc40323eec13642df193d3b5d25df85 · Reviewer pending · State published · Next dependency Q06 reconciliation and C13 comparisons

Paths refer to [funcfield.json](../../../data/charts/funcfield.json). The ET readings below guide R05. They do not change relation types.

## Cohomology

[C04](chart-04.md) owns the four world cards and the construction of parameters. **grothL** (shtuka → lfun, Q06-001, MSC 14F20, 11G40) compresses two steps. First select a parameter and its lisse sheaf on an unramified open U. Then apply ET06 to that input. No sheaf or L-function is assigned here to the unrestricted cohomology of a shtuka stack.

Use geometric Frobenius and global variable T. By the [Stacks Project, Theorems 64.20.2 and 64.20.5](https://stacks.math.columbia.edu/tag/03UY), for constructible rational ℓ-adic coefficients on U, ℓ prime to q, the inverse local determinants multiply to the product of det(1−T Frob | Hⁱ_c) raised to (−1)^(i+1). Finite dimensionality and boundedness give rationality. The alternating trace is recovered by the logarithmic derivative. A rational function alone need not recover the graded spaces because equal contributions in adjacent degrees cancel.

**Weight test.** For the multiplicative group use the open–closed exact sequence in the projective line with two rational boundary points. The cokernel of the diagonal ℚℓ → ℚℓ² equals H¹_c since H¹ of the projective line vanishes. Its eigenvalue is 1. H²_c has eigenvalue q. Hence L=(1−T)/(1−qT), consistent with qⁿ−1 rational points over each extension. This pure constant sheaf on a nonproper curve defeats unconditional purity in degree one. Compare Deligne, *La conjecture de Weil II*, Theorem 3.3.1 on weight bounds.

## Factors

**stdL** (auto → lfun, Q07-003, MSC 11F70, 11F66) is the ET06 standard representation measurement. ET12 compares it with the attached sheaf. Use [Laurent Lafforgue, theorem p. 387](https://arxiv.org/pdf/math/0212399#page=5) under [C04’s hypotheses](chart-04.md#correspondence), including the scalar identification. On U the geometric Frobenius polynomial at v equals the normalized Satake polynomial. C04’s local variable is T^deg(v) here. Taking reciprocals and multiplying gives equality coefficientwise since only finitely many closed points contribute in bounded degree. No reconstruction from one place, ramified completion or new functional equation follows.

**Example.** Over 𝔽₃(t) take the constant-field character sending geometric Frobenius to −1 and its rank-one partner. At the degree-two place defined by t²+1 the local eigenvalue is +1. Both factors are 1/(1−T²). A rational place gives 1/(1+T). The quadratic example alone cannot detect inversion. Repeat with a constant character of order four under the fixed scalar identification to distinguish inverse orientations.

## Readings

A lisse sheaf, its Galois action, rank, isomorphism class and determinant serve the five principles. Grothendieck supplies pullback to closed points, Tannakian data specify the standard representation, Connes would need an independent analytic operator and Scholze’s categorical comparison requires its own coefficient formalism. No new floor follows.

## Published evidence

Run python3 scripts/check_chart_05.py. Claims await independent review. Display support includes limitations.

| Local label | Claim | Edge | Predicate |
|---|---|---|---|
| c05-a | CLM-0287 | grothL | cohomological-product |
| c05-b | CLM-0288 | grothL | purity-boundary |
| c05-c | CLM-0289 | stdL | standard-factor |
| c05-d | CLM-0290 | stdL | incomplete-product |
