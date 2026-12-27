# Algebraic stacks, quotient presentations and bundle moduli

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ST-IDs distinguish models of O15 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use stacks in groupoids for the fppf topology on schemes. Artin stack and algebraic stack use the same convention here. Dimensions in examples are over a field.

## ST05

**algebraic stacks** · O15-005 · MSC2020 14A20 14D23

Algebraic stack via descent and an atlas · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Take a stack in groupoids on the fppf site of schemes over a base, as in [PR10](CLASSIFIERS_05_DESCENT.md#pr10), and require a diagonal representable by algebraic spaces and a smooth surjective atlas from a scheme. The diagonal represents comparison of objects. |
| Symmetry | Pulling the diagonal back along a pair of test objects gives their isomorphism space. On equal objects it gives automorphisms. |
| Dimension | For a locally Noetherian stack and a pure-dimensional smooth atlas of constant relative dimension r use dim U−r. |
| Classification | Equivalence over the base preserves families and arrows, including pullbacks. |
| Realization | For atlas U the groupoid U ×_X U ⇉ U presents X. The arrow object can be an algebraic space. |

**G** A test scheme T gives a groupoid X(T) with restriction along every map of tests. **T** Vector bundles on X form a tensor category. Neutral Tannakian reconstruction needs further hypotheses. **Cn** Passing to continuous functions on a complex coarse space omits inertia. **Sch** Quasi-coherent modules descend along the smooth atlas.

**Check.** A scheme is an algebraic stack with only identity arrows on its sections. For BGL_n the trivial bundle on a field has automorphism group GL_n of that field. The diagonal detects the difference.

## ST06

**Deligne--Mumford and Artin stacks** · O15-006 · MSC2020 14D23 14H10

Deligne–Mumford condition · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | An algebraic stack admitting an étale surjection from a scheme, equivalently one with unramified diagonal. |
| Symmetry | Geometric stabilizers are unramified. Finiteness needs suitable quasi-compactness, and tameness imposes further conditions. |
| Dimension | Étale charts have relative dimension zero, so the stack has the chart dimension locally. |
| Classification | Check the diagonal or exhibit a surjective étale atlas. Stabilizer size alone can be misleading in positive characteristic. |
| Realization | For g ≥ 2 the stack of smooth proper geometrically connected curves of genus g, reviewed over ℂ in [MD07](OBJECTS_17_CURVES.md#md07), is Deligne–Mumford. |

**G** Tests are families of curves with isomorphisms after base change. **T** Stabilizers act on the fibers of the Hodge bundle. **Cn** Complex orbifold charts can support groupoid convolution with appropriate analytic hypotheses. **Sch** The relative dualizing sheaf gives the Hodge bundle by pushforward in this smooth proper family.

**Check.** For a finite constant group H the atlas Spec k → BH is finite étale even if the characteristic divides the order. In characteristic p the group μ_p has length p but is nonreduced, so Bμ_p fails the unramified diagonal test.

## ST18

**Deligne--Mumford and Artin stacks** · O15-006 · MSC2020 14D23 14A20

Artin stacks beyond the Deligne–Mumford locus · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Use the algebraic stack definition of ST05. The atlas need only be smooth. The Deligne–Mumford case ST06 is included. |
| Symmetry | Positive-dimensional or infinitesimal stabilizers can occur. |
| Dimension | A smooth group of dimension d acting on a pure n-dimensional scheme of finite type over a field gives quotient stack dimension n−d regardless of stabilizer jumps. |
| Classification | The existence of one smooth atlas of positive relative dimension does not rule out a different étale atlas. Test the diagonal. |
| Realization | The stack of line bundles with a section has presentation [𝔸¹/𝔾_m] with scaling action. |

**G** An object on T is a line bundle L and a section s. Isomorphisms must preserve s. **T** At the zero section the stabilizer acts on the line by its weight-one character. **Cn** On complex points the transformation groupoid retains the isotropy at zero. **Sch** Equivariant modules on the affine chart correspond to graded modules.

**Check.** The open nonzero orbit gives the point stack. At zero the residual gerbe is B𝔾_m. The full quotient has dimension zero while the residual gerbe has dimension −1. Compare [DG15](OBJECTS_14_CONES.md#dg15).

## ST07

**quotient stacks** · O15-007 · MSC2020 14L30 14D23

Quotient stack [X/G] for a smooth affine group over k · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general G is a sheaf of groups acting on a sheaf X on a site, and the objects of [X/G] over T are pairs (P,f) of a G-torsor P over T, trivial locally in the topology, and a map f: P → X as in the reading G. It is the stack associated with the action groupoid. If X is an algebraic space and G a group algebraic space that is flat and locally of finite presentation over a base scheme, the fppf stack [X/G] is algebraic, and G need not be smooth or affine. For smooth G étale torsors give the same stack. For μ_p in characteristic p they do not: over 𝔽_p(t) the torsor yᵖ=t is nontrivial, while μ_p-torsors over a field that are trivial étale locally are trivial. [X/G] ≅ [Y/H] exactly if some Z with commuting actions of G and H is an H-torsor over X and a G-torsor over Y, equivariantly. Lie groups on manifolds are in [ST04](OBJECTS_15_GROUPOIDS.md#st04), continuous actions in [S03 and R03](FOUNDATIONS.md). Some algebraic stacks are no quotient of an algebraic space by a linear algebraic group (Edidin, Hassett, Kresch and Vistoli). The table keeps smooth affine groups over a field.

| Principle | Model under review |
|---|---|
| Structure | Let G act on a scheme X on the left. Stackify the action groupoid, allowing locally chosen representatives. |
| Symmetry | Geometric stabilizers are the subgroups fixing the selected point. Their conjugacy classes are independent of the lift. |
| Dimension | For a smooth d-dimensional G use dim X−d for pure X of finite type over k. Coarse quotient dimension can differ. |
| Classification | Identify pairs of a torsor and equivariant map by torsor isomorphisms intertwining those maps. |
| Realization | The projection X → [X/G] is a G-torsor even when the action on X has fixed points. |

**G** On T choose a right G-torsor P and f:P → X satisfying f(pg)=g⁻¹f(p). **T** Equivariant bundles give representations on fixed-point fibers. **Cn** After complex realization an action groupoid can produce a crossed product. **Sch** Quasi-coherent sheaves on [X/G] are G-equivariant quasi-coherent sheaves on X.

**Check.** Over ℂ let C₂ change the sign of x on the affine line. The invariant coordinate x² gives a coarse affine line, but the stack has stabilizer C₂ at zero and trivial stabilizer elsewhere.

## ST21

**quotient stacks** · O15-007 · MSC2020 14D23 18F20

Algebraic classifying stack BG · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general G is a sheaf of groups on a site. A right G-torsor over T is a sheaf P over T with a right action of G such that over some cover of T it is equivariantly isomorphic to G with right multiplication. It is trivial, which means isomorphic to G over T, exactly if it has a section over T. Now let G be an affine group scheme over a field k and take the fpqc topology on schemes over k. Then P is a scheme that is affine over T, and P → T is itself a cover that trivializes P, because P ×_T P ≅ P × G. G need not be of finite type, and the torsors of tensor isomorphisms between two fiber functors in [PH27](CLASSIFIERS_08_DUALITIES.md#ph27) and [SX60](SUPPLEMENTAL_02_GALOIS.md#sx60) are of this kind. If G is of finite type, fppf covers give the same torsors. If G is also smooth, étale covers do, and for GLₙ, SLₙ and Sp₂ₙ Zariski covers. For μ_p in characteristic p étale covers are not enough, see [ST07](OBJECTS_15_ALGEBRAIC.md#st07). The table takes a smooth affine G of finite type over k.

| Principle | Model under review |
|---|---|
| Structure | Take the quotient of Spec k by a smooth affine group G of finite type. Objects over T are the right G-torsors: schemes P over T with a right action of G such that the pullback of P to some fppf cover T′ → T is equivariantly isomorphic over T′ to T′ × G with right multiplication. Arrows over T are the equivariant isomorphisms. |
| Symmetry | The automorphism group of the trivial right torsor acts by left multiplication. Other automorphism groups are inner twists. |
| Dimension | The trivial-torsor atlas has relative dimension dim G, so dim BG = −dim G. |
| Classification | Isomorphism classes of torsors on T form the pointed set H¹_fppf(T,G). The stack also keeps their arrows. |
| Realization | BGL_n classifies rank-n vector bundles by passage between bundles and frame torsors. |

**G** The pullback of the atlas along a test object recovers its torsor. **T** Finite-rank bundles on BG identify with algebraic representations. Pullback to the atlas gives the usual fiber functor. **Cn** For a finite group over ℂ the single-object groupoid has finite group algebra as convolution algebra. **Sch** Descent along the atlas encodes the representation law over G × G.

**Check.** BGL₂ has dimension −4 over k. On ℙ¹ the bundle 𝒪 ⊕ 𝒪(1) has no global frame since its determinant has degree one. Its classifying map cannot lift globally to the trivial-torsor atlas.

## ST22

**algebraic stacks** · O15-005 · MSC2020 14D20 14H60

Global bundle stack Bun_GL_n(C) · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Fix a smooth projective geometrically connected curve C of genus g over a field. Rank n is positive. Allow all bundles, with degree fixed when selecting a component. |
| Symmetry | At E the automorphism group is the open invertible locus in H⁰(C,End E). |
| Dimension | Stack dimension n²(g−1). Deformations contribute h¹ and infinitesimal automorphisms subtract h⁰. H² vanishes on a curve. |
| Classification | Isomorphism of bundles is the comparison. No semistability restriction or coarse identification by graded factors is imposed. |
| Realization | The stack is smooth and locally of finite type. For n=1 it is the Picard stack. |

**G** A T-family is a rank-n bundle on C × T with pullback along T′ → T. **T** A frame torsor transports GL_n representations to associated bundles. **Cn** Harmonic analysis requires additional local or global analytic data. **Sch** The deformation complex at E is derived global sections of End E shifted by one.

**Check.** Riemann–Roch gives χ(End E)=n²(1−g) since its degree is zero. At rank two and genus two the stack dimension is four. At rank one the Picard stack has dimension g−1, accounting for scalar automorphisms. Compare the different local base in [Z19](OBJECTS_13_DESCENT.md#z19).

**References.** [Stacks Project, definition of an algebraic stack](https://stacks.math.columbia.edu/tag/026O), [Morphisms of Algebraic Stacks](https://stacks.math.columbia.edu/download/stacks-morphisms.pdf), Deligne and Mumford, *The irreducibility of the space of curves of given genus*, Laumon and Moret-Bailly, *Champs algébriques*, the chapter [Criteria for Representability](https://stacks.math.columbia.edu/download/criteria.pdf) of the Stacks Project, for quotients by flat groups of finite presentation, and Edidin, Hassett, Kresch and Vistoli, [Brauer groups and quotient stacks](https://arxiv.org/abs/math/9905049), Amer. J. Math. 123 (2001), for algebraic stacks that are no quotients by linear groups.
