# Visualization checklist

[Work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [Baseline](BASELINE.md) · [E01 manifest](E01_MANIFEST.md). A passing test here never accepts a claim. The [coverage matrix](../../COVERAGE_MATRIX.md) stays authoritative for the mathematics.

| Packet | Source | Witnesses | Visible behavior | Negative test | Desktop Chromium | WebKit | iPad | Emulated headset | Quest | Reviewer | Disposition |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VI00a baseline | a84fdbf | none needed | Twelve recorded states, manifest, eight evidence gaps | Lost locators fail the manifest | recorded | not run | not run | not run | not run | open | ready for review |
| VI00b projection | r-05.md, analytify.json | 0054, 0056, 0060–0063, 0076, 0087 | Evidence card with hypotheses, sources and both statuses | 16 self-test mutations: swapped tuple, early use, reversed display, wrong witness, cycle, stale file and others | pass | n/a | n/a | n/a | n/a | open | preview |
| VI00c core and state | as above | as above | One anchor and focus in all views, exact return, links | Rename, witness removal, blocked premise, permuted roles, no inverse, bad links | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI03 E01 → E02 | analytify, CLM-0076 | 0054, 0056, 0060–0062, 0076 | Two typed steps through E_ℂ, four answers, return | Missing or blocked premise disables the steps. Accepted-only disables the offer | pass | not run | as above | pass | not run | open | ready for review |
| VI03 E01 → E03 | intmodel, CLM-0075 | 0054, 0056, 0064, 0065, 0075, 0088 | A chosen model, then the generic fiber back to E01. The choice does not come back | Setting the model aside closes E03 and nothing else | pass | not run | as above | not run | not run | open | ready for review |
| VI03 E01 → E05 | derham, [signature](VI03_SIGNATURES.md) | 0220, 0222–0224, 0058 | Plate with ℚ, F¹ and quotient. Comparison with Betti over ℂ | Setting ℚ ⊂ ℂ aside removes the comparison and keeps E05 | pass | not run | as above | pass | not run | open | preview, no live relation |
| VI03 E01 → E06 | ladic, [signature](VI03_SIGNATURES.md) | 0069, 0070, 0092 | Plate with ℚℓ, undivided, with a Galois action. Dual of the Tate module | Rank 2 gives no floor in any lens | pass | not run | portrait size emulated in Chromium | not run | not run | open | preview, no live relation |
| VI04 E02 real and complex | R04 lanes, CLM-0061, 0062 | 0056, 0061–0063, 0087 | E02 moves between floors 1 and 2 on a held ruler. E01 parks with its reason | Betti rank and E(ℝ) move no tile. A park over a value fails | pass | not run | as above | pass | not run | open | ready for review |
| VI04 table and wheel | e01-dimensions.json, e01-principles.json | 0055–0057, 0061–0067, 0070, 0082, 0087, 0090, 0222 | 14 rows with map, base, unit and claim. The wheel lists what the visible principles ask | No rank moves a tile. A zero keeps its floor. Four park reasons. Turning changes no answer. CLM-0059 stays open | pass | not run | not run | not run | not run | open | ready for review |
| VI05 twist, Worlds | twist.json, [Pilot 5](../PILOT_05.md) | 0316–0327, with 0068, 0071, 0086, 0091 | Two fixed curves, six observations, point counts and traces. Each value names its claim | 3, 5, 3 separates and reunites. Swapped order changes nothing. Singular, blocked or missing values form no group. A claim that differs from the calculation fails the build | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI05 twist, Route | as above | as above | Two rails and six stops, each with three answers and five chips. A menu keeps the prime route as default | Only the lines at 2 break off. Accepted-only breaks every line. The path ends at both ends. Return restores the prime route's step and camera | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI06 circuit, Worlds | langlands.json, [signatures and audit](VI06_SIGNATURES.md), C03 | 0078–0081, with 0070, 0072–0074, 0086, 0092, 0320–0323 and 0328–0332 | Four links over the global chart, three intake badges, one empty position, factors at 3 and 5 from the count and from the newform, the theorem apart from them | Removing E's claim while M04's stays closes that link. A wrong level, expansion or old form fails the build. Without a newform claim the count stands alone. A witness, prerequisite or binding from M04 fails the build. ℓ = p and singular primes give no factor. Accepted-only breaks all four links | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI06 circuit, Route | as above | as above | Nine steps with chips and reverse conditions, beside the prime route and the twist | Walking backwards says and draws the same. No converse link can be added. Return leads to the scaffold, the realization or the prime route's step | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI01 inclusions | inclusions.json, [signatures and proofs](VI01_SIGNATURES.md) | 0054 and 0337–0351 | Ten steps on the scaffold. Three kinds of arrow, a switch for the origin, seven examples, two overlaps and the order without repeated lines | 46 broken packets and claims fail the build, among them a reversed inclusion, a full subcategory nobody claimed, a containment cycle, a functor drawn as a boundary, a side missing from the square and an open overlap with a witness. An open question supports no other step. Accepted-only breaks every arrow and dashes every boundary that rests on a claim. The universe and the pairs keep their borders | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI02 classifier, Scaffold | classifier.json, [signatures and audit](VI02_SIGNATURES.md) | 0077, 0333–0336 and 0352–0354, with 0054, 0066–0068, 0090, 0091, 0316–0319, 0346 and 0347 | The line from E04 to E01 opens into a square with U, Spec ℚ and the pullback P. One step explains the line, five build the square, four look closer and five change one thing each. Numbers for the lift (−16, 0) and the map (4x, 8y) come from the fixture and are calculated again in the viewer | Each of the five changes breaks the step that the packet names and everything that uses its result. Equal j never closes the square. A fixture, a number or a verdict that differs fails the build. Accepted-only makes every step unavailable and calls none of them broken. Return restores the line | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |
| VI02 classifier, Route | as above | as above | The five steps as stations with their fifteen inputs, in the menu of routes | A reversed arrow reaches neither the pullback nor the square. Without a comparison one input of the square is missing. Walking backwards says and draws the same. Return leads to the prime route's step | pass | not run | portrait size emulated in Chromium | pass | not run | open | ready for review |

## Measured

Chromium with software rendering, 1400 × 820. Frame rate on real hardware is unmeasured.

| State | Draw calls | Triangles | Geometries | Textures |
|---|---:|---:|---:|---:|
| E01 selected, all offers drawn | 96 | 1176 | 55 | 43 |
| E01 → E02 | 91 | 1016 | 62 | 47 |
| E01 → E03 | 92 | 1382 | 62 | 48 |
| E01 → E05 | 93 | 978 | 59 | 45 |
| E01 → E06 | 96 | 1518 | 61 | 47 |
| Comparison, count at 5 | 49 | 3408 | 82 | 65 |
| Comparison as a route, count at 5 | 89 | 484 | 92 | 71 |
| Circuit on the global chart, factor at 5 | 68 | 8848 | 90 | 63 |
| Circuit as a route, factor at 5 | 29 | 5046 | 79 | 65 |
| Classes of E01, origin forgotten | 74 | 8144 | 99 | 72 |
| Classes of E01, maps that move O | 48 | 13710 | 116 | 79 |
| Classes of E01, the order | 54 | 5014 | 136 | 97 |
| The square, all five steps | 109 | 46576 | 117 | 73 |
| The square in numbers | 134 | 50144 | 138 | 83 |
| The square as a route | 85 | 24940 | 185 | 111 |

The two circuit rows were measured again after the newform line was added, from E01 on the scaffold and, for the route, through the chart. The line itself costs one draw call.

A change of observation takes 4 ms of script, 6 ms at worst. A step on the comparison route takes 6 ms, and 40 ms when every stop changes at once. A step of the circuit takes 4 ms, 14 ms at worst. Setting a choice aside takes 2 ms. A step between the classes of E01 takes 14 ms, 27 ms at worst. A step of the square takes 15 ms, 34 ms at worst, and 13 ms on its route, 32 ms at worst. A lens change took 3 to 5 ms on the first path. Repeated walks through every branch and every observation leave no geometry or texture behind. In the headset this was tested with the right stick, on the square and on the classes of E01.

## Open before VI02 can close

- A mathematical reviewer for the five signature rows and the four questions in [VI02_SIGNATURES.md](VI02_SIGNATURES.md), and for CLM-0333 to CLM-0336 and CLM-0352 to CLM-0354.
- An independent review of the five proposed steps before a typed application goes live on `classif`. The [draft amendment](../AMENDMENT_DRAFT_R05_APPLICATIONS.md) has to be decided first.
- WebKit, a physical iPad in both orientations, and a physical Quest.

## Open before VI01 can close

- A mathematical reviewer for the seven signature rows and the three questions in [VI01_SIGNATURES.md](VI01_SIGNATURES.md), and for CLM-0337 to CLM-0351.
- The value of the lane of forgetful depth for E01, see [the queue](../REVIEW_QUEUE.md#forgetful-depth).
- WebKit, a physical iPad in both orientations, and a physical Quest.

## Open before VI03 and VI04 can close

- A mathematical reviewer for the four signatures, the proposed park reasons and the questions listed in [VI03_SIGNATURES.md](VI03_SIGNATURES.md).
- Live relations for E01 → E05 and E01 → E06, if the signatures are approved.
- Claims for what analytification loses. Today two review notes carry it.
- LN-I02 is still evidence pending in the lane registry. LN-D04 has no selectable lane, see [the queue](../REVIEW_QUEUE.md#relative-lane).
- WebKit, a physical iPad in both orientations, and a physical Quest.

## Open before VI05 can close

- An arithmetic reviewer for CLM-0316 to CLM-0327 and for the comparison itself. The claims are one result each, so they can be accepted or refused one by one.
- WebKit, a physical iPad and a physical Quest, as above.

## Open before VI06 can close

- A mathematical reviewer for the four signature rows in [VI06_SIGNATURES.md](VI06_SIGNATURES.md).
- An arithmetic reviewer to accept the continuation (CLM-0328). Diamond–Shurman, Theorem 5.10.2, gives it.
- An arithmetic reviewer to accept the conductors and newforms (CLM-0329 to CLM-0332). They match two calculations and the table of Martin and Ono, 1997.
- The chart prints ✓1 on the Gestalt arrow although its only claim is blocked. The mark counts claims of every status, on every chart. The circuit's card says blocked. See [the queue](../REVIEW_QUEUE.md#blocked-arrows).
- WebKit, a physical iPad and a physical Quest, as above.
