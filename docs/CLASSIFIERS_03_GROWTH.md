# Q03 · Growth, scale and information

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ZD records give a dimension convention, its inputs and the permissible Z-axis comparison. The first MSC2020 code is primary. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Each placement is local to its stated hypotheses.

## ZD09

**Spectral — Growth of a chosen spectral triple** · Q03-009 · MSC2020 58B34 46L87

Summability of a spectral triple · [T38](FAMILIES_31_45.md#t38) · [T36](FAMILIES_31_45.md#t36)

| Principle | Dimension convention |
|---|---|
| Structure | Specify a unital spectral triple with Dirac operator D and the ordinary trace, or a semifinite version with faithful normal semifinite trace τ |
| Symmetry | Unitary equivalence transporting D and the trace preserves summability |
| Dimension | Take the infimum of positive s with τ((1+D²)^(−s/2)) finite, allowing infinity |
| Classification | At the boundary record convergence separately. For noncompact examples a localized definition may be needed |
| Realization | With finite cutoff traces and power growth N(R) comparable to Rᵈ for d>0, summation gives threshold d |

**G** Compare cutoff projections as R increases. **T** A product rule requires control of both spectra. **Cn** The trace weights eigenspaces and may differ from Hilbert multiplicity. **Sch** The bounded K-homology class alone does not specify eigenvalue growth.

**Placement.** Name D, trace and localization. With ordinary trace the amplified example fails the usual compact-resolvent axiom.

**Loss.** The exponent discards length scale and most eigenvalue data.

**Check.** The periodic circle has modes n in ℤ and threshold one. Tensor with the identity in a diffuse finite factor as in [OS06](OBJECTS_20_SPECTRAL.md#os06). The normalized factor trace retains threshold one while ordinary trace diverges for every s on the amplified Hilbert space.

## ZD10

**Gelfand--Kirillov — Algebra growth** · Q03-010 · MSC2020 16P90 15A03

Gelfand–Kirillov dimension · [T36](FAMILIES_31_45.md#t36) · [T26](FAMILIES_16_30.md#t26)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a nonzero finitely generated unital associative algebra A over a field k and a finite-dimensional generating subspace V containing 1 |
| Symmetry | Each generating subspace fits inside a bounded power of another, preserving the exponent |
| Dimension | Use limsup of log(dimₖ Vⁿ)/log n where Vⁿ spans words of length at most n |
| Classification | Finite-dimensional algebras have value zero and exponential growth gives infinity |
| Realization | In a polynomial algebra on d variables the standard filtration counts monomials of total degree at most n |

**G** Test two filtrations by inclusions after linear rescaling of n. **T** This counts products inside A rather than independent tensors in V tensor-powered n times. **Cn** No operator norm enters the filtration. **Sch** An algebraic filtration is extra data on a presentation.

**Placement.** Apply the definition before any analytic completion. It is distinct from ZD09 even if the numbers agree.

**Loss.** Growth alone neither recovers relations nor identifies a completion.

**Check.** For k[x,y] the count is (n+1)(n+2)/2 and the exponent is two. The free associative algebra on two generators has 2^(n+1)−1 words and infinite exponent.

## ZD13

**Asymptotic — Large-scale geometry of groups and spaces** · Q03-013 · MSC2020 51F30 20F65 20F69

Asymptotic dimension of a metric space · [T10](FAMILIES_01_15.md#t10) · [T23](FAMILIES_16_30.md#t23)

| Principle | Dimension convention |
|---|---|
| Structure | Take a nonempty metric space. For a finitely generated group choose a word metric from a finite generating set |
| Symmetry | Quasi-isometries preserve asymptotic dimension |
| Dimension | Least n such that for each R>0 there is a cover by n+1 families of uniformly bounded sets with different sets in each family at distance greater than R |
| Classification | The diameter bound may depend on R. Assign infinity if no finite n works |
| Realization | The inclusion of ℤ in ℝ is a quasi-isometry |

**G** Test large scales with alternating blocks. **T** No tensor product specified. **Cn** A coarse operator algebra is optional. **Sch** The invariant ignores bounded changes of metric at small scale.

**Placement.** Use the large-scale view. Every nonempty bounded space has value zero here, including the unit interval.

**Loss.** Small-scale topology and cardinality can disappear.

**Check.** For ℤ use consecutive blocks of integer length greater than R with alternating colors. One family cannot work at R=1 because adjacent integers would have to lie in the same uniformly bounded set. Thus the value is one despite covering dimension zero.

## ZD12

**Information — Probability distributions** · Q03-012 · MSC2020 94A17 60B05

Rényi information dimension of a probability law · [T40](FAMILIES_31_45.md#t40) · [T12](FAMILIES_01_15.md#t12)

| Principle | Dimension convention |
|---|---|
| Structure | Take a bounded random vector X in Euclidean space. Quantize each coordinate by taking the integer part rounded downward of mX |
| Symmetry | Coordinate changes that are bi-Lipschitz preserve the exponents by bounded overlap of comparable grids |
| Dimension | Lower and upper values are the liminf and limsup of H(floor(mX))/log m using Shannon entropy and a common log base |
| Classification | A single value requires agreement. The measure matters even on a fixed support |
| Realization | At scale 3^(−k) the equally weighted Cantor law gives entropy k log 2. Comparable grids between successive scales change this by a bounded amount |

**G** Test mass in each cell, beyond whether it is occupied. **T** Independent coordinate laws add finite-scale entropies. **Cn** No quantum-state entropy convention is implied. **Sch** Pushforward to grid cells yields finite distributions.

**Placement.** Use a law and quantization rule. The entropy of one partition is insufficient.

**Loss.** A support alone cannot recover this invariant.

**Check.** Mix a point mass at zero with the uniform law on [0,1] of weight a, 0<a<1. Conditional on the component the entropy is a log m. Forgetting the component adds at most its binary entropy, so the dimension is a for every such mixture with the same full support.

## ZD24

**Information — Probability distributions** · Q03-012 · MSC2020 62B11 62B10

Fisher rank and statistical model dimension · [T40](FAMILIES_31_45.md#t40) · [T12](FAMILIES_01_15.md#t12)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a smooth positive discrete likelihood on a finite sample space with a finite-dimensional parameter manifold |
| Symmetry | Smooth reparametrization with smooth inverse preserves matrix rank |
| Dimension | Record parameter dimension and the rank of the Fisher quadratic form at the named parameter |
| Classification | The rank equals the rank of the differential of the probability map under these assumptions |
| Realization | In a regular identifiable parametrization of full differential rank it equals the parameter dimension |

**G** Test tangent vectors by the directional derivative of log likelihood. **T** Independent observations add Fisher forms. **Cn** The score vectors live in a weighted L² space. **Sch** The form is pulled back from the interior of the probability simplex.

**Placement.** Attach rank to a parameter point in a family and information dimension to an individual law.

**Loss.** The local rank need not detect global identifications.

**Check.** For a Bernoulli parameter p in (0,1) the Fisher value is 1/(p(1−p)) with rank one. Each fixed law has information dimension zero in ZD12. Adding an unused parameter raises the parameter count to two but leaves rank one.

**Sources.** Connes, *Noncommutative Geometry*, Krause and Lenagan, *Growth of Algebras and Gelfand–Kirillov Dimension*, Bell and Dranishnikov, [On asymptotic dimension of groups](https://arxiv.org/abs/math/0012006), Rényi, *On the dimension and entropy of probability distributions*, and Amari and Nagaoka, *Methods of Information Geometry*.
