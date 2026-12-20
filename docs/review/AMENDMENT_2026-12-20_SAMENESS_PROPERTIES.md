# Decision packet · sameness properties recorded separately

**20 December 2026 · Canonicalization plan §2 · Status: accepted**

| | |
|---|---|
| Decision | Keep SN12 as image-indistinguishability under a specified realization and target comparison. Record object collisions, morphism behavior (faithful, full), conservativity and equivalence evidence separately, each as a witnessed claim with its own domain and status. A functor transports a sameness notion only under an established preservation claim on the stated domain. |
| Proposed by | The canonicalization plan §2 (drafted with ChatGPT); independent verification and this packet by Claude (llm) |
| Reviewer and sign-off | John Janik, project owner, 20 December 2026, in session (quote: "I confirm and sign-off, please land the amendment") |
| Introducing commit | The commit carrying this file |

## The error being corrected

[DATA_STRUCTURE.md](../DATA_STRUCTURE.md) §3 formerly stated: "A functor edge is faithful on a class exactly when it induces no merging there; full faithfulness of a collection means the pushed partition equals the source partition." The property that forbids object mergers is essential injectivity, not faithfulness, and the pushed partition equals the source partition exactly under essential injectivity. The design freeze's honesty mechanic repeated the error ("projection collisions only under non-faithful lenses"), and the SN12 register row mislabeled MA24 as a "non-faithfulness witness".

## Permanent counterexamples (verified by direct computation)

1. **Faithful with collisions.** The forgetful functor from rational representations of C₂ to rational vector spaces. Hom(unit, sign) in the source: an equivariant map is a scalar c with c = −c, so the space is zero. In the target: Hom(ℚ, ℚ) = ℚ, one-dimensional. The functor is faithful (injective on every Hom), not full, and merges the non-isomorphic unit and sign lines. This is MA24, now labeled an object-collision (fullness and essential-injectivity failure) witness.
2. **No collisions without faithfulness.** B(G) → pt for a nontrivial group G: one source object, so no pair to merge (essentially injective, and even full and essentially surjective), yet all of G collapses to the identity, so not faithful. It is also conservative, vacuously.
3. **Faithful, not conservative.** The inclusion of the walking arrow {0 → 1} into the walking isomorphism sends a non-isomorphism to an isomorphism.

## Implications actually available

Fully faithful implies faithful, conservative and essentially injective; equivalence implies everything. Faithful and conservative are incomparable in general (counterexamples 2 and 3). Conditional implications exist and must carry their hypotheses as claims: an exact faithful functor between abelian categories is conservative (its kernel and cokernel detection does the work), which is why LN-R02's "1 some faithful realization / 2 conservative system" ordering is editorial, not logical: under the usual exactness hypotheses one faithful realization already yields a conservative system, while a derived-category system can be conjecturally conservative with faithfulness unavailable.

## What changed, by file

- [DATA_STRUCTURE.md](../DATA_STRUCTURE.md) §3: corrected statement; counterexamples 1 and 2 fixed in place as permanent tests; five separately witnessed properties per functor edge; pushforward requires a preservation claim. SN12 row: witness relabel. Gate DS5: property-vector wording; absence of merging bears on essential injectivity, never faithfulness.
- [DESIGN_FREEZE.md](../DESIGN_FREEZE.md): honesty mechanic reworded (collisions governed by essential injectivity); dated amendment appended under §5.
- [LANES.md](../LANES.md): LN-S01 keeps its Baez–Shulman trichotomy unchanged (it is about Hom behavior and was correct; the counterexample is consistent with it: forgetting the action forgets structure, counts one, merges objects) plus an explicit non-inference note. LN-R02 survives as a curated display ordinal with the editorial-ordering note; stored truth is the per-property claims.
- [SCHEMA.md](../../data/schema/SCHEMA.md): fixed predicate vocabulary for functor-property claims (`faithful-on`, `full-on`, `fully-faithful-on`, `essentially-injective-on`, `essentially-surjective-on`, `conservative-on`, `preserves-SNxx-on`), one property per claim.
- [principles_lenses_shadows.md](../../principles_lenses_shadows.md): consistent as written (full faithfulness defined correctly; "these properties can overlap"); essential injectivity added to the information-loss lens list.
- [CANONICALIZATION_AND_CONSISTENCY_PLAN.md](../CANONICALIZATION_AND_CONSISTENCY_PLAN.md) §2: marked decided.

## Tests and downstream recomputation

The counterexamples become `claims.jsonl` rows once their referents enter `data/` during canonicalization (claims cannot yet cite register-only IDs such as MA24); pilot 1 exercises counterexample 1 per plan §4. Downstream values: no stored lane values change. LN-S01 is unchanged in definition and no graph-derived release has been computed yet; LN-R02's recorded fixture value (M04 at 4 on the Artin subcategory, established) is an equivalence claim and stands. The display rule going forward: per-property chips with established / conjectural / open states; any scalar or ordinal summary is derived and labeled editorial.
