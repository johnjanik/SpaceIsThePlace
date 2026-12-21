# Proposal · the Stacks Project as a corpus sidecar

**21 December 2026 · Status: proposed, authorizes nothing** · Probe tooling: [`scripts/stacks_corpus_probe.py`](../../scripts/stacks_corpus_probe.py) · [ET registry](GPT_PROPOSAL_ET_REGISTRY.md) · [Schema](../../data/schema/SCHEMA.md)

Proposer: llm (Claude), from a measured probe of [stacks/stacks-project](https://github.com/stacks/stacks-project) (shallow clone, 21 December 2026). Question answered: can the atlas data model organize the whole Stacks Project, and if anything is missing, what compatible model does the corpus itself dictate?

## Measured shape of the corpus

From `tags/tags` and the LaTeX sources: **21,489 parsed permanent tags across 169 chapters** (9 unparsed legacy labels), distributed as

| Environment | Count | Atlas counterpart |
|---|---:|---|
| lemma | 12,628 | claim (subject: the governing predicate record) |
| proposition · theorem | 334 · 228 | claim |
| definition | 1,740 | record (predicate or object-class card) |
| situation | 124 | hypothesis context (claim `hypotheses`; ET02 binding context) |
| section · subsection | 3,388 · 34 | navigation families (the R02 pattern) |
| remark · example · exercise | 1,032 · 459 · 385 | corpus items, promotable case by case |
| equation · item | 686 · 436 | locators inside their parent, no standalone counterpart needed |

Two structural facts make the corpus unusually compatible. Tags are permanent and never reused, which is our ID policy with no redirects ever needed on their side. And cross-chapter references carry full prefixed labels in the source, so the proof-dependency DAG is mechanically extractable: the probe resolves every `\ref{}` in a statement and proof to tags. Worked sample, straight from the probe:

```json
{"tag": "01W6", "kind": "claim-candidate", "env": "lemma", "chapter": "morphisms",
 "name": "image-proper-scheme-closed", "statement": "Suppose given a commutative diagram…",
 "dependsOn": ["01KS", "01W3", "01W4", "01W5"],
 "source": "https://stacks.math.columbia.edu/tag/01W6",
 "mathStatus": "established", "editStatus": "draft",
 "proposer": {"kind": "script", "name": "stacks_corpus_probe", "date": "2026-12-21"}}
```

That line already speaks our field vocabulary: subject-to-be-assigned claim, hypotheses in the statement, permanent source locator, recorded script proposer, and the two-status split doing exactly its job (the mathematics is established; the mapping into our graph is an unreviewed draft).

## Does the current model accommodate? Semantically yes, wholesale no

**What fits with no change:**
- Definitions are records; 001C, the very first tag we ever cited, is the faithful-functor definition at the heart of the sameness amendment.
- Lemmas, propositions and theorems are claims with `dependsOn`; the proof DAG lands in a field that already exists and is already validated.
- The morphism-property lattice (proper = separated + finite type + universally closed, and its hundreds of relatives) is ET01 predicate-subclass edges, which the adopted registry explicitly scoped to predicates, with each implication's proving lemma as the citation.
- The two-status split carries the key epistemic fact: peer-reviewed corpus (`mathStatus: established`), unreviewed import mapping (`editStatus: draft`); no human signs anything merely by importing.
- Sections and chapters are navigation scope, the same role the T-families play.

**What does not fit, and the accommodation:**
1. **Scale versus the eager app.** All app-facing `.json` under `data/` is eagerly bundled and budgeted (8 MB). Roughly 13,000 claim-candidates plus 1,740 record-candidates would be 15 to 25 MB of corpus. The accommodation already exists as a convention: **`.jsonl` sidecars are invisible to the bundle and the web glob by construction**. The corpus lives at `data/corpus/stacks/*.jsonl`, generated, never authored, freshness-guarded like `review.json`, and the app never loads it.
2. **Dependency namespace.** Our `dependsOn` resolves within the CLM stream; corpus items depend on tags. Rule: corpus items keep tag-space dependencies; a *promoted* claim cites its Stacks tag in `source`, and promotion of a dependency closure is a choice, not an obligation. If a reviewed need for machine-readable external dependencies on live claims appears, that is one optional field (`externalDeps`) added by dated registry-style revision, not now.
3. **Promotion, not import.** The 795-row coverage matrix is the precedent: an external corpus fully indexed, selectively promoted through crosswalk, `register` events and claims. Stacks becomes a second intake source, three orders larger and machine-readable, under the same pipeline. Wholesale import into the live graph is explicitly not proposed.

## The extracted, compatible corpus schema

One JSONL item per tag: `tag` (permanent ID), `kind` (record-candidate · claim-candidate · context-candidate · navigation · corpus-item), `env`, `chapter`, `name`, `statement` (LaTeX), `proof` presence, `dependsOn` (tag space), `source` (canonical per-tag URL), `mathStatus`, `editStatus`, `proposer` (script). Generated deterministically by the probe's extraction path from a pinned checkout SHA recorded in the file header; regeneration must be byte-identical for the same SHA.

## First fruit: the probe already audited us

Checking our own citations against `tags/tags` found two defects in the adopted ET registry's reference guide, now corrected inline and in `edgetypes.json`: Tag 072J (cited as "elliptic curves over a base") is actually the introduction's preliminary section; the intended tag is **072K**, the moduli stack of elliptic curves. And 01KA's description is properly "valuative criterion of universal closedness", with **Tag 0060** added for the specialization preorder that ET05 relies on. A corpus sidecar makes this audit continuous: every Stacks citation in the atlas becomes a checkable reference against `tags/tags`, and a validator can fail on any citation whose tag does not exist or whose label drifted from the stated description.

## Decision (21 December 2026)

The owner adopted the **depth-capped pilot**: seeds are every cited tag, closure at direct dependencies, with full closure available later if it earns its keep. Implemented the same day: `scripts/build_stacks_corpus.py` (deterministic, pinned to upstream `c3044306` of 2026-12-16), `data/corpus/stacks/` (21 seeds, 30 items, zero unextracted after handling titled environments), the citation audit and corpus consistency checks in `check_data.py`, and three validator self-test cases. The sections below describe the fuller path beyond the pilot.

## Adoption path

1. Owner direction on scope: full-corpus sidecar, or the dependency closures of tags the atlas already cites (around a few hundred items) as the pilot.
2. Extend the probe into `scripts/build_stacks_corpus.py` with a pinned-SHA header and a freshness check; add the citation-audit validator (every `stacks.math.columbia.edu/tag/X` and `Tag X` in `data/` must exist in the corpus index).
3. Promotion follows existing contracts: crosswalk components for mentions, `register` events for records, claims with named human reviewers; the C and R packets consume Stacks items as citations exactly as they do today, now resolvable.
4. Licensing: the Stacks Project is GFDL; storing statements verbatim in a sidecar requires carrying its license notice in `data/corpus/stacks/`, which the proposal includes. Tag IDs, labels and our own mappings are unencumbered.

Until the owner accepts a scope, this document binds nobody and changes nothing beyond the two citation corrections, which stand on their own evidence.
