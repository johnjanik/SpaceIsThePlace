# R05 · Draft amendment: typed applications on a relation

23 December 2026 · Drafted by Claude · Independent mathematical reviewer unassigned · [R05](charts/r-05.md) · [first application](PROPOSAL_R05_CLASSIF.md) · [fixture](r05-applications.json) · [checker](../../scripts/check_application_contract.py)

**Status.** A draft for the owner. The freeze, the schema and the six live relations are unchanged. Acceptance takes two signatures: the owner's for the format, and a mathematical reviewer's for each application.

## Why the present format is too small

A relation has two ends and, since schema 0.1.2, an optional list of types. That list cannot say which curve, field or prime a step used, what stood between two steps, or which claim supports which step. All six relations need at least one of these. For `analytify` the curve over ℂ between base change and analytification has no place to stand. For `flowglue` the prime, the coefficient field and the Frobenius convention are part of the statement.

## The format

One application is one line in a new file `data/relations/applications.jsonl`. The signatures stand beside it in `signatures.jsonl`. Files of this kind are never bundled. The viewer keeps reading the generated evidence view.

| Field | Content |
|---|---|
| `id` | `<relation>/<name>`, local to its relation |
| `edge`, `display` | the relation and its two ends in drawing direction. Drawing direction is navigation |
| `scope` | base and every parameter the application fixes, such as a prime, a curve or an embedding |
| `terms` | every participant once: a live `record`, something `supplied` (a choice or a test object), or the output of a step. Each has a `kind` and, where it applies, a `base` |
| `steps` | in order: `id`, `type` from the registry, `recipe` when the type covers several constructions, `roles`, `out`, `witness`, and `variance`, `notion` or `level` where the signature asks for them |
| `limits` | what the application does not show, at least one line |
| `status`, `reviewer`, `proposer` | as for claims. `accepted` needs a named person |

A role with one value is named, and the order of names has no meaning. A role with a list is an ordered tuple. The two ends of a comparison are called `from` and `to`. Every registered notion of sameness is symmetric, so a swapped comparison states the inverse, which holds as well. A tuple whose entries have different kinds cannot be reversed unnoticed.

## Rules a program can check

| Rule | Broken copy that must fail |
|---|---|
| The relation exists and the display matches its two ends | reversed display |
| The type is registered and has a signature. Roles, tuple lengths and kinds match it | unknown type, extra role, reversed tuple, shortened tuple |
| Every term is bound once, and before its first use | steps in reverse order |
| Bases agree. Only a base change along a named map changes the base | wrong target, unchanged base |
| Variance is written exactly where the signature has one | wrong variance |
| A sameness step names a registered notion, a comparison names its level of equality | missing notion, unknown notion, missing level |
| ET05 names its family or compactification | tested on live data since 0.1.2 |
| Every step has a witness: an established claim that is not blocked, or a heading in a review | missing witness, blocked claim |
| A claim concerns this relation, a record in the step, or a chart arrow or route step | listed for the reviewer when it is an arrow or a step |
| A claim about one example or another prime supports nothing here | example claim, changed prime |
| No reviewer, no acceptance | status changed without a name |

`scripts/check_application_contract.py` applies them to all six applications and tries a broken copy for each rule. It is a review check. It looks up live IDs and changes nothing.

## What stays with a reviewer

A program cannot tell whether the cited claim proves the step, whether the kinds are the right ones, whether a chart arrow covers the use made of it, or whether a list of limits is complete. Those are the questions to sign.

## The six applications

| Relation | Steps | Scope | Evidence | Point to decide |
|---|---|---|---|---|
| `classif` | universal family, classifying map, pullback, sameness, cartesian square | pointed curves over ℚ | 0077 and the exact example in the [proposal](PROPOSAL_R05_CLASSIF.md) | Four steps rest on a review text. Should they become claims first? |
| `analytify` | base change, analytification | ℚ ⊂ ℂ | 0076 | One claim covers both steps. Enough, or one claim each? |
| `intmodel` | choice of a model, generic fiber, sameness | regular, integral, proper, flat, finite type | 0075 | Does the word choice in 0075 cover the existence of a regular model for every curve? |
| `mapstack` | mapping stack, comparison | fixed curve of genus 2 over k | 0049 | The comparison is an equivalence of groupoids for every test scheme. Is 0049 stated for all tests? |
| `holonomy` | reduction, measurement | parallel positive three-form | 0149, 0151 | Containment only. 0152 for equality stays outside |
| `flowglue` | realization, gluing, projection | p = 3, ℓ = 5, arithmetic Frobenius | 0115, 0119, 0120, 0123 | 0115 and 0119 are about chart arrows. Do they carry over to the relation? |

## Order of work after acceptance

1. Add the file, the rules in `check_data.py` and the broken copies in `check_data_selftest.py`. Bump the family to 0.1.3. It stays additive, so older readers continue to work.
2. Move one application at a time, `classif` first. Each move has its own commit with the reviewer's name, the regenerated evidence view and bundle.
3. After a move the relation's optional type list is generated from the steps. It is never edited by hand.
4. When all six have passed, decide whether new relations must carry an application.

To undo a move, delete the line and regenerate. The relation, its ID and its card are untouched by either step.

## Text for the freeze document

> **Typed applications on a relation (schema 0.1.3).** Additive. A relation may carry applications in `data/relations/applications.jsonl`: scoped steps with typed roles, intermediate terms, witnesses and limits. Display direction stays navigation. An application without a named reviewer appears only as a preview and licenses no inference. The four views, the semantic commands and all counts are unchanged.

## Text for the schema

> **0.1.3 · Applications (additive).** `relations/applications.jsonl` holds one application per line with `id`, `edge`, `display`, `scope`, `terms`, `steps`, `limits`, `status`, `reviewer` and `proposer`. `relations/signatures.jsonl` lists, per step type and recipe, the roles with their kinds, the kind of the output, the base rule and whether variance, notion or level is required. `check_data.py` enforces the rules of the [amendment](../../docs/review/AMENDMENT_DRAFT_R05_APPLICATIONS.md). A new signature is a dated registry revision. `etypes` on a relation is generated from its accepted applications.
