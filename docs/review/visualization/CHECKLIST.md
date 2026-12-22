# Visualization checklist

[Work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [Baseline](BASELINE.md) · [E01 manifest](E01_MANIFEST.md). A passing test here never accepts a claim. The [coverage matrix](../../COVERAGE_MATRIX.md) stays authoritative for the mathematics.

| Packet | Source | Witnesses | Visible behavior | Negative test | Desktop Chromium | WebKit | iPad | Emulated headset | Quest | Reviewer | Disposition |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VI00a baseline | a84fdbf | none needed | Twelve recorded states, manifest, eight evidence gaps | Lost locators fail the manifest | recorded | not run | not run | not run | not run | open | ready for review |
| VI00b projection | r-05.md, analytify.json | 0054, 0056, 0060–0063, 0076, 0087 | Evidence card with hypotheses, sources and both statuses | 16 self-test mutations: swapped tuple, early use, reversed display, wrong witness, cycle, stale file and others | pass | n/a | n/a | n/a | n/a | open | preview |
| VI00c core and state | as above | as above | One anchor and focus in all views, exact return, links | Rename, witness removal, blocked premise, permuted roles, no inverse, bad links | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI03 E01 → E02 | analytify, CLM-0076 | 0054, 0056, 0060–0062, 0076 | Two typed steps through E_ℂ, four answers, return | Missing or blocked premise disables the steps. Accepted-only disables the offer | pass | not run | as above | pass | not run | open | one of four branches |
| VI04 E02 real and complex | R04 lanes, CLM-0061, 0062 | 0056, 0061–0063, 0087 | E02 moves between floors 1 and 2 on a held ruler. E01 parks with its reason | Betti rank and E(ℝ) move no tile. A park over a value fails | pass | not run | as above | pass | not run | open | E03 to E06 pending |

## Measured on the walkthrough

Chromium with software rendering, 1400 × 820. Frame rate on real hardware is unmeasured.

| State | Draw calls | Triangles | Geometries | Textures |
|---|---:|---:|---:|---:|
| E01 selected | 81 | 580 | 46 | 37 |
| Crossing open, real | 91 | 1016 | 53 | 41 |
| Crossing open, complex | 90 | 954 | 51 | 42 |

A lens change or a selection takes 3 to 5 ms of script. Eight repeated walks leave no geometry or texture behind.

## Open before VI03 and VI04 can close

- A mathematical reviewer for the `analytify` signature and for the three proposed park reasons.
- Claims for what analytification loses. Today two review notes carry it.
- LN-I02 is still evidence pending in the lane registry.
- Branches E01 → E03, E05 and E06, the readings of E03 to E06, and the wheel's part of VI04.
- WebKit, a physical iPad in both orientations, and a physical Quest.
