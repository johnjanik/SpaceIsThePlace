# @atlas/core

Pure TypeScript core of the atlas over [data schema 0.1.0](../../data/schema/SCHEMA.md), per [work plan](../../docs/WORK_PLAN.md) S1 and the [design freeze](../../docs/DESIGN_FREEZE.md). No DOM, Three.js, WebXR or IWSDK imports; the compiler enforces it (`lib: ["ES2022"]`). The `./node` entry alone touches the filesystem, for Node hosts and tests.

- `types.ts` — schema 0.1.0 types.
- `data.ts` — `assembleAtlas(rawFiles)`: plain parsed objects in, `AtlasData` out; schema version checked.
- `frame.ts` — the SO(n) principle frame: `logP(n)` built exactly (odd n; integer detents are axis permutations, any n), the quasi-periodic contrast generator, the Givens schedule, legibility, visibility.
- `queries.ts` — deterministic view queries: wheel entries with display normalization and parking, scaffold floors and gutters per lane, chart profiles, constellations, route traversal. Parking always carries a reason; nothing lands silently at zero.
- `validate.ts` — the TypeScript twin of `scripts/check_data.py`.
- `test/regression.test.ts` — the accepted prototypes' self-checks, rehosted: these are the outputs the owner accepted on 20 December 2026, now the core's contract.

Build and test: `npm install && npm test` (tsc strict, then `node --test`).

Honest scope notes: alias resolution and variance-carrying hyperedge traversal (work plan S1 bullet) await their schema fields; selection and navigation state live with the hosts until S2. Both are open items under the freeze, not silent omissions.
