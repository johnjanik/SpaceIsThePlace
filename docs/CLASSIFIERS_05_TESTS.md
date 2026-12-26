# Q05 · Elements, scheme points and valuations

[Coverage](COVERAGE_MATRIX.md#points-and-representations) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Start with a test object and ask what varies when the test changes. PR03 and PR04 exhibit two answers for the same scheme.

The first MSC2020 code is primary. G treats test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.

## PR01

**Set; topological space — Element; element with neighborhoods** · Q05-001 · MSC2020 03E20

Element of a set X · [T01](FAMILIES_01_15.md#t01)

| Principle | Point or representation |
|---|---|
| Structure | Choose x in X |
| Symmetry | Bijections transport elements |
| Dimension | Cardinality counts choices |
| Classification | Maps from a singleton correspond bijectively to elements |
| Realization | Evaluate the map at the unique input |

**G** Use Hom(1,X). **T** No tensor data supplied. **Cn** No norm supplied. **Sch** A set embeds as a discrete space.

**Probe.** A singleton returns one value, with equality as comparison.

**Loss.** The set alone specifies no neighborhoods. [PR02](CLASSIFIERS_05_TESTS.md#pr02) keeps them.

**Check.** The empty set has no such maps. A two-element set has two.

## PR02

**Set; topological space — Element; element with neighborhoods** · Q05-001 · MSC2020 54A05

Point of a topological space X · [T04](FAMILIES_01_15.md#t04)

| Principle | Point or representation |
|---|---|
| Structure | Keep the opens containing x |
| Symmetry | Homeomorphisms transport neighborhood filters |
| Dimension | The singleton test gives no ambient dimension |
| Classification | Distinct points have distinct neighborhood filters exactly in T₀ spaces |
| Realization | Evaluate opens by membership |

**G** Every singleton map is continuous. **T** On connected X the stalk at x is a fiber functor on finite-rank local systems over a field. **Cn** On compact Hausdorff X evaluation gives a character of C(X). **Sch** A sheaf has a stalk at x.

**Probe.** Use a singleton map together with the topology on its target.

**Loss.** Singleton maps alone cannot distinguish two topologies on the same set.

**Check.** Two indiscrete points give different maps and identical neighborhoods.

## PR03

**Scheme — Prime ideal, or functorial point** · Q05-002 · MSC2020 14A15

Underlying point of Spec A · [T26](FAMILIES_16_30.md#t26)

| Principle | Point or representation |
|---|---|
| Structure | Choose a prime p in a commutative ring A, a point of Spec A as in [Y18](OBJECTS_10_SCHEMES.md#y18) |
| Symmetry | Ring maps pull primes back by contraction |
| Dimension | The local ring has dimension equal to the height of p |
| Classification | A field-valued point gives a kernel and an embedding of the residue field |
| Realization | The residue field supplies a canonical representative |

**G** Use Spec κ(p) → Spec A. **T** The residue fiber of a vector bundle has a rank. **Cn** Prime ideals require no norm. **Sch** Pull coefficients back to the residue field.

**Probe.** Identify field maps by kernel only for the underlying point.

**Loss.** Contraction forgets the chosen field embedding.

**Check.** The identity and conjugation on ℂ have the same kernel and define distinct ℝ-algebra maps.

## PR04

**Scheme — Prime ideal, or functorial point** · Q05-002 · MSC2020 14A15 18A25

Relative functor of points over S · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Point or representation |
|---|---|
| Structure | Assign X(T) = Hom over S from T to X |
| Symmetry | Precomposition changes the test |
| Dimension | First-order tests can detect tangent directions |
| Classification | Yoneda recovers X from the natural functor on all S-schemes |
| Realization | On affines use ring maps in the opposite direction |

**G** Keep all transition maps. **T** Bundles pull back along a family. **Cn** No operator completion enters. **Sch** Derived tests require an enhanced functor.

**Probe.** Compare T-points as maps over S, with naturality across tests.

**Loss.** Field tests factor through the reduction and miss nilpotents.

**Check.** For D = k[ε]/(ε²), the identity and ε ↦ 0 on D differ as D-valued points of Spec D over k, although their restrictions to the closed point agree.

## PR05

**Berkovich space; adic space — Multiplicative seminorm; continuous valuation class** · Q05-003 · MSC2020 14G22 12J25

Berkovich affinoid point · [T29](FAMILIES_16_30.md#t29)

**Range.** In general a multiplicative seminorm on a commutative ring A is a map a ↦ |a| from A to ℝ≥0 with |0| = 0, |1| = 1, |ab| = |a||b| and |a+b| ≤ |a|+|b|. Its kernel is a prime ideal. A point of the spectrum of a Banach ring (A,‖·‖) is a multiplicative seminorm that is bounded, |a| ≤ C‖a‖ for some C, as in [Z21](OBJECTS_13_AFFINOIDS.md#z21). Then C = 1 also works, because |a|ⁿ = |aⁿ| ≤ C‖a‖ⁿ. No base field is needed, and the triangle inequality need not be the strong one: on ℤ the usual absolute value is a point beside the p-adic ones. If A contains a field k on which the norm of A is an absolute value, every bounded multiplicative seminorm extends it. The analytification of an affine scheme of finite type over k uses all multiplicative seminorms on its coordinate ring that extend the absolute value of k, with no bound. Powers of a non-Archimedean seminorm are in general different points here and one class of valuations in [PR06](CLASSIFIERS_05_TESTS.md#pr06). The table takes A affinoid over a complete non-Archimedean field, as in [Z14](OBJECTS_13_AFFINOIDS.md#z14).

| Principle | Point or representation |
|---|---|
| Structure | Fix a k-affinoid algebra over a complete non-Archimedean field k |
| Symmetry | Bounded k-algebra maps pull seminorms back |
| Dimension | A real value measures size |
| Classification | Keep the bounded multiplicative seminorm extending the norm on k |
| Realization | Complete the fraction field of the kernel quotient in the induced norm |

**G** Use evaluation into the completed residue field. **T** Tensor norms require choices. **Cn** This uses non-Archimedean norms. **Sch** Coefficient fibers need a theory.

**Probe.** Compare normalized real-valued seminorms by equality.

**Loss.** The kernel forgets radii.

**Check.** On k⟨T⟩ the Gauss norms of radii 1 and 1/2 both have kernel zero and differ on T.

## PR06

**Berkovich space; adic space — Multiplicative seminorm; continuous valuation class** · Q05-003 · MSC2020 14G22 12J25

Huber adic point · [T29](FAMILIES_16_30.md#t29)

| Principle | Point or representation |
|---|---|
| Structure | Fix a Huber pair (A,A⁺) |
| Symmetry | Morphisms of pairs pull valuations back |
| Dimension | Value-group rank differs from spatial dimension |
| Classification | Require continuity and v(a) ≤ 1 on A⁺ in multiplicative notation |
| Realization | Rational opens test inequalities and a nonzero denominator |

**G** Field tests retain a valuation subring. **T** No tensor reconstruction assumed. **Cn** Real-valued norms have restricted rank. **Sch** A sheafy pair adds a structure sheaf.

**Probe.** Two valuations agree as points when they induce the same comparisons on A.

**Loss.** Passing to a rank-one generization where available can erase finer comparisons.

**Check.** For k = ℚₚ the Gauss norm on k⟨T⟩ and its square have the same comparisons and give one adic point for A⁺ = ℤₚ⟨T⟩. Only the first extends the fixed normalized absolute value.

### Reading

See [scheme points](OBJECTS_12_POINTS.md), [affinoid models](OBJECTS_13_AFFINOIDS.md) and [Conrad’s seminar, Lecture 11](https://math.stanford.edu/~conrad/Perfseminar/Notes/L11.pdf) on absolute values and valuation classes. The points of a Huber pair are defined in Huber, *Continuous valuations*, Math. Z. 212 (1993), and Berkovich points in Berkovich, *Spectral Theory and Analytic Geometry over Non-Archimedean Fields* (1990), chapter 1.
