# Mathematical ontology · pilot 1

The [intake matrix](COVERAGE_MATRIX.md) indexes manuscript mentions. The pilot register gives each mathematical referent a permanent short ID. A link means “examines this aspect of the row”. It does not resolve the whole row. Several records can share a source and a record can occur on several floors. Preserve IDs through renaming. Record a redirect for a merger and new IDs for a split: since schema 0.1.1 these are events in `data/decisions/log.jsonl`, replay-validated by `scripts/check_data.py` (formats in [SCHEMA.md](../data/schema/SCHEMA.md)).

## Reading the register

* **ID / kind** distinguishes objects, families, classifiers, constructions, invariants and proposals. **Intake** preserves the originating ledger IDs. For new examples use the nearest broader scope and state the specialization.
* **MSC2020** gives one primary subject followed by optional secondary subjects from the [repository edition](msc2020_mathematics_subject_classification_system.pdf). These are editorial choices for this use of the object. A subject code cannot determine a classifying functor, an isomorphism or a dimension.
* **Range** is a line above some of the tables. It gives the general definition and says which case the table takes or in which generality the table holds. What the introduction of a page fixes, such as a base, a space or a group, applies except where a Range line, a row or a paragraph names its own.
* **Structure** fixes the variant, base and relevant maps. **Symmetry** distinguishes automorphisms, actions and stabilizers. **Dimension** names the convention. Rank, degree, cardinality and period are separately labelled data. A dash means no dimension selected for this comparison.
* **Classification** states what distinguishes examples or what a classifier represents, with its equivalence relation. **Realization** specifies what is extracted or forgotten. Links to other IDs express directed comparisons only in the stated scope. Contravariance and passage to isomorphism classes must be explicit.
* **Evidence** belongs to the claim. Use the pilot notes for derivations, references and the four language assessments. A construction can have conjectural comparisons. Every proposal stays outside theorem paths.

## Review policy

First pass by Codex, 2026-12-19. Each linked record is a draft under review, including its MSC assignment. Human sign-off remains open. Lean status is unassessed. A missing comparison is unknown. Inapplicability requires a reason. Record decisions separately for structure, symmetry, typed dimension, classification, realization and each language. Require sources and hypotheses for every accepted comparison, plus reviewer and date. Track formal verification independently. See [the gates](WORK_PLAN.md).

The initial scope is the eight M1 tests. Coordinates, implementation and proof automation are outside this pass.
