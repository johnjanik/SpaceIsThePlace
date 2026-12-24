# Q04 · Unassigned, variable and infinite dimensions

[Coverage](COVERAGE_MATRIX.md) · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The bold heading preserves the source bundle. Each example below names the measurement or explains why it stays unplaced. ZD numbers refer to Q03. MSC2020 tags in the heading collect the row codes in order of first use, primary first. G tests families, T tensor structure, Cn operator models and Sch categorical coefficients.

## FL20

**196 — No distinguished model asserted — Original moduli ambient dimension placeholder: requires specific construction** · Q04-020 · MSC2020 14D22

[T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Floor review |
|---|---|
| Structure | The source mentions a possible ambient dimension without naming a construction |
| Symmetry | No action is specified |
| Dimension | No supported dimension measurement |
| Classification | The subject code indexes the proposed moduli question only |
| Realization | No realization has been given |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Unidentified moduli presentation | 14D22 | Unassigned | Require a named space, base, ambient presentation, equivalence relation and dimension calculation. The row is reviewed but the claim remains unresolved. |

**G** Request the parameter functor and base. **T** No coefficient rank specified. **Cn** No operator supplied. **Sch** No deformation complex specified.

**Placement.** Leave unplaced. Retain the source number for provenance and exclude it from dimension comparisons.

**Loss.** A fabricated example would obscure the gap in the source.

**Check.** A 14 by 14 matrix has 196 entries, which provides no evidence about this proposed moduli space.

## FL21

**Arbitrary $n$ — Spheres $S^n$, tori $T^n$, Euclidean spaces, homogeneous spaces — Schemes, varieties, moduli and classifiers** · Q04-021 · MSC2020 58A05 22E15 22F30 14A15 13C15 14K10 14D23

[T08](FAMILIES_01_15.md#t08) · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Floor review |
|---|---|
| Structure | Choose n and a construction realizing it |
| Symmetry | A homogeneous model needs a closed stabilizer |
| Dimension | Count local coordinates, scheme chains or stack dimensions as appropriate |
| Classification | A variable family of examples is distinct from one space of infinite dimension |
| Realization | Use brackets for the parameter range rather than guessing one value |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Sphere Sⁿ, torus (S¹)ⁿ and ℝⁿ | 58A05 22E15 | ZD02 | Real n by the regular unit constraint, product charts and standard coordinates respectively. |
| Homogeneous space G/H | 22F30 | ZD02 | For Lie G and closed H use dim G−dim H. For example SO(n+1)/SO(n) gives n for n ≥ 1. |
| Affine n-space over a field | 14A15 13C15 | ZD03 | Krull n. Complex points for the complex model have real dimension 2n. |
| Moduli and classifiers | 14K10 14D23 | ZD08 | The product of n elliptic moduli stacks has dimension n over ℂ. Its dimension comes from the product, independent of any rank-n classifying problem. |

**G** Specify the base and parameter dependence. **T** Products add ordinary finite manifold dimensions. **Cn** An operator model is needed for a spectral value. **Sch** Universal families need separate dimension records.

**Placement.** Instantiate n before sorting a finite floor. Use n ≥ 0 for the displayed elementary families.

**Loss.** The same n can arise in unrelated theories.

**Check.** At n=0 the sphere consists of two points whereas the zero-torus and zero-dimensional vector space each have one.

## FL22

**Infinite — Hilbert, Banach, Fréchet, loop and mapping manifolds, field configurations — Genuinely infinite-dimensional moduli and ind-objects where justified** · Q04-022 · MSC2020 46C05 58B20 46E15 46A04 58D15 55P35 70S20 58D17 18A30 46M40

[T42](FAMILIES_31_45.md#t42) · [T45](FAMILIES_31_45.md#t45) · [T34](FAMILIES_31_45.md#t34)

| Principle | Floor review |
|---|---|
| Structure | Fix the model space, topology or diagram |
| Symmetry | Equivalence must respect that structure |
| Dimension | Infinite basis cardinality, infinite manifold model and unbounded stage dimensions answer different questions |
| Classification | Select the limiting category before forming a colimit or limit |
| Realization | Distinguish finite approximations from the full object |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Hilbert manifolds and Hilbert spaces | 46C05 58B20 | ZD15 | Separable infinite Hilbert model has countable orthonormal dimension. A manifold modeled on it need not be a vector space. |
| Banach and Fréchet models | 46E15 46A04 | Locally convex model | Continuous functions on a compact interval use a uniform norm. Smooth circle functions use all derivative seminorms. |
| Loop and mapping manifolds | 58D15 55P35 | Section model | For positive-dimensional closed source and positive-dimensional target the smooth tangent model consists of sections of the pulled-back tangent bundle. |
| Field configurations | 70S20 | Section model | Smooth scalar fields on a positive-dimensional closed manifold form an infinite-dimensional vector space before equations and gauge equivalence. |
| Infinite-dimensional parameter problem | 58D17 | Manifold model | Metrics on a fixed positive-dimensional closed manifold form an open cone of smooth symmetric tensors. The quotient by diffeomorphisms needs its own analysis. For a circle it is the open half-line of lengths. From dimension two on it stays infinite-dimensional. |
| Ind-objects and pro-objects | 18A30 46M40 | Diagram | Increasing coordinate inclusions give a direct sum. Truncation gives an inverse system realized as a product. Constant diagrams are also possible. |

**G** Check how test maps factor at the stages. **T** A completed tensor product needs its topology. **Cn** State which Hilbert representation is counted. **Sch** In the mapping formulas the outer limit runs over source stages for ind-objects and over target stages for pro-objects.

**Placement.** Use a separate named infinite-dimensional view. Unbounded finite stages alone give no value for other conventions.

**Loss.** An infinity label alone loses topology, size and convergence data.

**Check.** Finite-support sequences and all sequences agree at every finite truncation. Only the product contains the all-ones sequence. Over a finite field its product topology has covering dimension zero.

**Sources.** Compare [DY07–DY09](OBJECTS_21_MANIFOLDS.md#dy07), [DY11, DY12 and DY14](OBJECTS_21_MAPPINGS.md#dy11) and [DY15 and DY21](OBJECTS_21_LIMITS.md#dy15). See Kriegl and Michor, *The Convenient Setting of Global Analysis*, and Kashiwara and Schapira, *Categories and Sheaves*, chapter 6.
