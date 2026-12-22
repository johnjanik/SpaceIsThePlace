# VI00a · The viewer before integration

22 December 2026 · [Work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [E01 manifest](E01_MANIFEST.md) · [Recorded state](baseline-state.json)

The unmodified viewer at `a84fdbf`, built and captured before any integration code. Chromium 158, 1400 × 820 at scale 2, software rendering. Twelve states: E01 and E02 on the default scaffold, E02 in the complex and real lanes, the `h1e` overlay on the global chart, the wheel at detents 0 to 4 with E01 selected, and the first and last steps of the prime route.

Reproduce from `packages/atlas-web` after `npm run build`:

```sh
node test/capture.mjs --set=baseline --out=captures
```

Pictures depend on the graphics driver and stay out of the repository. `baseline-state.json` holds the comparable part: revision, lane, floors, parked records and the offset from E01 to E02 in each state.

## What the walkthrough needs and the baseline lacks

| Observation | Measured | Consequence |
|---|---|---|
| Changing lane replaces every floor | Default 10 floors, complex 1, real 7. "dim 1" moves from the fourth level to the lowest | E02 cannot be seen moving from 2 to 1, because the ruler moves too |
| E01 leaves its floor without a reason | Parked eighth of 25 in the complex lane | The reader loses the curve they started from |
| The analytification link is a line only | No selection, statement, direction or evidence | The crossing cannot be followed or questioned |
| One selection, no memory | State is a lane and a record | Going back means remembering the lane by hand |
| Clicks land above what is drawn | The canvas is 820 px tall in a 782 px stage. E01 is drawn at y = 553 and answers clicks from 524 to 536 | Selecting E01 by pointer picks the floor. Fix before the walkthrough |

## Suites at the baseline

31 Python checks, atlas-core 10 of 10, Chromium integration 40 of 40 and the emulated headset 9 of 9 passed. None of them clicked a tile with a real pointer, which is why the last row went unnoticed. WebKit, a physical iPad and a physical Quest were not run here.
