# Canonicalization and mathematical consistency review

**Work plan · 20 December 2026 · Proposed execution sequence for Parts 1 and 2**

[Project work plan](WORK_PLAN.md) · [Design freeze](DESIGN_FREEZE.md) · [Ontology](ONTOLOGY.md) · [Coverage matrix](COVERAGE_MATRIX.md) · [Graph and sameness](DATA_STRUCTURE.md) · [Lanes](LANES.md) · [Schema 0.1.0](../data/schema/SCHEMA.md)

## 1. What this phase should deliver

A reader selecting the sign motive should be able to follow its Galois representation, character, local factors and prime-orbit transport, see where the sign disappears, and recover the hypotheses for every step. A reader selecting an elliptic curve should be able to tell whether the number two refers to real dimension, a cohomology rank or the dimension of an integral model. These are the acceptance tests for the underlying mathematics.

**Canonicalization** decides what each name refers to in context. It preserves distinct presentations and chooses a durable record for each intended referent. **Consistency review** tests whether the assertions about those records can hold together under their stated hypotheses. Both decisions must be reversible and independently reviewable.

The deliverable is a versioned mathematical graph with traceable sources, an identity decision log, a register of open issues, a reproducible review matrix and a tested subset suitable for the four existing panels. No target number of canonical objects is assumed. A split can increase the count and a redirect can reduce it.

### Starting inventory

| Layer | Snapshot examined | Question still to answer |
|---|---|---|
| Manuscript intake | 45 T + 334 O + 152 Q + 264 X = 795 rows, all linked | Which components of each row have actually been accounted for? |
| Markdown reviews | 758 draft records, 1,722 MSC2020 assignments, 522 distinct codes | Which records define objects, claims, examples, operations or multiple things at once? |
| [Prototype records](../data/entities/records.json) | 34 IDs, including 29 registered, 3 intake and 2 ghost | Which definitions and assertions justify each card? |
| [Graph edges](../data/relations/edges.json) and [charts](../data/charts/index.json) | 6 relation entries and 40 chart edges across 10 charts | Which mathematical assertion or navigation purpose supports each displayed connection? |
| [Prime-to-adèle route](../data/routes/prime-to-adele.json) | 9 steps and 10 links | Do forward and reverse readings say precisely what changes? |
| Human approval | 0 finalized intake rows | Which decisions are ready for sign-off, contested or blocked? |

The inventories count different things. A chart edge may summarize several assertions or repeat one in another incarnation. Subtracting six from forty would give a meaningless count of missing relations. Recompute this baseline from one pinned commit before migration.

**Scope.** Continue manuscript and data review within the [frozen design](DESIGN_FREEZE.md). Preserve the triptych, four panels, five principles and four language channels. This work does not schedule a redesign, prove an absolute shtuka exists, or require a Lean build to begin. Proposed changes to frozen behavior follow §5 of the freeze. The existing stack and Lean tracks retain their own gates.

## 2. First review decision — what does “the same” mean?

Resolve this before using derived equivalence classes to make mathematical claims. [DATA_STRUCTURE.md §3](DATA_STRUCTURE.md#3-coarsening-along-functors) currently identifies faithfulness with the absence of object mergers. The two tests answer different questions.

For an ordinary functor $F:C\to D$, test each induced map

$$
\operatorname{Hom}_C(X,Y) \longrightarrow \operatorname{Hom}_D(FX,FY).
$$

Faithfulness means injectivity, fullness means surjectivity, and full faithfulness means bijectivity for every pair. Conservativity means reflecting isomorphisms of arrows. Essential injectivity asks whether isomorphic images imply isomorphic source objects. Equivalence also requires essential surjectivity together with full faithfulness. For higher categories specify the mapping-space formulation. See [Stacks Project, Tag 001C](https://stacks.math.columbia.edu/tag/001C).

Use two counterexamples as permanent tests.

1. The forgetful functor from rational representations of the two-element group to rational vector spaces is faithful and conservative. The unit and sign lines have isomorphic underlying vector spaces. Their source Hom space is zero, while the target Hom space is one-dimensional. Here we have an object collision and failure of fullness. Compare [AC05–AC06](CLASSIFIERS_11_COEFFICIENTS.md#ac05).
2. The functor from the one-object groupoid of a nontrivial group to the terminal category has only one source object. It identifies distinct endomorphisms. No pair of distinct objects is available to expose that failure of faithfulness.

**Proposed correction for review.** Keep SN12 as image-indistinguishability under a specified realization and target comparison. Record object collisions, morphism behavior, conservativity and equivalence evidence separately. A functor transports a chosen sameness notion only if preservation is established on the stated domain. Record what is known about that implication before constructing an index.

Review the consequences together for the SN12 example, DS5, LN-S01, LN-R02, the collision wording in the design freeze and the [principles and shadows note](../principles_lenses_shadows.md). In particular, faithfulness and conservativity do not in general form successive levels of a logical hierarchy. If a display score survives, document the editorial ordering and the separate proofs. Prepare a dated amendment with the counterexamples, affected files, tests and decision. Until then, mark affected inferences as pending. Other cataloging can proceed.

> **Decided (20 December 2026).** The proposed correction is accepted by the project owner and landed: decision packet in [docs/review/AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md](review/AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md), freeze amendment appended, DATA_STRUCTURE §3 and DS5 corrected with the counterexamples fixed in place, LN-S01 confirmed intact, LN-R02 labeled an editorial ordering, and the claim predicate vocabulary for functor properties fixed in SCHEMA.md. Affected inferences are no longer pending.

## 3. Work packages and commit order

Each package produces reviewable evidence. Suggested file names below are proposals. Keep editorial logs under `docs/review/` and mathematical content in `data/` under the schema protocol. Do not create a second authoritative graph in a spreadsheet or in prototype HTML.

> **Groundwork note (20 December 2026).** The machine-validated formats for this phase are now fixed by schema 0.1.1 ([data/schema/SCHEMA.md](../data/schema/SCHEMA.md)): the WP2 decision log is `data/decisions/log.jsonl` (replay-validated; a non-empty log starts with a baseline event), the WP1 crosswalk is `data/review/crosswalk.jsonl`, WP3 assertions are `data/claims/claims.jsonl`, and chart edges take an optional `support` field (claims-backed or navigation). Every entry records its proposer (human, llm or script); accepted states require a named human reviewer. `scripts/check_data.py` validates all of it and `scripts/check_data_selftest.py` proves each validator on deliberately broken copies, per §8. Fixture coupling for data changes is inventoried in [docs/review/PINNED_FIXTURES.md](review/PINNED_FIXTURES.md); review state lives in these files only, never as authored fields inside `records.json`.

### WP0 · Reproduce the baseline

- [ ] Record the Git SHA, schema version, validator versions, input file hashes and the editions of the source note, manuscript, Langlands image, project papers and MSC2020 PDF. Inventory inaccessible or ambiguous source locators explicitly.
- [ ] Run the existing checks in §8 on a clean checkout. Save the results before any regeneration. Count raw IDs before loading lists into keyed maps so duplicate IDs cannot disappear.
- [ ] Compare manuscript sections and diagram labels with the matrix, including names inside formulas, aliases in prose and examples embedded in floor rows. Check the original note for omissions introduced during conversion.
- [ ] Record findings in `BASELINE.md`. Keep the historical 795-row cohort stable. Assign new discoveries new intake IDs and report them separately.

**Exit test.** Another checkout of the same commit reproduces the counts or has an explained discrepancy. Record failures without changing the baseline to make them disappear.

### WP1 · Build the mention-to-record crosswalk

- [ ] Give each independently referable component a source locator, original spelling, parent intake ID and stable component key. Preserve LaTeX and Unicode as written. Normalize only search keys.
- [ ] Map each component to every relevant review ID and any existing data ID. Record whether the review defines, illustrates, compares, qualifies or merely mentions it. Keep the link direction explicit.
- [ ] Mark each component resolved, partially resolved, ambiguous, missing or out of scope with a reason. A compound parent inherits its least resolved required component. An explicit unresolved entry satisfies inventory accounting only.
- [ ] Reconcile the 34 existing data IDs first, including `LEs`, `fE` and `h1E`. Record which hypotheses identify the elliptic curve, modular form, motive and L-function. Preserve the existing IDs while their status is reviewed.
- [ ] Pilot decomposition on Q04-006 and Q05-002. Recover every named floor example separately. For a scheme distinguish an underlying point from a family over a test scheme, preserving [PR03 and PR04](CLASSIFIERS_05_TESTS.md#pr03).

**Exit test.** From any source occurrence one can reach its disposition. From a data record one can recover all supporting occurrences and review decisions. Generate separate lists of orphan sources, orphan records, unresolved components and unmatched chart or route references.

### WP2 · Decide identities and preserve history

For each candidate pair compare kind, defining property, ambient category and allowed morphisms, base or site, coefficients, parameter values, chosen structure, level of truncation, quotient convention and the equivalence relation used by any classifier. Shared labels, MSC codes, positions and numerical invariants are discovery aids only.

| Decision | Example or test | Action |
|---|---|---|
| Alias | Two spellings of the same specified adèle ring | Keep one ID with searchable spellings and both locators |
| Duplicate record | Two records with the same reviewed referent and scope | Choose the persistent survivor, preserve both histories and redirect the retired ID |
| Specialization | B04 for variable genus versus its genus-two display | Retain the family and explicit binding g = 2. Mint a new instance ID only if separately referenced |
| Related presentations | C01 Cantor space and C02 middle-thirds metric presentation | Retain both records and witness the homeomorphism on underlying spaces |
| Different objects | Topological BG, algebraic BG and a coarse quotient | Separate IDs, with any comparison typed and scoped |
| Split | A label covering an algebra, a representation and a closure | Give each referent an ID. Retain the original as a disambiguation entry with all successors |
| Open | Two authors use the same symbol without a specified base | Keep the alternatives separate and name the evidence needed to decide |

**Decision log.** Record event ID, predecessor IDs, successors, action, scope, reason, evidence locator, reviewer, date and introducing commit. Never reuse a retired ID. Replay redirects and detect cycles, dangling successors and silent one-to-many redirects. A split must return choices or use an explicit contextual mapping. Test old URLs, route selections and chart references after every change.

**Exit test.** A replay from the previous release reproduces the resolver. No record is deleted merely because an isomorphism or equivalence was proved. Reversing a mistaken merge restores provenance and invalidates dependent decisions.

### WP3 · Review assertions and measurements

Make each independently contestable assertion reviewable. For every assertion record its subject, predicate, value or target, hypotheses, source and locator, mathematical status, editorial status, decision history and dependencies. Separate the status of a theorem from whether the atlas applied it correctly.

| Principle | Review question | Failure to catch |
|---|---|---|
| Structure | Which base, maps, size conventions, topology and extra data define the object? | Treating an action groupoid as its orbit set |
| Symmetry | Which group acts, on what, with what stabilizers and effectiveness? | Substituting structure group dimension for holonomy |
| Dimension | What is measured, under which lane and at which point, fiber or component? | Moving a coefficient to its source scheme’s floor by inheritance |
| Classification | What are the tests, families, arrows, descent and degree of representability? | Promising a universal family from coarse points alone |
| Realization | What is the functor or comparison, what survives and what is lost? | Claiming reconstruction from matching ranks |

For each of the four languages record the actual input and output or an explicit reason for inapplicability. Grothendieck needs test objects and descent. Tannakian reconstruction needs tensor hypotheses and a fiber functor. Connes needs the algebra, completion, state or representation and operator domain relevant to the claim. Scholze’s categorical setting needs the site, coefficient theory and operations used. An unknown comparison stays unknown. Review primary and secondary MSC2020 assignments against the precise subject after every split.

**Dimension audit.** For each measurement store its owner, lane, value or symbolic formula, parameters, base, locality, evidence and the sameness notions under which it is invariant. Record exact expressions before rounding. Separate zero, negative, fractional and infinite values from unknown, undefined, inapplicable and unreviewed states. Distinguish an equality, an inequality and a conversion requiring extra choices. A bound alone never licenses substitution.

Start with these concrete discrepancies or questions from the prototype.

- **C01/C02.** The data use LN-D01 for zero and the UI combines real and covering lanes. Review zero as LN-D06 covering dimension. Retain $\log 2/\log 3$ under LN-D07 for the specified metric. Resolve any schema or UI mapping gap before changing the values.
- **M04.** The zero in the Krull lane belongs to the finite étale source. Decide how a source-based placement is labeled and linked without assigning intrinsic Krull dimension to a motive.
- **B03/B04.** For a smooth projective geometrically connected curve of genus g over a field, stack dimensions are −4 for BGL₂ and 4(g−1) for the bundle stack. Record the parameter substitution that yields 4. The mapping-stack construction changes the object.
- **Quotients.** For a smooth group acting on a suitable equidimensional smooth presentation, stack dimension subtracts the group dimension. A geometric quotient on a constant-orbit-dimension locus subtracts the orbit dimension. Test the trivial action of a positive-dimensional group to catch this difference. Never extend this calculation to arbitrary GIT quotients without justification.

**Exit test.** Every reviewed value has provenance or a named reason for parking. Conflicting values on overlapping hypotheses receive an issue ID, a minimal counterexample if available and a list of affected views. Keep both assertions visible to reviewers until resolved.

### WP4 · Check relations and inference rules

For each asserted edge record its ID, typed source and target, direction and variance, required parameters, base and coefficients, hypotheses, choices, construction or witness, citation, status and permitted consequences. Record what the reverse reading means. Reserve “inverse” for a supported inverse. A correspondence needs its middle object and both legs. For limits specify the diagram and universal property. A proposed analogy cannot supply a missing arrow in a proof.

- [ ] Audit SN01–SN12 against their registered domains. Distinguish identifier equality, scoped isomorphism, homeomorphism, diffeomorphism, isometry, homotopy equivalence, truncation, Morita equivalence, derived equivalence, birationality, isogeny and agreement after a specified functor. Record parameters such as truncation degree and the target notion of agreement.
- [ ] For each proposed implication state the common domain, proof and any strictness example. Test both directions. A homeomorphism need not preserve Hausdorff dimension. An isogeny need not identify elliptic curves up to isomorphism.
- [ ] Compose only when intermediate types, bases, variance, choices and hypotheses match. Check naturality or coherence where claimed. Require a cited comparison before declaring a square commutative. Keep a conditional path conditional.
- [ ] Build temporary equivalence indices only from eligible witnessed equivalences for one notion, scope and release. Keep the directed graph and witness paths. Rebuild after retractions and splits. Never union records merely because they share an MSC code, coordinate, label, shadow or route.
- [ ] Test each query result. **Identified** needs a witness path. **Distinguished** needs unequal values of an invariant proved to descend under that notion. Otherwise report **open**. If both certificates exist, quarantine the inference and investigate the scope, data and evidence before release.

**Exit test.** A reviewer can follow every positive or negative answer back to its premises. Repeat the query after removing a witness in a test copy. An unsupported answer must disappear. Reordering input must preserve the result.

### WP5 · Reconcile the running prototype with the review

Start from a manifest of every displayed card, chart connection and route step. Map each occurrence to an assertion, a path of assertions, a labeled illustration or a navigation action. Count reuse separately from distinct claims. Review the six existing graph entries first.

| Entry | Question that must be answered before acceptance |
|---|---|
| `mapstack` B03 → B04 | Which curve X is fixed? Explain the operation of forming maps from X into BGL₂. Distinguish the construction from a morphism sending a torsor to a constant family. |
| `intmodel` E01 → E03 | Which base and model are chosen? Verify the generic fiber identification. Specify any minimality or universal property before asserting uniqueness. |
| `analytify` E01 → E02 | Show base change to ℂ, then analytification. Distinguish the analytic group from a presentation using a chosen lattice basis. |
| `holonomy` H01 → H02 | Which manifold, metric, reduction and connection are given? Separate a G₂-structure, holonomy contained in G₂ and equality. A group alone does not select a manifold. |
| `flowglue` M04 → A08 | Exhibit the coefficient transport over the orbit, including A10 where required. Separate the underlying orbit from a local system on it. Give the prime, inertia convention, Frobenius direction and status of the construction. |
| `classif` E04 → E01 | Preserve “classifies” as a reading direction. The family E over ℚ determines a point $\operatorname{Spec}\mathbb Q \to \mathcal M_{1,1}$. Distinguish that arrow from a choice of representative by the stack. |

Walk the entire prime-to-adèle route in both directions. Verify that a period alone never determines a coefficient action. Test an unramified prime, the ramified prime 2 for ℚ(i), and a non-self-inverse Frobenius eigenvalue. For instance a character modulo 5 sending 2 to i distinguishes i from −i on reversing the generator. A sign character alone would miss a reversal. Trace any conjectural step into downstream captions.

**Exit test.** Each occurrence resolves or carries a visible, justified pending state. Switching panels keeps the selected ID. Reverse traversal, ghost cards and parked measurements preserve their status. Any missing data capability gets a scoped schema proposal under the existing protocol before migration.

### WP6 · Generate the review matrix and release evidence

- [ ] Generate separate totals for source mentions, review records, active canonical IDs, assertions, relations and rendered occurrences. Show denominators and changes due to merges, splits, new intake and retirements. Count a shared record once in entity totals.
- [ ] Provide a per-ID row with five principle cells, four independently inspectable language assessments, MSC assignments, unresolved issues, evidence links, reviewer and date. Allow navigation back to all original names. Preserve the historical intake matrix.
- [ ] Use the work plan’s review states. Require reasons for N/A, blocked and superseded. Report proof status, human review, placement readiness and Lean status separately. A reviewer may accept the accurate description of a conjecture while its mathematical status stays conjectural.
- [ ] Record sign-off against a specific revision. Invalidate affected approvals when a definition, hypothesis, source, value or dependency changes. Recheck dependent edges, derived classes, displayed values and routes. Keep unaffected decisions and the old snapshot.

**Exit test.** Starting at either a manuscript name or a chart card, a reader can find the same decision history, evidence, open questions and current review status. A compound row cannot become complete while a required component remains unresolved.

## 4. Pilot sequence and failure tests

Use the eight pilots from the project work plan. Run them first against existing data, then add only the missing cases needed to exercise the test. Preserve each failing example as a regression fixture.

| Order | Pilot | Positive check | Reject or flag |
|---|---|---|---|
| 1 | Finite set and finite étale scheme | Functions give contravariant duality with finite-dimensional commutative unital complex C*-algebras and unital ∗-maps. Track the continuous Galois action on geometric points. | Dropping the action over a nonclosed field or extending the duality to matrix algebras |
| 2 | Cantor space | Reconcile C01/C02 under homeomorphism and the specified metric separately. Record uncountability independently. | Converting covering dimension zero to cardinality or Hausdorff dimension zero |
| 3 | Sierpiński space and irrational rotation | Test point specialization with an explicit convention. Distinguish orbit space, action groupoid, quotient stack and crossed product for the rotation. | Deducing equality from the same underlying action |
| 4 | BG and bundle stacks | Check B03/B04 and a trivial action as in WP3. Compare topological and algebraic meanings of BG. | Assigning the stack dimension to its coarse point |
| 5 | Elliptic curve | Check Krull 1, complex 1, real 2, rank 2 of first Betti cohomology and a flat finite-type integral model of total dimension 2 over ℤ. Record the independent moduli calculation. | Adding rank to dimension or inferring a unique integral model |
| 6 | Artin motive of ℚ(i) | Follow the four Langlands worlds with the zero-dimensional source identified. Check the sign character at 5 and 3 and inertia invariants at 2. | Reading the sign from the period or treating 2 as unramified |
| 7 | Special holonomy | Contrast compact G₂ of dimension 14 with a 7-manifold and Spin(7) of dimension 21 with an 8-manifold. | Inferring exact holonomy from a reduction alone |
| 8 | Adelic crown | Distinguish the adèle ring, units, idèle classes, adèle classes and the Riemann sector. Write each action and quotient explicitly. | Treating the proposed absolute shtuka as established by the scaling flow |

For each pilot save the initial discrepancy, expected answer, evidence locator, observed answer, correction or explicit deferral, rerun result and human decision. Run the relevant tests in [LESSONS_LEARNED.md](../LESSONS_LEARNED.md) alongside these pilots. A missing fixture is a coverage gap.

## 5. Rollout beyond the pilots

See the [work plan](POST_PILOT_WORK_PLAN.md#what-is-left-to-do) for what is left to do, its [history](POST_PILOT_HISTORY.md#chart-packets) for the assigned scopes, dependencies and failure tests, and the [chart inventory](review/CHART_INVENTORY.md) for the current evidence.

1. **First commit series.** Capture WP0. Submit the §2 decision separately. Crosswalk the 34 cards and triage the six relations. Take the finite and Cantor pilots through WP1–WP6 before scaling the method. Publish the first matrix diff and measure unresolved components, evidence gaps and review effort.
2. **Complete the vertical slice.** Finish pilots 3–8, the chart inventory and the route. Record dependencies outside the pilots as such. Do not infer acceptance of a whole family from a representative.
3. **Expand by dependency.** Index all 45 family headings as navigation and scope records. Review Q01–Q05 foundations with their first consumers, then O01–O09, O10–O18 and O19–O22 in family-sized commits. Pull in the relevant Q06–Q11 comparisons whenever their endpoints are reviewed. Revisit cross-family arrows when both endpoints are available.
4. **Close coverage.** Reconcile X rows throughout the batches and sweep all T/O/Q/X components again at the end. Recheck names shared by physics, Langlands, operator geometry and absolute proposals. Resolve unmatched data IDs, duplicate aliases, missing sources and unreviewed comparisons or publish them as outstanding.
5. **Release a bounded edition.** Name the accepted subset and publish the rest as drafts with reasons. Compare counts and decisions against the previous snapshot. Retain the ability to reconstruct either version.

Keep each commit focused on an independently checkable decision or family. Include affected IDs, evidence, count changes, tests and remaining issues in the commit or linked review log. Separate schema migrations, data corrections and generated output where the repository remains valid at each step. Otherwise commit dependent changes atomically.

## 6. Who decides and how disagreements close

| Responsibility | Evidence produced |
|---|---|
| Curator | Source concordance, proposed identity decisions, definitions, MSC checks and dependency list |
| Mathematical reviewer | Independent check of hypotheses, citations, counterexamples, status and consequences for neighboring records |
| Maintainer | Reproducible checks, reference migration, generated diff, panel inspection and rollback instructions |
| Project owner | Explicit acceptance of named revisions, scope exclusions and decisions requiring the freeze protocol |

Automation can prepare a review packet. Human judgments require a named reviewer, date, revision and rationale. For a disputed claim record competing readings, strongest available source for each, a test separating them and the exact downstream effects. If no decision is supported, retain the alternatives and block only the affected assertion and its dependents.

**Example issue.** A query calls the forgetful functor nonfaithful because the two lines coincide after forgetting. Attach the two Hom calculations from §2, the affected SN12 and lane entries, and the proposed wording. Close only when the amended rule and its regression test agree, downstream scores have been recomputed or parked, and the reviewer has recorded the decision.

## 7. Acceptance and stopping criteria

| Existing gates | Evidence required to close |
|---|---|
| M1 | All eight pilot packets have reviewed definitions, measurements, edges, hypotheses and precise sources. |
| M2 | Every manuscript name has a traceable disposition, including explicit unresolved entries. No unsupported identity remains asserted. |
| C1–C2 | Per-name and per-principle status is recoverable. Regeneration reproduces totals and alias history. No pending component silently counts as accepted. |
| DS1–DS5 | Rebuild indices, replay redirects, validate scopes and witnesses, and audit realization behavior under the reviewed §2 rule. |
| LN1–LN4 | Check lane specifications, sourced or parked cells, invariance, deterministic computation and the dated change log. |

A batch can be **accounted for** with unresolved entries. A record is **ready for review** only with a complete packet. It is **accepted** only after the applicable gates, human decision and any rendered presentation review. Reject release of the affected subset for a broken reference, inconsistent accepted claims, unjustified identification, lost provenance or an unmarked change in mathematical status. Report the exact failing IDs. Passing structural tests alone cannot close a mathematical gate.

## 8. Verification runbook

Record the checkout SHA and working-tree state. From the repository root run the existing checks separately and retain exit codes and output.

```sh
git rev-parse HEAD
git status --short
python3 scripts/check_coverage.py
python3 scripts/check_absolute_candidate.py
python3 scripts/check_data.py
```

For future prototype data changes, regenerate in a clean review checkout after validating the inputs.

```sh
python3 scripts/build_bundle.py
python3 scripts/check_data.py
git diff --check
git status --short
git diff --stat
```

Inspect the actual diff, including untracked outputs. Repeat generation and compare output hashes. Inspect the affected panels, chart paths and route in both directions. Confirm that IDs, hypotheses, displayed units, draft markers and selection survive navigation.

**Additional checks to implement during this phase**

- Validate raw uniqueness, reference integrity, component coverage, redirect cycles, split ambiguity and MSC membership. Replay migrations from the preceding release.
- Check claim scope, evidence locators, typed endpoints, required parameters and status propagation. Flag incompatible measurements only after matching owners, domains, conventions and hypotheses.
- Test the §2 counterexamples, all eight pilots, witness deletion, invariant conflicts, chart-to-claim coverage and route continuity. Insert deliberately broken copies in tests and confirm the expected error and offending ID.
- Recompute the matrix and derived indices from the stamped inputs twice. Compare results and explain any deviation from the prior release. Archive the checks, issue register, signed decisions and rollback commit with the release manifest.

The first execution milestone is a reproducible baseline, a documented decision on faithfulness and two fully traced pilots. This planning document changes no mathematical records, approvals or frozen behavior.
