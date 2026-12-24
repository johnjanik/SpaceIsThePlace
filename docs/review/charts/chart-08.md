# C08 · Critical affine modules and opers

Assignee OpenAI Codex · Base 68f6219b0ccfc118d9b590866369a7b54c341a9a7ed5ad76c14270e7d324c82a · Reviewer pending · State published · Next dependency independent review of the level convention before quantum integration

The solid edge compares **commutative algebras**. The dashed edge asks how a **category** varies with spectral data. A central character sees an oper. Forgetting the oper reduction can erase that distinction even when the two central characters are different.

## Occurrence ledger

Paths refer to [localgeom.json](../../../data/charts/localgeom.json). The chart name and note orient the reader to the complex formal disc. There are no identity overlays, drawers or zoom columns. World cards summarize the claims below. They do not create live identities.

| Occurrence | Inputs and purpose | Reverse reading and boundary |
|---|---|---|
| worlds.loop · Affine Kac–Moody modules | X09-003#critical-modules, c08-a–c. Smooth modules for a central extension. [PH13](../../CLASSIFIERS_08_QUANTUM.md#ph13) defines the affine algebra and its level with the form used here. MSC2020 17B67 for affine Lie algebras, 17B35 for enveloping algebras and 17B69 for the vacuum vertex algebra. | Smoothness does not assert integration to the loop group. The spherical condition adds positive-loop integrability. |
| worlds.opers · Opers and local systems | X06-024#formal-opers, c08-d–e. MSC2020 14F10 for differential systems and 22E67 for the loop-group setting. [SC13](../../CLASSIFIERS_10_GEOMETRIC.md#sc13) defines opers on a curve and on the punctured formal disc. Its spectral problem has reality conditions that do not occur here. | Forget the Borel reduction. There is no unique lift back, even for a trivial local system. |
| edges[0] · ffcenter | c08-a–d. Read the solid stroke as a scoped algebra isomorphism. Evaluation sends an oper to a central character contravariantly. | The inverse algebra map does not choose a module. The vacuum and completed centers use different bases. |
| edges[1] · locprog | c08-e–g. The spherical equivalence has a quasi-inverse in its specified categories. The dashed two-ended drawing denotes the wider proposal. | A chosen isomorphism of local systems can be reversed. Transport of arbitrary module categories along it is the conjectural step. Never use this edge alone as a theorem path. |

Both names of the crosswalk have a defining review, [PH13](../../CLASSIFIERS_08_QUANTUM.md#ph13) for the affine algebra at a level and [SC13](../../CLASSIFIERS_10_GEOMETRIC.md#sc13) for opers. The center theorem has none. [Manuscript line 1128](../../SpaceIsThePlace.tex#L1128) names affine examples in conformal theory and [line 1342](../../SpaceIsThePlace.tex#L1342) names opers in the analytic discussion. Neither occurrence states the local center theorem. [LI05](../../CLASSIFIERS_07_GEOMETRIC.md#li05) uses the Fargues–Fontaine curve and an ℓ-adic spectral action. Substitution by the word “local” would change the base and coefficients.

## Levels

Work over $\mathbb C$ with a simple simply connected group $G$, Lie algebra $\mathfrak g$ and adjoint Langlands dual $\check G$. Write $D=\operatorname{Spec}\mathbb C[[t]]$ and $D^\times=\operatorname{Spec}\mathbb C((t))$. Normalize the basic invariant form $B$ by squared long-root length two. The Killing form is $2h^\vee B$. The critical extension uses minus half the Killing form. For **unshifted** level $k$ multiplying $B$ we therefore have

$$
 k_{\mathrm{crit}}=-h^\vee,\qquad u=k+h^\vee,\qquad u_{\mathrm{crit}}=0.
$$

For $\mathfrak{sl}_2$, $k=-2$ is critical and $k=0$ gives $u=2$. Only the former passes the critical-level test. See [Frenkel on the normalized level and Killing form](https://arxiv.org/pdf/math/0210029#page=25).

**Convention for downstream comparisons.** Keep the target type beside the scalar. A nonzero shifted level on the principal W side dualizes via $u^L=1/(m u)$ for lacing number $m=1,2,3$, with $k^L=u^L-h^\vee_{\check{\mathfrak g}}$. Both root systems use their own long-root normalization. The opposite dual form in the simply laced global twisted D-module proposal instead gives $-1/c$ in the shifted coordinate $c$. See [Arakawa–Frenkel §3.1](https://arxiv.org/pdf/1807.01536#page=7) and [Gaitsgory, opening convention and Conjecture 4.2](https://arxiv.org/pdf/1601.05279#page=6). These are parameter conventions only. Neither reciprocal is defined at the critical value. A specialization there needs its own construction. This review supplies no quantum chart claims.

## Centers

Use the affine central extension of $\mathfrak g((t))$ without the degree derivation. Let $U_k$ denote the quotient of the enveloping algebra in which the central element equals the level $k$ in the basic normalization. Smooth means every vector is annihilated by $t^N\mathfrak g[[t]]$ for some sufficiently large $N$. The completion acting on such modules uses the left ideals $U_k\,t^N\mathfrak g[[t]]$. Take the inverse limit as vector spaces with its continuous multiplication. The individual left-ideal quotients need no algebra structure.

| Algebra at the critical level | Spectral functions | Source |
|---|---|---|
| Center of the completed enveloping algebra | $\operatorname{Fun}\operatorname{Op}_{\check G}(D^\times)$ with the ind-scheme topology | [Frenkel, Theorem 12.4](https://arxiv.org/pdf/math/0210029#page=80) |
| Center of the vacuum vertex algebra | $\operatorname{Fun}\operatorname{Op}_{\check G}(D)$ | [Frenkel, Theorem 11.3](https://arxiv.org/pdf/math/0210029#page=75) |

These are the two forms of the identification of Feigin and Frenkel, *Affine Kac–Moody algebras at the critical level and Gelfand–Dikii algebras* (1992), used here. Evaluation at a complex punctured-disc oper gives a continuous central character. A module on which the center acts by that character belongs to the corresponding fiber. The entire smooth category need not consist of such eigenobjects.

## Collision

An oper equips a flat bundle with a Borel reduction satisfying the oper transversality condition. In a fixed coordinate, a $\mathrm{PGL}_2$-oper has projective connection form $\partial_t^2-q(t)$ in the chosen sign convention. See [Frenkel, §10 on opers](https://arxiv.org/pdf/math/0210029#page=73). Compare two equations over $\mathbb C((t))$.

| Potential | Solution basis | Wronskian |
|---|---|---|
| $0$ | $1,t$ | $1$ |
| $2/t^2$ | $t^{-1},t^2$ | $3$ |

Substitution of $t^a$ gives $a(a-1)=0$ or $2$ respectively. The fundamental matrices are invertible over the Laurent field, so both underlying connections trivialize, also after projectivization. The potentials differ in oper normal form over the fixed base. Only the first is regular as an oper in this coordinate. Both underlying local systems extend across zero. This distinguishes the ordinary disc oper locus from the unramified-as-local-system locus and disproves essential injectivity of this forgetful functor.

## Categories

[Frenkel–Gaitsgory, §1.3, Main Theorem](https://arxiv.org/pdf/0711.1132#page=3) identifies the abelian category of spherical critical modules with quasi-coherent sheaves on the ind-scheme of punctured-disc opers unramified as local systems. Spherical means $G[[t]]$-equivariant here. Retain the scheme structure, including nilpotents. Restricting to regular oper points or replacing the target by all local systems changes the theorem.

Their [§1.2, equation (1.7)](https://arxiv.org/pdf/0711.1132#page=3) formulates the broader transport prediction. For a specified isomorphism of the two underlying local systems, seek an equivalence between the full smooth central-character categories. The collision above tests why that would need extra evidence. The packet records this as a proposal without claiming a general proof or ruling out stronger results in narrower settings.

## Five principles and four readings

| Principle | Check |
|---|---|
| Structure | Fix level, completion, disc and reduction before assigning a central character. |
| Symmetry | Distinguish changes of trivialization, coordinate changes and positive-loop equivariance. |
| Dimension | The formal disc has a one-dimensional complete local ring. The Laurent field has Krull dimension zero. Level, pole order and module rank are separate labels. No new floor follows. |
| Classification | The oper remembers a reduction. A central character does not classify all modules in a fiber. |
| Realization | Evaluation gives central action. A spherical category comparison uses the full unramified oper ind-scheme. |

**Grothendieck** tests opers in families, including infinitesimal bases. **Tannakian** reconstruction reads a flat bundle through compatible tensor representations and needs extra data to recover the oper reduction. **Connes** would require an analytic representation and completion beyond this formal topology. **Scholze** uses a different coefficient geometry in LI05. A cross-base comparison needs an explicit functor.

## Published evidence

Run python3 scripts/check_chart_08.py for the level, collision, source mapping and status checks. [Claims](../../../data/claims/claims.jsonl) 0276–0281 await independent review. The final claim is blocked.

| Local label | Claim | Edge | Predicate |
|---|---|---|---|
| c08-a | CLM-0276 | ffcenter | critical-level |
| c08-b | CLM-0277 | ffcenter | center-identification |
| c08-c | CLM-0278 | ffcenter | center-identification |
| c08-d | CLM-0279 | ffcenter | central-character |
| c08-e | CLM-0280 | locprog | essentially-injective-on |
| c08-f | CLM-0281 | locprog | spherical-equivalence |
| c08-g | CLM-0282 | locprog | fiber-transport |
