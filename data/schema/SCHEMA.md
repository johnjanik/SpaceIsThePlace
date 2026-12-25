# Data schema · version 0.1.2

**Baseline:** 20 December 2026 (0.1.0) · **Amendment 0.1.1:** 20 December 2026, additive canonicalization layer (§ below) · [Lane registry](../../docs/LANES.md) · [Data structure](../../docs/DATA_STRUCTURE.md) · [Work plan](../../docs/WORK_PLAN.md) · [Canonicalization plan](../../docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md) · This directory is the single source of mathematical content for every prototype; no prototype HTML may carry mathematical data of its own. Validated by `scripts/check_data.py`. Every file carries `schemaVersion`; a breaking change bumps it and is a dated ledger event. 0.1.1 is additive: every valid 0.1.0 file remains valid and keeps its stamp until touched; the new files stamp 0.1.1.

## Layout

    data/
      schema/SCHEMA.md          this file
      entities/records.json     canonical records (the ontology slice the prototypes use)
      entities/principles.json  the principle axes (n of SO(n), cycle order, display divisors)
      entities/lanes.json       UI dimension lanes mapped to LANES.md lane ids
      entities/sameness.json    sameness notion registry stub (DATA_STRUCTURE.md SN01-SN12)
      relations/edges.json      reified interdimensional edges with evidence cards
      charts/index.json         curated chart order (the incarnation lens family)
      charts/<chart>.json       one curated chart: worlds, edges, identities
      routes/<route>.json       one guided route with traversal diffs
      views/wheel.json          wheel view config: record list, divisors, principle-to-lane map
      views/scaffold.json       scaffold view config: placed and gutter lists, badges, panel titles
      views/review.json         generated review counts per record
      views/evidence.json       generated evidence projection for proposed applications (preview)
      decisions/log.jsonl       identity decision log (0.1.1): one event per line, replayable
      review/crosswalk.jsonl    mention-to-record crosswalk (0.1.1): one component per line
      claims/claims.jsonl       reviewable assertions (0.1.1): one claim per line
      corpus/stacks/            generated Stacks corpus sidecar (pilot, 21 Dec 2026): corpus.jsonl
                                (meta line with pinned upstream SHA, then depth-1 items), tags.txt
                                (upstream tag index), NOTICE.md and COPYING-stacks (GFDL); never
                                authored, never bundled; regenerate with scripts/build_stacks_corpus.py.
                                The validator audits recognized citations against tags.txt
                                and checks the corpus's internal consistency. Corpus membership asserts
                                nothing: promotion goes through crosswalk, register and claims.

File-format rule: app-facing content is `.json` (eagerly bundled by `scripts/build_bundle.py` and the web app's `data/**/*.json` glob); review artifacts are `.jsonl` (JSON Lines: every non-empty line one object, no comments), which both pipelines ignore by construction. Never add a `.json` file under `data/` that the running app should not load.

## records.json

One entry per record. `id` is the persistent register ID (route and chart content references records by `ref`). Fields:

| Field | Content |
|---|---|
| id, name, label | ID; short name; optional display label where the name is notation (h1E shows as h¹(E)) |
| kind | free-text kind per the ontology (object · scheme, classifier · stack, ghost · research proposal, ...) |
| status | registered · intake · ghost |
| panel | triptych panel: cls · base · obs |
| text, src | canonical card text; register locator (docs/... file) |
| measurements | map laneId → value; D lanes use LANES.md ids (LN-D01...), principle lanes LN-S01, LN-SY01, LN-C01, LN-R01 |
| defaultDimLane | the LANES.md default-by-kind lane for this record |
| dimPark | reason the record parks on every dimension floor (undefined, period-not-a-dimension, ghost) |
| principles | map principle → { text, rank }: the five-row card with epistemic rank words |
| principleParks | map principle → reason, where a principle value is parked |
| conjectural | map laneId → value admitted only under the evidence filter (dashed) |

Rules carried over from the registers: a missing value is parked with a reason, never zero; `conjectural` values render dashed and never merge with established ones; rank words are display text, not an enum, until LANES.md review hardens them.

## principles.json

The axes. `cycleOrder` fixes the n-cycle for log P; adding an entry is the SO(n+1) fission event of LANES.md and requires its protocol. `displayDivisor` is presentation normalization only (cross-axis distances carry no meaning); `defaultLane` names the measurement lane, with the sentinel `defaultDimLane` meaning: resolve per record.

## charts/*.json

A curated chart is an authored artifact (DATA_STRUCTURE.md: layout is semantic). `worlds` carry position, shape (ellipse · rect), role colors, cards, optional `ops` (operations drawer), optional `interior` (semantic zoom columns, `ghost` allowed), optional `ghost` and `tag`. `edges` carry endpoints, curated bezier anchors, `label`, `dashed`, `both`, `scope`, and a card with `dir`, `status`, `body`. `identities` carry constellations: `dots` map world → `{ ref, col? }` or `null` (an explicit empty socket); `edges` ride `over` a chart edge between dots `a` and `b`. Consistency rule: a chart may only draw what the graph holds; the validator enforces referential integrity, and greying rather than omission is the renderer's duty.

## routes/*.json

`nodes` (positions, labels, `ghost`, `ref` into records), `links` (a, b, label, `dashed`), and `steps`. Each step: `title`, `text`, the three traversal questions (`same`, `forgot`, `back`), exactly five `chips` of `[principle, kept|changed|lost|gained, note]`, highlight `nodes`, optional `link` index, and `refs` locators.

## Loading

Prototypes fetch each path first as `data/...` then as `../data/...` (artifact layout first, repository layout second). Opening a prototype as a bare file without a server does not load data; use any static server at the repository root, or the artifact.

## 0.1.1 · The canonicalization layer (additive, 20 December 2026)

Formats for the [canonicalization and consistency review](../../docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md). Three principles. **Machine-validated data, not prose:** the crosswalk, decision log and claims are data under this schema, validated on every `check_data.py` run; narrative packets stay in `docs/review/`. **Recorded authorship:** every entry carries its `proposer` (`kind`: `human` · `llm` · `script`, plus `name` and `date`); nothing reaches an accepted state without a named human `reviewer` (`{ "name", "date" }`). An LLM or script can propose; only a person accepts. **One source of review truth:** review status lives in these files, never as authored fields inside `records.json`; any in-app status display is derived from them at build time.

### decisions/log.jsonl

One identity decision event per line, append-only, in order. Fields: `event` (unique, `DEC-NNNN`), `date`, `action`, `predecessors` (existing IDs), `successors`, `scope`, `reason`, `evidence` (locator), `proposer`, `status` (`proposed` · `accepted` · `rejected`), `reviewer` (required when accepted), optional `commit`, `mapping` (split only: context → successor), `spellings` (alias only), `reverts` (revert only: an earlier event ID). Actions and their shapes:

| action | predecessors | successors | effect when accepted |
|---|---|---|---|
| baseline | 0 | the full id list at the WP0 commit | genesis anchor; must be the first event of a non-empty log, accepted, once |
| register | 0 | the newly registered ids | post-baseline registrations enter the log's jurisdiction (silent-deletion guard covers them; later events may use them as predecessors); never the first event, never a retired or already-known id |
| alias | 1 (survivor) | 0 | attaches `spellings` to the survivor; no retirement |
| merge | ≥2 | 1 (may be a predecessor) | non-survivors retire and redirect to the successor |
| split | 1 | ≥2 | predecessor retires; resolver returns the successor choices, or follows `mapping` when given |
| specialize | 1 (the family) | ≥1 new instance IDs | no retirement; the family stays live |
| retire | 1 | 0 or 1 | predecessor retires; redirects when a successor is given |
| open | ≥1 | 0 | records an undecided identity question; changes nothing |
| revert | 0 | 0 | undoes the retirements and redirects of the event named in `reverts` |

For a crosswalk reference through a split, the context key is the full component key (parent#slug). Multiple surviving choices require an unresolved disposition unless the mapping selects a unique target. The validator checks every redirect branch for cycles independently of contextual selection.

Replay invariants, enforced by the validator over accepted events: predecessors must be known (in the baseline or introduced as earlier successors); a retired ID is never reused as a successor and never appears as a later predecessor (except through revert); a retired ID must not remain in `records.json`; an ID the log knows that is neither retired nor present in `records.json` is a silent deletion and fails; every redirect chain terminates at a live record (or, for an unmapped split, at a set of live records); successors of accepted events exist in `records.json` unless retired by a later event. Proposed and rejected events change nothing and are kept for history. IDs the log has never seen (new intake) are outside its jurisdiction.

### review/crosswalk.jsonl

One independently referable manuscript component per line. Fields: `key` (unique, `<parent>#<slug>`), `parent` (intake row ID), `spelling` (as written, LaTeX/Unicode preserved), `locator` (source position), `maps` (list of `{ "to", "type": "record" · "review", "rel": "defines" · "illustrates" · "compares" · "qualifies" · "mentions" }`; `record` targets resolve through the redirect map to live records, `review` targets are document locators), `resolution` (`resolved` · `partial` · `ambiguous` · `missing` · `out-of-scope`; every value but `resolved` requires `reason`), `proposer`, optional `reviewer`.

### claims/claims.jsonl

One independently contestable assertion per line. Fields: `id` (unique, `CLM-NNNN`), `subject` (`{ "type": "record" · "edge" · "chart-edge" · "route-step", "ref", ... }`; `chart-edge` adds `chart`; `record` subjects may add `lane` (an `LN-` id from the LANES.md registry) to address one measurement cell), `predicate`, `value`, `hypotheses`, `source` (locator), `mathStatus` (`established` · `conjectural` · `contested` · `unknown`; the theorem's status), `editStatus` (the work plan's review states: `draft` · `evidence-pending` · `reviewer-ready` · `accepted` · `na` · `blocked` · `superseded`; `na`/`blocked`/`superseded` require `reason`; the atlas's bookkeeping, kept separate from `mathStatus`), `proposer`, `reviewer` (required when accepted), `dependsOn` (claim IDs), optional `notes`.

Functor-property claims about an edge use the fixed predicate vocabulary `faithful-on` · `full-on` · `fully-faithful-on` · `essentially-injective-on` · `essentially-surjective-on` · `conservative-on` · `preserves-SNxx-on` (freeze amendment of 20 December 2026), with the object class and the ambient setting (1-categorical Hom or mapping spaces) stated in `hypotheses`. One property per claim, so each keeps its own status; never a combined score. An index pushforward along an edge requires an established `preserves-SNxx-on` claim for that notion on the stated domain.

**Domain selectors (20 December 2026).** The optional top-level `domain` object holds short, flat selectors. When a predicate repeats for a subject (including its chart or lane), give each occurrence a distinct nonempty domain. Retain the full hypotheses and evidence. For example, `"domain":{"identity":"m04","prime":3}` selects the arithmetic transport case at 3. Use a JSON integer for an individual prime, or `"primeClass":"odd"` for the class of odd primes. Do not combine the two. An odd-prime statement applies alongside a specific odd-prime statement, without overriding it. Use `point` for the B04 strata (`stable`, `trivial-split`) and `identity` for chart instances (`m04`, `h1e`). A declared identity must traverse the subject edge. Selector values are integers or nonempty strings. Compare selectors independently of key order.

### charts/*.json edges: `support` (optional, additive)

A chart edge may declare what backs it: `"support": { "kind": "claims", "refs": ["CLM-…"] }` for an assertion-backed edge, or `"support": { "kind": "navigation", "note": "…" }` for a purely navigational connection. Each chart edge with claims lists every claim targeting that chart and edge exactly once in `support.refs`. Look up those IDs in the claim stream and filter by domain before presenting an assertion. References indicate available evidence, including negative claims. They neither grant acceptance nor generalize a statement across identities or primes. The offline bundle carries IDs only, with the claim stream authoritative for status and scope. Edges without `support` are unreviewed, which the matrix reports; absence is never treated as assertion-backed.

### The one-commit rule

Current data values are pinned in test fixtures across the repository; the inventory is [docs/review/PINNED_FIXTURES.md](../../docs/review/PINNED_FIXTURES.md). A canonicalization change to any `data/*.json` value lands in one commit together with its decision-log or claim entry, the regenerated `data/bundle.js`, and every fixture update the inventory names for the touched value; frozen-count changes also carry the dated amendment the design freeze §5 requires.

## 0.1.2 · The edge-type registry (additive, 21 December 2026)

Adopted from [docs/review/GPT_PROPOSAL_ET_REGISTRY.md](../../docs/review/GPT_PROPOSAL_ET_REGISTRY.md) (owner acceptance of 21 December 2026, superseding the 37b71ee draft). `entities/edgetypes.json` registers twelve edge-type families (ET01 Taxonomy · ET02 Binding · ET03 Functor · ET04 Sameness · ET05 Degeneration · ET06 Observation · ET07 Construction · ET08 Maps and structure · ET09 Relative geometry · ET10 Classification · ET11 Correspondence · ET12 Comparison), each with subtypes, required inputs, licensed and forbidden inferences, and definitional citations. The family alone authorizes no inference; the subtype determines the signature. A relation edge may carry an optional `etypes` list of `{ "family", "subtype", "params"? }` references, validated against the registry; each entry and any supplied `params` must be objects. An ET05 reference requires a nonblank string in `params.family` (the compactification or ambient family: the Deligne–Mumford versus ambient-Weierstrass cuspidal pair is the permanent reason). The six legacy edges stay untyped until the R05 audit accepts their decompositions; mandatory typing is deferred until that migration passes. A new family or subtype is a dated registry revision under this protocol, never minted in a packet. The design calls for binary incidences from an application ID to named participants and retains the middle object of a correspondence. Version 0.1.2 checks reference shape and vocabulary. Checking typed participant signatures and the mathematical validity of an ambient family belongs to the R05 migration and review.

## Stacks corpus integrity · 22 December 2026

The pilot requires all four files listed above. The generator and validator use the same citation scanner for data, docs and scripts, excluding the corpus itself and deliberate self-test fixtures. Use permanent tag URLs, `Tag 072K` or compact lists such as `Stacks Project 072S and 0AFN`. Unknown tags fail generation and validation. The source label and URL must agree with the indexed tag. Reviewers still verify that the cited result supports the claim.

Seeds must equal the distinct recognized citations. The item set must equal the seeds plus their recorded direct references. References from nonseed entries need only resolve in the upstream index. Sections supply navigation titles. The extracted references include statement and proof citations and do not establish logical proof dependence. Check extraction against a clean upstream checkout at the recorded revision with `python3 -I scripts/build_stacks_corpus.py /path/to/stacks-project` and inspect the diff. The offline validator checks metadata and internal consistency. Reproduction against upstream is the separate check for omitted references or altered text.

## Evidence projection preview · 22 December 2026

`views/evidence.json` gives the viewer the part of the claim stream that a proposed application needs, and nothing else. `scripts/build_evidence_view.py` generates it from [docs/review/applications/](../../docs/review/applications/), [docs/review/comparisons/](../../docs/review/comparisons/), the claims, records, relations, the edge-type registry, [LANES.md](../../docs/LANES.md), the [R05](../../docs/review/charts/r-05.md) signature table and the proposed [VI03 signatures](../../docs/review/visualization/VI03_SIGNATURES.md). It is display data under schema 0.1.2. No live record, relation or claim gains a field, and the six relations stay untyped.

| Key | Content |
|---|---|
| projection, status | format version 1 · `preview` |
| signatures | per step type: named roles with participant kinds, output kind and base rule. A list role is an ordered tuple, a named role is unordered |
| applications | the packet: `display` (navigation direction), `scope`, `participants` (records or local terms), `steps` with `roles`, `out` and `witness`, `answers` (kept, changed, lost, back), `contrast` |
| applications, picture | `edge` (null when no live relation exists), `order`, `draw` (arcs that cover every step once, in order), `choices` (what a reader supplies, tied to a participant or a comparison), `coefficients` (a space with `field`, `symbol`, `cells`, `action`, `value`, `unit`, `claim` and its `park` reason), `comparisons` (maps to another realization, with the choice they need), `split` (one floor as a sum, each part with its claim or base) |
| comparisons | `dimensions` (one row per subject, measured map, base, lane, unit, value, claim), `principles` (claims per record and principle) and `observation` (examples, recipes and their computed `outputs`). Rows quote claims, and outputs are recomputed by atlas-core. In an observation `claims` are the general statements used, `results` the claims that state its values (one per example, or one for the pair), and `path` is its Route card: `same`, `forgot`, `back` and one chip per principle |
| comparisons, `circuit` | `binding` (the chart and the identity that the anchor has there), `links` (one chart arrow each, with typed steps, slots, scope and the anchor's own claims as witness), `paths` (two ways between the same ends), `newforms` (a calculated form for each example), `empty` (a position without evidence, and the claims about another record that do not count) |
| comparisons, `inclusions` | `universe` and `classes` (properties of the objects of one universe, and a groupoid outside of it), `examples` (`in` is true or false for a class, and silent where no claim is made), `links` (typed steps with slots: two memberships, a functor, its value at the anchor, and the inclusions), `overlaps` (one example for each of the four cases, `both` is null while nobody has decided), `functor` (its name, its value and the claims on four facts), `order` (every line that no other lines imply), `layout` (drawn rectangles and points, which the builder compares with the examples) and `stops` |
| comparisons, `square` | `relation` and `entries` (a line for the reader and its two ends), `fixture` (the review fixture that gives the steps their types, roles and results), `terms` (every input and result with its kind, a record or a local name), `steps` (one witness each), `nodes`, `arrows` (each draws a step or cites claims) and `layout`, `members` (the curves of the family that are drawn), `worked` (the claims of the example, and its `numbers`, which the builder calculates from the fixture) and `stops`. A stop with a `change` alters one thing. `breaks` names the step that then fails first, and `fails` says how |
| measurements | subject and lane with either `value`, `base` and `claim`, or a park `state` (undefined, na, infinite, unreviewed) with `reason` and `source` |
| lanes | name, rank and domain of the lanes used, copied from LANES.md |
| claims | every claim cited, plus its prerequisite closure, with hypotheses, source and both statuses |

The generator rejects unresolved IDs, duplicate roles, a tuple out of order, a term used before it is constructed, mismatched bases, a witness about another relation, a claim on the relation that the steps omit, any difference from the R05 row, dependency cycles, a claim that disagrees with `records.json`, and an answer without a claim or source. A result claim must concern the example's own equation, through `domain`, and must state the calculated value and point count. Where nothing was measured no chip may say kept, changed or gained. `check_data.py` fails when the file is stale. `ATLAS_APPLICATIONS_DIR` points the self-test at broken copies.

An application stays in the preview until its `reviewer` is named. Projection membership accepts nothing. Atlas-core licenses a step only when its witnesses and all their prerequisites are established and at least reviewer-ready. After a claim or application change run `build_review_view.py`, `build_evidence_view.py`, `build_bundle.py`, then `check_data.py`.

## Validation contract (scripts/check_data.py)

Referential integrity: every chart edge endpoint is a world of its chart; every dot `ref` and route `ref` resolves to records.json; every view list entry resolves; every relations edge endpoint resolves. Shape: five chips per route step; principles.json cycle orders are 1..n without gaps; wheel records have, for each principle, either a usable measurement or a park reason; |value| ≤ divisor for wheel display. Raw uniqueness: duplicate IDs are detected on the raw lists, before any keying into maps, for records, principles, lanes, sameness notions, relation edges, chart edges, decision events, crosswalk keys and claim IDs. 0.1.1: the decision log replays under the invariants above; crosswalk and claim entries check vocabulary, required reasons, reviewer-on-accept and reference resolution (through redirects where stated); chart `support` fields resolve. Exit nonzero on any failure; counts printed for the ledger. `scripts/check_data_selftest.py` runs the validator against deliberately broken copies and confirms each expected error names the offending ID; extend it with every new validator. The validator honors `ATLAS_DATA_DIR` for test copies.
