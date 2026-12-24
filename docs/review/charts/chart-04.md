# C04 · Function-field Langlands

Assignee · OpenAI Codex<br>
Base SHA · `3c2c11888f39553522c378bbc3823d8edc01d77982920365aa8f4fd0b1fea0dd`<br>
Reviewer · independent review pending<br>
State · published<br>
Next dependency · C05 checks the two L-function arrows and the comparison of their factors.

## Scope

Use a smooth projective geometrically connected curve $X/\mathbb F_q$, $F=\mathbb F_q(X)$, and $\ell$ prime to $q$. Let $\Gamma_F$ be the absolute Galois group. For comparison of complex and $\ell$-adic scalars fix an isomorphism $\overline{\mathbb Q}_\ell\simeq\mathbb C$. Use geometric Frobenius with the matching Satake convention of [LI03](../../CLASSIFIERS_07_ARITHMETIC.md#li03). In Laurent Lafforgue §1.1 the symbol Frob denotes arithmetic Frobenius, so the local determinant uses its inverse.

**The two arrows with the same endpoints carry different evidence.** For $\mathrm{GL}_n$ there is a bijection on the specified isomorphism classes. For split connected reductive $G$ the excursion construction assigns parameters to characters occurring in a cuspidal space. It does not send each individual cusp form to a unique parameter. A vector may have nonzero components in several summands.

## Occurrence ledger

Paths refer to [funcfield.json](../../../data/charts/funcfield.json) at the base revision. All proposed assertions below are established within their hypotheses and reviewer-ready. Proposed wording is in the integration block. Labels identify separate assertions. This chart has no overlays, operation drawers or zoom columns.

| Path and base wording | Component and classification | Construction, direction and boundary |
|---|---|---|
| `edges[0].card` · Langlands correspondence for GL(n) | Q07-003#gln · 11F70 automorphic representations, 11R58 function fields | c04-a through c04-c, forward and reverse on classes, with a common local test [L]. An isomorphism of categories does not follow. C05 consumes the local test. |
| `edges[1].card` · excursion operators, “all reductive G” | Q07-003#excursion · LI03, 11F70 and 11R58 | c04-d through c04-f, simultaneous generalized eigenspace decomposition and Satake action [V]. Restrict the display to the split theorem. Retrieving a summand by its occurring parameter is a lookup, without a general inverse. |
| `edges[2].card` · shtuka cohomology | Q06-001#global-shtukas · [LC01](../../CLASSIFIERS_06_ARITHMETIC.md#lc01), 11G09 shtukas and 14G15 geometry over finite fields | c04-g, covariant in the coefficient representation [V]. Hecke-finite cohomology gives an action of a product of Galois groups. Neither a recovery of the original stack nor a bijection with Galois representations follows. |
| `worlds.auto.card.body` · automorphic forms | LI03 | Domain clarification for c04-a and c04-d. Separate representations from vectors at fixed level. |
| `worlds.gal.card.body` · Galois representations | LI03 | Targets of c04-a, c04-d and c04-g. Distinguish linear representations, dual-group conjugacy classes and product actions. |
| `worlds.shtuka.card.body` · “function-field motives” | LC01 | Construction illustration for c04-g. A moduli stack supplies cohomology. No identity with a motive is required. |
| `worlds.lfun.card.body` · rationality and RH | Q07-003 · C05 dependency | Record the local variable and hand off global rationality and weight hypotheses to C05. No purity conclusion for arbitrary shtuka cohomology. |
| `note` · theorem summary | LI03 and LC01 | Navigation summary. The scope note reads “Compare the scoped GL(n) bijection with one-way excursion parameters. Check L-function hypotheses separately.” |

## Correspondence

[L] Laurent Lafforgue, [*Chtoucas de Drinfeld, formule des traces d’Arthur–Selberg et correspondance de Langlands*](https://arxiv.org/pdf/math/0212399#page=5), §§1.1–1.4, especially the theorem on p. 387. Take $n\ge1$, cuspidal automorphic representations of $\mathrm{GL}_n(\mathbb A_F)$ with finite-order central character and continuous irreducible rank-$n$ $\overline{\mathbb Q}_\ell$-representations of $\Gamma_F$, defined over finite extensions, unramified almost everywhere, with finite-order determinant. Both directions concern isomorphism classes. For unramified $v$, compare the characteristic polynomials $\det(1-T\sigma(\mathrm{Frob}^{geom}_v))$ and $\prod_i(1-\alpha_{v,i}T)$ for normalized Satake roots. Here $T$ stands for $q^{-s\deg v}$. C05 and CLM-0289 write $T$ for $q^{-s}$, so this local variable is $T^{\deg v}$ there. This comparison does not prove analytic continuation by itself.

## Excursions

[V] Vincent Lafforgue, [*Chtoucas pour les groupes réductifs et paramétrisation de Langlands globale*](https://arxiv.org/pdf/1209.5352#page=2), Theorems 0.1 and 11.11, equations (0.3)–(0.4). Fix split connected reductive $G$, finite level subscheme $N\subset X$, principal congruence subgroup $K_N$ and a discrete cocompact lattice $\Xi$ in $Z_G(F)\backslash Z_G(\mathbb A_F)$. Work on compactly supported cuspidal functions on $G(F)\backslash G(\mathbb A_F)/K_N\Xi$ over $\overline{\mathbb Q}_\ell$. Excursion characters are evaluated by invariant functions of tuples of parameter values. The resulting simultaneous generalized eigenspaces are Hecke-stable. Their parameters are continuous semisimple homomorphisms into the dual group defined over a finite extension, unramified outside $N$, up to dual-group conjugacy. Neither multiplicity one nor occurrence of all semisimple parameters follows from the decomposition. The nonsplit formulation [V, §12] has additional input and is outside this packet.

## Cohomology

[V, (0.8), Definitions 0.4 and 0.11, Propositions 0.28 and 9.7](https://arxiv.org/pdf/1209.5352#page=25). Use a finite set $I$ of legs off $N$ and a finite-dimensional representation $W$ of $\widehat G^I$ over a sufficiently large finite extension $E/\mathbb Q_\ell$ containing a square root of $q$. For irreducible labels bound the relative positions by the corresponding highest weights. Over a test scheme $S$ chain modifications on $X\times S$, ending at the pullback by $1_X\times\mathrm{Frob}_{q,S}$. Apply the normalized compactly supported intersection cohomology construction with truncations and take the Hecke-finite generic part. Partial Frobenius and Drinfeld’s lemma give the $\Gamma_F^I$ action on $H_{I,W}$. Creating legs, acting by Galois elements and annihilating legs yields the operators in [V, §0]. The empty-leg trivial-coefficient case recovers cuspidal functions. This construction needs no absolute Frobenius on Spec ℤ.

## Review and failure cases

| Principle | What survives |
|---|---|
| Structure | The finite-level stack of modifications has a Frobenius closing condition. |
| Symmetry | Hecke operations, partial Frobenius and dual-group conjugation have different roles. |
| Dimension | $\dim X=1$ and $\dim (X-N)^I=\lvert I\rvert$. Rank $n$ and the dimension of the shtuka stack are separate data. |
| Classification | The GL(n) classes correspond bijectively. Excursion summands use only occurring labels. |
| Realization | Satake matches unramified traces after fixing the clock and normalization. |

**Grothendieck** evaluates level structures, legs and bundle modifications on tests. **Tannakian** uses geometric Satake to convert tensor labels into sheaves. **Connes** can inspect the operator algebra acting on the cuspidal space without inferring a spectral triple. **Scholze** tracks sheaves and cohomology over the leg space, without identifying global equal-characteristic shtukas with local mixed-characteristic objects.

Reject reverse traversal of `excursion` even when `gln` is present. The reducible trivial parameter $1\oplus1$ has finite determinant but fails the irreducibility test for the rank-two inverse. A degree-two place has $T=q^{-2s}$, even for a rank-one character. On a constant-field quotient of order three, the two Frobenius choices have distinct primitive cube-root values. Inverting just one side breaks the local comparison. No other edge supplies a missing inverse.

## Published evidence

[Claim ledger](../../../data/claims/claims.jsonl) · reviewer-ready, independent review pending. See the [coverage matrix](../../COVERAGE_MATRIX.md) and [inventory](../CHART_INVENTORY.md).

| Local label | Claim | Edge | Predicate |
|---|---|---|---|
| c04-a | CLM-0260 | gln | correspondence |
| c04-b | CLM-0261 | gln | correspondence |
| c04-c | CLM-0262 | gln | local-compatibility |
| c04-d | CLM-0263 | excursion | parameterization |
| c04-e | CLM-0264 | excursion | satake-action |
| c04-f | CLM-0265 | excursion | inverse-scope |
| c04-g | CLM-0266 | shtukacoh | galois-action |
