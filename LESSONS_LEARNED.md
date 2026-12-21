# Lessons learned from the mathematical atlas

**Build handoff after O01–O15 · 19 December 2026**

The atlas should let a visitor follow a mathematical object through a change of viewpoint and answer three questions. **What stayed the same? What was forgotten? What extra choice would let me go back?** These questions give the rotating lens a mathematical purpose.

Read this alongside the [work plan](docs/WORK_PLAN.md), [ontology](docs/ONTOLOGY.md) and [coverage matrix](docs/COVERAGE_MATRIX.md). At this checkpoint 377 draft records carry 733 MSC2020 assignments across 305 codes. They link to 467 of 795 source rows. A link can cover only part of a compound row. No row has received final human approval. These are historical counts. Use the matrix for current status.

## 1. What the scaffold should mean

Keep one mathematical graph behind the planar triptychs. On each selected floor place classifiers, descent and categorical coefficients on the left, geometric bases in the center, and observable algebras and spectral realizations on the right. Allow a record to appear in more than one place. Give each appearance its own placement and the same persistent record ID. Give genuinely different objects separate IDs, even if they share a name or a drawing.

**Nesting makes a claim.** Use it only when the inclusion or membership is justified in the displayed scope. The 45 master families and six territories overlap. Proximity, color, shared MSC codes and common dimension are navigation aids. None licenses a mathematical arrow.

Each inspector should answer the five organizing questions.

| Principle | What the visitor needs to see |
|---|---|
| Structure | Object kind, base, maps, chosen structures and hypotheses |
| Symmetry | Acting group, automorphisms, stabilizers and any ineffective action |
| Dimension | Named convention, value or formula, parameters and where it applies |
| Classification | Test objects, families classified, arrows between them and the chosen equivalence relation |
| Realization | Construction, direction, data preserved or lost, and conditions for reconstruction |

Keep three meanings of classification separate. An MSC2020 code indexes a subject. A family places an object in a mathematical context. A classifier such as a stack represents a moduli problem. Searching for one should never silently substitute another.

## 2. How the lenses should behave

- **Dimension** selects a measurement. Start with real geometric dimension where meaningful. Keep complex, Krull, relative, stack, Hausdorff and other conventions independently selectable. A missing measurement stays unplaced with a reason. Zero, negative, fractional, infinite, unknown and inapplicable are distinct states. Show rank, degree, period and homotopy level with their own labels.
- **Incarnation** is one lens family. Allow the Langlands chart to recur on every relevant floor. Filter by base, coefficients and version of the correspondence. Leave a position empty when a comparison is unavailable. A visually symmetric triptych cannot supply a missing theorem.
- **Relations** compose with both lenses. Preserve source, target, variance, intermediate objects, hypotheses and evidence. Draw a correspondence through its middle space and both maps. Show a limit with its indexing diagram. A duality needs its variance and scope. A forgetful map needs an explanation of its fibers.
- **Evidence** applies to individual claims. Keep definitions, proved comparisons, conjectures, analogies and proposals visually distinguishable even without color. A theorem-only route must exclude unsupported edges, including when a longer path is collapsed.

When a lens hides the selected record, preserve its ID and explain which filter removed it. Returning to the previous lens should restore its context. Make mathematical layer changes distinct from camera rotation.

### Four simultaneous readings

| Reading | Question to ask before drawing an edge |
|---|---|
| Grothendieck | What is a point over a test object T? Can it vary in families, carry automorphisms or detect nilpotents? |
| Tannakian | Which tensor category, base field and fiber functor are supplied? Which group can actually be recovered? |
| Connes | Which functions, groupoid algebra, completion, representation or operator have been chosen? What becomes invisible on the coarse space? |
| Scholze | Which site, test category, descent condition and coefficients are in use? Which functors and comparisons exist there? |

Show all four assessments together. Record “unknown” separately from “inapplicable” and explain the latter. These readings can coexist without giving equivalent reconstructions.

## 3. Fifteen examples that should become regression tests

Each row links to the mathematical record. The right column proposes observable behavior for a future build. These checks supplement the eight pilots in the work plan.

| Review | Example | A correct atlas lets the visitor see |
|---|---|---|
| O01 | [Three vertices](docs/OBJECTS_01_CELLS.md#k06) | Adding the filled triangle changes dimension from one to two without changing the vertex set. Show the face data. |
| O02 | [Cantor space](docs/OBJECTS_02_COMPACT.md#p15) | Swapping two coordinates preserves the space while changing the first-coordinate projection. Keep the chosen presentation visible. |
| O03 | [Truncation](docs/OBJECTS_03_STABLE.md#d09) | The sphere S² and a point agree at the fundamental-groupoid level. Restoring π₂ distinguishes them. |
| O04 | [Interval bundles](docs/OBJECTS_04_BUNDLES.md#l17) | The cylinder and Möbius strip share base and fiber. Gluing changes the number of boundary components. |
| O05 | [Metric rescaling](docs/OBJECTS_05_COMPARISON.md#g01) | Doubling distances preserves open sets and changes the Lipschitz bound. Camera zoom must change neither. |
| O06 | [Bernoulli model](docs/OBJECTS_06_INFORMATION.md#i08) | Two parameters entering through their sum give a one-dimensional image and rank-one Fisher matrix. |
| O07 | [Projective completion](docs/OBJECTS_07_AFFINE.md#j12) | Parallel affine lines acquire a common point at infinity. Label the added boundary and the affine chart. |
| O08 | [Contact structure](docs/OBJECTS_08_INTEGRABILITY.md#n06) | Doubling the contact form fixes its plane field and halves the Reeb vector. Distinguish a structure from its representative. |
| O09 | [Cusp](docs/OBJECTS_09_SINGULARITIES.md#v04) | Normalization is a homeomorphism on complex analytic points here, yet the inverse fails to be regular. Keep the category on the arrow. |
| O10 | [Affine towers](docs/OBJECTS_10_LIMITS.md#y14) | Appending zero gives finite-support sequences in the colimit. Forgetting the last coordinate gives all sequences in the inverse limit. Display the transition maps. |
| O11 | [Integral root data](docs/OBJECTS_11_ROOTS.md#w16) | SL₂ and PGL₂ share a Dynkin diagram. Exchanging roots and coroots in the integral lattices distinguishes the dual pair. |
| O12 | [Prime 3](docs/OBJECTS_12_COVERS.md#u20) | Hold the period fixed and switch coefficients. The trivial and quadratic sign lines give different return maps. |
| O13 | [Closed analytic disc](docs/OBJECTS_13_AFFINOIDS.md#z14) | Keep the Tate algebra fixed and switch between maximal ideals, real-valued seminorms and valuation classes. The Gauss point has no classical rigid counterpart. |
| O14 | [Nodal family](docs/OBJECTS_14_LOG.md#dg14) | For xy = t, fixed positive order a+b=c gives a closed interval. Fixed phase uv=w at the node gives a circle. Label the two tests separately. |
| O15 | [Weighted circle action](docs/OBJECTS_15_ORBIFOLDS.md#st12) | Weights (1,1) and (2,3) on S³ both yield a coarse sphere. Only the second has exceptional orbits of orders two and three. |

## 4. Two routes to rehearse before building the full atlas

### Follow a classifier across dimensions

Select [BGL₂](docs/OBJECTS_15_ALGEBRAIC.md#st21). Its algebraic stack dimension is −4. Choose a smooth projective geometrically connected curve C of genus g and pass to the stack of maps from C to BGL₂. A test family now consists of rank-two bundles on C × T. The resulting [bundle stack](docs/OBJECTS_15_ALGEBRAIC.md#st22) has dimension 4(g−1), because deformations contribute and infinitesimal automorphisms subtract. At genus two this gives four.

This change creates a new classifier. A dimension switch alone cannot produce it. Keep the [local Fargues–Fontaine bundle stack](docs/OBJECTS_13_DESCENT.md#z19) separate, with its own cohomological dimension convention. The same notation Bun_G can conceal a change of base and of dimension theory.

### Follow a prime to the adèle class space

Make the [arithmetic pilot](docs/ARITHMETIC.md) reachable from every floor. Its prominence is thematic. Do not place it at infinity merely to crown the scaffold.

1. Start from the adèle ring A02. Restriction to units gives the idèles A03. Quotienting those by rational units gives the idèle class group A04. Quotienting **all** adèles by rational units gives A05, the adèle class space. A zero coordinate suffices to exclude an idèle. The everywhere nonzero adèle with real component 1 and finite components q at every prime q also fails the unit test.
2. Pass from A05 to the finite-unit quotient A07. Mark the adèle with p-coordinate zero and other coordinates one. In this quotient its positive scaling stabilizer is p raised to integral powers, giving least positive logarithmic period log p. Keep the [finite-unit step](docs/OBJECTS_12_QUOTIENTS.md#u19) visible.
3. Choose p=3. In the cover from ℚ(i), arithmetic Frobenius sends i to −i. The constant line returns by +1 and the sign line by −1. Both have period log 3. At 2 show ramification. To distinguish arithmetic from geometric Frobenius use [the order-three example over 𝔽₈](docs/OBJECTS_12_FIELDS.md#u11), since a sign is its own inverse.
4. Open the [one-leg local shtuka](docs/OBJECTS_13_CURVES.md#z20) as a comparison. Inspect its marked untilt, integral bundle and meromorphic Frobenius map. A period supplies none of those choices. Keep [monoid schemes](docs/OBJECTS_14_ABSOLUTE.md#dg11) and [Λ-geometry](docs/OBJECTS_14_ABSOLUTE.md#dg17) individually named. The proposed global object A12 remains open.

**A successful tour exposes the gap.** The visitor should be able to name exactly what a candidate construction still has to supply and return to the last established comparison.

## 5. What to carry into implementation

Keep graph queries, lens composition, selection history and evidence filtering in the pure TypeScript core. Let the desktop browser, iPad Safari and Quest adapters issue the same commands. Replaying either route above should yield identical record IDs, hypotheses and visible relationships across devices. Test this before tuning Three.js or mixed-reality presentation. Keep the [platform compatibility check](docs/WORK_PLAN.md) separate from the mathematics.

Preserve IDs during renaming and redirects after merges. Retain provenance when splitting a compound row. Store reviewed claims separately from proposed placements. The [coverage checker](scripts/check_coverage.py) checks record structure, MSC membership and reverse links. It cannot certify the mathematics. Keep source verification, human review, computational checks and Lean proof status independent. A useful first formalization target is a small counterexample above whose hypotheses and expected conclusion can be stated precisely.
