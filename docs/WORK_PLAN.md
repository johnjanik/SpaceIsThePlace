# Space Is the Place — Four-part work plan

**Baseline:** 19 December 2026 · **Repository:** [johnjanik/SpaceIsThePlace](https://github.com/johnjanik/SpaceIsThePlace) · **Reference:** [SpaceIsThePlace.tex](SpaceIsThePlace.tex) · **Review ledger:** [COVERAGE_MATRIX.md](COVERAGE_MATRIX.md)

**Status on 30 December 2026.** Stages S0 to S2 of [section 3.4](#34-milestones-and-tests) are finished except for [three open items](POST_PILOT_WORK_PLAN.md#later-stages), and S4 has begun. S3, S5 and the Lean project have not begun. The [current work plan](POST_PILOT_WORK_PLAN.md#what-is-left-to-do) lists what is left to do. The text below is the plan of 19 December.

## Mission and design constraints

The mathematical universe of spaces is not a tree of nested sets. It is a network of categories connected by functors, dualities, correspondences, realization maps, limits and equivalences. Three dimensions are a limitation of the interface, not the mathematical universe. Build a research atlas: a scaffold of planar triptychs at selected dimensional levels, with a rotatable **lens** that reveals this richer structure. The purpose is orientation across mathematics and physics and, ultimately, understanding the adèle class space as a candidate dynamical shadow of the geometry of Spec(Z) over F₁. The established adèle class space is the crown jewel; the absolute shtuka remains an open research target. Neither is assigned infinite dimension by prestige.

The five organizing principles are **structure, symmetry, dimension, classification, realization**. Use all four mathematical languages concurrently: Grothendieck's functor-of-points, Tannakian reconstruction, Connes's operator-algebraic reconstruction, and Scholze's categorical geometry. No language is assumed valid universally; explicitly mark nonapplicability and missing comparisons. The Langlands incarnation is **one lens family**, not the universal lens: abelian, global arithmetic, global function-field, local arithmetic, local geometric, global geometric, analytic geometric, quantum geometric, physical and prospective absolute. A dimension lens is independent of an incarnation lens, and relation filters can be combined. This is a working choice for review, not a theorem.

No website, VR application or Lean project has been implemented at this documentation stage.

## 1. Mathematical ontology and classification

### 1.1 Canonical data model before visual coordinates

Maintain one extensible, versioned typed mathematical graph. Keep the 45 families T01–T45 and six overlapping territories from the manuscript. Preserve the original triptych as the default scaffold:

- Left: classifiers/stacks, groupoids, descent and categorical coefficients.
- Center: classical, algebraic, arithmetic and analytic bases.
- Right: observable algebras, spectral structures and quantum/noncommutative realizations.

Territories are navigation groupings, not assertions of inclusion. Continuous/statistical, motivic/absolute and higher/categorical material can span panels. One entity may have several placements/appearances; identity is a stable ID, never visual position.

Distinguish kinds: family, category (explicit objects/morphisms), geometric object, parameterized object family, classifier/moduli space/stack, coefficient object, additional structure, symmetry group, invariant, construction, functor, correspondence, equivalence, theorem, conjecture, analogy, physical theory, source. A category is not its classifying space. Distinguish individual examples from infinite families and record universes/smallness assumptions for category-level claims.

| Field | Required content |
|---|---|
| Identity | Persistent ID, canonical name, LaTeX notation, aliases, disambiguation, kind |
| Structure | Definition, base ring/field/site, axioms, objects/morphisms, variant, examples/counterexamples |
| Symmetry | Transformations, automorphism and stabilizer groups, action, structure vs holonomy |
| Dimension | Typed records: kind, value/expression/range, convention, base/hypotheses, evidence; undefined distinct from 0 or ∞ |
| Classification | Classifier, universal property, parameters and theorem; moduli vs coarse moduli |
| Realization | Source/target categories, map/functor, variance, hypotheses, information retained/lost |
| Four languages | Grothendieck: test objects, site, descent. Tannakian: tensor, fiber functor, group. Connes: algebra, state, representation, operator. Scholze: coefficients, correspondences, six operations. Complete each applicable field or state N/A/unknown and reason. |
| Evidence | Source and precise theorem/definition locator; assumptions and counterexamples |
| Status | Mathematical status (definition/theorem/construction/partial/conjecture/analogy/physical proposal/ambiguous), independent review stage, owner, dated decisions |
| Presentation | Suggested panels/territories, labels, dimension projections, optional model/GLB; no theorem inferred from adjacency |
| Formalization | Optional Lean declaration, scope, hypotheses, pinned build and dependencies |

Use a directed typed multigraph/hypergraph with reified relations for n-ary constructions and diagrams. Edge types: membership, instance-of, isomorphism, fully faithful embedding, scoped inclusion, forgetful, adjunction, equivalence, anti-equivalence, duality, natural transformation, realization, base change, classification, action, quotient, family/fibration, correspondence (span with two maps), product/pullback/pushout, limit/colimit, degeneration, compactification, boundary, tensor/Schur operations, cohomology/invariant extraction, spectral comparison, conjectural comparison, analogy. Every edge specifies source, target, direction, variance, hypotheses, witness/theorem, status, review. Store higher coherence as referenced diagrams with conditions; the software need not compute arbitrary ∞-categories.

### 1.2 Mathematical review sequence

- [ ] Import every named family, object, classifier, invariant, relation and theory from the manuscript and original note (including all Langlands diagram labels); normalize aliases without deleting names. Split compound/ambiguous ledger entries, preserving IDs/redirects.
- [ ] Catalog exact sources and base/site conventions (real/complex/arithmetic, algebraic/differentiable stacks, group/classifying space).
- [ ] Build sets/orders/topology/metric/homotopy; separation axioms and sobriety, Alexandrov topology vs curvature, Cantor and p-adic examples.
- [ ] Build G-structures vs integrability/holonomy, PL/smooth obstructions, complex/symplectic/contact, special holonomy, Lie groups, quotient geometry. Test counterexamples.
- [ ] Build algebraic/analytic/arithmetic sectors: schemes, algebraic spaces, log, tropical, Berkovich/adic/perfectoid, diamonds, formal schemes, condensed and derived structures. Distinguish Krull and relative dimensions.
- [ ] Build classifier/higher geometry: BG variants, mapping stacks, topoi, sheaf and local systems, six operations and Gestalten. Record moduli dimensions independently of classified objects.
- [ ] Build noncommutative/quantum and measure/continuous/information/dynamical geometry: action groupoids, Morita equivalence, C*-algebras, spectral triples, modular flow, factors and rank.
- [ ] Build Langlands and motivic circuits, then physics circuits and boundaries/compactification/quantization. Preserve group, field, coefficients and scope.
- [ ] Build crown cluster: adèles vs idèles, quotient stacks vs orbit spaces, Riemann sector, scaling site, prime periods and covering monodromy; local shtukas, motivic coefficients, arithmetic Gaussian geometry and conjectural comparison. Q(i) Artin motive first, then Tate motives, elliptic cohomology, ramification, higher ranks and Archimedean place.
- [ ] Compare the four languages on the same object with documented reconstruction, applicability, required inputs, lost information and explicit functors. Promote a common language only after proved comparisons.

### 1.3 Initial reviewed vertical slice

| Pilot | Acceptance test |
|---|---|
| Finite set / finite étale scheme | Dimension type and finite-set/commutative finite C*-algebra duality; finite étale over nonclosed field is a Galois set |
| Cantor space | Covering dimension 0, standard Hausdorff dimension log 2/log 3, uncountable cardinality |
| Sierpiński / irrational rotation | Coarse quotient, groupoid, stack and crossed product shown as distinct nodes |
| BG / GL₂-bundle stack | Topological and algebraic variants; dim BGL₂ = −4; dim Bun_GL₂(X) = 4(g−1) |
| Elliptic curve | Krull 1, complex 1, real 2; integral model Krull 2 with hypotheses; H¹ rank 2; moduli dimension independent |
| Q(i) Artin motive | All four Langlands worlds at Krull dimension 0; Euler factors, ramification at 2 |
| Lie/special holonomy | Group G₂ dimension 14 vs G₂-manifold 7; Spin(7) group vs 8-manifold; group inclusion vs exact holonomy |
| Adelic crown | Distinct ring and three quotients; prime period log p vs coefficient Frobenius; no unproved absolute equivalence |

**Gate M1:** each pilot definition, dimension and edge has exact hypotheses, source and human review. **Gate M2:** every manuscript name maps to a record or explicit unresolved ledger entry; no unsupported category identity.

## 2. Independent progress document and coverage matrix

The separately versioned [COVERAGE_MATRIX.md](COVERAGE_MATRIX.md) is the initial tracking document. It includes the 45-family index, object intake rows, additional classifier, relation, physics and absolute rows. Compound labels are intake tasks to disambiguate, not finalized entity IDs.

- [ ] Maintain ledger alongside graph; assign each atomic object, classifier and edge a persistent ID after disambiguation. Link each source mention to canonical records; log aliases.
- [ ] Record each of the five principles and applicability of all four languages independently. Add exact citations, reviewer/date, proof status, placement readiness.
- [ ] Separate mathematical status (theorem vs conjecture, etc.) from review status. A fully documented conjectural node can be finalized without becoming a theorem.
- [ ] Use visible five-column completion matrix with legend and aggregate counts. Track draft, evidence pending, reviewer-ready, accepted, N/A with rationale, blocked, superseded; distinguish N/A from unknown.
- [ ] Generate later from canonical data, not rendering positions. CI validates source coverage, stable IDs and references, consistency of totals. Freeze dated release snapshots.
- [ ] Finalize a record only after authority and definition/morphisms (or invariant/edge scope), appropriate dimensions, symmetry/classifier/realization or justified N/A, accurate status, no known contradictory relation, accepted presentation if rendered. Lean is separately reported.

**Gate C1:** ledger answers what has been finalized, per name and principle; what remains unresolved, without false green rows. **Gate C2:** generated matrix corresponds to canonical IDs with audit trail for merged aliases. Initial matrix has zero user-accepted finalized rows.

## 3. Website, desktop/iPad 3D and Quest mixed-reality software

### 3.1 Pinned technology and compatibility spike

Use user's requested stack as target, not a compatibility result. Verify package manifests and APIs against pinned release and [official IWSDK overview](https://developers.meta.com/vr/documentation/iwsdk/guides/overview/); record architecture decision and lockfile.

| Layer | Target |
|---|---|
| Framework | Meta Immersive Web SDK (IWSDK) 1.1.0 |
| Renderer | Three.js 0.185 / Meta's super-three build used by IWSDK; verify actual peer dependency, aliases and resolution |
| XR device | Meta Quest Browser WebXR mixed-reality passthrough via immersive-ar if supported; capability/permission handling |
| Language / core | Strict TypeScript, pure core with no Three.js, WebXR, DOM or IWSDK dependency |
| Build/dev | Vite + IWSDK dev plugin/CLI; npm run dev; HTTPS port 8081 on test network |
| 3D assets | GLB/glTF for optional geometric models; procedural scaffold, relations and labels |
| Panels | IWSDK spatial UI in XR; accessible HTML inspector/controls in ordinary browser |
| Sound/haptics | Optional Web Audio cues and supported controller haptics; user-controlled, default silent (no inherited clipper hum needed for atlas) |
| Testing | IWSDK/IWER Quest emulator in Chrome; Chromium and WebKit testing; actual Quest Browser and iPad Safari acceptance |

**Same codebase** in Chromium browsers and iPad Safari as ordinary 3D webpage without WebXR. Quest XR is additive. Use capability detection, not UA, retain flat mode if unavailable or denied. Verify HTTPS certificates on devices. WebKit automation and emulator do not demonstrate real device performance or passthrough. Exact package combination requires a spike: do not silently change requested pins. Verify FreeBSD host Node/Vite compatibility if using it.

### 3.2 Architecture

Proposed layout (not yet created):

    docs/
      SpaceIsThePlace.tex
      WORK_PLAN.md
      COVERAGE_MATRIX.md
      adr/
    data/
      schema/
      entities/
      relations/
      sources/
      fixtures/
    packages/
      atlas-core/      # types, validation, queries, graph/lens projections
      atlas-renderer/  # Three geometry, layout, labels, picking, transitions
      atlas-web/       # Vite ordinary browser app, input, inspector
      atlas-xr/        # IWSDK scene/session/input, spatial panels, passthrough
    tests/             # fixtures, core tests, browser tests, device checklist
    lean/              # optional Lake project (Part 4)
    artwork/           # artwork and other shareable assets

Pure TypeScript atlas-core: ingest validated versioned records, resolve aliases, traverse directed and hyperedge relations, compute lens-filtered projections with stable IDs, maintain selection/navigation state, deliver plain render data, serialize local preferences. No renderer types in core. Shared renderer consumes these instructions for normal 3D and XR, as compatible with IWSDK's actual lifecycle. If XR owns rendering, adapt rather than create a second competing render loop. Device adapters map inputs to common semantic commands. Static dataset/app, no account or telemetry by default; user initiates external source links, local preferences clearable. Licensed dependencies and assets; offline cache optional after basic acceptance.

### 3.3 Scaffold, lenses, and interaction

- Planar triptychs along Z (initial real geometric dimension where valid). Nested regions only for proved membership or explicitly labeled structure/forgetful relations. Distinguish cross-panel membership and interdimensional edges. Separate lanes/labels for real, complex, Krull, stack and other dimensions. Undefined, fractional, negative, virtual, infinite are distinct; no invented global metric. Crown thematic, not an infinity floor.
- Display actual 3D geometry when helpful (sphere, torus, elliptic curve complex realization, knot), but do not imply literal 3D embedding of higher-dimensional spaces or groupoid/stack/noncommutative data. Use accurate schematics where necessary and make definition authoritative.
- Rotate/select lens by XR controller, pointer/keyboard desktop, swipe/tap iPad. Rotation reveals a meaningful filter/projection, not invented geometric equivalence. Initial lenses: structure/integrability, symmetry/classifiers, dimension, four reconstruction languages, realization/cohomology, duality/correspondence/limit/equivalence, Langlands incarnations, physics, proof/evidence. Lenses composable with active scope and legend. Preserve stable selection and return to default.
- At every applicable Z-level show four-world Langlands circuit, preserving original diagram edge labels. Grey out absent or unreviewed relationships instead of fabricating them. Vertical links include moduli, tensor rank, base change, boundary and compactification; no automatic increasing sophistication.
- Object inspector: definition, five principles, all applicable four-language views, typed dimensions, adjacent edges, sources and status. Edge inspector: endpoints, direction, scope, hypotheses, provenance, proof or conjectural marker. Search aliases, filter families, follow paths with breadcrumbs; bookmark crown and pilot examples.
- Encode theorem vs conjecture via text and line patterns, not color alone. Distinguish equivalence, anti-equivalence, functor, correspondence, limits and analogies. Occlusion-aware labels, semantic zoom; accessible ordinary browser list/inspector and keyboard support.
- XR desk-scale model in passthrough: safe bounded resizing/repositioning, snap rotations, recenter, no forced locomotion, legible panels, recovery after session ends. Controllers first, hand tracking optional after capabilities check. Audio/haptics never sole carriers of information.

### 3.4 Milestones and tests

| Milestone | Deliverable and acceptance |
|---|---|
| S0 Compatibility | Minimal IWSDK 1.1.0/Vite HTTPS scene with pinned lockfile; emulator, Chromium and ordinary browser fallback; actual-device test planned |
| S1 Core | Schema + eight pilot fixtures; deterministic queries; validate variance, dimensions, status, membership, aliases, missing nodes; no renderer imports |
| S2 Web MVP | 3D scaffold, orbit/pan/zoom, selectable planes, pointer/keyboard/touch, object/edge inspector, search, lenses, legend; Chromium/WebKit integration suite |
| S3 Content | Graph-generated accepted/provisional records, Langlands circuits at 0 and curve floors, physics links, crown, citations, math text; matrix generation |
| S4 XR | IWSDK session and scene adapter, passthrough if available, spatial panels, lens rotation and picking, safe scale/recenter; emulator + real Quest acceptance; desktop unaffected |
| S5 Release | Performance, accessible non-XR mode, actual iPad Safari/Quest Browser checks, static production build/deploy, documentation and licensing |

Core tests assert no monodromy derived from length alone, no theorem of absolute shtukas, no conflation of BG variants/dimensions. Browser automation checks picking, selection stability, source panel, touch controls and no-WebXR path. Actual Quest: session permission accepted/denied, start/end, passthrough and selection, unsupported API failure recovery and comfort. Actual iPad Safari: portrait/landscape, pinch/pan/orbit, touch targets, text overflow and no XR dependency. Initial performance goals (to calibrate): Quest 72 Hz/13.9 ms frame budget at that setting; iPad ≥30 FPS, smooth desktop, measuring frame timing, draw calls, memory and input latency on named scenes. Instancing, batched lines, staged labels, lazy assets; reduce visual detail rather than misstate facts. Targets are not results.

**Gate S0** package compatibility before build; **Gate S2** ordinary 3D path works; **Gate S4** actual-device XR passes; **Gate release** same core/graph and status semantics, passing validation and device acceptance.

## 4. Lean formalization (conditional research track)

Lean should establish checkable statements, not certify visual metaphor. Pin Lean 4/mathlib with Lake; inspect existing library coverage and dependencies before committing to scopes. Formalization IDs link to atlas IDs; report verified theorem, definition only, conditional theorem, externally cited result, or unformalized conjecture independently. Formalizing a structure is not proving it exists. No sorry/admit in verified modules, no hidden desired axioms; inspect exported theorem axiom dependencies using #print axioms. Record universes and any classical assumptions.

- [ ] **L0 Feasibility audit.** Inventory Mathlib categories/functors/equivalences/opposite, limits, groups/actions, topology, schemes, prime spectra, probability, linear algebra, operator algebra and current gaps (higher stacks/condensed/analytic/Gestalt/motives/shtukas). Record actual imports and pins when implementation starts.
- [ ] **L1 Typed catalogue.** Define finite registry, edge signatures and dimension tags. Prove metadata invariants like unique IDs, no untyped equality and valid endpoints. This verifies metadata, not mathematics.
- [ ] **L2 Classical examples.** Formalize selected Yoneda consequences, functor composition/equivalence laws, opposite-category variance, finite sets and classifiers where supported.
- [ ] **L3 Arithmetic models.** Finite Galois/character example Q(i) (conditional if needed), Euler-factor determinant identities, counterexample to period determining arbitrary monodromy via distinct automorphisms of same-period coefficient system. Finite filtered tensor-rank identities before CLT and lattice inequalities.
- [ ] **L4 Targeted interfaces.** Tannakian, Connes, Scholze and absolute arithmetic: define minimal structures with explicit labeled hypotheses; prove consequences only within available foundations. Prototype site/coefficient/Frobenius modification, descent and comparison interfaces when mathematical data are precise. Unknown local/global comparison and motivic existence results in conjecture namespace or requirements, never exported as known lemmas.
- [ ] **L5 Integration.** Map verified declarations to graph records; export theorem names/statements, pinned build provenance, CI Lake build and sorry/axiom audit; separate formalization matrix column. Review exact theorem hypotheses against the manuscript.

Metadata and classical examples before arithmetic computations; richer formalization conditional on infrastructure. Galois representations, geometric Langlands, type III constructions, ∞-topoi, analytic stacks, Berkovich motives and absolute shtukas may exceed present Mathlib development. Absolute geometry is open; Lean may verify partial/conditional results, no guarantee of full formalization or proof. Prefer independently meaningful theorems.

**Gate L1:** reproducible clean Lake build with no hidden assumptions. **Gate L2:** at least one meaningful arithmetic theorem verified and linked (not just registry typing). **Gate L3:** assess expansion against actual infrastructure and mathematical progress.

## Dependencies and open decisions

Parts 1 and 2 begin together. Part 3 S0 limited compatibility spike after pilot ontology specification, then S1/S2 once reviewed records exist. Part 4 feasibility after stable IDs and pilot definitions; deeper Lean conditional. Use focused Git reviews and dated releases; keep manuscript, matrix and graph reconciled.

Open decisions: precise lens rotation metaphor and panel layout; default dimension lane; generated math typography and asset/source licensing; pinned package compatibility and availability of real Quest/iPad for testing; exact Lean theorem scope; expanded/unifying mathematical language. None block these documentation commits. Keep the four languages first-class until a replacement has verifiable advantages. Resolutions and remaining assignments are recorded in [DESIGN_FREEZE.md](DESIGN_FREEZE.md), frozen 20 December 2026.
