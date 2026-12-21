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

## packages/atlas-web/test/xr-emulated.mjs (`npm run test:xr` after `npm run build`)

Record **A05** must exist, be placed in the scaffold and be pickable (the trigger-select check aims at it through `ATLAS_APP.tilePos('A05')`); the floors list keeps length 10.

## Structural guards (not value pins, but touched by the same changes)

- `scripts/check_data.py` enforces referential integrity, raw ID uniqueness, decision-log replay, crosswalk and claim vocabularies, and `data/bundle.js` freshness; `scripts/check_data_selftest.py` must stay green and gains a case for every new validator.
- `data/views/wheel.json` and `data/views/scaffold.json` list record IDs by name; retiring or renaming an ID must update them (the validator catches omissions).
- `scripts/check_coverage.py` and `scripts/check_absolute_candidate.py` guard the intake matrix and the absolute-candidate wording per the §8 runbook.

## Retiring or minting an ID

A merge, split or retirement must update, in the same commit as its accepted decision event: `data/entities/records.json`, every chart, route, and view file naming the ID, and any fixture above that names it (currently by name: A05, C01, C02, E01, E02, M04, h1E, Z20's step, B04). `grep -rn '<ID>' data/ packages/*/test/ prototypes/` before committing; old IDs stay resolvable through the decision log's redirects, never by keeping a duplicate record.
