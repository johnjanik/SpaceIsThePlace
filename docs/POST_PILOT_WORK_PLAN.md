# After the eight pilots · chart review and mathematical consistency

21 December 2026 · [Inventory](review/CHART_INVENTORY.md) · [Coverage](COVERAGE_MATRIX.md) · [Parent plan](CANONICALIZATION_AND_CONSISTENCY_PLAN.md) · [Schema](../data/schema/SCHEMA.md)

## First dispatch · 21 December 2026

| Packet | Result | Handoff |
|---|---|---|
| [R01](review/charts/r-01.md) | Accepted registration history replayed. Split contexts and cycles tested. | R04 retains unresolved measurements. |
| [R02](review/charts/r-02.md) | All 45 headings indexed. T43 has a proposed comparison only. | R03 and R06 may use the family index. |
| [C01](review/charts/chart-01.md) | Four abelian edges and all four M04 overlay traversals carry scoped support. | C02 and C03 must preserve the arithmetic convention. |
| [C04](review/charts/chart-04.md) | Three function-field edges distinguish a bijection from a one-way decomposition. | C05 checks factors with geometric Frobenius. |
| [C06](review/charts/chart-06.md) | Three local edges bind monodromy, geometric reciprocity and additive character. | C07 must track the loss of monodromy. |
| [C11](review/charts/chart-11.md) | Research draft with separate level formulas and exact checks. | C08 must settle critical shift, lacing and sign before integration. |

Published packets await independent review. The snapshot below predates these changes. The current [coverage matrix](COVERAGE_MATRIX.md) counts 170 components across 128 parents and 21 supported edges out of 40. At this checkpoint 667 intake parents still lack a crosswalk entry.

## Scope and starting decision

Start with **C01, the abelian M04 path**. Assign C04, C06 and C11 independently alongside it. They cover different charts and exercise three different problems in the data model. Keep the existing schema until a concrete example demonstrates an unmet need. This is a data and documentation review under the existing design freeze.

The audit reads authored JSON, the claim and component streams, the register and the linked review packets at [63ed724](https://github.com/johnjanik/SpaceIsThePlace/commit/63ed7248eff1844b1dee5a074f4469b827d40806e5ec757b4d8c26b0af404d27). Counts below are a fixed comparison point. The generated inventory tracks subsequent revisions. This pass checks traceability and internal consistency. Verifying the cited theorems against primary sources and inspecting the rendered panels are tasks in the packets below.

## Findings that determine the order

| Surface | Observed | Consequence |
|---|---|---|
| Chart graph | 10 charts, 40 edges. 11 have claim references, 29 are unreviewed, none marked navigation. Only global (6/9) and absolute (5/5) have references. | Review all 40. The 29 gaps include 9 two-ended drawings. Check both readings separately. |
| Evidence | 28 chart-edge claims. 13 concern global/flow alone. Across all 188 claims, 167 are reviewer-ready and 21 blocked. No accepted claims. DEC-0000 accepts the 34-ID baseline. | Count distinct edges, assertions and approvals separately. A supported edge can state a limitation. |
| Paths | 13 overlay links. All nine global occurrences have identity-scoped evidence. The four abelian M04 links have none. 14 filled dots and one deliberately empty global/h1e/dyn slot. | Identify each occurrence by chart, identity and edge. Preserve the empty slot. No borrowing support by matching an edge name. |
| Other displayed material | 34 world occurrences, four operations, seven zoom columns. The 44 live records are a separate population. | Include cards, drawers and zoom states even when no graph arrow is drawn. Keep the mixed-motives column and two absolute worlds marked as ghosts. |
| Direct claims | 32/44 live IDs have record subjects. DG11, Z20 and all ten wave 1 additions lack direct record claims. All six relations and all nine route steps have claims. | Review the two definitions, assign the ten additions below and inspect every link, including the final branches. A step claim alone does not certify the reverse reading. |
| Intake | 795 rows have draft links, zero finalized. 120 crosswalk components reach 79 distinct parents. 17 components resolved and 103 partial. | 716 parents lack a component entry. Their draft reviews remain usable. The number of future components is unknown. |

### Specific consistency risks

1. **Direction and scope.** In abelian/reciprocity the stored endpoints run from Hecke to Galois. The M04 overlay runs from Galois to Hecke. This is intentional traversal of a two-ended drawing. The caption says “without scope” while the witness is finite order. Specify character class, topology, coefficients and reciprocity convention for each direction. Test a character whose inverse differs. A sign line alone will miss a reversal.
2. **Names across charts.** [LI05](CLASSIFIERS_07_GEOMETRIC.md#li05) concerns the Fargues–Fontaine curve and spectral action. Its first chart consumers are localarith/fsparam and geomize. The chart called localgeom uses loop representations and opers on a formal disc. Start there with X09-003 and X06-024 as search anchors. Record a missing component if their existing reviews do not cover the comparison. Do not assign by position in the ten-chart list. Q07-008 already has two reviews, LI08 and LI09.
3. **Caption versus claim.** Global/modularity includes several assertions beyond the two supported identities. Global/etale mentions E01 while the h1e dot uses h1E. Trace the passage to the motive explicitly. A reference to a special case cannot validate a general caption. Conversely, absolute/periods is dashed with established negative evidence. Physical/kwa and kwb are solid and describe physical constructions. No inference may derive proof status from line style.
4. **Missing subject types.** Schema 0.1.1 permits record, edge, chart-edge and route-step subjects. A world, drawer operation, zoom column or route link has no standalone claim subject. Use an occurrence table in the packet to cite precise existing subjects or mark the gap. Never attach evidence to an unrelated arrow. Propose a versioned change only if a required assertion cannot be represented faithfully.

## Assignment contract

Each C packet owns the listed edges. Each chart's first packet also owns its world cards, operations and dots unless delegated below. Use one short branch and one review file per packet under docs/review/charts/. Suggested dispatch names are chart-01 through chart-13. The **curator** drafts the packet, an independent **mathematical reviewer** checks its scope and sources, the **maintainer** integrates and tests it, and the **owner** decides acceptance against a revision. Record assignee, base SHA, reviewer, state and next dependency at the top of each packet.

For each occurrence record the chart and JSON path, displayed wording, source intake and component IDs, MSC justification, endpoint types, direction, variance, parameters, base and coefficients, construction, precise citation, proof status, edit status, reverse reading, counterexample or boundary case, dependencies and downstream consumers. Map each sentence to claims, a labeled illustration, navigation or an explicit unresolved issue. Preserve the five principle cells and assess Grothendieck, Tannakian, Connes and Scholze readings independently. Keep shadows, functors and lenses distinct.

**Parallel work.** Draft evidence in disjoint files. Use local labels in drafts. A single integrator assigns unused claim IDs against current main and serializes changes to the streams, generated files and shared charts. Rebase before publication. Never reserve IDs by guessing offsets. No draft may leave dangling references on main.

**Atomic publication.** In the same commit publish each new chart claim, every corresponding support reference on its exact chart edge, necessary card corrections, tests, regenerated bundle, inventory and coverage delta. Preserve unrelated references. Use a flat domain selector when a predicate repeats on a subject. Include identity where valid, then prime or other discriminating parameters. Only odd is currently valid for primeClass. A future field-relative split/inert selector needs a reviewed schema, validator and negative fixtures first. Keep purely navigational notes separate from mathematical assertions. Missing evidence remains visible.

## Chart packets

The numbers in the third column partition the **29 currently unreviewed edges**. C03 and C13 also revisit all 11 supported ones. Prerequisites govern integration. Source reading and draft work can start earlier.

| Packet and owner specialty | Chart and exact edge IDs | Gaps | Needs | Required result and failure test |
|---|---|---:|---|---|
| C01 · class field theory | abelian · real, reciprocity, heckeL, flow | 4 | Pilot 6 | Follow M04, M05, M07, M08 and A10. Check both reciprocity directions, primes 2, 3 and 5 and a non-self-inverse character. Reject an abelian reference targeting global/flow. |
| C02 · analytic number theory | abelian · motL, trace | 2 | C01 | Compare the direct and Hecke routes with the same local factors and completion. Specify test functions and trace interpretation. Reject an inference of RH from the dictionary. |
| C03 · automorphic forms | global · converse, shimura, congruences. Recheck explicit, hasseweil, etale, modularity, flow, gestalt | 3 | C01, Pilots 5–6 | List twist hypotheses and the scope of each attachment. Check both identities, seven zoom columns and the functoriality, convolution and Schur operations. Remove twists in a test copy. No unconditional converse may survive. |
| C04 · function fields | funcfield · gln, excursion, shtukacoh | 3 | Q06-001, LI03 | Fix curve, group, level, legs, coefficients and parameter equivalence. Separate the two GL(n) directions from general excursion parameters. Reject a general inverse inferred from the drawing. |
| C05 · cohomology and L-functions | funcfield · grothL, stdL | 2 | C04 | Specify sheaf, trace, purity assumptions and local factors. Compare one unramified place. Block transfer of a purity conclusion to arbitrary cohomology. |
| C06 · local representation theory | localarith · llc, wdeps, smeps | 3 | LI04 | Bind field, additive character, measure, twists and normalization. Compare a rank-one example on both paths. Change the additive character and recheck the epsilon factor. |
| C07 · local arithmetic geometry | localarith · fsparam, geomize | 2 | C06, LI05, Q06-002/005 | Own Z20, bundle strata and the link to the last route step. Type the spectral parameter and semisimplification. Fail a test that silently recovers monodromy or the full categorical correspondence. |
| C08 · loop algebras | localgeom · ffcenter, locprog | 2 | X06-024, X09-003 mapping | Name the completed algebra, level and oper space. Separate a center calculation from a categorical program. Reject substituting LI05 by name or a noncritical level in the critical example. |
| C09 · derived geometry | globalgeom · gle, eigen | 2 | Q06-008–010, LI06 | Verify the current source revision, curve, group, sheaf categories and singular support. Review the Hecke functors drawer and eigenobject direction. Reject scope expansion to ramified or other coefficient settings without evidence. |
| C10 · harmonic analysis | analytic · efk | 1 | LI07, C09 terminology | Identify analytic spaces, measure, operator domains, real opers and exact proved cases. Test a change of group or marked curve. Retain a visible boundary to the wider conjecture. |
| C11 · quantum representation theory | quantum · qgl, walg | 2 | LI08–09, C08 level convention | Check local versus global statements, level shifts and dual normalization. Test whether the reciprocal formula uses the specified level. No promotion from W-algebra duality to a full categorical equivalence. |
| C12 · mathematical physics | physical · sdual, kwa, kwb | 3 | LI10, Q06-011, Q08 | Name the twist, coupling, group form, Hitchin targets and brane categories. Separate physical arguments from cited mathematical consequences. An all-solid subpath must still fail a theorem-only query when physical. |
| C13 · absolute comparison | absolute · gl1flow, toGestalt, gestaltSh, f1Sh, periods | 0 | Pilot 8, C02, C03, C07 | Own DG11 and distinguish DG17. Recheck all Q11 slots, MA10 and A12, route links 0–9 and global/gestalt handoff. Delete coefficients and verify that the period survives while Frobenius transport does not. Preserve both ghost worlds. |

**Suggested dispatch.** Begin C01, C04, C06 and C11 source work together. C08 can establish the level convention concurrently. Next integrate C02, C03, C05, C07 and C11 as their inputs land. C09 and C12 can proceed independently of the arithmetic stream. Close C10 after C09 terminology and C13 after its three incoming comparisons. Split large packets into one edge or one commuting diagram per publication if each intermediate revision validates.

**Chart exit.** Reconcile all 40 edge rows, all 13 identity traversals, the 15 dot slots, world cards, operations and zoom states. For every two-ended edge list what can be traversed in each direction. Any unreviewed row needs an owner and reason. Only supported, appropriately reviewed claims may feed a released theorem path. Inventory closure and human approval remain separate milestones.

## Consistency work beyond the charts

Run this track alongside the chart packets. A source row stays with its family curator. A chart owner requests a component once and cites it thereafter. These packets can be subdivided by the named ranges without sharing decision authority.

| Packet | Owner and prerequisites | Output and stopping test |
|---|---|---|
| R01 · identity baseline | Maintainer and owner, start now | Preserve accepted DEC-0000. Reconcile ten additions with the [pinned fixtures](review/PINNED_FIXTURES.md). Check that later identity events can reference post-baseline registrations without rewriting history. Test redirect cycles, a split with an ambiguous old reference and replay from the prior snapshot before applying changes. |
| R02 · family index | Taxonomy curator, start now | Index T01–T45 in three ranges of 15. Preserve headings as navigation and scope. Map each to source and first consumer. Check all 45 appear exactly once in the index without manufacturing object identities. |
| R03 · classifier foundations | Two curators after R02 scope, Q01–02 and Q03–05 | Review classifiers and structure groups with examples, then dimension conventions, floor bundles and point semantics. Retain compound children. Test the distinction between a family and a point, and between a group and its action. |
| R04 · measurement blockers | Lane reviewer with R03 and chart inputs | Revisit the 15 unknown claims grouped below. Publish hypotheses, units and a derivation or a reason to park each. Exercise invariance under the declared sameness notion. A parked value cannot render as zero. |
| R05 · inference | Category theorist and test maintainer, after R01 scope and R03 definitions | Audit SN01–SN12 and all six relations. Require witnesses, matching intermediate types, scopes and variance. Test witness deletion, input permutation and conflicting positive and negative certificates. Quarantine conflicts. |
| R06 · foundations and geometry | Family curators with R02–03 | Divide O01–03, O04–06 and O07–09 among reviewers. Publish by family. Test underlying set versus topology, metric versus topology and reduction versus holonomy. Reconcile attached X names during each review. |
| R07 · algebraic and moduli families | Family curators after relevant R06 inputs | Divide O10–12, O13–16 and O17–18. Bind base, site, group action, equivalence and deformation problem. Separate object, parameter, orbit, stack, coarse and virtual dimensions. Require a stabilizer test and a base-change example. |
| R08 · operators and absolute families | Family curators after relevant R07 inputs | Divide O19–20 and O21–22. Pull in Q09–11 and C02/C13. Test algebra versus representation, factor type versus trace choice, orbit versus quotient, realization versus motive. Reconcile the six conjectural claims below. |
| R09 · cross-family sweep | Independent reviewer after relevant endpoints | Reconcile Q06–11 with C01–13 and all surviving X entries. Inspect aliases across physics, Langlands and operator geometry. Rerun both directions of each proposed implication. List uncovered names, missing sources and ambiguous splits with owners. |
| R10 · bounded release | Maintainer, mathematical reviewer and owner after applicable packets | Generate a per-ID matrix, signed decision history and diff from the starting revision. Inspect the four panels and route in both directions. Rebuild once more after removing a witness. Release only a named accepted subset with the remainder explicitly pending. |

### Wave 1 assignments within R01

**Update · 21 December 2026.** The ten records below now have scoped claims and direct crosswalk targets. See [Pilots 4–7 in the matrix](COVERAGE_MATRIX.md). Direct mappings now reach 44/44 IDs, and 42/44 have direct claims. DG11 and Z20 remain outside this batch. CLM-0242 and CLM-0243 park H03 moduli and breadth for R04. CLM-0059 and CLM-0099 now reference registered manifestations but still need registry evidence. The original assignment and counts below describe the starting revision.

The [freeze amendment](DESIGN_FREEZE.md) adds ten registered records after DEC-0000. Direct record targets in the component ledger reach 38/44 live IDs. Assign three independent preparation batches before expanding the roster again. A registration authorizes no mathematical claim.

| Lead | Live IDs | First check |
|---|---|---|
| R03 with R07 | B01, B02 | Preserve the existing direct mappings and distinguish topological and algebraic classifiers. Exercise both gutter placements. |
| C01 with C03 | M01, M02, M03, M06, M09, E05 | Supply six missing direct crosswalk targets from source evidence or explain the unresolved mapping. Separate the source scheme, group, motive and manifestations. Check display labels E05, M06 and M09 against the register. |
| R06 with R04 | H03, H04 | Preserve both direct mappings. Separate group and manifold measurements on floors 21 and 8. |

For all ten, add scoped claims or explicit blockers and regenerate the relevant pilot matrices. Verify 44 records, 21 scaffold placements and five gutter entries at this revision. Include core boot and web regression tests for prototype changes alongside the Python checks.

### Intake budgets

| Intake | Rows | Parents with a component | Still to enter |
|---|---:|---:|---:|
| T | 45 | 0 | 45 |
| O | 334 | 17 | 317 |
| Q | 152 | 24 | 128 |
| X | 264 | 38 | 226 |
| Total | 795 | 79 | 716 |

Compute these from distinct parent IDs in [crosswalk.jsonl](../data/review/crosswalk.jsonl) intersected with [matrix](COVERAGE_MATRIX.md) intake IDs by prefix. Revisit the 103 partial components separately. Do not add that number to the 716 parents. Begin each family with one compound row and one uncomplicated row to measure review effort before extending the batch. Record elapsed effort, component count, new issues, affected consumers and remaining scope.

### Blocked claims at the starting revision

Numbers refer to the [claim ledger](../data/claims/claims.jsonl). Preserve mathematical status independently of edit disposition.

| Lead | Claim numbers | Decision needed |
|---|---|---|
| R04 · dimension | 0011, 0166 | Identify the spectral model and covering-dimension convention respectively, or keep parked. |
| R04 · classifier | 0034, 0098, 0141 | Specify a moduli problem and quotient convention before using a number. |
| R04 · symmetry | 0036, 0188 | Identify the full automorphism object or restrict the displayed measurement to the acting subgroup. |
| R04 · realization | 0035, 0042, 0051, 0059, 0099, 0142, 0167, 0168 | Derive from distinct qualified manifestations under each evidence filter. Repeated drawings do not increase breadth. |
| R08 with C13 | 0173, 0174, 0183, 0184, 0185, 0187 | Keep the common source, global object and comparison arrows conjectural. Document missing constructions and downstream restrictions. |

For R05, rerun mapstack, intmodel, analytify, classif, holonomy and flowglue against the [original relation tests](CANONICALIZATION_AND_CONSISTENCY_PLAN.md#wp5--reconcile-the-running-prototype-with-the-review). For SN12 distinguish equality of images from injectivity and surjectivity on Hom sets, conservativity and essential injectivity. Preserve the two counterexamples in the parent plan. Where a claim changes, trace dependents and invalidate affected approvals.

## Publication checklist

1. Record branch, exact starting SHA, affected IDs and unresolved prerequisites. Check the register, manuscript and primary theorem locators. State what each source establishes at the selected parameters.
2. Include a positive example and a deliberately broken copy with the expected failing ID. Test reverse traversal and downstream effects. Give an explicit pending reason wherever the schema, evidence or review is incomplete.
3. Integrate linked data and run the following from a clean checkout. Use the bundle build only when prototype JSON changed. Review generated differences before committing.

~~~sh
set -eu
git rev-parse HEAD
git status --short
python3 scripts/build_review_view.py
python3 scripts/build_bundle.py
python3 scripts/check_data.py
python3 scripts/check_chart_inventory.py --write
for check in scripts/check*.py; do
    python3 "$check"
done
git diff --check
git diff --stat
git status --short
~~~

4. Repeat generation and compare hashes. Verify that unrelated chart evidence, route links, the h1E empty socket, ghosts, parked measurements and IDs survived. Follow [the fixture inventory](review/PINNED_FIXTURES.md) for rendered tests. Apply the dated freeze procedure before changing frozen counts or behavior.
5. In the coverage update record the delta for source parents, components, distinct claims, supported occurrences, blocks and human decisions. Attach test results and the reviewer/date/revision. Roll back an invalid publication as one unit and regenerate against the preceding valid state.

**Stopping rule.** A packet may finish with named, justified gaps. An unsupported inference, a silently widened theorem, a broken reverse reference or an unresolved contradiction blocks release of the affected subset. None of these gates requires building new XR features or beginning Lean formalization.
