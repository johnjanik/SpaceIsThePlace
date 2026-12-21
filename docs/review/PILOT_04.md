# Pilot 4 · Classifying spaces, stacks and bundles on a curve

20 December 2026 · [Matrix](../COVERAGE_MATRIX.md) · [MSC2020 and B01–B04](../DIMENSIONS.md#4-classifying-spaces-and-stacks) · [Claim stream](../../data/claims/claims.jsonl)

**At genus two the dimension of the bundle stack is 4 at both a stable bundle and the trivial rank-two bundle.** The first has five infinitesimal deformation parameters and one dimension of automorphisms. The second has eight and four. A viewer following the symmetry lens should see a change even though the stack stays on the same floor.

## B01

**Topological classifying space · 55R35 · 0225–0229.** For a Lie group G and a CW base Y, pullback of the universal principal bundle EG → BG gives a natural bijection from unbased homotopy classes [Y,BG] to isomorphism classes of principal G-bundles on Y. Use the numerable bundle theorem outside this setting. Contractibility of EG identifies the homotopy fiber of a point over BG with the based loop space, recovering G up to homotopy. This is a statement about topology. No algebraic stack dimension is assigned.

The trivial group admits a point as its classifying space. There is no single finite CW dimension across this family. For example, the circle group has a model BS¹ = ℂP∞, with cells in arbitrarily high even dimensions. Its nonzero cohomology in every even degree rules out any finite-dimensional CW replacement. Its algebraic counterpart B𝔾ₘ over ℂ has stack dimension −1. The comparison requires specifying complex points and the relevant homotopy construction. Keep separate IDs even where a comparison of homotopy types is available. See [Mitchell, *Notes on principal bundles and classifying spaces*, §7](https://sites.math.washington.edu/~mitchell/Notes/prin.pdf), and [the manuscript](../SpaceIsThePlace.tex#L372-L377).

## B02

**Algebraic classifying stack · 14D23, 14A20 · 0230–0234.** Let G be smooth affine of finite type over a field k. On a test scheme T, BG(T) is the groupoid of fppf G-torsors and equivariant isomorphisms. The trivial torsor defines a smooth surjective atlas Spec k → BG. Pullback by a torsor gives its sheaf of trivializations, locally a copy of G over the test. Subtracting the relative atlas dimension gives

$$
\dim BG=0-\dim G.
$$

At a geometric point the stabilizer is isomorphic to G after a choice of trivialization. Passing to a single coarse point loses that group. In particular, a finite étale group can have dimension zero and nontrivial inertia. A positive-dimensional smooth group acting trivially on a smooth variety Y gives another check. The stack dimension is dim Y − dim G while the geometric quotient is Y. Orbit dimension is zero in this example.

References include [Stacks Project, quotient stacks and torsors](https://stacks.math.columbia.edu/tag/04UV) and [dimension via a smooth presentation](https://stacks.math.columbia.edu/tag/0AFN).

## B03

**BGL₂ · 14D23, 14D20 · CLM-0037–0042.** This specializes B02. GL₂ is the determinant-nonzero open in affine four-space. Its dimension 4 measures the inertia at a geometric point, while the stack has dimension −4. The represented vector bundles have rank 2.

For a rank-two vector bundle E on T the frame torsor consists of isomorphisms from the free rank-two bundle to E. Precomposition makes it a right GL₂-torsor. Conversely, contract a right torsor with the standard left representation. The evaluation of a frame on a vector identifies the associated bundle with E. Local trivializations give the inverse identification on torsors, compatible with base change. These are equivalences of groupoids and preserve automorphisms.

## Mapstack

**Relation B03 → B04 · CLM-0049–0050.** Fix a smooth projective geometrically connected curve X over k. The parameter X is part of this construction, even when only its genus appears on the card. For each test scheme T,

$$
\operatorname{Map}_k(X,B\mathrm{GL}_2)(T)
\simeq B\mathrm{GL}_2(X\times_k T)
\simeq \operatorname{Bun}_{\mathrm{GL}_2}(X)(T).
$$

These equivalences are natural in T by pullback. The first equality of meaning is the mapping-stack universal property. The second uses frames. The equivalence relates the **output** of forming the mapping stack to the bundle stack. It does not equate the two endpoints of the displayed edge.

Three operations must remain distinguishable.

| Operation | Input and output | Test |
|---|---|---|
| Form the mapping stack | The target stack and X determine a new classifier. | Evaluate the displayed formula on T. |
| Pull back constant families | A bundle on T pulls back along X × T → T. | Over a geometric point the resulting bundle on X is trivial. A bundle of degree one cannot be in this image. |
| Evaluate | X × Bun_GL₂(X) → BGL₂ | Pull back the universal bundle to get the family on X. Restriction at a chosen k-point gives a fiber functor to bundles on T. |

If a k-point is chosen, evaluating a constant family recovers the original bundle. The reverse composite can forget degree. No inverse or functor-property score is assigned to the navigation edge.

## B04

**Bun_GL₂(X) · 14D20, 14D23 · CLM-0043–0048, 0051–0053.** Use geometric points and keep X fixed. Allow every degree and leave the determinant unrestricted. Varying X or fixing the determinant changes the problem. The live ID specializes the genus to 2. The edge law covers all genera.

At a bundle E, the deformation complex is $R\Gamma(X,\operatorname{End} E)[1]$. Its degree −1 gives infinitesimal automorphisms, degree 0 gives first-order deformations, and the obstruction group vanishes because X is a curve. The invertible endomorphisms form an open subset of the endomorphism space. Thus inertia dimension is $h^0$. The endomorphism bundle has rank four and degree zero, since the degree contributions of E and its dual cancel. Riemann–Roch gives

$$
\dim_E\operatorname{Bun}_{\mathrm{GL}_2}(X)
=h^1(X,\operatorname{End} E)-h^0(X,\operatorname{End} E)
=-\chi(X,\operatorname{End} E)=4(g-1).
$$

| Genus | 0 | 1 | 2 | 3 | 10 |
|---|---:|---:|---:|---:|---:|
| Stack dimension | −4 | 0 | 4 | 8 | 36 |
| Deformations of the trivial rank-two bundle | 0 | 4 | 8 | 12 | 40 |
| Its inertia dimension | 4 | 4 | 4 | 4 | 4 |

At genus zero B03 and B04 have equal stack dimension. Over an algebraically closed field even the bundles of different degree on the projective line distinguish them. At genus one a stack dimension of zero allows continuous automorphisms and nonzero deformation spaces.

### Two points on the same genus-two curve

| Geometric bundle | Automorphisms | Inertia | First-order deformations | Stack |
|---|---|---:|---:|---:|
| Slope-stable E | Scalars 𝔾ₘ | 1 | 5 | 4 |
| Trivial rank-two bundle | GL₂ | 4 | 8 | 4 |

Geometric stability implies simplicity. For the trivial bundle the four copies of the structure sheaf give the second row directly. As a separate comparison, for a fixed degree on a smooth projective genus-two curve over an algebraically closed field of characteristic zero, the stable coarse moduli space with unrestricted determinant has dimension 5. Scalar inertia acts trivially on deformations. This coarse-space statement does not extend the stable calculation to the split point.

References include [The stacks Bunₙ and Hecke, Theorem 2.6](https://math.berkeley.edu/~fengt/2Stacks.pdf) and [Projectivity of the moduli space of vector bundles on a curve, §2, especially Lemma 2.5](https://arxiv.org/html/2206.06195v1). Compare [MD12](../OBJECTS_17_CURVES.md#md12) and [the genus examples](../SpaceIsThePlace.tex#L597-L608).

## Four languages

| Language | What the comparison uses | Boundary |
|---|---|---|
| Grothendieck | Groupoids on tests, pullback and descent, with X fixed for B04 | Isomorphism classes alone lose inertia. |
| Tannakian | Finite-dimensional algebraic representations of GL₂ over k with their standard forgetful fiber functor recover GL₂ as tensor automorphisms. A frame torsor twists the representation functor into vector bundles. | A rank or one vector space alone cannot recover the group. |
| Connes | A comparison would require an analytic presentation and a specified algebra or spectral model. | No completion, representation or Dirac operator is selected here. |
| Scholze | Evaluation gives a map along which to pull back coefficients in a chosen sheaf formalism. | Specify the site, coefficient category and operations before asserting any categorical reconstruction or Langlands correspondence. |

## Review disposition

- Preserve B01 and B02 as separate registered families. Neither is a live alias of B03. Keep the rank and genus bindings on B03 and B04.
- Scope the B04 symmetry value 1 to stable geometric points in both the wheel and scaffold. Selecting the split point instead gives 4. Always show the point hypothesis alongside the symmetry value.
- Keep classifier dimension under LN-D05. The classification cells describe what is classified. The parked LN-C01 values concern a further moduli problem for these classifiers.
- CLM-0042 and CLM-0051 remain blocked. The provisional counts 2 and 1 lack a stamped registry of reviewed manifestations. An ambient family and a construction are insufficient to justify those counts.
- No application fixtures, accepted decisions or Lean statuses change. Human and rendered review remain open. Run `python3 scripts/check_pilot_04.py` to check the arithmetic, scopes, crosswalk and matrix. Use `--write` to regenerate only this pilot’s table.
