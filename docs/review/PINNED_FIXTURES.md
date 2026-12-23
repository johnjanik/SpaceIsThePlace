# Pinned fixtures · where data values are hard-coded in tests

**20 December 2026 · canonicalization groundwork.** The repository's test suites pin current `data/` values as regression fixtures. Canonicalization will change some of those values legitimately. This inventory exists so that every such change lands as one commit containing: the data edit, the regenerated `data/bundle.js` (`scripts/build_bundle.py`, then `scripts/check_data.py`), the decision-log or claim entry that justifies it, and the fixture updates named below. A fixture must never be adjusted to silence a failure without the justifying entry; a failing fixture with no entry means the data change is wrong or incomplete.

Frozen-count changes (records, charts, route steps and the other counts in the first table) additionally require the dated amendment of [DESIGN_FREEZE.md](../DESIGN_FREEZE.md) §5.

## packages/atlas-core/test/regression.test.ts (`npm test` in packages/atlas-core)

| Test | Pinned values |
|---|---|
| validation: frozen counts | records 44 · principles 5 · charts 10 · chart edges 40 · route steps 9 · wheel records 10 · scaffold placed 21 · gutter 5 |
| log P generator | n=5 circulant coefficients 1.0689593321155952 and −0.6606531998388248; detents exact for n=5 and n=7 |
| golden-ratio drift | closest detent approach of P−Pᵀ stays > 0.04 on (0.5, 40] |
| Givens schedule | exactly 2 axes mix mid-click; purity at detents; legibility 1 at detent 2 |
| wheel parking | 10 entries; parked 7 at detent 0 and 4 at detent 3; A05 value 0.4 with evidence-shift alternative 0.8; vectors within unit range |
| scaffold | kinddef floors `[-4, 0, 0.6309, 1, 2, 4, 7, 8, 14, 21]` with 5 parked; Hausdorff lane places exactly `[C02]`; complex lane places exactly `[E02]`; E02 changes value between lanes; stack floors `[-4, 1, 4]` |
| charts | abelian 0 dashed; absolute 4 dashed + 2 ghosts; global 9 edges, 3 dashed, 2 identities |
| constellations | M04 has 5 dots, all registered; h1E keeps its explicit empty socket |

## packages/atlas-core/test/evidence.test.ts (same command)

The E01 → E02 walkthrough pins: `analytify` as ET09.base-change then ET03.apply-functor through the local term EC, E01 at Krull 1, E02 at complex 1 and real 2, E01 parked with state `na` in the complex and real lanes, zero accepted claims. Changing one of these values needs its claim or R05 row to change first.

## packages/atlas-web/test/integration.mjs (`npm run test:integration` after `npm run build`)

| Check | Pinned values |
|---|---|
| validation counts | records 44 · charts 10 · route steps 9 |
| scaffold | kinddef floors as above; Hausdorff lane parks 25 |
| search | "cantor" finds exactly 2 records |
| worlds | global chart: 5 worlds, M04 constellation of 5 dots; absolute chart: 5 worlds, 0 dots |
| route | step 9 title contains "Z20"; traversal diff shows exactly 5 principle chips |
| wheel | θ=0: parked 7, legibility 1; θ=3: parked 4; θ=0.5: legibility ≈ 0.647 |
| bundle budget | eager index chunk under 8 MB |
| wave-1 cards | ten rendered inspector cards pin exactly 5 principle chips each (`.chip5 .st`); the review row renders under `.chiprev`, deliberately outside that selector, so claim-count growth never breaks these |
| measurement review | F02 names its finite triple. M04 and H01 mark classifier zeros as provisional. R04 and A05 label subgroup dimensions. E01 labels demonstration breadth. |
| review layer | derived totals load and sum; H03 direct claims ≥ 5; global chart support: total 9, supported 9. Worlds panel abelian 6/6, funcfield 5/5, localarith 5/5, localgeom 2/2, globalgeom 2/2, physical 3/3, analytic 1/1, quantum 2/2 with four worlds in two disjoint pairs (lower bounds, monotone under review progress) |

## packages/atlas-web/test/walkthrough.mjs (`npm run test:walkthrough` after `npm run build`)

Real pointer, wheel and keyboard over E01 → E02: E01 on floor 1 and E02 on floor 2 in the default lens, E02 on floor 1 in the complex lens and 2 in the real lens, a ruler of 10 floors held throughout, exact restoration of lens, selection and camera, "0 of 6 claims accepted". The last value changes when a person accepts a claim.

## packages/atlas-web/test/branches.mjs (`npm run test:branches`) and test/twist.mjs (`npm run test:twist`)

Branches: E01 offers exactly `analytify`, `intmodel`, `derham`, `ladic` and the `twist` comparison, in that order. E05 and E06 have a plate, no tile and no floor in every lens. The dimension table has 14 rows, with E03 at total 2 and relative 1. M04 rests on floor 0. CLM-0059 reads as open in the wheel until it is unblocked.

Twist: #E(𝔽₅) = 8 with point counts 1, 1, 2, 2, 1 and #E′(𝔽₅) = 4 with 1, 0, 1, 1, 0, each plus the point at infinity. Traces 0 and 0 at 3, −2 and 2 at 5, no value at 2. j = 1728 for both. These are pinned four times: in `scripts/check_pilot_05.py`, in `packages/atlas-core/src/observation.ts`, on the card, and in CLM-0316 to CLM-0327, which the builder compares with the calculation. The card reads "0 of 16 cited claims accepted" until a person accepts one.

Circuit (`npm run test:circuit`): conductors 32 and 64. Newforms η(4z)²η(8z)² and η(8z)⁸/(η(4z)²η(16z)²), with a₁ to a₁₇ in CLM-0331 and CLM-0332. Coefficients 0 and 0 at 3, −2 and 2 at 5. Pinned in `scripts/check_pilot_05.py`, in the circuit packet, in `packages/atlas-core/test/circuit.test.ts` and on the card.

Route: the prime route stays the default with nine steps. The comparison path has six stops in the order over ℚ, j, over ℚ(√2), 3, 5, 2, with 2, 1, 1, 1, 2 and 2 value cards. Only the lines at 2 break off.

## packages/atlas-web/test/xr-emulated.mjs (`npm run test:xr` after `npm run build`)

Record **A05** must exist, be placed in the scaffold and be pickable (the trigger-select check aims at it through `ATLAS_APP.tilePos('A05')`); the floors list keeps length 10. The controller walkthrough needs E01, E02 and the `analytify` arc on the scaffold, the E05 plate and the `twist` comparison.

## Structural guards (not value pins, but touched by the same changes)

- `data/views/review.json` is generated by `scripts/build_review_view.py` from the claim stream; `check_data.py` fails when it is stale. Regenerate it (then the bundle) after any claims change.
- `data/views/evidence.json` is generated by `scripts/build_evidence_view.py` from the application packets, claims and lane registry; `check_data.py` fails when it is stale. The generation order after a claims change is review view, evidence view, bundle.
- `scripts/check_data.py` enforces referential integrity, raw ID uniqueness, decision-log replay, crosswalk and claim vocabularies, and `data/bundle.js` freshness; `scripts/check_data_selftest.py` must stay green and gains a case for every new validator.
- `data/views/wheel.json` and `data/views/scaffold.json` list record IDs by name; retiring or renaming an ID must update them (the validator catches omissions).
- `scripts/check_coverage.py` and `scripts/check_absolute_candidate.py` guard the intake matrix and the absolute-candidate wording per the §8 runbook.

## Retiring or minting an ID

A merge, split or retirement must update, in the same commit as its accepted decision event: `data/entities/records.json`, every chart, route, and view file naming the ID, and any fixture above that names it (currently by name: A05, C01, C02, E01, E02, M04, h1E, Z20's step, B04). `grep -rn '<ID>' data/ packages/*/test/ prototypes/` before committing; old IDs stay resolvable through the decision log's redirects, never by keeping a duplicate record.
