# Design freeze · 20 December 2026

**Status:** frozen on merge of this document, by the owner's sign-off. · [Work plan](WORK_PLAN.md) · [Lane registry](LANES.md) · [Data structure](DATA_STRUCTURE.md) · [Schema](../data/schema/SCHEMA.md) · [Principles, lenses and shadows](../principles_lenses_shadows.md) · [Lessons learned](../LESSONS_LEARNED.md)

What is frozen: the presentation grammar, the interaction conventions, the data architecture and schema 0.1.0, as exercised end to end by the four accepted prototypes and the cockpit. What is not frozen: the technology stack (Part 3 of the work plan begins from this baseline with the S0 spike), the mathematical content itself (review continues under the matrix), and the items explicitly assigned to later phases in section 4. After this date, a design change is a dated amendment under the protocol of section 5, never a silent edit.

## 1. The work plan's open decisions, resolved

| Open decision (work plan) | Resolution | Recorded in |
|---|---|---|
| Precise lens rotation metaphor | One jog wheel drives the one-parameter subgroup exp(θ·log P) of SO(n), P the n-cycle on the principle axes; integer detents are exact axis permutations and are the only reading positions; mid-rotation frames are identity-preserving transition, never evidence. The original generator P − Pᵀ is kept in the demo as the quasi-periodic contrast. n is data (principles.json); SO(n+1) is a fission event under the lane registry's protocol. | [LANES.md](LANES.md) · wheel prototype |
| Panel layout | Four panels on screen together, one per conceptual direction: Ontology (dimension scaffold), Principles (lens wheel and record card), Realizations (curated world charts with constellations), Relations (routes with traversal diffs). Shared frame is the default, stagger a toggle. One selection, keyed by persistent record ID, is shared across all panels. The triptych survives as the coarse zoom of the shadow axis; the shadow registry is a fixed curated hierarchy (panel → world → category-with-coefficients). | cockpit and panel prototypes · design discussion 2026-12-20 |
| Default dimension lane | Kind defaults per the lane registry's table (manifolds real, schemes Krull, stacks stack, metric records Hausdorff, operator records spectral), with every lane independently selectable; floor spacing is rank by default with metric as a toggle; missing values park in labeled gutters, never at zero. | [LANES.md](LANES.md) §4 · scaffold prototype |
| Generated math typography; asset and source licensing | Open; assigned to S5 in the stack phase. Prototypes use system fonts deliberately. Citation locators and the partner-link separation are already fixed ([LANES.md](LANES.md) §2): canonical identifiers in data, commerce in the presentation layer only. | section 4 |
| Pinned package compatibility; real Quest and iPad availability | Open; this is the S0 spike, unchanged from the work plan. All prototype inputs are already expressed as the four semantic commands (orbit/pan, zoom, lens, select) that the device adapters will map. | section 4 |
| Exact Lean theorem scope | Open; the L0 feasibility audit of the work plan, conditional track. The data layer reserves its place: dual citation with pinned Mathlib locators, and the Mathlib instance-projection grounding of the structure lane. | section 4 |
| Expanded or unifying mathematical language | No change: the four languages (Grothendieck, Tannakian, Connes, Scholze) remain first-class and excluded from the principle axes by type; Tannakian formalism lives in the language channel, not as a world self-loop. | [LANES.md](LANES.md) · [world map calibration](DATA_STRUCTURE.md) |

## 2. The frozen grammar

- **Four idioms**, each prototyped and accepted: scaffold (floors by typed dimension, triptych panels, interdimensional edges, circuit badges, crown as thematic banner), wheel (3-of-n principle frame with detents, visibility bars, frame matrix, parking shelf), chart (curated world diagrams per incarnation with reified edges, operations drawers, interiors on demand, constellations with intake-pending and empty-socket states), route (stepped tours whose every step answers what stayed the same, what was forgotten, what choice goes back, with five principle chips).
- **Epistemic marks, everywhere and uniformly**: solid established, dashed conjectural, scope chips for theorems with declared scope, ghosts for conjectural identities (dashed borders, ghost anchors, the MM column), gutters with reasons for undefined, unknown, N/A and not-yet-reviewed, all distinct; evidence filter admits conjectural values as dashed extensions that never merge with established ones; three epistemic ranks of coordinates (theorem-valued, graph-derived with release stamps, curated ordinal) displayed distinctly. No theorem from adjacency, from a cluster, or from an absence of observed merging.
- **Interaction**: four semantic commands only. Orbit or pan by drag; zoom by plain scroll and pinch (never a mathematical change); lens by dial, Ctrl/Cmd+scroll, the Apple rotate gesture, bracket keys, or the view's own lens control (lane selector, incarnation selector); select by click. Camera motion and mathematical layer changes are permanently distinct. XR adapters map controllers onto the same four commands.
- **Honesty mechanics**: traversal diffs on every edge crossing; projection collisions exactly under lenses that fail essential injectivity on the displayed class, and a faithful lens can still collide (amendment 2026-12-20); lenses declare what they forget; charts are hand-authored, graph-checked data; a successful crown tour exposes the gap by name.

## 3. The frozen data architecture

Authoritative layer: the typed reified graph ([DATA_STRUCTURE.md](DATA_STRUCTURE.md)); partitions (union-find) only as derived, witness-bearing, per-release indexes over registered sameness notions; Mathlib indexed, never partitioned. Content layer: schema 0.1.0 ([SCHEMA.md](../data/schema/SCHEMA.md)): the data/ directory is the single source for every view, validated by `scripts/check_data.py`, with `data/bundle.js` as the generated offline fallback (regenerate with `scripts/build_bundle.py` after any data edit; the validator fails when stale). Prototype HTML carries no mathematics. **Authoring workflow for every new object, chart or tour from now on:** add records, chart or route files to data/, rebuild the bundle, pass the validator, review the rendered result; no new UI unless a genuinely new idiom is needed, which would itself be an amendment.

## 4. Open items, assigned

| Item | Phase |
|---|---|
| S0 compatibility spike (IWSDK 1.1.0 pin, Vite, lockfile, emulator and fallback) | Stack, first step, per the work plan |
| atlas-core from schema 0.1.0; prototypes retired to regression baselines (their self-check functions become core test fixtures) | Stack, S1 |
| Cockpit production refinements: one global wheel across panels, stagger offsets, embedded panels without sidebars, the matrix wall as the Principles panel's resting face | Stack, S2 |
| Math typography; asset and source licensing | Stack, S5 |
| Point and Representation Lens (the Q05 probe registry as a lens; probe field per world in a schema 0.2) | Content and schema amendment, after Q-series review |
| Lane invariance field in LANES.md (coarsest sameness notion each lane descends to) | Open edit tracked in [DATA_STRUCTURE.md](DATA_STRUCTURE.md) §5 |
| Lean L0 feasibility audit; Mathlib instance-projection grounding of LN-S01 | Conditional track, per the work plan |
| Review of draft content produced by the prototypes (chart cards, LANES fixture values, route steps) | Ongoing under the coverage matrix; draft marks stand until human sign-off |

## 5. Amendment protocol

A change to anything in sections 1 to 3 is a dated entry appended to this document, naming what changed, why, and the evidence, with the deciding discussion or prototype linked. Three changes have their own standing protocols and are recorded here by reference when they occur: principle fission or fusion (SO(n±1)) under [LANES.md](LANES.md) §1; a schemaVersion bump under [SCHEMA.md](../data/schema/SCHEMA.md); a new or merged sameness notion under [DATA_STRUCTURE.md](DATA_STRUCTURE.md). The visual unity of the atlas never implies a mathematical equivalence that has yet to be established; no amendment may weaken that sentence.

## Amendments

**24 December 2026 · A square and what breaks it (visualization plan VI02).** Requested by the owner and effective on merge. No mathematics is accepted by it. What changed in the presentation:

- *A line that can be opened.* The line between E04 and E01 is lighter than the other red lines when one of its ends is selected. Selecting it opens the square behind it. Return brings the line back as it was.
- *Two colors for two ways.* The way from E over Spec ℚ to E04 is blue, and the way over U is teal. The origins are white. Both ways end at the point of E04 that belongs to E. The two maps from P and the comparison α are gray, and the step that builds one of them lights it.
- *A 2-cell with a word.* The double arrow in the middle says that the two ways agree. On the steps Pullback and Comparison it belongs to P, is gray and carries φ. When the square of E is drawn, it is white, and the word beside it says how much follows: “commutes” or “cartesian”.
- *What comes later is empty.* A family that no step has built yet is a dashed frame. An arrow that waits for a missing result is dotted.
- *A change breaks one step.* Red is only for the step that a change breaks. Its reason stands under the title. A step without accepted evidence is gray and says “unavailable”, so nobody can take a missing signature for an error.
- *A key that follows the picture.* The line below the picture explains only the colors and signs that this picture uses. The card says in words what the right angles and the double arrow mean, because they belong to no single arrow.
- *Stations with inputs.* The Route view shows the five steps as cards with a wire for each of their fifteen inputs. A wire from a broken step ends after a short way.

The four views, four semantic commands, floors, detents, routes and all counts are unchanged. Evidence: [signatures and audit](review/visualization/VI02_SIGNATURES.md), [checklist](review/visualization/CHECKLIST.md), `test/square.mjs`, `test/square.test.ts`, `scripts/check_square.py`.

**24 December 2026 · Three arrows for three relations (visualization plan VI01).** Requested by the owner and effective on merge. No mathematics is accepted by it. What changed in the presentation:

- *A picture in place of the scaffold.* From E01 the classes of the curve open where the floors stand. Return brings the floors back as they were. Worlds, Route and Wheel have no place for this picture, so changing the view closes it.
- *Three arrows.* A dotted line with ∈ is membership. The open side of the sign faces the class. A thin arrow with a hook is an inclusion of classes. A double arrow is the functor that forgets the origin. Only the double arrow changes the object. A line in the picture and one in the card say what each mark means, and the path in words names the kind of every arrow.
- *A switch for the origin.* The card and the stage have one switch, “O is marked” and “O is forgotten”. Between the first two steps, and between the two steps about maps, it leads to the other one. From every later step it leads to the first. Used again there, it leads back to the step it came from.
- *Regions only for properties of one universe.* The curves with an origin stand outside of the nested regions, because a functor gives no boundary. Along the inclusions the dot of the curve stays where it is and the frame around it grows.
- *An open overlap.* Where nobody has decided whether two classes meet, the common region is hatched and has a question mark. No example is drawn into it.
- *An order without repeated lines.* The last step draws the same classes as a diagram. A line that follows from two others is left out, and each line has an example that lies only in the larger class.

The four views, four semantic commands, floors, detents, routes and all counts are unchanged. Evidence: [signatures and proofs](review/visualization/VI01_SIGNATURES.md), [checklist](review/visualization/CHECKLIST.md), `test/inclusions.mjs`, `test/inclusions.test.ts`, `scripts/check_inclusions.py`.

**23 December 2026 · Both sides of a factor (visualization plan VI06, second part).** Requested by the owner and effective on merge. No mathematics is accepted by it. What changed in the presentation:

- *Two columns for two routes.* At 3 and 5 the card shows the number from the point count beside the coefficient of the newform. Each has its own claim, and each can be unavailable without the other. A line on the stage repeats both.
- *The newforms by name.* The modularity step lists the level, the eta quotient and the first coefficients for both worked curves.

The nine steps, the four links and all else in the entry below are unchanged. Evidence: [signatures and answers](review/visualization/VI06_SIGNATURES.md), [Pilot 5](review/PILOT_05.md#conductors-and-newforms-of-the-two-curves), `scripts/newforms.py`, `test/circuit.test.ts`.

**23 December 2026 · One identity followed through a chart (visualization plan VI06).** Requested by the owner and effective on merge. No mathematics is accepted by it. What changed in the presentation:

- *A circuit in place.* From E01, or from E06, h¹(E), f_E or L(E,s), the global chart opens with four links lying over it. The route through the newform is solid and numbered 1 to 3, the direct route is dashed. The other arrows fade. The chart and identity a reader had chosen come back afterwards.
- *Support by identity.* A link counts only claims about E. The card names the claim about M04 on the same arrow and says that it does not count.
- *An empty position that answers.* The dynamical position stays a dashed ring without a line. Picking it says what is missing. This also works on the plain chart.
- *One factor before the theorem.* Two steps work out the Euler factors of the two VI05 curves at 3 and 5, with the Frobenius convention. A later step states the theorem for all primes. The card says which part was calculated.
- *A second route.* The same nine steps can be walked in Route, from the same menu. Each has the three traversal answers and five chips. The empty position has one question, "What would fill it?", and its chips say none.
- *Return names its destination.* A comparison can be opened from another one. Return goes back one place at a time and says where it leads.

The four views, four semantic commands, floors, detents, the nine steps of the prime route and all counts are unchanged. Evidence: [signatures and audit](review/visualization/VI06_SIGNATURES.md), [checklist](review/visualization/CHECKLIST.md), `test/circuit.mjs`, `test/circuit.test.ts`.

**22 December 2026 · A comparison as a path in the Route view (second part of visualization plan VI05).** Requested by the owner and effective on merge. No mathematics is accepted by it. What changed in the presentation:

- *Route menu.* The Route view has a menu. The prime route is first and stays the default. Comparisons are listed after it as previews and disappear with the preview switch.
- *Two rails.* The two curves run the length of the path and never meet. Each observation is a stop where both drop to their value between the rails: one card for a shared value, two for different ones, and a line that breaks off where there is none. Every drop starts at a rail, so no stop looks like the input of the next.
- *The same card grammar.* Each stop answers the three traversal questions with five chips. Where nothing was measured, every chip says lost.
- *One comparison, two hosts.* Worlds and Route share the observation, and one button moves between them. The path has two ends, while the choices on the board wrap around. Leaving both views closes the comparison. This replaces the sentence "Leaving Worlds closes the board" below.
- *Claims on the card.* Each value names the claim that states it.

The four views, four semantic commands, floors, detents, the nine steps of the prime route and all counts are unchanged. Return to the prime route restores its step, card and camera. Evidence: [checklist](review/visualization/CHECKLIST.md), `test/twist.mjs`, `test/evidence.test.ts`.

**22 December 2026 · Spaces beside the ruler, supplied choices and the two-curve comparison (visualization plan VI03 and VI04, first part of VI05).** Requested by the owner and effective on merge. No mathematics is accepted by it. What changed in the presentation:

- *Plates.* A vector space such as E05 or E06 has no floor, so it gets no tile. It is a plate beside the ruler, with an amber cell for F¹, a hollow cell for the quotient and a green loop for a Galois action. Its dimension or rank is printed hollow and never moves a tile.
- *Several paths per crossing.* E03 is drawn with the choice going up and the generic fiber coming back. A dashed violet line is a comparison map.
- *Choices you supply.* ℚ ⊂ ℂ and a model over ℤ can be set aside. Whatever needs the choice closes or disappears, with the reason, and nothing else does. The link carries the setting.
- *Questions in the wheel.* At a detent the card lists what the three visible principles ask of the selected record. Between detents it reads nothing. Turning the wheel changes no answer.
- *Comparison board.* Inside Worlds, two example curves stay on the left while one observation sends both to values on the right. Equal values meet, different ones separate, and an absent value stops short, hollow. One curve is solid and the other dashed, so colour is never the only sign. The bracket keys and the right stick step the observation. Leaving Worlds closes the board.

The four views, four semantic commands, floors, detents and all counts are unchanged. Tiles now land exactly on their floor. Return and Forward reopen the last observation. Evidence: [signatures](review/visualization/VI03_SIGNATURES.md), [checklist](review/visualization/CHECKLIST.md), `test/branches.mjs`, `test/twist.mjs`, `test/evidence.test.ts`.

**22 December 2026 · Following a crossing (visualization plan VI00, first VI03/VI04 path).** Requested by the owner for the [E01 → E02 walkthrough](VISUALIZATION_INTEGRATION_WORK_PLAN.md) and effective on merge. No mathematics is accepted by it. What changed in the presentation:

- *One selection with an anchor and a focus.* Following a proposed application moves the focus and keeps the anchor. A blue ring marks the anchor, a white ring and outline the focus.
- *Return.* A button, the `b` key, controller B and browser Back restore the lens, selection and camera exactly as they were left. The address bar carries the same state as a link. Return is navigation and is labelled as such.
- *A held ruler.* While a crossing is open the scaffold keeps the floors the reader left from and fades the ones the current lens does not use, so a tile can be seen to move. Outside a crossing a lens change still replaces the floors.
- *An end without a floor steps off beside its former floor* with its reason, instead of joining the gutter. Everything unrelated fades.
- *The crossing card* states type, direction, scope, source and both statuses first, then the four traversal answers, the readings side by side and the evidence. It is marked preview until a named reviewer signs the application. Two switches hide proposals or count accepted claims only.
- *Headset.* On the scaffold the right stick steps the dimension lane. Pointing at the blue arc follows it.

The four views, four semantic commands, floors, detents and all counts are unchanged. Corrections made on the way: the canvas now fits its stage so picks match the drawing, floor labels are no longer cut by neighbouring slabs, and a narrow stage moves the model back until its width fits. Evidence: [baseline](review/visualization/BASELINE.md), [checklist](review/visualization/CHECKLIST.md), `test/walkthrough.mjs`, `test/evidence.test.ts`.

**21 December 2026 · Content wave 1: the pilot locators register.** Under the §3 authoring workflow (no grammar change): ten records registered from the eight pilot packets' register rows — B01, B02 (classifiers), E05, M06, M09 (manifestation records), M01, M02, M03 (the sign-motive source chain), H03, H04 (Spin(7) pair) — with M01, M02, M03, H03, H04 placed on the scaffold and B01, B02 in the gutter. Record count 34 → 44; kinddef floors gain 8 and 21; every pinned fixture updated per [PINNED_FIXTURES.md](review/PINNED_FIXTURES.md) and the pilot matrices regenerated. Alongside: @atlas/core now accepts the whole 0.1.x schema family (the 0.1.1 stamp bump of the pilot-8 commit briefly broke the app boot, caught by the core regression and web suites; `check_data.py` now guards the stamp family at data level). Identity log untouched beyond the accepted DEC-0000 baseline; claims for the new records arrive with later review batches, so their pilot-matrix cells read "claims pending".


**20 December 2026 · Sameness properties recorded separately (canonicalization plan §2).** What changed: the honesty mechanic in section 2 formerly read "projection collisions only under non-faithful lenses"; collisions are governed by essential injectivity, not faithfulness, and the five functor properties (faithful, full, essentially injective, essentially surjective, conservative) are now recorded as separate witnessed claims per edge, each with its own domain and status ([DATA_STRUCTURE.md](DATA_STRUCTURE.md) §3 and Gate DS5; [LANES.md](LANES.md) notes on LN-S01 and LN-R02; claim predicate vocabulary in [SCHEMA.md](../data/schema/SCHEMA.md)). Why: faithfulness neither forbids object collisions nor follows from their absence; the permanent counterexamples are the forgetful functor Rep_ℚ(C₂) → Vect_ℚ (faithful, merges unit and sign: MA24) and B(G) → pt (merges nothing, not faithful). Evidence and decision: [docs/review/AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md](review/AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md), accepted by the project owner on 20 December 2026. SN12 is unchanged; displayed orderings of lens strength are editorial and say so.
