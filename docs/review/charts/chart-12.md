# C12 · Mathematical physics

Codex · main at 8d4e66d18a907606d57afc1c35a9392611c06c43efd47994c2a823bbd9af01d2 · 22 December 2026. Independent reviewer unassigned. Draft. See the [inventory](../CHART_INVENTORY.md) and [claim stream](../../../data/claims/claims.jsonl). Paths below use data/charts/physical.json, edges by ID and worlds by key. Each named participant occurs once unless indexed.

| Local | Claim | Edge | Predicate |
|---|---|---|---|
| c12-a | CLM-0307 | sdual | physical-duality |
| c12-b | CLM-0308 | kwa | physical-compactification |
| c12-c | CLM-0309 | kwb | physical-compactification |

## Scope

**sdual · el ↔ mag.** Q07-009#electric-magnetic, Q08-032 and Q08-009#gauge-frame. [LI10](../../CLASSIFIERS_07_DUALITIES.md#li10) defines the twist and [PH32](../../CLASSIFIERS_08_CORRESPONDENCES.md#ph32) the coupling, the line lattice and S, both under MSC 81T13 gauge theory. PH09 treats only the classical gauge fields behind the two frames. [Kapustin–Witten](https://arxiv.org/abs/hep-th/0604151), §§2–5, especially pp. 70–72, and §§6–10 on line operators. Fix the GL topological twist of four-dimensional N=4 theory on a surface times a smooth compact connected complex curve C of genus ≥ 2. Choose SU(2) with fundamental Wilson line and the dual SO(3) frame with pure minimal magnetic line (the plus choice). Retain matching discrete flux sectors. The center charges exchange electric and magnetic labels. The two named lines fix the global forms of the untwisted theories. After the twist a Wilson line needs Ψ = ∞ and a pure ’t Hooft line needs Ψ = 0, so the theories below keep the ’t Hooft lines of SU(2) on the A side and the Wilson lines of SO(3) on the B side. The global form cannot be read from the Lie algebra alone. See [Aharony–Seiberg–Tachikawa §1.2](https://arxiv.org/abs/1305.0318).

For this simply laced pair the proposed S operation sends τ to −1/τ and the canonical twist parameter Ψ to −1/Ψ. Distinguish these parameters. Reversal exchanges the frames with line data, with charge conjugation under S². ET04.sameness-witness lacks an admitted physical equivalence notion. No SN witness is asserted.

**kwa, kwb · el or mag → hitchin.** Q08-014#gl-twist and Q08-017#brane-comparison, PH14 and PH17 (81T45 topological field theory and 53D37 mirror symmetry). Compactify at low energy on C. Choose θ = 0 and t = 1 on the A side, t = i on the B side. The shared world is a display container for two distinct complexified groups and brane categories. The keys el and mag name the frames before the twist. For branes Kapustin and Witten use the words the other way. Their electric eigenbranes belong to the Wilson lines of the B side and their magnetic eigenbranes to the ’t Hooft lines of the A side.

| Input | Twist | Target and proposed boundary category |
|---|---|---|
| el | Ψ = 0 | A-branes for ω_K on the SL₂ Hitchin space, Lagrangian and coisotropic |
| mag | Ψ = ∞ | B-branes for complex structure J on the PGL₂ Hitchin space, derived coherent type |

The arrows run from 4D theories to 2D models. The targets are noncompact, and the circle states of the B-model contain the regular functions on the space of flat connections, an infinite-dimensional space. PH14 asks for finite-dimensional state spaces, so it supplies the notion of a topological theory and does not contain these models. No ET07 subtype models physical compactification. The brane descriptions require sector and gerbe data and control of singularities and noncompactness. No equivalence of naive categories or reconstruction of a 4D theory is licensed. All three claims use conjectural status with a physical domain and an explicit block on theorem use. This records a physical prediction even when a line is solid.

**Mathematical comparison only.** Q06-011#regular-hitchin, LC11 (14H70 integrable systems). [Donagi–Pantev, Theorem A](https://arxiv.org/abs/math/0604617) identifies the Hitchin bases for dual simple complex groups and gives dual abelian varieties on neutral fibers off the discriminant. Compare one regular parameter with its image. This is dualization, not an identification of all fibers. A discriminant point fails the hypothesis. No physical edge receives this theorem as support.

No dots or drawer operations. Keep the five LI10 assessments. Grothendieck describes Higgs families, Tannaka distinguishes dual root data, Connes needs a specified operator representation, and categorical brane statements remain physical here. Neither C09 nor the blocked C11 equivalence follows. Run scripts/check_chart_12.py. A separate review would be needed to expose the fiber theorem as a mathematical edge.
