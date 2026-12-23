# R05 · Draft amendment: typed applications on a relation

23 December 2026 · Drafted by Claude · Independent mathematical reviewer unassigned · [R05](charts/r-05.md) · [first application](PROPOSAL_R05_CLASSIF.md) · [fixture](r05-applications.json) · [checker](../../scripts/check_application_contract.py)

**Status.** A draft for the owner. The freeze, the schema and the six live relations are unchanged. Acceptance takes two signatures: the owner's for the format and the [decisions](#decisions-for-the-owner), and a mathematical reviewer's for each application.

## Why the present format is too small

A relation has two ends and, since schema 0.1.2, an optional list of types. A type may carry free parameters, such as a prime, and no program checks them. The list has no place for what stood between two steps or for the claim that supports a step. All six relations need at least one of these. For `analytify` the curve over ℂ between base change and analytification has no place to stand. For `flowglue` the prime, the coefficient field, the Frobenius convention and the direction of the return are part of the statement.

## The format

One application is one line in a new file `data/relations/applications.jsonl`, which is never bundled. The signatures go into `data/entities/edgetypes.json`, as section 8 of the adopted [registry](GPT_PROPOSAL_ET_REGISTRY.md) asks. The viewer keeps reading the generated evidence view.

| Field | Content |
|---|---|
| `id` | `<relation>/<name>`, local to its relation. A relation may have several applications |
| `edge`, `display` | the relation and its two ends in drawing direction. Drawing direction is navigation. Both records are bound as terms |
| `scope` | `base`, the base of the first displayed record, and every parameter the application fixes: `prime`, `coefficients`, `frobenius`, `orientation`, `stage`, a curve or an embedding. A term that repeats an entry agrees with it |
| `terms` | every participant once: a live `record` under its own ID, something `supplied` (a choice or a test object), or the output of a step. A record can also be the output of a step. Each has a `kind` and a `base`. Base maps, coefficient fields and group elements have no base. A base map has `source` and `target` |
| `steps` | in order: `id`, `type` from the registry, `recipe` when the type covers several constructions, `roles`, `out` and `witness`. Where the signature asks for them also `variance`, `level`, and `notion` with its `world`. An ET05 step has `family` |
| `result` | the output that an accepted application lets a reader use, within its scope |
| `reverse` | how the relation may be read backwards: what has to be supplied, or that nothing leads back |
| `limits` | what the application does not show, at least one line. Every established claim on the relation that no step uses is named here |
| `status`, `reviewer`, `proposer` | `status` is `proposed`, `accepted`, `rejected` or `reopened`. All but the first need a person with name and date other than the proposer. `reopened` also needs a `reason`. `proposer` as for claims |

A signature lists the roles with the kinds they accept, the kind of the output and a base rule. `a|b` means that either kind fits. With `same` the inputs and the output have one base. With `along` the base changes along the base map among the inputs. With `from` and `to` the signature names both bases. With `as` the output has the base of the named role. `coefficients` names the role that gives the output its coefficients, and `chosen` the role whose term the step itself fixes. `notion` and `level` list what a step may name. The kinds that occur in the signatures are the only ones allowed. A new kind or signature is a dated registry revision.

A role with one value is named, and the order of names has no meaning. A role with a list is an ordered tuple, and its entries have different kinds, so a reversal is noticed. Where two entries have the same kind, the roles are named instead.

The two ends of a comparison are called `from` and `to`. The order matters, because a later step uses the map in that direction. Reversing the ends gives a new step with its own map: the inverse for an isomorphism, a quasi-inverse up to multiplication for an isogeny (SN11).

`variance` names the argument it refers to. It is written where a functor is applied or a test object varies. Scalar extension and the generic fiber are both pullbacks along a map of bases that the step names, so they carry none.

## Rules a program can check

| Rule | Broken copies that must fail |
|---|---|
| The relation exists, the display matches its two ends, and both records are bound under their own IDs | reversed display, foreign ID, missing end, other record behind a term |
| The type is registered and has a signature. Roles, tuple lengths, kinds and the kind of the output match it | unknown type, unknown recipe, extra role, reversed tuple, longer tuple, list in place of a term, wrong output, unknown kind |
| Every term is bound once and before its first use. In a choice the chosen term is the output of its own step. Every term is used, and every output except the last is used by a later step | steps in reverse order, second binding, role written twice, spare term, other model as output |
| The two ends of a comparison differ. A cartesian square names the two paths, the family, its pullback along these paths and the comparison from one to the other | curve compared with itself, reversed comparison, family in place of its pullback |
| Bases follow the base rule of the signature. The base in the scope is that of the first displayed record | wrong target, unchanged base, model over 𝔽₅, missing base, other base in the scope |
| The output has the coefficients its signature names. A term that repeats a scope entry agrees with it | missing coefficients, other coefficient field, other prime, other Frobenius convention |
| Variance is written exactly where the signature has one, with its argument | wrong variance, variance where none belongs |
| A sameness step and an observation name a notion that the signature admits, with its world. A comparison names an admitted level of equality | missing notion, unknown notion, SN11 for an isomorphism, missing world, missing level, other level |
| An ET05 step names its family or compactification in `family` | ET05 step without a family |
| Every step has a claim as witness. The claim and all its prerequisites are established and at least reviewer-ready | missing witness, unknown claim, heading in place of a claim, blocked claim, blocked prerequisite |
| A claim concerns this relation or a record in the step. A chart arrow counts when, in its identity, it runs from a record in the step to the output. A route step counts when its title names a record in the step | claim on another relation, arrow of another identity, other stop |
| The scope meets every selector in the domain of a claim. An odd-prime claim needs an odd prime in the scope, a claim on a stage of the form needs that stage or a stronger one, every other selector needs an equal entry | claim on an example, claim on a pair of curves, changed prime, no prime, weaker stage |
| Every established claim on the relation is used by a step or named under `limits` | claim left out |
| `accepted`, `rejected` and `reopened` need a person with name and date other than the proposer | no name, blank name, a program, the proposer |

`scripts/check_application_contract.py` applies them to all six applications. Each condition on a single application has a broken copy, and removing any one of these conditions makes the run fail. The script also compares the steps and claims with the [R05](charts/r-05.md) table, which has no reviewer yet. It prints every claim on a chart arrow or a route step that serves as a witness, for the reviewer. It is a review check. It looks up live IDs and changes nothing.

## What stays with a reviewer

A program cannot tell whether the cited claim proves the step, whether the kinds are the right ones, whether a chart arrow covers the use made of it, whether the scope meets a hypothesis that a claim states only in words (genus two in 0049, arithmetic Frobenius in 0119), or whether a list of limits is complete. Those are the questions to sign.

## The six applications

| Relation | Steps | Scope | Evidence | Point to decide |
|---|---|---|---|---|
| `classif` | universal family, classifying map, pullback, sameness, cartesian square | pointed curves over ℚ | 0077, and 0333 to 0336 for the other four steps. The argument is under [The square to check](PROPOSAL_R05_CLASSIF.md#the-square-to-check). The exact example in the same file tests one curve and supports no step | 0333 to 0336 were written with this draft. Do they state the square with the right comparison and direction? |
| `analytify` | base change, analytification | ℚ ⊂ ℂ | 0076 | One claim covers both steps. Enough, or one claim each? |
| `intmodel` | choice of a model, generic fiber, sameness | regular, integral, proper, flat, finite type, with a chosen identification of the generic fiber | 0075 | Does the word choice in 0075 cover the existence of a regular model for every curve? The model carries no marked point. Should the closure of the origin be added as a section (ET09.section)? |
| `mapstack` | mapping stack, comparison | fixed curve of genus 2 over k | 0049 | The comparison is an equivalence of groupoids for every test scheme, natural in the test scheme. Is 0049 stated in this form? |
| `holonomy` | reduction, measurement | parallel positive three-form with the metric of H02 | 0149, 0151 | The live record H02 is compact with full holonomy. Does the relation end there, or at any manifold with a parallel positive form? Only the second reading needs the warning about equality |
| `flowglue` | realization, gluing, projection | p = 3, ℓ = 5, arithmetic Frobenius, positive return | 0115, 0119, 0120, 0123 | Only 0120 is about the relation. 0115 and 0119 are about chart arrows and say "Global chart m04 only", 0123 is about a route step. Do they carry over, or does the relation need claims of its own? |

## Decisions for the owner

1. **Source of the evidence view.** The generator reads the packets in [applications](applications/) and has its own signature table. It rejects all six applications as they stand here. After step 1 below `analytify` and `intmodel` would have two descriptions. Proposed: the generator reads `applications.jsonl` and these signatures, and a packet keeps only text and layout. `derham` and `ladic` belong to no relation and stay packets.
2. **Claims left out.** The generator rejects an application that omits a claim on its relation. Here `mapstack` omits 0050, and `holonomy` omits 0150 and 0152 to 0156. Proposed: name them under `limits`, as done here.
3. **What acceptance rests on.** No claim is accepted yet. [SCHEMA.md](../../data/schema/SCHEMA.md) licenses a step when its claims are established and at least reviewer-ready. Proposed: keep this rule for applications and add no text as a witness, since a heading has no status.
4. **Losing a witness.** Proposed: when a claim or one of its prerequisites loses its standing, or two claims conflict in one scope, the application becomes `reopened` with the reason, licenses nothing and waits for a new signature.
5. **The end of `holonomy`.** See the table.
6. **The origin in `intmodel`.** See the table.
7. **Proposed relations without an application.** [R07](PROPOSAL_R07_CUBICS.md) brings three relations with hand-written type lists. Proposed: they wait until step 1 is done and then arrive with applications.
8. **One type for a realization.** `flowglue` records the ℓ-adic realization of M04 as ET06 `realization-value`. The packet `ladic` records that of E01 as ET03 `apply-functor`, and [VI03](visualization/VI03_SIGNATURES.md) asks which is right. Proposed: ET03 when a later step works with the output, as `glue` does with M05, and ET06 when outputs are only compared. The first step of `flowglue` would change its type before it moves.

## Order of work after acceptance

1. Add the file, the rules in `check_data.py` and the broken copies in `check_data_selftest.py`, and change the generator as decided. Bump the family to 0.1.3. It stays additive, so older readers continue to work.
2. Move one application at a time, `classif` first. Each move has its own commit with the reviewer's name and every generated file that the checks report as stale. In a trial with `classif` these were the bundle, [RELEASE_REPORT.md](RELEASE_REPORT.md) and [E01_MANIFEST.md](visualization/E01_MANIFEST.md). `check_visualization_manifest.py` writes "R05 signature proposed, reviewer unassigned" for every relation. It has to read the application instead.
3. After a move the relation's optional type list is generated from the steps of its accepted applications: each family and subtype once, in the order of first use, with `params.family` for ET05. It is never edited by hand. It has no direction and is read only through the application. The first move also changes the two sentences in SCHEMA.md that say the six relations stay untyped.
4. When all six have passed, decide whether new relations must carry an application.

To undo a move, delete the line and regenerate. The relation keeps its ID, ends, label and card. Its type list appears with the move and disappears with the undo.

## Text for the freeze document

> **[date of the owner's signature] · Typed applications on a relation (schema 0.1.3).** Accepted by the owner. Additive. What changed: a relation may carry applications in `data/relations/applications.jsonl`, each with scoped steps, typed roles, intermediate terms, witnesses, a result, a reverse reading and limits. Why: a relation with two ends has no place for the curve, the choice or the test object between them, and cannot say which claim supports which step. Display direction stays navigation. An application without a named reviewer appears only as a preview and licenses no inference. The four views, the semantic commands and all counts are unchanged. Evidence: [draft](review/AMENDMENT_DRAFT_R05_APPLICATIONS.md), [R05](review/charts/r-05.md), `scripts/check_application_contract.py`.

## Text for the schema

> **0.1.3 · Applications (additive).** `relations/applications.jsonl` holds one application per line with `id`, `edge`, `display`, `scope`, `terms`, `steps`, `result`, `reverse`, `limits`, `status`, `reviewer` and `proposer`, and `reason` when it is reopened. `entities/edgetypes.json` lists, per step type and recipe, the roles with their kinds, the kind of the output, the base rule, the role that gives the coefficients, the variance with its argument, and the admitted notions and levels. `check_data.py` enforces the rules of the [amendment](../../docs/review/AMENDMENT_DRAFT_R05_APPLICATIONS.md). A new signature or kind is a dated registry revision. `etypes` on a relation is generated from its accepted applications, each family and subtype once in the order of first use, with `params.family` for ET05.
