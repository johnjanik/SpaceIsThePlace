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
- **World charts.** Follow one identity through different mathematical settings. The quadratic sign motive of ℚ(i) is a worked example. Empty positions mark gaps in our coverage.
- **Route.** Follow a prime to the adèle class space. Inspect what each step preserves, what it forgets and what a return journey would require.
- **Lens wheel.** Rotate the display among Structure, Symmetry, Dimension, Classification and Realization. These five questions guide exploration. Visual distance carries no mathematical implication.

Solid and dashed marks distinguish established and conjectural mathematics. A claim count tells you there is evidence to inspect. Human approval is tracked separately.

**Space Is The Place is an independent project. We are not affiliated with or endorsed by the [Stacks Project](https://stacks.math.columbia.edu/).** We aim to support its work by directing readers to the original mathematics, checking references and sharing useful corrections with its authors. We welcome [collaboration and contributions](#how-to-contribute).

## Run it

```bash
cd packages/atlas-web
npm install
npm run dev
```

Then open http://localhost:8082. Keys 1 to 4 switch views; drag orbits, scroll zooms, Ctrl/Cmd+scroll turns the lens, click selects. For a Quest over the LAN (WebXR needs HTTPS off-localhost):

```bash
ATLAS_IWSDK_PLUGIN=1 npm run dev:lan
```

and browse `https://<server-ip>:8082` in the headset browser, accepting the self-signed certificate once. Details in [packages/atlas-web/README.md](packages/atlas-web/README.md).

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

**Snapshot, 24 December 2026.** The atlas has 44 live records and 10 world charts. All 44 records have direct claims and all 40 chart edges have claim references. Three physical comparisons carry explicit blocks on theorem use. The [review summary](data/views/review.json) lists 354 claims, with 325 proposed, 29 blocked and none yet accepted by a human reviewer. An established theorem can still be awaiting review of how we use it.

The [measurement review](docs/review/charts/r-04.md) distinguishes demonstration coordinates from measurements. The inspector labels provisional values and subgroup dimensions. Coverage counts include blocked claims.

## Working with the Stacks Project

We use [permanent Stacks tags](https://stacks.math.columbia.edu/tags) to make definitions and hypotheses easy to check. For example, [dimension at a point of an algebraic stack](https://stacks.math.columbia.edu/tag/0AFN), [dimension of a quotient stack](https://stacks.math.columbia.edu/tag/0AFR) and [relative fiber dimension](https://stacks.math.columbia.edu/tag/0DRG) answer different questions.

The [corpus pilot](docs/review/PROPOSAL_STACKS_CORPUS.md) keeps a pinned reference collection outside the app bundle. Its index contains 21,489 tags. The [extract](data/corpus/stacks/corpus.jsonl) contains 23 cited seeds and nine additional direct references. Sections provide navigation titles. A reference in a statement or proof alone cannot establish a logical dependency. Importing an entry confers no atlas identity or approval.

We hope eventually to offer a visual way to explore the whole Stacks Project. For now, the pilot connects a small selection of source material to the review process while we concentrate on the existing atlas.

## How to contribute

- **Report an atlas error.** [Open an issue](https://github.com/johnjanik/SpaceIsThePlace/issues/new) with the record or claim ID, the problematic statement, the relevant tag or other primary reference, and your proposed correction. A counterexample with the base field and hypotheses specified is particularly useful.
- **Review mathematics.** Choose a claim in the [chart inventory](docs/review/CHART_INVENTORY.md) or a packet in the [work plan](docs/POST_PILOT_WORK_PLAN.md). Check the direction of the map, the hypotheses and what survives passage to another realization. A written review is welcome without any code.
- **Contribute code or data.** Start with the [design conventions](docs/DESIGN_FREEZE.md) and [packet guide](docs/review/charts/README.md). Coordinate larger changes in an issue. Open a pull request with a focused example, the evidence and a regression test. Regenerate affected views and the bundle with their source changes.
- **Help the Stacks Project directly.** For a correction to the upstream text, follow its [official contribution guide](https://stacks.math.columbia.edu/contribute). You can comment on the relevant tag page with a suggested change. Please also tell us if an atlas entry depends on the passage.

Run these checks from the repository root before submitting data changes.

```sh
python3 scripts/check_data.py
python3 scripts/check_data_selftest.py
python3 scripts/check_chart_inventory.py
```

The [schema](data/schema/SCHEMA.md#stacks-corpus-integrity--22-december-2026) explains how to regenerate the corpus from an upstream checkout. The validator checks references and consistency. A mathematical reviewer determines whether the source actually proves the claim in its stated scope.

## Contributing with an LLM

This project treats models as first-class proposers and nothing more. The contract, enforced by the validator:

1. **Every entry records its author.** Claims, crosswalk components and decision events carry `proposer: {kind: human | llm | script, name, date}`. Your model's name goes in the record, permanently.
2. **A model may propose; only a named human accepts.** Nothing reaches `accepted` status without a `reviewer: {name, date}`. The validator rejects violations before any human reads them.
3. **Drafts never touch the streams.** Point your model at a packet; it writes one draft file under `docs/review/charts/` (contract in [docs/review/charts/README.md](docs/review/charts/README.md)) using local labels like `c01-a` instead of real claim IDs. A single integrator mints IDs against current main and publishes atomically: claim, exact-edge support reference, card correction, tests, regenerated bundle and inventory, in one commit.
4. **Run the checks above.** Extend the negative fixtures when adding a validation rule. Include any unresolved mathematical question in the review packet.

## Reviewing and signing off as a human

Humans hold four roles ([docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md](docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md) §6): the **curator** drafts, an independent **mathematical reviewer** checks scope and sources, the **maintainer** integrates and tests, and the **owner** accepts against a named revision. To review:

1. Pick a packet file in `docs/review/` and its claims in the stream (each claim's `source` field points to its evidence; [Pilots 1–2](docs/review/PILOTS_01_02.md) through [Pilot 8](docs/review/PILOT_08.md) show the finished form).
2. Check the mathematics as stated: the hypotheses, the cited source at the selected parameters, the reverse reading, the counterexample or boundary case. Disagreement is first-class: competing readings get recorded side by side with the test that separates them.
3. Sign off by having the integrator set `editStatus: accepted` with your name and date in the `reviewer` field, in one commit. Identity decisions (merges, splits, registrations) are the same: an event in the decision log with you as reviewer. The log replays from its baseline on every validation, so history is never silently rewritten.
4. A rejection is recorded, not discarded, and a blocked claim with its reason is a finished state until the blocking decision is made.

Follow the evidence links and flag missing or ambiguous support, even when the validator passes.

## Repository map

| Path | What |
|---|---|
| `data/` | The atlas: records, charts, routes, views, claim stream, crosswalk, decision log, schema |
| `docs/` | Registers, work plans, design freeze, lane registry, review packets under `docs/review/` |
| `packages/atlas-core` | Pure TypeScript mathematics and validation, with a pinned regression suite |
| `packages/atlas-web` | The 3D app (three.js via IWSDK, WebXR) with integration and emulated-headset suites |
| `scripts/` | Validators, generators, and the per-pilot regression checks |
| `tools/names` | How the pages of packet [R09b](docs/review/charts/r-09b.md) are made: a [guide](tools/names/README.md), the finished texts and the scripts |
| `prototypes/` | The retired design-phase prototypes, kept for the record |

Atlas code is MIT licensed. Extracted Stacks Project material is covered separately by its [notice](data/corpus/stacks/NOTICE.md) and [GNU Free Documentation License](data/corpus/stacks/COPYING-stacks). The name is borrowed, with love, from Sun Ra. He was right in general; this project just insists on coordinates, and on evidence for every one of them.
