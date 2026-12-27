# Dedekind schemes, descent, completion and limits

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Y-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Dimensions are Krull unless specified. Analytic comparisons use complex points after choosing a complex realization.

## Y11

**Dedekind schemes** · O10-011 · MSC2020 13F05 14G40

Dedekind scheme in dimension one · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

**Range.** In general a Dedekind scheme is a locally Noetherian normal scheme of dimension at most one. Equivalently it is locally Noetherian and every local ring is a field or a discrete valuation ring. It is a disjoint union of open integral parts, each the spectrum of a field or a scheme as in the table, though perhaps only locally Noetherian. Authors restrict this in different ways. Bosch, Lütkebohmert and Raynaud ask that it is Noetherian, others that it is connected or that its dimension is exactly one. Maps are maps of schemes. In dimension zero the statements about closed points fail: Spec ℚ is one closed point, and its local ring is a field. With several parts the function field becomes one field for each part, and the places are recorded part by part. An affine Noetherian one is the spectrum of a finite product of Dedekind domains and fields. Normality is needed: Spec ℤ[√−3] is integral and Noetherian of dimension one, and its local ring at (2,1+√−3) is not normal. The table takes X integral and Noetherian of dimension one.

| Principle | Model under review |
|---|---|
| Structure | Integral normal Noetherian scheme of dimension one. Closed points have discrete valuation rings. |
| Symmetry | Automorphisms transport closed points and their normalized valuations. |
| Dimension | Generic point of codimension zero, closed points of codimension one. |
| Classification | Use scheme isomorphism. A separated X is determined by its function field together with the set of places at its closed points. |
| Realization | Spec ℤ has generic field ℚ and residue fields 𝔽_p. |

**G** Maps from spectra of valuation rings test specialization. **T** With a geometric base point, finite étale covers recover the profinite fundamental group by Galois theory. **Cn** The discrete set of primes alone omits the generic specialization data. **Sch** Étale sheaves allow restriction to the generic and closed fibers.

**Check.** Spec ℤ and Spec ℤ[1/2] have the same function field. Only the former has a characteristic-two point.

## Y12

**algebraic spaces** · O10-012 · MSC2020 14A20 18F20

Algebraic space over a base scheme S · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32) · [T33](FAMILIES_31_45.md#t33)

| Principle | Model under review |
|---|---|
| Structure | An fppf sheaf of sets with scheme-representable diagonal and an étale surjection from a scheme U. |
| Symmetry | The presentation R = U ×_X U is an étale equivalence relation. Geometric points have trivial inertia. |
| Dimension | Use étale charts locally for locally Noetherian spaces. |
| Classification | Compare sheaves up to isomorphism, allowing different atlases. |
| Realization | Take the sheaf quotient of R acting on U. |

**G** Local lifts to the atlas glue modulo R. **T** Descent alone supplies no neutral Tannakian fiber functor. **Cn** A groupoid operator algebra requires additional analytic data. **Sch** Quasi-coherent modules descend along the atlas.

**Check.** Over ℂ the squaring map on the multiplicative group gives a two-sheeted étale atlas for the target. The free sign action gives this quotient, whereas the trivial sign action on a point gives a stack with nontrivial inertia.

## Y13

**formal schemes** · O10-013 · MSC2020 14D15 13J10

Locally Noetherian adic formal scheme · [T26](FAMILIES_16_30.md#t26)

**Range.** In general a formal scheme is a space with a sheaf of topological rings that is locally Spf A for an admissible ring A. This means that ideals form a basis of neighborhoods of 0 in A, that A is complete and separated, and that for some open ideal I every neighborhood of 0 contains a power of I. Such I are ideals of definition. The space of Spf A is Spec(A/I), and the sections over D(f) are the limit of (A/J)_f over the open ideals J. Maps are continuous and local on stalks. Maps Spf B → Spf A are the continuous ring maps A → B. On affine tests Spf A is the colimit of the Spec(A/J). A is adic if the powers of some I form a basis, as the Realization row needs, and most texts also take I finitely generated. A p-adic formal scheme is locally Spf A with A p-adically complete and separated, as in [LC21](CLASSIFIERS_06_REALIZATIONS.md#lc21). The ring 𝒪 of integers of ℂ_p is an example that is not Noetherian. Spf 𝒪 is one point, 𝒪 has Krull dimension one, and its maximal ideal equals its square, so there is no largest ideal of definition. The table takes A Noetherian and adic.

| Principle | Model under review |
|---|---|
| Structure | Locally Spf A with A Noetherian and complete and separated for an ideal of definition I. |
| Symmetry | Continuous ring automorphisms act contravariantly. |
| Dimension | Separate the topological dimension of Spec(A/I) from the Krull dimension of A. |
| Classification | Use formal isomorphisms allowing cofinal systems of thickenings. |
| Realization | Recover the structure sheaf from the inverse system modulo powers of I. |

**G** Maps from discrete affine rings as test schemes correspond to continuous ring maps out of A. **T** Thickening data alone do not specify a tensor fiber functor. **Cn** Functions on the underlying reduced scheme discard all infinitesimal data. **Sch** Compatible reductions of finite locally free modules track formal vector bundles.

**Check.** Spf k[[t]] has one point and its ring has dimension one. A dual-number test sends t to any multiple of ε with ε² = 0.

## Y14

**ind-schemes** · O10-014 · MSC2020 14A20 18A30

Strict ind-scheme of ind-finite type on affine k-tests · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general an ind-scheme over S is a functor on affine schemes over S that is isomorphic to a pointwise filtered colimit of schemes over S along closed immersions. The stages may have any size. Maps are natural transformations, equal to lim_i colim_j Hom(X_i,Y_j) if the X_i are quasi-compact. It is ind-affine, ind-projective or of ind-finite type if some presentation has such stages. The loop group R ↦ G(R((t))) of an affine algebraic group G is ind-affine. For the additive group its stages are the spectra of k[a₋N,a₋N₊₁,…], and no presentation has stages of finite type. Over ℂ opers on the punctured disc for an adjoint group become tuples of Laurent series after a choice of coordinate, so they form an ind-scheme of this kind. The formal scheme Spf A of [Y13](OBJECTS_10_LIMITS.md#y13) is an ind-scheme with stages Spec(A/J). Some authors allow any filtered diagram of schemes, as in [DY15](OBJECTS_21_LIMITS.md#dy15), and say strict if the maps are closed immersions. A test that is not quasi-compact need not factor through a stage. The table takes stages of finite type over a field k.

| Principle | Model under review |
|---|---|
| Structure | Filtered colimit of finite-type schemes along closed immersions in presheaves on affine schemes. |
| Symmetry | Automorphisms of the resulting functor may change the filtration. |
| Dimension | Record the stage dimensions and whether they are bounded. |
| Classification | Compare functors up to natural isomorphism. |
| Realization | Use affine spaces with transitions appending zero. |

**G** Each affine test factors through a stage. **T** No preferred fiber functor follows from the filtration. **Cn** A topology for an operator realization requires an extra choice. **Sch** Compatible coefficient systems use restriction from larger to smaller stages.

**Check.** On a k-algebra R the affine-space example gives finite-support sequences in R. Stage dimensions grow without bound.

## Y15

**pro-schemes** · O10-015 · MSC2020 18A30 14A15

Pro-object of finite-type k-schemes · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | A small cofiltered diagram X_i. When transitions are affine one can also form a scheme limit in this setting. |
| Symmetry | Use invertible pro-morphisms, allowing reindexing. |
| Dimension | Retain the diagram of dimensions separately from any realized limit. |
| Classification | Maps to a tower Y_j are given by lim_j colim_i Hom(X_i,Y_j). |
| Realization | For affine terms take Spec of the filtered colimit of rings. |

**G** A test into the scheme limit gives compatible points of all stages. **T** A tower need not carry tensor reconstruction data. **Cn** A scheme limit does not prescribe a C*-completion. **Sch** Pullbacks of perfect complexes run against the transition maps.

**Check.** Projecting away the last coordinate gives an inverse tower of affine spaces. Its limit has a polynomial ring in countably many variables and allows every sequence, including (1,1,…) over k. Compare Y14.

**Evidence.** See the Stacks Project on [algebraic spaces](https://stacks.math.columbia.edu/download/spaces.pdf) and [limits of schemes](https://stacks.math.columbia.edu/download/limits.pdf), EGA I §10 on formal schemes, Zhu, [An introduction to affine Grassmannians and the geometric Satake equivalence](https://arxiv.org/abs/1603.05593), on ind-schemes and loop groups, Frenkel and Gaitsgory, [Local geometric Langlands correspondence and affine Kac–Moody algebras](https://arxiv.org/abs/math/0508382), on opers, and [Gaitsgory and Rozenblyum](https://arxiv.org/abs/1108.1738) for the broader derived theory of ind-schemes. Dedekind schemes are in Bosch, Lütkebohmert and Raynaud, *Néron Models*, section 1.1, and the affine case is Atiyah and Macdonald, *Introduction to Commutative Algebra*, Theorem 9.3. The table of Y14 uses only the classical convention stated there.
