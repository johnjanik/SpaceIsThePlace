# Foundations and quotients · M1.1–3

[Review rules](ONTOLOGY.md) · [Matrix](COVERAGE_MATRIX.md) · Draft throughout. First MSC2020 code is primary. G, T, Cn and Sch indicate the four language assessments.


## 1. Finite points

| ID | Intake | MSC2020 | Kind and structure | Symmetry | Dimension or other datum | Classification | Realization |
|---|---|---|---|---|---|---|---|
| F01 | O01-002 | 03E20 | Family of nonempty finite sets with maps | Permutations | Cardinality n | Bijection iff equal n | Pullback of functions to F02 reverses arrows |
| F02 | Q08-023 O20-003 | 46L05 | Nonzero commutative finite-dimensional complex C*-algebras with unital *-maps | Permute minimal projections | Complex vector dimension n | Product of n copies of ℂ | Characters give F01 contravariantly |
| F03 | Q04-002 | 14F20 11R32 | Nonempty finite étale schemes over field k with k-maps | Equivariant permutations of geometric points | Krull 0, degree n | Finite continuous Gal(kˢ/k)-sets up to equivariant bijection | Geometric points preserve arrows, forgetting action loses descent |

**Check.** In F02 the primitive idempotents are the coordinate indicators. Each character picks exactly one. In F03 the split two-point scheme over ℝ and Spec ℂ have equal degree but different conjugation actions. See [Stacks, Lemma 58.2.2](https://stacks.math.columbia.edu/tag/03QR).

**G** evaluates F03 on test schemes. **T** linearizing the Galois action gives a permutation representation, with tensor reconstruction requiring a category and fiber functor. **Cn** F01 and F02 are dual by the character calculation. **Sch** finite étale pullback and finite pushforward act on sheaves, with stalks over a split fiber indexed by its points.


## 2. Cantor models

| ID | Intake | MSC2020 | Kind and structure | Symmetry | Dimension or other datum | Classification | Realization |
|---|---|---|---|---|---|---|---|
| C01 | O02-015 Q03-004 | 54F45 54D30 | Cantor space {0,1}^ℕ with product topology | Homeomorphisms | Covering 0, cardinality continuum | Nonempty perfect compact metrizable zero-dimensional space up to homeomorphism | Clopen cylinders give finite discrete approximations |
| C02 | X08-001 | 28A80 54F45 | Middle-thirds subset of [0,1] with inherited distance | Reflection x ↦ 1−x | Hausdorff log 2/log 3 | Attractor of x/3 and (x+2)/3 | Ternary digits 0,2 encode C01 homeomorphically |

**Check.** Compactness gives a common cylinder depth refining any open cover, with pairwise disjoint cells. For C02 two separated similarities give 2·3^(−s)=1 by Hutchinson, *Fractals and self-similarity*, §5.3. Replacing thirds by quarters gives dimension 1/2 with the same underlying topology.

**G** continuous test maps into C01 are compatible finite prefixes. **T** no tensor category specified. **Cn** continuous complex functions recover the compact Hausdorff space, losing the metric. **Sch** C01 is profinite and represents a condensed set via continuous test maps.


## 3. Two quotient experiments

| ID | Intake | MSC2020 | Kind and structure | Symmetry | Dimension or other datum | Classification | Realization |
|---|---|---|---|---|---|---|---|
| S01 | O02-012 | 54D10 | Orbit space ℝ/ℝ× for multiplication, opens ∅, {nonzero orbit}, whole | Only identity homeomorphism | Two points, T₀ and non-T₁ | Continuous maps into it classify opens by inverse image | Forget S02 stabilizers |
| S02 | O15-003 | 22A22 | Scaling action groupoid ℝ× ⋉ ℝ | ℝ× at zero, trivial elsewhere | Real objects 1, arrows 2 | Arrows x → ax for a nonzero | Presents S03 |
| S03 | O15-007 | 18F20 22A22 | Topological quotient stack [ℝ/ℝ×] | Isotropy as S02 | — | Principal ℝ×-bundles with equivariant map to ℝ | Coarse orbit map to S01 |
| S04 | O19-013 | 46L55 46L05 | Full C₀(ℝ) ⋊ ℝ× for scaling | Dual action of character group | — | Universal for covariant representations | Evaluation at fixed zero induces quotient onto C*(ℝ×) |
| R01 | X05-023 | 54D10 37B05 | Orbit space of rotation by irrational α turns on circle | Every permutation continuous | Indiscrete, more than one orbit | x and y agree iff y−x in ℤα modulo 1 | All continuous maps to Hausdorff spaces constant |
| R02 | O15-003 | 22A22 37B05 | Rotation groupoid ℤ ⋉ S¹ | Trivial stabilizers | Real objects 1, arrows 1 | Arrows x → x+nα | Presents R03 |
| R03 | O15-007 | 18F20 22A22 | Topological quotient stack [S¹/ℤ] for R02 | Trivial isotropy | — | Principal ℤ-bundles with equivariant map to S¹ | Orbit map to R01 loses local lifting data |
| R04 | O19-013 | 46L55 58B34 | Irrational rotation algebra C(S¹) ⋊ ℤ | Gauge circle | No spectral dimension selected | Universal unitaries UV=exp(2πiα)VU with generator orientation chosen accordingly | Covariant representations of R02 |

**Check.** Scaling has exactly two orbits and only the nonzero orbit is open. For rotation the closure of the cyclic subgroup is infinite and hence the full circle. A nonempty closed invariant set must be the whole circle. See [manuscript](SpaceIsThePlace.tex), “Quotients, points”, and Williams, *Crossed Products of C*-Algebras*, Ch. 2.

**G** use open-cover descent for the two torsor descriptions. **T** reconstruction from representations alone is unassessed for these groupoids. **Cn** S04 and R04 encode covariance. **Sch** equivariant sheaf operations and comparison with the operator models remain open for review.
