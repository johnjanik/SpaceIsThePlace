# Revised proposal for the atlas edge-type registry

21 December 2026 · GPT / OpenAI Codex · R05 and R07 · **Adopted as ground truth by the owner, 21 December 2026**, superseding Claude's 37b71ee; Claude's inline clarifications of the same date are in §3 (ET03), §8.2 and §8.4. Registry implementation per §8.2: data/entities/edgetypes.json, SCHEMA.md 0.1.2

**Decision requested.** Retain ET01–ET07 as stable families. Add five families for mathematical relationships that the original seven cannot express precisely. Give each assertion a typed signature, an explicit context and a path to evidence. Preserve binary graph storage while allowing constructions with several named inputs and outputs.

This document revises [Claude’s proposal at 37b71ee](https://github.com/johnjanik/SpaceIsThePlace/blob/37b71eec55f8ab7700b2515808ca49cb9eabd7e7ca692d0fc194aca7a7436198/docs/review/PROPOSAL_ET_REGISTRY.md). The audit uses [main at 22cbe79](https://github.com/johnjanik/SpaceIsThePlace/tree/22cbe796ae49b26a0342d92056874594766ed2c961744a15ca9bce367f51ea69). No registry, schema, claim, registration or rendering change takes effect here. The [design freeze](../DESIGN_FREEZE.md), [schema](../../data/schema/SCHEMA.md), [sameness amendment](AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md) and [post-pilot plan](../POST_PILOT_WORK_PLAN.md) continue to govern publication.

## 1. What the graph must preserve

Three existing claims explain why a binary arrow with a better label would still be insufficient.

- **CLM-0077.** The reader navigates from the moduli stack to a classified curve. The mathematical map starts at the base scheme and lands in the stack.
- **CLM-0120.** The reader travels from the sign motive to a prime orbit. The orbit supplies the base for a construction whose output is the orbit with coefficients.
- **CLM-0149–0152.** A reduction of the frame bundle, containment of holonomy and equality of holonomy require different hypotheses. A single arrow from a group to a manifold cannot prove all three.

The authoritative statement must survive any change of chart, arrow orientation or visible nodes. A useful query should return the conclusion, the exact scope in which it holds and the evidence needed to reproduce it.

### Organizing principles and mathematical perspectives

Keep **Structure, Symmetry, Dimension, Classification and Realization** as five questions available on each card. They supply neither a bound on the number of properties nor a canonical metric on mathematical objects. The SO(5) wheel may rotate display coordinates. Its distances carry no inference rights.

| Perspective | Example of a question across principles |
|---|---|
| Sites, sheaves and stacks | Which descent data glue, and which automorphisms survive? |
| Birational geometry and the MMP | Which modifications preserve the declared birational invariants? |
| Moduli and compactification | Which families are classified, with which stabilizers and boundary? |
| Motives and cohomology | Which realization separates a pair, and under what coefficients? |
| Analytic, tropical and Berkovich geometry | Which valuations and models determine a skeleton? |

These perspectives overlap. The [skeleton of the moduli stack of stable curves](https://arxiv.org/abs/1212.0373) is a test case for displaying several at once. Allow further perspectives for homotopy, operators, arithmetic, dynamics and physics. Keep Grothendieck’s functor of points, Tannakian reconstruction, Connes’s operator-algebraic approach and Scholze’s categorical geometry available as distinct readings. Each reconstruction requires its own theorem.

## 2. Proposed record contract

A **type definition** declares the allowed roles and endpoint kinds, multiplicities, parameter types, variance, composition rules, forbidden inferences, references and test cases. A **relation occurrence** binds those roles to actual entities in a specified context. A **claim** states one contestable fact about that occurrence. A **chart occurrence** chooses how to display it.

| Part | Required information |
|---|---|
| Identity | Persistent ID, family and subtype, definition revision, canonical label and aliases where relevant |
| Context | Base and structure maps, ambient category and allowed morphisms, relevant site or topology, coefficients, characteristic, valuation, size convention and level of categorical structure |
| Participants | Named roles with typed references. Preserve order, repetition and multiplicity whenever the signature requires them |
| Parameters | Fixed and free variables, bindings, choices and normalization. Use structured fields for discriminants such as prime, extension, level or truncation |
| Evidence | Claim references, witnesses, precise source locators, hypotheses, dependencies and any reverse statement |
| Display | Separate references from a chart, route or card to the occurrence. Record navigation direction independently |

Require only the context fields relevant to the signature. Resolve inherited fields before inference. A missing required base, coefficient or comparison convention blocks the inference. An explicit base change may connect different contexts.

Cards distinguish concrete examples, parameterized objects, classes, categories, maps, functors, families, classifiers, constructions and diagrams. Retain MSC2020 tags for discovery. Store properties as scoped claims on their actual subjects. For example, properness belongs to the structure morphism $E\to\operatorname{Spec}k$. Weierstrass coefficients belong to a chosen model. A generator belongs to a specified group with a recorded choice. Preserve the existing reasons for parked values. Absence supplies no negative fact.

Theorems remain individually addressable claims with premises and conclusions. A theorem card can display those claims without creating a competing source of truth. Preserve the distinction between mathematical status and editorial review. All identifiers and fields below are proposed vocabulary unless already present in the schema.

## 3. Edge families and inference rules

The subtype determines the mathematical signature. The family alone authorizes no inference. Multiple statements about one construction may refer to the same witness.

| ID | Family and representative subtypes | Required inputs | Licensed consequence and limit |
|---|---|---|---|
| ET01 | Taxonomy · `instance-of`, `subclass-of`, `subcategory-of`, `full-subcategory-of` | Object or predicate, target predicate, common domain. For categories, specify objects, morphisms and inclusion | Compose predicate implications in the same domain. Strictness needs a counterexample to the converse. Fullness needs all ambient Hom maps checked or a theorem |
| ET02 | Binding · `bind-parameters`, `specialize-statement` | Family or statement, typed substitution and side conditions | Instantiate a cited result when all hypotheses survive. Binding $g=1,n=1$ produces a moduli problem, not an individual curve |
| ET03 | Functor · `functor`, `apply-functor`, `forget-structure` | Categories, variance, action on objects and maps, categorical setting. Evaluation also names the input and result | Apply the declared functor and its established laws. An object assignment alone gives no functoriality |
| ET04 | Sameness · `sameness-witness` | Two entities, SN identifier, world, parameters, witness and scope | Enter the matching equivalence index only under its admission rules. Preserve the witness and all choices. No transfer to a finer notion |
| ET05 | Degeneration · `specializes-to`, `degenerates-to`, `boundary-stratum-of`, `compactifies`, `stabilizes-to` | Named family or compactification, relevant points or strata and a witness appropriate to the subtype | Read only the specified specialization or boundary statement. No general order on model choices, automatic reversal or transport of invariants |
| ET06 | Observation · `invariant-of`, `realization-value`, `measurement` | Input, recipe, target, comparison of outputs, domain, choices and relevant SN | Unequal outputs separate inputs under established invariance. Equal outputs identify inputs only under a separate applicable completeness result |
| ET07 | Construction · `mapping-object`, `choose-model`, `glue`, `quotient`, `limit` | Typed input and output roles, auxiliary choices, constraints and defining property | Construct the stated output. Universal property, uniqueness, functoriality and invertibility require their own evidence |
| ET08 | Maps and structure · `morphism`, `embedding`, `isogeny`, `equips`, `reduces-structure` | Source, target, ambient world, map or structure data and preserved operations | Retain the individual map, such as its kernel and degree. A reduction alone does not imply exact holonomy |
| ET09 | Relative geometry · `lies-over`, `section`, `base-change`, `generic-fiber-of`, `special-fiber-of` | Structure map, base, point or change of base, resulting maps and required identities | Form a specified fiber or pullback. Descent and reflection of properties require separate hypotheses |
| ET10 | Classification · `classifying-map`, `represents`, `corepresents`, `universal-family`, `rigidifies` | Moduli problem, test base, family, equivalences, classifier and map as applicable | Recover the classified family under the stated universal property. A coarse point generally loses automorphisms |
| ET11 | Correspondence · `span`, `hecke-correspondence`, `integral-transform` | Left object, middle object, right object, both legs, kernel and coefficients where needed | Traverse the span. A push–pull functor requires its own existence and finiteness hypotheses |
| ET12 | Comparison · `natural-transformation`, `adjunction`, `commutes`, `cartesian`, `reconstructs` | Named diagram, paths, comparison data, level of equality, theorem and coherence where required | Compare only the declared paths. Commutativity alone gives no universal property, equivalence or higher coherence |

A geometric embedding is an ET08 map. A fully faithful embedding of categories is ET03 with property claims. An ET03 `forget-structure` edge classifies what it forgets by the LN-S01 trichotomy (properties / structure / stuff, Baez–Shulman), and that classification licenses nothing about object collisions, per the sameness amendment. A chosen equivalence may additionally witness ET04. A duality must state its variance and comparison with the double dual. A reconstruction must name the data retained, the procedure or existence theorem and the resulting notion of sameness.

## 4. Inference and compatibility

### Functors and sameness

Retain the schema’s separate `faithful-on`, `full-on`, `fully-faithful-on`, `essentially-injective-on`, `essentially-surjective-on`, `conservative-on` and `preserves-SNxx-on` claims. Specify Hom sets or mapping spaces. Add exactness, monoidal structure, adjoints, limit and colimit preservation, enrichment, descent and base-change compatibility only when a reviewed use requires them. Never compress these into a single score.

Index by release, SN, domain and parameters. Keep [SN01–SN12](../DATA_STRUCTURE.md) and the witness path. Rebuild affected indexes after retraction. Preserve the three outcomes **identified**, **distinguished** and **open**. Quarantine incompatible certificates on the same scope and report both paths. Changing a base, prime, coefficient field or realization changes the query.

For a comparison $I$ with input relation $R$ and output relation $S$, record each implication independently.

| Predicate | Assertion on the stated domain |
|---|---|
| `invariant-under` | $x R y \Rightarrow I(x) S I(y)$ |
| `separates` | For this pair, the outputs are provably inequivalent under $S$. With invariance, the inputs are distinguished under $R$ |
| `complete-for` | $I(x) S I(y) \Rightarrow x R y$. A complete invariant requires both implications |
| `reconstructs` | Specify an inverse procedure or recovery theorem, required auxiliary data and the comparison with the input |

Equality of $j$ identifies elliptic curves up to geometric isomorphism. It need not identify them over the original field. Store a twist with its extension and descent data. An isogeny belongs to ET08 and can witness SN11. It need not preserve $j$. A finite list of observed arrows supplies no general Yoneda reconstruction guarantee.

### Composition and diagrams

1. Resolve the types and contexts of every participant. Match the output of one step to the next input, respecting variance and any explicit comparison isomorphism.
2. Check the intersection of hypotheses and all side conditions. Missing evidence leaves the proposed conclusion open. An empty common domain supplies no example.
3. Use a registered composition law. Retain the ordered path, rule, witness and claim dependencies. Reversing an arrow for navigation confers no mathematical inverse.
4. Admit a theorem-backed result only with applicable established evidence under the review policy. Keep conjectural routes separate. Changes to a premise invalidate dependent results for renewed review.

A diagram has an ID, vertex references, named arrows and ordered paths with common endpoints. Its comparison claim specifies strict equality, a chosen isomorphism, a natural transformation, a homotopy or higher coherence. A square claimed to be cartesian additionally needs a pullback certificate. For a stack, name the 2-isomorphism and use the appropriate 2-fiber product. Two valid paths remain unverified as a comparison until the comparison itself has support.

## 5. Audit of the six live relations

Sources are [edges.json](../../data/relations/edges.json) and [claims.jsonl](../../data/claims/claims.jsonl). Keep the six public IDs as navigation anchors. Each may refer to several mathematical occurrences.

| Legacy ID and evidence | Proposed mathematical reading | Regression to reject |
|---|---|---|
| `mapstack` · CLM-0049–0050 | ET07 takes the fixed genus-two curve $X$ and B03 as inputs. ET12 compares the mapping stack with B04 on test objects | Omit $X$ or infer the classifier change by changing dimension lanes |
| `intmodel` · CLM-0075 | ET07 chooses E03 with its base and model hypotheses. ET09 takes its generic fiber. ET04 records the identification with E01 | Infer uniqueness of integral models from recovery of the generic fiber |
| `analytify` · CLM-0076 | ET09 extends scalars to the complex numbers. ET03 applies analytification. Record the composite to E02 and its intermediate object | Infer rational descent or a chosen lattice from analytification alone |
| `classif` · CLM-0077 | ET10 takes the pointed family E01 over $\operatorname{Spec}\mathbb Q$ and its map to E04. The reverse display opens an example | Assert that the navigation link E04 → E01 is the classifying morphism |
| `holonomy` · CLM-0149–0156 | ET08 records reduction to the group H01. ET06 reads holonomy from the metric and connection up to conjugacy. Keep containment, equality and dimension claims separate | Deduce full holonomy from a reduction or transfer group dimension to the manifold |
| `flowglue` · CLM-0119–0120 | ET07 takes the realized coefficient, return action and orbit. ET09 places A10 over A08. ET03 requires a separately defined functor | Treat A08 as the coefficient-bearing output or infer a functor from two prime examples |

### Worked signature for flow gluing

The following is illustrative. It is deliberately outside the live schema. The local name denotes one application of the operation. Claims about the operation may be attached to that application without inventing a geometric object for the operation itself.

```json
{
  "localId": "flowglue-at-3",
  "family": "ET07",
  "subtype": "glue",
  "context": {"prime": 3, "frobenius": "arithmetic"},
  "participants": [
    {"role": "base", "ref": "A08"},
    {"role": "coefficient", "ref": "M05"},
    {"role": "source-motive", "ref": "M04"},
    {"role": "output", "ref": "A10"}
  ],
  "returnAction": {"on": "M05", "scalar": -1},
  "support": ["CLM-0115", "CLM-0119", "CLM-0120", "CLM-0123"]
}
```

CLM-0115 gives the coefficient realization. CLM-0119–0120 account for the construction and role assignment. CLM-0123 supplies the prime-specific scalar. At 5 the sign is positive. At 2 the odd-prime rule is unavailable. Never derive Frobenius from the period alone. The operation can be stored as binary incidences from a common application ID to its participants. A span also retains its actual mathematical middle object and both legs.

## 6. Elliptic-curve acceptance tests

### Taxonomy and uniformization

1. Keep E01 as the general pointed elliptic curve over the rationals. Register a concrete example separately. The [LMFDB curve 11.a2](https://www.lmfdb.org/EllipticCurve/Q/11/a/2) is Cremona 11a1 with coefficients $[0,-1,1,-10,-20]$, minimal discriminant $-11^5$ and rational torsion generator $(5,5)$ of order five. The [class 11.a](https://www.lmfdb.org/EllipticCurve/Q/11/a/) contains three curves with different $j$ values. Require one isogeny class and three geometric isomorphism classes.
2. On smooth projective geometrically connected curves over $k$, intersect genus one with existence of a rational point. The intersection admits elliptic structure. A choice of origin supplies the pointed object. Translation by a nonzero rational point of 11.a2 witnesses failure of fullness for the forgetful functor between the pointed and unpointed groupoids.
3. Separate base change, analytification and a chosen uniformization $\mathbb C/\Lambda\simeq E^{\mathrm{an}}$. The last is an isomorphism of analytic groups with compatible origins. It does not assert an equivalence of the entire source and target categories.
4. For a negative completeness fixture use $y^2=x^3-x$ and $y^2=x^3-4x$ over the rationals. Both have $j=1728$. The ratio of the linear coefficients is 4, a fourth power over the algebraic closure but not over the rationals. Admit geometric isomorphism and reject rational isomorphism.

### ET05 and the boundary

A family degeneration records a base with generic and special points, the family morphism, identifications of both fibers, applicable flatness and stability claims, and the target moduli problem when used. A stratum inclusion needs a closure witness. A topological specialization uses the underlying points. Specialization is a preorder, a partial order on a $T_0$ space. Do not export that conclusion to arbitrary models.

| Test | Expected result |
|---|---|
| Smooth pointed genus-one curve degenerating to a pointed nodal cubic in $\overline{\mathcal M}_{1,1}$ | Allow with a stable family and smooth marking, for example the projective Legendre family $y^2=x(x-1)(x-t)$ over $\mathbb C[[t]]$ marked at infinity |
| Cuspidal cubic as a stable fiber in that same stack | Reject. Stability requires nodal singularities |
| Projective Weierstrass family $y^2=x^3+t$ over $\mathbb C[[t]]$ with the section at infinity | Allow the cuspidal special fiber in the ambient family. The generic discriminant is $-432t^2$ |
| Kodaira $I_n$ fiber of a minimal regular model presented as the same stable pointed boundary object for every $n$ | Reject automatic identification. Supply model, base and stabilization or contraction data |

Register the nodal and cuspidal examples under the project’s registration procedure before publishing live edges. Keep dimension of the object, parameter space, orbit, stack, coarse space and virtual deformation problem separately typed.

## 7. What a chart may draw

A chart may group multiple occurrences into a single line. Keep existing bidirectional claim support and add explicit links to the mathematical occurrences when implemented. An unsupported line may be marked as unreviewed or navigational under the existing policy. It cannot supply a proof. A hidden witness must remain inspectable.

| View | Evidence and rendering rule |
|---|---|
| Hasse | Fix the ambient domain and predicate vocabulary. Group mutually implied predicates for display while retaining their definitions. Take the transitive reduction of the resulting finite partial order. Covers are relative to the inventory. Attach examples separately |
| Euler and Venn | Prove containment by implication, strictness by a counterexample, overlap by a joint witness and disjointness by incompatibility. A Venn view exposes every membership pattern. An Euler view must mark unresolved regions explicitly or use a table when the layout would suggest a false exclusion |
| Moduli and degeneration | Show the classifier, family, base and chosen compactification. Keep the boundary and the maps into it distinct |
| Realizations and sameness | Group images under a named comparison. Offer the witness, separating invariant or open verdict for the sources |
| Local neighborhood | Label each incident role. Keep inputs, outputs, choices and classes distinguishable when traversed backwards |
| Langlands and compatibility | Show the selected route, theorem scope and any comparison of routes. A closed polygon alone certifies no commutativity |

## 8. Adoption and release gates

1. **R05, after R01 and R03.** Review the proposed dictionary and six decompositions against the pinned baseline. Resolve endpoint kinds, scopes and reverse readings. Record the owner’s decision against a specific revision under the freeze procedure.
2. **Schema amendment.** Propose a versioned registry at `data/entities/edgetypes.json` with machine-checkable signatures. Add optional references from legacy edges to typed occurrences. Validate complete role sets whenever present. Keep legacy readers working and defer mandatory typing until the migration audit passes. A new family or subtype is a dated registry revision under the schema protocol, with its own citations and test cases; a packet may propose one but never mint one.
3. **R07.** Register required examples, verify the two families above and add negative tests for missing base, marking, compactification and inappropriate dimension transfers. Review the stack comparison under base change.
4. **Validation.** Delete a witness, swap input and output roles, substitute the wrong prime, omit the family, reverse a classifying map and remove a diagram comparison. Each mutation must block exactly the affected inference. Permuting the serialization of named roles must preserve meaning. Changing an ordered argument must be detected. Assert an identification from equal invariant outputs without an applicable `complete-for` claim and confirm the inference is blocked. Replay the sign/trivial representation and nontrivial groupoid-to-point counterexamples from the sameness amendment.
5. **Integration.** Check conflicts and dependency invalidation, regenerate affected views and bundle, verify chart support in both directions, rerun relevant pilot and browser checks, and publish data and generated changes atomically. Report typed, legacy, navigational, unreviewed and blocked occurrences separately.

**Exit criterion.** A reviewer can start with any of the six legacy links, recover all required participants, distinguish presentation from mathematical direction, inspect the exact evidence and reproduce both a licensed conclusion and a rejected inference. Acceptance of this proposal alone does not accept any individual mathematical claim.

## 9. Reference guide

The ET identifiers are atlas conventions. The mathematical definitions and hypotheses come from the cited literature. Each future live claim must cite the applicable definition, theorem or computation at the point of use.

| Scope | Starting references |
|---|---|
| ET01–03, ET12 | Stacks Project [functor properties, Tag 001C](https://stacks.math.columbia.edu/tag/001C) and [Yoneda, Tag 001L](https://stacks.math.columbia.edu/tag/001L). Lurie, *Higher Topos Theory*, §6.1.6 for size-bounded object classifiers |
| ET04, ET06, ET08 | Sutherland, [elliptic curves and the j-invariant](https://math.mit.edu/classes/18.783/2022/LectureSlides13.pdf#page=9) and [complex uniformization](https://math.mit.edu/classes/18.783/2023/LectureNotes15.pdf). Silverman, *The Arithmetic of Elliptic Curves*, Chapters III and X |
| ET05, ET09 | Grothendieck and Dieudonné, *EGA* II and IV. Stacks Project [proper morphisms, Tag 01W0](https://stacks.math.columbia.edu/tag/01W0) and [valuative criterion of universal closedness, Tag 01KA](https://stacks.math.columbia.edu/tag/01KA) and [specialization, Tag 0060](https://stacks.math.columbia.edu/tag/0060). Alper, [Introduction to Stacks and Moduli, Example 4.4.8](https://sites.math.washington.edu/~jarod/math582C-winter21/moduli-6-24-21.pdf#page=151). Kollár, *Families of Varieties of General Type*, for the separate KSBA setting |
| ET07, ET10–12 | Artin, Grothendieck and Verdier, *SGA 4*. Olsson, *Algebraic Spaces and Stacks*. Stacks Project [the moduli stack of elliptic curves, Tag 072K](https://stacks.math.columbia.edu/tag/072K) (corrected 21 December 2026: 072J is the introduction's preliminary section, per tags/tags). Use [the existing claim ledger](../../data/claims/claims.jsonl) for the pilot-specific constructions and their limitations |
