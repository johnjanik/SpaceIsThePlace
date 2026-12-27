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
| Moduli and classifiers | 14K10 14D23 | ZD08 | The product of n elliptic moduli stacks has dimension n over ℂ. Its dimension comes from the product, independent of any rank-n classifying problem. The general notions stand in [MD23](OBJECTS_17_FUNCTORS.md#md23) for moduli spaces and in [CL23](CLASSIFIERS_01_MODULI.md#cl23) for classifiers. |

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
| Infinite-dimensional parameter problem | 58D17 | Manifold model | Metrics on a fixed positive-dimensional closed manifold form an open cone of smooth symmetric tensors. The quotient by diffeomorphisms needs its own analysis. For a circle it is the open half-line of lengths. From dimension two on it stays infinite-dimensional. The general criterion stands in [CL24](CLASSIFIERS_04_GENERAL.md#cl24). |
| Ind-objects and pro-objects | 18A30 46M40 | Diagram | Increasing coordinate inclusions give a direct sum. Truncation gives an inverse system realized as a product. Constant diagrams are also possible. |

**G** Check how test maps factor at the stages. **T** A completed tensor product needs its topology. **Cn** State which Hilbert representation is counted. **Sch** In the mapping formulas the outer limit runs over source stages for ind-objects and over target stages for pro-objects.

**Placement.** Use a separate named infinite-dimensional view. Unbounded finite stages alone give no value for other conventions.

**Loss.** An infinity label alone loses topology, size and convergence data.

**Check.** Finite-support sequences and all sequences agree at every finite truncation. Only the product contains the all-ones sequence. Over a finite field its product topology has covering dimension zero.

**Sources.** Compare [DY07–DY09](OBJECTS_21_MANIFOLDS.md#dy07), [DY11, DY12, DY14 and DY25](OBJECTS_21_MAPPINGS.md#dy11) and [DY15 and DY21](OBJECTS_21_LIMITS.md#dy15). See Kriegl and Michor, *The Convenient Setting of Global Analysis*, and Kashiwara and Schapira, *Categories and Sheaves*, chapter 6.

## CL24

**Infinite — Hilbert, Banach, Fréchet, loop and mapping manifolds, field configurations — Genuinely infinite-dimensional moduli and ind-objects where justified** · Q04-022 · MSC2020 58D27 58D17 14D23 14D15

Criterion for an infinite-dimensional moduli problem · [T42](FAMILIES_31_45.md#t42) · [T32](FAMILIES_31_45.md#t32) · [T34](FAMILIES_31_45.md#t34)

| Principle | Classifier review |
|---|---|
| Structure | Let M be a moduli problem over a field k and x an object. T_x is the space of first-order deformations of x: families over k[ε] with ε² = 0 and an identification of the special fiber with x, up to isomorphisms that are the identity on x. For a problem of smooth geometry T_x consists of the solutions of the linearized equation modulo the tangent directions of the group orbit |
| Symmetry | Infinitesimal automorphisms are counted apart from T_x. For the trivial bundle of rank n ≥ 1 on the affine line T_x = 0, while the infinitesimal automorphisms are the n × n matrices over k[x], a space of infinite dimension |
| Dimension | M is infinite-dimensional at x in sense (a) if T_x is infinite-dimensional. It is infinite-dimensional in sense (b) if, with all locally constant invariants fixed, for every n there is a family over an irreducible variety, or over a connected manifold, of dimension n in which every object occurs only finitely often. It is called genuinely infinite-dimensional if both hold |
| Classification | Neither (a) nor (b) implies the other, as the table below shows. An infinite-dimensional space of fields before division by the group implies neither: SU(2) instantons of charge k on the round S⁴ in [MD21](OBJECTS_17_GAUGE.md#md21) have 8k−3 parameters |
| Realization | An algebraic stack locally of finite type over k has finite-dimensional T_x at every point with values in k, so (a) excludes such a classifier. Condition (b) excludes a classifier whose connected components are of finite type |

**G** T_x is the fiber over x of M(k[ε]) → M(k). Condition (b) tests M on finite-dimensional bases only. **T** The automorphism group of x acts linearly on T_x. Neither condition uses a tensor structure. **Cn** For elliptic problems on closed manifolds T_x is isomorphic to a space of harmonic sections, the kernel of an operator with injective symbol, and is finite-dimensional. **Sch** In all these cases the problem can satisfy descent. The conditions then say which presentations by schemes or manifolds are excluded.

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Connections on a G-bundle with dim G ≥ 1 over a closed manifold of dimension at least 2 modulo gauge transformations | 58D27 | (a) and (b) | Infinite floor. T_x is infinite-dimensional and the number of parameters is unbounded. |
| Riemannian metrics on a closed manifold of dimension at least 2 modulo diffeomorphisms | 58D17 | (a) and (b) | Infinite floor, with T_x and parameters as in the first row. |
| Lattices in k((z))ⁿ for n ≥ 2, as in [AM08](OBJECTS_18_HECKE.md#am08) | 14D23 | (a) and (b) | Infinite floor, with T_x and parameters as in the first row. |
| Lattices in k((z)) | 14D15 | (a) alone | Infinite floor under (a). T_x is infinite-dimensional, and there are no parameters. |
| Line bundles with connection on the affine line in characteristic 0 | 14D23 14D15 | (b) alone | Infinite floor under (b). The number of parameters is unbounded, and T_x = 0. |
| Bundles of rank 2 and fixed degree on a curve of genus g ≥ 2 | 14D23 | Neither | No infinite floor. T_x is finite-dimensional without a common bound, and there are at most 4g−3 parameters. |
| U(1)-connections on a circle modulo gauge transformations, as in [DY20](OBJECTS_21_MAPPINGS.md#dy20) | 58D27 | Neither | No infinite floor. T_x has dimension one, and there is one parameter. |

**Elliptic problems.** On a closed manifold of positive dimension let the infinitesimal group action and the linearized equation form a complex Γ(E⁰) → Γ(E¹) → Γ(E²) of differential operators, so that T_x is the cohomology in the middle. If the symbol sequence is exact at E¹ for every nonzero covector, T_x is finite-dimensional. If there is no equation, the first symbol is injective and E¹ has larger rank than E⁰, T_x is infinite-dimensional. In dimension m the ranks are m and m(m+1)/2 for metrics, and dim G and m dim G for connections. They agree for m = 1, where both problems have finitely many parameters.

**Formal classifiers.** If the deformation functor of x satisfies the gluing conditions of Schlessinger, a versal formal family over a complete local Noetherian k-algebra exists exactly if T_x is finite-dimensional.

**When an ind-object is justified.** M is an ind-scheme of ind-finite type, as in [Y14](OBJECTS_10_LIMITS.md#y14), if there are closed subproblems M₀ ⊂ M₁ ⊂ … represented by schemes of finite type such that every family over a quasi-compact base lies in some M_N. For lattices one takes zᴺL₀ ⊂ L ⊂ z⁻ᴺL₀ (Beauville and Laszlo). An increasing union of open substacks of finite type, such as the stack of all bundles on a curve, is an algebraic stack and needs no ind-object. The tower of finite covers of a moduli space by level structures is a pro-object with finite-dimensional T_x. For the connections d + f dx on the affine line the ind-scheme of all polynomials f has the right points and the wrong tangent spaces, since T_x = 0.

**Placement.** Use the infinite floor for a moduli problem only if (a) or (b) holds, and name the condition. The word genuinely asks for both. Infinitely many components of bounded dimension do not count, and neither does an infinite-dimensional presentation.

**Evidence.** Theorems and convention. Schlessinger, *Functors of Artin rings* (1968), and Artin, *Versal deformations and algebraic stacks* (1974), for T_x and versal families, Ebin, *The manifold of Riemannian metrics* (1970), for the slices of the action of diffeomorphisms, and Beauville and Laszlo, [Conformal blocks and generalized theta functions](https://arxiv.org/abs/alg-geom/9309003) (1994), for lattices. Condition (b) and the use of the word genuinely are conventions of this record.

**Loss.** The word infinite hides which condition holds, the topology of T_x and the stages of an ind-object.

**Check.** The lattices (1+εf)k[ε][[z]] for f ∈ z⁻¹k[z⁻¹] are pairwise different, so T_x is infinite-dimensional for lattices in k((z)), while over a field the only lattices are zᵐk[[z]]. In rank two the lattices spanned by e₁ and e₂ + (a₁z⁻¹+…+a_Nz⁻ᴺ)e₁ have N parameters. On the affine line in characteristic 0 the change from d + f dx to d + f dx + εh dx is removed by the gauge 1+εg with g′ = −h, so T_x = 0. Two connections d + f dx and d + h dx are isomorphic only if f = h, because the units of k[x] are constants.
