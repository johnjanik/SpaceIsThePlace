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

An open atlas of mathematical objects you can fly through: in a browser, and on a headset over WebXR. An elliptic curve is a tile you can pick up. The Langlands worlds are regions with labeled crossings. And the design rule that governs everything: **every displayed value carries its evidence, its hypotheses, and an honest marker of how well we actually know it.**

Four views over one body of data:

- **Scaffold.** Objects on floors by typed dimension, under a lane you choose (real, complex, Krull, stack, Hausdorff, spectral). The Cantor set sits at 0 as a topological space and at log 2 / log 3 under its middle-thirds metric; the atlas refuses to average the two. BGL₂ sits at −4, because stack dimension is negative and pretending otherwise would be a lie.
- **World charts.** Ten curated charts of incarnations. One identity, say the quadratic sign motive of ℚ(i), renders as a constellation: a dot per world where it has a reviewed manifestation, dashed where conjectural, with an explicitly empty socket where nobody has curated the answer yet.
- **Route.** A guided tour from a single prime to the adèle class space. Every crossing shows a traversal diff: what stayed the same, what was forgotten, and what extra choice would let you go back.
- **Lens wheel.** Five principle axes (Structure, Symmetry, Dimension, Classification, Realization) span SO(5); a jog wheel rotates which three you see, with exact detents and a live legibility readout.

Epistemic marks are uniform everywhere: established renders solid, conjectures render dashed and never merge with established values, theorems carry scope chips, research proposals render as ghosts, and a missing value parks with a stated reason. Chart edges show their evidence state in place: ✓ with a claim count when supported, `nav` when purely navigational, ○ when unreviewed.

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

## How it works underneath

`data/` is the single source of truth, validated on every change by `scripts/check_data.py` (schema in [data/schema/SCHEMA.md](data/schema/SCHEMA.md), version 0.1.1):

- **Records, charts, routes, views**: the authored JSON the app renders.
- **The claim stream** (`data/claims/claims.jsonl`): one independently contestable assertion per line, with subject, hypotheses, source, mathematical status, and editorial status. The theorem's status and the atlas's bookkeeping are separate fields on purpose.
- **The crosswalk** (`data/review/crosswalk.jsonl`): maps manuscript mentions to records, each with an honest resolution state.
- **The identity decision log** (`data/decisions/log.jsonl`): replayable events (baseline, register, alias, merge, split, retire, revert). Retired IDs redirect and are never reused; a logged ID that silently vanishes fails validation.

The deep rules live in [docs/DATA_STRUCTURE.md](docs/DATA_STRUCTURE.md) (the typed graph and the sameness tower: **identified** needs a witness path, **distinguished** needs an invariant that descends, everything else reports **open**; no theorem from adjacency, from a cluster, or from an absence of observed merging) and [docs/DESIGN_FREEZE.md](docs/DESIGN_FREEZE.md).

Current state (21 December 2026): 795 of 795 manuscript intake rows linked, 758 draft review records, 44 live atlas records, 250 claims in the stream (227 proposed, 23 blocked with reasons), 11 of 40 chart edges evidence-backed. The number of claims a human has accepted so far is small and deliberate: review is the open work.

## What needs doing

The work is cut into packets, each sized for one contributor (human, model, or both), in [docs/POST_PILOT_WORK_PLAN.md](docs/POST_PILOT_WORK_PLAN.md):

- **C01 to C13**: review the ten charts edge by edge: what does each drawn arrow actually assert, under which hypotheses, citing what, and what does its reverse reading mean?
- **R01 to R10**: consistency work: family indexing, classifier foundations, the blocked measurements, inference auditing, and eventually a bounded release.

Before picking one, read [docs/review/DISPATCH_READINESS.md](docs/review/DISPATCH_READINESS.md): a verified map of which packets are startable today, what each is missing, and which decisions only the project owner can make. Open a GitHub issue claiming a packet, and say whether you bring eyes, proofs, tokens, or GPUs. Mathematicians who only want to attack something are welcome too: try to collapse two records the atlas distinguishes, or separate two it identifies. Either result is a prize.

## Contributing with an LLM

This project treats models as first-class proposers and nothing more. The contract, enforced by the validator:

1. **Every entry records its author.** Claims, crosswalk components and decision events carry `proposer: {kind: human | llm | script, name, date}`. Your model's name goes in the record, permanently.
2. **A model may propose; only a named human accepts.** Nothing reaches `accepted` status without a `reviewer: {name, date}`. The validator rejects violations before any human reads them.
3. **Drafts never touch the streams.** Point your model at a packet; it writes one draft file under `docs/review/charts/` (contract in [docs/review/charts/README.md](docs/review/charts/README.md)) using local labels like `c01-a` instead of real claim IDs. A single integrator mints IDs against current main and publishes atomically: claim, exact-edge support reference, card correction, tests, regenerated bundle and inventory, in one commit.
4. **Malformed output bounces at zero human cost.** `python3 scripts/check_data.py` validates everything; `scripts/check_data_selftest.py` (38 deliberately broken copies) proves the validator itself. Run both before opening a pull request.

So "lending tokens" means literally that: run your model over a packet's sources, have it emit the draft packet with proposed claims, and open a PR. The review stream to date was largely drafted this way, by more than one vendor's model, with every proposal awaiting named human judgment.

## Reviewing and signing off as a human

Humans hold four roles ([docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md](docs/CANONICALIZATION_AND_CONSISTENCY_PLAN.md) §6): the **curator** drafts, an independent **mathematical reviewer** checks scope and sources, the **maintainer** integrates and tests, and the **owner** accepts against a named revision. To review:

1. Pick a packet file in `docs/review/` and its claims in the stream (each claim's `source` field points to its evidence; `docs/review/PILOT_01` through `_08` show the finished form).
2. Check the mathematics as stated: the hypotheses, the cited source at the selected parameters, the reverse reading, the counterexample or boundary case. Disagreement is first-class: competing readings get recorded side by side with the test that separates them.
3. Sign off by having the integrator set `editStatus: accepted` with your name and date in the `reviewer` field, in one commit. Identity decisions (merges, splits, registrations) are the same: an event in the decision log with you as reviewer. The log replays from its baseline on every validation, so history is never silently rewritten.
4. A rejection is recorded, not discarded, and a blocked claim with its reason is a finished state until the blocking decision is made.

What a reviewer never has to do: trust a model. Every number in the atlas traces to a claim, every claim to a source, and every acceptance to a person.

## Repository map

| Path | What |
|---|---|
| `data/` | The atlas: records, charts, routes, views, claim stream, crosswalk, decision log, schema |
| `docs/` | Registers, work plans, design freeze, lane registry, review packets under `docs/review/` |
| `packages/atlas-core` | Pure TypeScript mathematics and validation, with a pinned regression suite |
| `packages/atlas-web` | The 3D app (three.js via IWSDK, WebXR) with integration and emulated-headset suites |
| `scripts/` | Validators, generators, and the per-pilot regression checks |
| `prototypes/` | The retired design-phase prototypes, kept for the record |

MIT licensed. The name is borrowed, with love, from Sun Ra. He was right in general; this project just insists on coordinates, and on evidence for every one of them.
