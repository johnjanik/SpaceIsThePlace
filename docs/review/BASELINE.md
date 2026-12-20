# WP0 · First canonicalization baseline

20 December 2026 · [Coverage](../COVERAGE_MATRIX.md) · [Plan](../CANONICALIZATION_AND_CONSISTENCY_PLAN.md)

Input commit `ce8ef1f9c5049e5a0b75e0b1bbee9e4e2065152204680b6f2ca26af6aa1c93d8` on main, schema 0.1.1. The §2 decision is already accepted. Its sign-off covers the sameness rule only.

## Reproduction

I reconstructed the validation inputs in a separate directory using GitHub file reads at the pinned revision for the manuscript, matrix, validators, schema, JSON data, empty review streams and bundle. Supporting review documents and the classification PDF also draw on existing workspace copies. This was a targeted reproduction, not a clean Git checkout. Recheck the entire source inventory against a clean checkout before closing WP0.

| Command | Result before edits |
|---|---|
| `python3 scripts/check_coverage.py` | 795/795 linked, 758 drafts, 1,722 MSC assignments, 522 distinct codes |
| `python3 scripts/check_absolute_candidate.py` | 6 passed |
| `python3 scripts/check_data.py` | 34 records, 5 principles, 7 app lanes, 12 sameness notions, 6 relations, 10 charts with 40 edges, 9 route steps, 10 wheel records, 16 scaffold placements + 3 in gutter. Bundle matched. Zero decisions, components and claims. |
| `python3 scripts/check_data_selftest.py` | 21 passed, 0 failed |

## Proposed decision-log baseline

The following sorted list is the proposed successor set for the first baseline event, with no predecessors. Recompute from the raw records and check duplicates before recording it. Schema 0.1.1 requires an accepted first event with named human review. Leave the log empty until that decision. No IDs retire.

```json
["A02","A03","A04","A05","A07","A08","A09","A10","A12","B03","B04","C01","C02","DG11","E01","E02","E03","E04","E06","F01","F02","F03","H01","H02","LEs","M04","M05","M07","M08","MA10","R04","Z20","fE","h1E"]
```

## Source reconciliation

The original note at lines 396 and 544 places finite sets on the ground floor and discusses finite-dimensional operator algebras. Preserve the qualification in the manuscript at lines 430–437. Only the commutative portion gives finite sets by characters. The Cantor examples at lines 572 and 587 require distinct measurements. The X06 diagram transcription, other formula-level names and the three papers still need a complete comparison. The following hashes identify the actual inputs used or inventoried, including materials outside Git.

| Input | SHA-256 |
|---|---|
| Space is the Place.md | `10140f1bcf4f47da688a1f12f853e50a2a12cb8d8c6549e86abdb43df9f444a4` |
| universe.webp | `bcc0c53a758557c5927ac0c71dadbd816a51ffb9e11b955f3a8c7ecfb10ba7fd` |
| 01-shtukas-over-spec-z.pdf | `9288b5471eaed7db31e592e826bb8657de0a37c0e0dedf5f15ee6d3413ad3ba1` |
| 02-arithmetic-gaussian-geometry.pdf | `fa87003ce5d84b22f018476cfcfda2324f18825fde205bb62a92a6b8d8f63c9f` |
| 03-absolute-motivic-geometry.pdf | `d95ffbd2ea8fadf49d4a87caa20f965cb23d4b58eb0fda92faef43ca1a61baf5` |
| SpaceIsThePlace.tex | `27660f6cd4bd34a979c75b45d8457e5c819ff3a95766c3c8a116597daf2eaf99` |
| msc2020_mathematics_subject_classification_system.pdf | `fa1c8aab782bd6b343d9cfc7403ce2f9cd583d7846fa53c8396836240d973ae9` |
| COVERAGE_MATRIX.md | `4b69b8eb0cd9087888b83550ea3f074e0c539aa5d629e0906fdafe8f29096e38` |
| check_absolute_candidate.py | `0983dfff24a6f052afd6a4b7f4ff4e59e40aaf80e6ad5cc2dbfbfc2e1ed2db02` |
| check_coverage.py | `033b41dfee7badffacb22f206c6b7ffdac74bcc24c1d3ba7254f61fb46ca519c` |
| check_data.py | `cbd675b847a7a51804addca69d9c2c952e29bb2adea98988144f5e0c58bece10` |
| check_data_selftest.py | `4929c0b72e86b18c759ef0be5ad281661629876409ff2a8696b66a8aaef656bd` |
| bundle.js | `ab2bd64df4382f73586eacb207e9a206f7c9114066680611cae72d81b1ced9b0` |

For each subsequent review snapshot compare the three JSONL counts separately from the intake totals. Do not infer a complete source audit from a passing link check.
