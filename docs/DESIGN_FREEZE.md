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

**20 December 2026 · Sameness properties recorded separately (canonicalization plan §2).** What changed: the honesty mechanic in section 2 formerly read "projection collisions only under non-faithful lenses"; collisions are governed by essential injectivity, not faithfulness, and the five functor properties (faithful, full, essentially injective, essentially surjective, conservative) are now recorded as separate witnessed claims per edge, each with its own domain and status ([DATA_STRUCTURE.md](DATA_STRUCTURE.md) §3 and Gate DS5; [LANES.md](LANES.md) notes on LN-S01 and LN-R02; claim predicate vocabulary in [SCHEMA.md](../data/schema/SCHEMA.md)). Why: faithfulness neither forbids object collisions nor follows from their absence; the permanent counterexamples are the forgetful functor Rep_ℚ(C₂) → Vect_ℚ (faithful, merges unit and sign: MA24) and B(G) → pt (merges nothing, not faithful). Evidence and decision: [docs/review/AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md](review/AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md), accepted by the project owner on 20 December 2026. SN12 is unchanged; displayed orderings of lens strength are editorial and say so.
