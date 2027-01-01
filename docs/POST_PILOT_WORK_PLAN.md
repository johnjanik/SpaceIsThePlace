# Work plan after the eight pilots

State of 1 January 2027 · [What is left to do](#what-is-left-to-do) · [Blocked claims](#blocked-claims) · [What is finished](#what-is-finished) · [R05 migration sequence](#r05-migration-sequence) · [Rules for a packet](#rules-for-a-packet) · [Publication checklist](#publication-checklist) · [History](POST_PILOT_HISTORY.md)

[Coverage matrix](COVERAGE_MATRIX.md) · [Review queue](review/REVIEW_QUEUE.md) · [Release report](review/RELEASE_REPORT.md) · [Stages of the project](WORK_PLAN.md) · [Visualization plan](VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [Canonicalization plan](CANONICALIZATION_AND_CONSISTENCY_PLAN.md) · [Schema](../data/schema/SCHEMA.md)

All packets of this plan are written: C01 to C13 on the charts, R01 to R11 with three second readings on names, relations and the release, and VI00 to VI06 on the viewer. Everything in them is proposed. No claim is accepted, no record was added and no relation has a type. The owner decided on 23 December 2026 to finish the packets first and to review once at the end. No result of that review is recorded yet, and most of this page waits for it.

## What is left to do

<!-- snapshot -->

| What waits | Number | For whom |
| --- | --- | --- |
| Questions: [Names only the author can fix](review/REVIEW_QUEUE.md#2-names-only-the-author-can-fix) | 19 | the owner |
| Questions: [Corrections for the manuscript](review/REVIEW_QUEUE.md#3-corrections-for-the-manuscript) | 5 | the owner |
| Questions: [Rules for the register](review/REVIEW_QUEUE.md#4-rules-for-the-register) | 11 | the owner |
| Questions: [Cards, records, the registry and the viewer](review/REVIEW_QUEUE.md#5-cards-records-the-registry-and-the-viewer) | 22 | the owner |
| Questions: [Open decisions of the packet plan](review/REVIEW_QUEUE.md#8-open-decisions-of-the-packet-plan) | 15 | the owner |
| [Drafts to sign](review/REVIEW_QUEUE.md#6-drafts-to-sign) | 7 | a reader, then the owner |
| [Definitions and notes](COVERAGE_MATRIX.md#45-master-families) behind the names | 798 | a reader, then the owner |
| [Proposed claims](review/RELEASE_CLAIMS.md) | 407 | a reader, then the owner |
| [Blocked claims](#blocked-claims) | 39 | a convention, a definition or a proof |
| [Names that are not settled](COVERAGE_MATRIX.md#rows-that-are-not-settled) | 36 | the owner, a note outside of the repository, or a definition that is not settled yet |
| [Papers and links to open once](review/REVIEW_QUEUE.md#9-papers-and-links-to-open-once) | 12 | somebody with an open network or a library |
| Cells in the [table of the 44 records and the five principles](review/RELEASE_IDS.md) that have no claim or only blocked ones | 10 of 220 | research and review |
<!-- /snapshot -->

### Decisions for the owner

The [review queue](review/REVIEW_QUEUE.md) has every question of the packets once, with an ID and a recommendation. An answer can be the ID and yes.

1. **Name the first accepted claims.** [R10](review/charts/r-10.md#a-first-release) proposes 62 claims. They stand behind the walk from the elliptic curve E01 to its realizations, the comparison of two curves and the Langlands circuit. One number theorist can judge them from two pages, [Pilot 5](review/PILOT_05.md) and [C03](review/charts/chart-03.md). The two later walks, VI01 and VI02, need 22 more, 0333 to 0354. An answer such as “0054 to 0058, first and last name, 2 January 2027, revision 1a2b3c4” is enough. The [README](../README.md#how-to-contribute) says how to find the revision of a page.
2. **Settle the ambiguous names.** Eleven answers in [section 2](review/REVIEW_QUEUE.md#2-names-only-the-author-can-fix) settle all 14: differentiable-spaces, fractals, entropy, f1-schemes, noncommutative-schemes, quantum-groups, higher-moduli, nc-threefolds, niemeier-moduli, configuration-spaces and relation-words.
3. **Sign, change or refuse the seven drafts** in [section 6](review/REVIEW_QUEUE.md#6-drafts-to-sign). The format for typed applications comes first, because the six live relations, the two cubics and the signatures of VI02 and VI03 refer to it.
4. **Answer the rest of the queue.** One answer replaces CLM-0036, which is false as it stands, see [claim-words](review/REVIEW_QUEUE.md#claim-words). Five questions are new on 30 December: [four-panels](review/REVIEW_QUEUE.md#four-panels), [blocked-arrows](review/REVIEW_QUEUE.md#blocked-arrows), [physics-lines](review/REVIEW_QUEUE.md#physics-lines), [relative-lane](review/REVIEW_QUEUE.md#relative-lane) and [intake-records](review/REVIEW_QUEUE.md#intake-records).
5. **Choose additions.** [R11](review/charts/r-11-additions.md) offers 42 sentences on results that the atlas does not mention yet. The queue recommends 18 of them, see [autumn-additions](review/REVIEW_QUEUE.md#autumn-additions).
6. **Decide how to share the project notes.** The names X10-032, X10-035 and X10-040 depend on three notes that are not in the repository, and 17 reviews cite passages of these notes. [R16](review/charts/r-16.md#source-checks) checked all three supplied copies. Ulam.ai is online. The two project manuscripts still need a public source if they can be shared. The queue names the notes and the reviews, see [notes-online](review/REVIEW_QUEUE.md#notes-online) and [gaussian-note](review/REVIEW_QUEUE.md#gaussian-note). The open questions of [R08](review/charts/r-08.md#open-questions-for-a-person) and [R09](review/charts/r-09.md#open-questions-for-a-person) say what to compare.
7. **Say whether the content stage S3 begins.** It was put off until the data of the matrix are in. Every row of the matrix has a component now.

### Reading

No review by a mathematician is recorded yet. [Section 7 of the queue](review/REVIEW_QUEUE.md#7-readers) names a kind of reader for every page and what to look at first. This order makes the results usable soonest:

1. The 62 claims of the first release, for a number theorist.
2. The typed rows of [VI01](review/visualization/VI01_SIGNATURES.md), [VI02](review/visualization/VI02_SIGNATURES.md), [VI03](review/visualization/VI03_SIGNATURES.md) and [VI06](review/visualization/VI06_SIGNATURES.md), and the rows `analytify` and `intmodel` of [R05](review/charts/r-05.md#six-applications). The first walk of the viewer, from E01 to E02, rests on `analytify`. The files of these two rows also propose five reasons for empty lanes. The viewer shows all these pictures already, with a preview mark. The [visualization plan](VISUALIZATION_INTEGRATION_WORK_PLAN.md#5-delivery-sequence-and-ownership) also asks for somebody who has not worked on the viewer and who says whether each picture shows the intended distinction.
3. The corrections with the label false in the packets on names, first in [R06](review/charts/r-06.md), [R07](review/charts/r-07.md) and [R08](review/charts/r-08.md). The label says that the earlier words were false.
4. The announced results in [R11](review/charts/r-11.md#what-was-announced). Claude took part in some of these proofs, and all readers of that packet were Claude models, so a person should look there.
5. The formal statements behind [SX20](SUPPLEMENTAL_10_CONJECTURES.md#sx20), [SX21](SUPPLEMENTAL_10_CONJECTURES.md#sx21) and [SX22](SUPPLEMENTAL_10_CONJECTURES.md#sx22), see [formal-proofs](review/REVIEW_QUEUE.md#formal-proofs).
6. The content that came from the prototypes: the texts of the chart cards, the values in [section 5 of LANES.md](LANES.md#5-pilot-fixture--m1-records-in-default-lanes) and the nine steps of the prime route. The [design freeze](DESIGN_FREEZE.md#4-open-items-assigned) keeps them as drafts until a person signs them.
7. The definitions and notes behind the names, 798 reviews with drafts for the five principles and the four languages. The [release rule](COVERAGE_MATRIX.md#review-and-release-rule) of the matrix asks for both in every row. The [matrix per ID](review/RELEASE_IDS.md) has no column for the languages yet.

### Work that needs no decision

1. **Last reading of R11.** An independent reading of the three finished pages began on 29 December 2026 and stopped without a result.
2. **Blocked principles.** [R16](review/charts/r-16.md) lists the ten requirements for A12 and MA10. First construct a comparison for the unit and sign lines with descent at 3 and inertia at 2. The three intake records now have five proposed principles each. The [matrix per ID](review/RELEASE_IDS.md) shows every cell.
3. **What analytification loses.** Two review notes say it, and a claim on the relation `analytify` should.
4. **Evidence for the lanes.** The seven rules LN-I01 to LN-I07 in [LANES.md](LANES.md#identifications-intra-principle-glue) wait for a source with its place, and then for a reader. E01 needs LN-I02 first. The [manifest of E01](review/visualization/E01_MANIFEST.md#missing-evidence) also asks for a reason for the empty complex lane of E01. The file of the row `analytify` proposes one, and a reader has to judge it.
5. **A page to sign for the twist.** The comparison of the two curves has claims and no page with rows to sign, and neither have the table of dimensions and the questions of the wheel. The viewer keeps the preview mark on the comparison until its file names a reviewer. On the table and the questions it shows no mark, although nobody has reviewed them.
6. **Texts to open once.** [Section 9 of the queue](review/REVIEW_QUEUE.md#9-papers-and-links-to-open-once) names papers whose numbers or statements were compared with search results only. The list [Not opened](review/charts/r-11.md#not-opened) in R11 is a part of it.
7. **One installation for both packages.** The guide of the viewer plans npm workspaces, so that one command at the root installs everything.
8. **Parts of the frozen grammar that exist in the prototypes only.** The interiors of the motivic and the Galois world, the bars and the frame matrix that show how the wheel is turned, the circuit badges and the crown banner of the scaffold, the metric spacing of the floors, and the two-finger gestures on Apple devices that zoom and turn the lens. Sections 1 and 2 of the [design freeze](DESIGN_FREEZE.md#2-the-frozen-grammar) name all of them. The cards of the two worlds already speak of a double click, and nothing opens in the viewer.
9. **Two demo numbers without their label.** The inspector prints the breadth of C01 and of F01 as plain numbers, see [Demo numbers](#blocked-claims).

### Devices

All nine browser suites passed in Chromium on 1 January 2027, with software rendering. For everything that was built since 22 December no test in WebKit or on a physical iPad is recorded. No session in a physical headset is recorded at all, only that the flat page loads in the browser of a Quest. The commands stand in the [guide of the viewer](../packages/atlas-web/README.md).

1. The suites in WebKit. Eight of the nine accept `--browser=webkit`, and the ninth needs the emulated headset in Chromium.
2. An iPad in both orientations, with touch, long texts, links and the Back button.
3. A Meta Quest, with passthrough, comfort, haptics, hand tracking and 72 Hz.
4. The frame rate on real hardware. The [checklist](review/visualization/CHECKLIST.md#measured) has draw calls and times of script only.
5. The development plugin on macOS. The app does not start with it there, see [ADR 0001](adr/0001-s0-iwsdk-compatibility.md), addendum 2.

### After a signature

| After | What follows |
|---|---|
| Any answer in the queue | The steps of [section 11 of the queue](review/REVIEW_QUEUE.md#11-after-an-answer): change the page, the card or the claim, set the state of the names and move the question to section 10. |
| Accepted claims | Each claim gets its reviewer and the date, and the commit names the revision that was read. Then the report and the app are built again. |
| Typed applications | Schema 0.1.3, once the owner has signed the format. Then one application for each of the six live relations in the [order below](#r05-migration-sequence), beginning with `classif`. A mathematical reviewer signs each one. |
| Realizations that count | A reviewer signs each entry of the list. Then a generator computes the lane of realization breadth. Seven cards change their number or lose it, and the computed values replace four blocked claims. |
| Nodal and cuspidal cubic | The records E07 and E08 with ten claims. The three relations of type ET05 follow with four more claims. The draft on typed applications proposes that they wait for schema 0.1.3. |
| Signatures of VI01, VI02, VI03, VI06 and of the two rows of R05 | The viewer drops the preview marks of the packet that was signed. If the owner also wants live relations from E01 to E05 and to E06, they need claims of their own and an entry in the [design freeze](DESIGN_FREEZE.md#5-amendment-protocol). |
| A dated revision of the edge registry | Subtypes for colimits, for the compactification of a physical theory and for the duality of physical theories, and the note that instance-of does not compose with itself. The questions are [colimit](review/REVIEW_QUEUE.md#colimit), [relation-types](review/REVIEW_QUEUE.md#relation-types) and [instance-chain](review/REVIEW_QUEUE.md#instance-chain). |
| The device tests, the signatures and accepted claims for all five walks | Unit G of the [visualization plan](VISUALIZATION_INTEGRATION_WORK_PLAN.md#5-delivery-sequence-and-ownership) can close, because it needs the units C to F. Its last step is the [release demonstration](VISUALIZATION_INTEGRATION_WORK_PLAN.md#6-verification-and-release). A reviewer walks through a fresh build and explains every crossing from the evidence on the screen. The unit records what is accepted, the performance, the open gaps and a revision to return to. The performance report needs the devices only. |

### Later stages

The [parent plan](WORK_PLAN.md#34-milestones-and-tests) defines the stages.

| Stage | State | What is left |
|---|---|---|
| S0 to S2 | finished, three items open | The [design freeze](DESIGN_FREEZE.md#1-the-work-plans-open-decisions-resolved) puts four panels on one screen, and the viewer shows one view at a time, see [four-panels](review/REVIEW_QUEUE.md#four-panels). Some parts of the frozen grammar exist in the prototypes only, see item 8 of the [work that needs no decision](#work-that-needs-no-decision). S1 also asks for aliases and variance in the core, which wait for fields in the schema, see the row Derived data. |
| S3 · Content | waits for the owner | More records with their claims, Langlands circuits on the floors of points and curves, links to physics, the crown around the adèle class space, citations and mathematical text. The elliptic circuit of VI06 is a first piece. |
| S4 · Headset | begun | Spatial panels, the plugin on macOS, a smaller first load, a decision on the pinned version of the IWSDK after tests on real devices, and the acceptance on a physical Quest. The session, the controllers and an emulated test exist. |
| S5 · Release | not begun | Performance, an accessible mode without a headset, checks on a physical iPad and Quest, a static deployment, documentation, licensing and mathematical typography. The file [CITATION.cff](../CITATION.cff) already names a version 1.0.0 of 26 December 2026, while both packages say 0.1.0 and no tag marks a revision. |
| Derived data | not begun | A generator for the lane of forgetful depth, after the answer to [forgetful-depth](review/REVIEW_QUEUE.md#forgetful-depth) and a reviewed list of steps. The classes of sameness with the queries of [DATA_STRUCTURE.md](DATA_STRUCTURE.md#2-standard-queries). Aliases and variance in the [core](../packages/atlas-core/README.md), which wait for fields in the schema. |
| Design | open items | The Point and Representation Lens with schema 0.2, and a field in LANES.md that says under which sameness a lane is invariant, see [section 4 of the design freeze](DESIGN_FREEZE.md#4-open-items-assigned). |
| Stacks Project | pilot | The [extract](../data/corpus/stacks/corpus.jsonl) follows the tags that the atlas cites. The whole text can follow once the pilot has shown its use. |
| Lean | not begun | L0 to L5 of the [parent plan](WORK_PLAN.md#4-lean-formalization-conditional-research-track), beginning with an audit of what Mathlib has. |

## Blocked claims

[Every blocked claim](review/RELEASE_CLAIMS.md) has its reason, and the table under [What is left to do](#what-is-left-to-do) counts them. Seven chart arrows have blocked claims only: global/gestalt, absolute/toGestalt, absolute/gestaltSh, absolute/f1Sh, physical/sdual, physical/kwa and physical/kwb. The viewer marks them like all others, see [blocked-arrows](review/REVIEW_QUEUE.md#blocked-arrows).

| Subject | Claims | What would settle them |
|---|---|---|
| Spectral dimension of the finite algebra F02, and covering dimension of the adèle class space A05 | 0011, 0166 | Nothing for now. The queue recommends to leave both blocked, see [f02-triple](review/REVIEW_QUEUE.md#f02-triple) and [covering-dimension](review/REVIEW_QUEUE.md#covering-dimension). |
| Moduli dimension | 0034, 0098, 0141, 0242 | A moduli problem and a convention for its quotient. For 0098 the queue recommends a classifier, see [sign-motive](review/REVIEW_QUEUE.md#sign-motive). |
| Dimension of the automorphisms | 0036, 0188 | For 0036 the new words of [claim-words](review/REVIEW_QUEUE.md#claim-words). For 0188 a definition of the full automorphism object of the adèle class space. |
| Breadth of realization and number of worlds | 0035, 0042, 0051, 0059, 0099, 0142, 0167, 0168, 0243 | The draft on [realizations that count](review/PROPOSAL_R04_MANIFESTATIONS.md). It replaces 0059, 0099, 0142 and 0243 and leaves the others blocked. |
| Absolute constructions | 0173, 0174, 0183, 0184, 0185, 0187 | A global construction and compatible functors. [MA18](OBJECTS_22_SHTUKAS.md#ma18) has numerical axioms. [R16](review/charts/r-16.md) distinguishes them from the geometric requirements. |
| A12 · global coefficients | 0437, 0438, 0439, 0440, 0441 | Specify global modifications, tensor operations, rank comparisons, families and localization with descent. |
| MA10 · common base | 0442, 0443, 0444, 0445, 0446 | Construct the base, lift rescaling, define dimension and equivalence, and compare all three realizations. |
| General correspondences | 0282, 0312 | For 0282 a proof of the transport between arbitrary fibers that Frenkel and Gaitsgory predict. For 0312 first a precise statement, with the group, the marked curve, the measure and the domains, and then a proof. |
| Quantum geometric equivalence | 0300 | A proof was announced in October 2026 and is not refereed, see [R11](review/charts/r-11.md#what-was-announced). |
| Predictions of physics | 0307, 0308, 0309 | A mathematical definition of the four-dimensional theories and of their boundary conditions, then a proof. They stay outside of every theorem path. |

**Demo numbers.** Some records stand on the wheel by numbers that only illustrate it. The [matrix per ID](review/RELEASE_IDS.md) lists all twelve. The inspector calls ten of them demo only, and prints the breadth of C01 and of F01 without this label. The draft on realizations replaces or removes the nine for realization breadth. The three for moduli dimension, on H01, M04 and R04, stay until the claims 0141, 0098 and 0034 are settled or the owner takes them out.

## What is finished

[R16](review/charts/r-16.md) documents the requirements for the two proposals. This completes the review of the six remaining cards. Every unresolved principle still counts as blocked.

[R15](review/charts/r-15.md) completes B01, H02, Z20 and DG11 within the existing scopes. The broader holonomy and 𝔽₁ questions remain open.

[R14](review/charts/r-14.md) completes the elliptic comparison. The claims await review and the intake records still await registration.

[R13](review/charts/r-13.md) completes the five principles for M03 through M09. The new claims await review.

[R12](review/charts/r-12.md) adds the five principles to eight records on the adèle route. The two stabilizers and the coefficient convention await independent review.

The [matrix](COVERAGE_MATRIX.md#packets) lists every packet with its result. All 795 rows have components, all 40 chart arrows and all 44 records have claims, and all 13 identity paths have evidence of their own. The [checklist](review/visualization/CHECKLIST.md) has the seven visualization packets, which make the units A to F of the visualization plan. The table shows the last round, from 23 to 29 December 2026. Its numbers are those of the day on which a packet was published.

| Packet | Result | Next review |
|---|---|---|
| [R06](review/charts/r-06.md) | 185 intake rows, O01 to O09 and the supplementary names attached to them, 185 new components. 66 corrections in 56 reviews and 6 outside them, each with a reason and a check. | Read the corrections and decide the [open questions](review/charts/r-06.md#open-questions-for-a-person). |
| [R07](review/charts/r-07.md) | 180 intake rows, O10 to O18 and the supplementary names attached to them, 197 new components. 91 corrections in 73 reviews and 2 outside them, each with a reason and a check. | Read the corrections and decide the [open questions](review/charts/r-07.md#open-questions-for-a-person). |
| [R08](review/charts/r-08.md) | 172 intake rows, O19 to O22, Q09 to Q11 and the supplementary names attached to them, 176 new components. 62 corrections in 46 reviews and 3 outside them, each with a reason and a check. | Read the corrections and decide the [open questions](review/charts/r-08.md#open-questions-for-a-person). |
| [R09](review/charts/r-09.md) | 140 intake rows of Q06 to Q08 and the remaining supplementary names, 180 new components. 172 corrections in 86 reviews and 74 outside them, each with a reason and a check. | Read the corrections and decide the [open questions](review/charts/r-09.md#open-questions-for-a-person). |
| [R09b](review/charts/r-09b.md) | 406 names that R09 left open, read again: 369 resolved, 20 partial, 17 ambiguous. 88 new reviews and 547 changes, then 470 changes after all reviews were read side by side, each with a reason and a check. | Read the general definitions and decide the [open questions](review/charts/r-09b.md#open-questions-for-a-person). |
| [R03b](review/charts/r-03b.md) | 73 intake rows of Q01 to Q05, 122 new components. 56 corrections in 33 reviews and 4 outside them, each with a reason and a check. | Read the corrections and decide the [open questions](review/charts/r-03b.md#open-questions-for-a-person). |
| [R02b](review/charts/r-02b.md) | 45 intake rows of T01 to T45, 0 new components. 18 corrections in 13 reviews, each with a reason and a check. | Read the corrections and decide the [open questions](review/charts/r-02b.md#open-questions-for-a-person). |
| [R05 contract](review/AMENDMENT_DRAFT_R05_APPLICATIONS.md) | A format for typed applications, tried on all six relations, with a broken copy for every rule. | Owner: the format. Mathematical reviewer: each application. |
| [R04 roster](review/PROPOSAL_R04_MANIFESTATIONS.md) | A rule and a list of manifestations from which breadth can be counted. | Owner: the rule and the list. |
| [R07 registration](review/PROPOSAL_R07_CUBICS.md) | The nodal and the cuspidal cubic, drafted as records with exact limits. | Owner: the registration. Mathematical reviewer: the statements. |
| [R10](review/charts/r-10.md) | [Release report](review/RELEASE_REPORT.md), [matrix per ID](review/RELEASE_IDS.md) and [every claim in words](review/RELEASE_CLAIMS.md), a test that removes witnesses, a rehearsed first release, and [one page with every open question](review/REVIEW_QUEUE.md) and a recommendation for each. | Owner: answer the questions by ID, then name the accepted subset. |
| [R11](review/charts/r-11.md) | 113 sentences that call something open or unknown, compared with the results announced up to 29 December 2026: 56 still open, 16 touched by an announced result, 7 corrected, 21 questions of the project, 13 with nothing open. 18 corrections in 16 reviews and one page head, each with a reason, and 42 additions to choose from. | Read the corrections and decide the [open questions](review/charts/r-11.md#open-questions-for-a-person). |

## R05 migration sequence

The [draft on typed applications](review/AMENDMENT_DRAFT_R05_APPLICATIONS.md) does step 1 for all six relations. It waits for the owner. The current validator checks optional type references, valid family/subtype pairs, parameter containers and a nonblank ET05 family name. It cannot infer semantic validity from those fields.

1. **Specify.** Write the role signatures for the six [legacy relations](../data/relations/edges.json) using the registry audit. Define participant kinds, cardinalities, repeated and ordered positions, variance, compatible bases, coefficients and required witness types. Identify any unrepresentable roles before requesting a schema amendment.
2. **Validate.** Obtain the required [freeze amendment](DESIGN_FREEZE.md) for schema changes. Add machine checks and positive and negative fixtures together. Reordering named roles must preserve meaning. Swapping an ordered input or an input with the output must fail. Test an unknown ambient family, a missing comparison, a changed prime and an attempted merge without completeness evidence.
3. **Migrate.** Keep public IDs stable. Publish one independently reviewed decomposition at a time with its tests and dependent views. Require all six to pass the audit before considering mandatory typing. A supported chart edge is no shortcut to a typed relation.

| Relation | Roles and evidence | Reject |
|---|---|---|
| `classif` | ET10 · CLM-0077 · family E01 over Spec ℚ, map from the base to E04 | Reading the E04 → E01 display link as that map |
| `analytify` | ET09 then ET03 · CLM-0076 · scalar extension, intermediate curve and analytic output E02 | Automatic rational descent or selection of a lattice |
| `intmodel` | ET07, ET09, ET04 · CLM-0075 · chosen E03, generic fiber and identification with E01 | Uniqueness from generic-fiber recovery |
| `mapstack` | ET07 and ET12 · CLM-0049–0050 · fixed curve and B03, comparison with B04 on tests | Dropping the curve or deriving classification from a dimension change |
| `holonomy` | ET08 and ET06 · CLM-0149–0156 · reduction, connection, holonomy up to conjugacy | Inferring equality from containment |
| `flowglue` | ET07 and ET09 · CLM-0115, 0119–0120, 0123 · M05 coefficient from M04, return action, A08 base and A10 output | Substituting A08 for A10 or deriving Frobenius from period alone |

Rerun mapstack, intmodel, analytify, classif, holonomy and flowglue against the [original relation tests](CANONICALIZATION_AND_CONSISTENCY_PLAN.md#wp5--reconcile-the-running-prototype-with-the-review). For SN12 distinguish equality of images from injectivity and surjectivity on Hom sets, conservativity and essential injectivity. Preserve the two counterexamples in the parent plan. Where a claim changes, trace dependents and invalidate affected approvals.

## Rules for a packet

### Assignment contract

Each C packet owns the edges that the [table of the chart packets](POST_PILOT_HISTORY.md#chart-packets) lists. The first packet of a chart also owns its world cards, operations and dots unless this table gives them to another one. Use one short branch and one review file per packet under docs/review/charts/. Suggested dispatch names are chart-01 through chart-13. The **curator** drafts the packet, an independent **mathematical reviewer** checks its scope and sources, the **maintainer** integrates and tests it, and the **owner** decides acceptance against a revision. Record assignee, base SHA, reviewer, state and next dependency at the top of each packet.

For each occurrence record the chart and JSON path, displayed wording, source intake and component IDs, MSC justification, endpoint types, direction, variance, parameters, base and coefficients, construction, precise citation, proof status, edit status, reverse reading, counterexample or boundary case, dependencies and downstream consumers. Map each sentence to claims, a labeled illustration, navigation or an explicit unresolved issue. Preserve the five principle cells and assess Grothendieck, Tannakian, Connes and Scholze readings independently. Keep shadows, functors and lenses distinct.

**Parallel work.** Draft evidence in disjoint files. Use local labels in drafts. A single integrator assigns unused claim IDs against current main and serializes changes to the streams, generated files and shared charts. Rebase before publication. Never reserve IDs by guessing offsets. No draft may leave dangling references on main.

**Atomic publication.** In the same commit publish each new chart claim, every corresponding support reference on its exact chart edge, necessary card corrections, tests, regenerated bundle, inventory and coverage delta. Preserve unrelated references. Use a flat domain selector when a predicate repeats on a subject. Include identity where valid, then prime or other discriminating parameters. Only odd is currently valid for primeClass. A future field-relative split/inert selector needs a reviewed schema, validator and negative fixtures first. Keep purely navigational notes separate from mathematical assertions. Missing evidence remains visible.

### Data contract for every packet

- Use the [adopted ET registry](review/GPT_PROPOSAL_ET_REGISTRY.md) and [machine vocabulary](../data/entities/edgetypes.json). Propose a subtype per mathematical occurrence. Preserve the reason when no subtype fits. Additions require a dated revision. An occurrence table may document a proposal before the schema can encode it.
- Distinguish source identity, mathematical application and displayed traversal. List each participant’s role, context, multiplicity, order where meaningful, witness and claim references. A chart may summarize several occurrences. Keep chart `support` bidirectional and actual relation `etypes` separate. Never insert a family label as proof.
- For ET01, use a common domain, evidence of implication and a counterexample to the converse for strict containment. For overlaps provide a joint witness, and for disjointness an incompatibility proof. Keep unresolved intersections visible. Preserve the distinction between ET02 binding, ET03 forgetting structure and ET10 classification.
- In ET04 and ET06 comparisons state the SN notion, base, output comparison and applicable invariance claim. Equal outputs require a matching completeness result to identify inputs. Reconstruction needs its own evidence. Record ET11 spans with both legs and their middle object. ET12 requires ordered paths and a specified equality, isomorphism or higher comparison.
- Preserve the four distinct parking reasons and the [lane conventions](LANES.md). The five questions guide inspection. A plotted distance, a shared floor or a finite list of arrows cannot certify reconstruction.

### Specific consistency risks

1. **Direction and scope.** Preserve C01’s finite-order restriction. The abelian reciprocity endpoints run from Hecke to Galois and M04 traverses them in reverse. Recheck topology, coefficients and reciprocity with a character distinct from its inverse.
2. **Names across charts.** [LI05](CLASSIFIERS_07_GEOMETRIC.md#li05) belongs with localarith/fsparam and geomize. C08 uses the complex formal disc with X09-003 and X06-024. Preserve their partial comparisons. C11 distinguishes LI08 from LI09 even though both refer to Q07-008.
3. **Caption versus claim.** Global/modularity includes several assertions beyond the two supported identities. Global/etale mentions E01 while the h1e dot uses h1E. Trace the passage to the motive explicitly. A reference to a special case cannot validate a general caption. Conversely, absolute/periods is dashed with established negative evidence. Physical/kwa and kwb are solid and describe physical constructions. No inference may derive proof status from line style.
4. **Missing subject types.** Schema 0.1.2 still permits record, edge, chart-edge and route-step subjects. A world, drawer operation, zoom column or route link has no standalone claim subject. Use an occurrence table in the packet to cite precise existing subjects or mark the gap. Never attach evidence to an unrelated arrow. Propose a versioned change only if a required assertion cannot be represented faithfully.
5. **Release and status.** Only supported claims that a person has reviewed may feed a released theorem path. A complete inventory and human approval are separate milestones. The mathematical status of a claim stays independent of its review status, also when the claim is blocked.

### Stacks Project references

The [corpus](../data/corpus/stacks/corpus.jsonl) is a separate reference collection pinned to `c304430680067bbf297f5de395d173e0d2e42e3a`. It has 21,489 indexed tags, 23 cited seeds and nine other direct references. Keep it outside the app bundle. Its scope follows citations needed by the roster. Whole-corpus exploration is a later option.

1. Cite the permanent URL, exact statement and applicable hypotheses. Distinguish a section heading, definition, example and theorem. Check meaning against the primary source even when the tag resolves. For example, distinguish [stack dimension](https://stacks.math.columbia.edu/tag/0AFN), [quotient-stack dimension](https://stacks.math.columbia.edu/tag/0AFR) and [relative fiber dimension](https://stacks.math.columbia.edu/tag/0DRG).
2. Before publishing a draft, compare recognized citations across data, docs and scripts with the stored seeds. A newly cited tag in a Markdown draft can change the corpus. The integrator regenerates it in the same commit when the seed set changes. Use the [schema procedure](../data/schema/SCHEMA.md) and a clean Stacks checkout at the recorded revision. Preserve both licensing files and review the generated diff.
3. Keep extracted references distinct from logical proof dependencies. Promote a relevant passage through the crosswalk, a registration decision if a new identity is needed, and separately reviewed claims. No automatic promotion from corpus membership.

## Publication checklist

1. Record branch, exact starting SHA, affected IDs and unresolved prerequisites. Check the register, manuscript and primary theorem locators. State what each source establishes at the selected parameters.
2. Include a positive example and a deliberately broken copy with the expected failing ID. Test reverse traversal and downstream effects. Give an explicit pending reason wherever the schema, evidence or review is incomplete.
3. Integrate linked data and run the following from a clean checkout. Check for citation changes first. When needed, run `python3 -I scripts/build_stacks_corpus.py /path/to/stacks-project` before validation. Regenerate the bundle after any app JSON change, including derived views. Review generated differences before committing.

~~~sh
set -eu
git rev-parse HEAD
git status --short
python3 scripts/build_review_view.py
python3 scripts/build_evidence_view.py
python3 scripts/build_bundle.py
python3 scripts/check_visualization_manifest.py --write
python3 scripts/check_pilot_05.py --write
python3 scripts/check_data.py
python3 scripts/check_chart_inventory.py --write
python3 scripts/build_release_report.py --write
for check in scripts/check*.py; do
    python3 "$check"
done
git diff --check
git diff --stat
git status --short
~~~

4. For corpus changes confirm exact seed plus direct-reference closure and resolve deeper references in the index. Repeat generation and compare hashes. Verify that unrelated chart evidence, route links, the h1E empty socket, ghosts, parked measurements and IDs survived. Follow [the fixture inventory](review/PINNED_FIXTURES.md) for rendered tests. Apply the dated freeze procedure before changing frozen counts or behavior.
5. In the coverage update record the delta for source parents, components, distinct claims, supported occurrences, blocks and human decisions. Attach test results and the reviewer/date/revision. Roll back an invalid publication as one unit and regenerate against the preceding valid state.

**Stopping rule.** A packet may finish with named, justified gaps. An unsupported inference, a silently widened theorem, a broken reverse reference or an unresolved contradiction blocks release of the affected subset. None of these gates requires building new XR features or beginning Lean formalization.
