# C09 · Geometric Langlands

Codex · main at 6825095bd7eaa39502ab792f782b5c0b80b069d8d29a746b1554ff587a24224a · 22 December 2026. Independent reviewer unassigned. Draft. See the [inventory](../CHART_INVENTORY.md) and [claim stream](../../../data/claims/claims.jsonl). Paths below use data/charts/globalgeom.json, edges by ID and worlds by key. Each named participant occurs once unless indexed.

| Local | Claim | Edge | Predicate |
|---|---|---|---|
| c09-a | CLM-0305 | gle | dg-equivalence |
| c09-b | CLM-0306 | eigen | canonical-eigenobject |

## Scope

**gle · dmod → locsys.** Q07-006#de-rham, Q06-009#half-twist and Q06-010#nilpotent. [LI06](../../CLASSIFIERS_07_GEOMETRIC.md#li06), LC09–10. MSC 14F10 for D-modules, 14D24 for the geometric Langlands program, 14A30 for derived geometry. Use [Gaitsgory–Raskin I v3](https://arxiv.org/abs/2405.03599v3), construction and Conjecture 1.6.7, with [V v3](https://arxiv.org/abs/2409.09856v3), §0.1, equation (0.1) and proof. Part I alone states the target. Part V establishes the equivalence. Source revisions checked 22 December 2026.

Fix a smooth connected projective complex curve X and connected reductive G, unramified, with the half-twist convention of I. ET03.functor sends objects and maps covariantly by L_G from half-twisted D-modules on Bun_G to IndCoh with nilpotent singular support on the derived de Rham stack of dual-group local systems. The reverse uses a quasi-inverse up to coherent equivalence, never a pointwise inverse of stacks. Do not assign SN09 automatically to this DG equivalence. Changing support, allowing ramification or switching coefficients requires a separate statement.

**eigen · locsys → dmod.** I §6.1.1, using V. For an irreducible σ (no proper parabolic reduction), take the Hecke fiber via QCoh acting on Vect by evaluation at σ. The equivalence identifies this category with Vect. Choose the line shifted by −dim Bun_G + dim Bun_{N,ρ(ω_X)} as in I and forget the eigenstructure to obtain Fσ. ET03.apply-functor applies to the inverse on this fiber, then ET03.forget-structure. A spectral point itself is no IndCoh input. No claim of perversity or automatic extension to reducibles.

**worlds.dmod.ops[0].** Q06-008#hecke-span, LC08 (14D23 stacks). Fix x in X and a dual-group representation V. ET11.hecke-correspondence has middle stack of two bundles identified off x, legs to source and modified bundle. Use the normalized Satake kernel of V for the pull–tensor–push transform. Compare H_{V,x}(Fσ) with Fσ tensored with V(σ) at x, compatibly in x and with tensor products. As in [LC06](../../CLASSIFIERS_06_GEOMETRY.md#lc06) and [LC07](../../CLASSIFIERS_06_GEOMETRY.md#lc07), the standard representation of GLₙ belongs to the modified bundles that are subsheaves of colength one. Exchanging the two legs or taking overbundles gives the dual representation. This tests an eigencondition, not an inverse to gle.

Both world cards fix the above categories. No identity dots. Preserve all five [LI06](../../CLASSIFIERS_07_GEOMETRIC.md#li06) cells. Grothendieck supplies families, Tannaka the dual representation variable, Connes operator domains require C10, categorical geometry retains the derived enhancement. C12 supplies no proof. Run scripts/check_chart_09.py before passing the Hecke vocabulary to C10.
