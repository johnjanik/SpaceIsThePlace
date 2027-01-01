<div align="center">
    <picture>
        <source media="(prefers-color-scheme: dark)"
            srcset="artwork/motive.png" />
        <img src="artwork/motive.png"
            title="motive" alt="motive" width="420" />
    </picture>
    <p>
        Space Is The Place
        <br>
        An interactive atlas of the mathematical universe.
    </p>
</div>

## What this is

Explore mathematical objects in a browser or a WebXR headset. Our immediate goal is to visualize the current roster of objects and make every displayed relationship traceable to its mathematical meaning, hypotheses and evidence.

- **Scaffold.** Choose a dimension convention. An elliptic curve over the complex numbers has complex dimension one and underlying real dimension two. The classifying stack of GL₂ has stack dimension −4.
- **World charts.** Follow one identity through different mathematical settings. The quadratic sign motive of ℚ(i) and an elliptic curve over ℚ are worked examples. Empty positions mark gaps in our coverage.
- **Route.** Follow a prime to the adèle class space. Inspect what each step preserves, what it forgets and what a return journey would require. Three more routes follow an elliptic curve.
- **Lens wheel.** Rotate the display among Structure, Symmetry, Dimension, Classification and Realization. These five questions guide exploration. Visual distance carries no mathematical implication.

On the world charts a solid arrow stands for established mathematics. A dashed one stands for a program that is open as a whole, also where a part of it is proved. The mark `[scope]` says that the card of the arrow names the limits of its statement. The line Status on the card says whether the statement is proved within these limits, and a more general one can still be open. Two solid arrows of the physics chart carry this mark and are predictions without a proof, see [below](#how-the-atlas-represents-mathematics). In the guided walks a dashed line can also mark the second of two curves or of two ways.

A ✓ with a number counts the claims behind an arrow and tells you that there is evidence to inspect. It is no sign of approval, which is tracked separately.

**Space Is The Place is an independent project. We are not affiliated with or endorsed by the [Stacks Project](https://stacks.math.columbia.edu/).** We aim to support its work by directing readers to the original mathematics, checking references and sharing useful corrections with its authors. We welcome [collaboration and contributions](#how-to-contribute).

## Status on 1 January 2027

The atlas started from a [manuscript](docs/SpaceIsThePlace.tex) that lists mathematical spaces, what classifies them and how they compare. Every name in it has an entry now, the viewer runs, and the review by people comes next. Language models drafted the definitions and the claims. The owner of the project, John A. Janik, has accepted the identities of the 44 records, which fixes what each ID stands for. Two of them, A12 and MA10, stand for constructions without a settled definition. No review by a mathematician is recorded yet, and no mathematical statement is accepted.

<!-- snapshot -->

| In the atlas | Number | State |
| --- | --- | --- |
| [Names from the manuscript](docs/COVERAGE_MATRIX.md) | 795 | 759 resolved, 21 partial, 14 ambiguous, 1 out of scope |
| [Definitions and notes](docs/COVERAGE_MATRIX.md#45-master-families) behind these names | 798 | drafts by language models on 157 pages. 722 of them define a name |
| [Records](docs/review/RELEASE_IDS.md) in the viewer | 44 | 44 identities accepted |
| [Chart arrows](docs/review/CHART_INVENTORY.md) | 40 | in 10 charts. 33 have an established claim that is not blocked, 7 have none |
| [Claims](docs/review/RELEASE_CLAIMS.md) | 446 | 0 accepted, 407 proposed, 39 blocked |
| [Questions for a person](docs/review/REVIEW_QUEUE.md) | 72 | open, each with a recommendation. 7 drafts wait for a signature, and 12 more entries name texts to look up |
<!-- /snapshot -->

A record is one object in the viewer, such as the elliptic curve E01. A name is resolved when the repository defines it as generally as the manuscript uses it. It is partial when a part of the definition is missing, and ambiguous when several definitions fit. A claim states one fact with its hypotheses and its evidence, and it stays proposed until a named person accepts it. A blocked claim gives the reason why nobody should use it yet.

**What works.** You can find each of the 44 records with the search, explore most of them in the four views, see the numbers of the claims behind an arrow, and take [five guided walks](#five-guided-walks) around one elliptic curve. The walks show each claim with its hypotheses, its source and its state, and they carry the word preview until a reader signs them. For every other claim look up its number on the page with [every claim in words](docs/review/RELEASE_CLAIMS.md).

On the [adèle route](docs/review/charts/r-12.md), compare A05 with A07 to see when a prime orbit closes. Then compare A09 with A10 to see why a period alone cannot tell you how a coefficient returns.

For the proposed geometry over Spec ℤ, compare [Z20](docs/review/charts/r-15.md#z20), the local shtuka, with [A12 and MA10](docs/review/charts/r-16.md), the proposed global coefficient and its base. Their parked questions explain what a global construction would still have to supply. Blocked claims do not count toward principle coverage.

**What is tested.** On 1 January 2027 all 69 tests of the core, all 50 check scripts and all nine browser suites passed. The suites ran in Chromium with software rendering, and one of them enters an emulated Quest 3. For everything built since 22 December the tests in WebKit and on a physical iPad are still to be done. No session in a physical headset is recorded at all.

**What comes next.**

1. **Reading.** The [62 claims of a possible first release](docs/review/RELEASE_CLAIMS.md#a-possible-first-release) stand on two pages, [Pilot 5](docs/review/PILOT_05.md) and [C03](docs/review/charts/chart-03.md), and one number theorist can judge them. Their numbers lie between 0054 and 0332. They carry the first, the second and the fifth guided walk. The other two walks need 22 more. The [review queue](docs/review/REVIEW_QUEUE.md#7-readers) says what kind of reader every other page needs.
2. **Decisions.** The queue has every open question with an ID and a recommendation. The ambiguous names wait for a choice, and the drafts for a signature.
3. **First accepted claims.** A reader judges a claim, and the owner accepts it with the name of the reader, the date and the revision. The six relations between records get their types after a signature for the format and one for each relation. A walk loses its preview mark when its file names a reviewer.
4. **Later.** More content, tests in a physical headset, a public website and a project in Lean.

The [work plan](docs/POST_PILOT_WORK_PLAN.md#what-is-left-to-do) lists everything that is left to do, and the [coverage matrix](docs/COVERAGE_MATRIX.md) has the state of every name.

## Run it

There is no public website yet, so the app runs on your own computer. Get the files from [GitHub](https://github.com/johnjanik/SpaceIsThePlace) with git, or there with the button **Code** and then **Download ZIP**. You also need [Node](https://nodejs.org), which brings the command `npm`. Version 24 or later works, and so do 22.12 or later in series 22 and 20.19 or later in series 20. Then open a terminal in the folder of the project and type:

```bash
cd packages/atlas-web
npm install
npm run dev
```

Then open http://localhost:8082. Keys 1 to 4 switch views, drag orbits, scroll zooms and click selects. In the Wheel view a drag turns the axes and Ctrl/Cmd+scroll turns the lens. In the Scaffold view the keys `[` and `]` switch the dimension convention.

For a Quest over the LAN (WebXR needs HTTPS off-localhost) run this on Linux. On macOS the app stays blank with this plugin, and FreeBSD refuses it.

```bash
ATLAS_IWSDK_PLUGIN=1 npm run dev:lan
```

and browse `https://<server-ip>:8082` in the headset browser, accepting the self-signed certificate once. Details in [packages/atlas-web/README.md](packages/atlas-web/README.md).

### Five guided walks

Each walk begins at the elliptic curve E01 or at E04, the moduli stack of elliptic curves, and every step names its claims or its source. Start the app and open a link, or use the buttons on the cards of E01 and E04. A link opens its walk at one telling step, often in the middle. In the last four walks the buttons on the card and the keys `[` and `]` lead to the other steps. The key `b` closes the walk and leads back to the place where you opened it. After a link this is the card of E01.

| Question | Walk |
|---|---|
| What changes when a curve over ℚ becomes a complex one? | [Follow analytification to E02](http://localhost:8082/#anchor=E01&focus=E02&crossing=analytify&lane=complex) |
| Can two different curves look the same? | [Two curves, one shadow?](http://localhost:8082/#anchor=E01&compare=twist&observe=trace-5) |
| Which classes does the curve belong to, and what happens when its origin is forgotten? | [What kind of object is E?](http://localhost:8082/#anchor=E01&compare=inclusions&observe=forget) |
| How does a map to the moduli stack give the curve back? | [What does a point of the classifier mean?](http://localhost:8082/#anchor=E04&focus=E01&compare=classifier&observe=square) |
| How does the curve reach its L-function? | [E in the Langlands chart](http://localhost:8082/#anchor=E01&compare=langlands&observe=factor-5) |

The second, the fourth and the fifth walk also run as a route. To hide the walks, untick **Proposed crossings and comparisons** under **Evidence shown**. The charts and cards stay, and their claims are proposals too.

## How the atlas represents mathematics

Consider a pointed elliptic curve $E/\mathbb{Q}$. On screen you can travel from the [moduli stack of elliptic curves](https://stacks.math.columbia.edu/tag/072K) to an example. The classifying morphism goes from the base to the stack,

$$
\operatorname{Spec}\mathbb{Q} \longrightarrow \mathcal{M}_{1,1}.
$$

The stack, the curve, the classifying morphism and the navigation link have different roles. [Pilot 5](docs/review/PILOT_05.md#geometric-relations) explains the distinction. [CLM-0077](data/claims/claims.jsonl#L77) records the specific assertion and its hypotheses.

| Layer | What a reader can inspect |
|---|---|
| [Records](data/entities/records.json) and [measurements](docs/LANES.md) | Which object is under discussion, its context, and which dimension or invariant a value measures |
| [Relations](data/relations/edges.json) and [edge types](data/entities/edgetypes.json) | The difference between membership, a map, a construction, a specialization and a classification, including the roles of the participants |
| [Claims](data/claims/claims.jsonl) | One assertion per line with a subject, hypotheses, sources, dependencies, mathematical status and editorial status |
| [Sameness](docs/DATA_STRUCTURE.md) | Which equivalence is being tested. Identification needs a witness, distinction needs a separating invariant, and a missing comparison stays open |
| [Crosswalk](data/review/crosswalk.jsonl) and [identity log](data/decisions/log.jsonl) | How source mentions map to records and how registration, aliases, merges and splits change their identities |
| [Charts](docs/review/CHART_INVENTORY.md) and routes | Which claims support a displayed arrow and which links serve only for navigation |

The [registry](docs/review/GPT_PROPOSAL_ET_REGISTRY.md) defines twelve families of relations. [Schema 0.1.2](data/schema/SCHEMA.md) validates optional type references, their vocabulary and the required ambient family name for degeneration. The [R05 audit](docs/review/charts/r-05.md) proposes signatures for all six original relations. A [classification prototype](docs/review/PROPOSAL_R05_CLASSIF.md) checks a pointed pullback on the Weierstrass cover, including a quadratic twist. The live relations await independent review and migration.

All 44 records and all 40 chart arrows have claims. On [seven arrows](docs/POST_PILOT_WORK_PLAN.md#blocked-claims) every claim is blocked, and the ✓ stands there too. Three of them are predictions of physics, and two of these are still drawn solid. The other four belong to the absolute program. They need a [motivic dynamical Gestalt](docs/OBJECTS_22_ABSOLUTE.md#ma10) or [shtukas over Spec ℤ](docs/OBJECTS_22_SHTUKAS.md#ma07), and neither has a settled definition yet. An established theorem can still be awaiting review of how we use it.

The [measurement review](docs/review/charts/r-04.md) distinguishes demonstration coordinates from measurements. The inspector labels subgroup dimensions and all provisional values but two. The chart inventory counts blocked claims too. The table at the top of this page counts them on their own.

## Working with the Stacks Project

We use [permanent Stacks tags](https://stacks.math.columbia.edu/tags) to make definitions and hypotheses easy to check. For example, [dimension at a point of an algebraic stack](https://stacks.math.columbia.edu/tag/0AFN), [dimension of a quotient stack](https://stacks.math.columbia.edu/tag/0AFR) and [relative fiber dimension](https://stacks.math.columbia.edu/tag/0DRG) answer different questions.

The [corpus pilot](docs/review/PROPOSAL_STACKS_CORPUS.md) keeps a pinned reference collection outside the app bundle. Its index contains 21,489 tags. The [extract](data/corpus/stacks/corpus.jsonl) contains 23 cited seeds and nine additional direct references. Sections provide navigation titles. A reference in a statement or proof alone cannot establish a logical dependency. Importing an entry confers no atlas identity or approval.

We hope eventually to offer a visual way to explore the whole Stacks Project. For now, the pilot connects a small selection of source material to the review process while we concentrate on the existing atlas.

## How to contribute

- **Report an atlas error.** [Open an issue](https://github.com/johnjanik/SpaceIsThePlace/issues/new) with the record or claim ID, the problematic statement, the relevant tag or other primary reference, and your proposed correction. A counterexample with the base field and hypotheses specified is particularly useful.
- **Review mathematics.** Take the claims that belong to your field from the page with [every claim in words](docs/review/RELEASE_CLAIMS.md), or a page from the [list of readers](docs/review/REVIEW_QUEUE.md#7-readers). Check the direction of the map, the hypotheses and what survives passage to another realization. Send your review as an [issue](https://github.com/johnjanik/SpaceIsThePlace/issues/new) with the numbers of the claims, your name and the revision that you read. For the revision open the page on GitHub, press the key `y` and copy the address. No code is needed.
- **Contribute code or data.** Start with the [design conventions](docs/DESIGN_FREEZE.md) and [packet guide](docs/review/charts/README.md). Coordinate larger changes in an issue. Open a pull request with a focused example, the evidence and a regression test. Regenerate affected views and the bundle with their source changes.
- **Help the Stacks Project directly.** For a correction to the upstream text, follow its [official contribution guide](https://stacks.math.columbia.edu/contribute). You can comment on the relevant tag page with a suggested change. Please also tell us if an atlas entry depends on the passage.

Run these checks from the repository root before submitting changes. The first command runs every check script. It needs Python 3 without further packages, and `pdftotext` from Poppler.

```sh
bash tools/names/checks.sh
npm --prefix packages/atlas-core install && npm --prefix packages/atlas-core test
```

After a change that the app shows, build it and run its browser suites too. The [guide of the viewer](packages/atlas-web/README.md#integration-suite) has the commands, also for WebKit and for the emulated headset.

The [schema](data/schema/SCHEMA.md#stacks-corpus-integrity--22-december-2026) explains how to regenerate the corpus from an upstream checkout. The validator checks references and consistency. A mathematical reviewer determines whether the source actually proves the claim in its stated scope.

## Contributing with an LLM

This project treats models as first-class proposers and nothing more. The contract, enforced by the validator:

1. **Every entry records its author.** Claims, crosswalk components and decision events carry `proposer: {kind: human | llm | script, name, date}`. Your model's name goes in the record, permanently.
2. **A model may propose; only a named human accepts.** Nothing reaches `accepted` status without a `reviewer: {name, date}`. The validator rejects violations before any human reads them.
3. **Drafts never touch the streams.** A packet is one round of work with a page of its own. Point your model at a packet. It writes one draft file under `docs/review/charts/` (contract in [docs/review/charts/README.md](docs/review/charts/README.md)) using local labels like `c01-a` instead of real claim IDs. A single integrator mints IDs against current main and publishes atomically: claim, exact-edge support reference, card correction, tests, regenerated bundle and inventory, in one commit.
4. **Run the checks above.** Extend the negative fixtures when adding a validation rule. Include any unresolved mathematical question in the review packet.

## Reviewing and signing off as a human

Humans hold four roles ([docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md](docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md) §6): the **curator** drafts, an independent **mathematical reviewer** checks scope and sources, the **maintainer** integrates and tests, and the **owner** accepts against a named revision. To review:

1. Pick a packet file in `docs/review/` and its claims in the stream (each claim's `source` field points to its evidence; [Pilots 1–2](docs/review/PILOTS_01_02.md) through [Pilot 8](docs/review/PILOT_08.md) show the finished form).
2. Check the mathematics as stated: the hypotheses, the cited source at the selected parameters, the reverse reading, the counterexample or boundary case. Disagreement is first-class: competing readings get recorded side by side with the test that separates them.
3. Sign off by sending the numbers of the claims, your name, the date and the revision that you read. The owner accepts them, and the integrator sets `editStatus: accepted` with your name and the date in the `reviewer` field, in one commit that names the revision. Identity decisions (merges, splits, registrations) are the same: an event in the decision log with you as reviewer. The log replays from its baseline on every validation, so history is never silently rewritten.
4. A rejection is recorded, not discarded, and a blocked claim with its reason is a finished state until the blocking decision is made.

Follow the evidence links and flag missing or ambiguous support, even when the validator passes.

## Repository map

| Path | What |
|---|---|
| `data/` | The atlas: records, charts, routes, views, claim stream, crosswalk, decision log, schema |
| `docs/` | The manuscript, the [coverage matrix](docs/COVERAGE_MATRIX.md), the registers with the definitions, [work plan](docs/POST_PILOT_WORK_PLAN.md), [design freeze](docs/DESIGN_FREEZE.md), lane registry, review packets under `docs/review/` |
| `packages/atlas-core` | Pure TypeScript mathematics and validation, with a pinned regression suite |
| `packages/atlas-web` | The 3D app (three.js via IWSDK, WebXR) with integration and emulated-headset suites |
| `scripts/` | Validators, generators, and the per-pilot regression checks |
| `tools/names` | How the pages of packet [R09b](docs/review/charts/r-09b.md) are made: a [guide](tools/names/README.md), the finished texts and the scripts |
| `prototypes/`, `spike/` | The prototypes of the design phase and the first test of the WebXR toolkit, kept for the record |
| `CITATION.cff` | How to cite the project. Name the commit too, because the atlas still changes |

Atlas code is MIT licensed. Extracted Stacks Project material is covered separately by its [notice](data/corpus/stacks/NOTICE.md) and [GNU Free Documentation License](data/corpus/stacks/COPYING-stacks). The name is borrowed, with love, from Sun Ra. He was right in general; this project just insists on coordinates, and on evidence for every one of them.
