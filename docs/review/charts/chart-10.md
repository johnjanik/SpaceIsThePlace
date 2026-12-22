# C10 · Analytic geometric Langlands

Codex · main at 56efe6c288cf404533a5bd511e4ae8de9aae1ac2b669e733f5da3d259fa834c6 · 22 December 2026. Independent reviewer unassigned. Draft. See the [inventory](../CHART_INVENTORY.md) and [claim stream](../../../data/claims/claims.jsonl). Paths below use data/charts/analytic.json, edges by ID and worlds by key. Each named participant occurs once unless indexed.

| Local | Claim | Edge | Predicate |
|---|---|---|---|
| c10-a | CLM-0310 | efk | joint-decomposition |
| c10-b | CLM-0311 | efk | oper-parameters |
| c10-c | CLM-0312 | efk | general-spectral-correspondence |

## Scope

**efk · hilb → realopers.** [LI07](../../CLASSIFIERS_07_GEOMETRIC.md#li07), Q07-007#four-marked-points. MSC 22E57 for the analytic representation problem and 47B07 for compact operators. Use [Etingof–Frenkel–Kazhdan, the parabolic PGL₂ paper](https://arxiv.org/abs/2106.05243), §§2–3 and §5. Fix the complex projective line with ordered marks 0, t, 1, ∞ for t distinct from 0 and 1. Use their parabolic conditions and fundamental modifications away from the marks.

**hilb.** In §3 the modification at infinity identifies the two parity spaces. Use square-integrable half-densities on the stable locus, modulo almost-everywhere equality. In the §5 coordinate this is L² of half-densities on the complex projective line. Pair sections by integrating their product with the second conjugated. Use the paper’s density and kernel normalization in (5.2)–(5.5), including the degree-two change of variables. No extra uniform probability measure. ET11.integral-transform uses the modification stack at x, projection before and after modification, and the normalized kernel. The modified Hₓ extend to bounded compact self-adjoint operators on the whole Hilbert space and commute (Propositions 3.10, 3.11, 3.13). This domain does not automatically apply to the unbounded differential Hamiltonian.

**realopers.** Theorem 3.17 gives orthogonal joint eigenspaces of finite dimension. ET06.invariant-of takes a joint eigenspace to its eigenvalue function over unmarked x. A single value may lose information. In the complex four-point case the Lamé operators L−Λₙ give exactly the prescribed real-monodromy SL₂ opers (discussion after Proposition 5.14 up to (5.5)). Compare oper parameters in this fixed normalization. The reverse association selects spectral data, never a preferred vector from an eigenline without normalization. Different vectors in a line give the same data. No SN02 identification of Hilbert spaces with opers, no equivalence of categories.

The dashed chart summarizes a broader program. The block concerns extension without further hypotheses. It makes no assertion that every other case is open. The real ground field already requires a different analysis (§5.6). Neither C09 nor a sheaf kernel determines this completion. No operations or identity overlays here. Retain the five LI07 cells. Grothendieck gives the parabolic families, Tannaka the dual representation, Connes the separate operator question, categorical geometry the correspondence. Run scripts/check_chart_10.py. Hand off to R08 for further operator-domain checks.
