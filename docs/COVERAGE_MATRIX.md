# Mathematical taxonomy coverage matrix

[State](#state-on-1-january-2027) · [Open rows](#rows-that-are-not-settled) · [Packets](#packets) · [Pilots](#pilots) · [Key](#review-key) · [First table](#45-master-families) · [Release rule](#review-and-release-rule)

Every name in the [manuscript](SpaceIsThePlace.tex) has a row here, 45 families and 750 further names. A row links the definition that this repository gives. Such an entry is called a review here, although it is only a draft. It has MSC2020 codes and notes on the five principles, structure, symmetry, dimension, classification and realization, and on the four languages, those of Grothendieck, Tannaka, Connes and Scholze. IDs that begin with T stand for families. The other IDs count places in the manuscript, so several rows can name one object. A row that names several things has one component for each of them.

A row proves nothing. Language models wrote the drafts, no person has accepted a row, and no row is checked in Lean. The [work plan](POST_PILOT_WORK_PLAN.md) lists what is left to do, and the [review queue](review/REVIEW_QUEUE.md) has every question that waits for a person.

## State on 1 January 2027

Every row now links a definition or gives the reason why it is still open.

<!-- snapshot -->

| Family | Rows | Components | Resolved | Partial | Ambiguous | Missing | Out of scope | Without a component |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Objects | 334 | 383 | 326 | 2 | 6 | 0 | 0 | 0 |
| Classifiers and comparisons | 152 | 428 | 138 | 9 | 4 | 0 | 1 | 0 |
| Families | 45 | 45 | 45 | 0 | 0 | 0 | 0 | 0 |
| Further names | 264 | 273 | 250 | 10 | 4 | 0 | 0 | 0 |
| All | 795 | 1129 | 759 | 21 | 14 | 0 | 1 | 0 |

**[Names](review/CROSSWALK.md)** · [1129 components](../data/review/crosswalk.jsonl) for 795 of 795 rows. A row counts once, with its least settled component.

**[Records in the viewer](review/RELEASE_IDS.md)** · 44 records. 210 of their 220 principle cells have a claim that is not blocked. 42 records have unblocked claims for all five principles. Blocked only · 10 cells. No current claim · 0 cells. Records with no unblocked principle claims include A12, MA10.

**[Connections](review/RELEASE_REPORT.md#connections)** · 40 chart arrows, 33 of them with an established claim that is not blocked. 6 relations between records, 0 of them typed.

**[Claims](review/RELEASE_CLAIMS.md)** · 446 claims: 0 accepted, 407 proposed, 39 blocked. The [release report](review/RELEASE_REPORT.md) has more counts.
<!-- /snapshot -->

<!-- chart-inventory -->
**[Chart inventory](review/CHART_INVENTORY.md)** · 10 charts · 36 worlds · 4 operations · 40 arrows (40 with claims, 0 for navigation only, 0 without evidence) · 13/13 overlay links with identity-specific evidence.
<!-- /chart-inventory -->

| State | Meaning |
|---|---|
| Resolved | The linked review defines the name as generally as the manuscript uses it. |
| Partial | A part of the definition is missing, and the reason in the [crosswalk](../data/review/crosswalk.jsonl) names it. |
| Ambiguous | Several meanings are defined here, and the words of the manuscript fit more than one of them. |
| Out of scope | The manuscript names no object. |

These are the rules of [R06](review/charts/r-06.md#what-a-status-means). The page [Names](review/CROSSWALK.md) of 20 December has an older and weaker meaning of resolved. A resolved row is not accepted. The columns Missing and Without a component are empty now.

## Rows that are not settled

The owner can settle the 14 ambiguous rows with eleven answers, and the queue recommends one for each. The 21 partial rows stay open after that. For 18 of them a construction or a theory has no settled definition. The other three depend on notes outside of this repository. [R16](review/charts/r-16.md#numerical-definition) checked the three supplied copies. The entropy weights are specified, and the general product bound is an axiom. The scope of the names and public access to the two project notes still await decisions.

| State | Rows | What is missing | Next step |
|---|---|---|---|
| Ambiguous | O04-009 | Which of three definitions of a differentiable space, all in [L09](OBJECTS_04_SMOOTH.md#l09) | [differentiable-spaces](review/REVIEW_QUEUE.md#differentiable-spaces) |
| Ambiguous | O05-008 | Which of four uses of the word fractal, all in [G21](OBJECTS_05_METRICS.md#g21) | [fractals](review/REVIEW_QUEUE.md#fractals) |
| Ambiguous | O06-010 | Which of four kinds of entropy space, all in [I10](OBJECTS_06_INFORMATION.md#i10) | [entropy](review/REVIEW_QUEUE.md#entropy) |
| Ambiguous | O14-011 | Which of six definitions of a scheme over 𝔽₁, side by side in [DG19](OBJECTS_14_ABSOLUTE.md#dg19) | [f1-schemes](review/REVIEW_QUEUE.md#f1-schemes) |
| Ambiguous | O19-001 | Which of five kinds of noncommutative scheme, all in [NQ01](OBJECTS_19_CATEGORIES.md#nq01) | [noncommutative-schemes](review/REVIEW_QUEUE.md#noncommutative-schemes) |
| Ambiguous | O19-020 | Which of five kinds of quantum group, all in [NQ27](OBJECTS_19_QUANTUM.md#nq27) | [quantum-groups](review/REVIEW_QUEUE.md#quantum-groups) |
| Ambiguous | Q04-007 | Which of three meanings of higher moduli, all in [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) | [higher-moduli](review/REVIEW_QUEUE.md#higher-moduli) |
| Ambiguous | Q04-008 | Which of three kinds of noncommutative threefold, all in [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) | [nc-threefolds](review/REVIEW_QUEUE.md#nc-threefolds) |
| Ambiguous | Q04-017 | Which of three moduli problems of the Niemeier lattices, all in [SX36](SUPPLEMENTAL_08_COMPLEX.md#sx36) | [niemeier-moduli](review/REVIEW_QUEUE.md#niemeier-moduli) |
| Ambiguous | Q08-012 | Whether a configuration space holds points of a manifold ([PH36](CLASSIFIERS_08_QUANTUM.md#ph36)) or fields ([DY14](OBJECTS_21_MAPPINGS.md#dy14)) | [configuration-spaces](review/REVIEW_QUEUE.md#configuration-spaces) |
| Ambiguous | X05-009 X05-024 X05-025 X05-026 | Which readings of duality ([SX41](SUPPLEMENTAL_05_MEANINGS.md#sx41)), fibration ([SX42](SUPPLEMENTAL_05_MEANINGS.md#sx42)), boundary ([SX73](SUPPLEMENTAL_05_RELATIONS.md#sx73)) and compactification ([P19](OBJECTS_02_COMPACT.md#p19), [SX74](SUPPLEMENTAL_05_RELATIONS.md#sx74)) are meant | [relation-words](review/REVIEW_QUEUE.md#relation-words) |
| Partial | O22-007 Q06-021 Q07-010 X10-030 | Absolute shtukas and their geometry. The tests, the space with its action, the zeros and poles and the condition at infinity are not chosen. [MA07](OBJECTS_22_SHTUKAS.md#ma07) has the shape that Scholze proposed, and [MA18](OBJECTS_22_SHTUKAS.md#ma18) the axioms of a text from December 2026. Q07-010 also names absolute arithmetic geometry as a whole, and there the tests below ℤ, the covers and the comparison with Spec ℤ are not chosen either | A new reading when a definition is published, see [src-autumn](review/REVIEW_QUEUE.md#src-autumn). For the second part of Q07-010 a choice of the base, as in the next line |
| Partial | O22-010 X10-031 Q11-001 Q11-002 Q11-003 Q11-004 Q11-005 X10-041 X10-042 X10-043 | The motivic dynamical Gestalt and its parts. The base, its tests, the monoid that acts and the category of motives are not chosen. [MA10](OBJECTS_22_ABSOLUTE.md#ma10) lists the requirements, and [AC01](CLASSIFIERS_11_BASE.md#ac01) and the reviews after it the benchmarks | A choice by the owner, or a construction |
| Partial | X10-015 | A base below ℤ with all properties that Spec ℤ over 𝔽₁ is asked to have. No such base is established, and [DG17](OBJECTS_14_ABSOLUTE.md#dg17) lists the properties | [f1](review/REVIEW_QUEUE.md#f1) confirms the reading. The row stays open |
| Partial | Q08-018 X09-032 | A definition of M-theory. [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) defines the limit at low energy | Open physics |
| Partial | Q08-019 | A definition of quantum gravity. [PH19](CLASSIFIERS_08_GRAVITY.md#ph19), [PH39](CLASSIFIERS_08_GRAVITY.md#ph39) and [PH40](CLASSIFIERS_08_GRAVITY.md#ph40) define models without a proved limit | Open physics |
| Partial | X10-032 X10-035 X10-040 | The full extent of arithmetic Gaussian geometry, the weights of the chains of partitions, and the product inequality beyond the finite split case. See the [source check](review/charts/r-16.md#source-checks) for the exact scope of the finite theorem and the general axiom. [MA19](OBJECTS_22_GAUSSIAN.md#ma19) to [MA23](OBJECTS_22_GAUSSIAN.md#ma23) define the finite constructions | [notes-online](review/REVIEW_QUEUE.md#notes-online) and [gaussian-note](review/REVIEW_QUEUE.md#gaussian-note) |
| Out of scope | Q04-020 | Floor 196, which the manuscript calls a placeholder | [floor-196](review/REVIEW_QUEUE.md#floor-196) recommends to drop the row |

## Packets

A packet is one round of work with a page of its own. The numbers in this section are those of the day on which it was published. Every packet waits for an independent reviewer.

### Names and definitions

**[R16 · A base, a coefficient and a numerical test](review/charts/r-16.md)** · Ten blocked requirements for A12 and MA10. No change to supported cells, parents, components, supported chart arrows or decisions. The finite tests check descent over 𝔽₄, loss of descent at 3 and the order of tensoring and taking inertia invariants at 2. Both records remain conjectural. Independent review pending.

**[R15 · Which object does the number measure?](review/charts/r-15.md)** · Ten proposed claims complete B01, H02, Z20 and DG11. The CW and metric moduli measurements remain parked. The checks distinguish fiber rank from modification order and monoid maps from ring maps. No change to source parents, components, supported arrows, blocks or decisions. Independent review pending.

**[R14 · One curve through eight records](review/charts/r-14.md)** · 17 proposed claims fill the remaining cells for E02–E06, h1E, fE and LEs. The point counts at 3 and 5 agree with Pilot 5. No change to source parents, components, supported arrows, blocks or decisions. Independent review pending.

**[R13 · From two embeddings to one sign](review/charts/r-13.md)** · 16 proposed claims fill seven cards, M03 through M09. The source floor stays at zero. Pilot 6 checks the projectors, local factors and reciprocity. No change to parents, components, supported arrows, blocks or decisions. Independent review pending.

**[R12 · A prime through eight records](review/charts/r-12.md)** · 39 proposed claims and one reused dimension claim on eight cards. No change to source parents, components, supported chart occurrences, blocked claims or human decisions. The [checks](../scripts/check_adelic_cards.py) cover both stabilizer witnesses and the odd prime restriction. The repository checks and core tests passed on 1 January 2027. Chromium integration verified all eight cards. Independent review pending.

**[R02 · Family index](review/charts/r-02.md)** · The index of the 45 families as navigation headings, 44 of them with a direct example. There T43 has a proposed comparison only. Since R09b the heading of [ST20](OBJECTS_15_TOPOI.md#st20) names T43, and the Range line of [T43](FAMILIES_31_45.md#t43) has a model with the axiom of Kock and Lawvere. A heading that resolves approves no object.

**[R03 · Classifier foundations](review/charts/r-03.md)** · 73 rows and 99 specialist readings. 14 rows kept their components and 59 got scoped ones. No floor and no live identity changed.

**[R06 · Foundations and geometry](review/charts/r-06.md)** · 185 rows, 157 reviews read twice. 185 new components, 72 corrections, 11 code changes. Rows at publication: 104 resolved, 79 partial and 2 ambiguous. No claims, relations or decisions. Independent review pending.

**[R07 · Algebraic geometry, stacks and moduli](review/charts/r-07.md)** · 180 rows, 185 reviews read twice. 197 new components, 93 corrections, 7 code changes. Rows at publication: 76 resolved, 99 partial and 5 ambiguous. No claims, relations or decisions. Independent review pending.

**[R08 · Operators, absolute families and motives](review/charts/r-08.md)** · 172 rows, 129 reviews read twice. 176 new components, 65 corrections, 10 code changes. Rows at publication: 67 resolved, 102 partial and 3 ambiguous. No claims, relations or decisions. Independent review pending.

**[R09 · Cross-family sweep](review/charts/r-09.md)** · 140 rows, 95 reviews read twice. 180 new components, 246 corrections, 11 code changes. Rows at publication: 121 resolved, 14 partial and 5 ambiguous. Three claims are more precise and none is new. No relations or decisions. Independent review pending.

**[R03b · Classifiers, second reading](review/charts/r-03b.md)** · 73 rows, 99 reviews read twice. 122 new components, 60 corrections, 15 code changes. Rows at publication: 38 resolved, 1 out of scope, 28 partial and 6 ambiguous. No claims, relations or decisions. Independent review pending.

**[R02b · Families, second reading](review/charts/r-02b.md)** · 45 rows, 45 reviews read twice. 0 new components, 18 corrections, 5 code changes. Rows at publication: 14 resolved and 31 partial. No claims, relations or decisions. Independent review pending.

**[R09b · Names, second round](review/charts/r-09b.md)** · 406 names read again after R09: 369 resolved, 20 partial and 17 ambiguous. 88 new reviews and 547 changes, then 470 changes after all reviews were read side by side. No claims, relations or decisions. Independent review pending.

**[R11 · Open statements and the results of autumn 2026](review/charts/r-11.md)** · 113 sentences read twice against what was announced up to 29 December 2026. No refereed proof was found that settles one of them, and the searches are weak evidence for the last weeks of December. 18 corrections and 42 additions to choose from. No claims, relations or decisions. Independent review pending.

### Charts

All 40 arrows of the ten charts have claims. The last column names the arrows whose claims are all blocked, seven in total. The [chart inventory](review/CHART_INVENTORY.md) lists every arrow with its claims.

| Packet | Arrows | Claims of the packet | Arrows with blocked claims only |
|---|---|---|---|
| [C01 · Abelian class field theory](review/charts/chart-01.md) | reciprocity, real, heckeL, flow | 0251 to 0259 | none |
| [C02 · Abelian comparisons](review/charts/chart-02.md) | motL, trace | 0283 to 0286 | none. The trace formula holds for a finite set of places, and alone it gives no global positivity, see 0286 |
| [C03 · Automorphic forms](review/charts/chart-03.md) | converse, shimura, congruences. It also reads explicit, hasseweil, etale, modularity, flow and gestalt from the pilots again | 0302 to 0304 | gestalt, 0187 from [Pilot 8](review/PILOT_08.md) |
| [C04 · Function fields](review/charts/chart-04.md) | gln, excursion, shtukacoh | 0260 to 0266 | none |
| [C05 · Function-field factors](review/charts/chart-05.md) | grothL, stdL | 0287 to 0290 | none. Purity needs a further hypothesis, see 0288 |
| [C06 · Local arithmetic](review/charts/chart-06.md) | llc, wdeps, smeps | 0267 to 0275 | none |
| [C07 · Local parameters](review/charts/chart-07.md) | fsparam, geomize | 0291 to 0298, three of them on the record Z20 | none |
| [C08 · Local geometric Langlands](review/charts/chart-08.md) | ffcenter, locprog | 0276 to 0282 | none. The conjecture 0282 is blocked |
| [C09 · Global geometric Langlands](review/charts/chart-09.md) | gle, eigen | 0305, 0306 | none |
| [C10 · Analytic geometric Langlands](review/charts/chart-10.md) | efk | 0310 to 0312 | none. The conjecture 0312 is blocked |
| [C11 · Quantum geometric Langlands](review/charts/chart-11.md) | qgl, walg | 0299 to 0301 | none. The global equivalence 0300 is blocked, see [R11](review/charts/r-11.md) |
| [C12 · Mathematical physics](review/charts/chart-12.md) | sdual, kwa, kwb | 0307 to 0309 | all three, as predictions of physics |
| [C13 · Absolute comparisons](review/charts/chart-13.md) | gl1flow, toGestalt, gestaltSh, f1Sh and periods, read again | 0313, 0314 on the record DG11 | toGestalt, gestaltSh and f1Sh, 0183 to 0185 from Pilot 8. The claim 0186 on periods says only which data are missing and gives no comparison |

### Records, measurements and relations

**[R01 · Registration](review/charts/r-01.md)** · John Janik accepted the first 34 identities (DEC-0000) and the ten of content wave 1 (DEC-0001) on 21 December 2026. Both events stand in the [log](../data/decisions/log.jsonl), and a check script replays them. An accepted identity says that an ID names one object. It accepts no statement about the object. The ten later records have the claims 0189 to 0250, with an entry in each of the five columns of the tables under [Pilots](#pilots). Two of these claims are blocked, 0242 on the moduli dimension of H03 and 0243 on its number of worlds. Five of the ten have no floor. B01 and B02 are parked with a reason, and E05, M06 and M09 are manifestations that the scaffold does not place.

**[R04 · Measurement review](review/charts/r-04.md)** · 17 broad readings are blocked. Eight of them need a convention or a definition, and nine need a reviewed list of realizations. A choice alone does not settle every one, see [Blocked claims](POST_PILOT_WORK_PLAN.md#blocked-claims). The narrower claim 0315 gives F02 a value on its finite triple.

**[R05 · Inference](review/charts/r-05.md)** · Twelve notions of sameness and a proposed decomposition for each of the six relations. The first one is worked out for [classif](review/PROPOSAL_R05_CLASSIF.md) in five steps with claims of their own, 0077 and 0333 to 0336. No relation is typed yet.

### Views

A visualization packet adds no row. It shows claims of the records in the viewer and marks them as proposed. The [checklist](review/visualization/CHECKLIST.md) has the tests, the measurements and what each packet still needs.

| Packet | What the viewer shows | Claims behind it |
|---|---|---|
| VI00 | One selected object in all four views, a card with the evidence, links that lead back to the same place | [Manifest of E01](review/visualization/E01_MANIFEST.md) |
| VI03 and VI04, [signatures](review/visualization/VI03_SIGNATURES.md) | From E01 to E02, E03, E05 and E06 and back, with real and complex dimension | Pilot 5, 0054 to 0071, 0075 to 0077, 0082 to 0092 and 0220 to 0224 |
| VI05 | Two elliptic curves over ℚ that some observations separate and others do not | 0316 to 0327, with 0068, 0071, 0086 and 0091 |
| VI06, [signatures](review/visualization/VI06_SIGNATURES.md) | An elliptic curve in the Langlands chart, with its L-function reached in two ways | 0078 to 0081, with 0070, 0072 to 0074, 0086, 0092, 0320 to 0323 and 0328 to 0332. 0302 and 0303 are cited only for the reverse directions |
| VI01, [signatures](review/visualization/VI01_SIGNATURES.md) | The classes to which E01 belongs, and what changes when its origin is forgotten | 0337 to 0351, with 0054 |
| VI02, [signatures](review/visualization/VI02_SIGNATURES.md) | The pullback square that says what a point of the classifier E04 is | 0077, 0333 to 0336 and 0352 to 0354, with 0054, 0066 to 0068, 0090, 0091, 0316 to 0319, 0346 and 0347 |

### Release and drafts to sign

**[R10 · Bounded release](review/charts/r-10.md)** · The release report, a matrix per ID, every claim in words and a rehearsal on a copy. It proposes 62 claims as the first accepted subset. No claim is accepted yet.

**[Typed applications](review/AMENDMENT_DRAFT_R05_APPLICATIONS.md)** · A format in which a relation names its terms, maps and witnesses, tried on all six relations. Eight decisions for the owner.

**[Realizations that count](review/PROPOSAL_R04_MANIFESTATIONS.md)** · A rule and a first list for the lane of realization breadth, which shows demo numbers today. Eleven decisions for the owner.

**[Nodal and cuspidal cubic](review/PROPOSAL_R07_CUBICS.md)** · Two new records with 14 claims and three degenerations, the first relations of type ET05. The owner decides on the registration.

## Pilots

The pilots worked eight groups of records in depth before the packets began. Their tables come from the claims, and a cell with several numbers has several claims.

<!-- pilot-08 -->
### [Pilot 8 · The adelic crown](review/PILOT_08.md)

MSC2020 follows [Arithmetic](ARITHMETIC.md#8-which-quotient-carries-the-period). Numbers identify [claims](../data/claims/claims.jsonl). Human review pending.

| Record | MSC2020 | Reviewer-ready | Blocked |
|---|---|---|---|
| A01 | 11R56 | Review only | — |
| A02 | 11R56 | 0159, 0355, 0356, 0357, 0358, 0359 | — |
| A03 | 11R56 | 0160, 0161, 0360, 0361, 0362, 0363, 0364 | — |
| A04 | 11R56 11R37 | 0162, 0365, 0366, 0367, 0368, 0369 | — |
| A05 | 11R56 58B34 | 0163, 0164, 0165, 0170, 0370, 0371, 0372, 0373, 0374 | 0166, 0167, 0168, 0188 |
| A06 | 11R56 22C05 | Review only | — |
| A07 | 11R56 11M55 | 0169, 0171, 0375, 0376, 0377, 0378, 0379 | — |
| A08 | 37C27 11R56 | 0112, 0380, 0381, 0382, 0383 | — |
| A09 | 37C27 11M55 | 0113, 0172, 0384, 0385, 0386, 0387, 0388 | — |
| A10 | 11R37 11R32 | 0114, 0389, 0390, 0391, 0392, 0393 | — |
| A11 | 22E55 11R56 | Review only | — |
| A12 | 14G25 14C15 | — | 0174, 0437, 0438, 0439, 0440, 0441 |

Route steps 0–8 in order · 0175, 0176, 0177, 0178, 0179, 0121, 0122, 0123, 0180. MA10 common refinement 0173 remains blocked.

| Chart | Edge | Support | Scope |
|---|---|---|---|
| absolute | gl1flow | 0181, 0182 | Established action |
| absolute | toGestalt | 0183 | Conjectural · blocked |
| absolute | gestaltSh | 0184 | Conjectural · blocked |
| absolute | f1Sh | 0185 | Conjectural · blocked |
| absolute | periods | 0186 | Established gap |
| global | gestalt | 0187 | Conjectural · blocked |
<!-- /pilot-08 -->

<!-- pilot-07 -->
### [Pilot 7 · Lie groups and special holonomy](review/PILOT_07.md)

MSC2020 follows [Dimensions](DIMENSIONS.md#7-symmetry-versus-holonomy). Numbers identify [claims](../data/claims/claims.jsonl). H02 and H04 require compactness and full holonomy.

| ID | MSC2020 | Structure | Symmetry | Dimension | Classification | Realization |
|---|---|---|---|---|---|---|
| [H01](review/PILOT_07.md#h01) | 22E15 22C05 | 0136 reviewer-ready | 0138 reviewer-ready | 0137 reviewer-ready, 0157 reviewer-ready, 0158 reviewer-ready | 0139 reviewer-ready, 0141 blocked | 0140 reviewer-ready, 0142 blocked |
| [H02](review/PILOT_07.md#h02) | 53C29 | 0143 reviewer-ready | 0145 reviewer-ready, 0146 reviewer-ready | 0144 reviewer-ready | 0147 reviewer-ready | 0148 reviewer-ready |
| [H03](review/PILOT_07.md#h03) | 22E15 22C05 | 0235 reviewer-ready | 0236 reviewer-ready | 0237 reviewer-ready, 0240 reviewer-ready, 0241 reviewer-ready | 0238 reviewer-ready, 0242 blocked | 0239 reviewer-ready, 0243 blocked |
| [H04](review/PILOT_07.md#h04) | 53C29 | 0244 reviewer-ready | 0245 reviewer-ready, 0246 reviewer-ready | 0247 reviewer-ready | 0248 reviewer-ready, 0249 reviewer-ready | 0250 reviewer-ready |

**Holonomy relation** · 0149 reviewer-ready, 0150 reviewer-ready, 0151 reviewer-ready, 0152 reviewer-ready.

| Edge example | Holonomy dimension | Isometry dimension |
|---|---|---|
| flat-T7 | 0 · 0153 reviewer-ready | 7 · 0155 reviewer-ready |
| full-G2 | 14 · 0154 reviewer-ready | 0 · 0156 reviewer-ready |
<!-- /pilot-07 -->

<!-- pilot-06 -->
### [Pilot 6 · Quadratic Artin motive](review/PILOT_06.md)

MSC2020 from [Arithmetic](ARITHMETIC.md#6-the-quadratic-test). Numbers identify [claims](../data/claims/claims.jsonl). M03 and M04 use M01 for source placement. A dash means no separate claim in this batch.

| ID | MSC2020 | Structure | Symmetry | Dimension or rank | Classification | Realization |
|---|---|---|---|---|---|---|
| [M01](review/PILOT_06.md#m01) | 11R11 14F20 | 0189 reviewer-ready | 0190 reviewer-ready, 0191 reviewer-ready | 0192 reviewer-ready | 0193 reviewer-ready | 0194 reviewer-ready |
| [M02](review/PILOT_06.md#m02) | 11R32 | 0195 reviewer-ready | 0196 reviewer-ready, 0197 reviewer-ready | 0198 reviewer-ready | 0199 reviewer-ready | 0200 reviewer-ready |
| [M03](review/PILOT_06.md#m03) | 14C15 11R11 | 0201 reviewer-ready | 0202 reviewer-ready | 0203 reviewer-ready, 0204 reviewer-ready | 0205 reviewer-ready, 0206 reviewer-ready | 0207 reviewer-ready |
| [M04](review/PILOT_06.md#m04) | 14C15 18M25 | 0093 reviewer-ready | 0096 reviewer-ready | 0094 reviewer-ready, 0095 reviewer-ready | 0097 reviewer-ready, 0098 blocked | 0099 blocked, 0100 reviewer-ready |
| [M05](review/PILOT_06.md#m05) | 11R32 11R37 | 0101 reviewer-ready | 0102 reviewer-ready, 0103 reviewer-ready | 0105 reviewer-ready | — | 0104 reviewer-ready, 0115 reviewer-ready |
| [M06](review/PILOT_06.md#m06) | 11M06 11R11 | 0208 reviewer-ready | 0209 reviewer-ready | 0210 reviewer-ready | 0211 reviewer-ready | 0212 reviewer-ready |
| [M07](review/PILOT_06.md#m07) | 11R37 11F70 | 0106 reviewer-ready | — | — | 0116 reviewer-ready | 0107 reviewer-ready, 0117 reviewer-ready |
| [M08](review/PILOT_06.md#m08) | 11M06 11R42 | 0108 reviewer-ready | — | — | 0111 reviewer-ready | 0109 reviewer-ready, 0110 reviewer-ready, 0118 reviewer-ready |
| [M09](review/PILOT_06.md#m09) | 11S40 11S15 | 0213 reviewer-ready | 0214 reviewer-ready | 0215 reviewer-ready, 0216 reviewer-ready | 0217 reviewer-ready, 0218 reviewer-ready | 0219 reviewer-ready |

**Orbit and transport** · 0112 reviewer-ready, 0113 reviewer-ready, 0114 reviewer-ready, 0119 reviewer-ready, 0120 reviewer-ready, 0121 reviewer-ready, 0122 reviewer-ready, 0123 reviewer-ready.

| Property on rational C₂ representations | p = 3 | p = 5 |
|---|---|---|
| faithful-on | true · 0124 reviewer-ready | true · 0130 reviewer-ready |
| full-on | true · 0125 reviewer-ready | false · 0131 reviewer-ready |
| fully-faithful-on | true · 0126 reviewer-ready | false · 0132 reviewer-ready |
| essentially-injective-on | true · 0127 reviewer-ready | false · 0133 reviewer-ready |
| essentially-surjective-on | false · 0128 reviewer-ready | false · 0134 reviewer-ready |
| conservative-on | true · 0129 reviewer-ready | true · 0135 reviewer-ready |

#### Global chart evidence · Pilots 5 and 6

Claim IDs grouped by chart identity. References include negative assertions and do not imply acceptance.

| Edge | h1e | m04 |
|---|---|---|
| explicit | 0080 | 0117 |
| hasseweil | 0081 | 0118 |
| etale | 0078 | 0115 |
| modularity | 0079 | 0116 |
| flow | — | 0119, 0124, 0125, 0126, 0127, 0128, 0129, 0130, 0131, 0132, 0133, 0134, 0135 |
<!-- /pilot-06 -->

<!-- pilot-05 -->
### [Pilot 5 · Elliptic curve](review/PILOT_05.md)

Claim numbers refer to the [review stream](../data/claims/claims.jsonl). MSC2020 codes come from [Dimensions](DIMENSIONS.md#5-one-elliptic-curve-across-bases). Rank and geometric dimension are separate measurements.

| ID | MSC2020 | Structure | Symmetry | Dimension or rank | Classification | Realization |
|---|---|---|---|---|---|---|
| [E01](review/PILOT_05.md#e01) | 11G05 14H52 | 0054 reviewer-ready | 0055 reviewer-ready, 0082 reviewer-ready | 0056 reviewer-ready, 0087 reviewer-ready | 0057 reviewer-ready | 0058 reviewer-ready, 0059 blocked |
| [E02](review/PILOT_05.md#e02) | 14H52 | 0060 reviewer-ready | 0083 reviewer-ready | 0061 reviewer-ready, 0062 reviewer-ready, 0063 reviewer-ready | 0084 reviewer-ready | 0076 reviewer-ready |
| [E03](review/PILOT_05.md#e03) | 14G40 | 0088 reviewer-ready | 0085 reviewer-ready | 0064 reviewer-ready, 0065 reviewer-ready | 0089 reviewer-ready | 0075 reviewer-ready |
| [E04](review/PILOT_05.md#e04) | 14D23 14H52 | 0066 reviewer-ready | 0090 reviewer-ready | 0067 reviewer-ready | 0068 reviewer-ready | 0091 reviewer-ready, 0077 reviewer-ready |
| [E05](review/PILOT_05.md#e05) | 14F40 | 0220 reviewer-ready | 0221 reviewer-ready | 0222 reviewer-ready | 0223 reviewer-ready | 0224 reviewer-ready |
| [E06](review/PILOT_05.md#e06) | 14F20 11G05 | 0069 reviewer-ready | 0071 reviewer-ready | 0070 reviewer-ready | 0092 reviewer-ready | 0086 reviewer-ready |

**Intake** · h1E 0072 reviewer-ready, fE 0073 reviewer-ready, LEs 0074 reviewer-ready. See [MA12](OBJECTS_22_MOTIVES.md#ma12) and [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) for MSC scope.

**Two worked curves of E01** · y² = x³ − x, y² = x³ − 4x · 0316 reviewer-ready, 0317 reviewer-ready, 0318 reviewer-ready, 0319 reviewer-ready, 0320 reviewer-ready, 0321 reviewer-ready, 0322 reviewer-ready, 0323 reviewer-ready, 0324 reviewer-ready, 0325 reviewer-ready, 0326 reviewer-ready, 0327 reviewer-ready.

**Conductors and newforms of the two curves** · 0329 reviewer-ready, 0330 reviewer-ready, 0331 reviewer-ready, 0332 reviewer-ready.

**Global chart, h1e only** · etale 0078 reviewer-ready, modularity 0079 reviewer-ready, explicit 0080 reviewer-ready, hasseweil 0081 reviewer-ready, continuation 0328 reviewer-ready.
<!-- /pilot-05 -->

<!-- pilot-04 -->
### [Pilot 4 · Classifying spaces and bundle stacks](review/PILOT_04.md)

B01 and B02 are registered families. Numbers link by ID to the [claims](../data/claims/claims.jsonl).

| ID | MSC2020 | Structure | Symmetry | Dimension | Classification | Realization |
|---|---|---|---|---|---|---|
| [B01](review/PILOT_04.md#b01) | 55R35 | 0225 reviewer-ready | 0226 reviewer-ready | 0227 reviewer-ready | 0228 reviewer-ready | 0229 reviewer-ready |
| [B02](review/PILOT_04.md#b02) | 14D23 14A20 | 0230 reviewer-ready | 0231 reviewer-ready | 0232 reviewer-ready | 0233 reviewer-ready | 0234 reviewer-ready |
| [B03](review/PILOT_04.md#b03) | 14D23 14D20 | 0037 reviewer-ready | 0038 reviewer-ready | 0039 reviewer-ready | 0040 reviewer-ready | 0041 reviewer-ready, 0042 blocked |
| [B04](review/PILOT_04.md#b04) | 14D20 14D23 | 0043 reviewer-ready | Stable 0044 reviewer-ready, split 0045 reviewer-ready | 0046 reviewer-ready | 0047 reviewer-ready | 0048 reviewer-ready, 0051 blocked |

**Mapping stack** · construction 0049 reviewer-ready, dimension law 0050 reviewer-ready. **First-order deformations** · stable 0052 reviewer-ready, split 0053 reviewer-ready. The two breadth counts await registry evidence.
<!-- /pilot-04 -->

<!-- pilot-03 -->
### [Pilot 3 · Two quotient experiments](review/PILOT_03.md)

Review IDs use the MSC2020 tags in [Foundations](FOUNDATIONS.md#3-two-quotient-experiments). Only R04 has a live record. The other seven have mathematical reviews pending registration.

| Model | MSC2020 | Component | Scope |
|---|---|---|---|
| [S01](review/PILOT_03.md#s01) | 54D10 | `O02-012#sierpinski` | Review only |
| [R01](review/PILOT_03.md#r01) | 54D10 37B05 | `X05-023#rotation-orbits` | Review only |
| [S02](review/PILOT_03.md#s02) | 22A22 | `O15-003#actions` | Review only |
| [R02](review/PILOT_03.md#r02) | 22A22 37B05 | `O15-003#actions` | Review only |
| [S03](review/PILOT_03.md#s03) | 18F20 22A22 | `O15-007#stacks` | Review only |
| [R03](review/PILOT_03.md#r03) | 18F20 22A22 | `O15-007#stacks` | Review only |
| [S04](review/PILOT_03.md#s04) | 46L55 46L05 | `O19-013#r04` | Review only |
| [R04](review/PILOT_03.md#r04) | 46L55 58B34 | `O19-013#r04` | Live |

| ID | Structure | Symmetry | Dimension | Classification | Realization |
|---|---|---|---|---|---|
| R04 | 0029 reviewer-ready | 0030 reviewer-ready, 0036 blocked | 0031 reviewer-ready | 0032 reviewer-ready, 0034 blocked | 0033 reviewer-ready, 0035 blocked |

Numbers refer to [claims](../data/claims/claims.jsonl). The torus subgroup and the full automorphism object have separate claims.
<!-- /pilot-03 -->

<!-- first-pilots -->
### [First two pilot packets](review/PILOTS_01_02.md)

Each cell lists [claim numbers](../data/claims/claims.jsonl) and their editorial states. A ready assertion does not finalize a record. MSC2020 codes follow [Foundations](FOUNDATIONS.md).

| ID | MSC2020 | Structure | Symmetry | Dimension | Classification | Realization |
|---|---|---|---|---|---|---|
| F01 | 03E20 | 0001 reviewer-ready | 0002 reviewer-ready | 0003 reviewer-ready | 0004 reviewer-ready | 0005 reviewer-ready |
| F02 | 46L05 | 0006 reviewer-ready | 0007 reviewer-ready | 0008 reviewer-ready, 0011 blocked | 0009 reviewer-ready | 0010 reviewer-ready |
| F03 | 14F20 11R32 | 0012 reviewer-ready | 0013 reviewer-ready | 0014 reviewer-ready | 0015 reviewer-ready | 0016 reviewer-ready |
| C01 | 54F45 54D30 | 0017 reviewer-ready | 0018 reviewer-ready | 0019 reviewer-ready, 0022 reviewer-ready | 0020 reviewer-ready | 0021 reviewer-ready |
| C02 | 28A80 54F45 | 0023 reviewer-ready | 0024 reviewer-ready | 0025 reviewer-ready, 0026 reviewer-ready | 0027 reviewer-ready | 0028 reviewer-ready |

Pilot cells · 1 blocked · 27 reviewer-ready. Presentation review remains open.

<!-- /first-pilots -->

## Register

[Ontology rules](ONTOLOGY.md) · [Foundations and quotients](FOUNDATIONS.md) · [Classifiers and dimensions](DIMENSIONS.md) · [Arithmetic](ARITHMETIC.md)

**Family review** · [T01–T15](FAMILIES_01_15.md) · [T16–T30](FAMILIES_16_30.md) · [T31–T45](FAMILIES_31_45.md)

All 45 master families have a scoped model and language notes, with 85 MSC2020 assignments. The eight M1 cases add 48 draft records and 82 assignments. O01 adds 21 records and 38 assignments. O02 adds 25 records and 48 assignments. O03 adds 10 records and 21 assignments. O04 adds 26 records and 50 assignments. O05 adds 21 records and 43 assignments. O06 adds 16 records and 35 assignments. O07 adds 16 records and 34 assignments. O08 adds 30 records and 63 assignments. O09 adds 7 records and 14 assignments. O10 adds 31 records and 64 assignments. O11 adds 21 records and 47 assignments. O12 adds 24 records and 53 assignments. O13 adds 23 records and 52 assignments. O14 adds 19 records and 42 assignments. O15 adds 26 records and 56 assignments. O16 adds 21 records and 52 assignments. O17 adds 25 records and 65 assignments. O18 adds 19 records and 49 assignments. O19 adds 33 records and 91 assignments. O20 adds 24 records and 60 assignments. O21 adds 25 records and 63 assignments. O22 adds 28 records and 81 assignments. Q01 adds 23 records and 56 assignments. Q02 adds 13 records and 33 assignments. Q03 adds 27 records and 66 assignments. Q04 adds 23 records and 144 assignments. Q05 adds 19 records and 35 assignments. Q06 adds 22 records and 53 assignments. Q07 adds 11 records and 30 assignments. Q08 adds 40 records and 89 assignments. Q09 adds 11 records and 30 assignments. Q10 adds 15 records and 42 assignments. Q11 adds 12 records and 36 assignments. Direct supplemental reviews add 46 records and 137 assignments. Together these are 846 records with 2039 assignments across 591 distinct codes. All 334 O01–O22 source rows have draft links. T-IDs identify families only. Individual objects need their own tags and review. In the Review column, each linked ID is followed by its primary code and any secondary codes. Scope is limited to the named record, especially for compound rows. Principle marks remain draft pending human review. Run `python3 scripts/check_coverage.py` with Poppler installed to check links and code membership. Mathematical appropriateness requires separate review.

## Supplemental review index

The first pass covers all 795 manuscript mentions. One record can address several mentions, and a compound mention can require several records. Keep aliases visible until canonical identities have been checked.

| Supplement | Direct reviews | Focus |
|---|---:|---|
| [X01 · Sites of tests and descent](SUPPLEMENTAL_01_DESCENT.md) | 1 | Sheaves and hypersheaves on sites of tests, for the categories of tests in use |
| [X02 · Motivic Galois groups](SUPPLEMENTAL_02_GALOIS.md) | 1 | Tensor automorphisms of fiber functors, the motivic Galois groups |
| [X05 · Readings of duality and fibration](SUPPLEMENTAL_05_MEANINGS.md) | 2 | Six readings of duality and five of fibration, with what implies what |
| [X05 · Relations](SUPPLEMENTAL_05_RELATIONS.md) | 13 | Edge meanings, directions and universal properties |
| [X06 · Langlands diagram](SUPPLEMENTAL_06_AUTOMORPHIC.md) | 3 | Construction, converse and residual congruence for Δ |
| [X07 · Integral structures on realizations](SUPPLEMENTAL_07_LATTICES.md) | 1 | Lattices in the realizations of a motive, with their finite and local forms |
| [X08 · Complex surfaces, Calabi–Yau threefolds, exotic spheres and Niemeier lattices](SUPPLEMENTAL_08_COMPLEX.md) | 7 | Hopf, Kodaira and Kodaira–Thurston manifolds, Calabi–Yau threefolds, exotic spheres and Niemeier lattices |
| [X08 · Model geometries, knots and surgery](SUPPLEMENTAL_08_THREE.md) | 4 | The eight geometries of Thurston, knots, the trefoil complement and surgery |
| [X08 · Dimension and examples](SUPPLEMENTAL_08_TOPOLOGY.md) | 5 | Classifying spaces, stable periodicity and real division algebras |
| [X09 · Horizons, energy and entropy in gravity](SUPPLEMENTAL_09_GRAVITY.md) | 3 | De Sitter space with its static patch, ADM energy and the entropy of stationary black holes |
| [X10 · Arithmetic claims](SUPPLEMENTAL_10_CONJECTURES.md) | 3 | Artin holomorphy, abc and Dedekind zeta RH, all unverified here |
| [X10 · Spectra, unitary groups and the xp model](SUPPLEMENTAL_10_SPECTRA.md) | 3 | The spectral theorem with the parts of a spectrum, Stone’s theorem and the Hamiltonian xp |

### Review key

| Mark | Meaning |
|---|---|
| 🟡 | Draft; captured in manuscript, field not separately accepted |
| 🔍 | Evidence/review pending |
| 🟢 | Accepted for this principle with source and review |
| — | Not applicable, with recorded justification |
| 🔴 | Blocked or disputed |
| ↪ | Superseded/alias (retain canonical link) |

S = structure, Sy = symmetry, D = typed dimension, C = classification, R = realization. **G/T/Cn/Sch** = four languages (Grothendieck/Tannakian/Connes/Scholze). For each, a future result must be accepted, unknown or N/A with reason. 🟡 is not evidence of a theorem. Mathematical status (definition, theorem, conjecture, analogy, etc.) must be set independently; Lean verification is separate. No accepted rows = no finalized entries.

## 45 master families

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| T01 | Set-theoretic geometry — Elements and maps | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T01](FAMILIES_01_15.md#t01) 18B05 03E20 | Not assessed |
| T02 | Order and lattice geometry — Partial orders, joins and meets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T02](FAMILIES_01_15.md#t02) 06A06 06B05 | Not assessed |
| T03 | Combinatorial geometry — Incidence and adjacency | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T03](FAMILIES_01_15.md#t03) 05C60 51A05 · [K06](OBJECTS_01_CELLS.md#k06) 05E45 55U10 · [K11](OBJECTS_01_INCIDENCE.md#k11) 05B35 · [K12](OBJECTS_01_INCIDENCE.md#k12) 18A10 16G20 · [K13](OBJECTS_01_INCIDENCE.md#k13) 51E30 05B30 · [K14](OBJECTS_01_INCIDENCE.md#k14) 51E24 20F55 · [K15](OBJECTS_01_INCIDENCE.md#k15) 51E24 · [K16](OBJECTS_01_INCIDENCE.md#k16) 14M25 · [K05](OBJECTS_01_SETS.md#k05) 05C60 05C50 · [J14](OBJECTS_07_AFFINE.md#j14) 51A05 51A30 51A35 51A15 · [W20](OBJECTS_11_BUILDINGS.md#w20) 20G25 51E24 20E42 · [DG02](OBJECTS_14_TROPICAL.md#dg02) 52B05 14T15 | Not assessed |
| T04 | Topological geometry — Open sets and continuity | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T04](FAMILIES_01_15.md#t04) 54A05 54D10 | Not assessed |
| T05 | Point-free geometry — Locales and frames | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T05](FAMILIES_01_15.md#t05) 18F70 06D22 | Not assessed |
| T06 | Homotopy geometry — Homotopy types and higher paths | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T06](FAMILIES_01_15.md#t06) 55P15 18N60 | Not assessed |
| T07 | Piecewise-linear geometry — Simplices and linear gluing | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T07](FAMILIES_01_15.md#t07) 57Q05 57Q25 · [K06](OBJECTS_01_CELLS.md#k06) 05E45 55U10 · [L02](OBJECTS_04_MANIFOLDS.md#l02) 57Q25 57Q15 · [L26](OBJECTS_04_MANIFOLDS.md#l26) 57Q25 57R10 57R55 | Not assessed |
| T08 | Differential geometry — Differentiable structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T08](FAMILIES_01_15.md#t08) 58A05 58C25 | Not assessed |
| T09 | Generalized smooth geometry — Smooth plots, generalized functions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T09](FAMILIES_01_15.md#t09) 58A40 18F20 · [L07](OBJECTS_04_SMOOTH.md#l07) 58A40 18F20 · [L08](OBJECTS_04_SMOOTH.md#l08) 58A40 · [L09](OBJECTS_04_SMOOTH.md#l09) 58A40 18F20 · [L10](OBJECTS_04_SMOOTH.md#l10) 58A50 · [L11](OBJECTS_04_SMOOTH.md#l11) 58A50 · [L12](OBJECTS_04_SMOOTH.md#l12) 58A50 58A12 · [V05](OBJECTS_09_SINGULARITIES.md#v05) 58A35 58A40 · [DY17](OBJECTS_21_MANIFOLDS.md#dy17) 58B10 46T10 | Not assessed |
| T10 | Metric geometry — Distances | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T10](FAMILIES_01_15.md#t10) 54E35 51F30 | Not assessed |
| T11 | Measure-theoretic geometry — Measures and integration | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T11](FAMILIES_01_15.md#t11) 28A12 28A25 · [G02](OBJECTS_05_COMPARISON.md#g02) 54E35 28A12 · [I01](OBJECTS_06_MEASURES.md#i01) 28A12 60A10 · [I02](OBJECTS_06_MEASURES.md#i02) 28A60 06E05 | Not assessed |
| T12 | Probability geometry — Probability distributions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T12](FAMILIES_01_15.md#t12) 60A10 60A05 · [I01](OBJECTS_06_MEASURES.md#i01) 28A12 60A10 · [I03](OBJECTS_06_MEASURES.md#i03) 60G15 60E05 · [I04](OBJECTS_06_MEASURES.md#i04) 28C20 60J65 60G15 · [I15](OBJECTS_06_MEASURES.md#i15) 28C20 60G15 46G12 · [I12](OBJECTS_06_STATES.md#i12) 82B05 94A17 · [I05](OBJECTS_06_TRANSPORT.md#i05) 60B05 60B10 · [I06](OBJECTS_06_TRANSPORT.md#i06) 49Q22 60B10 | Not assessed |
| T13 | Riemannian geometry — Positive-definite metrics | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T13](FAMILIES_01_15.md#t13) 53C20 53B20 | Not assessed |
| T14 | Pseudo-Riemannian geometry — Nondegenerate indefinite metrics | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T14](FAMILIES_01_15.md#t14) 53C50 53B30 | Not assessed |
| T15 | Affine and projective geometry — Affine/projective incidence | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T15](FAMILIES_01_15.md#t15) 51A05 51A15 · [K13](OBJECTS_01_INCIDENCE.md#k13) 51E30 05B30 · [J01](OBJECTS_07_AFFINE.md#j01) 51N10 51A15 · [J12](OBJECTS_07_AFFINE.md#j12) 51A05 51N15 · [J14](OBJECTS_07_AFFINE.md#j14) 51A05 51A30 51A35 51A15 · [Y19](OBJECTS_10_SCHEMES.md#y19) 14A15 14R10 · [Y20](OBJECTS_10_SCHEMES.md#y20) 14N05 14A15 | Not assessed |
| T16 | Conformal geometry — Metrics up to local scaling | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T16](FAMILIES_16_30.md#t16) 53C18 · [J04](OBJECTS_07_CONFORMAL.md#j04) 53C18 · [J05](OBJECTS_07_CONFORMAL.md#j05) 53C18 53B05 | Not assessed |
| T17 | Complex geometry — Holomorphic structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T17](FAMILIES_16_30.md#t17) 32Q99 32C15 | Not assessed |
| T18 | Symplectic geometry — Closed nondegenerate 2-forms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T18](FAMILIES_16_30.md#t18) 53D05 | Not assessed |
| T19 | Contact geometry — Maximally nonintegrable distributions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T19](FAMILIES_16_30.md#t19) 53D10 · [N14](OBJECTS_08_HOLONOMY.md#n14) 53C25 53D10 · [N06](OBJECTS_08_INTEGRABILITY.md#n06) 53D10 53D05 · [N19](OBJECTS_08_POISSON.md#n19) 53D17 53D10 | Not assessed |
| T20 | Poisson geometry — Poisson brackets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T20](FAMILIES_16_30.md#t20) 53D17 | Not assessed |
| T21 | Generalized and exceptional geometry — Extended tangent structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T21](FAMILIES_16_30.md#t21) 53D18 53C15 · [N23](OBJECTS_08_GENERALIZED.md#n23) 53D18 53D17 · [N24](OBJECTS_08_GENERALIZED.md#n24) 53D18 32Q60 · [N28](OBJECTS_08_GENERALIZED.md#n28) 53D18 32Q15 · [N25](OBJECTS_08_GENERALIZED.md#n25) 53D18 83E50 · [N30](OBJECTS_08_GENERALIZED.md#n30) 53D18 83E50 53C10 · [N18](OBJECTS_08_POISSON.md#n18) 53D17 53D18 | Not assessed |
| T22 | Special holonomy geometry — Parallel tensors, reduced holonomy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T22](FAMILIES_16_30.md#t22) 53C29 53C10 | Not assessed |
| T23 | Lie and homogeneous geometry — Continuous symmetry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T23](FAMILIES_16_30.md#t23) 22F30 22E15 · [G17](OBJECTS_05_HOMOGENEOUS.md#g17) 53C35 51M10 · [G18](OBJECTS_05_HOMOGENEOUS.md#g18) 22F30 22E15 · [Y06](OBJECTS_10_GROUPS.md#y06) 14L15 14L10 · [W11](OBJECTS_11_DUALITY.md#w11) 18M25 20G05 · [W06](OBJECTS_11_FLAGS.md#w06) 14M17 14L30 · [W01](OBJECTS_11_GROUPS.md#w01) 22E15 22E60 · [W02](OBJECTS_11_GROUPS.md#w02) 20G07 14L17 · [W16](OBJECTS_11_ROOTS.md#w16) 20G07 17B22 · [ST03](OBJECTS_15_GROUPOIDS.md#st03) 22A22 46L55 | Not assessed |
| T24 | Convex and integral geometry — Convexity, valuations, integral transforms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T24](FAMILIES_16_30.md#t24) 52A20 53C65 · [J09](OBJECTS_07_CONVEX.md#j09) 52A20 · [J10](OBJECTS_07_CONVEX.md#j10) 52B45 53C65 · [J11](OBJECTS_07_CONVEX.md#j11) 53C65 52A22 · [J15](OBJECTS_07_CONVEX.md#j15) 53C65 52A22 44A12 · [J16](OBJECTS_07_CONVEX.md#j16) 52A01 08C15 18C15 | Not assessed |
| T25 | Stratified and singular geometry — Geometric strata | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T25](FAMILIES_16_30.md#t25) 58A35 32S60 · [L13](OBJECTS_04_FOLIATIONS.md#l13) 57R18 58H05 · [V06](OBJECTS_09_QUOTIENTS.md#v06) 57R18 54B15 · [V04](OBJECTS_09_SINGULARITIES.md#v04) 14B05 14H20 · [V05](OBJECTS_09_SINGULARITIES.md#v05) 58A35 58A40 · [V01](OBJECTS_09_STRATA.md#v01) 58A35 57N80 · [V02](OBJECTS_09_STRATA.md#v02) 55N33 57N80 · [V03](OBJECTS_09_STRATA.md#v03) 57N80 58A35 · [V07](OBJECTS_09_STRATA.md#v07) 53C23 58A35 | Not assessed |
| T26 | Algebraic geometry — Ringed and polynomial spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T26](FAMILIES_16_30.md#t26) 14A15 · [Y12](OBJECTS_10_LIMITS.md#y12) 14A20 18F20 · [Y13](OBJECTS_10_LIMITS.md#y13) 14D15 13J10 · [Y14](OBJECTS_10_LIMITS.md#y14) 14A20 18A30 · [Y15](OBJECTS_10_LIMITS.md#y15) 18A30 14A15 · [Y09](OBJECTS_10_SCHEMES.md#y09) 14A15 · [Y01](OBJECTS_10_VARIETIES.md#y01) 14A10 14R05 · [DG09](OBJECTS_14_ABSOLUTE.md#dg09) 14A23 20M14 · [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 | Not assessed |
| T27 | Arithmetic geometry — Arithmetic bases and realizations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T27](FAMILIES_16_30.md#t27) 14G40 14G25 · [Y09](OBJECTS_10_SCHEMES.md#y09) 14A15 · [U13](OBJECTS_12_FIELDS.md#u13) 12J25 14G20 · [U03](OBJECTS_12_MODELS.md#u03) 14G40 14A15 · [U04](OBJECTS_12_MODELS.md#u04) 14G40 14D06 · [U05](OBJECTS_12_MODELS.md#u05) 14G40 11G50 · [U21](OBJECTS_12_QUOTIENTS.md#u21) 22E55 11R56 · [Z13](OBJECTS_13_CLASSICAL.md#z13) 32C15 32B05 · [DG19](OBJECTS_14_ABSOLUTE.md#dg19) 14A23 18C15 14M25 · [AM03](OBJECTS_18_MODULAR.md#am03) 14D23 14G35 14H52 · [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) 11G09 14G15 11F70 | Not assessed |
| T28 | Analytic geometry — Convergent functions, analytic rings | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T28](FAMILIES_16_30.md#t28) 32C15 32A10 · [Z03](OBJECTS_13_AFFINOIDS.md#z03) 14G22 12J25 · [Z04](OBJECTS_13_AFFINOIDS.md#z04) 14G22 14G20 · [Z05](OBJECTS_13_AFFINOIDS.md#z05) 14G22 12J25 · [Z21](OBJECTS_13_AFFINOIDS.md#z21) 14G22 46J05 13A18 · [Z01](OBJECTS_13_CLASSICAL.md#z01) 32C05 32C07 · [Z13](OBJECTS_13_CLASSICAL.md#z13) 32C15 32B05 · [Z02](OBJECTS_13_CLASSICAL.md#z02) 32E10 32C35 · [DC10](OBJECTS_16_ANALYTIC.md#dc10) 18F20 46M15 18N60 · [DC20](OBJECTS_16_ANALYTIC.md#dc20) 18F20 14A30 18N60 14G22 | Not assessed |
| T29 | Non-Archimedean geometry — Valuations and ultrametric norms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T29](FAMILIES_16_30.md#t29) 14G22 12J25 · [G07](OBJECTS_05_METRICS.md#g07) 54E35 12J25 · [U13](OBJECTS_12_FIELDS.md#u13) 12J25 14G20 · [Z14](OBJECTS_13_AFFINOIDS.md#z14) 14G22 46S10 · [Z03](OBJECTS_13_AFFINOIDS.md#z03) 14G22 12J25 · [Z04](OBJECTS_13_AFFINOIDS.md#z04) 14G22 14G20 · [Z05](OBJECTS_13_AFFINOIDS.md#z05) 14G22 12J25 · [Z07](OBJECTS_13_DESCENT.md#z07) 14G45 18F20 · [Z10](OBJECTS_13_DESCENT.md#z10) 14G45 14D23 · [Z06](OBJECTS_13_PERFECTOID.md#z06) 14G45 14G22 | Not assessed |
| T30 | Tropical and characteristic-one geometry — Idempotent algebra | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T30](FAMILIES_16_30.md#t30) 14T10 15A80 · [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [DG01](OBJECTS_14_TROPICAL.md#dg01) 14T20 14T15 · [DG12](OBJECTS_14_TROPICAL.md#dg12) 14T20 14G22 · [DG02](OBJECTS_14_TROPICAL.md#dg02) 52B05 14T15 · [DG03](OBJECTS_14_TROPICAL.md#dg03) 16Y60 14T10 · [DG13](OBJECTS_14_TROPICAL.md#dg13) 12K10 15A80 · [DG18](OBJECTS_14_TROPICAL.md#dg18) 14T15 14T10 14T20 | Not assessed |
| T31 | Logarithmic geometry — Boundary and degeneration | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T31](FAMILIES_31_45.md#t31) 14A21 14D06 · [DG06](OBJECTS_14_CONES.md#dg06) 14A21 14M25 · [DG15](OBJECTS_14_CONES.md#dg15) 14A21 14D23 14M25 · [DG04](OBJECTS_14_LOG.md#dg04) 14A21 14D06 · [DG14](OBJECTS_14_LOG.md#dg14) 14D06 14A21 14B05 · [DG05](OBJECTS_14_LOG.md#dg05) 14A21 14D23 · [DG08](OBJECTS_14_LOG.md#dg08) 14A21 32C15 | Not assessed |
| T32 | Groupoid and stack geometry — Descent and automorphisms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T32](FAMILIES_31_45.md#t32) 14D23 22A22 · [L13](OBJECTS_04_FOLIATIONS.md#l13) 57R18 58H05 · [Z09](OBJECTS_13_DESCENT.md#z09) 14D23 18F20 · [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [ST14](OBJECTS_15_GERBES.md#st14) 18F20 14F20 · [ST01](OBJECTS_15_GROUPOIDS.md#st01) 18B40 55U10 · [ST02](OBJECTS_15_GROUPOIDS.md#st02) 58H05 22A22 · [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 · [OS22](OBJECTS_20_FACTORS.md#os22) 37A20 22A22 46L10 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| T33 | Topos geometry — Sheaves on sites | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T33](FAMILIES_31_45.md#t33) 18F10 18B25 · [ST15](OBJECTS_15_TOPOI.md#st15) 18F20 18F10 · [ST16](OBJECTS_15_TOPOI.md#st16) 18F10 18B25 · [ST20](OBJECTS_15_TOPOI.md#st20) 18B25 03G30 · [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40) 18F10 18F20 18A25 18N60 | Not assessed |
| T34 | Higher and derived geometry — Higher morphisms, derived intersections | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T34](FAMILIES_31_45.md#t34) 14A30 18N60 · [D01](OBJECTS_03_INVARIANTS.md#d01) 55P15 55P10 · [D07](OBJECTS_03_STABLE.md#d07) 55P42 55N20 · [D09](OBJECTS_03_STABLE.md#d09) 18N60 18N50 · [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 · [DC02](OBJECTS_16_DERIVED.md#dc02) 14A30 18N60 · [DC06](OBJECTS_16_DERIVED.md#dc06) 18G80 13D09 · [DC03](OBJECTS_16_SPECTRAL.md#dc03) 14A30 55P43 · [DC04](OBJECTS_16_SPECTRAL.md#dc04) 14A30 14D23 | Not assessed |
| T35 | Condensed and analytic categorical geometry — Sheaf-theoretic analytic structure | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T35](FAMILIES_31_45.md#t35) 18F20 46M15 · [DC10](OBJECTS_16_ANALYTIC.md#dc10) 18F20 46M15 18N60 · [DC20](OBJECTS_16_ANALYTIC.md#dc20) 18F20 14A30 18N60 14G22 · [DC07](OBJECTS_16_CONDENSED.md#dc07) 18F20 18F60 · [DC15](OBJECTS_16_CONDENSED.md#dc15) 18F20 46M15 · [DC08](OBJECTS_16_CONDENSED.md#dc08) 46M18 18F20 · [DC09](OBJECTS_16_CONDENSED.md#dc09) 46M15 46M18 | Not assessed |
| T36 | Noncommutative geometry — Noncommutative algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T36](FAMILIES_31_45.md#t36) 58B34 46L05 · [NQ01](OBJECTS_19_CATEGORIES.md#nq01) 14A22 16E45 · [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [OS04](OBJECTS_20_FACTORS.md#os04) 46L10 46L36 · [OS05](OBJECTS_20_SPECTRAL.md#os05) 58B34 46L87 · [ZD27](CLASSIFIERS_03_DEGREES.md#zd27) 16E45 16W50 16E35 18G70 · [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18) 46L08 46L05 16D90 · [PR19](CLASSIFIERS_05_REPRESENTATIONS.md#pr19) 46L85 58B34 46L10 14A22 | Not assessed |
| T37 | Quantum geometry — Quantization, quantum symmetry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T37](FAMILIES_31_45.md#t37) 46L67 20G42 · [NQ23](OBJECTS_19_QUANTUM.md#nq23) 46L67 58B32 · [NQ27](OBJECTS_19_QUANTUM.md#nq27) 16T20 17B37 20G42 46L67 | Not assessed |
| T38 | Spectral geometry — Operators and spectral invariants | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T38](FAMILIES_31_45.md#t38) 58J50 58J53 · [OS05](OBJECTS_20_SPECTRAL.md#os05) 58B34 46L87 · [OS06](OBJECTS_20_SPECTRAL.md#os06) 58B34 46L10 58J42 · [OS07](OBJECTS_20_SPECTRAL.md#os07) 53C27 58J50 58B34 · [OS08](OBJECTS_20_SPECTRAL.md#os08) 58J53 11H06 · [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) 58B34 46L87 · [SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07) 11F25 11F37 11F66 | Not assessed |
| T39 | Continuous geometry — Modular lattices and real-valued rank | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T39](FAMILIES_31_45.md#t39) 06C20 46L10 · [K21](OBJECTS_01_ORDER.md#k21) 06C20 46L10 · [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [ZD22](CLASSIFIERS_03_RANKS.md#zd22) 06C20 15A03 · [PR15](CLASSIFIERS_05_REPRESENTATIONS.md#pr15) 06C20 46L10 | Not assessed |
| T40 | Information geometry — Statistical models, entropy, divergence | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T40](FAMILIES_31_45.md#t40) 53B12 62B11 · [I07](OBJECTS_06_INFORMATION.md#i07) 62B11 62B10 · [I08](OBJECTS_06_INFORMATION.md#i08) 53B12 62B11 · [I09](OBJECTS_06_INFORMATION.md#i09) 53B12 62B11 · [I10](OBJECTS_06_INFORMATION.md#i10) 94A17 62H30 · [I13](OBJECTS_06_INFORMATION.md#i13) 94A17 62B10 · [I16](OBJECTS_06_INFORMATION.md#i16) 53B12 62B11 53A15 | Not assessed |
| T41 | Dynamical geometry — Flows, actions and evolution | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T41](FAMILIES_31_45.md#t41) 37B02 37C27 · [ST03](OBJECTS_15_GROUPOIDS.md#st03) 22A22 46L55 · [OS15](OBJECTS_20_FACTORS.md#os15) 46L10 46L40 · [OS24](OBJECTS_20_FACTORS.md#os24) 46L55 46L10 22D25 · [DY01](OBJECTS_21_FLOWS.md#dy01) 37C10 37C27 · [DY06](OBJECTS_21_SYSTEMS.md#dy06) 37A25 37A05 37A30 37A46 · [DY24](OBJECTS_21_SYSTEMS.md#dy24) 37B10 37B51 37B40 | Not assessed |
| T42 | Infinite-dimensional geometry — Function spaces, infinite-dimensional manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T42](FAMILIES_31_45.md#t42) 58B10 46T05 · [DY07](OBJECTS_21_MANIFOLDS.md#dy07) 46C05 58B20 · [DY09](OBJECTS_21_MANIFOLDS.md#dy09) 46A04 46E10 58B10 · [DY17](OBJECTS_21_MANIFOLDS.md#dy17) 58B10 46T10 · [DY11](OBJECTS_21_MAPPINGS.md#dy11) 58D15 55P35 · [DY12](OBJECTS_21_MAPPINGS.md#dy12) 58D15 46T10 · [DY25](OBJECTS_21_MAPPINGS.md#dy25) 58D15 46T10 46E35 58B05 | Not assessed |
| T43 | Synthetic geometry — Axiomatic, categorical and internal geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T43](FAMILIES_31_45.md#t43) 18F40 51K10 · [J14](OBJECTS_07_AFFINE.md#j14) 51A05 51A30 51A35 51A15 · [ST20](OBJECTS_15_TOPOI.md#st20) 18B25 03G30 | Not assessed |
| T44 | Motivic geometry — Cohomological coefficient structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T44](FAMILIES_31_45.md#t44) 14C15 18M25 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 · [MA02](OBJECTS_22_MOTIVES.md#ma02) 14C15 14F20 14F40 · [MA03](OBJECTS_22_MOTIVES.md#ma03) 14C15 19E15 · [MA11](OBJECTS_22_MOTIVES.md#ma11) 14F42 19E15 18G80 · [MA04](OBJECTS_22_MOTIVES.md#ma04) 14F42 55P42 · [MA05](OBJECTS_22_MOTIVES.md#ma05) 14F42 18F10 18G80 · [MA26](OBJECTS_22_MOTIVES.md#ma26) 14F42 19E15 11R70 18M25 · [MA27](OBJECTS_22_MOTIVES.md#ma27) 14F42 55P42 14F08 19E15 · [MA28](OBJECTS_22_MOTIVES.md#ma28) 14F42 18M25 14C30 14C15 | Not assessed |
| T45 | Categorical geometry — Categories and functorial reconstruction | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [T45](FAMILIES_31_45.md#t45) 18A25 18M25 · [W11](OBJECTS_11_DUALITY.md#w11) 18M25 20G05 · [DC06](OBJECTS_16_DERIVED.md#dc06) 18G80 13D09 · [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 · [DC11](OBJECTS_16_OPERATIONS.md#dc11) 18N65 18M05 · [DC21](OBJECTS_16_OPERATIONS.md#dc21) 18F20 14F08 18N60 18A40 · [NQ01](OBJECTS_19_CATEGORIES.md#nq01) 14A22 16E45 · [CL23](CLASSIFIERS_01_MODULI.md#cl23) 14D23 55R35 18F20 · [PR04](CLASSIFIERS_05_TESTS.md#pr04) 14A15 18A25 · [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) 18M25 14L15 · [SX05](SUPPLEMENTAL_05_RELATIONS.md#sx05) 18A22 46L05 | Not assessed |

Finalized: 0 / 45.

## Sets, incidence and orders

**O01** · [Sets and graphs](OBJECTS_01_SETS.md) · [Cellular models](OBJECTS_01_CELLS.md) · [Incidence and fans](OBJECTS_01_INCIDENCE.md) · [Orders and lattices](OBJECTS_01_ORDER.md)

All 21 mentions have draft models. This adds 20 newly linked rows because F01 already covered nonempty finite sets. K02 includes the empty set. The tables fix one model each. The Range lines of K04, K05 and K20 give general definitions of a point, a graph and a domain and name other uses of these words.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O01-001 | Sets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K01](OBJECTS_01_SETS.md#k01) 18B05 03E20 · [ZD01](CLASSIFIERS_03_SPACES.md#zd01) 03E10 54F45 · [PR01](CLASSIFIERS_05_TESTS.md#pr01) 03E20 | Not assessed |
| O01-002 | finite sets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [F01](FOUNDATIONS.md) 03E20 · [K02](OBJECTS_01_SETS.md#k02) 18B05 03E20 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 54F45 | Not assessed |
| O01-003 | discrete spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K03](OBJECTS_01_SETS.md#k03) 54A05 54F45 | Not assessed |
| O01-004 | points | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K04](OBJECTS_01_SETS.md#k04) 54A05 18B05 · [PR01](CLASSIFIERS_05_TESTS.md#pr01) 03E20 · [PR02](CLASSIFIERS_05_TESTS.md#pr02) 54A05 | Not assessed |
| O01-005 | graphs | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K05](OBJECTS_01_SETS.md#k05) 05C60 05C50 | Not assessed |
| O01-006 | abstract simplicial complexes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K06](OBJECTS_01_CELLS.md#k06) 05E45 55U10 | Not assessed |
| O01-007 | simplicial sets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K07](OBJECTS_01_CELLS.md#k07) 18N50 55U10 | Not assessed |
| O01-008 | cubical sets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K08](OBJECTS_01_CELLS.md#k08) 55U35 18F20 | Not assessed |
| O01-009 | CW complexes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K09](OBJECTS_01_CELLS.md#k09) 57Q05 55P15 | Not assessed |
| O01-010 | posets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K10](OBJECTS_01_INCIDENCE.md#k10) 06A06 18B35 · [DG02](OBJECTS_14_TROPICAL.md#dg02) 52B05 14T15 | Not assessed |
| O01-011 | matroids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K11](OBJECTS_01_INCIDENCE.md#k11) 05B35 | Not assessed |
| O01-012 | quivers | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K12](OBJECTS_01_INCIDENCE.md#k12) 18A10 16G20 | Not assessed |
| O01-013 | incidence geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K13](OBJECTS_01_INCIDENCE.md#k13) 51E30 05B30 | Not assessed |
| O01-014 | Coxeter complexes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K14](OBJECTS_01_INCIDENCE.md#k14) 51E24 20F55 · [W08](OBJECTS_11_ROOTS.md#w08) 20F55 51E24 | Not assessed |
| O01-015 | chamber systems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K15](OBJECTS_01_INCIDENCE.md#k15) 51E24 | Not assessed |
| O01-016 | fans of cones | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K16](OBJECTS_01_INCIDENCE.md#k16) 14M25 · [Y08](OBJECTS_10_GROUPS.md#y08) 14M25 14L30 · [DG07](OBJECTS_14_CONES.md#dg07) 14T15 14A21 | Not assessed |
| O01-017 | Boolean algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K17](OBJECTS_01_ORDER.md#k17) 06E05 06E15 | Not assessed |
| O01-018 | Heyting algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K18](OBJECTS_01_ORDER.md#k18) 06D20 03G25 | Not assessed |
| O01-019 | modular lattices | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K19](OBJECTS_01_ORDER.md#k19) 06C05 | Not assessed |
| O01-020 | domains | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K20](OBJECTS_01_ORDER.md#k20) 06B35 68Q55 | Not assessed |
| O01-021 | continuous geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K21](OBJECTS_01_ORDER.md#k21) 06C20 46L10 · [PR15](CLASSIFIERS_05_REPRESENTATIONS.md#pr15) 06C20 46L10 · [FT03](CLASSIFIERS_09_SEMIFINITE.md#ft03) 46L36 46L10 06C20 | Not assessed |

Finalized: 0 / 21.

## Topology and point-free

**O02** · [Separation](OBJECTS_02_SEPARATION.md) · [Sobriety and order](OBJECTS_02_ORDER.md) · [Local models](OBJECTS_02_LOCAL.md) · [Compactness and uniformity](OBJECTS_02_COMPACT.md) · [Locales and frames](OBJECTS_02_LOCALES.md)

All 23 mentions have draft coverage. P07 covers the Hausdorff side of O02-002 and the alias T₂ at O02-007. O02-008 splits into sobriety (P08) and spectral spaces (P24). P12 examines the open-subset classifier on S01 and P15 a finite-prefix presentation of C01. Those two pilot rows were already linked. This pass therefore adds 21 newly linked rows.

**Reading paths.** Follow P07 ⇒ P06 ⇒ P05 for separation, with P04 and P12 testing the converses. Compare P11 → P13 → P14 for a local homeomorphism with a non-Hausdorff total space. Follow P01 → P22 → P21 → P08 to track the information retained by opens and recovered by points.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O02-001 | Topological spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P01](OBJECTS_02_SEPARATION.md#p01) 54A05 18F60 · [PR02](CLASSIFIERS_05_TESTS.md#pr02) 54A05 | Not assessed |
| O02-002 | Hausdorff and non-Hausdorff spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P02](OBJECTS_02_SEPARATION.md#p02) 54D10 · [P07](OBJECTS_02_SEPARATION.md#p07) 54D10 54B10 | Not assessed |
| O02-003 | indiscrete spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P03](OBJECTS_02_SEPARATION.md#p03) 54A05 54D10 · [PR02](CLASSIFIERS_05_TESTS.md#pr02) 54A05 | Not assessed |
| O02-004 | cofinite spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P04](OBJECTS_02_SEPARATION.md#p04) 54A05 54D10 | Not assessed |
| O02-005 | $T_0$ (Kolmogorov) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P05](OBJECTS_02_SEPARATION.md#p05) 54D10 54F05 | Not assessed |
| O02-006 | $T_1$ (Fréchet) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P06](OBJECTS_02_SEPARATION.md#p06) 54D10 | Not assessed |
| O02-007 | $T_2$ (Hausdorff) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P07](OBJECTS_02_SEPARATION.md#p07) 54D10 54B10 | Not assessed |
| O02-008 | sober and spectral spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P08](OBJECTS_02_ORDER.md#p08) 54D10 18F70 · [P24](OBJECTS_02_ORDER.md#p24) 54A05 14A15 | Not assessed |
| O02-009 | Alexandrov topologies | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P09](OBJECTS_02_ORDER.md#p09) 54F05 06A06 | Not assessed |
| O02-010 | Scott topology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P10](OBJECTS_02_ORDER.md#p10) 06B35 54F05 | Not assessed |
| O02-011 | locally Hausdorff spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P11](OBJECTS_02_LOCAL.md#p11) 54D10 54B05 | Not assessed |
| O02-012 | Sierpiński space | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [S01](FOUNDATIONS.md) 54D10 · [P12](OBJECTS_02_LOCAL.md#p12) 54D10 54B30 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 54D10 | Not assessed |
| O02-013 | line with two origins | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P13](OBJECTS_02_LOCAL.md#p13) 54B17 54D10 | Not assessed |
| O02-014 | étalé spaces of sheaves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P14](OBJECTS_02_LOCAL.md#p14) 54B40 18F20 · [ST15](OBJECTS_15_TOPOI.md#st15) 18F20 18F10 | Not assessed |
| O02-015 | Cantor spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [C01](FOUNDATIONS.md) 54F45 54D30 · [P15](OBJECTS_02_COMPACT.md#p15) 54B35 54F45 · [DY21](OBJECTS_21_LIMITS.md#dy21) 18A30 18A35 · [DY05](OBJECTS_21_SYSTEMS.md#dy05) 37B10 37B40 · [ZD01](CLASSIFIERS_03_SPACES.md#zd01) 03E10 54F45 · [ZD04](CLASSIFIERS_03_SPACES.md#zd04) 54F45 54D20 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 54F45 | Not assessed |
| O02-016 | Stone spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P16](OBJECTS_02_COMPACT.md#p16) 06E15 18F70 | Not assessed |
| O02-017 | profinite spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P17](OBJECTS_02_COMPACT.md#p17) 54B35 54D30 · [DC07](OBJECTS_16_CONDENSED.md#dc07) 18F20 18F60 · [DY21](OBJECTS_21_LIMITS.md#dy21) 18A30 18A35 · [DY04](OBJECTS_21_SYSTEMS.md#dy04) 22C05 22D35 54F15 | Not assessed |
| O02-018 | continua | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P18](OBJECTS_02_COMPACT.md#p18) 54F15 54D05 · [DY04](OBJECTS_21_SYSTEMS.md#dy04) 22C05 22D35 54F15 | Not assessed |
| O02-019 | compactifications | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P19](OBJECTS_02_COMPACT.md#p19) 54D35 54D15 | Not assessed |
| O02-020 | uniform spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P20](OBJECTS_02_COMPACT.md#p20) 54E15 54E35 | Not assessed |
| O02-021 | locales | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P21](OBJECTS_02_LOCALES.md#p21) 18F70 06D22 · [ST16](OBJECTS_15_TOPOI.md#st16) 18F10 18B25 · [PR07](CLASSIFIERS_05_DESCENT.md#pr07) 06D22 | Not assessed |
| O02-022 | frames | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P22](OBJECTS_02_LOCALES.md#p22) 06D22 18F70 | Not assessed |
| O02-023 | formal spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P23](OBJECTS_02_LOCALES.md#p23) 18F70 03F65 · [P25](OBJECTS_02_LOCALES.md#p25) 18F70 03F65 | Not assessed |

Finalized: 0 / 23.

## Homotopy

**O03** · [Types and invariants](OBJECTS_03_INVARIANTS.md) · [Classifiers and towers](OBJECTS_03_CLASSIFIERS.md) · [Spectra and higher groupoids](OBJECTS_03_STABLE.md)

All nine O03 mentions have draft models. Q01-007 and X08-016 link the cohomology functor to its representing spaces. Q03-014 links reviews for truncation (D06, ZD14), stable degrees (D07, ZD23) and derived categories (DC06). Next to [B01](DIMENSIONS.md) for Lie groups, the table of D05 takes discrete groups, its Range line every topological group, and D10 small categories and monoids.

**Reading paths.** Compare D02 and D03 on the same pair of spaces to see the effect of retaining products. Follow D04 → D06 to see how Eilenberg–Mac Lane spaces supply the fibers of the Postnikov tower. Follow D07 → D08 to see why recovering a spectrum from its infinite loop space requires connectivity and the coherent operations.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O03-001 | Homotopy types | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D01](OBJECTS_03_INVARIANTS.md#d01) 55P15 55P10 | Not assessed |
| O03-002 | homology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D02](OBJECTS_03_INVARIANTS.md#d02) 55N10 55U15 · [PH24](CLASSIFIERS_08_DUALITIES.md#ph24) 55M05 55N10 55N45 | Not assessed |
| O03-003 | cohomology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D03](OBJECTS_03_INVARIANTS.md#d03) 55N10 55N45 · [CL07](CLASSIFIERS_01_TOPOLOGY.md#cl07) 55P20 55N10 · [ZD06](CLASSIFIERS_03_DEGREES.md#zd06) 20J06 18G20 · [ZD18](CLASSIFIERS_03_DEGREES.md#zd18) 55N30 18F20 18G20 · [PH24](CLASSIFIERS_08_DUALITIES.md#ph24) 55M05 55N10 55N45 | Not assessed |
| O03-004 | Eilenberg--Mac Lane spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D04](OBJECTS_03_CLASSIFIERS.md#d04) 55P20 55N10 · [D05](OBJECTS_03_CLASSIFIERS.md#d05) 55R35 55P20 · [ST13](OBJECTS_15_GERBES.md#st13) 18N60 55P20 55N30 · [CL07](CLASSIFIERS_01_TOPOLOGY.md#cl07) 55P20 55N10 · [ZD14](CLASSIFIERS_03_DEGREES.md#zd14) 55S45 55P20 18N60 | Not assessed |
| O03-005 | classifying spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D05](OBJECTS_03_CLASSIFIERS.md#d05) 55R35 55P20 · [D10](OBJECTS_03_CLASSIFIERS.md#d10) 55R35 18N50 18B40 · [CL01](CLASSIFIERS_01_TOPOLOGY.md#cl01) 55R15 55R35 · [CL02](CLASSIFIERS_01_TOPOLOGY.md#cl02) 55R25 55R35 · [CL03](CLASSIFIERS_01_TOPOLOGY.md#cl03) 55R25 55R35 55R40 · [CL04](CLASSIFIERS_01_TOPOLOGY.md#cl04) 55R15 55R40 · [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05) 55R37 57R15 55R40 · [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06) 55R35 55R15 | Not assessed |
| O03-006 | Postnikov towers | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D06](OBJECTS_03_CLASSIFIERS.md#d06) 55S45 55P20 · [ZD14](CLASSIFIERS_03_DEGREES.md#zd14) 55S45 55P20 18N60 | Not assessed |
| O03-007 | spectra | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D07](OBJECTS_03_STABLE.md#d07) 55P42 55N20 · [DC03](OBJECTS_16_SPECTRAL.md#dc03) 14A30 55P43 · [MA04](OBJECTS_22_MOTIVES.md#ma04) 14F42 55P42 · [ZD23](CLASSIFIERS_03_DEGREES.md#zd23) 18G80 55P42 | Not assessed |
| O03-008 | infinite loop spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D08](OBJECTS_03_STABLE.md#d08) 55P47 55P48 | Not assessed |
| O03-009 | higher groupoids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D09](OBJECTS_03_STABLE.md#d09) 18N60 18N50 · [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [ZD14](CLASSIFIERS_03_DEGREES.md#zd14) 55S45 55P20 18N60 | Not assessed |

Finalized: 0 / 9.

## Smooth and generalized differential

**O04** · [Manifolds and branching](OBJECTS_04_MANIFOLDS.md) · [Generalized smooth models](OBJECTS_04_SMOOTH.md) · [Orbifolds and foliations](OBJECTS_04_FOLIATIONS.md) · [Bundles and connections](OBJECTS_04_BUNDLES.md)

All 22 mentions have draft models. O04-006 separates a branching spacetime (L06) from topology change through a smooth cobordism (L23). L05 fixes a stratified branching space, L04 defines the non-Hausdorff one and L24 the branched manifolds of Williams. L25 defines branching space-times by the causal order alone. Q01-006 retains B01 and gains the principal bundle model. On Q01-012 the review L22 covers flat Betti data only, and CL12, CL18 and CL19 define the Betti, de Rham and étale versions. Q08-001, Q08-002, Q08-008 and Q08-009 link the underlying geometry. Dynamics, gauge stacks and field equations remain outside this pass.

**Reading paths.** Compare L07 → L08 → L07 on the curve-generated plane to test whether scalar functions recover all plots. Compare L13 and L16 to see which symmetries and return maps are lost on passing to a quotient. Follow L03 → L19 → L20 for the change of variance between derivatives and pullback of covectors.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O04-001 | Topological manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L01](OBJECTS_04_MANIFOLDS.md#l01) 57N99 54D10 | Not assessed |
| O04-002 | PL manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L02](OBJECTS_04_MANIFOLDS.md#l02) 57Q25 57Q15 · [L26](OBJECTS_04_MANIFOLDS.md#l26) 57Q25 57R10 57R55 | Not assessed |
| O04-003 | smooth $C^\infty$ manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L03](OBJECTS_04_MANIFOLDS.md#l03) 58A05 58C25 · [OS07](OBJECTS_20_SPECTRAL.md#os07) 53C27 58J50 58B34 · [ZD02](CLASSIFIERS_03_SPACES.md#zd02) 58A05 32Q55 14J28 | Not assessed |
| O04-004 | non-Hausdorff manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L04](OBJECTS_04_MANIFOLDS.md#l04) 54D10 58A05 | Not assessed |
| O04-005 | branching spaces/manifolds (distinguish definitions) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L04](OBJECTS_04_MANIFOLDS.md#l04) 54D10 58A05 · [L05](OBJECTS_04_MANIFOLDS.md#l05) 58A35 57N80 · [L24](OBJECTS_04_MANIFOLDS.md#l24) 57N80 37C70 · [V03](OBJECTS_09_STRATA.md#v03) 57N80 58A35 | Not assessed |
| O04-006 | branching spacetimes and topology change | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L06](OBJECTS_04_MANIFOLDS.md#l06) 53C50 54D10 · [L23](OBJECTS_04_MANIFOLDS.md#l23) 57R70 57Z05 · [L25](OBJECTS_04_MANIFOLDS.md#l25) 06A06 83A05 | Not assessed |
| O04-007 | diffeological spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L07](OBJECTS_04_SMOOTH.md#l07) 58A40 18F20 | Not assessed |
| O04-008 | differential spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L08](OBJECTS_04_SMOOTH.md#l08) 58A40 | Not assessed |
| O04-009 | differentiable spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L09](OBJECTS_04_SMOOTH.md#l09) 58A40 18F20 | Not assessed |
| O04-010 | supermanifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L10](OBJECTS_04_SMOOTH.md#l10) 58A50 | Not assessed |
| O04-011 | graded manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L11](OBJECTS_04_SMOOTH.md#l11) 58A50 | Not assessed |
| O04-012 | Q-manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L12](OBJECTS_04_SMOOTH.md#l12) 58A50 58A12 | Not assessed |
| O04-013 | orbifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L13](OBJECTS_04_FOLIATIONS.md#l13) 57R18 58H05 · [V06](OBJECTS_09_QUOTIENTS.md#v06) 57R18 54B15 · [U06](OBJECTS_12_QUOTIENTS.md#u06) 11F06 14G35 · [ST09](OBJECTS_15_ORBIFOLDS.md#st09) 57R18 57S17 · [ST11](OBJECTS_15_ORBIFOLDS.md#st11) 57R18 57M60 | Not assessed |
| O04-014 | foliations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L14](OBJECTS_04_FOLIATIONS.md#l14) 57R30 53C12 · [NQ11](OBJECTS_19_DYNAMICS.md#nq11) 57R30 46L55 | Not assessed |
| O04-015 | leaves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L15](OBJECTS_04_FOLIATIONS.md#l15) 57R30 57R42 | Not assessed |
| O04-016 | Reeb foliation of $S^3$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L16](OBJECTS_04_FOLIATIONS.md#l16) 57R30 57K30 | Not assessed |
| O04-017 | fiber bundles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L17](OBJECTS_04_BUNDLES.md#l17) 55R10 55R15 · [DY03](OBJECTS_21_FLOWS.md#dy03) 55R10 37C10 · [CL02](CLASSIFIERS_01_TOPOLOGY.md#cl02) 55R25 55R35 · [CL03](CLASSIFIERS_01_TOPOLOGY.md#cl03) 55R25 55R35 55R40 | Not assessed |
| O04-018 | principal bundles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L18](OBJECTS_04_BUNDLES.md#l18) 55R10 55R35 · [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 · [ST12](OBJECTS_15_ORBIFOLDS.md#st12) 57K35 57S15 57R18 · [DY20](OBJECTS_21_MAPPINGS.md#dy20) 53C05 58D19 70S15 · [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06) 55R35 55R15 · [PH09](CLASSIFIERS_08_CLASSICAL.md#ph09) 70S15 53C07 | Not assessed |
| O04-019 | tangent bundles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L19](OBJECTS_04_BUNDLES.md#l19) 58A32 57R22 · [SG01](CLASSIFIERS_02_FRAMES.md#sg01) 53C10 55R40 · [PH01](CLASSIFIERS_08_CLASSICAL.md#ph01) 70G10 70H03 | Not assessed |
| O04-020 | cotangent bundles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L20](OBJECTS_04_BUNDLES.md#l20) 58A32 53D05 · [PH02](CLASSIFIERS_08_CLASSICAL.md#ph02) 70H05 53D05 | Not assessed |
| O04-021 | Möbius strips | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L21](OBJECTS_04_BUNDLES.md#l21) 57R22 57R20 · [SG01](CLASSIFIERS_02_FRAMES.md#sg01) 53C10 55R40 | Not assessed |
| O04-022 | connections | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L22](OBJECTS_04_BUNDLES.md#l22) 53C05 53C07 · [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18) 14D20 14F10 53C05 · [SG02](CLASSIFIERS_02_FRAMES.md#sg02) 53C10 53B20 53C20 · [SG12](CLASSIFIERS_02_FRAMES.md#sg12) 53C29 53C05 · [PH08](CLASSIFIERS_08_CLASSICAL.md#ph08) 78A25 53C05 | Not assessed |

Finalized: 0 / 22.

## Metric and curvature

**O05** · [Comparison and length](OBJECTS_05_COMPARISON.md) · [Hyperbolicity, ultrametrics and trees](OBJECTS_05_METRICS.md) · [Smooth metrics](OBJECTS_05_TENSORS.md) · [Nil and homogeneous geometry](OBJECTS_05_HOMOGENEOUS.md)

All 18 mentions have draft models. G15 and G19 share O05-015 and use the same Heisenberg group. The table of G02 takes probability measures of full support, and its Range line every locally finite measure. G04 and G20 treat upper curvature bounds. G08 works self-similar sets with the open set condition, and G21 defines the other uses of the word fractal. Cross-references to ℚₚ, relativity, frame groups and dimension conventions cover the indicated geometric aspects only. Spin lifts and gravitational dynamics remain outside this review.

**Reading paths.** Compare G03 and G04 on the G09 tripod for opposite triangle inequalities. Contrast the unattained infimum in G05 with local minimization in G16. Compare G10, G14, G15 and G19 for a three-dimensional manifold with two different Hausdorff dimensions depending on the chosen distance.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O05-001 | Metric spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G01](OBJECTS_05_COMPARISON.md#g01) 54E35 51F30 · [OS21](OBJECTS_20_SPECTRAL.md#os21) 58B34 46L87 · [ZD13](CLASSIFIERS_03_GROWTH.md#zd13) 51F30 20F65 20F69 | Not assessed |
| O05-002 | metric measure spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G02](OBJECTS_05_COMPARISON.md#g02) 54E35 28A12 | Not assessed |
| O05-003 | Alexandrov curvature spaces (not Alexandrov topologies) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G03](OBJECTS_05_COMPARISON.md#g03) 53C23 51K05 · [G20](OBJECTS_05_COMPARISON.md#g20) 53C23 51K05 | Not assessed |
| O05-004 | CAT(0) spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G04](OBJECTS_05_COMPARISON.md#g04) 53C23 51K05 | Not assessed |
| O05-005 | length spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G05](OBJECTS_05_COMPARISON.md#g05) 51K05 53C23 | Not assessed |
| O05-006 | Gromov-hyperbolic spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G06](OBJECTS_05_METRICS.md#g06) 51F30 53C23 | Not assessed |
| O05-007 | ultrametric spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G07](OBJECTS_05_METRICS.md#g07) 54E35 12J25 | Not assessed |
| O05-008 | fractals | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G08](OBJECTS_05_METRICS.md#g08) 28A80 28A78 · [G21](OBJECTS_05_METRICS.md#g21) 28A80 28A78 54F45 · [ZD05](CLASSIFIERS_03_SPACES.md#zd05) 28A78 28A80 · [ZD16](CLASSIFIERS_03_SPACES.md#zd16) 28A80 28A78 | Not assessed |
| O05-009 | $\mathbb R$-trees | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G09](OBJECTS_05_METRICS.md#g09) 51K05 53C23 · [W14](OBJECTS_11_BUILDINGS.md#w14) 51E24 22E50 | Not assessed |
| O05-010 | Riemannian | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G10](OBJECTS_05_TENSORS.md#g10) 53C20 53B20 · [SG02](CLASSIFIERS_02_FRAMES.md#sg02) 53C10 53B20 53C20 · [SG12](CLASSIFIERS_02_FRAMES.md#sg12) 53C29 53C05 | Not assessed |
| O05-011 | pseudo-Riemannian | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G11](OBJECTS_05_TENSORS.md#g11) 53B30 53C50 · [SG03](CLASSIFIERS_02_FRAMES.md#sg03) 53B30 53C50 53C10 | Not assessed |
| O05-012 | Lorentzian | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G11](OBJECTS_05_TENSORS.md#g11) 53B30 53C50 · [G12](OBJECTS_05_TENSORS.md#g12) 53C50 53B30 · [SG03](CLASSIFIERS_02_FRAMES.md#sg03) 53B30 53C50 53C10 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 53C50 · [PH07](CLASSIFIERS_08_CLASSICAL.md#ph07) 83C05 53C27 | Not assessed |
| O05-013 | Finsler | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G13](OBJECTS_05_TENSORS.md#g13) 53C60 53B40 | Not assessed |
| O05-014 | sub-Riemannian manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G14](OBJECTS_05_TENSORS.md#g14) 53C17 58A30 | Not assessed |
| O05-015 | Nil and Heisenberg geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G15](OBJECTS_05_HOMOGENEOUS.md#g15) 57K35 22E25 · [G19](OBJECTS_05_HOMOGENEOUS.md#g19) 53C17 22E25 | Not assessed |
| O05-016 | geodesics | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G16](OBJECTS_05_HOMOGENEOUS.md#g16) 53C22 58E10 | Not assessed |
| O05-017 | symmetric spaces $G/K$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G17](OBJECTS_05_HOMOGENEOUS.md#g17) 53C35 51M10 | Not assessed |
| O05-018 | homogeneous spaces $G/H$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G18](OBJECTS_05_HOMOGENEOUS.md#g18) 22F30 22E15 · [W06](OBJECTS_11_FLAGS.md#w06) 14M17 14L30 | Not assessed |

Finalized: 0 / 18.

## Probability and information

**O06** · [Measures and paths](OBJECTS_06_MEASURES.md) · [Laws and transport](OBJECTS_06_TRANSPORT.md) · [Information geometry and entropy](OBJECTS_06_INFORMATION.md) · [Quantum and Gibbs states](OBJECTS_06_STATES.md)

All 13 mentions have draft models. O06-012 separates classical Gibbs laws (I12) and quantum equilibrium in a finite matrix algebra (I14). I10 works partitions with variation of information and defines three other uses of the name entropy spaces. I13 treats Shannon entropy as an invariant. The tables of the Gaussian and Wiener reviews use a finite-dimensional centered law and classical real Brownian paths, and I15 defines Gaussian measures on vector spaces of any dimension. I08 defines statistical models and I16 manifolds with a metric, a connection and a cubic form.

**Cross-references.** Q03-012 concerns information dimension under quantization. Q03-015 distinguishes Hilbert dimension from state-space dimension. For X10-034 through X10-036 the reviews of O06 cover ordinary covariance, partition refinements and entropy only. MA19 to MA23 treat partial numerical constructions of the arithmetic Gaussian framework and OS19 the classification of Bost–Connes KMS states (X10-010). X03-005 covers matrix states here.

**Reading paths.** Compare weak convergence (I05) with moment control (I06). On the Bernoulli interval compare Wasserstein and Fisher–Rao distances (I06 and I09). Follow a classical probability law from diagonal observables in I11 to the two equilibrium models in I12 and I14.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O06-001 | Measure spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I01](OBJECTS_06_MEASURES.md#i01) 28A12 60A10 | Not assessed |
| O06-002 | measure algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I02](OBJECTS_06_MEASURES.md#i02) 28A60 06E05 | Not assessed |
| O06-003 | Gaussian spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I03](OBJECTS_06_MEASURES.md#i03) 60G15 60E05 · [I15](OBJECTS_06_MEASURES.md#i15) 28C20 60G15 46G12 · [MA19](OBJECTS_22_GAUSSIAN.md#ma19) 60F05 15A03 14F40 · [MA20](OBJECTS_22_GAUSSIAN.md#ma20) 94A17 60G15 60F05 | Not assessed |
| O06-004 | Wiener spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I04](OBJECTS_06_MEASURES.md#i04) 28C20 60J65 60G15 · [I15](OBJECTS_06_MEASURES.md#i15) 28C20 60G15 46G12 | Not assessed |
| O06-005 | spaces of probability measures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I05](OBJECTS_06_TRANSPORT.md#i05) 60B05 60B10 · [ZD12](CLASSIFIERS_03_GROWTH.md#zd12) 94A17 60B05 | Not assessed |
| O06-006 | Wasserstein spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I06](OBJECTS_06_TRANSPORT.md#i06) 49Q22 60B10 | Not assessed |
| O06-007 | information geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I07](OBJECTS_06_INFORMATION.md#i07) 62B11 62B10 · [I09](OBJECTS_06_INFORMATION.md#i09) 53B12 62B11 · [ZD24](CLASSIFIERS_03_GROWTH.md#zd24) 62B11 62B10 | Not assessed |
| O06-008 | statistical manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I08](OBJECTS_06_INFORMATION.md#i08) 53B12 62B11 · [I16](OBJECTS_06_INFORMATION.md#i16) 53B12 62B11 53A15 · [ZD24](CLASSIFIERS_03_GROWTH.md#zd24) 62B11 62B10 | Not assessed |
| O06-009 | Fisher--Rao geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I09](OBJECTS_06_INFORMATION.md#i09) 53B12 62B11 · [ZD24](CLASSIFIERS_03_GROWTH.md#zd24) 62B11 62B10 | Not assessed |
| O06-010 | entropy spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I10](OBJECTS_06_INFORMATION.md#i10) 94A17 62H30 · [I13](OBJECTS_06_INFORMATION.md#i13) 94A17 62B10 | Not assessed |
| O06-011 | spaces of quantum states | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I11](OBJECTS_06_STATES.md#i11) 81P16 46L30 · [OS01](OBJECTS_20_ALGEBRAS.md#os01) 46L05 46L30 · [PH11](CLASSIFIERS_08_QUANTUM.md#ph11) 81P45 81P47 81P16 18M40 | Not assessed |
| O06-012 | Gibbs states | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I12](OBJECTS_06_STATES.md#i12) 82B05 94A17 · [I14](OBJECTS_06_STATES.md#i14) 82B10 46L55 · [PH05](CLASSIFIERS_08_CLASSICAL.md#ph05) 82B05 62B11 | Not assessed |
| O06-013 | Shannon entropy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I13](OBJECTS_06_INFORMATION.md#i13) 94A17 62B10 · [MA20](OBJECTS_22_GAUSSIAN.md#ma20) 94A17 60G15 60F05 · [ZD12](CLASSIFIERS_03_GROWTH.md#zd12) 94A17 60B05 | Not assessed |

Finalized: 0 / 13.

## Affine, projective and conformal

**O07** · [Spaces and atlases](OBJECTS_07_AFFINE.md) · [Cartan and Weyl geometry](OBJECTS_07_CONFORMAL.md) · [CR, twistors and boundaries](OBJECTS_07_BOUNDARIES.md) · [Convexity and integral geometry](OBJECTS_07_CONVEX.md)

All 11 mentions have draft coverage. On O07-001 the tables of J01 and J12 take real affine and projective spaces, and their Range lines every field or skew field. O07-002 separates the corresponding flat manifold structures. The Range line of J13 defines the curved projective classes. J14 gives projective and affine geometries by incidence axioms, J15 treats invariant measures, kinematic formulas and Radon transforms, and J16 convex spaces with an abstract operation of mixing. The table of J05 uses the conformal connection convention for Weyl structures, and its Range line adds the wider use of Čap and Slovák. J10 covers valuations on convex sets.

**Reading paths.** Compare J01 → J12 with J02 → J13 to test whether a hyperplane at infinity can be chosen globally. J07 covers the twistor example on the six-dimensional floor Q04-008. J08 links hyperbolic conformal infinity and the boundary of global AdS₅. PH33 reviews the field theory and duality side of Q08-033 and keeps the duality a conjecture. Compare J09 through J11 to see how integrating directional widths gives perimeter while discarding the direction profile.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O07-001 | Affine and projective spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J01](OBJECTS_07_AFFINE.md#j01) 51N10 51A15 · [J12](OBJECTS_07_AFFINE.md#j12) 51A05 51N15 · [J14](OBJECTS_07_AFFINE.md#j14) 51A05 51A30 51A35 51A15 | Not assessed |
| O07-002 | affine and projective manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J02](OBJECTS_07_AFFINE.md#j02) 53B05 53A15 · [J13](OBJECTS_07_AFFINE.md#j13) 53A20 53B10 | Not assessed |
| O07-003 | Cartan geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J03](OBJECTS_07_CONFORMAL.md#j03) 53C05 53C10 | Not assessed |
| O07-004 | conformal manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J04](OBJECTS_07_CONFORMAL.md#j04) 53C18 · [SG03](CLASSIFIERS_02_FRAMES.md#sg03) 53B30 53C50 53C10 | Not assessed |
| O07-005 | Weyl structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J05](OBJECTS_07_CONFORMAL.md#j05) 53C18 53B05 | Not assessed |
| O07-006 | CR manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J06](OBJECTS_07_BOUNDARIES.md#j06) 32V05 32V15 | Not assessed |
| O07-007 | twistor spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J07](OBJECTS_07_BOUNDARIES.md#j07) 53C28 32L25 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 53C28 | Not assessed |
| O07-008 | conformal boundaries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 | Not assessed |
| O07-009 | convex sets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J09](OBJECTS_07_CONVEX.md#j09) 52A20 · [J16](OBJECTS_07_CONVEX.md#j16) 52A01 08C15 18C15 | Not assessed |
| O07-010 | valuations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J10](OBJECTS_07_CONVEX.md#j10) 52B45 53C65 | Not assessed |
| O07-011 | integral geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J11](OBJECTS_07_CONVEX.md#j11) 53C65 52A22 · [J15](OBJECTS_07_CONVEX.md#j15) 53C65 52A22 44A12 | Not assessed |

Finalized: 0 / 11.

## Differential structures

**O08** · [Complex charts and forms](OBJECTS_08_INTEGRABILITY.md) · [Hermitian structures](OBJECTS_08_HERMITIAN.md) · [Cones and holonomy](OBJECTS_08_HOLONOMY.md) · [Poisson geometry](OBJECTS_08_POISSON.md) · [Generalized geometry](OBJECTS_08_GENERALIZED.md)

All 25 mentions have draft coverage. O08-002 separates complex and real analytic charts. O08-016 retains H02 and H04 alongside the form tests N16 and N27. O08-024 separates generalized complex and generalized Kähler data. N11 permits proper holonomy containment. N13 uses real dimension at least eight. The table of N23 takes the untwisted exact model, and its Range line defines Courant algebroids in general. N25 takes internal dimension seven with one global splitting, and N30 covers the internal dimensions three to seven.

**Reading paths.** Follow N01 → N02 and N04 → N05 to test integrability and closure. N07 → N08 requires both. Compare N09 → N10 with N13 to distinguish a parallel triple from a parallel span. Compare N17 → N18 → N23 for the graph of a Poisson bivector. The Q04 and Q08 links cover individual geometric aspects only. N30 contains the gluing of exceptional tangent bundles by closed forms. Quantization and field theories remain separate tasks.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O08-001 | Almost complex | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N01](OBJECTS_08_INTEGRABILITY.md#n01) 32Q60 53C10 · [SG04](CLASSIFIERS_02_COMPATIBILITY.md#sg04) 32Q60 53C10 | Not assessed |
| O08-002 | complex and real analytic manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N02](OBJECTS_08_INTEGRABILITY.md#n02) 32Q57 32C15 · [N26](OBJECTS_08_INTEGRABILITY.md#n26) 58A07 32C05 · [Z01](OBJECTS_13_CLASSICAL.md#z01) 32C05 32C07 · [Z13](OBJECTS_13_CLASSICAL.md#z13) 32C15 32B05 · [SG04](CLASSIFIERS_02_COMPATIBILITY.md#sg04) 32Q60 53C10 | Not assessed |
| O08-003 | Riemann surfaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N03](OBJECTS_08_INTEGRABILITY.md#n03) 30F10 53C18 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 57K20 | Not assessed |
| O08-004 | almost symplectic | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N04](OBJECTS_08_INTEGRABILITY.md#n04) 53D15 53C10 · [SG05](CLASSIFIERS_02_COMPATIBILITY.md#sg05) 53D15 53D05 53C10 | Not assessed |
| O08-005 | symplectic | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N05](OBJECTS_08_INTEGRABILITY.md#n05) 53D05 53D17 · [DC05](OBJECTS_16_DERIVED.md#dc05) 14A30 53D05 · [SG05](CLASSIFIERS_02_COMPATIBILITY.md#sg05) 53D15 53D05 53C10 · [PH02](CLASSIFIERS_08_CLASSICAL.md#ph02) 70H05 53D05 | Not assessed |
| O08-006 | contact | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N06](OBJECTS_08_INTEGRABILITY.md#n06) 53D10 53D05 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 53D10 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 53D10 · [FL11](CLASSIFIERS_04_PHYSICS.md#fl11) 53D10 · [PH04](CLASSIFIERS_08_CLASSICAL.md#ph04) 80A10 53D10 | Not assessed |
| O08-007 | almost Hermitian | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N07](OBJECTS_08_HERMITIAN.md#n07) 53B35 32Q60 · [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) 53B35 32Q15 53C55 | Not assessed |
| O08-008 | Kähler | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N08](OBJECTS_08_HERMITIAN.md#n08) 32Q15 53C55 · [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) 53B35 32Q15 53C55 | Not assessed |
| O08-009 | almost hyper-Hermitian | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N09](OBJECTS_08_HERMITIAN.md#n09) 53C26 53C10 · [SG08](CLASSIFIERS_02_HOLONOMY.md#sg08) 53C26 53C10 53C29 | Not assessed |
| O08-010 | hyperkähler | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N10](OBJECTS_08_HERMITIAN.md#n10) 53C26 53C29 · [SG08](CLASSIFIERS_02_HOLONOMY.md#sg08) 53C26 53C10 53C29 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 | Not assessed |
| O08-011 | Calabi--Yau | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N11](OBJECTS_08_HERMITIAN.md#n11) 32Q25 53C29 · [N29](OBJECTS_08_HERMITIAN.md#n29) 32Q25 14J32 53C29 · [SG07](CLASSIFIERS_02_COMPATIBILITY.md#sg07) 53C10 53C29 32Q25 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 | Not assessed |
| O08-012 | nearly Kähler | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N12](OBJECTS_08_HERMITIAN.md#n12) 53C15 53C55 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 53C15 | Not assessed |
| O08-013 | quaternionic-Kähler | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N13](OBJECTS_08_HOLONOMY.md#n13) 53C26 53C29 · [SG11](CLASSIFIERS_02_HOLONOMY.md#sg11) 53C26 53C29 | Not assessed |
| O08-014 | Sasakian | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N14](OBJECTS_08_HOLONOMY.md#n14) 53C25 53D10 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 53C25 | Not assessed |
| O08-015 | 3-Sasakian | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N15](OBJECTS_08_HOLONOMY.md#n15) 53C25 53C26 | Not assessed |
| O08-016 | $G_2$ and $\operatorname{Spin}(7)$ manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [H02](DIMENSIONS.md) 53C29 · [H04](DIMENSIONS.md) 53C29 · [N16](OBJECTS_08_HOLONOMY.md#n16) 53C29 53C10 · [N27](OBJECTS_08_HOLONOMY.md#n27) 53C29 53C10 · [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16) 58B34 46L87 · [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09) 53C10 53C29 · [SG10](CLASSIFIERS_02_HOLONOMY.md#sg10) 53C10 53C29 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 · [FL09](CLASSIFIERS_04_MIDDLE.md#fl09) 53C29 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 53C29 | Not assessed |
| O08-017 | Poisson | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N17](OBJECTS_08_POISSON.md#n17) 53D17 17B63 · [SG05](CLASSIFIERS_02_COMPATIBILITY.md#sg05) 53D15 53D05 53C10 · [PH35](CLASSIFIERS_08_CLASSICAL.md#ph35) 53D17 70H05 | Not assessed |
| O08-018 | Dirac | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N18](OBJECTS_08_POISSON.md#n18) 53D17 53D18 | Not assessed |
| O08-019 | Jacobi manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N19](OBJECTS_08_POISSON.md#n19) 53D17 53D10 | Not assessed |
| O08-020 | symplectic groupoids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N20](OBJECTS_08_POISSON.md#n20) 53D17 58H05 | Not assessed |
| O08-021 | coadjoint orbits | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N21](OBJECTS_08_POISSON.md#n21) 17B08 53D20 53D05 | Not assessed |
| O08-022 | Lie algebroids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N22](OBJECTS_08_POISSON.md#n22) 53D17 58H05 | Not assessed |
| O08-023 | Courant algebroids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N23](OBJECTS_08_GENERALIZED.md#n23) 53D18 53D17 | Not assessed |
| O08-024 | generalized complex and generalized Kähler manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N24](OBJECTS_08_GENERALIZED.md#n24) 53D18 32Q60 · [N28](OBJECTS_08_GENERALIZED.md#n28) 53D18 32Q15 | Not assessed |
| O08-025 | exceptional generalized geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N25](OBJECTS_08_GENERALIZED.md#n25) 53D18 83E50 · [N30](OBJECTS_08_GENERALIZED.md#n30) 53D18 83E50 53C10 | Not assessed |

Finalized: 0 / 25.

## Singular and stratified

**O09** · [Strata and links](OBJECTS_09_STRATA.md) · [Algebraic and differentiable singularities](OBJECTS_09_SINGULARITIES.md) · [Cone points and quotients](OBJECTS_09_QUOTIENTS.md)

All six mentions have draft models. V02 excludes codimension-one strata. The table of V04 takes complex algebraic varieties, that of V05 reduced smooth functions on locally embedded spaces and that of V06 an effective finite cyclic rotation action. Their Range lines treat other fields, functions with nilpotents and quotients by discrete groups of isometries. V07 defines metric cones and Riemannian spaces with conical points. The O10-002 and O15-007 links cover one curve and one quotient respectively. Q05-006 records test objects in the quotient example.

**Reading paths.** Test V01–V03 on the tripod and compare it with the suspension of a torus. Compare the same cusp parametrization in V04 and V05 using local rings and smooth germs. V06 shows how an orbifold stabilizer and a metric cone angle can survive when the coarse algebraic curve is regular.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O09-001 | Whitney stratified spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V01](OBJECTS_09_STRATA.md#v01) 58A35 57N80 | Not assessed |
| O09-002 | pseudomanifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V02](OBJECTS_09_STRATA.md#v02) 55N33 57N80 | Not assessed |
| O09-003 | conical spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V03](OBJECTS_09_STRATA.md#v03) 57N80 58A35 · [V07](OBJECTS_09_STRATA.md#v07) 53C23 58A35 | Not assessed |
| O09-004 | singular varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V04](OBJECTS_09_SINGULARITIES.md#v04) 14B05 14H20 · [DG14](OBJECTS_14_LOG.md#dg14) 14D06 14A21 14B05 | Not assessed |
| O09-005 | differentiable stratified spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V05](OBJECTS_09_SINGULARITIES.md#v05) 58A35 58A40 | Not assessed |
| O09-006 | cone-point quotients | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V06](OBJECTS_09_QUOTIENTS.md#v06) 57R18 54B15 | Not assessed |

Finalized: 0 / 6.

## Algebraic geometry

O10 covers [schemes](OBJECTS_10_SCHEMES.md), [varieties and curves](OBJECTS_10_VARIETIES.md), [surfaces](OBJECTS_10_SURFACES.md), [groups and toric varieties](OBJECTS_10_GROUPS.md), [descent and limits](OBJECTS_10_LIMITS.md), [incidence loci](OBJECTS_10_INCIDENCE.md). The seven surface models overlap. Their tables use smooth complex projective examples, and Y29 defines surfaces over every field. Y28 links to X08-040 only to compare the quintic threefold with a quintic surface. Y17 covers the finite flag example in Q04-008. Y14 and Y15 distinguish a filtered union from a cofiltered diagram.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O10-001 | Affine and projective varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y01](OBJECTS_10_VARIETIES.md#y01) 14A10 14R05 · [Y21](OBJECTS_10_VARIETIES.md#y21) 14A10 14N05 | Not assessed |
| O10-002 | algebraic curves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V04](OBJECTS_09_SINGULARITIES.md#v04) 14B05 14H20 · [Y02](OBJECTS_10_VARIETIES.md#y02) 14H05 14H10 · [CL08](CLASSIFIERS_01_MODULI.md#cl08) 14H10 14D23 | Not assessed |
| O10-003 | algebraic surfaces (rational, ruled, K3, Enriques, abelian, elliptic, general type) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y04](OBJECTS_10_GROUPS.md#y04) 14K05 14K10 · [Y03](OBJECTS_10_SURFACES.md#y03) 14J26 14E08 · [Y23](OBJECTS_10_SURFACES.md#y23) 14J26 14H60 · [Y24](OBJECTS_10_SURFACES.md#y24) 14J28 14J42 · [Y25](OBJECTS_10_SURFACES.md#y25) 14J28 · [Y26](OBJECTS_10_SURFACES.md#y26) 14K05 14K10 · [Y27](OBJECTS_10_SURFACES.md#y27) 14J27 14H52 · [Y28](OBJECTS_10_SURFACES.md#y28) 14J29 14J70 · [Y29](OBJECTS_10_SURFACES.md#y29) 14J10 14E30 14J25 14G17 · [MD10](OBJECTS_17_POLARIZED.md#md10) 14J28 14J10 · [ZD02](CLASSIFIERS_03_SPACES.md#zd02) 58A05 32Q55 14J28 | Not assessed |
| O10-004 | abelian varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y04](OBJECTS_10_GROUPS.md#y04) 14K05 14K10 · [MD09](OBJECTS_17_CURVES.md#md09) 14K10 14G35 · [CL10](CLASSIFIERS_01_MODULI.md#cl10) 14K10 14D23 | Not assessed |
| O10-005 | elliptic curves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E01](DIMENSIONS.md) 11G05 14H52 · [Y05](OBJECTS_10_GROUPS.md#y05) 14H52 14H10 · [MD08](OBJECTS_17_CURVES.md#md08) 14H52 14H10 14D23 · [AM02](OBJECTS_18_MODULAR.md#am02) 14G35 11F06 11G18 · [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [CL09](CLASSIFIERS_01_MODULI.md#cl09) 14H52 14H10 14D23 · [ZD17](CLASSIFIERS_03_MODULI.md#zd17) 14A15 14H52 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 14H52 | Not assessed |
| O10-006 | algebraic groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y06](OBJECTS_10_GROUPS.md#y06) 14L15 14L10 | Not assessed |
| O10-007 | linear algebraic groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y07](OBJECTS_10_GROUPS.md#y07) 14L17 20G05 | Not assessed |
| O10-008 | toric varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y08](OBJECTS_10_GROUPS.md#y08) 14M25 14L30 · [DG11](OBJECTS_14_ABSOLUTE.md#dg11) 14A23 14M25 | Not assessed |
| O10-009 | schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y09](OBJECTS_10_SCHEMES.md#y09) 14A15 · [Y31](OBJECTS_10_SCHEMES.md#y31) 13E10 14A15 14B10 · [ZD03](CLASSIFIERS_03_MODULI.md#zd03) 13C15 14A15 · [PR03](CLASSIFIERS_05_TESTS.md#pr03) 14A15 | Not assessed |
| O10-010 | affine and projective schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y10](OBJECTS_10_SCHEMES.md#y10) 14A15 14A05 · [Y22](OBJECTS_10_SCHEMES.md#y22) 14A15 14N05 · [FL21](CLASSIFIERS_04_GENERAL.md#fl21) 14A15 | Not assessed |
| O10-011 | Dedekind schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y11](OBJECTS_10_LIMITS.md#y11) 13F05 14G40 | Not assessed |
| O10-012 | algebraic spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y12](OBJECTS_10_LIMITS.md#y12) 14A20 18F20 | Not assessed |
| O10-013 | formal schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y13](OBJECTS_10_LIMITS.md#y13) 14D15 13J10 | Not assessed |
| O10-014 | ind-schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y14](OBJECTS_10_LIMITS.md#y14) 14A20 18A30 · [DY15](OBJECTS_21_LIMITS.md#dy15) 18A30 18C35 | Not assessed |
| O10-015 | pro-schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y15](OBJECTS_10_LIMITS.md#y15) 18A30 14A15 · [DY21](OBJECTS_21_LIMITS.md#dy21) 18A30 18A35 | Not assessed |
| O10-016 | determinantal varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y16](OBJECTS_10_INCIDENCE.md#y16) 14M12 13C40 | Not assessed |
| O10-017 | Schubert varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y17](OBJECTS_10_INCIDENCE.md#y17) 14M15 14M12 · [Y30](OBJECTS_10_INCIDENCE.md#y30) 14M15 20G05 14L30 | Not assessed |
| O10-018 | $\operatorname{Spec}R$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y18](OBJECTS_10_SCHEMES.md#y18) 14A15 13B30 | Not assessed |
| O10-019 | $\mathbb A^n$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y19](OBJECTS_10_SCHEMES.md#y19) 14A15 14R10 | Not assessed |
| O10-020 | $\mathbb P^n$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y20](OBJECTS_10_SCHEMES.md#y20) 14N05 14A15 | Not assessed |

Finalized: 0 / 20.

## Symmetry and quotients

O11 covers [groups and real forms](OBJECTS_11_GROUPS.md), [flags and quotients](OBJECTS_11_FLAGS.md), [roots and diagrams](OBJECTS_11_ROOTS.md), [buildings and trees](OBJECTS_11_BUILDINGS.md) and [reconstruction and duality](OBJECTS_11_DUALITY.md). Cross-links on compound rows cover the named examples only. W18 uses compact forms. The tables of W07 and W14 use reduced buildings of split projective linear groups, and W20 defines the buildings of all connected reductive groups. W19 treats affine Weyl groups and affine root systems, and W21 relative roots and groups that are not split. W17 treats the classical complex affine Grassmannian.

**Follow one example across dimensions.** [W06](OBJECTS_11_FLAGS.md#w06) realizes the projective line as a homogeneous space. [W14](OBJECTS_11_BUILDINGS.md#w14) uses its residue-field points to label neighbors in a tree. [W17](OBJECTS_11_DUALITY.md#w17) realizes a complex projective line as a minuscule orbit whose cohomology gives a two-dimensional representation. Keep base field, dimension convention and comparison map visible in each case.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O11-001 | Lie groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [H03](DIMENSIONS.md) 22E15 22C05 · [W01](OBJECTS_11_GROUPS.md#w01) 22E15 22E60 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 | Not assessed |
| O11-002 | algebraic groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y06](OBJECTS_10_GROUPS.md#y06) 14L15 14L10 · [W02](OBJECTS_11_GROUPS.md#w02) 20G07 14L17 | Not assessed |
| O11-003 | flag manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y17](OBJECTS_10_INCIDENCE.md#y17) 14M15 14M12 · [W03](OBJECTS_11_FLAGS.md#w03) 14M15 14M17 · [W06](OBJECTS_11_FLAGS.md#w06) 14M17 14L30 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14M15 | Not assessed |
| O11-004 | Grassmannians | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y17](OBJECTS_10_INCIDENCE.md#y17) 14M15 14M12 · [W04](OBJECTS_11_FLAGS.md#w04) 14M15 14M17 · [MD03](OBJECTS_17_FUNCTORS.md#md03) 14D20 14C05 · [AM08](OBJECTS_18_HECKE.md#am08) 14M15 14D24 | Not assessed |
| O11-005 | parabolic subgroups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W05](OBJECTS_11_FLAGS.md#w05) 20G07 14M17 | Not assessed |
| O11-006 | $G/P$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W06](OBJECTS_11_FLAGS.md#w06) 14M17 14L30 | Not assessed |
| O11-007 | Bruhat--Tits buildings and trees | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W07](OBJECTS_11_BUILDINGS.md#w07) 51E24 20G25 · [W14](OBJECTS_11_BUILDINGS.md#w14) 51E24 22E50 · [W20](OBJECTS_11_BUILDINGS.md#w20) 20G25 51E24 20E42 · [AM14](OBJECTS_18_HECKE.md#am14) 11F32 14K02 · [FL03](CLASSIFIERS_04_LOW.md#fl03) 20E42 | Not assessed |
| O11-008 | Coxeter and Dynkin diagrams | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W08](OBJECTS_11_ROOTS.md#w08) 20F55 51E24 · [W15](OBJECTS_11_ROOTS.md#w15) 17B22 20F55 · [W21](OBJECTS_11_ROOTS.md#w21) 20G15 17B22 20G20 | Not assessed |
| O11-009 | root systems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W09](OBJECTS_11_ROOTS.md#w09) 17B22 17B05 · [W16](OBJECTS_11_ROOTS.md#w16) 20G07 17B22 · [W19](OBJECTS_11_ROOTS.md#w19) 20F55 17B22 51F15 17B67 · [W21](OBJECTS_11_ROOTS.md#w21) 20G15 17B22 20G20 | Not assessed |
| O11-010 | Weyl groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W10](OBJECTS_11_ROOTS.md#w10) 20F55 17B22 · [W19](OBJECTS_11_ROOTS.md#w19) 20F55 17B22 51F15 17B67 · [W21](OBJECTS_11_ROOTS.md#w21) 20G15 17B22 20G20 | Not assessed |
| O11-011 | representation categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W11](OBJECTS_11_DUALITY.md#w11) 18M25 20G05 | Not assessed |
| O11-012 | Langlands dual groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W12](OBJECTS_11_DUALITY.md#w12) 20G07 11F70 · [W17](OBJECTS_11_DUALITY.md#w17) 14D24 20G05 32S60 · [LC07](CLASSIFIERS_06_GEOMETRY.md#lc07) 14D24 20G05 32S60 · [PH34](CLASSIFIERS_08_CORRESPONDENCES.md#ph34) 20G07 17B22 14D24 | Not assessed |
| O11-013 | compact/noncompact real forms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W13](OBJECTS_11_GROUPS.md#w13) 22E15 20G20 | Not assessed |

Finalized: 0 / 13.

## Arithmetic

O12 covers [integral models and Arakelov data](OBJECTS_12_MODELS.md), [points and specialization](OBJECTS_12_POINTS.md), [fields and completions](OBJECTS_12_FIELDS.md), [Galois covers](OBJECTS_12_COVERS.md) and [quotients and sites](OBJECTS_12_QUOTIENTS.md). Links to broader rows cover only the indicated examples, including the underlying cover for the Artin motive and the base fields for the Langlands settings.

**Follow the prime 3.** In [U08](OBJECTS_12_POINTS.md#u08) the closed point (3) has residue field 𝔽₃. In [U13](OBJECTS_12_FIELDS.md#u13) completing ℚ at 3 gives ℚ₃. In [U19](OBJECTS_12_QUOTIENTS.md#u19) the prime orbit has period log 3 after dividing by finite units. In [U20](OBJECTS_12_COVERS.md#u20) the quadratic cover supplies a separate sign action of Frobenius. The proposed absolute shtuka in [A12](ARITHMETIC.md) remains open.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O12-001 | Arithmetic curves and surfaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U01](OBJECTS_12_MODELS.md#u01) 14G40 11R04 · [U17](OBJECTS_12_MODELS.md#u17) 14G40 11G30 | Not assessed |
| O12-002 | arithmetic threefolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U02](OBJECTS_12_MODELS.md#u02) 14G40 14J20 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 14G40 | Not assessed |
| O12-003 | arithmetic schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U03](OBJECTS_12_MODELS.md#u03) 14G40 14A15 | Not assessed |
| O12-004 | integral models | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U04](OBJECTS_12_MODELS.md#u04) 14G40 14D06 · [U22](OBJECTS_12_MODELS.md#u22) 14G40 14H25 11G07 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 | Not assessed |
| O12-005 | Arakelov varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U05](OBJECTS_12_MODELS.md#u05) 14G40 11G50 · [U23](OBJECTS_12_MODELS.md#u23) 14G40 11G50 11H06 | Not assessed |
| O12-006 | arithmetic quotients | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U06](OBJECTS_12_QUOTIENTS.md#u06) 11F06 14G35 · [U21](OBJECTS_12_QUOTIENTS.md#u21) 22E55 11R56 · [U24](OBJECTS_12_QUOTIENTS.md#u24) 22E55 22A22 57R18 · [AM01](OBJECTS_18_MODULAR.md#am01) 53C35 22E40 | Not assessed |
| O12-007 | arithmetic sites | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [MA08](OBJECTS_22_SITES.md#ma08) 14A23 18B25 12K10 · [MA14](OBJECTS_22_SITES.md#ma14) 14A23 18F10 15A80 | Not assessed |
| O12-008 | $\operatorname{Spec}\mathbb Z$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y11](OBJECTS_10_LIMITS.md#y11) 13F05 14G40 · [U08](OBJECTS_12_POINTS.md#u08) 14G40 13F05 · [DG11](OBJECTS_14_ABSOLUTE.md#dg11) 14A23 14M25 · [DG17](OBJECTS_14_ABSOLUTE.md#dg17) 14A23 13F35 · [DC03](OBJECTS_16_SPECTRAL.md#dc03) 14A30 55P43 · [ZD03](CLASSIFIERS_03_MODULI.md#zd03) 13C15 14A15 | Not assessed |
| O12-009 | $\operatorname{Spec}\mathbb Z[x]$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y19](OBJECTS_10_SCHEMES.md#y19) 14A15 14R10 · [U09](OBJECTS_12_POINTS.md#u09) 14A15 13C15 · [DG09](OBJECTS_14_ABSOLUTE.md#dg09) 14A23 20M14 · [DG17](OBJECTS_14_ABSOLUTE.md#dg17) 14A23 13F35 · [ZD03](CLASSIFIERS_03_MODULI.md#zd03) 13C15 14A15 | Not assessed |
| O12-010 | $\operatorname{Spec}k$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U10](OBJECTS_12_POINTS.md#u10) 14A15 14F20 · [ZD19](CLASSIFIERS_03_DEGREES.md#zd19) 12G10 20E18 | Not assessed |
| O12-011 | $\mathbb F_p$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U11](OBJECTS_12_FIELDS.md#u11) 12E20 14G15 · [MD20](OBJECTS_17_SYSTEMS.md#md20) 14F20 14F35 · [ZD19](CLASSIFIERS_03_DEGREES.md#zd19) 12G10 20E18 | Not assessed |
| O12-012 | $\mathbb Q$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U12](OBJECTS_12_FIELDS.md#u12) 14G25 11R56 | Not assessed |
| O12-013 | $\mathbb Q_p$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U13](OBJECTS_12_FIELDS.md#u13) 12J25 14G20 · [ZD04](CLASSIFIERS_03_SPACES.md#zd04) 54F45 54D20 | Not assessed |
| O12-014 | residue fields | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U14](OBJECTS_12_POINTS.md#u14) 14A15 13B30 | Not assessed |
| O12-015 | generic and closed points | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U15](OBJECTS_12_POINTS.md#u15) 14A15 13C15 · [U18](OBJECTS_12_POINTS.md#u18) 14G15 14A15 | Not assessed |
| O12-016 | Galois coverings | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U16](OBJECTS_12_COVERS.md#u16) 14F35 14F20 · [U20](OBJECTS_12_COVERS.md#u20) 11R32 11S15 | Not assessed |

Finalized: 0 / 16.

## Analytic

O13 covers [classical analytic spaces](OBJECTS_13_CLASSICAL.md), [affinoid comparisons](OBJECTS_13_AFFINOIDS.md), [perfectoid spaces](OBJECTS_13_PERFECTOID.md), [diamonds and v-descent](OBJECTS_13_DESCENT.md), [period domains](OBJECTS_13_PERIODS.md) and [Fargues–Fontaine curves](OBJECTS_13_CURVES.md). Cross-links cover only the indicated models, including level one for modular curves, the local bundle stack for Q06-009, the de Rham affine Grassmannian for O18-008 and the geometric one-leg case for shtukas.

**Follow a marked untilt.** [Z15](OBJECTS_13_PERFECTOID.md#z15) records the tilt identification. [Z07](OBJECTS_13_DESCENT.md#z07) uses it in a diamond test. [Z17](OBJECTS_13_CURVES.md#z17) passes from a chosen lift to its Frobenius orbit. [Z18](OBJECTS_13_CURVES.md#z18) changes a lattice at the resulting curve point. [Z20](OBJECTS_13_CURVES.md#z20) uses a marked divisor before quotienting and compares a bundle with its Frobenius pullback. This is a local example. [A12](ARITHMETIC.md) remains open.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O13-001 | Real and complex analytic spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z01](OBJECTS_13_CLASSICAL.md#z01) 32C05 32C07 · [Z13](OBJECTS_13_CLASSICAL.md#z13) 32C15 32B05 | Not assessed |
| O13-002 | Stein spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z02](OBJECTS_13_CLASSICAL.md#z02) 32E10 32C35 | Not assessed |
| O13-003 | Berkovich spaces and spectra | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z14](OBJECTS_13_AFFINOIDS.md#z14) 14G22 46S10 · [Z03](OBJECTS_13_AFFINOIDS.md#z03) 14G22 12J25 · [Z21](OBJECTS_13_AFFINOIDS.md#z21) 14G22 46J05 13A18 · [DG12](OBJECTS_14_TROPICAL.md#dg12) 14T20 14G22 · [PR05](CLASSIFIERS_05_TESTS.md#pr05) 14G22 12J25 | Not assessed |
| O13-004 | rigid analytic spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z04](OBJECTS_13_AFFINOIDS.md#z04) 14G22 14G20 | Not assessed |
| O13-005 | adic spaces (Huber) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z05](OBJECTS_13_AFFINOIDS.md#z05) 14G22 12J25 · [PR06](CLASSIFIERS_05_TESTS.md#pr06) 14G22 12J25 | Not assessed |
| O13-006 | perfectoid spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z06](OBJECTS_13_PERFECTOID.md#z06) 14G45 14G22 · [Z15](OBJECTS_13_PERFECTOID.md#z15) 14G45 14F20 · [AM17](OBJECTS_18_SHIMURA.md#am17) 14G45 14G35 | Not assessed |
| O13-007 | diamonds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z07](OBJECTS_13_DESCENT.md#z07) 14G45 18F20 | Not assessed |
| O13-008 | v-sheaves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z08](OBJECTS_13_DESCENT.md#z08) 18F20 14G45 | Not assessed |
| O13-009 | v-stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z09](OBJECTS_13_DESCENT.md#z09) 14D23 18F20 | Not assessed |
| O13-010 | Artin v-stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z10](OBJECTS_13_DESCENT.md#z10) 14G45 14D23 · [Z19](OBJECTS_13_DESCENT.md#z19) 14D20 14G45 14D23 | Not assessed |
| O13-011 | period domains | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z11](OBJECTS_13_PERIODS.md#z11) 32G20 14D07 · [Z16](OBJECTS_13_PERIODS.md#z16) 14F30 14G22 14M15 · [Z22](OBJECTS_13_PERIODS.md#z22) 32G20 14D07 32M10 · [Z23](OBJECTS_13_PERIODS.md#z23) 14G22 14F30 14M15 | Not assessed |
| O13-012 | Fargues--Fontaine curves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z12](OBJECTS_13_CURVES.md#z12) 14G45 14H60 · [Z17](OBJECTS_13_CURVES.md#z17) 14G45 14G22 · [Z18](OBJECTS_13_CURVES.md#z18) 14H60 14G45 14D20 · [Z20](OBJECTS_13_CURVES.md#z20) 14G45 14F30 · [AM13](OBJECTS_18_HECKE.md#am13) 14G45 14D20 · [LC05](CLASSIFIERS_06_ARITHMETIC.md#lc05) 14G45 14H60 | Not assessed |

Finalized: 0 / 12.

## Degeneration

O14 covers [tropical geometry and semirings](OBJECTS_14_TROPICAL.md), [log spaces and degeneration](OBJECTS_14_LOG.md), [fans and cones](OBJECTS_14_CONES.md), and [monoids, blueprints and 𝔽₁](OBJECTS_14_ABSOLUTE.md). DG11 and DG17 give two different interpretations of the link to X10-015, and DG19 states six definitions of schemes over 𝔽₁ side by side. None settles the proposed absolute self-product. Cross-links on compound rows cover only the specified examples.

**Follow the family xy = t.** [DG14](OBJECTS_14_LOG.md#dg14) gives the flat family and the monoid chart 1 ↦ (1,1). [DG07](OBJECTS_14_CONES.md#dg07) sends orders (a,b) to a+b. Fixing a positive base order gives a closed segment whose interior corresponds to the node. [DG16](OBJECTS_14_LOG.md#dg16) sends phases (u,v) to uv over the complex origin. Fixing a base phase gives a circle. [DG15](OBJECTS_14_CONES.md#dg15) retains the stabilizer at the origin in the toric quotient stack.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O14-001 | Tropical varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG01](OBJECTS_14_TROPICAL.md#dg01) 14T20 14T15 · [DG12](OBJECTS_14_TROPICAL.md#dg12) 14T20 14G22 · [DG18](OBJECTS_14_TROPICAL.md#dg18) 14T15 14T10 14T20 | Not assessed |
| O14-002 | polyhedral complexes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG02](OBJECTS_14_TROPICAL.md#dg02) 52B05 14T15 | Not assessed |
| O14-003 | idempotent semirings | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG03](OBJECTS_14_TROPICAL.md#dg03) 16Y60 14T10 · [DG13](OBJECTS_14_TROPICAL.md#dg13) 12K10 15A80 · [MA08](OBJECTS_22_SITES.md#ma08) 14A23 18B25 12K10 | Not assessed |
| O14-004 | log schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG04](OBJECTS_14_LOG.md#dg04) 14A21 14D06 · [DG14](OBJECTS_14_LOG.md#dg14) 14D06 14A21 14B05 | Not assessed |
| O14-005 | log stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG15](OBJECTS_14_CONES.md#dg15) 14A21 14D23 14M25 · [DG05](OBJECTS_14_LOG.md#dg05) 14A21 14D23 | Not assessed |
| O14-006 | Kato fans | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG06](OBJECTS_14_CONES.md#dg06) 14A21 14M25 | Not assessed |
| O14-007 | cone complexes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG07](OBJECTS_14_CONES.md#dg07) 14T15 14A21 | Not assessed |
| O14-008 | logarithmic analytic spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG08](OBJECTS_14_LOG.md#dg08) 14A21 32C15 · [DG16](OBJECTS_14_LOG.md#dg16) 14A21 14F25 | Not assessed |
| O14-009 | monoid schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG09](OBJECTS_14_ABSOLUTE.md#dg09) 14A23 20M14 | Not assessed |
| O14-010 | blue schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG10](OBJECTS_14_ABSOLUTE.md#dg10) 14A23 16Y60 | Not assessed |
| O14-011 | $\mathbb F_1$-schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG11](OBJECTS_14_ABSOLUTE.md#dg11) 14A23 14M25 · [DG17](OBJECTS_14_ABSOLUTE.md#dg17) 14A23 13F35 · [DG19](OBJECTS_14_ABSOLUTE.md#dg19) 14A23 18C15 14M25 | Not assessed |

Finalized: 0 / 11.

## Stacks and topoi

O15 covers [groupoids and smooth stacks](OBJECTS_15_GROUPOIDS.md), [algebraic stacks and bundle moduli](OBJECTS_15_ALGEBRAIC.md), [orbifolds and stacky curves](OBJECTS_15_ORBIFOLDS.md), [higher classifiers and gerbes](OBJECTS_15_GERBES.md) and [sheaves and topoi](OBJECTS_15_TOPOI.md). Cross-links describe the examples reviewed. In particular, ST22 covers GL_n on a smooth projective curve, and ST16 covers the underlying topos of the arithmetic site. The table of ST14 fixes an abelian band without connection, its Range line treats other bands, and ST26 defines connections. ST24 defines stacky curves with any points and orders, and ST25 Seifert fibrations over every orbifold of dimension two.

**Follow a line bundle.** [ST21](OBJECTS_15_ALGEBRAIC.md#st21) classifies lines using BGL₁. [ST23](OBJECTS_15_TOPOI.md#st23) compares local frames and global descent. [ST14](OBJECTS_15_GERBES.md#st14) tests the obstruction to taking a square root of 𝒪(1) on ℙ¹. [ST19](OBJECTS_15_ORBIFOLDS.md#st19) adds a marked section, restricting nontrivial inertia to its zero divisor. [ST13](OBJECTS_15_GERBES.md#st13) explains the degree-two classifier for the banded gerbe.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O15-001 | Groupoids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST01](OBJECTS_15_GROUPOIDS.md#st01) 18B40 55U10 · [PR09](CLASSIFIERS_05_DESCENT.md#pr09) 18B40 | Not assessed |
| O15-002 | Lie groupoids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST02](OBJECTS_15_GROUPOIDS.md#st02) 58H05 22A22 | Not assessed |
| O15-003 | action groupoids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [S02](FOUNDATIONS.md) 22A22 · [R02](FOUNDATIONS.md) 22A22 37B05 · [ST03](OBJECTS_15_GROUPOIDS.md#st03) 22A22 46L55 · [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [DY20](OBJECTS_21_MAPPINGS.md#dy20) 53C05 58D19 70S15 · [PR09](CLASSIFIERS_05_DESCENT.md#pr09) 18B40 | Not assessed |
| O15-004 | differentiable stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 | Not assessed |
| O15-005 | algebraic stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG15](OBJECTS_14_CONES.md#dg15) 14A21 14D23 14M25 · [DG05](OBJECTS_14_LOG.md#dg05) 14A21 14D23 · [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [ST22](OBJECTS_15_ALGEBRAIC.md#st22) 14D20 14H60 · [CL16](CLASSIFIERS_01_MODULI.md#cl16) 14D23 18F20 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| O15-006 | Deligne--Mumford and Artin stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [ST06](OBJECTS_15_ALGEBRAIC.md#st06) 14D23 14H10 · [ST18](OBJECTS_15_ALGEBRAIC.md#st18) 14D23 14A20 · [DC04](OBJECTS_16_SPECTRAL.md#dc04) 14A30 14D23 · [CL08](CLASSIFIERS_01_MODULI.md#cl08) 14H10 14D23 | Not assessed |
| O15-007 | quotient stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [S03](FOUNDATIONS.md) 18F20 22A22 · [R03](FOUNDATIONS.md) 18F20 22A22 · [V06](OBJECTS_09_QUOTIENTS.md#v06) 57R18 54B15 · [W06](OBJECTS_11_FLAGS.md#w06) 14M17 14L30 · [Z09](OBJECTS_13_DESCENT.md#z09) 14D23 18F20 · [DG15](OBJECTS_14_CONES.md#dg15) 14A21 14D23 14M25 · [DG05](OBJECTS_14_LOG.md#dg05) 14A21 14D23 · [ST07](OBJECTS_15_ALGEBRAIC.md#st07) 14L30 14D23 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 · [CL16](CLASSIFIERS_01_MODULI.md#cl16) 14D23 18F20 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 · [ZD21](CLASSIFIERS_03_MODULI.md#zd21) 14L30 14D22 14D23 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| O15-008 | weighted projective lines | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST08](OBJECTS_15_ORBIFOLDS.md#st08) 14D23 14M25 · [ST24](OBJECTS_15_ORBIFOLDS.md#st24) 14D23 14H30 14A20 · [MD08](OBJECTS_17_CURVES.md#md08) 14H52 14H10 14D23 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 14D23 | Not assessed |
| O15-009 | stacky intervals | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST09](OBJECTS_15_ORBIFOLDS.md#st09) 57R18 57S17 | Not assessed |
| O15-010 | circles and curves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST10](OBJECTS_15_ORBIFOLDS.md#st10) 57R18 57S17 · [ST19](OBJECTS_15_ORBIFOLDS.md#st19) 14D23 14H30 · [ST24](OBJECTS_15_ORBIFOLDS.md#st24) 14D23 14H30 14A20 | Not assessed |
| O15-011 | 3D orbifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L13](OBJECTS_04_FOLIATIONS.md#l13) 57R18 58H05 · [ST11](OBJECTS_15_ORBIFOLDS.md#st11) 57R18 57M60 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 | Not assessed |
| O15-012 | Seifert fibered stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST12](OBJECTS_15_ORBIFOLDS.md#st12) 57K35 57S15 57R18 · [ST25](OBJECTS_15_ORBIFOLDS.md#st25) 55R55 57K30 57R18 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 55R10 | Not assessed |
| O15-013 | higher classifying stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST13](OBJECTS_15_GERBES.md#st13) 18N60 55P20 55N30 · [PR11](CLASSIFIERS_05_DESCENT.md#pr11) 18N60 55P20 | Not assessed |
| O15-014 | gerbes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST14](OBJECTS_15_GERBES.md#st14) 18F20 14F20 · [ST26](OBJECTS_15_GERBES.md#st26) 53C08 55R65 · [CL11](CLASSIFIERS_01_MODULI.md#cl11) 14K30 14D23 | Not assessed |
| O15-015 | sheaves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z08](OBJECTS_13_DESCENT.md#z08) 18F20 14G45 · [ST15](OBJECTS_15_TOPOI.md#st15) 18F20 18F10 · [ST23](OBJECTS_15_TOPOI.md#st23) 18F20 14D23 · [DC07](OBJECTS_16_CONDENSED.md#dc07) 18F20 18F60 · [ZD18](CLASSIFIERS_03_DEGREES.md#zd18) 55N30 18F20 18G20 | Not assessed |
| O15-016 | topoi | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST16](OBJECTS_15_TOPOI.md#st16) 18F10 18B25 · [ST20](OBJECTS_15_TOPOI.md#st20) 18B25 03G30 · [MA08](OBJECTS_22_SITES.md#ma08) 14A23 18B25 12K10 · [ZD18](CLASSIFIERS_03_DEGREES.md#zd18) 55N30 18F20 18G20 · [PR08](CLASSIFIERS_05_DESCENT.md#pr08) 18F10 18B25 | Not assessed |
| O15-017 | $\infty$-topoi | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [PR11](CLASSIFIERS_05_DESCENT.md#pr11) 18N60 55P20 | Not assessed |

Finalized: 0 / 17.

## Derived and categorical

O16 covers [derived geometry](OBJECTS_16_DERIVED.md), [spectral geometry](OBJECTS_16_SPECTRAL.md), [condensed coefficients](OBJECTS_16_CONDENSED.md), [analytic and arc-stacks](OBJECTS_16_ANALYTIC.md), and [kernels and Gestalten](OBJECTS_16_OPERATIONS.md). The table of DC04 takes the connective Deligne–Mumford case, and its Range line the stacks with a smooth atlas. DC10 gives the analytic affine input, DC20 the stacks glued from it, and DC12 the Banach-ring arc-site. DC14 states a six-functor formalism and DC21 its descent. DC16 covers the shifted symplectic input to BV theory. Quantization remains separate. Cross-links cover only the named aspects.

**Follow the tensor unit.** [DC18](OBJECTS_16_OPERATIONS.md#dc18) computes a finite convolution. [DC13](OBJECTS_16_OPERATIONS.md#dc13) uses kernels on a product to describe arrows. [DC11](OBJECTS_16_OPERATIONS.md#dc11) recovers coefficients as endomorphisms of the kernel unit on a slice. [DC19](OBJECTS_16_OPERATIONS.md#dc19) applies this to motivic stable homotopy over Spec ℤ. The proposed dynamical Gestalt in O22-010 and X10-031 still requires independent arithmetic comparisons.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O16-001 | Derived schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 · [ZD07](CLASSIFIERS_03_MODULI.md#zd07) 14A30 14D15 | Not assessed |
| O16-002 | derived stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC02](OBJECTS_16_DERIVED.md#dc02) 14A30 18N60 · [MD19](OBJECTS_17_SYSTEMS.md#md19) 14D24 14F10 14A30 | Not assessed |
| O16-003 | spectral schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC03](OBJECTS_16_SPECTRAL.md#dc03) 14A30 55P43 | Not assessed |
| O16-004 | spectral algebraic stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC04](OBJECTS_16_SPECTRAL.md#dc04) 14A30 14D23 | Not assessed |
| O16-005 | shifted symplectic stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC05](OBJECTS_16_DERIVED.md#dc05) 14A30 53D05 · [DC16](OBJECTS_16_DERIVED.md#dc16) 14A30 53D05 · [PH15](CLASSIFIERS_08_QUANTUM.md#ph15) 81T70 14A30 | Not assessed |
| O16-006 | derived categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC06](OBJECTS_16_DERIVED.md#dc06) 18G80 13D09 · [NQ17](OBJECTS_19_CATEGORIES.md#nq17) 14F08 14J35 14J28 · [ZD23](CLASSIFIERS_03_DEGREES.md#zd23) 18G80 55P42 | Not assessed |
| O16-007 | condensed sets and groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC07](OBJECTS_16_CONDENSED.md#dc07) 18F20 18F60 · [DC15](OBJECTS_16_CONDENSED.md#dc15) 18F20 46M15 | Not assessed |
| O16-008 | solid modules | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC08](OBJECTS_16_CONDENSED.md#dc08) 46M18 18F20 | Not assessed |
| O16-009 | liquid vector spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC09](OBJECTS_16_CONDENSED.md#dc09) 46M15 46M18 | Not assessed |
| O16-010 | analytic stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC10](OBJECTS_16_ANALYTIC.md#dc10) 18F20 46M15 18N60 · [DC20](OBJECTS_16_ANALYTIC.md#dc20) 18F20 14A30 18N60 14G22 | Not assessed |
| O16-011 | Gestalten | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC11](OBJECTS_16_OPERATIONS.md#dc11) 18N65 18M05 · [DC19](OBJECTS_16_OPERATIONS.md#dc19) 14F42 18N65 14C15 · [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA04](OBJECTS_22_MOTIVES.md#ma04) 14F42 55P42 · [PR17](CLASSIFIERS_05_REPRESENTATIONS.md#pr17) 18N65 18M05 | Not assessed |
| O16-012 | arc-stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC12](OBJECTS_16_ANALYTIC.md#dc12) 18F10 14G22 18N60 · [DC17](OBJECTS_16_ANALYTIC.md#dc17) 14F42 14C15 18G80 · [MA05](OBJECTS_22_MOTIVES.md#ma05) 14F42 18F10 18G80 | Not assessed |
| O16-013 | categories of kernels | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC13](OBJECTS_16_OPERATIONS.md#dc13) 18N65 18M05 14F08 · [DC18](OBJECTS_16_OPERATIONS.md#dc18) 18M05 18D20 | Not assessed |
| O16-014 | six-functor formalisms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 · [DC21](OBJECTS_16_OPERATIONS.md#dc21) 18F20 14F08 18N60 18A40 | Not assessed |

Finalized: 0 / 14.

## Moduli

O17 covers [moduli functors and schemes](OBJECTS_17_FUNCTORS.md), [curves and bundles](OBJECTS_17_CURVES.md), [polarized varieties and a Shimura example](OBJECTS_17_POLARIZED.md), [representations and local systems](OBJECTS_17_SYSTEMS.md), and [Higgs bundles, instantons and Hitchin systems](OBJECTS_17_GAUGE.md). Cross-links cover the named examples only. Q04-010 distinguishes real dimension eight of the fourfold fibers in MD16–MD17 from real dimension eight of the classifier in MD11. The table of MD20 uses fixed finite coefficients, and that of MD21 fixes the round four-sphere. MD23 separates the kinds of moduli spaces, MD24 defines instantons on four-manifolds and MD25 Higgs bundles for reductive groups.

**Follow rank one on a genus-two complex curve.** [MD04](OBJECTS_17_FUNCTORS.md#md04) gives a two-dimensional Picard scheme in degree zero. [MD06](OBJECTS_17_GAUGE.md#md06) adds a two-dimensional space of Higgs fields. Its four-dimensional coarse moduli space corresponds by nonabelian Hodge theory to the character torus in [MD18](OBJECTS_17_SYSTEMS.md#md18). [MD13](OBJECTS_17_SYSTEMS.md#md13) restores scalar stabilizers, giving classical stack dimension three. [MD19](OBJECTS_17_SYSTEMS.md#md19) gives virtual dimension two for the derived de Rham problem. The three occurrences of dimension two measure different things.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O17-001 | Moduli spaces and stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [MD01](OBJECTS_17_FUNCTORS.md#md01) 14D22 14D23 · [MD23](OBJECTS_17_FUNCTORS.md#md23) 14D22 14D23 14L24 58D27 · [ZD21](CLASSIFIERS_03_MODULI.md#zd21) 14L30 14D22 14D23 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| O17-002 | Hilbert schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD02](OBJECTS_17_FUNCTORS.md#md02) 14C05 14D22 · [MD16](OBJECTS_17_POLARIZED.md#md16) 14J42 14J35 14J10 · [CL14](CLASSIFIERS_01_MODULI.md#cl14) 14C05 14D22 | Not assessed |
| O17-003 | Quot schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD03](OBJECTS_17_FUNCTORS.md#md03) 14D20 14C05 | Not assessed |
| O17-004 | Picard schemes and stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST22](OBJECTS_15_ALGEBRAIC.md#st22) 14D20 14H60 · [ST23](OBJECTS_15_TOPOI.md#st23) 18F20 14D23 · [MD04](OBJECTS_17_FUNCTORS.md#md04) 14K30 14H40 · [MD15](OBJECTS_17_FUNCTORS.md#md15) 14K30 14D23 · [MD22](OBJECTS_17_GAUGE.md#md22) 14H60 14H70 14K30 · [CL11](CLASSIFIERS_01_MODULI.md#cl11) 14K30 14D23 · [CL17](CLASSIFIERS_01_MODULI.md#cl17) 14K30 14C22 | Not assessed |
| O17-005 | character and representation varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD05](OBJECTS_17_SYSTEMS.md#md05) 14D20 14L30 · [MD18](OBJECTS_17_SYSTEMS.md#md18) 14M35 14L24 14D22 · [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) 14H30 14D23 57M05 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 14D22 · [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12) 14M35 14H30 14D20 | Not assessed |
| O17-006 | Higgs-bundle and instanton moduli | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD06](OBJECTS_17_GAUGE.md#md06) 14H60 14D20 53C07 · [MD21](OBJECTS_17_GAUGE.md#md21) 53C07 58E15 14D21 · [MD24](OBJECTS_17_GAUGE.md#md24) 53C07 57R57 58D27 · [MD25](OBJECTS_17_GAUGE.md#md25) 14D20 14H60 14J60 53C07 · [CL13](CLASSIFIERS_01_COEFFICIENTS.md#cl13) 14H60 14D20 14D23 · [CL22](CLASSIFIERS_01_COEFFICIENTS.md#cl22) 14D22 14H60 14H70 · [LC11](CLASSIFIERS_06_GEOMETRY.md#lc11) 14H70 14H60 | Not assessed |
| O17-007 | $\mathcal M_g$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST06](OBJECTS_15_ALGEBRAIC.md#st06) 14D23 14H10 · [MD07](OBJECTS_17_CURVES.md#md07) 14H10 14D23 · [CL08](CLASSIFIERS_01_MODULI.md#cl08) 14H10 14D23 · [ZD20](CLASSIFIERS_03_MODULI.md#zd20) 14H60 14D23 14H10 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14H10 | Not assessed |
| O17-008 | $\mathcal M_{1,1}$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y05](OBJECTS_10_GROUPS.md#y05) 14H52 14H10 · [MD08](OBJECTS_17_CURVES.md#md08) 14H52 14H10 14D23 · [AM03](OBJECTS_18_MODULAR.md#am03) 14D23 14G35 14H52 · [CL09](CLASSIFIERS_01_MODULI.md#cl09) 14H52 14H10 14D23 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 14D23 | Not assessed |
| O17-009 | $\mathcal A_g$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y04](OBJECTS_10_GROUPS.md#y04) 14K05 14K10 · [MD09](OBJECTS_17_CURVES.md#md09) 14K10 14G35 · [AM05](OBJECTS_18_SHIMURA.md#am05) 14G35 11F46 14K10 · [CL10](CLASSIFIERS_01_MODULI.md#cl10) 14K10 14D23 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14K10 | Not assessed |
| O17-010 | moduli stacks of K3 surfaces and fourfolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD10](OBJECTS_17_POLARIZED.md#md10) 14J28 14J10 · [MD16](OBJECTS_17_POLARIZED.md#md16) 14J42 14J35 14J10 · [MD17](OBJECTS_17_POLARIZED.md#md17) 14J32 14J35 14J10 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 14J10 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 53D10 53C25 53C50 14M35 14D22 14D23 | Not assessed |
| O17-011 | higher Shimura stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD11](OBJECTS_17_POLARIZED.md#md11) 14G35 14K10 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 14G35 | Not assessed |
| O17-012 | $\operatorname{Bun}_G(X)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B04](DIMENSIONS.md) 14D20 14D23 · [ST22](OBJECTS_15_ALGEBRAIC.md#st22) 14D20 14H60 · [MD12](OBJECTS_17_CURVES.md#md12) 14D20 14H60 14D23 · [MD15](OBJECTS_17_FUNCTORS.md#md15) 14K30 14D23 · [AM09](OBJECTS_18_HECKE.md#am09) 14D24 14H60 14D23 · [ZD20](CLASSIFIERS_03_MODULI.md#zd20) 14H60 14D23 14H10 · [LC09](CLASSIFIERS_06_GEOMETRY.md#lc09) 14D20 14D23 14D24 | Not assessed |
| O17-013 | $\operatorname{LocSys}_G(X)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD13](OBJECTS_17_SYSTEMS.md#md13) 14D23 14F35 · [MD19](OBJECTS_17_SYSTEMS.md#md19) 14D24 14F10 14A30 · [MD20](OBJECTS_17_SYSTEMS.md#md20) 14F20 14F35 · [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) 14H30 14D23 57M05 · [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18) 14D20 14F10 53C05 · [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19) 14F35 14F20 · [LC10](CLASSIFIERS_06_GEOMETRY.md#lc10) 14D24 14A30 14F10 | Not assessed |
| O17-014 | Hitchin systems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD14](OBJECTS_17_GAUGE.md#md14) 14H70 37J35 53D30 · [MD22](OBJECTS_17_GAUGE.md#md22) 14H60 14H70 14K30 · [CL13](CLASSIFIERS_01_COEFFICIENTS.md#cl13) 14H60 14D20 14D23 · [CL22](CLASSIFIERS_01_COEFFICIENTS.md#cl22) 14D22 14H60 14H70 · [LC11](CLASSIFIERS_06_GEOMETRY.md#lc11) 14H70 14H60 · [SC13](CLASSIFIERS_10_GEOMETRIC.md#sc13) 14D24 14H70 22E57 | Not assessed |

Finalized: 0 / 14.

## Arithmetic moduli

[Modular curves](OBJECTS_18_MODULAR.md) · [Shimura varieties and towers](OBJECTS_18_SHIMURA.md) · [Local deformation spaces](OBJECTS_18_LOCAL.md) · [Hecke modifications](OBJECTS_18_HECKE.md) · [Shtuka moduli](OBJECTS_18_SHTUKAS.md)

Follow AM08 → AM09 → AM10 from a lattice to a bundle modification to a Frobenius condition. Completion leads to AM15 at a rational leg. AM13 → AM16 uses an untilt and a framed bundle in mixed characteristic. No comparison to an absolute shtuka is assumed. AM18 defines modular stacks and curves of every level, and AM19 Hilbert modular varieties.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O18-001 | Locally symmetric spaces $\Gamma\backslash G/K$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U21](OBJECTS_12_QUOTIENTS.md#u21) 22E55 11R56 · [AM01](OBJECTS_18_MODULAR.md#am01) 53C35 22E40 | Not assessed |
| O18-002 | modular curves $Y_0(N)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U06](OBJECTS_12_QUOTIENTS.md#u06) 11F06 14G35 · [Z11](OBJECTS_13_PERIODS.md#z11) 32G20 14D07 · [AM14](OBJECTS_18_HECKE.md#am14) 11F32 14K02 · [AM02](OBJECTS_18_MODULAR.md#am02) 14G35 11F06 11G18 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 14G35 | Not assessed |
| O18-003 | modular curve stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U06](OBJECTS_12_QUOTIENTS.md#u06) 11F06 14G35 · [MD08](OBJECTS_17_CURVES.md#md08) 14H52 14H10 14D23 · [AM03](OBJECTS_18_MODULAR.md#am03) 14D23 14G35 14H52 · [AM18](OBJECTS_18_MODULAR.md#am18) 14G35 11G18 14D23 11F06 | Not assessed |
| O18-004 | Hilbert modular surfaces/stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AM04](OBJECTS_18_SHIMURA.md#am04) 14G35 11F41 · [AM19](OBJECTS_18_SHIMURA.md#am19) 11F41 14G35 14K10 11R80 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 14G35 | Not assessed |
| O18-005 | Siegel modular varieties/stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD09](OBJECTS_17_CURVES.md#md09) 14K10 14G35 · [MD11](OBJECTS_17_POLARIZED.md#md11) 14G35 14K10 · [AM05](OBJECTS_18_SHIMURA.md#am05) 14G35 11F46 14K10 · [CL10](CLASSIFIERS_01_MODULI.md#cl10) 14K10 14D23 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14G35 | Not assessed |
| O18-006 | Shimura varieties and towers | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD11](OBJECTS_17_POLARIZED.md#md11) 14G35 14K10 · [AM06](OBJECTS_18_SHIMURA.md#am06) 14G35 11G18 · [AM11](OBJECTS_18_SHIMURA.md#am11) 14G35 22E55 · [AM17](OBJECTS_18_SHIMURA.md#am17) 14G45 14G35 · [LC03](CLASSIFIERS_06_ARITHMETIC.md#lc03) 14G35 11G18 | Not assessed |
| O18-007 | Rapoport--Zink spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AM07](OBJECTS_18_LOCAL.md#am07) 14L05 14D15 14G20 · [AM12](OBJECTS_18_LOCAL.md#am12) 14L05 14D15 14G20 · [LC04](CLASSIFIERS_06_ARITHMETIC.md#lc04) 14L05 14D15 14G20 | Not assessed |
| O18-008 | affine Grassmannians | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W17](OBJECTS_11_DUALITY.md#w17) 14D24 20G05 32S60 · [Z18](OBJECTS_13_CURVES.md#z18) 14H60 14G45 14D20 · [AM08](OBJECTS_18_HECKE.md#am08) 14M15 14D24 · [AM13](OBJECTS_18_HECKE.md#am13) 14G45 14D20 · [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21) 14G45 14L05 14D20 · [LC06](CLASSIFIERS_06_GEOMETRY.md#lc06) 14M15 14D24 | Not assessed |
| O18-009 | Hecke stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z18](OBJECTS_13_CURVES.md#z18) 14H60 14G45 14D20 · [AM09](OBJECTS_18_HECKE.md#am09) 14D24 14H60 14D23 · [AM14](OBJECTS_18_HECKE.md#am14) 11F32 14K02 · [CL15](CLASSIFIERS_01_SHTUKAS.md#cl15) 11G09 14G15 14D23 · [LC08](CLASSIFIERS_06_GEOMETRY.md#lc08) 14D23 14D24 | Not assessed |
| O18-010 | shtuka moduli | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z20](OBJECTS_13_CURVES.md#z20) 14G45 14F30 · [AM10](OBJECTS_18_SHTUKAS.md#am10) 11G09 14G15 14D23 · [AM15](OBJECTS_18_SHTUKAS.md#am15) 11G09 14G15 · [AM16](OBJECTS_18_SHTUKAS.md#am16) 14G45 14L05 · [MA06](OBJECTS_22_SHTUKAS.md#ma06) 11G09 14G15 14D23 · [MA13](OBJECTS_22_SHTUKAS.md#ma13) 11G09 14G15 · [MA17](OBJECTS_22_SHTUKAS.md#ma17) 14G45 14F30 · [CL15](CLASSIFIERS_01_SHTUKAS.md#cl15) 11G09 14G15 14D23 · [CL20](CLASSIFIERS_01_SHTUKAS.md#cl20) 11G09 14G15 · [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21) 14G45 14L05 14D20 · [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) 11G09 14G15 11F70 · [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) 14G45 14L05 | Not assessed |

Finalized: 0 / 10.

## Noncommutative and quantum

[Actions and extensions](OBJECTS_19_DYNAMICS.md) · [Spectral deformations](OBJECTS_19_DEFORMATIONS.md) · [Quantum symmetry](OBJECTS_19_QUANTUM.md) · [Categories and motives](OBJECTS_19_CATEGORIES.md)

**Dimension review.** Record the measured object, invariant and required choices before assigning a height. For the chosen Podleś triple use Q04-004. Q04-005 preserves the source grouping with quantum SU(2) only. NQ16 and NQ24 distinguish an invariant three-form on a deformed seven-torus from quantum symmetry of type G₂. NQ30 defines groupoid and foliation algebras, NQ31 Calabi–Yau categories, NQ32 Landau–Ginzburg categories, NQ33 Penrose tilings and NQ34 quantized hyperbolic surfaces, and the Dimension row of each says which number is meant. Q04-008 records the Landau–Ginzburg association without assigning dimension six to NQ18. The spheres of NQ25 and NQ26 and the manifolds of NQ28 carry their own dimensions, and the five uses of the name quantum group in NQ27 have none in common.

When moduli enter, distinguish the object, parameter space, coarse quotient, stack and virtual dimension. For a smooth group G acting on a pure-dimensional R, the stack dimension is dim R − dim G. On an irreducible locus with a geometric quotient, subtract the generic orbit dimension for the quotient, adding back the generic stabilizer dimension relative to the stack. NQ05 counts skew parameters before equivalence. NQ17 records a Serre shift, leaving moduli dimensions open.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O19-001 | Noncommutative schemes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ01](OBJECTS_19_CATEGORIES.md#nq01) 14A22 16E45 · [NQ19](OBJECTS_19_CATEGORIES.md#nq19) 18N60 14A22 | Not assessed |
| O19-002 | noncommutative circles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ02](OBJECTS_19_DYNAMICS.md#nq02) 46L55 46L85 · [FL03](CLASSIFIERS_04_LOW.md#fl03) 46L55 | Not assessed |
| O19-003 | quantum 1D chains | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ03](OBJECTS_19_DYNAMICS.md#nq03) 82B10 46L06 46L55 | Not assessed |
| O19-004 | Toeplitz algebra | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ04](OBJECTS_19_DYNAMICS.md#nq04) 47L80 46L80 · [NQ08](OBJECTS_19_DYNAMICS.md#nq08) 46L85 47L80 · [OS18](OBJECTS_20_COHOMOLOGY.md#os18) 19D55 46L80 58B34 · [FL03](CLASSIFIERS_04_LOW.md#fl03) 47L80 | Not assessed |
| O19-005 | quantum tori | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05) 46L87 58B34 · [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) 46L55 58B34 46L80 · [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16) 58B34 46L87 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 58B34 | Not assessed |
| O19-006 | noncommutative torus $A_\alpha$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) 46L55 58B34 46L80 · [NQ11](OBJECTS_19_DYNAMICS.md#nq11) 57R30 46L55 · [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 58B34 | Not assessed |
| O19-007 | Moyal planes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07) 53D55 58B34 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 53D55 | Not assessed |
| O19-008 | quantum Riemann surfaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ08](OBJECTS_19_DYNAMICS.md#nq08) 46L85 47L80 · [NQ34](OBJECTS_19_DYNAMICS.md#nq34) 53D55 47B35 30F35 46L87 | Not assessed |
| O19-009 | noncommutative 3-spheres and higher spheres | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ09](OBJECTS_19_DEFORMATIONS.md#nq09) 58B34 46L87 · [NQ25](OBJECTS_19_DEFORMATIONS.md#nq25) 58B34 46L87 16S37 19D55 · [NQ26](OBJECTS_19_QUANTUM.md#nq26) 58B32 46L67 20G42 46L80 | Not assessed |
| O19-010 | Connes--Landi manifolds and quantum spheres | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ09](OBJECTS_19_DEFORMATIONS.md#nq09) 58B34 46L87 · [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) 58B34 46L87 · [NQ28](OBJECTS_19_DEFORMATIONS.md#nq28) 58B34 46L87 58J42 19D55 · [NQ26](OBJECTS_19_QUANTUM.md#nq26) 58B32 46L67 20G42 46L80 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 58B34 | Not assessed |
| O19-011 | foliation and groupoid algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST03](OBJECTS_15_GROUPOIDS.md#st03) 22A22 46L55 · [NQ11](OBJECTS_19_DYNAMICS.md#nq11) 57R30 46L55 · [NQ12](OBJECTS_19_DYNAMICS.md#nq12) 52C23 46L55 · [NQ30](OBJECTS_19_DYNAMICS.md#nq30) 46L55 22A22 57R30 46L05 · [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57R30 | Not assessed |
| O19-012 | Penrose tilings | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ12](OBJECTS_19_DYNAMICS.md#nq12) 52C23 46L55 · [NQ33](OBJECTS_19_DYNAMICS.md#nq33) 46L35 52C23 46L80 19K14 | Not assessed |
| O19-013 | crossed products | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [S04](FOUNDATIONS.md) 46L55 46L05 · [R04](FOUNDATIONS.md) 46L55 58B34 · [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) 46L55 58B34 46L80 · [NQ02](OBJECTS_19_DYNAMICS.md#nq02) 46L55 46L85 · [NQ13](OBJECTS_19_DYNAMICS.md#nq13) 46L55 46L05 · [OS11](OBJECTS_20_ARITHMETIC.md#os11) 46L55 11M55 11R56 · [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [OS24](OBJECTS_20_FACTORS.md#os24) 46L55 46L10 22D25 · [MA09](OBJECTS_22_SITES.md#ma09) 11R56 58B34 | Not assessed |
| O19-014 | quantum $\operatorname{SU}_q(2)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ14](OBJECTS_19_QUANTUM.md#nq14) 46L67 20G42 58B32 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 58B32 | Not assessed |
| O19-015 | Podleś spheres | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ15](OBJECTS_19_QUANTUM.md#nq15) 58B32 46L67 58B34 · [NQ23](OBJECTS_19_QUANTUM.md#nq23) 46L67 58B32 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 58B32 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 58B32 | Not assessed |
| O19-016 | quantum $G_2$ spaces (framework-dependent) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16) 58B34 46L87 · [NQ23](OBJECTS_19_QUANTUM.md#nq23) 46L67 58B32 · [NQ24](OBJECTS_19_QUANTUM.md#nq24) 20G42 46L67 · [FL09](CLASSIFIERS_04_MIDDLE.md#fl09) 46L67 | Not assessed |
| O19-017 | noncommutative K3/Calabi--Yau geometries (framework-dependent) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ17](OBJECTS_19_CATEGORIES.md#nq17) 14F08 14J35 14J28 · [NQ31](OBJECTS_19_CATEGORIES.md#nq31) 14A22 16E45 18G80 14J32 16E65 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 14F08 | Not assessed |
| O19-018 | Landau--Ginzburg categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ18](OBJECTS_19_CATEGORIES.md#nq18) 14F08 14B05 18G80 · [NQ32](OBJECTS_19_CATEGORIES.md#nq32) 14F08 14B05 18G80 53D37 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14F08 | Not assessed |
| O19-019 | noncommutative motives | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ19](OBJECTS_19_CATEGORIES.md#nq19) 18N60 14A22 | Not assessed |
| O19-020 | quantum groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ20](OBJECTS_19_QUANTUM.md#nq20) 17B37 16T20 · [NQ21](OBJECTS_19_QUANTUM.md#nq21) 16T05 18M05 · [NQ22](OBJECTS_19_QUANTUM.md#nq22) 46L67 18M25 · [NQ27](OBJECTS_19_QUANTUM.md#nq27) 16T20 17B37 20G42 46L67 | Not assessed |
| O19-021 | Hopf algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ20](OBJECTS_19_QUANTUM.md#nq20) 17B37 16T20 · [NQ21](OBJECTS_19_QUANTUM.md#nq21) 16T05 18M05 | Not assessed |
| O19-022 | compact quantum groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ14](OBJECTS_19_QUANTUM.md#nq14) 46L67 20G42 58B32 · [NQ22](OBJECTS_19_QUANTUM.md#nq22) 46L67 18M25 · [NQ24](OBJECTS_19_QUANTUM.md#nq24) 20G42 46L67 | Not assessed |
| O19-023 | quantum homogeneous spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ15](OBJECTS_19_QUANTUM.md#nq15) 58B32 46L67 58B34 · [NQ23](OBJECTS_19_QUANTUM.md#nq23) 46L67 58B32 · [NQ27](OBJECTS_19_QUANTUM.md#nq27) 16T20 17B37 20G42 46L67 | Not assessed |

Finalized: 0 / 23.

## Operator and spectral

[Observable algebras](OBJECTS_20_ALGEBRAS.md) · [Factors and measured groupoids](OBJECTS_20_FACTORS.md) · [Spectral geometry](OBJECTS_20_SPECTRAL.md) · [Cohomology](OBJECTS_20_COHOMOLOGY.md) · [Bost–Connes and adèles](OBJECTS_20_ARITHMETIC.md)

**Placement.** Store the algebra, state, representation and weak closure separately. OS17 changes Hilbert dimension with the state. OS12 measures projection size with a normalized trace. OS06 changes the counting trace while keeping the operator fixed. OS08 tests what a list of eigenvalues forgets. OS22 defines measured groupoids, OS23 cyclic cohomology and OS24 crossed products by locally compact groups.

**Arithmetic comparison.** Follow OS11 → OS19 for temperature-dependent factors and OS15 → OS16 for modular flow and the core. Follow OS11 → OS20 for the logarithmic cocycle and the additional quotient producing a prime orbit. The shared value log p supplies no arithmetic Frobenius on coefficients.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O20-001 | Matrix algebras $M_n(\mathbb C)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ01](OBJECTS_19_CATEGORIES.md#nq01) 14A22 16E45 · [NQ03](OBJECTS_19_DYNAMICS.md#nq03) 82B10 46L06 46L55 · [OS01](OBJECTS_20_ALGEBRAS.md#os01) 46L05 46L30 · [OS10](OBJECTS_20_COHOMOLOGY.md#os10) 16E40 16S80 · [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [ZD15](CLASSIFIERS_03_RANKS.md#zd15) 46C05 46L30 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 46L05 · [FT01](CLASSIFIERS_09_SEMIFINITE.md#ft01) 46L36 46L10 | Not assessed |
| O20-002 | finite quantum spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS02](OBJECTS_20_ALGEBRAS.md#os02) 46L35 46L05 · [OS21](OBJECTS_20_SPECTRAL.md#os21) 58B34 46L87 | Not assessed |
| O20-003 | $C^*$-algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [F02](FOUNDATIONS.md) 46L05 · [NQ04](OBJECTS_19_DYNAMICS.md#nq04) 47L80 46L80 · [NQ13](OBJECTS_19_DYNAMICS.md#nq13) 46L55 46L05 · [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [OS17](OBJECTS_20_ALGEBRAS.md#os17) 46L30 46L10 | Not assessed |
| O20-004 | von Neumann algebras and factors | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS17](OBJECTS_20_ALGEBRAS.md#os17) 46L30 46L10 · [OS04](OBJECTS_20_FACTORS.md#os04) 46L10 46L36 · [OS12](OBJECTS_20_FACTORS.md#os12) 46L36 46L10 · [OS13](OBJECTS_20_FACTORS.md#os13) 46L36 46L10 · [OS14](OBJECTS_20_FACTORS.md#os14) 46L36 46L10 · [OS15](OBJECTS_20_FACTORS.md#os15) 46L10 46L40 · [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [OS24](OBJECTS_20_FACTORS.md#os24) 46L55 46L10 22D25 · [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [PR15](CLASSIFIERS_05_REPRESENTATIONS.md#pr15) 06C20 46L10 · [FT04](CLASSIFIERS_09_SEMIFINITE.md#ft04) 46L36 46L10 46L06 | Not assessed |
| O20-005 | spectral triples $(\mathcal A,\mathcal H,D)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) 46L55 58B34 46L80 · [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07) 53D55 58B34 · [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) 58B34 46L87 · [OS05](OBJECTS_20_SPECTRAL.md#os05) 58B34 46L87 · [OS21](OBJECTS_20_SPECTRAL.md#os21) 58B34 46L87 · [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) 58B34 46L87 · [PH39](CLASSIFIERS_08_GRAVITY.md#ph39) 83C65 58B34 | Not assessed |
| O20-006 | semifinite spectral triples | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS06](OBJECTS_20_SPECTRAL.md#os06) 58B34 46L10 58J42 · [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) 58B34 46L87 | Not assessed |
| O20-007 | Dirac geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) 58B34 46L87 · [OS07](OBJECTS_20_SPECTRAL.md#os07) 53C27 58J50 58B34 | Not assessed |
| O20-008 | isospectral manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS08](OBJECTS_20_SPECTRAL.md#os08) 58J53 11H06 | Not assessed |
| O20-009 | measured groupoids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [OS22](OBJECTS_20_FACTORS.md#os22) 37A20 22A22 46L10 · [DY06](OBJECTS_21_SYSTEMS.md#dy06) 37A25 37A05 37A30 37A46 | Not assessed |
| O20-010 | Hochschild and cyclic cohomology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS10](OBJECTS_20_COHOMOLOGY.md#os10) 16E40 16S80 · [OS18](OBJECTS_20_COHOMOLOGY.md#os18) 19D55 46L80 58B34 · [OS23](OBJECTS_20_COHOMOLOGY.md#os23) 19D55 16E40 46L80 58B34 | Not assessed |
| O20-011 | Bost--Connes system | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS11](OBJECTS_20_ARITHMETIC.md#os11) 46L55 11M55 11R56 · [OS19](OBJECTS_20_ARITHMETIC.md#os19) 46L30 46L36 82B26 11M55 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 · [FT07](CLASSIFIERS_09_MODULAR.md#ft07) 46L36 46L55 11M55 | Not assessed |

Finalized: 0 / 11.

## Dynamics and infinity

[Flows and monodromy](OBJECTS_21_FLOWS.md) · [Dynamical systems](OBJECTS_21_SYSTEMS.md) · [Manifold models](OBJECTS_21_MANIFOLDS.md) · [Mappings and fields](OBJECTS_21_MAPPINGS.md) · [Grassmannians and limits](OBJECTS_21_LIMITS.md)

**Placement.** DY01 distinguishes orbit dimension from closure dimension. DY04 shows how periodic projections can yield an aperiodic orbit in the limit. DY20 distinguishes a connection space, its gauge quotient and the stabilizer at an object. For DY13 and DY19 the Fredholm index labels a component or locus. For DY15 and DY21 specify the diagram, its arrows and the category of realization before assigning dimension. DY23 defines solenoids of expanding maps and of towers of coverings, DY24 subshifts, and DY25 manifolds of maps of finite and of infinite regularity.

**Arithmetic comparison.** OS20 supplies the prime circle. DY03 gives the gluing convention. DY16 adds coefficient transport and compares two local factors at the same prime. The comparison uses an independently specified Galois representation.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O21-001 | Flow spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY01](OBJECTS_21_FLOWS.md#dy01) 37C10 37C27 · [DY02](OBJECTS_21_FLOWS.md#dy02) 37C10 37B20 · [DY04](OBJECTS_21_SYSTEMS.md#dy04) 22C05 22D35 54F15 · [DY06](OBJECTS_21_SYSTEMS.md#dy06) 37A25 37A05 37A30 37A46 | Not assessed |
| O21-002 | suspensions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY02](OBJECTS_21_FLOWS.md#dy02) 37C10 37B20 · [DY03](OBJECTS_21_FLOWS.md#dy03) 55R10 37C10 · [DY22](OBJECTS_21_FLOWS.md#dy22) 55P40 55P35 | Not assessed |
| O21-003 | mapping tori | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY02](OBJECTS_21_FLOWS.md#dy02) 37C10 37B20 · [DY03](OBJECTS_21_FLOWS.md#dy03) 55R10 37C10 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 | Not assessed |
| O21-004 | solenoids | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY04](OBJECTS_21_SYSTEMS.md#dy04) 22C05 22D35 54F15 · [DY23](OBJECTS_21_SYSTEMS.md#dy23) 37D20 37B45 54F15 37C70 | Not assessed |
| O21-005 | symbolic dynamical systems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY05](OBJECTS_21_SYSTEMS.md#dy05) 37B10 37B40 · [DY24](OBJECTS_21_SYSTEMS.md#dy24) 37B10 37B51 37B40 | Not assessed |
| O21-006 | ergodic systems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [DY06](OBJECTS_21_SYSTEMS.md#dy06) 37A25 37A05 37A30 37A46 | Not assessed |
| O21-007 | Hilbert | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY19](OBJECTS_21_LIMITS.md#dy19) 58B15 47A53 58B20 · [DY07](OBJECTS_21_MANIFOLDS.md#dy07) 46C05 58B20 · [ZD15](CLASSIFIERS_03_RANKS.md#zd15) 46C05 46L30 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 46C05 | Not assessed |
| O21-008 | Banach | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY08](OBJECTS_21_MANIFOLDS.md#dy08) 46E15 58B10 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 46E15 | Not assessed |
| O21-009 | Fréchet and convenient manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY09](OBJECTS_21_MANIFOLDS.md#dy09) 46A04 46E10 58B10 · [DY17](OBJECTS_21_MANIFOLDS.md#dy17) 58B10 46T10 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 46A04 | Not assessed |
| O21-010 | path | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY10](OBJECTS_21_MAPPINGS.md#dy10) 54C35 55R05 · [DY18](OBJECTS_21_MAPPINGS.md#dy18) 55P35 55Q05 · [DY25](OBJECTS_21_MAPPINGS.md#dy25) 58D15 46T10 46E35 58B05 | Not assessed |
| O21-011 | loop $LM$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY22](OBJECTS_21_FLOWS.md#dy22) 55P40 55P35 · [DY11](OBJECTS_21_MAPPINGS.md#dy11) 58D15 55P35 · [DY18](OBJECTS_21_MAPPINGS.md#dy18) 55P35 55Q05 · [DY12](OBJECTS_21_MAPPINGS.md#dy12) 58D15 46T10 · [DY25](OBJECTS_21_MAPPINGS.md#dy25) 58D15 46T10 46E35 58B05 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 58D15 | Not assessed |
| O21-012 | mapping spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY17](OBJECTS_21_MANIFOLDS.md#dy17) 58B10 46T10 · [DY10](OBJECTS_21_MAPPINGS.md#dy10) 54C35 55R05 · [DY11](OBJECTS_21_MAPPINGS.md#dy11) 58D15 55P35 · [DY12](OBJECTS_21_MAPPINGS.md#dy12) 58D15 46T10 · [DY14](OBJECTS_21_MAPPINGS.md#dy14) 70S20 58D15 · [DY25](OBJECTS_21_MAPPINGS.md#dy25) 58D15 46T10 46E35 58B05 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 58D15 | Not assessed |
| O21-013 | Sato Grassmannians | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY13](OBJECTS_21_LIMITS.md#dy13) 14M15 14H70 37K20 · [DY19](OBJECTS_21_LIMITS.md#dy19) 58B15 47A53 58B20 | Not assessed |
| O21-014 | field configuration spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY14](OBJECTS_21_MAPPINGS.md#dy14) 70S20 58D15 · [DY20](OBJECTS_21_MAPPINGS.md#dy20) 53C05 58D19 70S15 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 70S20 | Not assessed |
| O21-015 | ind-objects and pro-objects | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY15](OBJECTS_21_LIMITS.md#dy15) 18A30 18C35 · [DY21](OBJECTS_21_LIMITS.md#dy21) 18A30 18A35 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 18A30 | Not assessed |

Finalized: 0 / 15.

## Motivic and absolute

[Motives and realizations](OBJECTS_22_MOTIVES.md) · [Shtukas](OBJECTS_22_SHTUKAS.md) · [Sites and class spaces](OBJECTS_22_SITES.md) · [Gaussian geometry](OBJECTS_22_GAUSSIAN.md) · [Absolute proposal and finite tests](OBJECTS_22_ABSOLUTE.md)

**Evidence and placement.** MA16 describes the established abelian orbit comparison. MA17 specifies a local target. MA18 records a separate source definition. MA19–MA23 test numerical constructions under stated hypotheses. MA10 and MA25 describe the proposed base and its differential theory, while MA07 asks for the coefficient objects that would live over it. MA26 defines mixed Tate motives, MA27 motives over a base and MA28 the abelian categories of mixed motives. SX60 defines motivic Galois groups and SX61 the integral structures on a motive. The shared source rows neither identify these objects nor certify the conjectural arrows.

**First comparison.** Follow MA01 → MA24 for the unit and sign lines. Compare their inertia invariants at 2 and their return maps at 3. The order-four example detects reversal of transport. Compare MA02 and MA12 for nontrivial weights, then MA19 for the information lost by retaining only a normalized weight distribution.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| O22-001 | Artin | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M03](ARITHMETIC.md) 14C15 11R11 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 14C15 | Not assessed |
| O22-002 | Tate | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA02](OBJECTS_22_MOTIVES.md#ma02) 14C15 14F20 14F40 · [MA03](OBJECTS_22_MOTIVES.md#ma03) 14C15 19E15 · [MA11](OBJECTS_22_MOTIVES.md#ma11) 14F42 19E15 18G80 · [MA26](OBJECTS_22_MOTIVES.md#ma26) 14F42 19E15 11R70 18M25 | Not assessed |
| O22-003 | Chow and mixed motives | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA03](OBJECTS_22_MOTIVES.md#ma03) 14C15 19E15 · [MA11](OBJECTS_22_MOTIVES.md#ma11) 14F42 19E15 18G80 · [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [MA27](OBJECTS_22_MOTIVES.md#ma27) 14F42 55P42 14F08 19E15 · [MA28](OBJECTS_22_MOTIVES.md#ma28) 14F42 18M25 14C30 14C15 · [PR16](CLASSIFIERS_05_REPRESENTATIONS.md#pr16) 14F42 14C15 | Not assessed |
| O22-004 | motivic spectra | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC19](OBJECTS_16_OPERATIONS.md#dc19) 14F42 18N65 14C15 · [MA11](OBJECTS_22_MOTIVES.md#ma11) 14F42 19E15 18G80 · [MA04](OBJECTS_22_MOTIVES.md#ma04) 14F42 55P42 · [MA27](OBJECTS_22_MOTIVES.md#ma27) 14F42 55P42 14F08 19E15 | Not assessed |
| O22-005 | categories of Berkovich motives | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC17](OBJECTS_16_ANALYTIC.md#dc17) 14F42 14C15 18G80 · [MA05](OBJECTS_22_MOTIVES.md#ma05) 14F42 18F10 18G80 | Not assessed |
| O22-006 | local and global function-field shtukas | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AM10](OBJECTS_18_SHTUKAS.md#am10) 11G09 14G15 14D23 · [AM15](OBJECTS_18_SHTUKAS.md#am15) 11G09 14G15 · [MA06](OBJECTS_22_SHTUKAS.md#ma06) 11G09 14G15 14D23 · [MA13](OBJECTS_22_SHTUKAS.md#ma13) 11G09 14G15 · [CL15](CLASSIFIERS_01_SHTUKAS.md#cl15) 11G09 14G15 14D23 · [CL20](CLASSIFIERS_01_SHTUKAS.md#cl20) 11G09 14G15 · [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) 11G09 14G15 11F70 · [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) 14G45 14L05 | Not assessed |
| O22-007 | candidate absolute shtukas | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A12](ARITHMETIC.md) 14G25 14C15 · [MA17](OBJECTS_22_SHTUKAS.md#ma17) 14G45 14F30 · [MA07](OBJECTS_22_SHTUKAS.md#ma07) 14G25 14C15 14F30 · [MA18](OBJECTS_22_SHTUKAS.md#ma18) 14G40 06C20 60G15 · [LC22](CLASSIFIERS_06_REALIZATIONS.md#lc22) 14G25 14C15 14F30 · [LI11](CLASSIFIERS_07_DUALITIES.md#li11) 14G25 14C15 14F30 · [AC12](CLASSIFIERS_11_DIFFERENTIAL.md#ac12) 14A23 14C15 18M25 | Not assessed |
| O22-008 | arithmetic and scaling sites | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [DG13](OBJECTS_14_TROPICAL.md#dg13) 12K10 15A80 · [ST16](OBJECTS_15_TOPOI.md#st16) 18F10 18B25 · [MA08](OBJECTS_22_SITES.md#ma08) 14A23 18B25 12K10 · [MA14](OBJECTS_22_SITES.md#ma14) 14A23 18F10 15A80 | Not assessed |
| O22-009 | adèle and idèle class spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A04](ARITHMETIC.md) 11R56 11R37 · [A05](ARITHMETIC.md) 11R56 58B34 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [MA09](OBJECTS_22_SITES.md#ma09) 11R56 58B34 · [MA15](OBJECTS_22_SITES.md#ma15) 11R56 11R37 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 | Not assessed |
| O22-010 | conjectural motivic dynamical Gestalt | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [MA25](OBJECTS_22_ABSOLUTE.md#ma25) 14B10 13D03 14F10 · [MA19](OBJECTS_22_GAUSSIAN.md#ma19) 60F05 15A03 14F40 · [MA20](OBJECTS_22_GAUSSIAN.md#ma20) 94A17 60G15 60F05 · [MA21](OBJECTS_22_GAUSSIAN.md#ma21) 06C05 06C20 15A03 · [MA22](OBJECTS_22_GAUSSIAN.md#ma22) 11C20 15B36 15A03 · [MA23](OBJECTS_22_GAUSSIAN.md#ma23) 14G40 11C20 94A17 · [AC01](CLASSIFIERS_11_BASE.md#ac01) 14A23 11R56 18F20 | Not assessed |

Finalized: 0 / 10.

## Classifiers

[Topology and lifts](CLASSIFIERS_01_TOPOLOGY.md) · [Algebraic families](CLASSIFIERS_01_MODULI.md) · [Local systems and Higgs bundles](CLASSIFIERS_01_COEFFICIENTS.md) · [Shtukas](CLASSIFIERS_01_SHTUKAS.md)

**How to read Q01.** Each CL record fixes the objects, tests and equivalence relation for one classification claim. CL23 says in general what a classifier with its universal family is. Compare the same five principles across realizations. The loss assessment belongs to a specified map. An equivalence can preserve morphisms even when a subsequent projection discards them.

| Comparison | What the target retains | What to check |
|---|---|---|
| CL05 → CL06 with the spin group | Abstract principal bundle | The identification with the given oriented frames matters. |
| CL11 → CL17 | Relative line class | A line from the parameter scheme changes the family without changing the class. |
| CL18 → CL12 on complex points | Local system with transport | Horizontal sections give an equivalence. Forgetting the connection is a different operation. |
| CL13 → CL22 → Hitchin base | First the graded class, then the characteristic coefficients | Extensions can disappear in the first step and distinct line bundles in the second. |
| CL15 → CL20 at the specified rational leg | Local lattice and Frobenius | Global degree and other legs need separate data. |

**Dimension.** Record the fiber or rank, the base, the classifier and any stabilizer separately. CL06 and CL16 use different meanings of BG. CL11 and CL17 give dimensions g−1 and g for the stack and scheme in the same curve problem.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q01-001 | Degree-$n$ covering spaces — $BS_n$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D05](OBJECTS_03_CLASSIFIERS.md#d05) 55R35 55P20 · [CL01](CLASSIFIERS_01_TOPOLOGY.md#cl01) 55R15 55R35 · [SX16](SUPPLEMENTAL_08_TOPOLOGY.md#sx16) 55R35 55R15 20B30 | Not assessed |
| Q01-002 | Rank-$n$ real vector bundles — $BO(n)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL02](CLASSIFIERS_01_TOPOLOGY.md#cl02) 55R25 55R35 · [CL04](CLASSIFIERS_01_TOPOLOGY.md#cl04) 55R15 55R40 · [SG02](CLASSIFIERS_02_FRAMES.md#sg02) 53C10 53B20 53C20 | Not assessed |
| Q01-003 | Rank-$n$ complex vector bundles — $BU(n)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL03](CLASSIFIERS_01_TOPOLOGY.md#cl03) 55R25 55R35 55R40 · [SX15](SUPPLEMENTAL_08_TOPOLOGY.md#sx15) 55R35 55R25 55R40 | Not assessed |
| Q01-004 | Oriented bundles — $BSO(n)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL04](CLASSIFIERS_01_TOPOLOGY.md#cl04) 55R15 55R40 · [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05) 55R37 57R15 55R40 · [SG01](CLASSIFIERS_02_FRAMES.md#sg01) 53C10 55R40 | Not assessed |
| Q01-005 | Spin structures — Lifts of oriented frame classifier to $B\operatorname{Spin}(n)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05) 55R37 57R15 55R40 · [SX17](SUPPLEMENTAL_08_TOPOLOGY.md#sx17) 55R35 57R15 57R20 | Not assessed |
| Q01-006 | Principal $G$-bundles — $BG$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B01](DIMENSIONS.md) 55R35 · [D05](OBJECTS_03_CLASSIFIERS.md#d05) 55R35 55P20 · [L18](OBJECTS_04_BUNDLES.md#l18) 55R10 55R35 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 · [MD12](OBJECTS_17_CURVES.md#md12) 14D20 14H60 14D23 · [CL16](CLASSIFIERS_01_MODULI.md#cl16) 14D23 18F20 · [CL23](CLASSIFIERS_01_MODULI.md#cl23) 14D23 55R35 18F20 · [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06) 55R35 55R15 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| Q01-007 | Ordinary degree-$n$ cohomology — $K(A,n)$ for abelian $A$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D04](OBJECTS_03_CLASSIFIERS.md#d04) 55P20 55N10 · [D03](OBJECTS_03_INVARIANTS.md#d03) 55N10 55N45 · [ST13](OBJECTS_15_GERBES.md#st13) 18N60 55P20 55N30 · [CL03](CLASSIFIERS_01_TOPOLOGY.md#cl03) 55R25 55R35 55R40 · [CL07](CLASSIFIERS_01_TOPOLOGY.md#cl07) 55P20 55N10 | Not assessed |
| Q01-008 | Smooth proper genus-$g$ curves — $\mathcal M_g$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y02](OBJECTS_10_VARIETIES.md#y02) 14H05 14H10 · [ST06](OBJECTS_15_ALGEBRAIC.md#st06) 14D23 14H10 · [MD07](OBJECTS_17_CURVES.md#md07) 14H10 14D23 · [CL08](CLASSIFIERS_01_MODULI.md#cl08) 14H10 14D23 · [ZD20](CLASSIFIERS_03_MODULI.md#zd20) 14H60 14D23 14H10 | Not assessed |
| Q01-009 | Elliptic curves — $\mathcal M_{1,1}$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E04](DIMENSIONS.md) 14D23 14H52 · [Y05](OBJECTS_10_GROUPS.md#y05) 14H52 14H10 · [Z11](OBJECTS_13_PERIODS.md#z11) 32G20 14D07 · [MD08](OBJECTS_17_CURVES.md#md08) 14H52 14H10 14D23 · [AM03](OBJECTS_18_MODULAR.md#am03) 14D23 14G35 14H52 · [CL09](CLASSIFIERS_01_MODULI.md#cl09) 14H52 14H10 14D23 · [ZD17](CLASSIFIERS_03_MODULI.md#zd17) 14A15 14H52 | Not assessed |
| Q01-010 | Principally polarized abelian varieties — $\mathcal A_g$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y04](OBJECTS_10_GROUPS.md#y04) 14K05 14K10 · [Z11](OBJECTS_13_PERIODS.md#z11) 32G20 14D07 · [MD09](OBJECTS_17_CURVES.md#md09) 14K10 14G35 · [AM05](OBJECTS_18_SHIMURA.md#am05) 14G35 11F46 14K10 · [CL10](CLASSIFIERS_01_MODULI.md#cl10) 14K10 14D23 | Not assessed |
| Q01-011 | Line bundles — Picard schemes/stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST22](OBJECTS_15_ALGEBRAIC.md#st22) 14D20 14H60 · [ST23](OBJECTS_15_TOPOI.md#st23) 18F20 14D23 · [MD04](OBJECTS_17_FUNCTORS.md#md04) 14K30 14H40 · [MD15](OBJECTS_17_FUNCTORS.md#md15) 14K30 14D23 · [CL22](CLASSIFIERS_01_COEFFICIENTS.md#cl22) 14D22 14H60 14H70 · [CL11](CLASSIFIERS_01_MODULI.md#cl11) 14K30 14D23 · [CL17](CLASSIFIERS_01_MODULI.md#cl17) 14K30 14C22 | Not assessed |
| Q01-012 | Flat connections / local systems — $\operatorname{LocSys}_G(X)$, with Betti, de Rham or étale variant | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L22](OBJECTS_04_BUNDLES.md#l22) 53C05 53C07 · [MD13](OBJECTS_17_SYSTEMS.md#md13) 14D23 14F35 · [MD19](OBJECTS_17_SYSTEMS.md#md19) 14D24 14F10 14A30 · [MD20](OBJECTS_17_SYSTEMS.md#md20) 14F20 14F35 · [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) 14H30 14D23 57M05 · [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18) 14D20 14F10 53C05 · [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19) 14F35 14F20 · [LC10](CLASSIFIERS_06_GEOMETRY.md#lc10) 14D24 14A30 14F10 | Not assessed |
| Q01-013 | Higgs bundles — Hitchin moduli, stability and degree specified | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD06](OBJECTS_17_GAUGE.md#md06) 14H60 14D20 53C07 · [MD14](OBJECTS_17_GAUGE.md#md14) 14H70 37J35 53D30 · [MD25](OBJECTS_17_GAUGE.md#md25) 14D20 14H60 14J60 53C07 · [CL13](CLASSIFIERS_01_COEFFICIENTS.md#cl13) 14H60 14D20 14D23 · [CL22](CLASSIFIERS_01_COEFFICIENTS.md#cl22) 14D22 14H60 14H70 | Not assessed |
| Q01-014 | Closed subschemes of fixed projective family — Hilbert schemes, chosen Hilbert polynomial | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y22](OBJECTS_10_SCHEMES.md#y22) 14A15 14N05 · [MD02](OBJECTS_17_FUNCTORS.md#md02) 14C05 14D22 · [MD03](OBJECTS_17_FUNCTORS.md#md03) 14D20 14C05 · [CL14](CLASSIFIERS_01_MODULI.md#cl14) 14C05 14D22 | Not assessed |
| Q01-015 | Shtukas — Moduli stacks of shtukas, base/group/legs/bounds specified | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z20](OBJECTS_13_CURVES.md#z20) 14G45 14F30 · [AM10](OBJECTS_18_SHTUKAS.md#am10) 11G09 14G15 14D23 · [AM15](OBJECTS_18_SHTUKAS.md#am15) 11G09 14G15 · [AM16](OBJECTS_18_SHTUKAS.md#am16) 14G45 14L05 · [MA06](OBJECTS_22_SHTUKAS.md#ma06) 11G09 14G15 14D23 · [CL15](CLASSIFIERS_01_SHTUKAS.md#cl15) 11G09 14G15 14D23 · [CL20](CLASSIFIERS_01_SHTUKAS.md#cl20) 11G09 14G15 · [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21) 14G45 14L05 14D20 · [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) 11G09 14G15 11F70 · [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) 14G45 14L05 | Not assessed |

Finalized: 0 / 15.

## Structure groups

[Frame reductions and signatures](CLASSIFIERS_02_FRAMES.md) · [Complex, symplectic and unitary structures](CLASSIFIERS_02_COMPATIBILITY.md) · [Quaternionic and exceptional holonomy](CLASSIFIERS_02_HOLONOMY.md)

**Placement.** Fix the tangent representation of H before measuring dimensions. For a real n-manifold the choices at one point form GL(n,ℝ)/H of dimension n²−dim H. A smooth section specifies a reduction. A differential condition can single out special sections. A moduli dimension requires a separate equivalence and deformation problem.

**Eight-dimensional comparison.** Read [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) downward for the induced structures. Reversing a step requires a section of the corresponding bundle of choices.

| Group H | dim H | dim GL(8,ℝ)/H | Data carried forward |
|---|---:|---:|---|
| Sp(2) | 10 | 54 | Metric and ordered quaternionic triple |
| SU(4) | 15 | 49 | Compatible Hermitian structure and normalized complex volume |
| Spin(7) | 21 | 43 | Admissible Cayley form |
| SO(8) | 28 | 36 | Metric and orientation |

Use [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) for independent integrability tests, [SG07](CLASSIFIERS_02_COMPATIBILITY.md#sg07) for a nonparallel reduction on a flat space and [SG12](CLASSIFIERS_02_FRAMES.md#sg12) for restricted versus full holonomy. The manuscript’s “None” means no further equation to define the listed structure. Global obstructions may remain.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q02-001 | $\mathrm{GL}^+(n,\mathbb R)$ — Orientation — None | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL04](CLASSIFIERS_01_TOPOLOGY.md#cl04) 55R15 55R40 · [SG04](CLASSIFIERS_02_COMPATIBILITY.md#sg04) 32Q60 53C10 · [SG05](CLASSIFIERS_02_COMPATIBILITY.md#sg05) 53D15 53D05 53C10 · [SG01](CLASSIFIERS_02_FRAMES.md#sg01) 53C10 55R40 · [SG12](CLASSIFIERS_02_FRAMES.md#sg12) 53C29 53C05 | Not assessed |
| Q02-002 | $\mathrm O(n)$ — Riemannian metric — None | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G10](OBJECTS_05_TENSORS.md#g10) 53C20 53B20 · [CL02](CLASSIFIERS_01_TOPOLOGY.md#cl02) 55R25 55R35 · [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) 53B35 32Q15 53C55 · [SG02](CLASSIFIERS_02_FRAMES.md#sg02) 53C10 53B20 53C20 · [SG12](CLASSIFIERS_02_FRAMES.md#sg12) 53C29 53C05 | Not assessed |
| Q02-003 | $\mathrm O(p,q)$ — Pseudo-Riemannian — None | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G11](OBJECTS_05_TENSORS.md#g11) 53B30 53C50 · [SG03](CLASSIFIERS_02_FRAMES.md#sg03) 53B30 53C50 53C10 | Not assessed |
| Q02-004 | $\mathrm{GL}(m,\mathbb C)$ — Almost complex — Nijenhuis tensor zero | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N01](OBJECTS_08_INTEGRABILITY.md#n01) 32Q60 53C10 · [N02](OBJECTS_08_INTEGRABILITY.md#n02) 32Q57 32C15 · [SG04](CLASSIFIERS_02_COMPATIBILITY.md#sg04) 32Q60 53C10 · [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) 53B35 32Q15 53C55 | Not assessed |
| Q02-005 | $\mathrm{Sp}(2m,\mathbb R)$ — Almost symplectic — $d\omega=0$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N04](OBJECTS_08_INTEGRABILITY.md#n04) 53D15 53C10 · [N05](OBJECTS_08_INTEGRABILITY.md#n05) 53D05 53D17 · [SG05](CLASSIFIERS_02_COMPATIBILITY.md#sg05) 53D15 53D05 53C10 · [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) 53B35 32Q15 53C55 | Not assessed |
| Q02-006 | $\mathrm U(m)$ — Almost Hermitian — Kähler integrability | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N07](OBJECTS_08_HERMITIAN.md#n07) 53B35 32Q60 · [N08](OBJECTS_08_HERMITIAN.md#n08) 32Q15 53C55 · [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) 53B35 32Q15 53C55 · [SG07](CLASSIFIERS_02_COMPATIBILITY.md#sg07) 53C10 53C29 32Q25 | Not assessed |
| Q02-007 | $\mathrm{SU}(m)$ — Special unitary — Torsion-free for holonomy in $\mathrm{SU}(m)$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N11](OBJECTS_08_HERMITIAN.md#n11) 32Q25 53C29 · [SG07](CLASSIFIERS_02_COMPATIBILITY.md#sg07) 53C10 53C29 32Q25 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 | Not assessed |
| Q02-008 | $\mathrm{Sp}(m)$ — Almost hyper-Hermitian — Torsion-free for hyperkähler | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N09](OBJECTS_08_HERMITIAN.md#n09) 53C26 53C10 · [N10](OBJECTS_08_HERMITIAN.md#n10) 53C26 53C29 · [SG08](CLASSIFIERS_02_HOLONOMY.md#sg08) 53C26 53C10 53C29 · [SG11](CLASSIFIERS_02_HOLONOMY.md#sg11) 53C26 53C29 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 | Not assessed |
| Q02-009 | $G_2$ — Positive three-form $\varphi$ — $d\varphi=d{*}\varphi=0$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [H02](DIMENSIONS.md) 53C29 · [N16](OBJECTS_08_HOLONOMY.md#n16) 53C29 53C10 · [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09) 53C10 53C29 | Not assessed |
| Q02-010 | $\operatorname{Spin}(7)$ — Admissible four-form $\Omega$ — $d\Omega=0$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N27](OBJECTS_08_HOLONOMY.md#n27) 53C29 53C10 · [SG10](CLASSIFIERS_02_HOLONOMY.md#sg10) 53C10 53C29 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 | Not assessed |

Finalized: 0 / 10.

## Dimension conventions

[Sets and metric spaces](CLASSIFIERS_03_SPACES.md) · [Schemes and moduli](CLASSIFIERS_03_MODULI.md) · [Bounds and degrees](CLASSIFIERS_03_DEGREES.md) · [Growth and information](CLASSIFIERS_03_GROWTH.md) · [Ranks and traces](CLASSIFIERS_03_RANKS.md)

**Z-axis rule.** Select one convention and a compatible context for a comparison. Each observation names the measured object or arrow, its role, the convention, base or coefficients, required choices, hypotheses, value or bounds and source. Preserve the original observation when applying a comparison theorem. Keep unknown, inapplicable and nonexistent limits distinct from proven zero or infinity. Signed degrees, cardinalities and periods have their own displays.

| Example | First observation | Second observation | What changed |
|---|---|---|---|
| Middle-thirds Cantor set | Covering dimension 0 | Hausdorff dimension log 2/log 3 | The Euclidean metric enters the second test. |
| {0} ∪ {1/n for n ≥ 1} | Hausdorff dimension 0 | Box dimension 1/2 | The same metric is sampled using different cover rules. |
| Smooth elliptic curve over ℚ | Krull dimension 1 | Real dimension 2 of complex points | A realization changes the measured object. |
| Genus-three curve over ℂ | Complex dimension 1 | Curve stack 6, bundle stack for GL₂ on the fixed curve 8 | Each classifier answers a different question. |
| Trivial multiplicative group action on the affine line | Stack dimension 0 | Geometric quotient dimension 1 | Each orbit has a one-dimensional stabilizer. |
| Cyclic group of prime order p | Cohomological dimension 0 over ℚ | Infinite over 𝔽_p | The coefficient ring changes. |
| Bernoulli law with 0 < p < 1 | Information dimension 0 | Fisher rank 1 in the p-family | A law and a parameterized family have different roles. |

**Moduli rule.** Keep the object or fiber, ambient presentation, orbit, stabilizer, stack, coarse space, tangent space and virtual dimension on separate records when they occur. ZD07, ZD08, ZD20 and ZD21 give hypotheses for the respective formulas. A stack of dimension zero can still have automorphisms. A negative virtual dimension can coexist with a nonempty classical locus.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q03-001 | Cardinality — Sets (not geometric dimension) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K01](OBJECTS_01_SETS.md#k01) 18B05 03E20 · [ZD01](CLASSIFIERS_03_SPACES.md#zd01) 03E10 54F45 | Not assessed |
| Q03-002 | Manifold / complex — $\dim_{\mathbb R} S^3=3$, $\dim_{\mathbb C} K3=2$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L01](OBJECTS_04_MANIFOLDS.md#l01) 57N99 54D10 · [N02](OBJECTS_08_INTEGRABILITY.md#n02) 32Q57 32C15 · [OS08](OBJECTS_20_SPECTRAL.md#os08) 58J53 11H06 · [DY01](OBJECTS_21_FLOWS.md#dy01) 37C10 37C27 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 · [ZD02](CLASSIFIERS_03_SPACES.md#zd02) 58A05 32Q55 14J28 | Not assessed |
| Q03-003 | Krull / relative — $\operatorname{Spec}\mathbb Z$ has Krull dimension 1; a smooth elliptic family has relative dimension 1 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y05](OBJECTS_10_GROUPS.md#y05) 14H52 14H10 · [Y11](OBJECTS_10_LIMITS.md#y11) 13F05 14G40 · [U08](OBJECTS_12_POINTS.md#u08) 14G40 13F05 · [CL09](CLASSIFIERS_01_MODULI.md#cl09) 14H52 14H10 14D23 · [ZD19](CLASSIFIERS_03_DEGREES.md#zd19) 12G10 20E18 · [ZD03](CLASSIFIERS_03_MODULI.md#zd03) 13C15 14A15 · [ZD17](CLASSIFIERS_03_MODULI.md#zd17) 14A15 14H52 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 | Not assessed |
| Q03-004 | Covering/topological — Cantor space 0 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [C01](FOUNDATIONS.md) 54F45 54D30 · [P15](OBJECTS_02_COMPACT.md#p15) 54B35 54F45 · [DY04](OBJECTS_21_SYSTEMS.md#dy04) 22C05 22D35 54F15 · [DY05](OBJECTS_21_SYSTEMS.md#dy05) 37B10 37B40 · [ZD13](CLASSIFIERS_03_GROWTH.md#zd13) 51F30 20F65 20F69 · [ZD04](CLASSIFIERS_03_SPACES.md#zd04) 54F45 54D20 | Not assessed |
| Q03-005 | Hausdorff / Minkowski — Fractals, metric-dependent | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G08](OBJECTS_05_METRICS.md#g08) 28A80 28A78 · [ZD05](CLASSIFIERS_03_SPACES.md#zd05) 28A78 28A80 · [ZD16](CLASSIFIERS_03_SPACES.md#zd16) 28A80 28A78 | Not assessed |
| Q03-006 | Cohomological — Groups, sheaves and Galois groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U11](OBJECTS_12_FIELDS.md#u11) 12E20 14G15 · [ZD06](CLASSIFIERS_03_DEGREES.md#zd06) 20J06 18G20 · [ZD18](CLASSIFIERS_03_DEGREES.md#zd18) 55N30 18F20 18G20 · [ZD19](CLASSIFIERS_03_DEGREES.md#zd19) 12G10 20E18 | Not assessed |
| Q03-007 | Virtual — Derived geometry and obstruction theories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 · [DC16](OBJECTS_16_DERIVED.md#dc16) 14A30 53D05 · [MD19](OBJECTS_17_SYSTEMS.md#md19) 14D24 14F10 14A30 · [ZD07](CLASSIFIERS_03_MODULI.md#zd07) 14A30 14D15 · [ZD26](CLASSIFIERS_03_MODULI.md#zd26) 14D15 14C17 14A30 14N35 · [FL01](CLASSIFIERS_04_LOW.md#fl01) 14A30 | Not assessed |
| Q03-008 | Stack — $\dim BG=-\dim G$ for smooth algebraic group over a field | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B02](DIMENSIONS.md) 14D23 14A20 · [DG15](OBJECTS_14_CONES.md#dg15) 14A21 14D23 14M25 · [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [ST18](OBJECTS_15_ALGEBRAIC.md#st18) 14D23 14A20 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [DC02](OBJECTS_16_DERIVED.md#dc02) 14A30 18N60 · [CL16](CLASSIFIERS_01_MODULI.md#cl16) 14D23 18F20 · [CL11](CLASSIFIERS_01_MODULI.md#cl11) 14K30 14D23 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 · [ZD20](CLASSIFIERS_03_MODULI.md#zd20) 14H60 14D23 14H10 · [ZD21](CLASSIFIERS_03_MODULI.md#zd21) 14L30 14D22 14D23 · [FL01](CLASSIFIERS_04_LOW.md#fl01) 14D23 | Not assessed |
| Q03-009 | Spectral — Growth of a chosen spectral triple | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05) 46L87 58B34 · [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) 46L55 58B34 46L80 · [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) 58B34 46L87 · [NQ15](OBJECTS_19_QUANTUM.md#nq15) 58B32 46L67 58B34 · [OS05](OBJECTS_20_SPECTRAL.md#os05) 58B34 46L87 · [OS21](OBJECTS_20_SPECTRAL.md#os21) 58B34 46L87 · [OS06](OBJECTS_20_SPECTRAL.md#os06) 58B34 46L10 58J42 · [OS07](OBJECTS_20_SPECTRAL.md#os07) 53C27 58J50 58B34 · [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) 58B34 46L87 | Not assessed |
| Q03-010 | Gelfand--Kirillov — Algebra growth | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ZD10](CLASSIFIERS_03_GROWTH.md#zd10) 16P90 15A03 | Not assessed |
| Q03-011 | von Neumann and continuous rank — Modules and projection lattices | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS01](OBJECTS_20_ALGEBRAS.md#os01) 46L05 46L30 · [OS12](OBJECTS_20_FACTORS.md#os12) 46L36 46L10 · [OS13](OBJECTS_20_FACTORS.md#os13) 46L36 46L10 · [OS06](OBJECTS_20_SPECTRAL.md#os06) 58B34 46L10 58J42 · [MA21](OBJECTS_22_GAUSSIAN.md#ma21) 06C05 06C20 15A03 · [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [ZD22](CLASSIFIERS_03_RANKS.md#zd22) 06C20 15A03 | Not assessed |
| Q03-012 | Information — Probability distributions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I13](OBJECTS_06_INFORMATION.md#i13) 94A17 62B10 · [ZD12](CLASSIFIERS_03_GROWTH.md#zd12) 94A17 60B05 · [ZD24](CLASSIFIERS_03_GROWTH.md#zd24) 62B11 62B10 | Not assessed |
| Q03-013 | Asymptotic — Large-scale geometry of groups and spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ZD13](CLASSIFIERS_03_GROWTH.md#zd13) 51F30 20F65 20F69 | Not assessed |
| Q03-014 | Homotopy truncation and cohomological degree — Higher groupoids, spectra, derived categories (not geometric dimension) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D06](OBJECTS_03_CLASSIFIERS.md#d06) 55S45 55P20 · [D07](OBJECTS_03_STABLE.md#d07) 55P42 55N20 · [D09](OBJECTS_03_STABLE.md#d09) 18N60 18N50 · [ST13](OBJECTS_15_GERBES.md#st13) 18N60 55P20 55N30 · [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [DC06](OBJECTS_16_DERIVED.md#dc06) 18G80 13D09 · [CL07](CLASSIFIERS_01_TOPOLOGY.md#cl07) 55P20 55N10 · [ZD14](CLASSIFIERS_03_DEGREES.md#zd14) 55S45 55P20 18N60 · [ZD23](CLASSIFIERS_03_DEGREES.md#zd23) 18G80 55P42 · [ZD27](CLASSIFIERS_03_DEGREES.md#zd27) 16E45 16W50 16E35 18G70 · [FL01](CLASSIFIERS_04_LOW.md#fl01) 18G80 | Not assessed |
| Q03-015 | Hilbert-space — State space or representation | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I11](OBJECTS_06_STATES.md#i11) 81P16 46L30 · [NQ03](OBJECTS_19_DYNAMICS.md#nq03) 82B10 46L06 46L55 · [OS01](OBJECTS_20_ALGEBRAS.md#os01) 46L05 46L30 · [OS17](OBJECTS_20_ALGEBRAS.md#os17) 46L30 46L10 · [DY07](OBJECTS_21_MANIFOLDS.md#dy07) 46C05 58B20 · [ZD15](CLASSIFIERS_03_RANKS.md#zd15) 46C05 46L30 | Not assessed |

Finalized: 0 / 15.

## Floor reference bundles

[Negative through three](CLASSIFIERS_04_LOW.md) · [Four through eight](CLASSIFIERS_04_MIDDLE.md) · [Physics](CLASSIFIERS_04_PHYSICS.md) · [Exceptional groups and lattices](CLASSIFIERS_04_EXCEPTIONAL.md) · [Unassigned, variable and infinite](CLASSIFIERS_04_GENERAL.md)

Read each heading as a source grouping. For placement, use the individual example and its [dimension convention](#dimension-conventions). For example, a K3 surface has real dimension four, while its fixed-degree polarized moduli problem has complex dimension 19. Arithmetic and quantum examples can accompany a floor without sharing its dimension. FL20 preserves the source label 196 pending identification of a construction. CL24 on the last page states when a moduli problem is infinite-dimensional.

The tables of examples have 97 entries in FL01–FL22 and seven in CL24. The entry of FL20 is an unresolved question. Each MSC2020 code counts once per bundle in the snapshot. Links from individual objects carry the relevant subset of codes.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q04-001 | Negative — No nonempty ordinary negative-dimensional manifolds — $BG$, derived/graded NC algebras, negative virtual dimensions (distinct grading) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 · [NQ01](OBJECTS_19_CATEGORIES.md#nq01) 14A22 16E45 · [ZD23](CLASSIFIERS_03_DEGREES.md#zd23) 18G80 55P42 · [ZD27](CLASSIFIERS_03_DEGREES.md#zd27) 16E45 16W50 16E35 18G70 · [ZD07](CLASSIFIERS_03_MODULI.md#zd07) 14A30 14D15 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 · [ZD26](CLASSIFIERS_03_MODULI.md#zd26) 14D15 14C17 14A30 14N35 · [FL01](CLASSIFIERS_04_LOW.md#fl01) 14D23 14A30 18G80 14A22 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| Q04-002 | 0 — Points, finite/discrete sets, Cantor (covering dim. 0), Sierpiński (finite space) — $\operatorname{Spec}k$, Artinian schemes with nilpotents, finite étale schemes, $B\Gamma$, Artin motives, matrix algebras (finite spectral models if specified) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [F03](FOUNDATIONS.md) 14F20 11R32 · [M01](ARITHMETIC.md) 11R11 14F20 · [K02](OBJECTS_01_SETS.md#k02) 18B05 03E20 · [K03](OBJECTS_01_SETS.md#k03) 54A05 54F45 · [K04](OBJECTS_01_SETS.md#k04) 54A05 18B05 · [P15](OBJECTS_02_COMPACT.md#p15) 54B35 54F45 · [P12](OBJECTS_02_LOCAL.md#p12) 54D10 54B30 · [Y31](OBJECTS_10_SCHEMES.md#y31) 13E10 14A15 14B10 · [U16](OBJECTS_12_COVERS.md#u16) 14F35 14F20 · [U10](OBJECTS_12_POINTS.md#u10) 14A15 14F20 · [Z13](OBJECTS_13_CLASSICAL.md#z13) 32C15 32B05 · [ST06](OBJECTS_15_ALGEBRAIC.md#st06) 14D23 14H10 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [OS01](OBJECTS_20_ALGEBRAS.md#os01) 46L05 46L30 · [OS02](OBJECTS_20_ALGEBRAS.md#os02) 46L35 46L05 · [OS21](OBJECTS_20_SPECTRAL.md#os21) 58B34 46L87 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 · [ZD04](CLASSIFIERS_03_SPACES.md#zd04) 54F45 54D20 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 54F45 28A80 54D10 14A15 14D23 14C15 46L05 58B34 | Not assessed |
| Q04-003 | 1 — $\mathbb R$, $S^1=\mathrm U(1)$, trefoil knot as embedded circle, graphs, trees — $\operatorname{Spec}\mathbb Z$ and algebraic curves (Krull 1), Bruhat--Tits trees, stacky intervals/circles $[S^1/\mathbb Z_n]$, $C(S^1)\rtimes\mathbb Z_n$, Toeplitz algebra | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K05](OBJECTS_01_SETS.md#k05) 05C60 05C50 · [Y02](OBJECTS_10_VARIETIES.md#y02) 14H05 14H10 · [W14](OBJECTS_11_BUILDINGS.md#w14) 51E24 22E50 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [U08](OBJECTS_12_POINTS.md#u08) 14G40 13F05 · [ST09](OBJECTS_15_ORBIFOLDS.md#st09) 57R18 57S17 · [ST10](OBJECTS_15_ORBIFOLDS.md#st10) 57R18 57S17 · [NQ02](OBJECTS_19_DYNAMICS.md#nq02) 46L55 46L85 · [NQ04](OBJECTS_19_DYNAMICS.md#nq04) 47L80 46L80 · [OS05](OBJECTS_20_SPECTRAL.md#os05) 58B34 46L87 · [FL21](CLASSIFIERS_04_GENERAL.md#fl21) 58A05 22E15 22F30 14A15 13C15 14K10 14D23 · [FL03](CLASSIFIERS_04_LOW.md#fl03) 22E15 57K10 05C05 54F45 20E42 13C15 14H05 57R18 46L55 47L80 · [SX24](SUPPLEMENTAL_08_THREE.md#sx24) 57K10 57K32 57M05 57R40 | Not assessed |
| Q04-004 | 2 — $S^2$, $T^2$, Riemann and symplectic surfaces, elliptic curves over $\mathbb C$, modular curves, $\mathbb H^2$ — $\mathcal M_{1,1}$, $Y_0(N)$, $[T^2/\Gamma]$, weighted projective lines, $A_\alpha$ with 2D spectral triple; $\operatorname{Spec}\mathbb Z[x]$ Krull dim. 2 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E02](DIMENSIONS.md) 14H52 · [G17](OBJECTS_05_HOMOGENEOUS.md#g17) 53C35 51M10 · [N03](OBJECTS_08_INTEGRABILITY.md#n03) 30F10 53C18 · [N05](OBJECTS_08_INTEGRABILITY.md#n05) 53D05 53D17 · [Y05](OBJECTS_10_GROUPS.md#y05) 14H52 14H10 · [Y19](OBJECTS_10_SCHEMES.md#y19) 14A15 14R10 · [U09](OBJECTS_12_POINTS.md#u09) 14A15 13C15 · [U06](OBJECTS_12_QUOTIENTS.md#u06) 11F06 14G35 · [Z11](OBJECTS_13_PERIODS.md#z11) 32G20 14D07 · [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 · [ST08](OBJECTS_15_ORBIFOLDS.md#st08) 14D23 14M25 · [ST19](OBJECTS_15_ORBIFOLDS.md#st19) 14D23 14H30 · [ST24](OBJECTS_15_ORBIFOLDS.md#st24) 14D23 14H30 14A20 · [MD08](OBJECTS_17_CURVES.md#md08) 14H52 14H10 14D23 · [AM02](OBJECTS_18_MODULAR.md#am02) 14G35 11F06 11G18 · [AM18](OBJECTS_18_MODULAR.md#am18) 14G35 11G18 14D23 11F06 · [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) 46L55 58B34 46L80 · [NQ15](OBJECTS_19_QUANTUM.md#nq15) 58B32 46L67 58B34 · [CL09](CLASSIFIERS_01_MODULI.md#cl09) 14H52 14H10 14D23 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 · [FL21](CLASSIFIERS_04_GENERAL.md#fl21) 58A05 22E15 22F30 14A15 13C15 14K10 14D23 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 57K20 53D05 14H52 14G35 14D23 57R18 58B34 58B32 13C15 | Not assessed |
| Q04-005 | 3 — $S^3$, $\mathbb H^3$, $\mathrm{SU}(2)$, $\mathrm{SL}_2(\mathbb R)$, knot complements, contact 3-manifolds, Thurston geometries — 3D orbifolds, Seifert fibered stacks, foliation algebras, quantum $\mathrm{SU}_q(2)$ and Podleś sphere, arithmetic threefolds (Krull 3) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L13](OBJECTS_04_FOLIATIONS.md#l13) 57R18 58H05 · [G17](OBJECTS_05_HOMOGENEOUS.md#g17) 53C35 51M10 · [N06](OBJECTS_08_INTEGRABILITY.md#n06) 53D10 53D05 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [W13](OBJECTS_11_GROUPS.md#w13) 22E15 20G20 · [U02](OBJECTS_12_MODELS.md#u02) 14G40 14J20 · [ST11](OBJECTS_15_ORBIFOLDS.md#st11) 57R18 57M60 · [ST12](OBJECTS_15_ORBIFOLDS.md#st12) 57K35 57S15 57R18 · [ST25](OBJECTS_15_ORBIFOLDS.md#st25) 55R55 57K30 57R18 · [NQ09](OBJECTS_19_DEFORMATIONS.md#nq09) 58B34 46L87 · [NQ11](OBJECTS_19_DYNAMICS.md#nq11) 57R30 46L55 · [NQ30](OBJECTS_19_DYNAMICS.md#nq30) 46L55 22A22 57R30 46L05 · [NQ14](OBJECTS_19_QUANTUM.md#nq14) 46L67 20G42 58B32 · [NQ15](OBJECTS_19_QUANTUM.md#nq15) 58B32 46L67 58B34 · [ZD02](CLASSIFIERS_03_SPACES.md#zd02) 58A05 32Q55 14J28 · [FL21](CLASSIFIERS_04_GENERAL.md#fl21) 58A05 22E15 22F30 14A15 13C15 14K10 14D23 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 22E15 57K10 57K30 53D10 57R18 55R10 57R30 46L55 58B32 58B34 14G40 · [SX23](SUPPLEMENTAL_08_THREE.md#sx23) 57K35 53C30 22E40 57M50 · [SX24](SUPPLEMENTAL_08_THREE.md#sx24) 57K10 57K32 57M05 57R40 | Not assessed |
| Q04-006 | 4 — Lorentzian spacetime, $\mathbb{CP}^2$, K3, abelian and Enriques surfaces, gravitational instantons, Hopf and Kodaira--Thurston manifolds, exotic $\mathbb R^4$ — Hilbert modular surfaces/stacks, $\mathcal A_1\times\mathcal A_1$, moduli of K3 (19 complex dimensions when polarized), NC K3, quantum 4-tori, $\mathbb R^4_\theta$, 4D gauge theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G12](OBJECTS_05_TENSORS.md#g12) 53C50 53B30 · [Y04](OBJECTS_10_GROUPS.md#y04) 14K05 14K10 · [Y20](OBJECTS_10_SCHEMES.md#y20) 14N05 14A15 · [Y24](OBJECTS_10_SURFACES.md#y24) 14J28 14J42 · [Y25](OBJECTS_10_SURFACES.md#y25) 14J28 · [Y26](OBJECTS_10_SURFACES.md#y26) 14K05 14K10 · [MD21](OBJECTS_17_GAUGE.md#md21) 53C07 58E15 14D21 · [MD10](OBJECTS_17_POLARIZED.md#md10) 14J28 14J10 · [AM04](OBJECTS_18_SHIMURA.md#am04) 14G35 11F41 · [AM19](OBJECTS_18_SHIMURA.md#am19) 11F41 14G35 14K10 11R80 · [NQ17](OBJECTS_19_CATEGORIES.md#nq17) 14F08 14J35 14J28 · [NQ05](OBJECTS_19_DEFORMATIONS.md#nq05) 46L87 58B34 · [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07) 53D55 58B34 · [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) 58B34 46L87 · [ZD02](CLASSIFIERS_03_SPACES.md#zd02) 58A05 32Q55 14J28 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 53C50 81T13 14J26 14J28 14K05 53C25 53C26 32J15 53D05 22E25 57R55 57K40 14G35 11F41 14K10 14J10 14F08 58B34 53D55 · [PH09](CLASSIFIERS_08_CLASSICAL.md#ph09) 70S15 53C07 · [SX30](SUPPLEMENTAL_08_COMPLEX.md#sx30) 32J15 32G05 57K40 · [SX31](SUPPLEMENTAL_08_COMPLEX.md#sx31) 53D05 22E25 57K43 32J15 | Not assessed |
| Q04-007 | 5 — Sasakian and contact manifolds, $\mathrm{AdS}_5$ — Higher moduli and character varieties, dimensions specified | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 · [N14](OBJECTS_08_HOLONOMY.md#n14) 53C25 53D10 · [N06](OBJECTS_08_INTEGRABILITY.md#n06) 53D10 53D05 · [MD18](OBJECTS_17_SYSTEMS.md#md18) 14M35 14L24 14D22 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 53D10 53C25 53C50 14M35 14D22 14D23 · [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12) 14M35 14H30 14D20 | Not assessed |
| Q04-008 | 6 — Quintic Calabi--Yau threefold, nearly Kähler, twistor spaces of 4-manifolds, flag $\mathrm{SL}_3/B$ over $\mathbb C$ — $\mathcal M_2$, $\mathcal A_2$, Siegel modular threefolds (complex 3); NC 3-folds, quantum Calabi--Yau/Landau--Ginzburg categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J07](OBJECTS_07_BOUNDARIES.md#j07) 53C28 32L25 · [N11](OBJECTS_08_HERMITIAN.md#n11) 32Q25 53C29 · [N12](OBJECTS_08_HERMITIAN.md#n12) 53C15 53C55 · [Y17](OBJECTS_10_INCIDENCE.md#y17) 14M15 14M12 · [W03](OBJECTS_11_FLAGS.md#w03) 14M15 14M17 · [MD07](OBJECTS_17_CURVES.md#md07) 14H10 14D23 · [MD09](OBJECTS_17_CURVES.md#md09) 14K10 14G35 · [AM05](OBJECTS_18_SHIMURA.md#am05) 14G35 11F46 14K10 · [NQ18](OBJECTS_19_CATEGORIES.md#nq18) 14F08 14B05 18G80 · [NQ31](OBJECTS_19_CATEGORIES.md#nq31) 14A22 16E45 18G80 14J32 16E65 · [NQ32](OBJECTS_19_CATEGORIES.md#nq32) 14F08 14B05 18G80 53D37 · [CL08](CLASSIFIERS_01_MODULI.md#cl08) 14H10 14D23 · [CL10](CLASSIFIERS_01_MODULI.md#cl10) 14K10 14D23 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14J32 14J70 53C15 53C28 14M15 14H10 14K10 14G35 14A22 14F08 · [SX34](SUPPLEMENTAL_08_COMPLEX.md#sx34) 14J32 14J70 14J50 14J33 | Not assessed |
| Q04-009 | 7 — $G_2$ manifolds, exotic 7-spheres, Berger space $\mathrm{SO}(5)/\mathrm{SO}(3)$ (appropriate embedding) — $[M^7/G]$ (stack dimension depends on $G$), quantum $G_2$ spaces, octonionic geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N16](OBJECTS_08_HOLONOMY.md#n16) 53C29 53C10 · [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 · [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16) 58B34 46L87 · [NQ23](OBJECTS_19_QUANTUM.md#nq23) 46L67 58B32 · [NQ24](OBJECTS_19_QUANTUM.md#nq24) 20G42 46L67 · [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09) 53C10 53C29 · [FL09](CLASSIFIERS_04_MIDDLE.md#fl09) 53C29 53C10 57R60 55R25 22F30 22E15 58H05 58B34 46L67 · [SX35](SUPPLEMENTAL_08_COMPLEX.md#sx35) 57R60 57R55 55R25 32S55 | Not assessed |
| Q04-010 | 8 — $\mathrm{Spin}(7)$, hyperkähler fourfolds, Calabi--Yau fourfolds, $\mathrm{SU}(3)$ real Lie group — Moduli stacks of fourfolds, higher Shimura stacks, NC 8-manifolds, Connes--Landi quantum spheres | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N10](OBJECTS_08_HERMITIAN.md#n10) 53C26 53C29 · [N11](OBJECTS_08_HERMITIAN.md#n11) 32Q25 53C29 · [N29](OBJECTS_08_HERMITIAN.md#n29) 32Q25 14J32 53C29 · [N27](OBJECTS_08_HOLONOMY.md#n27) 53C29 53C10 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [MD16](OBJECTS_17_POLARIZED.md#md16) 14J42 14J35 14J10 · [MD17](OBJECTS_17_POLARIZED.md#md17) 14J32 14J35 14J10 · [MD11](OBJECTS_17_POLARIZED.md#md11) 14G35 14K10 · [NQ10](OBJECTS_19_DEFORMATIONS.md#nq10) 58B34 46L87 · [NQ28](OBJECTS_19_DEFORMATIONS.md#nq28) 58B34 46L87 58J42 19D55 · [SG11](CLASSIFIERS_02_HOLONOMY.md#sg11) 53C26 53C29 · [SG10](CLASSIFIERS_02_HOLONOMY.md#sg10) 53C10 53C29 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 53D10 53C25 53C50 14M35 14D22 14D23 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 53C29 53C26 14J32 22E15 14D23 14G35 58B34 | Not assessed |
| Q04-011 | 9 — $\mathrm U(3)$, odd-dimensional contact/homogeneous spaces — Higher varieties with explicit dimensions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G18](OBJECTS_05_HOMOGENEOUS.md#g18) 22F30 22E15 · [N06](OBJECTS_08_INTEGRABILITY.md#n06) 53D10 53D05 · [V04](OBJECTS_09_SINGULARITIES.md#v04) 14B05 14H20 · [Y01](OBJECTS_10_VARIETIES.md#y01) 14A10 14R05 · [Y21](OBJECTS_10_VARIETIES.md#y21) 14A10 14N05 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [FL11](CLASSIFIERS_04_PHYSICS.md#fl11) 22E15 53D10 22F30 14A15 | Not assessed |
| Q04-012 | 10 — Superstring target dimension, $\mathrm{AdS}_5\times S^5$, $\mathrm{Sp}(2)$ — Complex algebraic fivefolds under smooth complex realization | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V04](OBJECTS_09_SINGULARITIES.md#v04) 14B05 14H20 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [FL12](CLASSIFIERS_04_PHYSICS.md#fl12) 81T30 83E50 22E15 14A15 · [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) 81T35 83E05 81T60 | Not assessed |
| Q04-013 | 11 — M-theory spacetime — Higher gauge fields | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G12](OBJECTS_05_TENSORS.md#g12) 53C50 53B30 · [ST26](OBJECTS_15_GERBES.md#st26) 53C08 55R65 · [FL13](CLASSIFIERS_04_PHYSICS.md#fl13) 83E50 81T30 · [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) 83E50 81T33 | Not assessed |
| Q04-014 | 12 — Quaternionic projective space $\mathbb{HP}^3$ — Elliptic fibrations in F-theory (not literal 12D spacetime) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N29](OBJECTS_08_HERMITIAN.md#n29) 32Q25 14J32 53C29 · [N13](OBJECTS_08_HOLONOMY.md#n13) 53C26 53C29 · [FL14](CLASSIFIERS_04_PHYSICS.md#fl14) 53C35 22F30 14J27 81T30 | Not assessed |
| Q04-015 | 14 — Compact $G_2$ Lie group — Exceptional algebraic group | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [H01](DIMENSIONS.md) 22E15 22C05 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09) 53C10 53C29 · [FL15](CLASSIFIERS_04_EXCEPTIONAL.md#fl15) 22E15 17A75 20G41 | Not assessed |
| Q04-016 | 16 — Cayley/octonionic projective plane $\mathbb{OP}^2$ — Exceptional homogeneous varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W06](OBJECTS_11_FLAGS.md#w06) 14M17 14L30 · [FL16](CLASSIFIERS_04_EXCEPTIONAL.md#fl16) 53C35 17C40 14M17 20G41 | Not assessed |
| Q04-017 | 24 — Leech lattice ambient geometry — Niemeier lattices and associated moduli | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL17](CLASSIFIERS_04_EXCEPTIONAL.md#fl17) 11H31 11H06 11H55 11H56 · [SX36](SUPPLEMENTAL_08_COMPLEX.md#sx36) 11H56 11E41 11F55 14J28 | Not assessed |
| Q04-018 | 26 — Critical bosonic string target dimension — No universal arithmetic counterpart | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL18](CLASSIFIERS_04_PHYSICS.md#fl18) 81T30 | Not assessed |
| Q04-019 | 52, 78, 133, 248 — Compact $F_4,E_6,E_7,E_8$ Lie groups — Corresponding exceptional algebraic groups (dimension over base field) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [FL19](CLASSIFIERS_04_EXCEPTIONAL.md#fl19) 20G41 22E15 | Not assessed |
| Q04-020 | 196 — No distinguished model asserted — Original moduli ambient dimension placeholder: requires specific construction | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL20](CLASSIFIERS_04_GENERAL.md#fl20) 14D22 | Not assessed |
| Q04-021 | Arbitrary $n$ — Spheres $S^n$, tori $T^n$, Euclidean spaces, homogeneous spaces — Schemes, varieties, moduli and classifiers | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G18](OBJECTS_05_HOMOGENEOUS.md#g18) 22F30 22E15 · [V04](OBJECTS_09_SINGULARITIES.md#v04) 14B05 14H20 · [Y09](OBJECTS_10_SCHEMES.md#y09) 14A15 · [Y01](OBJECTS_10_VARIETIES.md#y01) 14A10 14R05 · [Y21](OBJECTS_10_VARIETIES.md#y21) 14A10 14N05 · [MD01](OBJECTS_17_FUNCTORS.md#md01) 14D22 14D23 · [MD23](OBJECTS_17_FUNCTORS.md#md23) 14D22 14D23 14L24 58D27 · [CL23](CLASSIFIERS_01_MODULI.md#cl23) 14D23 55R35 18F20 · [FL21](CLASSIFIERS_04_GENERAL.md#fl21) 58A05 22E15 22F30 14A15 13C15 14K10 14D23 | Not assessed |
| Q04-022 | Infinite — Hilbert, Banach, Fréchet, loop and mapping manifolds, field configurations — Genuinely infinite-dimensional moduli and ind-objects where justified | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY13](OBJECTS_21_LIMITS.md#dy13) 14M15 14H70 37K20 · [DY19](OBJECTS_21_LIMITS.md#dy19) 58B15 47A53 58B20 · [DY15](OBJECTS_21_LIMITS.md#dy15) 18A30 18C35 · [DY21](OBJECTS_21_LIMITS.md#dy21) 18A30 18A35 · [DY07](OBJECTS_21_MANIFOLDS.md#dy07) 46C05 58B20 · [DY08](OBJECTS_21_MANIFOLDS.md#dy08) 46E15 58B10 · [DY09](OBJECTS_21_MANIFOLDS.md#dy09) 46A04 46E10 58B10 · [DY17](OBJECTS_21_MANIFOLDS.md#dy17) 58B10 46T10 · [DY11](OBJECTS_21_MAPPINGS.md#dy11) 58D15 55P35 · [DY12](OBJECTS_21_MAPPINGS.md#dy12) 58D15 46T10 · [DY14](OBJECTS_21_MAPPINGS.md#dy14) 70S20 58D15 · [DY20](OBJECTS_21_MAPPINGS.md#dy20) 53C05 58D19 70S15 · [DY25](OBJECTS_21_MAPPINGS.md#dy25) 58D15 46T10 46E35 58B05 · [ZD15](CLASSIFIERS_03_RANKS.md#zd15) 46C05 46L30 · [FL22](CLASSIFIERS_04_GENERAL.md#fl22) 46C05 58B20 46E15 46A04 58D15 55P35 70S20 58D17 18A30 46M40 · [CL24](CLASSIFIERS_04_GENERAL.md#cl24) 58D27 58D17 14D23 14D15 | Not assessed |

Finalized: 0 / 22.

## Points and representations

[Elements, schemes and valuations](CLASSIFIERS_05_TESTS.md) · [Locales, topoi and descent](CLASSIFIERS_05_DESCENT.md) · [States, representations and coefficients](CLASSIFIERS_05_REPRESENTATIONS.md)

All 11 source rows have dedicated draft reviews. Each PR record identifies the test, how to compare answers and what information a specified passage loses. Preserve these distinctions when linking objects across lenses. For instance, PR12–PR14 track a state, a representation with or without its cyclic vector, and an algebraic module. PR16–PR17 distinguish a geometric point from a coefficient object and a categorical test. PR18 defines Hilbert C∗-modules with strong Morita equivalence, and PR19 five readings of the name noncommutative space.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q05-001 | Set; topological space — Element; element with neighborhoods | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K01](OBJECTS_01_SETS.md#k01) 18B05 03E20 · [P01](OBJECTS_02_SEPARATION.md#p01) 54A05 18F60 · [PR01](CLASSIFIERS_05_TESTS.md#pr01) 03E20 · [PR02](CLASSIFIERS_05_TESTS.md#pr02) 54A05 | Not assessed |
| Q05-002 | Scheme — Prime ideal, or functorial point | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y09](OBJECTS_10_SCHEMES.md#y09) 14A15 · [Y18](OBJECTS_10_SCHEMES.md#y18) 14A15 13B30 · [U10](OBJECTS_12_POINTS.md#u10) 14A15 14F20 · [U14](OBJECTS_12_POINTS.md#u14) 14A15 13B30 · [U15](OBJECTS_12_POINTS.md#u15) 14A15 13C15 · [U18](OBJECTS_12_POINTS.md#u18) 14G15 14A15 · [PR03](CLASSIFIERS_05_TESTS.md#pr03) 14A15 · [PR04](CLASSIFIERS_05_TESTS.md#pr04) 14A15 18A25 | Not assessed |
| Q05-003 | Berkovich space; adic space — Multiplicative seminorm; continuous valuation class | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z14](OBJECTS_13_AFFINOIDS.md#z14) 14G22 46S10 · [Z03](OBJECTS_13_AFFINOIDS.md#z03) 14G22 12J25 · [Z05](OBJECTS_13_AFFINOIDS.md#z05) 14G22 12J25 · [Z21](OBJECTS_13_AFFINOIDS.md#z21) 14G22 46J05 13A18 · [DG12](OBJECTS_14_TROPICAL.md#dg12) 14T20 14G22 · [DC12](OBJECTS_16_ANALYTIC.md#dc12) 18F10 14G22 18N60 · [PR05](CLASSIFIERS_05_TESTS.md#pr05) 14G22 12J25 · [PR06](CLASSIFIERS_05_TESTS.md#pr06) 14G22 12J25 | Not assessed |
| Q05-004 | Locale — Frame; points may not suffice | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P21](OBJECTS_02_LOCALES.md#p21) 18F70 06D22 · [P22](OBJECTS_02_LOCALES.md#p22) 06D22 18F70 · [ST16](OBJECTS_15_TOPOI.md#st16) 18F10 18B25 · [PR07](CLASSIFIERS_05_DESCENT.md#pr07) 06D22 | Not assessed |
| Q05-005 | Topos — Geometric morphism from a point topos, where available | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [ST16](OBJECTS_15_TOPOI.md#st16) 18F10 18B25 · [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [PR08](CLASSIFIERS_05_DESCENT.md#pr08) 18F10 18B25 | Not assessed |
| Q05-006 | Groupoid; stack — Object and invertible arrows; test-space objects with descent and automorphisms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [V06](OBJECTS_09_QUOTIENTS.md#v06) 57R18 54B15 · [Z09](OBJECTS_13_DESCENT.md#z09) 14D23 18F20 · [Z10](OBJECTS_13_DESCENT.md#z10) 14G45 14D23 · [DG15](OBJECTS_14_CONES.md#dg15) 14A21 14D23 14M25 · [DG05](OBJECTS_14_LOG.md#dg05) 14A21 14D23 · [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [ST14](OBJECTS_15_GERBES.md#st14) 18F20 14F20 · [ST01](OBJECTS_15_GROUPOIDS.md#st01) 18B40 55U10 · [MD01](OBJECTS_17_FUNCTORS.md#md01) 14D22 14D23 · [CL16](CLASSIFIERS_01_MODULI.md#cl16) 14D23 18F20 · [PR09](CLASSIFIERS_05_DESCENT.md#pr09) 18B40 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| Q05-007 | Higher stack — Objects with higher morphisms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST13](OBJECTS_15_GERBES.md#st13) 18N60 55P20 55N30 · [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [DC02](OBJECTS_16_DERIVED.md#dc02) 14A30 18N60 · [PR11](CLASSIFIERS_05_DESCENT.md#pr11) 18N60 55P20 | Not assessed |
| Q05-008 | Noncommutative space — States, representations, modules (framework dependent) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ01](OBJECTS_19_CATEGORIES.md#nq01) 14A22 16E45 · [OS02](OBJECTS_20_ALGEBRAS.md#os02) 46L35 46L05 · [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [PR12](CLASSIFIERS_05_REPRESENTATIONS.md#pr12) 46L30 · [PR13](CLASSIFIERS_05_REPRESENTATIONS.md#pr13) 46L05 46L30 · [PR14](CLASSIFIERS_05_REPRESENTATIONS.md#pr14) 16D90 16D10 · [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18) 46L08 46L05 16D90 · [PR19](CLASSIFIERS_05_REPRESENTATIONS.md#pr19) 46L85 58B34 46L10 14A22 | Not assessed |
| Q05-009 | Continuous geometry — Lattice elements with dimension | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [K21](OBJECTS_01_ORDER.md#k21) 06C20 46L10 · [OS12](OBJECTS_20_FACTORS.md#os12) 46L36 46L10 · [MA21](OBJECTS_22_GAUSSIAN.md#ma21) 06C05 06C20 15A03 · [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [ZD22](CLASSIFIERS_03_RANKS.md#zd22) 06C20 15A03 · [PR15](CLASSIFIERS_05_REPRESENTATIONS.md#pr15) 06C20 46L10 | Not assessed |
| Q05-010 | Motivic geometry — Cohomological coefficient objects, not literally points | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC17](OBJECTS_16_ANALYTIC.md#dc17) 14F42 14C15 18G80 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 · [MA03](OBJECTS_22_MOTIVES.md#ma03) 14C15 19E15 · [MA11](OBJECTS_22_MOTIVES.md#ma11) 14F42 19E15 18G80 · [MA04](OBJECTS_22_MOTIVES.md#ma04) 14F42 55P42 · [MA05](OBJECTS_22_MOTIVES.md#ma05) 14F42 18F10 18G80 · [MA27](OBJECTS_22_MOTIVES.md#ma27) 14F42 55P42 14F08 19E15 · [MA28](OBJECTS_22_MOTIVES.md#ma28) 14F42 18M25 14C30 14C15 · [PR16](CLASSIFIERS_05_REPRESENTATIONS.md#pr16) 14F42 14C15 | Not assessed |
| Q05-011 | Gestalt — Categorified geometry associated to suitable coefficient formalisms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC11](OBJECTS_16_OPERATIONS.md#dc11) 18N65 18M05 · [DC19](OBJECTS_16_OPERATIONS.md#dc19) 14F42 18N65 14C15 · [PR17](CLASSIFIERS_05_REPRESENTATIONS.md#pr17) 18N65 18M05 | Not assessed |

Finalized: 0 / 11.

## Langlands components

[Arithmetic curves and towers](CLASSIFIERS_06_ARITHMETIC.md) · [Hecke geometry and spectral moduli](CLASSIFIERS_06_GEOMETRY.md) · [Eigenvalues and trace comparisons](CLASSIFIERS_06_SPECTRAL.md) · [Realizations and the absolute proposal](CLASSIFIERS_06_REALIZATIONS.md)

All 21 rows have dedicated draft reviews. Q06-019 separates periods (LC19) from regulators (LC20). Each comparison carries a status for its stated setting. A theorem about one comparison does not settle the larger program.

For the Hecke action follow [the bundle stack](CLASSIFIERS_06_GEOMETRY.md#lc09) through [the modification correspondence](CLASSIFIERS_06_GEOMETRY.md#lc08) using [Satake coefficients](CLASSIFIERS_06_GEOMETRY.md#lc07). For the proposed absolute comparison, [LC22](CLASSIFIERS_06_REALIZATIONS.md#lc22) tests whether prime-orbit transport can distinguish two rank-one Artin coefficients. The required localization functor remains open.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q06-001 | Global function-field shtukas — Drinfeld--Lafforgue geometry and global correspondences over function fields | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AM10](OBJECTS_18_SHTUKAS.md#am10) 11G09 14G15 14D23 · [MA06](OBJECTS_22_SHTUKAS.md#ma06) 11G09 14G15 14D23 · [CL15](CLASSIFIERS_01_SHTUKAS.md#cl15) 11G09 14G15 14D23 · [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) 11G09 14G15 11F70 | Not assessed |
| Q06-002 | Local $p$-adic shtukas — Local Frobenius modifications | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z20](OBJECTS_13_CURVES.md#z20) 14G45 14F30 · [AM16](OBJECTS_18_SHTUKAS.md#am16) 14G45 14L05 · [MA17](OBJECTS_22_SHTUKAS.md#ma17) 14G45 14F30 · [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21) 14G45 14L05 14D20 · [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) 14G45 14L05 | Not assessed |
| Q06-003 | Shimura varieties/towers — Arithmetic cohomology and automorphic realization | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD11](OBJECTS_17_POLARIZED.md#md11) 14G35 14K10 · [AM06](OBJECTS_18_SHIMURA.md#am06) 14G35 11G18 · [AM11](OBJECTS_18_SHIMURA.md#am11) 14G35 22E55 · [AM17](OBJECTS_18_SHIMURA.md#am17) 14G45 14G35 · [LC03](CLASSIFIERS_06_ARITHMETIC.md#lc03) 14G35 11G18 | Not assessed |
| Q06-004 | Rapoport--Zink spaces — Local deformation and uniformization | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AM07](OBJECTS_18_LOCAL.md#am07) 14L05 14D15 14G20 · [AM12](OBJECTS_18_LOCAL.md#am12) 14L05 14D15 14G20 · [LC04](CLASSIFIERS_06_ARITHMETIC.md#lc04) 14L05 14D15 14G20 | Not assessed |
| Q06-005 | Fargues--Fontaine curve — Geometric base for local theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z12](OBJECTS_13_CURVES.md#z12) 14G45 14H60 · [Z17](OBJECTS_13_CURVES.md#z17) 14G45 14G22 · [AM13](OBJECTS_18_HECKE.md#am13) 14G45 14D20 · [LC05](CLASSIFIERS_06_ARITHMETIC.md#lc05) 14G45 14H60 | Not assessed |
| Q06-006 | Affine Grassmannian — Parameterizes $G$-bundle modifications | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W17](OBJECTS_11_DUALITY.md#w17) 14D24 20G05 32S60 · [Z18](OBJECTS_13_CURVES.md#z18) 14H60 14G45 14D20 · [AM08](OBJECTS_18_HECKE.md#am08) 14M15 14D24 · [AM13](OBJECTS_18_HECKE.md#am13) 14G45 14D20 · [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21) 14G45 14L05 14D20 · [LC06](CLASSIFIERS_06_GEOMETRY.md#lc06) 14M15 14D24 | Not assessed |
| Q06-007 | Geometric Satake — Hecke geometry and dual-group representations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W17](OBJECTS_11_DUALITY.md#w17) 14D24 20G05 32S60 · [LC07](CLASSIFIERS_06_GEOMETRY.md#lc07) 14D24 20G05 32S60 | Not assessed |
| Q06-008 | Hecke stacks — Geometric correspondences between bundles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z18](OBJECTS_13_CURVES.md#z18) 14H60 14G45 14D20 · [AM09](OBJECTS_18_HECKE.md#am09) 14D24 14H60 14D23 · [LC08](CLASSIFIERS_06_GEOMETRY.md#lc08) 14D23 14D24 | Not assessed |
| Q06-009 | $\operatorname{Bun}_G$ — Automorphic moduli geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B04](DIMENSIONS.md) 14D20 14D23 · [Z19](OBJECTS_13_DESCENT.md#z19) 14D20 14G45 14D23 · [ST22](OBJECTS_15_ALGEBRAIC.md#st22) 14D20 14H60 · [MD12](OBJECTS_17_CURVES.md#md12) 14D20 14H60 14D23 · [AM09](OBJECTS_18_HECKE.md#am09) 14D24 14H60 14D23 · [LC09](CLASSIFIERS_06_GEOMETRY.md#lc09) 14D20 14D23 14D24 | Not assessed |
| Q06-010 | $\operatorname{LocSys}_{\check G}$ — Derived spectral moduli geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD19](OBJECTS_17_SYSTEMS.md#md19) 14D24 14F10 14A30 · [LC10](CLASSIFIERS_06_GEOMETRY.md#lc10) 14D24 14A30 14F10 | Not assessed |
| Q06-011 | Hitchin fibration — Integrable system and duality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD14](OBJECTS_17_GAUGE.md#md14) 14H70 37J35 53D30 · [MD22](OBJECTS_17_GAUGE.md#md22) 14H60 14H70 14K30 · [CL13](CLASSIFIERS_01_COEFFICIENTS.md#cl13) 14H60 14D20 14D23 · [CL22](CLASSIFIERS_01_COEFFICIENTS.md#cl22) 14D22 14H60 14H70 · [LC11](CLASSIFIERS_06_GEOMETRY.md#lc11) 14H70 14H60 | Not assessed |
| Q06-012 | Character varieties — Monodromy and representation geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD06](OBJECTS_17_GAUGE.md#md06) 14H60 14D20 53C07 · [MD05](OBJECTS_17_SYSTEMS.md#md05) 14D20 14L30 · [MD18](OBJECTS_17_SYSTEMS.md#md18) 14M35 14L24 14D22 · [MD13](OBJECTS_17_SYSTEMS.md#md13) 14D23 14F35 · [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) 14H30 14D23 57M05 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 14D22 · [LC12](CLASSIFIERS_06_GEOMETRY.md#lc12) 14M35 14H30 14D20 | Not assessed |
| Q06-013 | Eigenvarieties — $p$-adic automorphic eigensystem families | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC13](CLASSIFIERS_06_SPECTRAL.md#lc13) 11F85 14G22 | Not assessed |
| Q06-014 | Galois deformation spaces — Families of arithmetic representations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC14](CLASSIFIERS_06_SPECTRAL.md#lc14) 11F80 14D15 | Not assessed |
| Q06-015 | $L$-parameter stacks — Local spectral parameters | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC15](CLASSIFIERS_06_SPECTRAL.md#lc15) 11S37 22E50 14D24 | Not assessed |
| Q06-016 | Endoscopy — Transfer between groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC16](CLASSIFIERS_06_SPECTRAL.md#lc16) 22E50 11F70 | Not assessed |
| Q06-017 | Trace formulas — Spectral/geometric comparison | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC17](CLASSIFIERS_06_SPECTRAL.md#lc17) 11F72 22E40 | Not assessed |
| Q06-018 | $p$-adic $L$-functions — Arithmetic interpolation | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC18](CLASSIFIERS_06_REALIZATIONS.md#lc18) 11R42 11R23 | Not assessed |
| Q06-019 | Periods and regulators — Motivic realizations and special values | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [LC19](CLASSIFIERS_06_REALIZATIONS.md#lc19) 14F40 14C15 · [LC20](CLASSIFIERS_06_REALIZATIONS.md#lc20) 11R27 11R42 19F27 | Not assessed |
| Q06-020 | Prismatic cohomology — Integral $p$-adic realizations and Frobenius | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC21](CLASSIFIERS_06_REALIZATIONS.md#lc21) 14F30 14G45 | Not assessed |
| Q06-021 | Absolute shtukas — Conjectural synthesis | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A12](ARITHMETIC.md) 14G25 14C15 · [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA07](OBJECTS_22_SHTUKAS.md#ma07) 14G25 14C15 14F30 · [LC22](CLASSIFIERS_06_REALIZATIONS.md#lc22) 14G25 14C15 14F30 | Not assessed |

Finalized: 0 / 21.

## Langlands incarnations

[Arithmetic](CLASSIFIERS_07_ARITHMETIC.md) · [Local, global and analytic geometry](CLASSIFIERS_07_GEOMETRIC.md) · [Quantum, physical and absolute comparisons](CLASSIFIERS_07_DUALITIES.md)

Use the incarnation lens to select a base, a pair of mathematical objects or categories, and the comparison between them. Keep the dimension convention and realization independently selectable. For example, a Hecke modification can define a functor in LI06 or an integral operator in LI07. The hypotheses that make the latter compact belong to LI07.

All ten source rows have dedicated draft reviews. The eight theorem labels apply only to the stated examples. Q07-008 separates the local theorem (LI08) from the global conjectural formulation (LI09). LI10 records a physical prediction and LI11 a proposed absolute geometry.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q07-001 | Abelian arithmetic — Number fields — Class field theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA15](OBJECTS_22_SITES.md#ma15) 11R56 11R37 · [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) 11R37 11R56 | Not assessed |
| Q07-002 | Global arithmetic — Number fields — Automorphic and Galois representations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U12](OBJECTS_12_FIELDS.md#u12) 14G25 11R56 · [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) 11R37 11R56 · [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 · [SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07) 11F25 11F37 11F66 · [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) 22E55 11F70 11F72 · [SC11](CLASSIFIERS_10_AUTOMORPHIC.md#sc11) 11F66 11F70 20G05 · [SX13](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx13) 11F66 11F11 · [SX14](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx14) 11F33 11F80 | Not assessed |
| Q07-003 | Global function-field — Curves over finite fields — Drinfeld--Lafforgue shtukas | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y02](OBJECTS_10_VARIETIES.md#y02) 14H05 14H10 · [AM10](OBJECTS_18_SHTUKAS.md#am10) 11G09 14G15 14D23 · [AM15](OBJECTS_18_SHTUKAS.md#am15) 11G09 14G15 · [MA06](OBJECTS_22_SHTUKAS.md#ma06) 11G09 14G15 14D23 · [MA13](OBJECTS_22_SHTUKAS.md#ma13) 11G09 14G15 · [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) 11G09 14G15 11F70 · [LI03](CLASSIFIERS_07_ARITHMETIC.md#li03) 11G09 11F70 11R58 | Not assessed |
| Q07-004 | Local arithmetic — Non-Archimedean local fields — Local Langlands correspondence | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U13](OBJECTS_12_FIELDS.md#u13) 12J25 14G20 · [LC15](CLASSIFIERS_06_SPECTRAL.md#lc15) 11S37 22E50 14D24 · [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) 11S37 22E50 | Not assessed |
| Q07-005 | Local geometric — Fargues--Fontaine curve — Fargues--Scholze program | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z12](OBJECTS_13_CURVES.md#z12) 14G45 14H60 · [Z17](OBJECTS_13_CURVES.md#z17) 14G45 14G22 · [Z19](OBJECTS_13_DESCENT.md#z19) 14D20 14G45 14D23 · [AM16](OBJECTS_18_SHTUKAS.md#am16) 14G45 14L05 · [MA17](OBJECTS_22_SHTUKAS.md#ma17) 14G45 14F30 · [LC05](CLASSIFIERS_06_ARITHMETIC.md#lc05) 14G45 14H60 · [LI05](CLASSIFIERS_07_GEOMETRIC.md#li05) 14G45 14D24 11S37 | Not assessed |
| Q07-006 | Global geometric — Smooth algebraic curves — Bundle stacks and local systems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y02](OBJECTS_10_VARIETIES.md#y02) 14H05 14H10 · [ST22](OBJECTS_15_ALGEBRAIC.md#st22) 14D20 14H60 · [MD12](OBJECTS_17_CURVES.md#md12) 14D20 14H60 14D23 · [MD13](OBJECTS_17_SYSTEMS.md#md13) 14D23 14F35 · [MD19](OBJECTS_17_SYSTEMS.md#md19) 14D24 14F10 14A30 · [MD20](OBJECTS_17_SYSTEMS.md#md20) 14F20 14F35 · [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) 14H30 14D23 57M05 · [CL18](CLASSIFIERS_01_COEFFICIENTS.md#cl18) 14D20 14F10 53C05 · [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19) 14F35 14F20 · [LC09](CLASSIFIERS_06_GEOMETRY.md#lc09) 14D20 14D23 14D24 · [LC10](CLASSIFIERS_06_GEOMETRY.md#lc10) 14D24 14A30 14F10 · [LI06](CLASSIFIERS_07_GEOMETRIC.md#li06) 14D24 14F10 14A30 | Not assessed |
| Q07-007 | Analytic geometric — Curves over local fields — Hecke operators and spectral theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y02](OBJECTS_10_VARIETIES.md#y02) 14H05 14H10 · [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) 11S37 22E50 · [LI07](CLASSIFIERS_07_GEOMETRIC.md#li07) 22E57 47B07 | Not assessed |
| Q07-008 | Quantum geometric — Deformed coefficient categories — Quantum geometric Langlands | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI08](CLASSIFIERS_07_DUALITIES.md#li08) 22E57 17B67 14D24 · [LI09](CLASSIFIERS_07_DUALITIES.md#li09) 14D24 14F10 22E57 | Not assessed |
| Q07-009 | Physical — Gauge theories — Electric-magnetic duality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI10](CLASSIFIERS_07_DUALITIES.md#li10) 81T13 81T45 81T60 · [PH09](CLASSIFIERS_08_CLASSICAL.md#ph09) 70S15 53C07 · [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) 81T13 81T60 81T35 | Not assessed |
| Q07-010 | Absolute — Speculative absolute arithmetic geometry — Shtukas over $\operatorname{Spec}\mathbb Z$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA07](OBJECTS_22_SHTUKAS.md#ma07) 14G25 14C15 14F30 · [LC22](CLASSIFIERS_06_REALIZATIONS.md#lc22) 14G25 14C15 14F30 · [LI11](CLASSIFIERS_07_DUALITIES.md#li11) 14G25 14C15 14F30 | Not assessed |

Finalized: 0 / 10.

## Physics theories and structures

[Classical mechanics and spacetime](CLASSIFIERS_08_CLASSICAL.md) · [Quantum states and fields](CLASSIFIERS_08_QUANTUM.md) · [Strings and gravity](CLASSIFIERS_08_GRAVITY.md) · [Mathematical dualities](CLASSIFIERS_08_DUALITIES.md) · [Mirror symmetry and physical correspondences](CLASSIFIERS_08_CORRESPONDENCES.md)

All 34 rows have dedicated draft reviews. PH01–PH20 describe theories and PH21–PH34 describe bridges. PH35–PH40 separate Poisson dynamics, factorization observables, conformal nets, BFSS, spectral geometry and three-dimensional state sums from other models on the same source rows. The Range lines of PH12, PH16, PH18, PH19, PH39 and PH40 say which frameworks are in use for each theory and which of them have no complete definition.

The scope label belongs to the particular assertion. For example, [PH20](CLASSIFIERS_08_GRAVITY.md#ph20) constructs a conformal boundary, while [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) examines the proposed dictionary between theories. Keep both distinct from compactification and use [Q03](#dimension-conventions) to identify what each dimension measures.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q08-001 | Newtonian mechanics — Configuration spaces, tangent bundles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L19](OBJECTS_04_BUNDLES.md#l19) 58A32 57R22 · [PH01](CLASSIFIERS_08_CLASSICAL.md#ph01) 70G10 70H03 | Not assessed |
| Q08-002 | Hamiltonian mechanics — Cotangent bundles, symplectic and Poisson manifolds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L20](OBJECTS_04_BUNDLES.md#l20) 58A32 53D05 · [N05](OBJECTS_08_INTEGRABILITY.md#n05) 53D05 53D17 · [N17](OBJECTS_08_POISSON.md#n17) 53D17 17B63 · [PH02](CLASSIFIERS_08_CLASSICAL.md#ph02) 70H05 53D05 · [PH35](CLASSIFIERS_08_CLASSICAL.md#ph35) 53D17 70H05 | Not assessed |
| Q08-003 | Classical field theory — Jet bundles, covariant phase spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY14](OBJECTS_21_MAPPINGS.md#dy14) 70S20 58D15 · [PH03](CLASSIFIERS_08_CLASSICAL.md#ph03) 70S05 58A20 | Not assessed |
| Q08-004 | Thermodynamics — Contact geometry, convex spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J09](OBJECTS_07_CONVEX.md#j09) 52A20 · [J16](OBJECTS_07_CONVEX.md#j16) 52A01 08C15 18C15 · [N06](OBJECTS_08_INTEGRABILITY.md#n06) 53D10 53D05 · [PH04](CLASSIFIERS_08_CLASSICAL.md#ph04) 80A10 53D10 | Not assessed |
| Q08-005 | Statistical mechanics — Probability spaces, Gibbs states, information geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I07](OBJECTS_06_INFORMATION.md#i07) 62B11 62B10 · [I09](OBJECTS_06_INFORMATION.md#i09) 53B12 62B11 · [I01](OBJECTS_06_MEASURES.md#i01) 28A12 60A10 · [I12](OBJECTS_06_STATES.md#i12) 82B05 94A17 · [I14](OBJECTS_06_STATES.md#i14) 82B10 46L55 · [PH05](CLASSIFIERS_08_CLASSICAL.md#ph05) 82B05 62B11 | Not assessed |
| Q08-006 | Special relativity — Minkowski spacetime, Lorentz groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G12](OBJECTS_05_TENSORS.md#g12) 53C50 53B30 · [SG03](CLASSIFIERS_02_FRAMES.md#sg03) 53B30 53C50 53C10 · [PH06](CLASSIFIERS_08_CLASSICAL.md#ph06) 83A05 22E43 53B30 | Not assessed |
| Q08-007 | General relativity — Lorentzian manifolds, spin structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G11](OBJECTS_05_TENSORS.md#g11) 53B30 53C50 · [G12](OBJECTS_05_TENSORS.md#g12) 53C50 53B30 · [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05) 55R37 57R15 55R40 · [PH07](CLASSIFIERS_08_CLASSICAL.md#ph07) 83C05 53C27 | Not assessed |
| Q08-008 | Electromagnetism — $U(1)$-bundles, connections | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L18](OBJECTS_04_BUNDLES.md#l18) 55R10 55R35 · [L22](OBJECTS_04_BUNDLES.md#l22) 53C05 53C07 · [DY20](OBJECTS_21_MAPPINGS.md#dy20) 53C05 58D19 70S15 · [PH08](CLASSIFIERS_08_CLASSICAL.md#ph08) 78A25 53C05 | Not assessed |
| Q08-009 | Yang--Mills — Principal bundles, gauge orbit stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L18](OBJECTS_04_BUNDLES.md#l18) 55R10 55R35 · [L22](OBJECTS_04_BUNDLES.md#l22) 53C05 53C07 · [MD21](OBJECTS_17_GAUGE.md#md21) 53C07 58E15 14D21 · [DY20](OBJECTS_21_MAPPINGS.md#dy20) 53C05 58D19 70S15 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 81T13 · [PH09](CLASSIFIERS_08_CLASSICAL.md#ph09) 70S15 53C07 | Not assessed |
| Q08-010 | Quantum mechanics — Hilbert and projective Hilbert spaces, operator algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ03](OBJECTS_19_DYNAMICS.md#nq03) 82B10 46L06 46L55 · [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [OS04](OBJECTS_20_FACTORS.md#os04) 46L10 46L36 · [ZD15](CLASSIFIERS_03_RANKS.md#zd15) 46C05 46L30 · [PH10](CLASSIFIERS_08_QUANTUM.md#ph10) 81P16 81R15 | Not assessed |
| Q08-011 | Quantum information — Density-operator spaces, tensor categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I11](OBJECTS_06_STATES.md#i11) 81P16 46L30 · [PH11](CLASSIFIERS_08_QUANTUM.md#ph11) 81P45 81P47 81P16 18M40 | Not assessed |
| Q08-012 | Quantum field theory — Operator algebra nets, configuration spaces, factorization algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY14](OBJECTS_21_MAPPINGS.md#dy14) 70S20 58D15 · [PH12](CLASSIFIERS_08_QUANTUM.md#ph12) 81T05 46L05 · [PH36](CLASSIFIERS_08_QUANTUM.md#ph36) 81T05 18M05 | Not assessed |
| Q08-013 | Conformal field theory — Riemann surfaces, vertex operator algebras, conformal nets, modular tensor categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N03](OBJECTS_08_INTEGRABILITY.md#n03) 30F10 53C18 · [PH13](CLASSIFIERS_08_QUANTUM.md#ph13) 81T40 17B69 18M20 · [PH37](CLASSIFIERS_08_QUANTUM.md#ph37) 81T40 81T05 | Not assessed |
| Q08-014 | Topological field theory — Bordism categories, higher categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH14](CLASSIFIERS_08_QUANTUM.md#ph14) 81T45 57R56 | Not assessed |
| Q08-015 | BV quantization — Derived spaces, shifted symplectic structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 · [DC02](OBJECTS_16_DERIVED.md#dc02) 14A30 18N60 · [DC05](OBJECTS_16_DERIVED.md#dc05) 14A30 53D05 · [DC16](OBJECTS_16_DERIVED.md#dc16) 14A30 53D05 · [PH15](CLASSIFIERS_08_QUANTUM.md#ph15) 81T70 14A30 | Not assessed |
| Q08-016 | String theory — Worldsheet, target spaces, moduli of curves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD07](OBJECTS_17_CURVES.md#md07) 14H10 14D23 · [FL12](CLASSIFIERS_04_PHYSICS.md#fl12) 81T30 · [FL18](CLASSIFIERS_04_PHYSICS.md#fl18) 81T30 · [PH16](CLASSIFIERS_08_GRAVITY.md#ph16) 81T30 14H10 | Not assessed |
| Q08-017 | Mirror symmetry — Symplectic and algebraic geometry, Fukaya categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N05](OBJECTS_08_INTEGRABILITY.md#n05) 53D05 53D17 · [Y09](OBJECTS_10_SCHEMES.md#y09) 14A15 · [PH30](CLASSIFIERS_08_CORRESPONDENCES.md#ph30) 53D37 14J33 18G70 · [PH17](CLASSIFIERS_08_GRAVITY.md#ph17) 53D37 18G70 | Not assessed |
| Q08-018 | M-theory — 11-dimensional Lorentzian geometry, higher gauge fields | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G11](OBJECTS_05_TENSORS.md#g11) 53B30 53C50 · [G12](OBJECTS_05_TENSORS.md#g12) 53C50 53B30 · [N25](OBJECTS_08_GENERALIZED.md#n25) 53D18 83E50 · [ST26](OBJECTS_15_GERBES.md#st26) 53C08 55R65 · [FL13](CLASSIFIERS_04_PHYSICS.md#fl13) 83E50 · [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) 83E50 81T33 · [PH38](CLASSIFIERS_08_GRAVITY.md#ph38) 81T32 83E50 | Not assessed |
| Q08-019 | Quantum gravity — Model-dependent noncommutative, discrete and categorical geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH19](CLASSIFIERS_08_GRAVITY.md#ph19) 83C45 06A06 · [PH39](CLASSIFIERS_08_GRAVITY.md#ph39) 83C65 58B34 · [PH40](CLASSIFIERS_08_GRAVITY.md#ph40) 57K16 81T45 | Not assessed |
| Q08-020 | Holography — Bulk geometry, boundary theories, operator algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 · [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [OS04](OBJECTS_20_FACTORS.md#os04) 46L10 46L36 · [PH20](CLASSIFIERS_08_GRAVITY.md#ph20) 83E05 81T35 | Not assessed |
| Q08-021 | Position--momentum Fourier — Representations in position and momentum | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH21](CLASSIFIERS_08_DUALITIES.md#ph21) 42B10 81S05 | Not assessed |
| Q08-022 | Pontryagin — Locally compact abelian groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH22](CLASSIFIERS_08_DUALITIES.md#ph22) 43A40 22B05 | Not assessed |
| Q08-023 | Gelfand — Commutative algebras and suitable spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [F02](FOUNDATIONS.md) 46L05 · [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [PH23](CLASSIFIERS_08_DUALITIES.md#ph23) 46L05 46J10 | Not assessed |
| Q08-024 | Poincaré — Homology and cohomology with orientation hypotheses | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH24](CLASSIFIERS_08_DUALITIES.md#ph24) 55M05 55N10 55N45 | Not assessed |
| Q08-025 | Serre — Algebraic/complex cohomology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH25](CLASSIFIERS_08_DUALITIES.md#ph25) 14F06 14F08 | Not assessed |
| Q08-026 | Verdier — Sheaf categories | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH26](CLASSIFIERS_08_DUALITIES.md#ph26) 55N30 18F20 | Not assessed |
| Q08-027 | Tannakian — Tensor category and affine group scheme | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W11](OBJECTS_11_DUALITY.md#w11) 18M25 20G05 · [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) 18M25 14L15 | Not assessed |
| Q08-028 | Hodge theory — Forms, topology and harmonic analysis | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z11](OBJECTS_13_PERIODS.md#z11) 32G20 14D07 · [PH28](CLASSIFIERS_08_DUALITIES.md#ph28) 58A14 58A12 | Not assessed |
| Q08-029 | Koszul — Related algebraic/categorical structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH29](CLASSIFIERS_08_DUALITIES.md#ph29) 16S37 18G15 | Not assessed |
| Q08-030 | Mirror symmetry — Symplectic and complex algebraic geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH30](CLASSIFIERS_08_CORRESPONDENCES.md#ph30) 53D37 14J33 18G70 | Not assessed |
| Q08-031 | T-duality — Related string backgrounds | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH31](CLASSIFIERS_08_CORRESPONDENCES.md#ph31) 81T30 81T33 | Not assessed |
| Q08-032 | S-duality — Strong/weak coupling regimes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI10](CLASSIFIERS_07_DUALITIES.md#li10) 81T13 81T45 81T60 · [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) 81T13 81T60 81T35 | Not assessed |
| Q08-033 | AdS/CFT — Bulk gravity and boundary conformal theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 · [FL12](CLASSIFIERS_04_PHYSICS.md#fl12) 83E50 · [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) 81T35 83E05 81T60 | Not assessed |
| Q08-034 | Langlands duality — Reductive groups and dual root data | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W12](OBJECTS_11_DUALITY.md#w12) 20G07 11F70 · [PH34](CLASSIFIERS_08_CORRESPONDENCES.md#ph34) 20G07 17B22 14D24 | Not assessed |

Finalized: 0 / 34.

## Factor types

[Semifinite factors](CLASSIFIERS_09_SEMIFINITE.md) · [Modular invariants and arithmetic](CLASSIFIERS_09_MODULAR.md) · [Crossed products and gravity](CLASSIFIERS_09_GRAVITY.md)

FT01–FT07 separate the seven types in the four source rows. First fix the representation and check the center. Test for minimal projections, finite projections and a finite unit. For type III use the modular invariant and the flow of weights. Factor type, projection trace and geometric dimension are independently selectable.

FT08 records the continuous-core theorem. FT09–FT11 apply the distinctions to an observer algebra, asymptotic energy and generalized entropy in specific gravity models. They rest on SX70 for the static patch of de Sitter space and closed universes, on SX71 for the energy at infinity and on SX72 for the entropy of stationary black holes. The arithmetic comparison in FT05–FT07 distinguishes the modular period from prime-orbit transport. All 41 supplemental X09 rows now have draft links.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q09-001 | $\mathrm I_n,\mathrm I_\infty$ — Minimal projections; $B(\mathcal H)$ with usual trace | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS04](OBJECTS_20_FACTORS.md#os04) 46L10 46L36 · [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [FT01](CLASSIFIERS_09_SEMIFINITE.md#ft01) 46L36 46L10 · [FT02](CLASSIFIERS_09_SEMIFINITE.md#ft02) 46L36 46L10 | Not assessed |
| Q09-002 | $\mathrm{II}_1$ — No minimal projections; normalized finite faithful trace | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [FT09](CLASSIFIERS_09_GRAVITY.md#ft09) 46L60 81T20 83F05 · [FT03](CLASSIFIERS_09_SEMIFINITE.md#ft03) 46L36 46L10 06C20 | Not assessed |
| Q09-003 | $\mathrm{II}_\infty$ — No minimal projections; faithful normal semifinite trace with infinite unit trace | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FT08](CLASSIFIERS_09_GRAVITY.md#ft08) 46L55 46L36 · [FT10](CLASSIFIERS_09_GRAVITY.md#ft10) 83C40 81T35 46L60 · [FT11](CLASSIFIERS_09_GRAVITY.md#ft11) 83C57 83C47 46L60 · [FT04](CLASSIFIERS_09_SEMIFINITE.md#ft04) 46L36 46L10 46L06 | Not assessed |
| Q09-004 | $\mathrm{III}_0,\mathrm{III}_\lambda,\mathrm{III}_1$ — No nonzero normal semifinite trace; type subdivision by modular invariants, $0<\lambda<1$ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS14](OBJECTS_20_FACTORS.md#os14) 46L36 46L10 · [ZD11](CLASSIFIERS_03_RANKS.md#zd11) 46L10 46L08 06C20 · [FT05](CLASSIFIERS_09_MODULAR.md#ft05) 46L36 46L55 11R58 · [FT06](CLASSIFIERS_09_MODULAR.md#ft06) 46L36 46L55 11R58 · [FT07](CLASSIFIERS_09_MODULAR.md#ft07) 46L36 46L55 11M55 | Not assessed |

Finalized: 0 / 4.

## Spectral comparisons

[Scaling and explicit formulas](CLASSIFIERS_10_SCALING.md) · [Modular and adelic spectra](CLASSIFIERS_10_AUTOMORPHIC.md) · [Analytic geometric Langlands](CLASSIFIERS_10_GEOMETRIC.md)

All four source rows have dedicated draft reviews. Select the space, coefficient system, operator, domain and normalization before comparing spectra. SC01–SC05 distinguish continuous dilation, periodic modes, absorption in a weighted quotient, possible resonances and arithmetic distributions. SC06–SC11 separate Laplace eigenvalues, Hecke eigenvalues and local factors. SC12–SC14 compare integral, differential and difference operators in specified models. SC15 treats GL₁ with its Hecke characters and explicit formulas. SX50 to SX52 state the spectral theorem with the parts of a spectrum, Stone's theorem and the Hamiltonian xp.

Compare [SC05](CLASSIFIERS_10_SCALING.md#sc05) with [SC08](CLASSIFIERS_10_AUTOMORPHIC.md#sc08) through primitive orbits and their repeats. The weights and spectral spaces differ. A formal resemblance supplies neither a common self-adjoint operator nor a proof of the Riemann hypothesis.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q10-001 | $\mathrm{GL}_1$ — $X_{\mathbb Q}^{\rm ab}$ and Riemann sector — Scaling/dilation, explicit formulas, zeta and $L$-functions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA09](OBJECTS_22_SITES.md#ma09) 11R56 58B34 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 · [SC01](CLASSIFIERS_10_SCALING.md#sc01) 47B25 47D03 81Q10 · [SC02](CLASSIFIERS_10_SCALING.md#sc02) 37C27 11R56 11M55 · [SC03](CLASSIFIERS_10_SCALING.md#sc03) 11M55 11R56 47A10 · [SC04](CLASSIFIERS_10_SCALING.md#sc04) 11M26 11M55 · [SC05](CLASSIFIERS_10_SCALING.md#sc05) 11M06 11M26 11M55 · [SC15](CLASSIFIERS_10_SCALING.md#sc15) 11R42 11M26 11R56 · [SX12](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx12) 11F66 11F11 11F30 · [SX22](SUPPLEMENTAL_10_CONJECTURES.md#sx22) 11R42 11M26 | Not assessed |
| Q10-002 | $\mathrm{GL}_2$ — $\mathrm{SL}_2(\mathbb Z)\backslash\mathbb H^2$ — Hyperbolic Laplacian, Maass forms ($\lambda=1/4+r^2$), Hecke operators with normalization, Satake parameters, Selberg trace formula | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U06](OBJECTS_12_QUOTIENTS.md#u06) 11F06 14G35 · [AM01](OBJECTS_18_MODULAR.md#am01) 53C35 22E40 · [SC06](CLASSIFIERS_10_AUTOMORPHIC.md#sc06) 11F72 11F37 58J50 · [SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07) 11F25 11F37 11F66 · [SC08](CLASSIFIERS_10_AUTOMORPHIC.md#sc08) 11F72 11M36 · [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) 22E55 11F70 11F72 | Not assessed |
| Q10-003 | General $G$ — $G(\mathbb Q)\backslash G(\mathbb A)/K$ — Invariant differential/Casimir operators, Hecke algebra $\mathcal H(G,K)$, automorphic representations and $L$-parameters | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U21](OBJECTS_12_QUOTIENTS.md#u21) 22E55 11R56 · [AM11](OBJECTS_18_SHIMURA.md#am11) 14G35 22E55 · [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) 22E55 11F70 11F72 · [SC10](CLASSIFIERS_10_AUTOMORPHIC.md#sc10) 22E50 11F70 20C08 · [SC11](CLASSIFIERS_10_AUTOMORPHIC.md#sc11) 11F66 11F70 20G05 | Not assessed |
| Q10-004 | Analytic geometric Langlands — $\operatorname{Bun}_G(X)$ / suitable open loci — Half-densities, integral Hecke operators, quantum Hitchin Hamiltonians, opers, spectral questions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD12](OBJECTS_17_CURVES.md#md12) 14D20 14H60 14D23 · [LC09](CLASSIFIERS_06_GEOMETRY.md#lc09) 14D20 14D23 14D24 · [LI07](CLASSIFIERS_07_GEOMETRIC.md#li07) 22E57 47B07 · [SC12](CLASSIFIERS_10_GEOMETRIC.md#sc12) 22E57 47B07 14D24 · [SC13](CLASSIFIERS_10_GEOMETRIC.md#sc13) 14D24 14H70 22E57 · [SC14](CLASSIFIERS_10_GEOMETRIC.md#sc14) 81R12 82B23 | Not assessed |

Finalized: 0 / 4.

## Absolute candidate components

[Base, periods and scaling](CLASSIFIERS_11_BASE.md) · [Coefficients and lattices](CLASSIFIERS_11_COEFFICIENTS.md) · [Cotangent theory and criteria](CLASSIFIERS_11_DIFFERENTIAL.md) · [Finite checks](../scripts/check_absolute_candidate.py)

All six source components have dedicated reviews. Evidence labels apply to the stated comparison. The common absolute geometry remains conjectural. In particular, keep the arithmetic return direction in [AC04](CLASSIFIERS_11_BASE.md#ac04) with the character test. The [finite Artin comparison](CLASSIFIERS_11_COEFFICIENTS.md) detects equivariance at an inert prime but loses it at a split prime.

Run `python3 scripts/check_absolute_candidate.py` for six finite checks and `python3 scripts/check_coverage.py` for the register audit. Neither command verifies a global localization or descent theorem. All 152 Q01–Q11 source rows have draft links. All 264 supplemental X rows also have draft links.

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| Q11-001 | $\mathcal X$ — Absolute arithmetic base | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [AC01](CLASSIFIERS_11_BASE.md#ac01) 14A23 11R56 18F20 · [AC12](CLASSIFIERS_11_DIFFERENTIAL.md#ac12) 14A23 14C15 18M25 | Not assessed |
| Q11-002 | $\mathcal O_{\mathcal X}$ — Integral, analytic and period structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [AC02](CLASSIFIERS_11_BASE.md#ac02) 14F30 14G45 14F20 · [AC03](CLASSIFIERS_11_BASE.md#ac03) 14F40 14C15 11G05 | Not assessed |
| Q11-003 | $\Theta$ — Arithmetic rescaling | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [AC04](CLASSIFIERS_11_BASE.md#ac04) 37C27 11R37 11R18 | Not assessed |
| Q11-004 | $\mathcal C_{\rm mot}$ — Tensor category of motivic coefficients | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [MA07](OBJECTS_22_SHTUKAS.md#ma07) 14G25 14C15 14F30 · [AC05](CLASSIFIERS_11_COEFFICIENTS.md#ac05) 14C15 18M25 11R11 · [AC06](CLASSIFIERS_11_COEFFICIENTS.md#ac06) 18A23 18M25 11R37 · [AC07](CLASSIFIERS_11_COEFFICIENTS.md#ac07) 11S15 11S40 11M06 | Not assessed |
| Q11-005 | $\mathcal L$ — Integral lattices, norms and degrees | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA22](OBJECTS_22_GAUSSIAN.md#ma22) 11C20 15B36 15A03 · [AC08](CLASSIFIERS_11_COEFFICIENTS.md#ac08) 11R33 11C20 14G40 · [AC09](CLASSIFIERS_11_COEFFICIENTS.md#ac09) 60F05 14G40 94A17 | Not assessed |
| Q11-006 | $L_{\mathcal X}$ — Cotangent and differential theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA25](OBJECTS_22_ABSOLUTE.md#ma25) 14B10 13D03 14F10 · [AC10](CLASSIFIERS_11_DIFFERENTIAL.md#ac10) 14B10 13D03 14F10 · [AC11](CLASSIFIERS_11_DIFFERENTIAL.md#ac11) 13N05 13D03 11S15 | Not assessed |

Finalized: 0 / 6.

## Grothendieck–Yoneda — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X01-001 | functor of points | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [DC02](OBJECTS_16_DERIVED.md#dc02) 14A30 18N60 · [PR11](CLASSIFIERS_05_DESCENT.md#pr11) 18N60 55P20 · [PR04](CLASSIFIERS_05_TESTS.md#pr04) 14A15 18A25 | Not assessed |
| X01-002 | Yoneda | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST15](OBJECTS_15_TOPOI.md#st15) 18F20 18F10 · [MD01](OBJECTS_17_FUNCTORS.md#md01) 14D22 14D23 · [PR04](CLASSIFIERS_05_TESTS.md#pr04) 14A15 18A25 | Not assessed |
| X01-003 | representable functors | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST15](OBJECTS_15_TOPOI.md#st15) 18F20 18F10 · [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 · [CL14](CLASSIFIERS_01_MODULI.md#cl14) 14C05 14D22 · [PR04](CLASSIFIERS_05_TESTS.md#pr04) 14A15 18A25 | Not assessed |
| X01-004 | sheaves | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST15](OBJECTS_15_TOPOI.md#st15) 18F20 18F10 | Not assessed |
| X01-005 | descent | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST02](OBJECTS_15_GROUPOIDS.md#st02) 58H05 22A22 · [ST15](OBJECTS_15_TOPOI.md#st15) 18F20 18F10 · [ST23](OBJECTS_15_TOPOI.md#st23) 18F20 14D23 · [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [DC12](OBJECTS_16_ANALYTIC.md#dc12) 18F10 14G22 18N60 · [DC21](OBJECTS_16_OPERATIONS.md#dc21) 18F20 14F08 18N60 18A40 · [MD01](OBJECTS_17_FUNCTORS.md#md01) 14D22 14D23 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 · [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40) 18F10 18F20 18A25 18N60 | Not assessed |
| X01-006 | test spaces | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC07](OBJECTS_16_CONDENSED.md#dc07) 18F20 18F60 · [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40) 18F10 18F20 18A25 18N60 | Not assessed |
| X01-007 | atlases and diagonals | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST05](OBJECTS_15_ALGEBRAIC.md#st05) 14A20 14D23 · [ST04](OBJECTS_15_GROUPOIDS.md#st04) 58H05 18F20 · [DC04](OBJECTS_16_SPECTRAL.md#dc04) 14A30 14D23 | Not assessed |

Finalized: 0 / 7.

## Tannakian — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X02-001 | neutral Tannakian category | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W11](OBJECTS_11_DUALITY.md#w11) 18M25 20G05 · [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) 18M25 14L15 | Not assessed |
| X02-002 | fiber functor | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD13](OBJECTS_17_SYSTEMS.md#md13) 14D23 14F35 · [CL12](CLASSIFIERS_01_COEFFICIENTS.md#cl12) 14H30 14D23 57M05 · [CL19](CLASSIFIERS_01_COEFFICIENTS.md#cl19) 14F35 14F20 · [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) 18M25 14L15 | Not assessed |
| X02-003 | tensor automorphism group | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) 18M25 14L15 | Not assessed |
| X02-004 | torsors | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST07](OBJECTS_15_ALGEBRAIC.md#st07) 14L30 14D23 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [ST13](OBJECTS_15_GERBES.md#st13) 18N60 55P20 55N30 · [MD01](OBJECTS_17_FUNCTORS.md#md01) 14D22 14D23 · [CL16](CLASSIFIERS_01_MODULI.md#cl16) 14D23 18F20 · [CL01](CLASSIFIERS_01_TOPOLOGY.md#cl01) 55R15 55R35 · [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06) 55R35 55R15 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 · [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) 18M25 14L15 | Not assessed |
| X02-005 | motivic Galois groups | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AC05](CLASSIFIERS_11_COEFFICIENTS.md#ac05) 14C15 18M25 11R11 · [SX60](SUPPLEMENTAL_02_GALOIS.md#sx60) 18M25 14C15 14L15 20G05 | Not assessed |

Finalized: 0 / 5.

## Connes — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X03-001 | Gelfand–Naimark duality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [PH23](CLASSIFIERS_08_DUALITIES.md#ph23) 46L05 46J10 | Not assessed |
| X03-002 | C₀(X) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 | Not assessed |
| X03-003 | C(X) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS03](OBJECTS_20_ALGEBRAS.md#os03) 46L05 46L85 · [PH23](CLASSIFIERS_08_DUALITIES.md#ph23) 46L05 46J10 | Not assessed |
| X03-004 | groupoid crossed products | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST03](OBJECTS_15_GROUPOIDS.md#st03) 22A22 46L55 · [NQ11](OBJECTS_19_DYNAMICS.md#nq11) 57R30 46L55 · [NQ12](OBJECTS_19_DYNAMICS.md#nq12) 52C23 46L55 · [NQ13](OBJECTS_19_DYNAMICS.md#nq13) 46L55 46L05 · [NQ30](OBJECTS_19_DYNAMICS.md#nq30) 46L55 22A22 57R30 46L05 · [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [OS24](OBJECTS_20_FACTORS.md#os24) 46L55 46L10 22D25 | Not assessed |
| X03-005 | states | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I11](OBJECTS_06_STATES.md#i11) 81P16 46L30 · [NQ22](OBJECTS_19_QUANTUM.md#nq22) 46L67 18M25 · [OS17](OBJECTS_20_ALGEBRAS.md#os17) 46L30 46L10 · [OS15](OBJECTS_20_FACTORS.md#os15) 46L10 46L40 · [PR12](CLASSIFIERS_05_REPRESENTATIONS.md#pr12) 46L30 | Not assessed |
| X03-006 | representations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ21](OBJECTS_19_QUANTUM.md#nq21) 16T05 18M05 · [OS17](OBJECTS_20_ALGEBRAS.md#os17) 46L30 46L10 · [PR13](CLASSIFIERS_05_REPRESENTATIONS.md#pr13) 46L05 46L30 | Not assessed |
| X03-007 | modules | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ01](OBJECTS_19_CATEGORIES.md#nq01) 14A22 16E45 · [PR14](CLASSIFIERS_05_REPRESENTATIONS.md#pr14) 16D90 16D10 · [PR18](CLASSIFIERS_05_REPRESENTATIONS.md#pr18) 46L08 46L05 16D90 | Not assessed |
| X03-008 | Dirac operator | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07) 53D55 58B34 · [OS05](OBJECTS_20_SPECTRAL.md#os05) 58B34 46L87 · [OS07](OBJECTS_20_SPECTRAL.md#os07) 53C27 58J50 58B34 | Not assessed |
| X03-009 | spectral triples | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ06](OBJECTS_19_DEFORMATIONS.md#nq06) 46L55 58B34 46L80 · [OS05](OBJECTS_20_SPECTRAL.md#os05) 58B34 46L87 · [OS06](OBJECTS_20_SPECTRAL.md#os06) 58B34 46L10 58J42 · [OS07](OBJECTS_20_SPECTRAL.md#os07) 53C27 58J50 58B34 · [ZD09](CLASSIFIERS_03_GROWTH.md#zd09) 58B34 46L87 | Not assessed |
| X03-010 | cyclic cohomology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS18](OBJECTS_20_COHOMOLOGY.md#os18) 19D55 46L80 58B34 · [OS23](OBJECTS_20_COHOMOLOGY.md#os23) 19D55 16E40 46L80 58B34 | Not assessed |

Finalized: 0 / 10.

## Scholze — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X04-001 | condensed mathematics | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC10](OBJECTS_16_ANALYTIC.md#dc10) 18F20 46M15 18N60 · [DC07](OBJECTS_16_CONDENSED.md#dc07) 18F20 18F60 · [DC15](OBJECTS_16_CONDENSED.md#dc15) 18F20 46M15 · [DC08](OBJECTS_16_CONDENSED.md#dc08) 46M18 18F20 · [DC09](OBJECTS_16_CONDENSED.md#dc09) 46M15 46M18 | Not assessed |
| X04-002 | analytic stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC10](OBJECTS_16_ANALYTIC.md#dc10) 18F20 46M15 18N60 · [DC20](OBJECTS_16_ANALYTIC.md#dc20) 18F20 14A30 18N60 14G22 | Not assessed |
| X04-003 | arc-stacks | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC12](OBJECTS_16_ANALYTIC.md#dc12) 18F10 14G22 18N60 · [MA05](OBJECTS_22_MOTIVES.md#ma05) 14F42 18F10 18G80 | Not assessed |
| X04-004 | Berkovich motives | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC17](OBJECTS_16_ANALYTIC.md#dc17) 14F42 14C15 18G80 · [MA05](OBJECTS_22_MOTIVES.md#ma05) 14F42 18F10 18G80 | Not assessed |
| X04-005 | Gestalten | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC11](OBJECTS_16_OPERATIONS.md#dc11) 18N65 18M05 · [DC19](OBJECTS_16_OPERATIONS.md#dc19) 14F42 18N65 14C15 · [PR17](CLASSIFIERS_05_REPRESENTATIONS.md#pr17) 18N65 18M05 | Not assessed |
| X04-006 | six-functor formalism | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC17](OBJECTS_16_ANALYTIC.md#dc17) 14F42 14C15 18G80 · [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 | Not assessed |
| X04-007 | kernels | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC13](OBJECTS_16_OPERATIONS.md#dc13) 18N65 18M05 14F08 · [DC18](OBJECTS_16_OPERATIONS.md#dc18) 18M05 18D20 | Not assessed |
| X04-008 | base change | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 | Not assessed |
| X04-009 | projection formula | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 | Not assessed |

Finalized: 0 / 9.

## Relations — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X05-001 | membership | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX01](SUPPLEMENTAL_05_RELATIONS.md#sx01) 03E20 | Not assessed |
| X05-002 | instance-of | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX02](SUPPLEMENTAL_05_RELATIONS.md#sx02) 18A05 18B05 | Not assessed |
| X05-003 | inclusion | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX03](SUPPLEMENTAL_05_RELATIONS.md#sx03) 03E20 18A20 | Not assessed |
| X05-004 | forgetful functor | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX04](SUPPLEMENTAL_05_RELATIONS.md#sx04) 18A22 18B05 | Not assessed |
| X05-005 | fully faithful embedding | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC09](OBJECTS_16_CONDENSED.md#dc09) 46M15 46M18 · [SX04](SUPPLEMENTAL_05_RELATIONS.md#sx04) 18A22 18B05 | Not assessed |
| X05-006 | equivalence | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST01](OBJECTS_15_GROUPOIDS.md#st01) 18B40 55U10 · [SX05](SUPPLEMENTAL_05_RELATIONS.md#sx05) 18A22 46L05 | Not assessed |
| X05-007 | anti-equivalence | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX05](SUPPLEMENTAL_05_RELATIONS.md#sx05) 18A22 46L05 | Not assessed |
| X05-008 | isomorphism | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX06](SUPPLEMENTAL_05_RELATIONS.md#sx06) 18A20 | Not assessed |
| X05-009 | duality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX41](SUPPLEMENTAL_05_MEANINGS.md#sx41) 18M10 18A22 43A40 55M05 · [SX07](SUPPLEMENTAL_05_RELATIONS.md#sx07) 18M10 15A03 | Not assessed |
| X05-010 | realization | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z13](OBJECTS_13_CLASSICAL.md#z13) 32C15 32B05 · [DG16](OBJECTS_14_LOG.md#dg16) 14A21 14F25 | Not assessed |
| X05-011 | base change | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG10](OBJECTS_14_ABSOLUTE.md#dg10) 14A23 16Y60 · [DG11](OBJECTS_14_ABSOLUTE.md#dg11) 14A23 14M25 · [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 · [SX08](SUPPLEMENTAL_05_RELATIONS.md#sx08) 18A30 18B05 | Not assessed |
| X05-012 | correspondence | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 · [DC13](OBJECTS_16_OPERATIONS.md#dc13) 18N65 18M05 14F08 · [AM14](OBJECTS_18_HECKE.md#am14) 11F32 14K02 · [AM11](OBJECTS_18_SHIMURA.md#am11) 14G35 22E55 | Not assessed |
| X05-013 | composition | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC13](OBJECTS_16_OPERATIONS.md#dc13) 18N65 18M05 14F08 · [SX06](SUPPLEMENTAL_05_RELATIONS.md#sx06) 18A20 | Not assessed |
| X05-014 | adjunction | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG09](OBJECTS_14_ABSOLUTE.md#dg09) 14A23 20M14 · [DC08](OBJECTS_16_CONDENSED.md#dc08) 46M18 18F20 · [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 · [DY22](OBJECTS_21_FLOWS.md#dy22) 55P40 55P35 · [DY17](OBJECTS_21_MANIFOLDS.md#dy17) 58B10 46T10 · [DY18](OBJECTS_21_MAPPINGS.md#dy18) 55P35 55Q05 · [DY12](OBJECTS_21_MAPPINGS.md#dy12) 58D15 46T10 · [SX04](SUPPLEMENTAL_05_RELATIONS.md#sx04) 18A22 18B05 | Not assessed |
| X05-015 | natural transformation | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AC06](CLASSIFIERS_11_COEFFICIENTS.md#ac06) 18A23 18M25 11R37 · [SX05](SUPPLEMENTAL_05_RELATIONS.md#sx05) 18A22 46L05 | Not assessed |
| X05-016 | limit | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC15](OBJECTS_16_CONDENSED.md#dc15) 18F20 46M15 · [DY21](OBJECTS_21_LIMITS.md#dy21) 18A30 18A35 · [DY09](OBJECTS_21_MANIFOLDS.md#dy09) 46A04 46E10 58B10 · [DY04](OBJECTS_21_SYSTEMS.md#dy04) 22C05 22D35 54F15 · [DY05](OBJECTS_21_SYSTEMS.md#dy05) 37B10 37B40 · [SX08](SUPPLEMENTAL_05_RELATIONS.md#sx08) 18A30 18B05 | Not assessed |
| X05-017 | colimit | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY15](OBJECTS_21_LIMITS.md#dy15) 18A30 18C35 · [SX09](SUPPLEMENTAL_05_RELATIONS.md#sx09) 18A30 18B05 | Not assessed |
| X05-018 | degeneration | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG07](OBJECTS_14_CONES.md#dg07) 14T15 14A21 · [DG14](OBJECTS_14_LOG.md#dg14) 14D06 14A21 14B05 | Not assessed |
| X05-019 | product | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX08](SUPPLEMENTAL_05_RELATIONS.md#sx08) 18A30 18B05 | Not assessed |
| X05-020 | pullback | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DC01](OBJECTS_16_DERIVED.md#dc01) 14A30 13D07 · [DC14](OBJECTS_16_OPERATIONS.md#dc14) 14F08 18D15 18A40 · [DY10](OBJECTS_21_MAPPINGS.md#dy10) 54C35 55R05 · [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05) 55R37 57R15 55R40 · [SX08](SUPPLEMENTAL_05_RELATIONS.md#sx08) 18A30 18B05 | Not assessed |
| X05-021 | pushout | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX09](SUPPLEMENTAL_05_RELATIONS.md#sx09) 18A30 18B05 | Not assessed |
| X05-022 | action | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST03](OBJECTS_15_GROUPOIDS.md#st03) 22A22 46L55 · [DY01](OBJECTS_21_FLOWS.md#dy01) 37C10 37C27 · [DY11](OBJECTS_21_MAPPINGS.md#dy11) 58D15 55P35 | Not assessed |
| X05-023 | quotient | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [R01](FOUNDATIONS.md) 54D10 37B05 · [ST07](OBJECTS_15_ALGEBRAIC.md#st07) 14L30 14D23 · [DY20](OBJECTS_21_MAPPINGS.md#dy20) 53C05 58D19 70S15 · [ZD21](CLASSIFIERS_03_MODULI.md#zd21) 14L30 14D22 14D23 · [SX09](SUPPLEMENTAL_05_RELATIONS.md#sx09) 18A30 18B05 | Not assessed |
| X05-024 | fibration | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY10](OBJECTS_21_MAPPINGS.md#dy10) 54C35 55R05 · [DY18](OBJECTS_21_MAPPINGS.md#dy18) 55P35 55Q05 · [SX42](SUPPLEMENTAL_05_MEANINGS.md#sx42) 55R05 14D06 18D30 18N40 | Not assessed |
| X05-025 | boundary | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [L01](OBJECTS_04_MANIFOLDS.md#l01) 57N99 54D10 · [G06](OBJECTS_05_METRICS.md#g06) 51F30 53C23 · [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 · [DG04](OBJECTS_14_LOG.md#dg04) 14A21 14D06 · [DG16](OBJECTS_14_LOG.md#dg16) 14A21 14F25 · [SX73](SUPPLEMENTAL_05_RELATIONS.md#sx73) 54A05 57N65 55U15 54D35 53C18 | Not assessed |
| X05-026 | compactification | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [P19](OBJECTS_02_COMPACT.md#p19) 54D35 54D15 · [LI10](CLASSIFIERS_07_DUALITIES.md#li10) 81T13 81T45 81T60 · [SX10](SUPPLEMENTAL_05_RELATIONS.md#sx10) 54D35 54C25 · [SX74](SUPPLEMENTAL_05_RELATIONS.md#sx74) 83E15 83E50 81T33 58J50 | Not assessed |
| X05-027 | naturality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AC06](CLASSIFIERS_11_COEFFICIENTS.md#ac06) 18A23 18M25 11R37 · [SX05](SUPPLEMENTAL_05_RELATIONS.md#sx05) 18A22 46L05 | Not assessed |
| X05-028 | higher coherence | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST17](OBJECTS_15_TOPOI.md#st17) 18N60 18F10 · [DC13](OBJECTS_16_OPERATIONS.md#dc13) 18N65 18M05 14F08 | Not assessed |
| X05-029 | analogy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX11](SUPPLEMENTAL_05_RELATIONS.md#sx11) 11M36 11F72 | Not assessed |
| X05-030 | conjectural comparison | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AC12](CLASSIFIERS_11_DIFFERENTIAL.md#ac12) 14A23 14C15 18M25 | Not assessed |

Finalized: 0 / 30.

## Langlands diagram — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X06-001 | motivic world | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA03](OBJECTS_22_MOTIVES.md#ma03) 14C15 19E15 · [MA11](OBJECTS_22_MOTIVES.md#ma11) 14F42 19E15 18G80 · [LC19](CLASSIFIERS_06_REALIZATIONS.md#lc19) 14F40 14C15 · [AC05](CLASSIFIERS_11_COEFFICIENTS.md#ac05) 14C15 18M25 11R11 | Not assessed |
| X06-002 | Galois representations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC14](CLASSIFIERS_06_SPECTRAL.md#lc14) 11F80 14D15 · [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 | Not assessed |
| X06-003 | automorphic world | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) 22E55 11F70 11F72 | Not assessed |
| X06-004 | L-functions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC18](CLASSIFIERS_06_REALIZATIONS.md#lc18) 11R42 11R23 · [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 · [SC05](CLASSIFIERS_10_SCALING.md#sc05) 11M06 11M26 11M55 · [SX12](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx12) 11F66 11F11 11F30 | Not assessed |
| X06-005 | explicit constructions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX12](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx12) 11F66 11F11 11F30 | Not assessed |
| X06-006 | converse theorems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX13](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx13) 11F66 11F11 | Not assessed |
| X06-007 | Hasse–Weil L-functions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 | Not assessed |
| X06-008 | étale cohomology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC19](CLASSIFIERS_06_REALIZATIONS.md#lc19) 14F40 14C15 · [AC02](CLASSIFIERS_11_BASE.md#ac02) 14F30 14G45 14F20 | Not assessed |
| X06-009 | modularity | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 | Not assessed |
| X06-010 | congruences | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX14](SUPPLEMENTAL_06_AUTOMORPHIC.md#sx14) 11F33 11F80 | Not assessed |
| X06-011 | Shimura varieties | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD11](OBJECTS_17_POLARIZED.md#md11) 14G35 14K10 · [AM06](OBJECTS_18_SHIMURA.md#am06) 14G35 11G18 · [AM11](OBJECTS_18_SHIMURA.md#am11) 14G35 22E55 · [LC03](CLASSIFIERS_06_ARITHMETIC.md#lc03) 14G35 11G18 | Not assessed |
| X06-012 | functoriality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC16](CLASSIFIERS_06_SPECTRAL.md#lc16) 22E50 11F70 · [SC11](CLASSIFIERS_10_AUTOMORPHIC.md#sc11) 11F66 11F70 20G05 | Not assessed |
| X06-013 | Tannakian formalism | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W11](OBJECTS_11_DUALITY.md#w11) 18M25 20G05 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 · [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) 18M25 14L15 | Not assessed |
| X06-014 | Schur functors | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC11](CLASSIFIERS_10_AUTOMORPHIC.md#sc11) 11F66 11F70 20G05 | Not assessed |
| X06-015 | deformation | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD02](OBJECTS_17_FUNCTORS.md#md02) 14C05 14D22 · [MD05](OBJECTS_17_SYSTEMS.md#md05) 14D20 14L30 · [AM12](OBJECTS_18_LOCAL.md#am12) 14L05 14D15 14G20 · [LC14](CLASSIFIERS_06_SPECTRAL.md#lc14) 11F80 14D15 | Not assessed |
| X06-016 | convolution | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC10](CLASSIFIERS_10_AUTOMORPHIC.md#sc10) 22E50 11F70 20C08 · [SC11](CLASSIFIERS_10_AUTOMORPHIC.md#sc11) 11F66 11F70 20G05 | Not assessed |
| X06-017 | Rankin–Selberg | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC11](CLASSIFIERS_10_AUTOMORPHIC.md#sc11) 11F66 11F70 20G05 | Not assessed |
| X06-018 | Weil–Deligne representations | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) 11S37 22E50 | Not assessed |
| X06-019 | geometric Satake | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W17](OBJECTS_11_DUALITY.md#w17) 14D24 20G05 32S60 · [LC07](CLASSIFIERS_06_GEOMETRY.md#lc07) 14D24 20G05 32S60 | Not assessed |
| X06-020 | Hecke eigensystems | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC13](CLASSIFIERS_06_SPECTRAL.md#lc13) 11F85 14G22 · [SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07) 11F25 11F37 11F66 | Not assessed |
| X06-021 | Satake parameters | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI03](CLASSIFIERS_07_ARITHMETIC.md#li03) 11G09 11F70 11R58 · [SC07](CLASSIFIERS_10_AUTOMORPHIC.md#sc07) 11F25 11F37 11F66 | Not assessed |
| X06-022 | D-modules | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC09](CLASSIFIERS_06_GEOMETRY.md#lc09) 14D20 14D23 14D24 · [LI06](CLASSIFIERS_07_GEOMETRIC.md#li06) 14D24 14F10 14A30 | Not assessed |
| X06-023 | IndCoh with nilpotent singular support | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC10](CLASSIFIERS_06_GEOMETRY.md#lc10) 14D24 14A30 14F10 · [LI06](CLASSIFIERS_07_GEOMETRIC.md#li06) 14D24 14F10 14A30 | Not assessed |
| X06-024 | dual-group opers | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC13](CLASSIFIERS_10_GEOMETRIC.md#sc13) 14D24 14H70 22E57 | Not assessed |
| X06-025 | analytic Langlands | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI07](CLASSIFIERS_07_GEOMETRIC.md#li07) 22E57 47B07 · [SC12](CLASSIFIERS_10_GEOMETRIC.md#sc12) 22E57 47B07 14D24 | Not assessed |
| X06-026 | Baxter Q-operators | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC12](CLASSIFIERS_10_GEOMETRIC.md#sc12) 22E57 47B07 14D24 · [SC14](CLASSIFIERS_10_GEOMETRIC.md#sc14) 81R12 82B23 | Not assessed |
| X06-027 | Maass forms | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC06](CLASSIFIERS_10_AUTOMORPHIC.md#sc06) 11F72 11F37 58J50 | Not assessed |
| X06-028 | Selberg trace formula | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC17](CLASSIFIERS_06_SPECTRAL.md#lc17) 11F72 22E40 · [SC08](CLASSIFIERS_10_AUTOMORPHIC.md#sc08) 11F72 11M36 | Not assessed |
| X06-029 | Weil explicit formula | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC05](CLASSIFIERS_10_SCALING.md#sc05) 11M06 11M26 11M55 · [SC15](CLASSIFIERS_10_SCALING.md#sc15) 11R42 11M26 11R56 | Not assessed |
| X06-030 | spectral action | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LC15](CLASSIFIERS_06_SPECTRAL.md#lc15) 11S37 22E50 14D24 · [LI05](CLASSIFIERS_07_GEOMETRIC.md#li05) 14G45 14D24 11S37 | Not assessed |
| X06-031 | arithmetic and geometric Frobenius | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A10](ARITHMETIC.md) 11R37 11R32 · [U20](OBJECTS_12_COVERS.md#u20) 11R32 11S15 · [U11](OBJECTS_12_FIELDS.md#u11) 12E20 14G15 · [MD20](OBJECTS_17_SYSTEMS.md#md20) 14F20 14F35 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [MA02](OBJECTS_22_MOTIVES.md#ma02) 14C15 14F20 14F40 · [AC04](CLASSIFIERS_11_BASE.md#ac04) 37C27 11R37 11R18 | Not assessed |

Finalized: 0 / 31.

## Arithmetic test objects — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X07-001 | Artin motive Spec Q(i) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M01](ARITHMETIC.md) 11R11 14F20 · [M03](ARITHMETIC.md) 14C15 11R11 · [M04](ARITHMETIC.md) 14C15 18M25 · [U16](OBJECTS_12_COVERS.md#u16) 14F35 14F20 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 · [AC05](CLASSIFIERS_11_COEFFICIENTS.md#ac05) 14C15 18M25 11R11 | Not assessed |
| X07-002 | C₂ Galois group | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M02](ARITHMETIC.md) 11R32 · [U16](OBJECTS_12_COVERS.md#u16) 14F35 14F20 · [U20](OBJECTS_12_COVERS.md#u20) 11R32 11S15 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 | Not assessed |
| X07-003 | χ₋₄ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M05](ARITHMETIC.md) 11R32 11R37 · [M06](ARITHMETIC.md) 11M06 11R11 · [U20](OBJECTS_12_COVERS.md#u20) 11R32 11S15 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [MA01](OBJECTS_22_MOTIVES.md#ma01) 14C15 11R32 18M25 · [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) 11R37 11R56 | Not assessed |
| X07-004 | Dirichlet beta function | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M08](ARITHMETIC.md) 11M06 11R42 | Not assessed |
| X07-005 | idèle class character | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M07](ARITHMETIC.md) 11R37 11F70 · [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) 11R37 11R56 | Not assessed |
| X07-006 | Tate motive | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA02](OBJECTS_22_MOTIVES.md#ma02) 14C15 14F20 14F40 · [AC03](CLASSIFIERS_11_BASE.md#ac03) 14F40 14C15 11G05 | Not assessed |
| X07-007 | elliptic curve over Q | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E01](DIMENSIONS.md) 11G05 14H52 · [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 · [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 | Not assessed |
| X07-008 | H¹ de Rham | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E05](DIMENSIONS.md) 14F40 · [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 · [AC03](CLASSIFIERS_11_BASE.md#ac03) 14F40 14C15 11G05 | Not assessed |
| X07-009 | H¹ étale | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E06](DIMENSIONS.md) 14F20 11G05 · [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 | Not assessed |
| X07-010 | tensor powers | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA19](OBJECTS_22_GAUSSIAN.md#ma19) 60F05 15A03 14F40 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 | Not assessed |
| X07-011 | inertia invariants | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M09](ARITHMETIC.md) 11S40 11S15 · [U20](OBJECTS_12_COVERS.md#u20) 11R32 11S15 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) 11S37 22E50 · [AC07](CLASSIFIERS_11_COEFFICIENTS.md#ac07) 11S15 11S40 11M06 | Not assessed |
| X07-012 | local Euler factor | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M09](ARITHMETIC.md) 11S40 11S15 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 · [AC07](CLASSIFIERS_11_COEFFICIENTS.md#ac07) 11S15 11S40 11M06 | Not assessed |
| X07-013 | Archimedean gamma factors | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AC07](CLASSIFIERS_11_COEFFICIENTS.md#ac07) 11S15 11S40 11M06 | Not assessed |
| X07-014 | ramified primes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [M09](ARITHMETIC.md) 11S40 11S15 · [U20](OBJECTS_12_COVERS.md#u20) 11R32 11S15 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02) 11G05 11F11 11F80 · [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) 11S37 22E50 · [AC07](CLASSIFIERS_11_COEFFICIENTS.md#ac07) 11S15 11S40 11M06 · [AC11](CLASSIFIERS_11_DIFFERENTIAL.md#ac11) 13N05 13D03 11S15 | Not assessed |
| X07-015 | Weil–Deligne data | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) 11S37 22E50 | Not assessed |
| X07-016 | period comparison | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [LC19](CLASSIFIERS_06_REALIZATIONS.md#lc19) 14F40 14C15 · [AC03](CLASSIFIERS_11_BASE.md#ac03) 14F40 14C15 11G05 | Not assessed |
| X07-017 | integral lattices | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA22](OBJECTS_22_GAUSSIAN.md#ma22) 11C20 15B36 15A03 · [MA12](OBJECTS_22_MOTIVES.md#ma12) 14C15 11G05 14F40 · [AC08](CLASSIFIERS_11_COEFFICIENTS.md#ac08) 11R33 11C20 14G40 · [SX61](SUPPLEMENTAL_07_LATTICES.md#sx61) 11F80 14F30 14F20 11R33 | Not assessed |

Finalized: 0 / 17.

## Dimension and examples — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X08-001 | middle-thirds Cantor set | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [C02](FOUNDATIONS.md) 28A80 54F45 · [G08](OBJECTS_05_METRICS.md#g08) 28A80 28A78 · [ZD12](CLASSIFIERS_03_GROWTH.md#zd12) 94A17 60B05 · [ZD01](CLASSIFIERS_03_SPACES.md#zd01) 03E10 54F45 · [ZD04](CLASSIFIERS_03_SPACES.md#zd04) 54F45 54D20 · [ZD05](CLASSIFIERS_03_SPACES.md#zd05) 28A78 28A80 · [ZD16](CLASSIFIERS_03_SPACES.md#zd16) 28A80 28A78 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 54F45 | Not assessed |
| X08-002 | Qₚ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G07](OBJECTS_05_METRICS.md#g07) 54E35 12J25 · [U13](OBJECTS_12_FIELDS.md#u13) 12J25 14G20 · [ZD04](CLASSIFIERS_03_SPACES.md#zd04) 54F45 54D20 | Not assessed |
| X08-003 | Spec Z | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y11](OBJECTS_10_LIMITS.md#y11) 13F05 14G40 · [U08](OBJECTS_12_POINTS.md#u08) 14G40 13F05 · [ZD03](CLASSIFIERS_03_MODULI.md#zd03) 13C15 14A15 · [FL03](CLASSIFIERS_04_LOW.md#fl03) 13C15 | Not assessed |
| X08-004 | Spec Z[x] | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y19](OBJECTS_10_SCHEMES.md#y19) 14A15 14R10 · [U09](OBJECTS_12_POINTS.md#u09) 14A15 13C15 · [ZD03](CLASSIFIERS_03_MODULI.md#zd03) 13C15 14A15 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 13C15 | Not assessed |
| X08-005 | regular proper flat integral model | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E03](DIMENSIONS.md) 14G40 · [U04](OBJECTS_12_MODELS.md#u04) 14G40 14D06 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 | Not assessed |
| X08-006 | BGLₙ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B03](DIMENSIONS.md) 14D23 14D20 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [DC02](OBJECTS_16_DERIVED.md#dc02) 14A30 18N60 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 | Not assessed |
| X08-007 | BG topological | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B01](DIMENSIONS.md) 55R35 · [CL06](CLASSIFIERS_01_TOPOLOGY.md#cl06) 55R35 55R15 | Not assessed |
| X08-008 | algebraic BG | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B02](DIMENSIONS.md) 14D23 14A20 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [DC05](OBJECTS_16_DERIVED.md#dc05) 14A30 53D05 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 · [FL01](CLASSIFIERS_04_LOW.md#fl01) 14D23 · [PR10](CLASSIFIERS_05_DESCENT.md#pr10) 14D23 18F20 | Not assessed |
| X08-009 | Bun_GL₂ genus formula | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [B04](DIMENSIONS.md) 14D20 14D23 · [ST22](OBJECTS_15_ALGEBRAIC.md#st22) 14D20 14H60 · [MD12](OBJECTS_17_CURVES.md#md12) 14D20 14H60 14D23 · [ZD20](CLASSIFIERS_03_MODULI.md#zd20) 14H60 14D23 14H10 | Not assessed |
| X08-010 | finite group BΓ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST06](OBJECTS_15_ALGEBRAIC.md#st06) 14D23 14H10 · [ST21](OBJECTS_15_ALGEBRAIC.md#st21) 14D23 18F20 · [ZD08](CLASSIFIERS_03_MODULI.md#zd08) 14D23 14A20 · [FL02](CLASSIFIERS_04_LOW.md#fl02) 14D23 | Not assessed |
| X08-011 | BSO(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL04](CLASSIFIERS_01_TOPOLOGY.md#cl04) 55R15 55R40 · [SG01](CLASSIFIERS_02_FRAMES.md#sg01) 53C10 55R40 | Not assessed |
| X08-012 | BO(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL02](CLASSIFIERS_01_TOPOLOGY.md#cl02) 55R25 55R35 · [SG02](CLASSIFIERS_02_FRAMES.md#sg02) 53C10 53B20 53C20 | Not assessed |
| X08-013 | BU(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL03](CLASSIFIERS_01_TOPOLOGY.md#cl03) 55R25 55R35 55R40 · [SX15](SUPPLEMENTAL_08_TOPOLOGY.md#sx15) 55R35 55R25 55R40 | Not assessed |
| X08-014 | BSₙ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D05](OBJECTS_03_CLASSIFIERS.md#d05) 55R35 55P20 · [CL01](CLASSIFIERS_01_TOPOLOGY.md#cl01) 55R15 55R35 · [SX16](SUPPLEMENTAL_08_TOPOLOGY.md#sx16) 55R35 55R15 20B30 | Not assessed |
| X08-015 | BSpin(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05) 55R37 57R15 55R40 · [SX17](SUPPLEMENTAL_08_TOPOLOGY.md#sx17) 55R35 57R15 57R20 | Not assessed |
| X08-016 | K(A,n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [D04](OBJECTS_03_CLASSIFIERS.md#d04) 55P20 55N10 · [ZD14](CLASSIFIERS_03_DEGREES.md#zd14) 55S45 55P20 18N60 | Not assessed |
| X08-017 | H¹(E) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [E05](DIMENSIONS.md) 14F40 · [E06](DIMENSIONS.md) 14F20 11G05 · [ZD25](CLASSIFIERS_03_MODULI.md#zd25) 11G05 14F40 14G40 | Not assessed |
| X08-018 | weighted projective line | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST08](OBJECTS_15_ORBIFOLDS.md#st08) 14D23 14M25 · [ST24](OBJECTS_15_ORBIFOLDS.md#st24) 14D23 14H30 14A20 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 14D23 | Not assessed |
| X08-019 | Podleś sphere | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ15](OBJECTS_19_QUANTUM.md#nq15) 58B32 46L67 58B34 · [FL04](CLASSIFIERS_04_LOW.md#fl04) 58B32 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 58B32 | Not assessed |
| X08-020 | Thurston geometries | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 · [SX23](SUPPLEMENTAL_08_THREE.md#sx23) 57K35 53C30 22E40 57M50 | Not assessed |
| X08-021 | Euclidean geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G10](OBJECTS_05_TENSORS.md#g10) 53C20 53B20 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 · [SX23](SUPPLEMENTAL_08_THREE.md#sx23) 57K35 53C30 22E40 57M50 | Not assessed |
| X08-022 | hyperbolic geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G17](OBJECTS_05_HOMOGENEOUS.md#g17) 53C35 51M10 · [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 | Not assessed |
| X08-023 | S² × R | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 · [SX23](SUPPLEMENTAL_08_THREE.md#sx23) 57K35 53C30 22E40 57M50 | Not assessed |
| X08-024 | H² × R | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 · [SX23](SUPPLEMENTAL_08_THREE.md#sx23) 57K35 53C30 22E40 57M50 | Not assessed |
| X08-025 | universal cover of SL₂(R) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W01](OBJECTS_11_GROUPS.md#w01) 22E15 22E60 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 · [SX23](SUPPLEMENTAL_08_THREE.md#sx23) 57K35 53C30 22E40 57M50 | Not assessed |
| X08-026 | Nil | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G15](OBJECTS_05_HOMOGENEOUS.md#g15) 57K35 22E25 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 | Not assessed |
| X08-027 | Sol | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K35 · [SX23](SUPPLEMENTAL_08_THREE.md#sx23) 57K35 53C30 22E40 57M50 | Not assessed |
| X08-028 | trefoil knot and complement | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL03](CLASSIFIERS_04_LOW.md#fl03) 57K10 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K10 · [SX24](SUPPLEMENTAL_08_THREE.md#sx24) 57K10 57K32 57M05 57R40 · [SX25](SUPPLEMENTAL_08_THREE.md#sx25) 57K10 22E40 11F06 32S55 | Not assessed |
| X08-029 | Dehn surgery | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL05](CLASSIFIERS_04_LOW.md#fl05) 57K30 · [SX26](SUPPLEMENTAL_08_THREE.md#sx26) 57K30 57R65 57K10 57K32 | Not assessed |
| X08-030 | exotic R⁴ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 57R55 | Not assessed |
| X08-031 | E₈ intersection form manifold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 57K40 | Not assessed |
| X08-032 | Milnor exotic spheres | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL09](CLASSIFIERS_04_MIDDLE.md#fl09) 57R60 · [SX35](SUPPLEMENTAL_08_COMPLEX.md#sx35) 57R60 57R55 55R25 32S55 | Not assessed |
| X08-033 | Hopf surface | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 32J15 · [SX30](SUPPLEMENTAL_08_COMPLEX.md#sx30) 32J15 32G05 57K40 | Not assessed |
| X08-034 | Kodaira–Thurston | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 53D05 · [SX31](SUPPLEMENTAL_08_COMPLEX.md#sx31) 53D05 22E25 57K43 32J15 | Not assessed |
| X08-035 | primary Kodaira surface | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 32J15 · [SX32](SUPPLEMENTAL_08_COMPLEX.md#sx32) 32J15 32G05 53D05 | Not assessed |
| X08-036 | K3 surface | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y24](OBJECTS_10_SURFACES.md#y24) 14J28 14J42 · [MD10](OBJECTS_17_POLARIZED.md#md10) 14J28 14J10 · [ZD02](CLASSIFIERS_03_SPACES.md#zd02) 58A05 32Q55 14J28 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 14J28 | Not assessed |
| X08-037 | abelian surface | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y26](OBJECTS_10_SURFACES.md#y26) 14K05 14K10 · [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 14K05 | Not assessed |
| X08-038 | Calabi–Yau threefold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N11](OBJECTS_08_HERMITIAN.md#n11) 32Q25 53C29 · [N29](OBJECTS_08_HERMITIAN.md#n29) 32Q25 14J32 53C29 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14J32 | Not assessed |
| X08-039 | rigid Calabi–Yau threefold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14J32 · [SX33](SUPPLEMENTAL_08_COMPLEX.md#sx33) 14J32 14J30 32G05 32Q25 | Not assessed |
| X08-040 | quintic | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N11](OBJECTS_08_HERMITIAN.md#n11) 32Q25 53C29 · [Y28](OBJECTS_10_SURFACES.md#y28) 14J29 14J70 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14J70 · [SX34](SUPPLEMENTAL_08_COMPLEX.md#sx34) 14J32 14J70 14J50 14J33 | Not assessed |
| X08-041 | hyperkähler fourfold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N10](OBJECTS_08_HERMITIAN.md#n10) 53C26 53C29 · [MD16](OBJECTS_17_POLARIZED.md#md16) 14J42 14J35 14J10 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 53C26 | Not assessed |
| X08-042 | Calabi–Yau fourfold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N11](OBJECTS_08_HERMITIAN.md#n11) 32Q25 53C29 · [N29](OBJECTS_08_HERMITIAN.md#n29) 32Q25 14J32 53C29 · [MD17](OBJECTS_17_POLARIZED.md#md17) 14J32 14J35 14J10 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 14J32 | Not assessed |
| X08-043 | Berger space | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL09](CLASSIFIERS_04_MIDDLE.md#fl09) 22F30 | Not assessed |
| X08-044 | Spin(7) manifold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [H04](DIMENSIONS.md) 53C29 · [N27](OBJECTS_08_HOLONOMY.md#n27) 53C29 53C10 · [SG10](CLASSIFIERS_02_HOLONOMY.md#sg10) 53C10 53C29 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 53C29 | Not assessed |
| X08-045 | G₂ manifold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [H02](DIMENSIONS.md) 53C29 · [N16](OBJECTS_08_HOLONOMY.md#n16) 53C29 53C10 · [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09) 53C10 53C29 · [FL09](CLASSIFIERS_04_MIDDLE.md#fl09) 53C29 | Not assessed |
| X08-046 | Leech lattice | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL17](CLASSIFIERS_04_EXCEPTIONAL.md#fl17) 11H31 | Not assessed |
| X08-047 | Niemeier lattices | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL17](CLASSIFIERS_04_EXCEPTIONAL.md#fl17) 11H55 · [SX36](SUPPLEMENTAL_08_COMPLEX.md#sx36) 11H56 11E41 11F55 14J28 | Not assessed |
| X08-048 | Cayley projective plane | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL16](CLASSIFIERS_04_EXCEPTIONAL.md#fl16) 53C35 | Not assessed |
| X08-049 | quaternionic projective space | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [N13](OBJECTS_08_HOLONOMY.md#n13) 53C26 53C29 · [SG11](CLASSIFIERS_02_HOLONOMY.md#sg11) 53C26 53C29 · [FL14](CLASSIFIERS_04_PHYSICS.md#fl14) 53C35 | Not assessed |
| X08-050 | Bott periodicity | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX18](SUPPLEMENTAL_08_TOPOLOGY.md#sx18) 55R45 55N15 | Not assessed |
| X08-051 | triality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W15](OBJECTS_11_ROOTS.md#w15) 17B22 20F55 · [SX19](SUPPLEMENTAL_08_TOPOLOGY.md#sx19) 17A75 17A35 | Not assessed |
| X08-052 | real complex quaternion octonion division algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX19](SUPPLEMENTAL_08_TOPOLOGY.md#sx19) 17A75 17A35 | Not assessed |
| X08-053 | compact SO(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) 53C29 53C26 32Q25 | Not assessed |
| X08-054 | U(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [SG06](CLASSIFIERS_02_COMPATIBILITY.md#sg06) 53B35 32Q15 53C55 · [FL11](CLASSIFIERS_04_PHYSICS.md#fl11) 22E15 | Not assessed |
| X08-055 | SU(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [SG07](CLASSIFIERS_02_COMPATIBILITY.md#sg07) 53C10 53C29 32Q25 · [FL10](CLASSIFIERS_04_MIDDLE.md#fl10) 22E15 | Not assessed |
| X08-056 | Sp(n) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [SG08](CLASSIFIERS_02_HOLONOMY.md#sg08) 53C26 53C10 53C29 · [FL12](CLASSIFIERS_04_PHYSICS.md#fl12) 22E15 | Not assessed |
| X08-057 | SL₂(R) | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W13](OBJECTS_11_GROUPS.md#w13) 22E15 20G20 · [FL05](CLASSIFIERS_04_LOW.md#fl05) 22E15 | Not assessed |
| X08-058 | compact G₂ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [H01](DIMENSIONS.md) 22E15 22C05 · [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09) 53C10 53C29 · [FL15](CLASSIFIERS_04_EXCEPTIONAL.md#fl15) 22E15 | Not assessed |
| X08-059 | F₄ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [FL19](CLASSIFIERS_04_EXCEPTIONAL.md#fl19) 20G41 | Not assessed |
| X08-060 | E₆ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [FL19](CLASSIFIERS_04_EXCEPTIONAL.md#fl19) 20G41 | Not assessed |
| X08-061 | E₇ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [FL19](CLASSIFIERS_04_EXCEPTIONAL.md#fl19) 20G41 | Not assessed |
| X08-062 | E₈ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [W18](OBJECTS_11_GROUPS.md#w18) 22C05 22E15 · [FL19](CLASSIFIERS_04_EXCEPTIONAL.md#fl19) 20G41 | Not assessed |
| X08-063 | SL₃/B | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Y17](OBJECTS_10_INCIDENCE.md#y17) 14M15 14M12 · [W03](OBJECTS_11_FLAGS.md#w03) 14M15 14M17 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14M15 | Not assessed |
| X08-064 | A₁ × A₁ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL06](CLASSIFIERS_04_MIDDLE.md#fl06) 14K10 | Not assessed |
| X08-065 | M₂ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD07](OBJECTS_17_CURVES.md#md07) 14H10 14D23 · [CL08](CLASSIFIERS_01_MODULI.md#cl08) 14H10 14D23 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14H10 | Not assessed |
| X08-066 | A₂ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MD09](OBJECTS_17_CURVES.md#md09) 14K10 14G35 · [CL10](CLASSIFIERS_01_MODULI.md#cl10) 14K10 14D23 · [FL08](CLASSIFIERS_04_MIDDLE.md#fl08) 14K10 | Not assessed |

Finalized: 0 / 66.

## Physics and operator algebra — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X09-001 | VOA | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH13](CLASSIFIERS_08_QUANTUM.md#ph13) 81T40 17B69 18M20 | Not assessed |
| X09-002 | Virasoro algebra | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH13](CLASSIFIERS_08_QUANTUM.md#ph13) 81T40 17B69 18M20 | Not assessed |
| X09-003 | affine Kac–Moody algebras | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH13](CLASSIFIERS_08_QUANTUM.md#ph13) 81T40 17B69 18M20 | Not assessed |
| X09-004 | Haag–Kastler nets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH12](CLASSIFIERS_08_QUANTUM.md#ph12) 81T05 46L05 | Not assessed |
| X09-005 | conformal nets | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH37](CLASSIFIERS_08_QUANTUM.md#ph37) 81T40 81T05 | Not assessed |
| X09-006 | GNS representation | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS17](OBJECTS_20_ALGEBRAS.md#os17) 46L30 46L10 · [OS19](OBJECTS_20_ARITHMETIC.md#os19) 46L30 46L36 82B26 11M55 · [ZD15](CLASSIFIERS_03_RANKS.md#zd15) 46C05 46L30 · [PR13](CLASSIFIERS_05_REPRESENTATIONS.md#pr13) 46L05 46L30 | Not assessed |
| X09-007 | type I_n | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS01](OBJECTS_20_ALGEBRAS.md#os01) 46L05 46L30 · [OS04](OBJECTS_20_FACTORS.md#os04) 46L10 46L36 · [FT01](CLASSIFIERS_09_SEMIFINITE.md#ft01) 46L36 46L10 | Not assessed |
| X09-008 | type I_∞ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS19](OBJECTS_20_ARITHMETIC.md#os19) 46L30 46L36 82B26 11M55 · [OS04](OBJECTS_20_FACTORS.md#os04) 46L10 46L36 · [FT02](CLASSIFIERS_09_SEMIFINITE.md#ft02) 46L36 46L10 | Not assessed |
| X09-009 | type II₁ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS12](OBJECTS_20_FACTORS.md#os12) 46L36 46L10 · [OS09](OBJECTS_20_FACTORS.md#os09) 37A20 46L55 46L10 · [OS06](OBJECTS_20_SPECTRAL.md#os06) 58B34 46L10 58J42 · [FT03](CLASSIFIERS_09_SEMIFINITE.md#ft03) 46L36 46L10 06C20 | Not assessed |
| X09-010 | type II_∞ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS13](OBJECTS_20_FACTORS.md#os13) 46L36 46L10 · [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [FT04](CLASSIFIERS_09_SEMIFINITE.md#ft04) 46L36 46L10 46L06 | Not assessed |
| X09-011 | type III₀ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS14](OBJECTS_20_FACTORS.md#os14) 46L36 46L10 · [FT05](CLASSIFIERS_09_MODULAR.md#ft05) 46L36 46L55 11R58 | Not assessed |
| X09-012 | type III_λ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS14](OBJECTS_20_FACTORS.md#os14) 46L36 46L10 · [FT06](CLASSIFIERS_09_MODULAR.md#ft06) 46L36 46L55 11R58 | Not assessed |
| X09-013 | type III₁ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS19](OBJECTS_20_ARITHMETIC.md#os19) 46L30 46L36 82B26 11M55 · [OS14](OBJECTS_20_FACTORS.md#os14) 46L36 46L10 · [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [FT07](CLASSIFIERS_09_MODULAR.md#ft07) 46L36 46L55 11M55 | Not assessed |
| X09-014 | Tomita–Takesaki flow | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS19](OBJECTS_20_ARITHMETIC.md#os19) 46L30 46L36 82B26 11M55 · [OS15](OBJECTS_20_FACTORS.md#os15) 46L10 46L40 · [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [FT08](CLASSIFIERS_09_GRAVITY.md#ft08) 46L55 46L36 | Not assessed |
| X09-015 | Takesaki duality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [FT08](CLASSIFIERS_09_GRAVITY.md#ft08) 46L55 46L36 | Not assessed |
| X09-016 | continuous core | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [FT08](CLASSIFIERS_09_GRAVITY.md#ft08) 46L55 46L36 | Not assessed |
| X09-017 | crossed product | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [NQ13](OBJECTS_19_DYNAMICS.md#nq13) 46L55 46L05 · [OS16](OBJECTS_20_FACTORS.md#os16) 46L55 46L36 · [OS24](OBJECTS_20_FACTORS.md#os24) 46L55 46L10 22D25 · [FT08](CLASSIFIERS_09_GRAVITY.md#ft08) 46L55 46L36 | Not assessed |
| X09-018 | generalized entropy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FT11](CLASSIFIERS_09_GRAVITY.md#ft11) 83C57 83C47 46L60 | Not assessed |
| X09-019 | Bekenstein–Hawking entropy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FT11](CLASSIFIERS_09_GRAVITY.md#ft11) 83C57 83C47 46L60 · [SX72](SUPPLEMENTAL_09_GRAVITY.md#sx72) 83C57 83C40 80A10 | Not assessed |
| X09-020 | de Sitter static patch | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FT09](CLASSIFIERS_09_GRAVITY.md#ft09) 46L60 81T20 83F05 · [SX70](SUPPLEMENTAL_09_GRAVITY.md#sx70) 53C50 83F05 81T20 | Not assessed |
| X09-021 | ADM energy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FT10](CLASSIFIERS_09_GRAVITY.md#ft10) 83C40 81T35 46L60 · [SX71](SUPPLEMENTAL_09_GRAVITY.md#sx71) 83C40 53C21 83C30 | Not assessed |
| X09-022 | gravity with 1/N corrections | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) 81T35 83E05 81T60 · [FT10](CLASSIFIERS_09_GRAVITY.md#ft10) 83C40 81T35 46L60 | Not assessed |
| X09-023 | finite-N theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) 81T35 83E05 81T60 | Not assessed |
| X09-024 | large-N limit | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) 81T35 83E05 81T60 · [PH38](CLASSIFIERS_08_GRAVITY.md#ph38) 81T32 83E50 · [FT10](CLASSIFIERS_09_GRAVITY.md#ft10) 83C40 81T35 46L60 | Not assessed |
| X09-025 | AdS₅ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 · [FL07](CLASSIFIERS_04_MIDDLE.md#fl07) 53C50 · [PH20](CLASSIFIERS_08_GRAVITY.md#ph20) 83E05 81T35 | Not assessed |
| X09-026 | AdS₅ × S⁵ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL12](CLASSIFIERS_04_PHYSICS.md#fl12) 83E50 · [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) 81T35 83E05 81T60 | Not assessed |
| X09-027 | boundary conformal manifold | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [J08](OBJECTS_07_BOUNDARIES.md#j08) 53C18 53C50 · [PH20](CLASSIFIERS_08_GRAVITY.md#ph20) 83E05 81T35 | Not assessed |
| X09-028 | Lorentz group | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [G12](OBJECTS_05_TENSORS.md#g12) 53C50 53B30 · [SG03](CLASSIFIERS_02_FRAMES.md#sg03) 53B30 53C50 53C10 · [PH06](CLASSIFIERS_08_CLASSICAL.md#ph06) 83A05 22E43 53B30 | Not assessed |
| X09-029 | N=4 SYM | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) 81T13 81T60 81T35 · [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33) 81T35 83E05 81T60 | Not assessed |
| X09-030 | Kapustin–Witten twist | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI10](CLASSIFIERS_07_DUALITIES.md#li10) 81T13 81T45 81T60 · [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) 81T13 81T60 81T35 | Not assessed |
| X09-031 | 6D (2,0) theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) 81T13 81T60 81T35 | Not assessed |
| X09-032 | M-theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL13](CLASSIFIERS_04_PHYSICS.md#fl13) 83E50 · [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) 83E50 81T33 | Not assessed |
| X09-033 | F-theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL14](CLASSIFIERS_04_PHYSICS.md#fl14) 14J27 | Not assessed |
| X09-034 | type IIA string theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH16](CLASSIFIERS_08_GRAVITY.md#ph16) 81T30 14H10 · [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) 83E50 81T33 | Not assessed |
| X09-035 | BFSS matrix model | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH38](CLASSIFIERS_08_GRAVITY.md#ph38) 81T32 83E50 | Not assessed |
| X09-036 | C₃ gauge field | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [FL13](CLASSIFIERS_04_PHYSICS.md#fl13) 83E50 · [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) 83E50 81T33 | Not assessed |
| X09-037 | higher differential cohomology | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) 83E50 81T33 | Not assessed |
| X09-038 | gerbes | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [ST14](OBJECTS_15_GERBES.md#st14) 18F20 14F20 · [ST26](OBJECTS_15_GERBES.md#st26) 53C08 55R65 · [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) 83E50 81T33 | Not assessed |
| X09-039 | S-duality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [LI10](CLASSIFIERS_07_DUALITIES.md#li10) 81T13 81T45 81T60 · [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) 81T13 81T60 81T35 | Not assessed |
| X09-040 | T-duality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH31](CLASSIFIERS_08_CORRESPONDENCES.md#ph31) 81T30 81T33 | Not assessed |
| X09-041 | mirror symmetry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [PH30](CLASSIFIERS_08_CORRESPONDENCES.md#ph30) 53D37 14J33 18G70 | Not assessed |

Finalized: 0 / 41.

## Absolute and Gaussian — individual supplemental intake

| ID | Entry / review scope | S | Sy | D | C | R | G/T/Cn/Sch | Review | Lean |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|---|
| X10-001 | adèle ring | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A02](ARITHMETIC.md) 11R56 · [U12](OBJECTS_12_FIELDS.md#u12) 14G25 11R56 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [MA09](OBJECTS_22_SITES.md#ma09) 11R56 58B34 | Not assessed |
| X10-002 | finite adèles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A01](ARITHMETIC.md) 11R56 · [OS11](OBJECTS_20_ARITHMETIC.md#os11) 46L55 11M55 11R56 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 | Not assessed |
| X10-003 | idèle group | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A03](ARITHMETIC.md) 11R56 · [MA15](OBJECTS_22_SITES.md#ma15) 11R56 11R37 | Not assessed |
| X10-004 | idèle class group | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A04](ARITHMETIC.md) 11R56 11R37 · [MA15](OBJECTS_22_SITES.md#ma15) 11R56 11R37 | Not assessed |
| X10-005 | abelian adèle class space | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A05](ARITHMETIC.md) 11R56 58B34 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [MA09](OBJECTS_22_SITES.md#ma09) 11R56 58B34 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 | Not assessed |
| X10-006 | Riemann sector | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A07](ARITHMETIC.md) 11R56 11M55 · [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 · [SC02](CLASSIFIERS_10_SCALING.md#sc02) 37C27 11R56 11M55 | Not assessed |
| X10-007 | maximal compact unit idèles | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A06](ARITHMETIC.md) 11R56 22C05 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [MA15](OBJECTS_22_SITES.md#ma15) 11R56 11R37 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 | Not assessed |
| X10-008 | general G-adelic double-coset quotient | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A11](ARITHMETIC.md) 22E55 11R56 · [U21](OBJECTS_12_QUOTIENTS.md#u21) 22E55 11R56 · [U24](OBJECTS_12_QUOTIENTS.md#u24) 22E55 22A22 57R18 · [SC09](CLASSIFIERS_10_AUTOMORPHIC.md#sc09) 22E55 11F70 11F72 | Not assessed |
| X10-009 | Bost–Connes system | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [OS11](OBJECTS_20_ARITHMETIC.md#os11) 46L55 11M55 11R56 · [OS19](OBJECTS_20_ARITHMETIC.md#os19) 46L30 46L36 82B26 11M55 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [FT07](CLASSIFIERS_09_MODULAR.md#ft07) 46L36 46L55 11M55 | Not assessed |
| X10-010 | KMS states | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I14](OBJECTS_06_STATES.md#i14) 82B10 46L55 · [OS19](OBJECTS_20_ARITHMETIC.md#os19) 46L30 46L36 82B26 11M55 | Not assessed |
| X10-011 | arithmetic site | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [ST16](OBJECTS_15_TOPOI.md#st16) 18F10 18B25 · [MA08](OBJECTS_22_SITES.md#ma08) 14A23 18B25 12K10 | Not assessed |
| X10-012 | scaling site | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [MA14](OBJECTS_22_SITES.md#ma14) 14A23 18F10 15A80 | Not assessed |
| X10-013 | Boolean semifield | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [DG13](OBJECTS_14_TROPICAL.md#dg13) 12K10 15A80 | Not assessed |
| X10-014 | tropical semifield | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [U07](OBJECTS_12_QUOTIENTS.md#u07) 14A23 18F10 58B34 · [DG13](OBJECTS_14_TROPICAL.md#dg13) 12K10 15A80 · [MA08](OBJECTS_22_SITES.md#ma08) 14A23 18B25 12K10 · [MA14](OBJECTS_22_SITES.md#ma14) 14A23 18F10 15A80 | Not assessed |
| X10-015 | Spec(Z) over F₁ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DG11](OBJECTS_14_ABSOLUTE.md#dg11) 14A23 14M25 · [DG17](OBJECTS_14_ABSOLUTE.md#dg17) 14A23 13F35 | Not assessed |
| X10-016 | periodic prime orbit | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A08](ARITHMETIC.md) 37C27 11R56 · [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA14](OBJECTS_22_SITES.md#ma14) 14A23 18F10 15A80 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 · [SC02](CLASSIFIERS_10_SCALING.md#sc02) 37C27 11R56 11M55 | Not assessed |
| X10-017 | log p | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A09](ARITHMETIC.md) 37C27 11M55 · [U19](OBJECTS_12_QUOTIENTS.md#u19) 14A23 18F10 11R56 · [OS11](OBJECTS_20_ARITHMETIC.md#os11) 46L55 11M55 11R56 · [OS20](OBJECTS_20_ARITHMETIC.md#os20) 11R56 11M55 46L55 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 · [SC02](CLASSIFIERS_10_SCALING.md#sc02) 37C27 11R56 11M55 | Not assessed |
| X10-018 | mapping torus | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [DY03](OBJECTS_21_FLOWS.md#dy03) 55R10 37C10 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 | Not assessed |
| X10-019 | Frobenius monodromy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A10](ARITHMETIC.md) 11R37 11R32 · [U20](OBJECTS_12_COVERS.md#u20) 11R32 11S15 · [DY16](OBJECTS_21_FLOWS.md#dy16) 37C27 11R37 11M55 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [MA16](OBJECTS_22_SITES.md#ma16) 11R56 11M55 11R37 · [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) 11S37 22E50 · [AC04](CLASSIFIERS_11_BASE.md#ac04) 37C27 11R37 11R18 | Not assessed |
| X10-020 | theta/evaluation map | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC03](CLASSIFIERS_10_SCALING.md#sc03) 11M55 11R56 47A10 | Not assessed |
| X10-021 | continuous spectrum | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC01](CLASSIFIERS_10_SCALING.md#sc01) 47B25 47D03 81Q10 · [SX50](SUPPLEMENTAL_10_SPECTRA.md#sx50) 47A10 47B25 47B15 | Not assessed |
| X10-022 | absorption spectrum | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC03](CLASSIFIERS_10_SCALING.md#sc03) 11M55 11R56 47A10 | Not assessed |
| X10-023 | off-critical resonance | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC04](CLASSIFIERS_10_SCALING.md#sc04) 11M26 11M55 | Not assessed |
| X10-024 | Berry–Keating xp | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC01](CLASSIFIERS_10_SCALING.md#sc01) 47B25 47D03 81Q10 · [SX52](SUPPLEMENTAL_10_SPECTRA.md#sx52) 81Q50 11M26 81Q20 | Not assessed |
| X10-025 | dilation generator | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC01](CLASSIFIERS_10_SCALING.md#sc01) 47B25 47D03 81Q10 | Not assessed |
| X10-026 | Stone theorem | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SC01](CLASSIFIERS_10_SCALING.md#sc01) 47B25 47D03 81Q10 · [SX51](SUPPLEMENTAL_10_SPECTRA.md#sx51) 47D03 47B25 22D10 | Not assessed |
| X10-027 | local shtukas | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z20](OBJECTS_13_CURVES.md#z20) 14G45 14F30 · [AM15](OBJECTS_18_SHTUKAS.md#am15) 11G09 14G15 · [AM16](OBJECTS_18_SHTUKAS.md#am16) 14G45 14L05 · [MA13](OBJECTS_22_SHTUKAS.md#ma13) 11G09 14G15 · [MA17](OBJECTS_22_SHTUKAS.md#ma17) 14G45 14F30 · [CL20](CLASSIFIERS_01_SHTUKAS.md#cl20) 11G09 14G15 · [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21) 14G45 14L05 14D20 · [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) 14G45 14L05 | Not assessed |
| X10-028 | function-field shtukas | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [AM10](OBJECTS_18_SHTUKAS.md#am10) 11G09 14G15 14D23 · [AM15](OBJECTS_18_SHTUKAS.md#am15) 11G09 14G15 · [MA06](OBJECTS_22_SHTUKAS.md#ma06) 11G09 14G15 14D23 · [MA13](OBJECTS_22_SHTUKAS.md#ma13) 11G09 14G15 · [CL15](CLASSIFIERS_01_SHTUKAS.md#cl15) 11G09 14G15 14D23 · [CL20](CLASSIFIERS_01_SHTUKAS.md#cl20) 11G09 14G15 · [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) 11G09 14G15 11F70 · [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02) 14G45 14L05 · [LI03](CLASSIFIERS_07_ARITHMETIC.md#li03) 11G09 11F70 11R58 | Not assessed |
| X10-029 | Fargues–Fontaine curve | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [Z12](OBJECTS_13_CURVES.md#z12) 14G45 14H60 · [Z17](OBJECTS_13_CURVES.md#z17) 14G45 14G22 · [LC05](CLASSIFIERS_06_ARITHMETIC.md#lc05) 14G45 14H60 · [LI05](CLASSIFIERS_07_GEOMETRIC.md#li05) 14G45 14D24 11S37 | Not assessed |
| X10-030 | candidate absolute shtuka | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [A12](ARITHMETIC.md) 14G25 14C15 · [MA07](OBJECTS_22_SHTUKAS.md#ma07) 14G25 14C15 14F30 · [MA18](OBJECTS_22_SHTUKAS.md#ma18) 14G40 06C20 60G15 · [LC22](CLASSIFIERS_06_REALIZATIONS.md#lc22) 14G25 14C15 14F30 · [LI11](CLASSIFIERS_07_DUALITIES.md#li11) 14G25 14C15 14F30 | Not assessed |
| X10-031 | motivic dynamical Gestalt | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [AC01](CLASSIFIERS_11_BASE.md#ac01) 14A23 11R56 18F20 | Not assessed |
| X10-032 | arithmetic Gaussian geometry | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA19](OBJECTS_22_GAUSSIAN.md#ma19) 60F05 15A03 14F40 · [MA18](OBJECTS_22_SHTUKAS.md#ma18) 14G40 06C20 60G15 | Not assessed |
| X10-033 | normalized tensor rank | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA19](OBJECTS_22_GAUSSIAN.md#ma19) 60F05 15A03 14F40 · [MA21](OBJECTS_22_GAUSSIAN.md#ma21) 06C05 06C20 15A03 · [ZD22](CLASSIFIERS_03_RANKS.md#zd22) 06C20 15A03 · [AC09](CLASSIFIERS_11_COEFFICIENTS.md#ac09) 60F05 14G40 94A17 | Not assessed |
| X10-034 | Gaussian covariance | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I03](OBJECTS_06_MEASURES.md#i03) 60G15 60E05 · [I15](OBJECTS_06_MEASURES.md#i15) 28C20 60G15 46G12 · [MA20](OBJECTS_22_GAUSSIAN.md#ma20) 94A17 60G15 60F05 · [AC09](CLASSIFIERS_11_COEFFICIENTS.md#ac09) 60F05 14G40 94A17 | Not assessed |
| X10-035 | weighted chains of partitions | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I10](OBJECTS_06_INFORMATION.md#i10) 94A17 62H30 · [I13](OBJECTS_06_INFORMATION.md#i13) 94A17 62B10 · [MA20](OBJECTS_22_GAUSSIAN.md#ma20) 94A17 60G15 60F05 · [MA18](OBJECTS_22_SHTUKAS.md#ma18) 14G40 06C20 60G15 | Not assessed |
| X10-036 | Shannon entropy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [I13](OBJECTS_06_INFORMATION.md#i13) 94A17 62B10 · [MA20](OBJECTS_22_GAUSSIAN.md#ma20) 94A17 60G15 60F05 · [MA23](OBJECTS_22_GAUSSIAN.md#ma23) 14G40 11C20 94A17 | Not assessed |
| X10-037 | rank ultraproduct | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA21](OBJECTS_22_GAUSSIAN.md#ma21) 06C05 06C20 15A03 · [ZD22](CLASSIFIERS_03_RANKS.md#zd22) 06C20 15A03 | Not assessed |
| X10-038 | reduction defects | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA22](OBJECTS_22_GAUSSIAN.md#ma22) 11C20 15B36 15A03 · [MA18](OBJECTS_22_SHTUKAS.md#ma18) 14G40 06C20 60G15 · [AC08](CLASSIFIERS_11_COEFFICIENTS.md#ac08) 11R33 11C20 14G40 | Not assessed |
| X10-039 | local saturation index | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA22](OBJECTS_22_GAUSSIAN.md#ma22) 11C20 15B36 15A03 · [AC08](CLASSIFIERS_11_COEFFICIENTS.md#ac08) 11R33 11C20 14G40 | Not assessed |
| X10-040 | product inequality | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA23](OBJECTS_22_GAUSSIAN.md#ma23) 14G40 11C20 94A17 · [MA18](OBJECTS_22_SHTUKAS.md#ma18) 14G40 06C20 60G15 · [AC09](CLASSIFIERS_11_COEFFICIENTS.md#ac09) 60F05 14G40 94A17 | Not assessed |
| X10-041 | integral and period structures | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA07](OBJECTS_22_SHTUKAS.md#ma07) 14G25 14C15 14F30 · [LC21](CLASSIFIERS_06_REALIZATIONS.md#lc21) 14F30 14G45 · [AC02](CLASSIFIERS_11_BASE.md#ac02) 14F30 14G45 14F20 | Not assessed |
| X10-042 | arithmetic rescaling | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [AC04](CLASSIFIERS_11_BASE.md#ac04) 37C27 11R37 11R18 | Not assessed |
| X10-043 | tensor category of motivic coefficients | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA24](OBJECTS_22_ABSOLUTE.md#ma24) 14C15 11R37 11S40 · [AC05](CLASSIFIERS_11_COEFFICIENTS.md#ac05) 14C15 18M25 11R11 | Not assessed |
| X10-044 | local lattice index | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA22](OBJECTS_22_GAUSSIAN.md#ma22) 11C20 15B36 15A03 · [MA23](OBJECTS_22_GAUSSIAN.md#ma23) 14G40 11C20 94A17 · [AC08](CLASSIFIERS_11_COEFFICIENTS.md#ac08) 11R33 11C20 14G40 | Not assessed |
| X10-045 | cotangent theory | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [MA10](OBJECTS_22_ABSOLUTE.md#ma10) 14A23 14C15 18M25 · [MA25](OBJECTS_22_ABSOLUTE.md#ma25) 14B10 13D03 14F10 · [AC10](CLASSIFIERS_11_DIFFERENTIAL.md#ac10) 14B10 13D03 14F10 | Not assessed |
| X10-046 | Artin holomorphy | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX20](SUPPLEMENTAL_10_CONJECTURES.md#sx20) 11R42 11R39 11R32 | Not assessed |
| X10-047 | abc | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX21](SUPPLEMENTAL_10_CONJECTURES.md#sx21) 11J25 11D75 14G40 | Not assessed |
| X10-048 | Dedekind zeta RH | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡/🟡/🟡/🟡 | 🔍 [SX22](SUPPLEMENTAL_10_CONJECTURES.md#sx22) 11R42 11M26 | Not assessed |

Finalized: 0 / 48.

## Review and release rule

For each row, attach a stable canonical ID, entity kind, exact evidence and theorem scope, complete the five fields and four-language applicability, record mathematical status, reviewer/date and a placement/Lean status. Accept a conjecture as accurately documented only, never as proved. Confirm source mentions all map to canonical IDs or explicit unresolved rows. Record review decisions and alias redirects instead of silently deleting rows. Generate the next snapshot from the validated registry.
