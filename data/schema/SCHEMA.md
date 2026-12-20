# Data schema · version 0.1.0

**Baseline:** 20 December 2026 · [Lane registry](../../docs/LANES.md) · [Data structure](../../docs/DATA_STRUCTURE.md) · [Work plan](../../docs/WORK_PLAN.md) · This directory is the single source of mathematical content for every prototype; no prototype HTML may carry mathematical data of its own. Validated by `scripts/check_data.py`. Every file carries `schemaVersion`; a breaking change bumps it and is a dated ledger event.

## Layout

    data/
      schema/SCHEMA.md          this file
      entities/records.json     canonical records (the ontology slice the prototypes use)
      entities/principles.json  the principle axes (n of SO(n), cycle order, display divisors)
      entities/lanes.json       UI dimension lanes mapped to LANES.md lane ids
      entities/sameness.json    sameness notion registry stub (DATA_STRUCTURE.md SN01-SN12)
      relations/edges.json      reified interdimensional edges with evidence cards
      charts/index.json         curated chart order (the incarnation lens family)
      charts/<chart>.json       one curated chart: worlds, edges, identities
      routes/<route>.json       one guided route with traversal diffs
      views/wheel.json          wheel view config: record list, divisors, principle-to-lane map
      views/scaffold.json       scaffold view config: placed and gutter lists, badges, panel titles

## records.json

One entry per record. `id` is the persistent register ID (route and chart content references records by `ref`). Fields:

| Field | Content |
|---|---|
| id, name, label | ID; short name; optional display label where the name is notation (h1E shows as h¹(E)) |
| kind | free-text kind per the ontology (object · scheme, classifier · stack, ghost · research proposal, ...) |
| status | registered · intake · ghost |
| panel | triptych panel: cls · base · obs |
| text, src | canonical card text; register locator (docs/... file) |
| measurements | map laneId → value; D lanes use LANES.md ids (LN-D01...), principle lanes LN-S01, LN-SY01, LN-C01, LN-R01 |
| defaultDimLane | the LANES.md default-by-kind lane for this record |
| dimPark | reason the record parks on every dimension floor (undefined, period-not-a-dimension, ghost) |
| principles | map principle → { text, rank }: the five-row card with epistemic rank words |
| principleParks | map principle → reason, where a principle value is parked |
| conjectural | map laneId → value admitted only under the evidence filter (dashed) |

Rules carried over from the registers: a missing value is parked with a reason, never zero; `conjectural` values render dashed and never merge with established ones; rank words are display text, not an enum, until LANES.md review hardens them.

## principles.json

The axes. `cycleOrder` fixes the n-cycle for log P; adding an entry is the SO(n+1) fission event of LANES.md and requires its protocol. `displayDivisor` is presentation normalization only (cross-axis distances carry no meaning); `defaultLane` names the measurement lane, with the sentinel `defaultDimLane` meaning: resolve per record.

## charts/*.json

A curated chart is an authored artifact (DATA_STRUCTURE.md: layout is semantic). `worlds` carry position, shape (ellipse · rect), role colors, cards, optional `ops` (operations drawer), optional `interior` (semantic zoom columns, `ghost` allowed), optional `ghost` and `tag`. `edges` carry endpoints, curated bezier anchors, `label`, `dashed`, `both`, `scope`, and a card with `dir`, `status`, `body`. `identities` carry constellations: `dots` map world → `{ ref, col? }` or `null` (an explicit empty socket); `edges` ride `over` a chart edge between dots `a` and `b`. Consistency rule: a chart may only draw what the graph holds; the validator enforces referential integrity, and greying rather than omission is the renderer's duty.

## routes/*.json

`nodes` (positions, labels, `ghost`, `ref` into records), `links` (a, b, label, `dashed`), and `steps`. Each step: `title`, `text`, the three traversal questions (`same`, `forgot`, `back`), exactly five `chips` of `[principle, kept|changed|lost|gained, note]`, highlight `nodes`, optional `link` index, and `refs` locators.

## Loading

Prototypes fetch each path first as `data/...` then as `../data/...` (artifact layout first, repository layout second). Opening a prototype as a bare file without a server does not load data; use any static server at the repository root, or the artifact.

## Validation contract (scripts/check_data.py)

Referential integrity: every chart edge endpoint is a world of its chart; every dot `ref` and route `ref` resolves to records.json; every view list entry resolves; every relations edge endpoint resolves. Shape: five chips per route step; principles.json cycle orders are 1..n without gaps; wheel records have, for each principle, either a usable measurement or a park reason; |value| ≤ divisor for wheel display. Exit nonzero on any failure; counts printed for the ledger.
