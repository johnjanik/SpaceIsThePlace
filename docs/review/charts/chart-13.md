# C13 · Absolute comparisons

Codex · main at ed7da3312bb7ef9220e4675c6c3694fedf34c1751332d91b583d21b83604a542 · 22 December 2026. Independent review pending. [Pilot 8](../PILOT_08.md), [arithmetic](../../ARITHMETIC.md), [C02](chart-02.md), [C03](chart-03.md), [C07](chart-07.md). No change to the established chart support sets. Numbers denote CLM IDs.

## Models

**0313 · DG11** (O14-011#dg11, MSC 14A23 and 14M25). Work in pointed commutative monoids with absorbing zero, identity and maps preserving both. The initial monoid B = {0,1} has just one prime ideal {0}. Its contracted monoid algebra ℤ[B]/([0]) has sole surviving basis vector [1], the unit, so its spectrum is Spec ℤ. ET03.apply-functor on affines, covariant between spectra by reversing twice. This proves the base computation without any universal assertion about absolute geometry. Compare [DG09 and DG11](../../OBJECTS_14_ABSOLUTE.md#dg11) and [Lorscheid §§1.3 and 1.6](https://arxiv.org/abs/1103.1745) for the monoid convention.

**0314 · DG11 boundary** (14A23, 13F35). On the free pointed monoid in one variable the extension is ℤ[t]. The scheme automorphism t ↦ t+1 has no monoid lift since a monomial cannot map to a sum. In [DG17](../../OBJECTS_14_ABSOLUTE.md#dg17), [Borger §1](https://arxiv.org/abs/0906.3146), a torsion-free affine Λ-model instead carries commuting Frobenius lifts. For ψₚ(t)=tᵖ the same translation fails to commute already at 2. This second test compares models. It gives neither an equivalence nor an impossibility of comparing them. DG17 stays a review locator, not a second record or an alias.

## Chart audit

Paths are edges by ID in data/charts/absolute.json except the last row. Each named role is used once per occurrence. No identity overlays or operations. Preserve the five principle cells. The f1 card uses 0313–14, autoQ and dynA use 0181–82, and the two ghost worlds use 0173–74.

| Traversal | Scope and evidence | Inference boundary |
|---|---|---|
| gl1flow · autoQ → dynA | 0181 ET08.morphism action of A04 on A05. 0182 ET06.measurement at a marked prime after quotient by A06. | The positive log period is log p on A07. No such periodicity on the unquotiented scaling orbit of A05. |
| toGestalt · dynA → gestalt | 0183 asks for a projection **from** MA10. | Navigation reverses the desired direction. No ET03 functor supplied. |
| gestaltSh · gestalt → shtukaZ | 0184 asks for a coefficient construction on A12. | ET07 lacks defined inputs and a construction. |
| f1Sh · f1 → shtukaZ | 0185 requires a base map for ET09. | Neither integral extension nor a lift on ℤ[t] supplies it. |
| periods · dynA → shtukaZ | 0186 records missing untilt, integral bundle and meromorphic Frobenius. | Established statement about missing data. No ET12 comparison or nonexistence theorem. |
| global.json · gestalt | 0187 asks for a common source after C03. The motivic shadow of MA10 is the local one of MA17. The motives over ℚ, where this arrow starts, enter MA10 as coefficients. | No ET11 span with verified projections. No reconstruction from matching local factors. |

## Route and coefficient deletion

For data/routes/prime-to-adele.json, link indices differ from step indices. Step 0 starts at A02. Links 0–1 pass to units with the idèle topology and quotient by ℚ×. Links 2–3 restart at A02, retain zeros in A05 and divide by finite units. Links 4–5 mark the p-zero orbit and take its period. Link 6 needs M05, a return convention and inertia treatment. The orbit is the base A08. A10 is the coefficient system. Steps 0–8 use 0175–79, 0121–23 and 0180 respectively. Links 7–9 compare A10 to Z20, DG11 to A12 and Z20 to A12. They remain dashed, including the last two links beyond the traversed steps. Z20 lives over an algebraically closed field, where every unramified line with a unit return is isomorphic to the unit line. A comparison that keeps the return of A10 at 3 needs a perfectoid field without 𝔽₉ or descent data to such a field, as [MA07](../../OBJECTS_22_SHTUKAS.md#ma07) asks.

At p=3 the unramified sign of ℚ(i)/ℚ with coefficients in ℚ₅ returns −1 for arithmetic Frobenius, the unit returns +1. Both have period log 3. Remove the line and the period still exists, with no determined return. This is an SN12 collision for the period observation. Neither a sign nor its inverse detects orientation. Keep the nonquadratic orientation test in scripts/check_absolute_candidate.py. The C02 semilocal trace and C07 semisimple comparison do not fill the missing arrows.

## Requirements on MA10 and A12

All six Q11 components use their existing #ma10 crosswalk. Retain 0173–74, 0183–85 and 0187 as blocked conjectures. Each row is a required witness, not an existence claim.

| Slot | Checks and missing global input |
|---|---|
| Q11-001 | AC01/12. Give a site, test objects, morphisms, localizations and descent. |
| Q11-002 | AC02/03. Glue integral, analytic and period sheaves with leg comparisons. |
| Q11-003 | AC04. Orient the return and specify lifts including ramification and infinity. |
| Q11-004 | AC05–07. Construct a tensor source and compatible realizations on morphisms. |
| Q11-005 | AC08–09. Supply integral lattices, norms and a degree law under changes of basis. |
| Q11-006 | AC10–11. Specify a cotangent theory with functorial local comparisons. |

Grothendieck requires the first two rows for families. Tannaka needs a fiber functor with a specified domain. Connes supplies an action and a trace question. Scholze’s local description requires actual modifications. Keep each reading conditional on its own data. Run scripts/check_chart_13.py, scripts/check_pilot_08.py and scripts/check_absolute_candidate.py. R08 inherits all six blockers.
