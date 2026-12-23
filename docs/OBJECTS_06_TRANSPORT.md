# I05–I06 · Probability laws and optimal transport

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

I-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## I05

**spaces of probability measures** · O06-005 · MSC2020 60B05 60B10

Borel probability laws with weak topology · [T12](FAMILIES_01_15.md#t12) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | For a nonempty Polish space X take Borel probabilities P(X). Use the topology tested by integration against bounded continuous real functions. Continuous maps induce continuous pushforwards |
| Symmetry | Homeomorphisms of X induce affine homeomorphisms of P(X) |
| Dimension | For n discrete outcomes P(X) is a closed simplex of affine dimension n−1 |
| Classification | Two laws agree iff all bounded continuous expectations agree. Given a self-map of X, equality of pushforwards alone need not imply equality of inputs |
| Realization | The Dirac map embeds X as the extreme points. A continuous f sends δₓ to δ at f(x) |

**G** Bounded continuous test functions detect weak convergence. **T** No reconstruction category fixed. **Cn** For compact Hausdorff X regular Borel probabilities correspond to states on C(X). Regularity is automatic for metrizable X. **Sch** Pushforward preserves total mass. Restriction to an open can lose it, so ordinary sheaf gluing of normalized laws needs extra data.

**Check.** On ℝ take μₙ=(1−1/n)δ₀+(1/n)δₙ. For a bounded continuous f the expectation differs from f(0) by at most twice its supremum norm divided by n. Thus μₙ converges weakly to δ₀.

## I06

**Wasserstein spaces** · O06-006 · MSC2020 49Q22 60B10

Wasserstein spaces of order p · [T10](FAMILIES_01_15.md#t10) · [T12](FAMILIES_01_15.md#t12)

| Principle | Model under review |
|---|---|
| Structure | On a nonempty complete separable metric space use probabilities with finite pth moment for fixed 1 ≤ p < ∞. Wₚ is the pth root of the infimum over couplings of the expected pth power of distance |
| Symmetry | Surjective base isometries induce isometries by pushforward |
| Dimension | Metric dimension depends on p. The two-outcome example below has affine dimension 1 and Hausdorff dimension p |
| Classification | Wₚ convergence is weak convergence plus convergence of pth moments about one fixed basepoint |
| Realization | Pushing a coupling through a nonexpanding map on both coordinates proves contraction. The Dirac embedding is isometric |

**G** A coupling tests a pair of marginals. **T** An independent product is one coupling, with no canonical optimality. **Cn** For p=1 the dual Lipschitz test uses the metric as well as the laws. **Sch** Ordinary probability pushforward alone does not specify the transport cost.

**Check.** In I05 all mass must end at zero. W₁(μₙ,δ₀)=1 for every n. On two outcomes at unit distance, probabilities s and t of the second outcome force at least abs(s−t) mass to cross, and matching common mass attains this. Hence Wₚ=abs(s−t)^(1/p). A set of ordinary diameter r has new diameter r^(1/p), giving Hausdorff dimension p by the covering definition.

**Comparison with [I09](OBJECTS_06_INFORMATION.md#i09).** The open Bernoulli interval admits several geometries. W₁ uses the ordinary absolute difference of probabilities. W₂ takes its square root. Fisher–Rao uses the length of a circular arc. Each distance needs its own dimension record.

**Evidence.** Billingsley, *Convergence of Probability Measures*, Ch. 1, and Villani, *Optimal Transport: Old and New*, Ch. 6, especially Theorem 6.9. The finite examples follow from the explicit couplings above.
