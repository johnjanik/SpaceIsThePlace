# Pilot 7 · Lie groups and special holonomy

21 December 2026 · [Coverage](../COVERAGE_MATRIX.md) · [H01–H04 and MSC2020](../DIMENSIONS.md#7-symmetry-versus-holonomy) · [Claims](../../data/claims/claims.jsonl)

**Two seven-manifolds can have the same frame stabilizer and different holonomy and isometry groups.** Changing from a flat torus to a compact example with full G₂ holonomy keeps the manifold on floor 7. Holonomy dimension changes from 0 to 14 while isometry dimension changes from 7 to 0.

| Measurement | G₂ | Spin(7) | Owner |
|---|---:|---:|---|
| Compact Lie group dimension | 14 | 21 | H01, H03 |
| Real tangent representation dimension | 7 | 8 | H02, H04 |
| Ambient alternating form space | 35 | 70 | Exterior power of one cotangent space |
| Orbit under general linear changes of frame | 35 | 43 | Pointwise defining forms |
| Orbit codimension | 0 | 27 | Inside the ambient form space |
| Orbit for a fixed metric and orientation | 7 | 7 | Orthogonal changes of frame |
| Full holonomy dimension when equality holds | 14 | 21 | Levi-Civita connection |
| Local metric moduli dimension in the compact full case | $b^3(M)$ | $1+b^4_-(N)$ | Fixed manifold modulo diffeomorphisms isotopic to the identity |

The two occurrences of 7 in the fixed-metric row are dimensions of spaces of tensors at a point. They supply no formula for the dimension of the manifold or its moduli space.

## H01

**Compact G₂ · 22E15, 22C05.** Use the compact positive form in [Joyce, equation (1)](https://arxiv.org/pdf/math/0406011#page=4). Its stabilizer in GL(7,ℝ) preserves the induced inner product and orientation. The cross product is specified by $g(u\times v,w)=\varphi(u,v,w)$. The orbit has dimension $49-14=35=\binom73$, hence is open. With the metric and orientation fixed, its SO(7) orbit has dimension $21-14=7$. Neither computation selects the split real form.

For the compact group, Lie group automorphisms act by conjugation. The Cartan determinant of type G₂ is $2\cdot2-3=1$, so the simply connected compact form has trivial center. The unequal root lengths preclude a nonidentity Dynkin diagram automorphism. By compact simple Lie group classification the automorphism group is therefore the adjoint group, of dimension 14. This explains why LN-SY01 and LN-D01 happen to agree on H01. See also Knapp, *Lie Groups Beyond an Introduction*, the compact group classification and root datum discussion.

**Two pending values.** LN-C01 = 0 needs a specific moduli problem. For example, taking a discrete point for a fixed isomorphism type loses the automorphism group. Retaining that group changes the classifier. LN-R01 = 1 needs a count from a reviewed world registry. A single standard representation does not supply that count.

## H02

**Seven-manifold · 53C29.** The [H02 review](../DIMENSIONS.md#7-symmetry-versus-holonomy) allows any parallel positive form. The [live record](../../data/entities/records.json) further requires compactness and full holonomy. Keep these scopes distinct. The live claims use a connected compact manifold without boundary. LN-D01 measures 7 and LN-SY04 measures 14. No tensor-form orbit supplies either measurement by itself.

Ricci-flatness and the integrated Bochner identity imply that every Killing field on this compact manifold is parallel. Full G₂ fixes no nonzero vector in its standard representation. The isometry Lie algebra is therefore zero. The compact isometry group is finite, possibly nontrivial. This proves LN-SY01 = 0 without assuming that every discrete symmetry vanishes.

For full holonomy, the metric moduli space on the fixed smooth manifold modulo diffeomorphisms isotopic to the identity has dimension $b^3(M)$ by Joyce, Theorem 2.5. Retain the scale direction. A numerical value requires a particular manifold. Keep the classifier measurement symbolic and the numerical placement parked.

## H03

**Compact Spin(7) · 22E15, 22C05 · 0235–0243.** The double covering of SO(7) gives dimension $7\cdot6/2=21$. Its seven-dimensional vector representation factors through the covering. The faithful eight-dimensional real spin representation embeds the group into SO(8) as the stabilizer of the Cayley form. These are different representations of the same group. A spin lift of a seven-dimensional frame bundle alone supplies no parallel Cayley form on an eight-manifold.

The Lie algebra is compact simple of type B₃. Its derivations are inner. The simply connected group has center of order two, so its inner automorphism group has dimension 21. The seven-dimensional vector action has that center as kernel. The eight-dimensional spin action is faithful. As in H01, leave the moduli and breadth readings 0242 and 0243 blocked until a classifier and a world registry are specified.

## H04

**Eight-manifold · 53C29 · 0244–0250.** Read the [floor-eight shorthand](../SpaceIsThePlace.tex#L670) as a manifold carrying the indicated structure. The group itself belongs at dimension 21. Use the Cayley model in [Joyce, equation (2)](https://arxiv.org/pdf/math/0406011#page=4). The admissible GL(8,ℝ) orbit has dimension $64-21=43$ in a 70-dimensional space, of codimension 27. With metric and orientation fixed the orbit has dimension $28-21=7$.

For an admissible form Ω, closure is equivalent to parallelism by Joyce, Proposition 2.6. Closure alone cannot test admissibility. The zero four-form is closed and has the wrong stabilizer. A constant Cayley form on the flat eight-torus is admissible and parallel with trivial holonomy.

The registered H04 imposes compactness, connectedness, no boundary and full holonomy. The parallel admissible form gives a Ricci-flat metric (Joyce, Proposition 2.6). Bochner then makes every Killing field parallel. The full spin representation fixes no nonzero vector, so the isometry group has dimension zero. The flat torus fails the full-holonomy hypothesis. The local dimension below concerns torsion-free structures modulo diffeomorphisms isotopic to the identity, with scale allowed.

For a connected compact boundaryless torsion-free Spin(7) manifold N, Joyce, Theorem 2.7, gives equality of holonomy with Spin(7) exactly when N is simply connected **and**

$$
b^3(N)+b^4_+(N)=b^2(N)+2b^4_-(N)+25.
$$

Here the signs denote self-dual and anti-self-dual harmonic four-forms for the induced orientation. The corresponding metric moduli dimension is $1+b^4_-(N)$ with the same quotient convention as H02. Do not transfer the seven-dimensional finite fundamental group criterion to this case.

## Holonomy

The relation H01 → H02 is a navigation link from a group to a class of geometric structures. It does not assign a manifold to a Lie group. Its reverse reading extracts the declared group from a qualifying example. An arbitrary reduction only identifies a candidate structure group.

1. **Reduction.** A smooth pointwise positive three-form gives adapted frames, a metric and orientation. The chosen Levi-Civita connection need not preserve that reduction. For example multiply a constant positive form on the flat torus by a smooth positive nonconstant function. Its derivative is $df\wedge\varphi_0$, nonzero where $df\ne0$.
2. **Parallelism.** With the induced star, $d\varphi=0$ and $d(*_\varphi\varphi)=0$ together are equivalent to $\nabla\varphi=0$ by Joyce, Proposition 2.4. The metric and star depend on the form.
3. **Containment.** Parallel transport around every based loop then preserves the tensor. The full holonomy group lies in G₂ up to frame choice. Restricted holonomy uses contractible loops only. The two groups have the same Lie algebra, so a dimension label alone does not generally identify disconnected components.
4. **Equality.** Under the compact connected torsion-free hypotheses of Joyce, Theorem 2.5, full G₂ holonomy is equivalent to finite fundamental group. This final test is independent of merely checking the differential equations.

| Example on the relation | Frame stabilizer | Holonomy | Isometry identity component |
|---|---|---|---|
| Flat seven-torus with constant standard form | G₂ | Trivial | Seven-dimensional translations |
| Compact full G₂ example | G₂ | G₂ | Trivial |

The torus has a global parallel frame and all translations preserve the metric. Its linear orthogonal lattice symmetries form a finite group. This is an edge counterexample, outside the live H02 hypotheses. Never attach its symmetry values directly to H02.

## Four languages

| Perspective | Available construction | Limit |
|---|---|---|
| Grothendieck | On smooth tests, adapted frames form a principal bundle with transition functions in the stabilizer. | Gluing frames does not certify parallelism. |
| Tannakian | Compact group reconstruction uses the unitary tensor representation category with its forgetful functor. | The pointwise tensor stabilizer alone does not recover the actual parallel transport subgroup. |
| Connes | On a chosen closed spin manifold the commutative spectral triple uses smooth functions, spinors and the spin Dirac operator. | A list of eigenvalues or one group dimension does not specify this triple. |
| Scholze | A sheaf of parallel tensors can be restricted to opens and glued by descent. | No specific categorical coefficient formalism or reconstruction equivalence has been selected here. |

## Verification and release

[Joyce, *The exceptional holonomy groups and calibrated geometry*, §§2.2–2.3](https://arxiv.org/abs/math/0406011) fixes both form conventions, differential tests, compact equality criteria and moduli formulas. Compare [SG09 and SG10](../CLASSIFIERS_02_HOLONOMY.md#sg09), [N16 and N27](../OBJECTS_08_HOLONOMY.md#n16) and the [manuscript](../SpaceIsThePlace.tex#L526-L540).

Run **python3 scripts/check_pilot_07.py**. The script differentiates the frame action on both model forms, computes ranks by exact rational elimination, and checks the registered lanes, edge cases and coverage table. Add **--write** to regenerate the table. Linear algebra checks stabilizer dimensions. The global criteria require the cited theorems.

No current chart edge represents this relation. The graph edge carries the comparison claims. Keep H03 and H04 separately registered on floors 21 and 8. The wheel and scaffold retain the compact full H02 scope. No approval or Lean status changed.
