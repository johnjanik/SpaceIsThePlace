# Lane registry · principle coordinates

**Baseline:** 20 December 2026 · [Review rules](ONTOLOGY.md) · [Matrix](COVERAGE_MATRIX.md) · [Work plan](WORK_PLAN.md) · [Principles, lenses and shadows](../principles_lenses_shadows.md) · Draft throughout; architecture accepted in design discussion 2026-12-20, individual values not humanly reviewed. Matrix integration pending.

A **measurement** is a record-level typed partial assignment: it takes a register record and returns a value in a declared ordered value set, under stated hypotheses. A **lane** is a registered measurement. An **axis** of the visualization is a principle; a lens selects one lane per principle; a record's coordinate vector is the tuple of its values in the active lanes. The frame rotation reads only at detents; mid-rotation frames are transition, never evidence.

## Reading the register

- **Rank** gives the epistemic grade, displayed distinctly on every axis. *Theorem-valued*: the value is a cited mathematical fact. *Graph-derived*: a deterministic function of the reviewed typed graph, computed at release time and stamped with the graph release hash; recomputable bit-identically by anyone holding the dataset; its drift across releases measures review progress, not mathematical change. *Curated ordinal*: an editorial ladder with the same legal status as an MSC assignment, a navigation aid and never license for an arrow. Lean is not the computation layer for graph-derived lanes; per [work plan L1](WORK_PLAN.md) it may later audit the derivation functions against a registry export.
- **Scale** is ordinal, integer or extended-real. Ordinal lanes render with rank spacing (ticks at realized values); only genuinely metric lanes get metric spacing. No derived quantity ever combines values from two lanes without a cited theorem defining it.
- **States.** Undefined, N/A (with recorded reason), infinite, and unknown/not-yet-reviewed are distinct, and each gets a labeled gutter at the end of the axis. A record missing a value on a visible axis parks in the gutter, never at zero. Zero, negative, fractional and infinite values remain distinct states per the [work plan](WORK_PLAN.md).

## 1. The principle boundary

Two kinds of relations can hold between measurements and the registry keeps them apart:

- An **identification** is a reviewed theorem that two measurements agree, or that one refines or systematically bounds the other, *as answers to the same question on their common domain* (covering = Hausdorff dimension on manifolds; Krull = transcendence degree on integral varieties). Chart changes for one quantity.
- A **law** is a reviewed theorem relating different quantities, usually with auxiliary terms (Riemann–Roch, Hurwitz). A law presupposes its sides measure different things.

**A principle is an equivalence class of measurements under the closure of: factoring through the same answer object of a record, or being linked by identifications. Laws never merge classes. Assertion-level measures (status, review stage, language applicability, Lean state) are excluded by type and stay in the evidence and language channels.**

Consequences. Moduli dimension of an object and dimension of its classifier are related across two records by transport along a classification edge; transport identities live on edges, not in the lane web, so C and D stay separate principles. Laws render as frontiers in the point cloud (the Hurwitz wall in the Sy × D plane); identifications are invisible infrastructure. Clusters and frontiers in editorial or graph-derived coordinates are hypothesis generators; no theorem from a cluster, extending the no-theorem-from-adjacency rule.

### Fission and fusion protocol

The number of axes n is an output of review, not a decree. A measurement family becomes a new principle (n → n+1) only when all of the following are recorded in this register:

1. It is record-level, not assertion-level.
2. It is applicable in principle to most record kinds, with the same totality the current five enjoy.
3. A documented search finds no identification path and no shared answer object linking it to any existing class; absences are recorded with reasons, like N/A.
4. The five-question inspector card cannot host it without paraphrase loss.
5. User sign-off, as a dated register entry. The candidate then receives a position in the cyclic axis order (its cycle neighbors are the only presentation consequence, since mid-click mixing concentrates on adjacent axes) and the frame generator log P is regenerated for the (n+1)-cycle.

Fusion is symmetric: new identifications connecting two classes merge them and decrement n, as a dated register entry. Candidate future fission for calibration: logical/computational complexity (decidability, proof-theoretic strength); record-level, broadly applicable, with no known identification into the current five.

## 2. Citation locators

Every theorem-valued entry carries one or more locators. Partner commerce never touches this table: canonical data stores identifiers only; a presentation-layer resolver maps ISBN or DOI to partner links, marked as such in the inspector, so partners can change without touching a reviewed record.

| Locator type | Content | Notes |
|---|---|---|
| mathlib | Declaration name, toolchain version, commit | Formal counterpart, never a substitute for the human source; hypothesis mismatches with the cited text are recorded as content |
| doi / arxiv | Identifier | Papers |
| isbn | ISBN plus chapter and theorem locus | Books; locus follows the [ontology](ONTOLOGY.md) locator rule |
| url | Stable link | Last resort; prefer the above |

**Dual citation rule.** A claim cites its human source and, where one exists, its formal counterpart, with a mismatch note when hypotheses differ. Lean verification status remains a separate column per the [work plan](WORK_PLAN.md).

## 3. Lane records

First listed lane of each principle is the registry default. All rows 🟡 draft, 🔍 evidence pending unless noted.

### Dimension (D)

The existing typed dimension records of [DIMENSIONS.md](DIMENSIONS.md) and the register are the lanes; this table names them. Rank, degree, cardinality, conductor and period remain separately labelled data per the [ontology rules](ONTOLOGY.md).

| ID | Lane | Values · scale | Rank | Domain |
|---|---|---|---|---|
| LN-D01 | Real geometric | extended integer · metric | theorem | manifolds, real Lie groups, real loci |
| LN-D02 | Complex analytic | extended integer · metric | theorem | complex manifolds and analytic spaces |
| LN-D03 | Krull | extended integer · metric | theorem | rings, schemes, varieties |
| LN-D04 | Relative | integer · metric | theorem | morphisms, families |
| LN-D05 | Stack | integer incl. negative · metric | theorem | algebraic and topological stacks |
| LN-D06 | Covering | extended integer · metric | theorem | topological spaces |
| LN-D07 | Hausdorff | nonnegative real · metric | theorem | metric spaces (metric-dependent) |
| LN-D08 | Spectral | nonnegative real · metric | theorem | spectral triples, operator-algebraic records |
| LN-D09 | Cohomological / homotopy level | extended integer · ordinal | theorem | sheaves, complexes, n-types |

### Symmetry (Sy)

| ID | Lane | Values · scale | Rank | Domain |
|---|---|---|---|---|
| LN-SY01 | Continuous symmetry: dim of automorphism group / group scheme; for stacks, inertia dimension at the point | extended integer · metric | theorem | records with a declared automorphism object |
| LN-SY02 | Discrete symmetry: order of the finite automorphism or component group | extended integer · ordinal | theorem | same |
| LN-SY03 | Arithmetic image: ℓ-adic Lie dimension of the Galois image of the declared representation | integer · metric | theorem | records with a declared Galois representation |
| LN-SY04 | Holonomy dimension | integer · metric | theorem | G-structured geometric records |

### Structure (S)

| ID | Lane | Values · scale | Rank | Domain |
|---|---|---|---|---|
| LN-S01 | Forgetful depth: number of structure-forgetting steps (faithful, not fully faithful) in a longest reviewed chain of forgetful edges from the record's kind to its base kind; property-forgetting (fully faithful) steps count zero; stuff-forgetting (non-faithful) edges terminate chains. Trichotomy per Baez–Shulman, *Lectures on n-Categories and Cohomology* 🔍 Forgetful depth measures Hom behavior only and implies nothing about object collisions: a faithful, structure-forgetting step can merge objects (MA24; amendment 2026-12-20) | nonnegative integer · ordinal | graph-derived | all kinds, relative to the reviewed graph release |
| LN-S02 | Base depth: Krull dimension of the declared base | extended integer · metric | theorem | records with a declared base |

Classifying each forgetful edge as forgetting properties, structure or stuff is the same review effort the information-loss lens requires; one review feeds both.

### Classification (C)

| ID | Lane | Values · scale | Rank | Domain |
|---|---|---|---|---|
| LN-C01 | Moduli dimension at the object, in its declared moduli problem (link the classifier record); stacky negatives allowed; rigid = 0 | integer incl. negative · metric | theorem | records that are points of a reviewed moduli problem |
| LN-C02 | Deformation tangent dimension of the deformation functor | extended integer · metric | theorem | records with a reviewed deformation theory |
| LN-C03 | Classification regime: classified / finite list / tame / wild / open; theorem-graded where a tame–wild theorem exists | ordinal | curated, theorem-graded | all kinds |

**Classifier rule.** A record of kind classifier is the classification; its own C lanes read N/A-as-classifier, with the reason recorded, and selection highlights the classified family instead.

### Realization (R)

| ID | Lane | Values · scale | Rank | Domain |
|---|---|---|---|---|
| LN-R01 | Realization breadth: count of registry worlds holding a reviewed established manifestation of this identity; conjectural manifestations counted only under the evidence filter, rendered as a dashed extension, never merged | nonnegative integer · ordinal | graph-derived | all identities; depends on the shadow registry (pending document) |
| LN-R02 | Reconstruction strength: 0 none / 1 some faithful realization / 2 conservative system / 3 fully faithful system / 4 equivalence; the value carries mathematical status (established / conjectural) separately. The ladder is an editorial ordering of evidence kinds, not a chain of implications: a conservative system need not be faithful, and for exact realizations of abelian categories one faithful realization already yields a conservative system. Stored truth is the per-property claims of the system on their stated domains; this ordinal is derived display (amendment 2026-12-20) | ordinal | curated | all identities |

### Identifications (intra-principle glue)

| ID | Statement | Hypotheses | Source | Status |
|---|---|---|---|---|
| LN-I01 | LN-D06 = LN-D07 attainable: covering dim ≤ Hausdorff dim for every compatible metric, with equality at some metric | separable metric spaces | Szpilrajn 1937; Pontryagin–Schnirelmann; Hurewicz–Wallman VII | 🔍 |
| LN-I02 | LN-D01 = 2 · LN-D02 | smooth complex points | standard | 🔍 |
| LN-I03 | LN-D03 = transcendence degree | integral finite-type over a field | Hartshorne I.1 | 🔍 |
| LN-I04 | LN-D05 = LN-D03 | schemes regarded as stacks | Stacks Project (locator pending) | 🔍 |
| LN-I05 | LN-D08 = LN-D01 | canonical spectral triple of a compact spin manifold | Connes, spectral characterization of manifolds | 🔍 |
| LN-I06 | LN-SY04 ≤ dim of the structure group | G-structured manifolds | Joyce, chapters on holonomy | 🔍 |
| LN-I07 | LN-C02 = LN-C01 | unobstructed problems with automorphisms accounted | Hartshorne, *Deformation Theory* | 🔍 |

**Laws (cross-principle, displayed as frontiers, never merging).** Hurwitz: LN-SY02 ≤ 84(g−1) for curves of genus g ≥ 2. Riemann–Roch bookkeeping behind dim Bun_GL₂ = 4(g−1), see [DIMENSIONS.md](DIMENSIONS.md). Serre open image: LN-SY03 = 4 for non-CM elliptic curves over ℚ, 2 for CM (Serre 1972).

## 4. Default lane by kind

The scaffold's default floor assignment ("real geometric where valid") is the top of this table; the lens may override per principle.

| Kind | D default | Sy | S | C | R |
|---|---|---|---|---|---|
| Manifold, Lie group, real locus | LN-D01 | LN-SY01 | LN-S01 | LN-C01 | LN-R01 |
| Topological space | LN-D06 | 〃 | 〃 | 〃 | 〃 |
| Metric space | LN-D07 | 〃 | 〃 | 〃 | 〃 |
| Scheme, variety, motive (via source) | LN-D03 | 〃 | 〃 | 〃 | 〃 |
| Stack | LN-D05 | 〃 | 〃 | N/A-as-classifier where kind = classifier | 〃 |
| Operator-algebraic record | LN-D08 | 〃 | 〃 | LN-C01 | 〃 |

## 5. Pilot fixture · M1 records in default lanes

Acceptance fixture for the lane registry and for the first data-carrying build of the wheel. Cell format: value (lane). Parked cells name their gutter and reason. Graph-derived cells await the first stamped graph release. All values 🟡 draft.

| Record | S | Sy | D | C | R |
|---|---|---|---|---|---|
| [F01](FOUNDATIONS.md) finite set, instance n = 3 | 0 (S01: base kind) | 0 (SY01); 6 (SY02: n!) | 0 (D06) | 0, rigid (C01); classified by cardinality (C03) | pending registry; recorded comparisons: F02 duality, F03 geometric points |
| [C01](FOUNDATIONS.md) Cantor space | 1 expected (S01: Top→Set) 🔍 | 0 (SY01: Homeo has a basis of open subgroups); infinite (SY02) | 0 (D06); sibling [C02](FOUNDATIONS.md) carries log 2 / log 3 (D07) | 0, rigid (C01); classified, Brouwer characterization (C03) | pending registry; recorded: C02 |
| [R04](FOUNDATIONS.md) irrational rotation algebra | derive at release (S01) | ≥ 2 via canonical torus action (SY01) 🔍 | 2 (D08: canonical spectral triple, Connes) | 1 (C01: θ up to ±θ mod 1, Rieffel; Pimsner–Voiculescu) | pending registry; recorded: R02 covariant representations; contrast [R01](FOUNDATIONS.md) coarse collapse |
| [B03](DIMENSIONS.md) BGL₂ | derive at release (S01) | 4 (SY01: inertia = GL₂) | −4 (D05) | N/A-as-classifier (represents rank-2 bundles) | pending registry; recorded: B01/B02 variants |
| [B04](DIMENSIONS.md) Bun_GL₂, genus 2 | derive at release (S01) | 1 at stable points (SY01: scalar 𝔾ₘ) 🟡 | 4 (D05: 4(g−1)) | N/A-as-classifier | pending registry; recorded: mapping stack to B03 |
| [E01](DIMENSIONS.md) elliptic curve E/ℚ | 2 expected (S01: scheme→Top→Set) 🔍 | 0 (SY01); 2 (SY02: j ≠ 0, 1728); 4 non-CM / 2 CM (SY03: Serre) | 1 (D03); D01 parked: no canonical real structure, see E02 real 2 | 1 (C01: M₁,₁ = E04) | pending registry; recorded: E02, E05, E06 |
| [H01](DIMENSIONS.md) compact G₂ | derive at release (S01) | 14 (SY01: Aut = adjoint G₂, outer trivial); 1 component (SY02) | 14 (D01) | 0, rigid (C01); classified, Killing–Cartan (C03) | pending registry; recorded: representation on ℝ⁷ |
| [H02](DIMENSIONS.md) compact G₂-manifold | derive at release (S01) | 0 (SY01: full holonomy ⇒ b₁ = 0, no Killing fields, Joyce); finite (SY02); 14 (SY04: holonomy exactly G₂) | 7 (D01) | b³(M) (C01: Joyce moduli theorem) | pending registry |
| [M04](ARITHMETIC.md) quadratic sign motive | derive at release (S01) | 0 (SY01); 2 (SY02: C₂); 0 (SY03: finite image) | 0 (D03 of source; rank 1 labelled) | 0, rigid (C01); classified, rational C₂ representations (C03) | recorded: M05 Galois, M06 Dirichlet, M07 automorphic, M08/M09 analytic, A10 dynamical; LN-R02 = 4 on the Artin subcategory 🟡 |
| [A05](ARITHMETIC.md) adèle class space | derive at release (S01) | 1 (SY01: idèle-class scaling, A04 ≅ ℝ₊ × compact) 🟡 | parked: D06 undefined on the non-Hausdorff quotient; periods log p are labelled data at A09 | parked: unknown (crown; distinct from N/A) | established: operator/dynamical chain A07–A09; dashed: A12 motivic, Gaussian proposal |

**Check.** The fixture is chosen to exercise every rule once. E01 against M04 separates on LN-SY03 alone (4 against 0): Serre's theorem as a visible gap. H01 against H02 shows the same group number 14 appearing as LN-SY01 of a group and LN-SY04 of a manifold, two different questions, while continuous isometries sit at 0: symmetry against holonomy as the [DIMENSIONS.md](DIMENSIONS.md) pilot demands. B03 and B04 exercise the classifier rule and negative stack dimension. C01/C02 show one identity moving under lane choice (0 against log 2/log 3). A05 exercises both gutters, unknown and undefined, and the dashed conjectural extension of breadth. M04 is the widest reviewed constellation in the register and anchors LN-R02's top value on an established subcategory, in contrast with the conjectural strength 3 of general motivic reconstruction.

## 6. Gates

**Gate LN1.** Every lane record carries value type, scale, rank, domain, states, and its identifications or their documented absence. **Gate LN2.** Every fixture cell is either a value with lane tag and source, or a parked state with reason; zero silent zeros; human review of each value. **Gate LN3.** Graph-derived cells recompute bit-identically from the stamped release; LN-S01's edge trichotomy assignments reviewed before the first computation. **Gate LN4.** Fission and fusion events only as dated entries under the protocol of section 1.
