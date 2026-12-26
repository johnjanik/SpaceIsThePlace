# O22 · Arithmetic Gaussian geometry and finite tests

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MA-IDs distinguish models of O22 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

These records describe partial numerical constructions under O22-010. Their parent is conjectural. The calculations below require only the stated inputs. They do not provide the comparison functor sought in [MA07](OBJECTS_22_SHTUKAS.md#ma07). Here the rank of a subspace is its dimension, divided by a normalizing number where the record says so, and the rank of a matrix is the dimension of its image. No record here uses the length of a shortest decomposition of a tensor into pure tensors. For a tensor with two factors this length is the rank of its matrix, and for more factors it is a separate notion.

## MA19

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 60F05 15A03 14F40

Tensor-power filtration and Gaussian limit · [T39](FAMILIES_31_45.md#t39) · [T40](FAMILIES_31_45.md#t40) · [T44](FAMILIES_31_45.md#t44)

| Principle | Model under review |
|---|---|
| Structure | Take a split filtered vector space D of dimension d ≥ 1. Give each weight probability equal to its graded multiplicity divided by d. Write μ for its mean and σ² for its variance |
| Symmetry | Changing a basis inside each weight space preserves the law |
| Dimension | The nth tensor power has dimension dⁿ. Divide the rank above a threshold by dⁿ |
| Classification | Use the sum of n weights, subtract nμ and divide by √n. For σ² positive the limiting upper tail is that of a centered normal of variance σ² |
| Realization | For the Hodge filtration on the de Rham fiber of [MA12](OBJECTS_22_MOTIVES.md#ma12) the weights 0 and 1 each occur once |

**G** Test the fraction of summands above a real threshold. **T** Tensor multiplicities give the independent sum law. Joint intersection ranks require a common splitting in this model. **Cn** A diagonal weight operator with normalized trace gives the same finite distribution. **Sch** Passing to the weight law forgets extensions and Frobenius eigenvalues.

**Check.** For four binary weights the multiplicities are 1,4,6,4,1. The fraction at or above the mean is 11/16 and tends to 1/2 with increasing n. A rank-one pure weight has variance zero and stays deterministic.

## MA20

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 94A17 60G15 60F05

Entropy-calibrated covariance for a finite family · [T40](FAMILIES_31_45.md#t40) · [T11](FAMILIES_01_15.md#t11) · [T12](FAMILIES_01_15.md#t12)

**Range.** In general a Gaussian covariance on a set I is a real function K on I × I whose matrix over each finite subset of I is symmetric and positive semidefinite. By Kolmogorov’s extension theorem it is the covariance of a centered Gaussian family X(i), i ∈ I, whose law it fixes. The closed span of the X(i) in L² is a Gaussian Hilbert space as in [I15](OBJECTS_06_MEASURES.md#i15). Its dimension is the rank of K, or both are infinite. Equivalently K(i,k) = ⟨vᵢ,vₖ⟩ in a real Hilbert space. A map f: J → I pulls K back to K∘(f×f), and two covariances are the same if a bijection of index sets carries one to the other. If a group acts on I with K(gi,gk) = K(i,k), then i ↦ X(gi) has the law of i ↦ X(i). The table keeps finitely many chains on one support, and vᵢ is the step function with value cᵢⱼ on a block of width hⱼ. The indicators of [0,H(π)] give min(H(π),H(π′)), for nested partitions π, π′ their mutual information. On all partitions mutual information is no covariance: for uniform {0,1}² the partitions into points and by x, y and x+y with coefficients 1,−1,−1,−1 would have variance −log 2.

| Principle | Model under review |
|---|---|
| Structure | Fix weighted partition chains on a common finite support. Use the source quantile functions on a common subdivision with widths hⱼ and values cᵢⱼ |
| Symmetry | Common refinement preserves integrals of products of the step functions |
| Dimension | The covariance matrix has rank at most the number of positive-width blocks |
| Classification | Use independent standard Gaussians Zⱼ and variables Yᵢ=Σⱼ cᵢⱼ√hⱼ Zⱼ. Then Cov(Yᵢ,Yₖ)=Σⱼ cᵢⱼcₖⱼhⱼ |
| Realization | Independent standardized tensor blocks from MA19 realize this finite law in the limit when the weight variance is positive |

**G** Test a linear combination by summing its squared block coefficients with weights hⱼ. **T** The entropy subdivision is supplied externally. Deriving it functorially from motives remains open. **Cn** The limiting random variables admit commuting multiplication operators. **Sch** Compatibility over all supports and path symmetries needs additional maps.

**Check.** A fair binary partition has Shannon entropy log 2 with natural logarithms. Splitting a constant block of width log 2 into two equal widths preserves its variance contribution. This tests refinement without asserting the full path axioms.

## MA21

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 06C05 06C20 15A03

Metric ultraproduct of subspace lattices · [T39](FAMILIES_31_45.md#t39) · [T02](FAMILIES_01_15.md#t02)

| Principle | Model under review |
|---|---|
| Structure | Choose a nonprincipal ultrafilter on the positive integers. For fixed k use subspaces of k copies of D tensor-powered n times, with d greater than one |
| Symmetry | Identify sequences whose normalized rank distance tends to zero along the ultrafilter |
| Dimension | Distance is dim(S+T) minus dim(S∩T), divided by dⁿ. The top has dimension k |
| Classification | Use the ultralimit of normalized dimensions and componentwise meet and join modulo zero distance |
| Realization | An ordinary convergent rank sequence has the same ultralimit for every such choice |

**G** Probe images and preimages by fixed scalar matrices between finite powers. **T** Direct sums add ranks. This construction alone gives no motivic tensor reconstruction. **Cn** Projection ranks provide a comparison with continuous geometry without identifying a specific factor. **Sch** Modularity descends from the finite-dimensional dimension formula.

**Check.** A line has limiting normalized rank zero. For any a between zero and one, subspaces of dimension floor(a dⁿ) realize rank a. Taking initial coordinate segments makes these subspaces nested, whereas a finite-dimensional space has a bound on strict chain length.

## MA22

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 11C20 15B36 15A03

Specialization, saturation and image defect · [T27](FAMILIES_16_30.md#t27) · [T39](FAMILIES_31_45.md#t39)

| Principle | Model under review |
|---|---|
| Structure | For a rational subspace S in a space with lattice L, specialize by intersecting its p-adic span with L over ℤ_p. Reduce the saturated lattice modulo p |
| Symmetry | Integral changes of source and target bases preserve elementary divisors |
| Dimension | Let A be the image of the specialized lattice under an integral matrix u and B the specialization of the rational image. Measure length of B/A over ℤ_p |
| Classification | If A has elementary divisors p raised to eᵢ in B then the image rank lost modulo p counts positive eᵢ and is bounded by their sum |
| Realization | Both quantities can be divided by the same ambient normalization N |

**G** Compare reducing after saturation with applying the reduced matrix after reduction. **T** Direct sums add defects. Intersections need not survive reduction. **Cn** Rank alone cannot recover the positive exponents. **Sch** The inclusion A into B records the discrepancy before passing to the residue field.

**Check.** On the full rank-two space take u=diag(1,p²). The saturation has rank two, the modular image rank one and the length is two. With N=2 the normalized defect 1/2 is strictly below the normalized length 1.

## MA23

**conjectural motivic dynamical Gestalt** · O22-010 · MSC2020 14G40 11C20 94A17

Finite split product inequality · [T27](FAMILIES_16_30.md#t27) · [T40](FAMILIES_31_45.md#t40)

| Principle | Model under review |
|---|---|
| Structure | Fix a based lattice ℤᴺ, J coordinate subspaces Uⱼ in ℚᴺ and integral columns vᵢ in ℤᴶ. Start from the product of the Uⱼ in (ℚᴺ)ᴶ and successively add vᵢℚᴺ until (ℚᴺ)ᴶ is reached |
| Symmetry | Permuting the common coordinate basis preserves the split model |
| Dimension | Normalize dimensions by N. At step i take the length eₚᵢ of the saturated new lattice modulo the previous lattice plus the integral column image |
| Classification | Use nonnegative weights wⱼᵢ supported on nonzero entries, with row sums 1−d(Uⱼ) and column sums the normalized dimension increments |
| Realization | The split theorem bounds the sum of eₚᵢ log p divided by N by the maximum over such weights of the entropy and log-entry expression below |

**G** Test full spanning and simultaneous coordinate splitting first. **T** A tensor realization must justify these hypotheses for each application. **Cn** No operator inequality is inferred. **Sch** Extension to all distinguished subspaces of MA18 remains a separate requirement.

**Check.** For N=1, one zero initial subspace and the single column 12, the weight is 1. Only p=2,3 contribute, with lengths 2,1. Both sides equal log 12.

For MA23 write η(x)=−x log x with η(0)=0. The upper bound in the split theorem is

$$\sum_j \eta(d(U_j))+\sum_{j,i:\,w_{ji}>0}\left(w_{ji}\log\lvert v_{ji}\rvert+\eta(w_{ji})\right).$$

**Source map.** The supplied *Deriving Arithmetic Gaussian Geometry from the Asymptotic Tensor Geometry of Motivic Shtukas* gives Theorems 4.1–4.2 for MA19, Theorem 6.1 for MA20, Proposition 5.1 for MA21, Proposition 7.1 for MA22 and Theorem 8.1 for MA23. Conjecture 11.1 asks for the additional compatibility. Compare *Shtukas over Spec Z: Definition, Calculus and Use*, §§3–5. These are source-specific statements and worked checks, without independent certification of the full manuscripts. The general covariance in the Range line of MA20 follows Janson, *Gaussian Hilbert Spaces* (1997), chapter 1, and Nualart, *The Malliavin Calculus and Related Topics* (2006), chapter 1. The example on {0,1}² in that line is the first one of Jakobsen, *Mutual information matrices are not always positive semidefinite* (2014), who also proves that no example has fewer than four variables.
