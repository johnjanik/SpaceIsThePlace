# C03 · Automorphic forms

Codex · main at de994ad7d5ffec8b0de9b50ba4010960fc39d97cd1e340106d7f22e84c925792 · 22 December 2026. Independent reviewer unassigned. Draft. See the [inventory](../CHART_INVENTORY.md) and [claim stream](../../../data/claims/claims.jsonl). Paths below use data/charts/global.json, edges by ID and worlds by key. Each named participant occurs once unless indexed.

| Local | Claim | Edge | Predicate |
|---|---|---|---|
| c03-a | CLM-0302 | converse | twisted-converse |
| c03-b | CLM-0303 | shimura | newform-motive |
| c03-c | CLM-0304 | congruences | reduced-hecke-polynomial |

## Scope

**converse · lfun → auto.** Q07-002#twisted-converse, LI02 (11F11 modular forms). ET02.specialize-statement followed by a theorem implication. No inverse functor. Use [Booker v2, Theorem 1.1, equations (1.1)–(1.2)](https://arxiv.org/abs/1703.01834v2) for k ≥ 2. Fix N and character ξ of parity k. Require complex λₙ = O(√n), the Euler product with denominators 1−λₚT+ξ(p)T² and λₚ = ξ(p) conjugate(λₚ) away from N. For **every** primitive χ of conductor q coprime to N, complete the twist with Γℂ(s+(k−1)/2). Require meromorphic continuation and reflection against the conjugate at 1−s with multiplier εχ(Nq²)^(1/2−s). The untwisted completion times a nonzero polynomial must be entire of finite order. Then the normalized coefficients are λₙ n^((k−1)/2). Weight one admits another branch. Removing twists disables this application regardless of alternative converse theorems.

**shimura · auto → mot.** Q06-003#modular-curve, LC03 (14G35, 11G18). [Scholl, §§1.2.1–4](https://www.dpmms.cam.ac.uk/~ajs1005/preprints/mf.pdf) constructs a rational Chow projector for parabolic cohomology. For a normalized newform of weight w ≥ 3 and level N ≥ 3 take its Hecke summand modulo homological equivalence over a suitable coefficient field. ET07 has no dedicated projector subtype. Keep this occurrence in review prose. The reverse traversal to forms is navigation. The general motivic dictionary remains open.

**congruences · auto → gal.** Q07-002#hecke-polynomial, LI02 (11F80 Galois representations). ET06.realization-value followed by ET06.invariant-of. Scholl 1.2.4(i) gives X²−aₚX+χ(p)p^(w−1) for geometric Frobenius at p away from Nℓ. Reduce in a common coefficient ring at a prime above ℓ. Equal weights, character and congruent aₚ give equal reduced polynomials there (SN12). No lattice or extension recovery. Do not silently reverse the arithmetic convention on M04.

## Existing occurrences

- explicit 0080/0117, hasseweil 0081/0118 and etale 0078/0115 are forward observations on h1e/m04 respectively. modularity 0079/0116 records scoped transfers. See [Pilot 5](../PILOT_05.md) and [Pilot 6](../PILOT_06.md). Preserve the empty h1E socket and missing elliptic dynamical dot. No new claim applies by default to either identity.
- flow 0119 and 0124–35 retain oriented transport and its individual tests. gestalt 0187 remains blocked for C13. Do not propagate a result backwards via equal L-values.
- worlds.auto.ops functoriality is a program, worlds.lfun.ops convolution an ordered pair of inputs, worlds.gal.ops Schur functors characteristic-zero tensor operations. These labels illustrate operations and supply no transfer certificate. The three mot and four gal interior columns are navigation, including ghost MM. Crystalline comparison requires its own good-reduction hypotheses.
- Keep the five principle cells unchanged. Grothendieck supplies the modular family, Tannakian comparison needs a fiber functor, Connes trace comparisons stay in C02, and categorical geometry supplies no converse theorem. Run scripts/check_chart_03.py. C13 consumes these restrictions.
