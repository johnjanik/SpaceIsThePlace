# C11 · Quantum geometric Langlands

Assignee OpenAI Codex · Base 2f5fdb9da1d8006d8f07e68578eca064d12fd8c8f4d6affc9c14d896b0872782 · Reviewer pending · State published · Next dependency independent review of the two scopes and R05 composition tests

Paths refer to [quantum.json](../../../data/charts/quantum.json). The ET readings below guide R05. They do not change relation types.

## Integration decision

[C08](chart-08.md#levels) fixes the shifted critical value and dual normalization. Resolve the earlier parallel-edge ambiguity by giving the two comparisons disjoint world IDs in the existing chart format. LI08 remains a local comparison in this review only. No extra geometric records, identities or overlay links are introduced.

## Three comparisons

| Principle | Global conjecture Q07-008 / LI09 | Local theorem Q07-008 / LI08 | Feigin–Frenkel theorem |
|---|---|---|---|
| Structure | Smooth complete complex curve X, simple simply laced G and dual group Ĝ, irrational shifted twist c | Formal disc, simple complex G, nondegenerate Whittaker character, irrational level | Principal W vertex algebras of a simple complex Lie algebra and its Langlands dual, irrational shifted levels |
| Symmetry | Dual root data with opposite dual twist | Whittaker equivariance and positive loops on the dual side | Exchange roots and coroots and dualize the Cartan form |
| Dimension | Curve dimension 1 stays fixed | Level labels the coefficients | Neither the level nor the lacing number measures spatial dimension |
| Classification | Twisted D-modules on the two bundle stacks | Spherical twisted Whittaker category on Gr_G and dual affine Kac–Moody modules integrable under positive loops | Principal Drinfeld–Sokolov reduction of affine vacuum algebras |
| Realization | Proposed covariant equivalence of derived categories, reverse by a proposed quasi-inverse | Covariant DG equivalence, reverse by a quasi-inverse within this local scope | Vertex algebra isomorphism with inverse on vertex algebras |

**Grothendieck.** Test families of bundles over X separately from modifications on a disc. **Tannakian.** Record the root datum including global form. SL₂ and PGL₂ have isomorphic Lie algebras but different centers, so the Lie algebra alone cannot recover the global group. **Connes.** No Hilbert norm, operator completion or spectral triple is supplied. **Scholze.** Keep the coefficient categories, local geometry and global descent requirements explicit. None of the three comparisons specifies a passage to mixed characteristic.

## Levels

Let k be an **unshifted** affine level in the convention with critical value $-h^\vee$. Normalize long roots to have squared length 2 and put $u=k+h^\vee$. Define $u^L=k^L+h^\vee_{{}^L\mathfrak g}$ with the dual normalization. The critical value is $u=0$. Use separate fields for the following outputs.

| Input | Rule | Source |
|---|---|---|
| Shifted invariant form c for global twisted D-modules | Opposite of the dual form. In LI09's simply laced normalization the scalar is $-1/c$. | [Gaitsgory, opening conventions and Conjecture 4.2](https://arxiv.org/pdf/1601.05279#page=6) |
| Shifted scalar u for principal W-algebras | $u^L=1/(m u)$ with lacing number m, hence $k^L=1/(m(k+h^\vee))-h^\vee_{{}^L\mathfrak g}$. | [Arakawa–Frenkel, introduction (1.1), §2 (2.5)](https://arxiv.org/pdf/1807.01536#page=4) and [§3.1, pp. 7–8](https://arxiv.org/pdf/1807.01536#page=7) |

The minus sign belongs to the **global target twist** here. The dual level of the local theorem in [LI08](../../CLASSIFIERS_07_DUALITIES.md#li08) follows the second row, without a sign. The W-algebra isomorphism uses the dual form itself. Arakawa–Frenkel display both signs side by side in their introduction. Their equation (2.5) records the isomorphism of Feigin and Frenkel, *Duality in W-algebras* (1991). Their module duality results concern additional data. This packet restricts to irrational parameters and principal reduction without extending to other reductions, module categories or exceptional levels.

**Critical boundary.** [Gaitsgory §6.1](https://arxiv.org/pdf/1601.05279#page=9) discusses a limiting interpretation. Substitution in a reciprocal at zero is undefined. An actual degeneration claim needs a family of categories, a special fiber, a specialization functor and the precise spectral target. No such comparison is supplied by the chart. [Non-vanishing of quantum geometric Whittaker coefficients, Conjecture 1 and following discussion](https://arxiv.org/pdf/2508.19058#page=2) also separates a quantum proposal from the classical boundary. Refer any asserted compatibility with the classical global theorem to C09.

**Local boundary.** [Campbell–Dhillon–Raskin, §1.3, (1.1), theorem following (1.2), and Proposition 3.4.5](https://arxiv.org/pdf/1907.03204#page=2) prove the local equivalence at good levels and include irrational levels. The theorem has neither bundle-stack category as an endpoint. Transport from a disc to a curve needs compatible gluing. [Gaitsgory, Conjecture 4.5](https://arxiv.org/pdf/1601.05279#page=7) formulates additional compatibilities. No path from LI08 or the W-isomorphism to a proof of LI09 is authorized.


## Occurrence audit

The name and note orient the reader. No drawers or zoom columns occur. The ET12 comparisons below have disjoint source and target types. No level alone identifies their objects.

| Occurrence | Mathematical role | Reverse reading |
|---|---|---|
| tk, tdual and qgl | Global D-module categories on the two bundle stacks. The level rule is established. The equivalence in either direction is blocked. | The scalar map is involutive. This supplies no quasi-inverse functor. |
| principal, principalDual and walg | Principal W vertex algebras. C08’s affine input and the reduction are separate from global categories. | The inverse is a vertex-algebra isomorphism. Neither endpoint is a bundle-stack category. |

## Source anchors

[Manuscript lines 974–975](../../SpaceIsThePlace.tex#L974-L975) supply Q07-008. LI09 uses 14D24 for the geometric Langlands program and 14F10 for D-modules. LI08 uses 22E57 and 17B67 for representation theory and affine algebras. The [VOA and Kac–Moody examples](../../SpaceIsThePlace.tex#L1126-L1128) at X09-001 and X09-003 are neighboring context. They do not explicitly name Feigin–Frenkel duality. The W comparison uses the chart itself and Arakawa–Frenkel, MSC 17B69 with 17B67 for the input. X09-003#principal-reduction covers the affine comparison only. R09 retains the supplemental W source for intake review. Q07-008#local-whittaker and Q07-008#global-twist keep separate scopes.

## Reproducible checks

Use c=u=√2 for the sign test with dual Coxeter number two. Both scalar transforms are involutions. Their signs differ. The executable fixture also tests double and triple bonds, missing shift, zero denominator and a deliberately reconnected solid edge. A theorem query must require a compatible endpoint pair and an applicable equivalence witness. A parameter formula cannot serve as that witness.

## Published evidence

Run python3 scripts/check_chart_11.py. Claims await independent review. Display support includes limitations.

| Local label | Claim | Edge | Predicate |
|---|---|---|---|
| c11-a | CLM-0299 | qgl | twist-transform |
| c11-b | CLM-0300 | qgl | global-equivalence |
| c11-c | CLM-0301 | walg | vertex-algebra-isomorphism |
