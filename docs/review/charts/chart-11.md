# C11 · Quantum geometric Langlands

Assignee OpenAI Codex · Base SHA `3c2c11888f39553522c378bbc3823d8edc01d77982920365aa8f4fd0b1fea0dd` · Reviewer pending · State review · Next dependency C08 level convention and integrator review

Research draft · 21 December 2026 · [Plan](../../POST_PILOT_WORK_PLAN.md) · [Chart](../../../data/charts/quantum.json) · [LI08 and LI09](../../CLASSIFIERS_07_DUALITIES.md#li08)

**Disposition.** Retain three different pairs of endpoints. Only one pair consists of the two global categories drawn on the chart. Until the W-algebra endpoints are explicitly typed in the card and excluded from graph composition between global categories, the solid parallel line risks implying a second proof of the dashed equivalence. Leave both supports unmodified in this research pass.

## Three comparisons

| Principle | Global conjecture Q07-008 / LI09 | Local theorem Q07-008 / LI08 | Feigin–Frenkel theorem |
|---|---|---|---|
| Structure | Smooth complete complex curve X, simple simply laced G and dual group Ĝ, irrational shifted twist c | Formal disc, simple complex G, nondegenerate Whittaker character, irrational level | Principal W vertex algebras of a simple complex Lie algebra and its Langlands dual, irrational shifted levels |
| Symmetry | Dual root data with opposite dual twist | Whittaker equivariance and positive loops on the dual side | Exchange roots and coroots and dualize the Cartan form |
| Dimension | Curve dimension 1 stays fixed | Level labels the coefficients | Neither the level nor the lacing number measures spatial dimension |
| Classification | Twisted D-modules on the two bundle stacks | Spherical twisted Whittaker category on Gr_G and dual affine Kac–Moody modules integrable under positive loops | Principal Drinfeld–Sokolov reduction of affine vacuum algebras |
| Realization | Proposed covariant equivalence of derived categories, reverse by a proposed quasi-inverse | Covariant DG equivalence, reverse by a quasi-inverse within this local scope | Vertex algebra isomorphism with inverse on vertex algebras |

**Grothendieck.** Test families of bundles over X separately from modifications on a disc. **Tannakian.** Record the root datum including global form. SL₂ and PGL₂ have isomorphic Lie algebras but different centers, so the Lie algebra alone cannot recover the global group. **Connes.** No Hilbert norm, operator completion or spectral triple is supplied. **Scholze.** Keep the coefficient categories, local geometry and global descent requirements explicit. None of the three comparisons specifies a passage to mixed characteristic.

## Level convention for C08 review

Let k be an **unshifted** affine level in the convention with critical value $-h^\vee$. Normalize long roots to have squared length 2 and put $u=k+h^\vee$. Define $u^L=k^L+h^\vee_{{}^L\mathfrak g}$ with the dual normalization. The critical value is $u=0$. Use separate fields for the following outputs.

| Input | Rule | Source |
|---|---|---|
| Shifted invariant form c for global twisted D-modules | Opposite of the dual form. In LI09's simply laced normalization the scalar is $-1/c$. | [Gaitsgory, opening conventions and Conjecture 4.2](https://arxiv.org/pdf/1601.05279#page=6) |
| Shifted scalar u for principal W-algebras | $u^L=1/(m u)$ with lacing number m, hence $k^L=1/(m(k+h^\vee))-h^\vee_{{}^L\mathfrak g}$. | [Arakawa–Frenkel, introduction (1.1), §2 (2.5)](https://arxiv.org/pdf/1807.01536#page=4) and [§3.1, pp. 7–8](https://arxiv.org/pdf/1807.01536#page=7) |

The minus sign belongs to the **global target twist** here. The W-algebra isomorphism uses the dual form itself. Arakawa–Frenkel display both signs side by side in their introduction. Their equation (2.5) records the Feigin–Frenkel isomorphism. Their module duality results concern additional data. This packet restricts to irrational parameters and principal reduction without extending to other reductions, module categories or exceptional levels.

**Critical boundary.** [Gaitsgory §6.1](https://arxiv.org/pdf/1601.05279#page=9) discusses a limiting interpretation. Substitution in a reciprocal at zero is undefined. An actual degeneration claim needs a family of categories, a special fiber, a specialization functor and the precise spectral target. No such comparison is supplied by the chart. [Non-vanishing of quantum geometric Whittaker coefficients, Conjecture 1 and following discussion](https://arxiv.org/pdf/2508.19058#page=2) also separates a quantum proposal from the classical boundary. Refer any asserted compatibility with the classical global theorem to C09.

**Local boundary.** [Campbell–Dhillon–Raskin, §1.3, (1.1), theorem following (1.2), and Proposition 3.4.5](https://arxiv.org/pdf/1907.03204#page=2) prove the local equivalence at good levels and include irrational levels. The theorem has neither bundle-stack category as an endpoint. Transport from a disc to a curve needs compatible gluing. [Gaitsgory, Conjecture 4.5](https://arxiv.org/pdf/1601.05279#page=7) formulates additional compatibilities. No path from LI08 or the W-isomorphism to a proof of LI09 is authorized.

## Occurrence audit

Paths relative to `data/charts/quantum.json`. All staged edits require C08 sign and critical-shift reconciliation. No dots, operations or interior columns occur. World occurrences have no separate schema subject. Map them to definitions in this packet.

| Path | Existing wording or role | Evidence, proposed disposition and downstream checks |
|---|---|---|
| `name`, `note` | Quantum geometric, one-parameter deformation and underlying W theorem | Navigation title. Replace the note with “Global twists c and −1/c are compared conjecturally. Principal W-algebras have a separate duality at dual shifted levels.” c11-a, c11-b, c11-c. |
| `worlds.tk.name`, `.card` | “Level κ side”, κ-twisted D-modules on Bun_G | LI09 definition. Display “Twisted D-modules on Bun_G at shifted twist c”. Fix X and G as above. |
| `worlds.tdual.name`, `.card` | “Dual level side”, reciprocal twist for Ĝ | LI09 definition. Display “Twisted D-modules on Bun_Ĝ at −1/c”. Do not use this as the target level of the W-isomorphism. |
| `edges[0]` qgl, label, title, direction and status | Quantum geometric Langlands, κ ↔ −1/κ, dashed conjecture | c11-a and c11-b. Keep the conjectural status. Use c ↔ −1/c. Traversal in both directions is conditional, including in C09 comparisons. |
| `edges[0].card.body` | Attributed deformation and degeneration to a proven case | Replace with “For a smooth complete complex curve and simple simply laced G, the global equivalence at irrational shifted twist c is conjectural. Critical specialization requires separate data.” Omit unsupported attribution and automatic specialization. |
| `edges[1]` walg, label, title, direction, status and body | Feigin–Frenkel duality, solid arrow with W scope chip | c11-c. Proposed direction “Principal W algebra → dual principal W algebra”. Body “Principal W vertex algebras are isomorphic at dual shifted levels u and 1/(m u), with m the lacing number. This gives no global bundle-stack functor.” Preserve the chip. Restrict inverse traversal to the algebra isomorphism. C08 and C12 must not infer a global theorem from this line. |

## Source anchors

[Manuscript lines 974–975](../../SpaceIsThePlace.tex#L974-L975) supply Q07-008. LI09 uses 14D24 for bundle moduli and 14F10 for D-modules. LI08 uses 22E57 and 17B67 for representation theory and affine algebras. The [VOA and Kac–Moody examples](../../SpaceIsThePlace.tex#L1126-L1128) at X09-001 and X09-003 are neighboring context. They do not explicitly name Feigin–Frenkel duality. Record the chart as the new evidence locator and request a dedicated intake disposition for the W comparison, provisionally 17B69 for vertex algebras and 17B67 for the affine input. Avoid manufacturing a manuscript occurrence.

Proposed crosswalk rows, local to this draft. LI08 is a comparison, not a third chart edge.

~~~json
{"key":"Q07-008#local-whittaker","parent":"Q07-008","spelling":"Quantum geometric Langlands","locator":"docs/SpaceIsThePlace.tex:974–975 · docs/COVERAGE_MATRIX.md · Q07-008","maps":[{"type":"review","to":"docs/CLASSIFIERS_07_DUALITIES.md#li08","rel":"compares"}],"resolution":"partial","reason":"Only the local irrational-level scope.","proposer":{"kind":"llm","name":"OpenAI Codex","date":"2026-12-21"}}
{"key":"Q07-008#global-twist","parent":"Q07-008","spelling":"Quantum geometric Langlands","locator":"docs/SpaceIsThePlace.tex:974–975 · docs/COVERAGE_MATRIX.md · Q07-008","maps":[{"type":"review","to":"docs/CLASSIFIERS_07_DUALITIES.md#li09","rel":"qualifies"}],"resolution":"partial","reason":"Simply laced global convention only. C08 normalization pending.","proposer":{"kind":"llm","name":"OpenAI Codex","date":"2026-12-21"}}
~~~

The manuscript names the global comparison. The extra walg comparison comes from [the quantum chart](../../../data/charts/quantum.json), edges[1], and the Arakawa–Frenkel reference above. Record a supplemental source component at integration with its own vertex-algebra scope. Neither LI08 nor LI09 is an alias for that component.

## Local claim proposals

~~~json
{"id":"c11-a","subject":{"type":"chart-edge","chart":"quantum","ref":"qgl"},"predicate":"twist-transform","value":"−1/c","domain":{"normalization":"Gaitsgory-shifted","lacing":1},"hypotheses":"Nonzero irrational shifted twist c for simple simply laced G, dual Cartan forms with long roots of squared length two. This is a parameter convention.","source":"Gaitsgory arXiv:1601.05279 opening conventions and Conjecture 4.2","mathStatus":"established","editStatus":"draft","proposer":{"kind":"llm","name":"OpenAI Codex","date":"2026-12-21"},"dependsOn":[]}
{"id":"c11-b","subject":{"type":"chart-edge","chart":"quantum","ref":"qgl"},"predicate":"global-equivalence","value":"Proposed equivalence of twisted D-module categories on Bun_G and Bun_Ĝ.","domain":{"normalization":"Gaitsgory-shifted","lacing":1},"hypotheses":"Smooth complete complex curve, unramified setting, simple simply laced G, nonzero irrational shifted twist c and opposite dual twist −1/c.","source":"Gaitsgory arXiv:1601.05279 Conjecture 4.2","mathStatus":"conjectural","editStatus":"blocked","reason":"The scalar transformation alone supplies no global equivalence. C08 convention check pending.","proposer":{"kind":"llm","name":"OpenAI Codex","date":"2026-12-21"},"dependsOn":["c11-a"]}
{"id":"c11-c","subject":{"type":"chart-edge","chart":"quantum","ref":"walg"},"predicate":"vertex-algebra-isomorphism","value":"Principal W-algebras at shifted levels u and 1/(m u) are isomorphic.","domain":{"normalization":"long-root-square-two","reduction":"principal"},"hypotheses":"Simple complex Lie algebra and Langlands dual, irrational shifted level u, lacing number m. Vertex algebra endpoints only.","source":"Arakawa–Frenkel arXiv:1807.01536 equation (2.5) and §3.1","mathStatus":"established","editStatus":"draft","proposer":{"kind":"llm","name":"OpenAI Codex","date":"2026-12-21"},"dependsOn":[]}
~~~

## Reproducible checks

For the simply laced example set $c=u=\sqrt 2$ and $h^\vee=2$. Then the unshifted input is $\sqrt 2-2$, the dual W level before undoing the shift is $+\sqrt 2/2$, and the global target twist is $-\sqrt 2/2$. Applying either transformation twice returns the original shifted parameter. Involutivity alone therefore fails to detect the wrong sign.

~~~python
from fractions import Fraction as F

# A pair denotes a + b sqrt(2). Invert by conjugation.
def reciprocal(x, m=1):
    a, b = x
    d = m * (a*a - 2*b*b)
    return F(a, d), F(-b, d)

# A typed W comparison cannot close a theorem query on global categories.
def valid_witness(source, target, m, domain):
    return (domain == "principal-W" and source != (0, 0)
            and target == reciprocal(source, m))

u = (0, 1)
for m in (1, 2, 3):
    dual = reciprocal(u, m)
    assert dual == (0, F(1, 2*m))
    assert reciprocal(dual, m) == u
    assert valid_witness(u, dual, m, "principal-W")
    assert not valid_witness(u, dual, m, "global-D-modules")
    assert not valid_witness(u, tuple(-x for x in dual), m, "principal-W")
assert not valid_witness(u, reciprocal(u), 2, "principal-W")
assert not valid_witness((-2, 1), reciprocal(u), 1, "principal-W")
assert tuple(-x for x in reciprocal(u)) == (0, F(-1, 2))
assert reciprocal((-2, 1)) != (-2, F(1, 2))
try:
    reciprocal((0, 0))
except ZeroDivisionError:
    pass
else:
    raise AssertionError("critical level must fail")
~~~

For integration, mutate the W sign, omit the lacing factor in a double bond example, drop the critical shift and allow a global theorem query through walg. Each mutation must be rejected separately. A future theorem-only query should stop at the typed local endpoints. No edit to the claim stream, support lists, bundle or decision log is requested until the gate clears.
