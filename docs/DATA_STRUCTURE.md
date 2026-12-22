# Data structure · the graph and the sameness tower

**Baseline:** 20 December 2026 · [Review rules](ONTOLOGY.md) · [Lane registry](LANES.md) · [Matrix](COVERAGE_MATRIX.md) · [Work plan](WORK_PLAN.md) · Draft throughout; architecture accepted in design discussion 2026-12-20. Decided against: a single disjoint-set structure as the primary representation; the discussion record is in this document's rationale notes.

Two layers. The **authoritative layer** is the typed reified multigraph of the work plan: records, assertions (the lane values of [LANES.md](LANES.md)) and edges carrying type, direction, variance, hypotheses, witness and status. This Yoneda-inspired representation preserves recorded arrows and witnesses. The [Yoneda lemma](https://stacks.math.columbia.edu/tag/001L) applies to the full represented functor with its naturality data. Recovering an object from selected observations requires a separate theorem with explicit hypotheses and a specified notion of sameness. The **index layer** is a family of disjoint-set (union-find) partitions derived from the graph, one per registered sameness notion per graph release. Partitions answer equivalence-flavored queries in near-constant time; they are caches, rebuilt bit-identically from a release, and are never a source of truth.

## Reading rules

- **Union is decategorification.** A union-find merge records "indistinguishable, unconditionally, without witness, direction or scope". Mathematics in this atlas is scope-relative sameness, so no partition is global: each lives at one registered notion, built only from edges that are genuine equivalences under that notion, at or above a declared status threshold (established by default, per the evidence filter).
- **Proof-producing only.** Every union stores the edge that caused it (Nieuwenhuis–Oliveras proof forests). Every positive answer cites a witness path of register edges.
- **Absence is not distinctness.** "Not in the same class" means no reviewed path at this release. Reporting two records as *distinguished* requires a separating invariant: a lane, invariant under the notion in question, with different established values. Three verdicts exist: identified (witness path), distinguished (separating invariant), open.
- **No un-union.** Review retracts and splits; partitions therefore rebuild per release (near-linear, trivially cheap at register scale). If live retraction is ever needed, dynamic-connectivity structures exist at polylogarithmic cost; the release rebuild is preferred because it matches the stamp discipline of [LANES.md](LANES.md).

## 1. Sameness notion registry

Curated like the lane registry; each notion has a domain, a status, and reviewed refinement relations. First entries, 🟡 draft:

| ID | Notion | Domain | Notes |
|---|---|---|---|
| SN01 | Identity of record | all | The finest notion; the trivial partition |
| SN02 | Isomorphism in the declared world | records of one world | Parameterized by world; the default working notion |
| SN03 | Homeomorphism | topological records | |
| SN04 | Diffeomorphism | smooth records | Strictly finer than SN03: exotic ℝ⁴ and Milnor spheres are the strictness witnesses 🔍 |
| SN05 | Isometry | metric records | Strictly finer than SN03 |
| SN06 | Homotopy equivalence | topological records | Coarser than SN03 |
| SN07 | n-truncated equivalence | homotopical records, per n | A tower within the tower: S² and the point merge at n = 1 and split at n = 2 (O03) |
| SN08 | Morita equivalence | algebras, categories | Coarser than SN02 |
| SN09 | Derived equivalence | schemes, algebras | Coarser than SN02 |
| SN10 | Birational equivalence | varieties | Coarser than SN02 |
| SN11 | Isogeny | abelian varieties | Coarser than SN02; see the coarsening law below |
| SN12 | Image-indistinguishability under a declared realization edge | identities with that manifestation | Parameterized by the edge; Betti-image merges the unit and sign motives, the register's own object-collision witness (MA24: a failure of fullness and essential injectivity under a faithful functor; amendment 2026-12-20) |

**Refinement facts are reviewed claims.** Each "strictly finer" entry carries a witness pair, with source, like any other register claim. The lattice of registered notions ordered by refinement is the **sameness tower**.

## 2. Standard queries

| Query | Answer |
|---|---|
| find(x, SN, release) | Class representative and access to the witness forest |
| sameAs(x, y, SN) | identified + witness path · distinguished + separating invariant · open |
| spectrum(x, y) | The verdict at every registered notion: the pair's sameness spectrum |
| distinguishingLens(x, y) | The finest registered notions at which the pair is distinguished |
| identifyingLens(x, y) | The coarsest registered notions at which the pair is identified |
| coarsen(SN, edge) | The image partition under a realization edge, and whether it strictly coarsens |

The spectrum is the information-loss lens made computable: theorems appear as the exact rungs where a pair merges or separates. The fifteen regression examples of [LESSONS_LEARNED](../LESSONS_LEARNED.md) are merge/split pairs read off the tower; a sample:

| Pair | Merges at | Splits at | Register |
|---|---|---|---|
| S² and the point | SN07, n = 1 | SN07, n = 2 | O03 |
| Cylinder and Möbius strip | base-and-fiber data (SN12-type) | SN02 bundle isomorphism | O04 |
| SL₂ and PGL₂ | Dynkin-diagram image (SN12-type) | SN02 of root data | O11 |
| Unit and sign motive | SN12 over the Betti edge | SN02 (Frobenius at 3 separates) | MA24, O12 |
| Isogenous elliptic curves | SN11; and SN12 over the L-function route | SN02 | pending intake |

## 3. Coarsening along functors

Every realization edge pushes each partition forward to its target world, and only under an established preservation claim for that notion on the stated domain (amendment of 20 December 2026). **A functor edge induces no merging on a class exactly when it is essentially injective there (isomorphic images force isomorphic sources); the pushed isomorphism partition equals the source partition exactly then. Full faithfulness is the standard witnessable certificate; faithfulness alone is neither necessary nor sufficient.** Two permanent counterexamples, fixed by the canonicalization plan §2: the forgetful functor from rational C₂-representations to vector spaces is faithful yet merges the unit and sign lines, whose source Hom space is zero while the target's is one-dimensional (MA24); and the functor from B(G) of a nontrivial group to the point merges no objects yet identifies distinct endomorphisms, so is not faithful. Each functor edge therefore carries five separately witnessed, separately statused properties on a stated domain: faithful, full, essentially injective, essentially surjective, conservative; full faithfulness and equivalence are their named conjunctions. These form a partial order, not a ladder: fully faithful implies conservative, faithful and conservative are incomparable in general, and extra hypotheses (exact functors of abelian categories) add implications, each recorded as its own claim. This gives the information-loss lens an exact computational test, and it gives laws a home: that the L-function route identifies precisely the isogeny classes is a theorem (Faltings), recorded as the coarsening law of the Hasse–Weil edge. The world map's arrows thus each carry, besides status and scope, their coarsening behavior, reviewable like everything else.

**Edge types are registered.** Since 21 December 2026 the vocabulary of edge types lives in `data/entities/edgetypes.json` under the adopted [ET registry](review/GPT_PROPOSAL_ET_REGISTRY.md): twelve families whose subtypes fix signatures, licensed consequences and forbidden inferences. The family alone authorizes nothing.

## 4. The three sanctioned uses of union-find

1. **Alias and redirect resolution.** Intake deduplication per [ONTOLOGY.md](ONTOLOGY.md): Union(alias, canonical), Find yields the persistent ID. The redirect log is authoritative and replayable; splits are handled at rebuild with new IDs and redirects, never by un-union.
2. **The tower partitions** of section 1, including the theorem-only route filter and the projection-collision behavior of the prototypes.
3. **Congruence closure for intake matching and the Lean bridge**: e-graph methods (union-find plus congruence) to recognize that two intake rows denote the same object modulo established rewrites, with proofs. This is the same machinery as Lean's congruence-closure tactic, which is the right omen: the structure belongs in the index and proof layers, not in the ontology.

The principle boundary of [LANES.md](LANES.md) (a principle is a connected component of measurements under identifications) is computed by the same machinery over a different vertex set: measurements rather than records. One implementation, two webs.

## 5. Consequence for the lane registry

Each lane gains an **invariance field**: the coarsest registered sameness notion under which its values are invariant. Covering dimension descends to SN03; Hausdorff dimension only to SN05 (a homeomorphism can change it, which is the Cantor pilot's lesson); the ℓ-adic image dimension to SN02 of Galois representations. A lane may serve as a separating invariant for a pair only at notions where it is invariant. Adding this column to [LANES.md](LANES.md) is an open edit, tracked here. 🔍

## 6. The Mathlib bridge: index, not partition

Mathlib's organizing structure is a directed acyclic hierarchy of typeclasses and instance projections, on the order of a few hundred thousand declarations; flattening it into equivalence classes would destroy the structure that makes it usable. The ambition is therefore to **index** it, per work plan L5: atlas records link to declarations, and the formalization column reports independently.

Two concrete bridges:

- **Instance projections are formalized forgetful functors.** Chains like CommRing → Ring → Monoid are the Mathlib counterpart of LN-S01's structure-forgetting chains, so the forgetful-depth lane acquires a formally grounded variant computed from the Mathlib hierarchy, promoting part of the structure axis from graph-derived toward theorem-valued. 🔍
- **Union-find's role stays internal**: definitional-equality and congruence classes during matching of atlas records to declarations, exactly the role it plays inside Lean already.

## Gates

**Gate DS1.** The graph is the only persisted truth; every partition rebuilds bit-identically from its stamped release. **Gate DS2.** Every union carries its witness edge; every "identified" cites a path, every "distinguished" cites a separating invariant valid at that notion; absence of a path is always reported as open, never as distinct. **Gate DS3.** Every sameness notion carries domain, status, and refinement relations with strictness witnesses. **Gate DS4.** The alias redirect log replays to the current resolver state; splits produce new IDs with redirects per the ontology rules. **Gate DS5.** Each realization edge's coarsening behavior is recorded as separately witnessed property claims (faithful, full, essentially injective, essentially surjective, conservative), each with domain and status; no property is claimed from an absence of observed failures, and absence of merging bears on essential injectivity, never on faithfulness (amendment 2026-12-20).
