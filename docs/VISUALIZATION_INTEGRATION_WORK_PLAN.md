# Visualization integration work plan · One elliptic curve across the atlas

22 December 2026 · Proposed workstream alongside R06–R10 · Baseline [6b73016](https://github.com/johnjanik/SpaceIsThePlace/commit/6b73016f4fbf1e66013aa477763774b6eedc458b2bcc48f854e6a8c38417038f)

[Parent plan §3](WORK_PLAN.md) · [Design freeze](DESIGN_FREEZE.md) · [Post-pilot plan](POST_PILOT_WORK_PLAN.md) · [Pilot 5](review/PILOT_05.md) · [Coverage matrix](COVERAGE_MATRIX.md)

**Progress:** [checklist](review/visualization/CHECKLIST.md) · [baseline](review/visualization/BASELINE.md) · [E01 source manifest](review/visualization/E01_MANIFEST.md)

**Status on 30 December 2026.** The units A to F of [section 5](#5-delivery-sequence-and-ownership) are built. They wait for readers and for tests on real devices. Unit G has not begun. The [work plan](POST_PILOT_WORK_PLAN.md#what-is-left-to-do) has the steps.

## 1. What a successful build looks like

Select **E01** on floor 1. The viewer offers six questions about the same pointed elliptic curve. Each answer changes the visible diagram, carries the selection forward and lets the reader inspect why a line, placement or comparison is warranted. Returning restores the previous lens, focus and camera. A reader should be able to answer these questions without opening the repository.

| Packet | Reader's question | Visible result | Primary view |
|---|---|---|---|
| VI01 | What kind of object is E? | A small inclusion diagram with a separate arrow for forgetting the origin | Scaffold |
| VI02 | What does a point of the classifier mean? | A pullback square with the zero section and its comparison highlighted | Scaffold and route |
| VI03 | What does each realization retain? | Branches to the analytic group, an integral model, de Rham and ℓ-adic cohomology | Worlds and wheel |
| VI04 | Why does the floor change? | A comparison of typed dimensions, bases and units with a movable selected tile | Scaffold and wheel |
| VI05 | Can distinct curves cast the same shadow? | Two persistent source rows that agree or separate as the observation changes | Worlds and route |
| VI06 | How does E enter the Langlands chart? | An identity-specific circuit with four supported comparisons and an empty dynamical position | Worlds and route |

**First visible delivery.** Select E01, follow analytification to E02, switch complex → real, then return to E01. The inspector must show why the curve moved from 1 to 2, what happened to the rational model and how to return. Ship this small VI03/VI04 path before attempting a general layout engine. Capture it before and after the change.

**Scope.** E01 is a general pointed elliptic curve over ℚ. Bind a concrete example explicitly when a calculation requires one. Keep that binding across all six questions. The first release covers E01 and the records or local terms needed to explain it. Arbitrary graph inference, all 795 intake rows, new XR hardware features, Lean proofs and wholesale Stacks Project ingestion remain separate work.

## 2. Baseline and constraints

- [Records](../data/entities/records.json) and [relations](../data/relations/edges.json) supply six elliptic records E01–E06 and three E01 display links, `classif`, `intmodel` and `analytify`. A displayed link can summarize several mathematical operations. Preserve its public ID.
- [Global arithmetic](../data/charts/global.json) uses chart identity `h1e`. Record `h1E` has a different spelling and role. The three intake records are `h1E`, `fE` and `LEs`. The dynamical dot is null. There are four supported identity links. Never infer membership from similar labels.
- [Core assembly](../packages/atlas-core/src/data.ts) currently loads a single prime-to-adèle route. The [viewer](../packages/atlas-web/src/main.ts) consumes the [review summary](../data/views/review.json). Counts do not expose the individual hypotheses, sources or comparison witnesses in the [claim stream](../data/claims/claims.jsonl).
- [R05](review/charts/r-05.md) and the [classification prototype](review/PROPOSAL_R05_CLASSIF.md) are review inputs. The live schema has optional ET references. It does not yet enforce application signatures. Keep unapproved applications in a clearly marked preview. Never infer a typed relationship from legacy endpoint order.
- Keep the four existing views and interaction commands. A dimension lane, a principle, a realization, a chart incarnation and a choice of sameness are separate controls in the state model. Camera motion changes none of them. Use the existing selection and lens controls for the questions. Record any new presentation idiom or schema change under the [amendment procedure](DESIGN_FREEZE.md#5-amendment-protocol) before integration.

## 3. VI00 · Shared implementation

### VI00a · Establish the comparison baseline

1. Rebuild the unmodified viewer from a recorded revision. Capture E01, E02 in both dimension lanes, the global elliptic overlay, the wheel detents and the prime route. Record viewport, input method, browser, dataset revision and selected IDs.
2. Make a source manifest keyed by record, relation, application and chart occurrence. For each required fact record its locator, claim IDs, MSC2020 codes from its review, assumptions, dependencies and outstanding blocker. Reuse [the chart inventory](review/CHART_INVENTORY.md). Do not assign an MSC code by proximity.
3. Separate registered records, intake references, example bindings, diagram-local terms and missing participants. Use local terms for a test scheme, a chosen embedding or a fiber product. New permanent identities follow the decision ledger. No new floor follows from a local term.

### VI00b · Build a small evidence projection

Extend the generator alongside [build_review_view.py](../scripts/build_review_view.py). Produce a deterministic, versioned JSON projection for the viewer from the canonical records, reviewed applications and claim stream. Include only reachable assertions, their prerequisite closure and source locators. Exclude the full corpus. Supply the same projection to the Vite build and offline bundle. Reject stale generation, unresolved IDs, duplicate roles, dependency cycles and inconsistent reverse support.

| Proposed payload | Required information | Consumer |
|---|---|---|
| Selection | Anchor ID, example, current occurrence, focused participant, lane, chart identity, filter, return state | Cross-view navigation |
| Application | Stable local ID, ET family and subtype, named participants with kinds, ordered tuples, intermediate outputs, variance, scope and witnesses | Diagram and route queries |
| Evidence | Claim ID, exact subject, predicate, domain, hypotheses, source, math status, edit status, reason and dependencies | Inspector and filters |
| Measurement | Subject, lane, unit, base, convention, value or explicit park reason, provenance and rank | Scaffold and wheel |
| Observation | Source binding, recipe, target, output comparison, relevant SN notion and loss statement | Collision view |

These are proposed responsibilities, not new live schema keys. Reuse existing fields first. Document additions in [SCHEMA.md](../data/schema/SCHEMA.md) with fixtures and a dated decision. Keep editorial review distinct from mathematical status. A blocked claim may explain a gap. It cannot license a positive result. An accepted-only filter may legitimately return no mathematical paths.

### VI00c · One core for every device

- In [atlas-core](../packages/atlas-core/src/) add pure TypeScript queries for the selected neighborhood, typed diagram, measurements, observation groups and curated path. Return stable IDs, ordered roles, labels, source references and reasons for omissions. Keep Three.js, DOM, I/O and WebXR outside core.
- In [atlas-web](../packages/atlas-web/src/) hold one selection with separate anchor and focus. Selecting E02 changes focus while E01 remains the anchor. Resolve chart identifiers through explicit bindings. Save per-view camera state and support Back, reset and deep-link restoration. Invalid deep links show a reason and a safe return.
- Adapt the current [worlds](../packages/atlas-web/src/views/worlds.ts), [wheel](../packages/atlas-web/src/views/wheel.ts), [route](../packages/atlas-web/src/views/route.ts) and scaffold rendering in main.ts. Add a route selector with the existing route as default. A missing participant gets an explanatory placeholder. Never substitute another record.
- Use the same inspector content on a desktop panel, an iPad sheet and the Quest spatial panel. Show the selected statement, type, direction, scope, source and status first. Expand to show witnesses and dependencies. Every crossing answers what stayed the same, what changed or was lost, and what evidence or choice would permit a return.

**Interpretation.** Keep the five principle cells (structure, symmetry, dimension, classification and realization) separate from the four mathematical languages. Use Grothendieck for families and tests, Tannaka for tensor representations with a specified fiber functor, Connes for an operator interpretation only when its representation and domain are supplied, and Scholze for categorical or local comparisons with the requisite input data. A language can be inapplicable or pending. Neither a change of language nor a lens rotation creates a realization.

**Exit test.** A fixture with a renamed label and unchanged IDs still resolves. Removing a witness disables only affected comparisons and their dependents. Reordering named roles preserves meaning. Swapping ordered inputs fails. Navigating backwards never synthesizes an inverse.

## 4. Six feature packets

### VI01 · Categorical inclusions

**Data.** Start with CLM-0054 and [the ET registry](review/GPT_PROPOSAL_ET_REGISTRY.md). Draft the missing predicate and functor claims before drawing them. Fix ℚ and a morphism convention. Separate E01 as an object, the groupoid of pointed elliptic curves and the underlying scheme.

1. Draw ET01 instance membership from the bound E to the pointed class. Draw ET03 forgetting the section to smooth projective geometrically connected genus-one curves. A pointed object has extra structure, and an unpointed genus-one curve need not have a rational point.
2. On the unpointed side, use predicate inclusion among such curves, smooth projective geometrically connected curves and finite-type ℚ-schemes. Label the common ambient universe. Require a proof of implication and a failed converse for each strict inclusion. Use the projective line and the affine line as controls.
3. Offer a Hasse view only after removing transitive duplicates from the verified partial order. Reserve nested or overlapping regions for predicates on a common domain. An overlap needs a joint witness. Show an unresolved intersection explicitly. Area and distance carry no numerical meaning. A functor or moduli map never supplies a containment boundary.
4. Let the user toggle the origin. Translation by a nonzero rational point illustrates an underlying automorphism that fails to preserve the origin. Keep the map on morphisms distinct from the map on objects.

**Done when** the path from E to a scheme visibly changes arrow type at forgetting, and a reversed inclusion, an unsupported full-subcategory claim or an accidental containment cycle fails validation.

### VI02 · Classifier and universal family

**Data.** E01, E04, `classif`, CLM-0066–0068, 0077, 0090–0091 and [the executable example](../scripts/check_classif.py). Independent review of the five proposed steps precedes live typed publication.

1. Start from the E04 → E01 navigation tether. Expand it into a square with E above S = Spec ℚ on the left, and the universal pointed family U above M = ℳ₁,₁ on the right. The bottom arrow is f_E from S to M. Show the two maps to M and the chosen 2-cell.
2. Step through the universal family, classifying map, pullback, pointed isomorphism and Cartesian comparison. Selecting the origin highlights the universal section, its pullback and the distinguished point on E. Distinguish the family from the classifier and its coarse j-line.
3. In worked-example mode specialize the Weierstrass cover at (−16,0). Compare with the curve at (−1,0) by (x,y) ↦ (4x,8y). Show the inverse and the base-change check. Generate the displayed calculation from the tested fixture.
4. Explain that the example checks a chart representative. The general groupoid equivalence for varying test schemes also requires naturality and descent. Do not display a formal-proof badge.

**Done when** changing the origin, deleting the comparison or reversing the classifying arrow breaks the relevant step. Equal j alone never validates the square. Selecting Back restores the original tether.

### VI03 · Analytic and arithmetic realizations

**Data.** Pilot 5, CLM-0058, 0060–0065, 0069–0071, 0075–0076, 0083–0089, 0092 and 0220–0224. Use one branch per operation and one shared E01 binding.

| Branch | Show explicitly | Loss or reverse condition |
|---|---|---|
| E01 → E02 | Base change ℚ → ℂ, intermediate algebraic curve, pointed analytification, optional torus presentation | No preferred lattice basis or automatic rational descent |
| E01 → E03 | Choice of regular proper flat integral model over ℤ | Generic fiber with specified identification recovers E. The model need not be unique. |
| E01 → E05 | Filtered algebraic de Rham H¹ over ℚ with one-dimensional F¹ | Compare with Betti cohomology after extension to ℂ. Preserve the comparison map. |
| E01 → E06 | Geometric étale H¹ with ℚℓ coefficients, Galois action, relation to the dual Tate module | Match variance, coefficient prime and Frobenius convention. Distinguish isogeny from isomorphism. |

Expose Betti H¹ as a local observation until separately registered. Mark cohomological pullback as contravariant on morphisms. Separate an integral model choice from functorial realizations. For reduction require a prime and a model. Preserve good/bad reduction boundaries. Do not apply the non-CM open-image statement to either CM example in VI05.

**Done when** selecting E05 versus E06 visibly changes the field, filtration or action. Hiding the embedding removes the corresponding comparison. Removing an integral-model choice does not disable analytification.

### VI04 · Dimension conventions

**Data.** [Lane registry](LANES.md), [measurement review](review/charts/r-04.md) and CLM-0055–0057, 0061–0067, 0070, 0087, 0090 and 0222–0223.

| Selected subject | Reading | Expected behavior |
|---|---|---|
| E01 | Krull 1, LN-D03 | Stay on floor 1 in Krull mode. The separate real locus has real dimension 1. |
| E02 | Complex 1, LN-D02 and real 2, LN-D01 | Move the same tile between floors. Preserve the selected origin and camera context. |
| E03 | Total Krull 2, relative 1 over Spec ℤ | Show base and fiber contribution. LN-D04 needs a new selectable lane or a scoped inspector comparison. |
| E04 | Stack 1, LN-D05 | Compare with E01’s classifier reading LN-C01. Explain why equal numbers refer to different subjects. |
| E05 and E06 | Vector dimension or rank 2 | Show coefficient badges. Neither rank places the curve on floor 2. |

Add a small comparison table showing subject, measured map if relative, base, lane, unit, value and evidence. Keep finite stabilizer dimension zero distinct from automorphism order. Explain that a coarse parameter dimension, stack dimension, tangent dimension and virtual dimension require separate evidence. Do not export a general dimension formula from this example.

**Done when** unsupported lanes park with a specific reason, a genuine zero remains visible and no coefficient rank moves a geometric tile. Test all four park reasons. Wheel rotation changes the question being inspected, never the underlying measurement.

### VI05 · Twists and information loss

**Data.** Use the [Pilot 5 controls](review/PILOT_05.md#two-tests-for-information-loss) as two local examples under E01. Validate with [check_pilot_05.py](../scripts/check_pilot_05.py) and the R05 calculation. Preserve both source labels throughout.

| Observation | E given by y² = x³ − x | E′ given by y² = x³ − 4x | Expected comparison |
|---|---|---|---|
| Pointed ℚ-isomorphism | Original | Quadratic twist | Distinct. 4 is not a rational fourth power. |
| j-invariant | 1728 | 1728 | Same image |
| Pointed isomorphism over ℚ(√2) | Scale by √2 | Target | Isomorphic after extension |
| Good-prime trace at 3 | 0 | 0 | Same image |
| Good-prime trace at 5 | −2 | 2 | Separated |
| Displayed equations at 2 | Singular reduction | Singular reduction | Disable the good-prime recipe |

Render two fixed input rows leading to aligned output groups. Changing the observation groups only the outputs. Show the actual point counts and the formula aₚ = p + 1 − #E(𝔽ₚ). Comparing over a field extension changes the base, not the original rational identities. Use SN12 for image agreement under a declared observation and SN02 only with a scoped isomorphism witness. No inference about faithfulness on Hom sets follows from these collisions.

**Done when** switching 3 → 5 → 3 separates and reunites the outputs reproducibly. Swapping example order changes no conclusion. Missing, blocked and undefined results never form a common value group.

### VI06 · Langlands connections

**Data.** Use [global.json](../data/charts/global.json), CLM-0072–0074 and 0078–0081, [C03](review/charts/chart-03.md) and the identity-specific support contract. Resolve E01 to chart `global`, identity `h1e` through an explicit source binding. Highlight these occurrences in place.

| Edge | Source and target in this overlay | Scope to show |
|---|---|---|
| etale | h1E → E06 | ℓ-adic realization of h¹(E) |
| modularity | E06 → fE | Elliptic curve over ℚ, weight two, conductor and good-prime conventions |
| explicit | fE → LEs | Dirichlet series and its domain of convergence |
| hasseweil | h1E → LEs | Local factors and the modularity comparison |

1. Display two ordered paths from the motivic input to the L-function. Allow the reader to compare a good Euler factor using the VI05 prime, with ℓ distinct from p and the geometric Frobenius convention of Pilot 5. Distinguish a finite calculation from the theorem comparing full L-functions.
2. Keep all three intake badges and the empty dynamical position. Inspecting the empty position explains the absent comparison. Do not inherit M04’s dynamics, claim scope or arithmetic Frobenius convention.
3. Compose a curated elliptic route using references to these applications. Each step exposes the five principle chips and its own reverse conditions. Offer return to the scaffold or the prior realization. The prime-to-adèle route remains independently selectable.

**Done when** the overlay shows four supported links, three intake records and one empty position. Deleting the E-specific witness while retaining M04 support disables that elliptic step. Reversing the tour never creates a converse theorem.

## 5. Delivery sequence and ownership

| Merge unit | Lead | Dependencies | Evidence required for handoff |
|---|---|---|---|
| A · VI00a | Curator and tester | Current main | Reproducible baseline, occurrence inventory and missing-evidence list |
| B · VI00b/c and first VI03/04 path | Core and viewer maintainers | A, applicable amendments | First visible walkthrough, typed source trace and reversible selection |
| C · VI01 and VI02 | Category and moduli reviewers | A for drafts, B and R05 review for live applications | Verified inclusions, negative controls and pointed square |
| D · Complete VI03 and VI04 | Arithmetic and lane reviewers | B | Four branches, evidence table and parking tests |
| E · VI05 | Arithmetic reviewer and interaction maintainer | B and D’s shared example contract | Exact counts, twist witness and reversible comparison |
| F · VI06 | Langlands curator | D and E | Four-link overlay, second route and identity isolation |
| G · Integrated release | Independent reviewer, device tester and owner | C–F | Recorded acceptance by scope, performance report, unresolved gaps and rollback revision |

Draft C and D independently. Split C into separate inclusion and classifier commits. Begin E’s arithmetic fixtures while D is in development. A single integrator allocates claim IDs and regenerates shared artifacts. No feature waits on completion of unrelated ontology families. Run two review passes, one for mathematical correctness and one for whether a reader can see the intended distinction.

For each packet commit its source data, tests, affected views, generated outputs and coverage delta together. Keep the [coverage matrix](COVERAGE_MATRIX.md) authoritative for mathematical review. Add a separate visualization checklist at implementation time with columns for packet, source SHA, witnesses, visible behavior, negative test, desktop, WebKit, iPad, emulator, Quest, reviewer and disposition. Never use passing UI tests to mark a claim accepted.

## 6. Verification and release

- **Data.** Regenerate review views, the new projection and bundle in that order. Run all scripts/check_*.py including the validator self-tests, classif, inference, measurement, pilot and chart checks. Compare a second generation byte-for-byte. Keep support bidirectional and apply the pinned Stacks corpus procedure if citations change.
- **Core.** Run `npm test` in packages/atlas-core. Test deterministic queries, scope changes, blocked premises, coordinate parking, role permutations, identity bindings and exact example results. Tests must run without a graphics context.
- **Web.** In packages/atlas-web run `npm run build`, `npm run test:integration`, `npm run test:integration -- --browser=webkit` and `npm run test:xr` with the corresponding browsers installed. Exercise real input events alongside state assertions. Check the production build and offline data for parity.
- **Desktop and iPad.** Test keyboard-only selection, visible focus, pointer, touch, pinch versus lens selection, portrait/landscape and browser history. Provide a readable linear equivalent of every diagram. Use labels and line patterns in addition to color. Verify ordinary Safari operation without WebXR on a physical iPad.
- **Quest.** Use the same TypeScript queries in the IWSDK scene. Test controller selection, ray targeting of small arrows, readable spatial cards, recentering, permission denial, passthrough where available, exit and restoration of the same binding. Record emulator and physical headset results separately.
- **Performance.** Measure initial load, frame time, memory, draw calls and selection latency on the baseline and densest E01 scene. Target 72 Hz on Quest at that setting and at least 30 FPS on iPad per the parent plan. Reduce label density before removing mathematical distinctions.
- **Regression.** Retain the 44-record baseline unless a separate registration decision changes it. Preserve the original route, quantum endpoint separation, both absolute ghosts, existing wheel detents and the distinction between evidence coverage and acceptance. Verify the original viewer remains usable with the preview disabled.

**Release demonstration.** Start from a fresh build. Select E01, forget and restore its origin, recover the pointed family via the square, switch E02 between dimensions, compare both twists at 3 and 5, follow the selected trace into the global chart, inspect the empty dynamical position and return to the original curve. A reviewer must be able to explain every crossing from the displayed evidence. Record any skipped device checks explicitly. Roll back a failed packet with its generated artifacts, preserving unrelated mathematical review work.
