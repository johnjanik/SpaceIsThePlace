# Proposal · a typed edge vocabulary (the ET registry)

**21 December 2026 · Status: proposed, authorizes nothing** · For [R05](../POST_PILOT_WORK_PLAN.md) (registry adoption and the relation audit) and [R07](../POST_PILOT_WORK_PLAN.md) (the degeneration type) · [Data structure](../DATA_STRUCTURE.md) · [Schema](../../data/schema/SCHEMA.md) · [Sameness amendment](AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md)

Proposer: llm (Claude), from the data-model discussion of 21 December 2026. Adoption path: the R05 curator reviews and amends this registry; the owner accepts it against a revision; only then does a dated SCHEMA amendment add the fields. No data, schema or validator changes ride with this document.

## Motivation

E/k ↪ Sch_ft(k) is an inclusion of a definable subclass; ℂ/Λ ≅ E^an is an equivalence witnessed after a base change and a choice; ∂M̄₁,₁ is a degeneration inside a chosen compactification. The graph currently records all of its six relations as `id, a, b, label, card` with the mathematics in prose, which is honest but unqueryable: nothing can ask for "all functor edges with established conservativity" or "all degenerations inside KSBA moduli". The registry gives each edge a machine-readable type whose licensed and forbidden inferences are fixed per type, the way SN01–SN12 fixed the sameness notions.

## The registry

Each type: shape, required parameters, what an accepted edge of this type licenses, what it never licenses, and its definitional citations. Consequences are licensed only on the stated domain, per the sameness amendment; every edge keeps its evidence card, hypotheses, status and reverse reading per WP4.

| ID | Type | Shape and required parameters | Licenses | Never licenses | Definitional citations |
|---|---|---|---|---|---|
| ET01 | `subclass` | a ⊂ b as a full subcategory or definable subclass; params: ambient category, the defining property with exact hypotheses | Transitive composition; inheritance of a property along the inclusion only where a separate claim states that property restricts | Essential surjectivity; transport of moduli or of any measurement without its own invariance claim | Stacks Project (morphism and property hypotheses); EGA; Hartshorne |
| ET02 | `binding` | instance a binds parameters of family b; params: the binding (g = 2, n = 3, G = GL₂) | The instance inherits family theorems at the bound parameters, each cited | Any generalization upward from instance to family | [ONTOLOGY.md](../ONTOLOGY.md): use the nearest broader scope and state the specialization |
| ET03 | `functor` | a structure-preserving translation a → b; params: source and target categories, the functor, ambient setting (1-categorical Hom or mapping spaces) | Exactly what its witnessed property claims establish: `faithful-on`, `full-on`, `fully-faithful-on`, `essentially-injective-on`, `essentially-surjective-on`, `conservative-on`, `preserves-SNxx-on`, each with domain and status | Any property not claimed; in particular no collision-freeness from faithfulness (MA24) and no single summary tag | The sameness amendment; Stacks Tag 001C; Baez–Shulman for the forgetful trichotomy (LN-S01) |
| ET04 | `sameness-witness` | a ≈ b under a registered notion; params: the SN (SN01–SN12), the witness, scope (including any base change, e.g. forms become isomorphic over k̄ with their torsor datum) | Membership in that notion's partition per DATA_STRUCTURE §4; transport of a lane value only where the lane declares invariance under that notion | Transport under any finer notion; identification under a different notion (isogeny is SN11, a twist is SN02 after base change: two types of edge, never one) | DATA_STRUCTURE §§1–4; the lane-invariance field (open edit, freeze §4) |
| ET05 | `degeneration` | directional specialization a ⇝ b inside a named family; params: **the compactification or ambient family** (Deligne–Mumford stable, KSBA, ambient Weierstrass family, naive closure), the boundary stratum | Specialization statements cited per instance (semicontinuity with its theorem); position in the degeneration partial order of that compactification | Reversal (generization is its own statement); transport of any invariant across the boundary without a cited theorem; reuse in a different compactification | Deligne–Mumford; Kollár, Families of Varieties of General Type (KSBA); Olsson |
| ET06 | `invariant-of` | shadow b is an invariant of object a; params: the recipe, and the sameness notion under which the invariant descends | Distinguishing power only: unequal values separate a-objects under the declared notion | Identification from equal values, ever (the standing rule: no theorem from matching shadows) | DATA_STRUCTURE §2 (distinguished needs a descending invariant); LANES invariance |
| ET07 | `construction` | b is built from a with choices; params: the construction, every choice made, what is forgotten and what is added, the reverse reading | What the construction's own cited theorem gives at the stated choices | Uniqueness or functoriality not separately claimed; inverting the choice (recovering the input does not invert it, per the intmodel review) | Per construction (e.g. mapping stacks, Néron/regular models) |

Binary edges only: a correspondence gets its middle object reified with two legs, per WP4. Hyperedges were considered and declined, because the middle object carries hypotheses and claims that a hyperedge would leave homeless.

## Classification of the six existing relations

| Edge | Proposed type | Notes for the R05 audit |
|---|---|---|
| analytify (E01 → E02) | ET03, composed after a base-change ET07 | The two-step reading (base change to ℂ, then analytify) is already required by the crosswalk review |
| flowglue (M04 → A08) | ET03 | The prime-indexed domain claims (p = 3, p = 5) are the worked template |
| mapstack (B03 → B04) | ET07 | Choices: the fixed genus-2 curve X; the card already states the classifier change |
| intmodel (E01 → E03) | ET07 | Choices: the regular proper flat model; reverse reading already corrected to non-inverting |
| holonomy (H01 → H02) | ET06, read b → a | Hol(M, g) is an invariant of the manifold valued in conjugacy classes; reduction vs containment vs equality stay claims (pilot 7) |
| classif (E04 → E01) | **R05 decides**: ET02 (the point binds the family) or ET03 (the classifying functor) | The card's "classifies as a reading direction" supports ET02; the moduli functor supports ET03; the audit should pick one and record why |

Two of six need a decision, which is evidence the registry discriminates where prose did not.

## ET05 specification for R07 (the degeneration edge)

Fields: `family` (the compactification or ambient family, mandatory), `stratum`, `direction` (always specialization), `reverse` (the generization statement or its absence), hypotheses, citation, status. Permanent test pair, in the style of the sameness amendment's counterexamples:

1. **Positive.** Inside M̄₁,₁ (Deligne–Mumford), smooth elliptic ⇝ the nodal cubic at the boundary cusp of the j-line. Licensed with the stability citation.
2. **Negative.** "Smooth ⇝ cuspidal cubic inside M̄₁,₁" must FAIL: the cuspidal curve is unstable and excluded by the DM compactification. The same degeneration is licensed in the ambient Weierstrass family over the (a, b)-plane, where the cusp sits at a = b = 0 inside the discriminant locus. One mathematical phenomenon, two values of the `family` parameter, opposite verdicts: this pair is the reason the parameter is mandatory, and both fixtures go into the validator self-test when the type lands.

First pilot needs two registrations (nodal cubic, cuspidal cubic) via `register` events before any ET05 edge exists; KSBA examples wait for R07's surface families.

## Schema impact when adopted (not now)

Additive within 0.1.x: a registry file `data/entities/edgetypes.json` mirroring `sameness.json`; an optional `etype` plus `params` on relation edges, vocabulary-checked against the registry with per-type required parameters (ET05 without `family` fails); self-test cases per rule. Hardening `etype` to required on all relation edges is a later, separate step once the six are classified by an accepted R05 decision. Chart edges are unaffected: they already carry evidence through `support`, and drawing stays curated. The Hasse/inclusion chart proposed in discussion consumes ET01 edges and needs nothing else new.

## Considered and declined

- **A summary tag on functor edges** (faithful / full / equivalence / forgets-data): regresses the sameness amendment; the flow edge needed twelve domain-scoped property claims to state the truth at two primes, and "forgets-data" collapses the LN-S01 trichotomy.
- **A fused twist-or-isogeny type**: twists are SN02 after base change with torsor data, isogenies are SN11; one arrow type would hide exactly the mathematics the tower separates.
- **Nullable tag attributes**: every absent value stays a park with a reason; four distinct gutters, no silent nulls.
- **Theorem nodes** (`theorem_bridge`): assertions are claims and comparisons are edges with evidence cards; a third home for the same fact invites double counting.
- **Hyperedges**: declined above; reify the middle object.

## Exit test for this proposal

Adopted when: the registry (amended as R05 sees fit) is accepted by the owner against a revision; every existing relation edge carries an accepted classification; the ET05 test pair exists as fixtures; and no licensed-consequence rule contradicts a gate in DATA_STRUCTURE or the freeze. Until then this document binds nobody and changes nothing.
