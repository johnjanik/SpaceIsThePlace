# Arithmetic schemes, integral models and Arakelov data

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

U-IDs distinguish models of O12 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions are Krull unless qualified.

## U03

**arithmetic schemes** · O12-003 · MSC2020 14G40 14A15

Arithmetic scheme over Spec ℤ · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Use separated schemes of finite type over ℤ. State flatness, regularity and properness independently. |
| Symmetry | Isomorphisms commute with the structural map. |
| Dimension | For a nonempty integral flat model the total dimension is one plus the generic fiber dimension. Vertical components need a separate calculation. |
| Classification | Use isomorphisms over the base. A generic fiber alone cannot classify models. |
| Realization | Base change to ℚ and to each 𝔽_p gives generic and special fibers. |

**G** Ring-valued points distinguish reduction from extension of scalars. **T** A fiber functor on local systems sees monodromy within its chosen category. **Cn** A complex realization alone discards purely vertical schemes. **Sch** Derived pullback records failure of flatness.

**Check.** Spec 𝔽_p has empty generic fiber. Its derived self-intersection over ℤ has Tor₁ equal to 𝔽_p by the two-term resolution using multiplication by p.

## U01

**Arithmetic curves and surfaces** · O12-001 · MSC2020 14G40 11R04

Arithmetic curve of a number field K · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Take Spec 𝒪_K, finite flat over Spec ℤ, with fraction field K. |
| Symmetry | Field automorphisms permute primes above each rational prime. |
| Dimension | Total dimension one and relative dimension zero. |
| Classification | The normal finite model is obtained by integral closure of ℤ in K. |
| Realization | Localize at a nonzero prime to obtain a discrete valuation ring. |

**G** Ring maps from 𝒪_K to an algebraically closed field mark a prime and an embedding of its residue field. **T** Finite monodromy representations see the quotients of the absolute Galois group unramified at every finite prime. Real places may ramify. **Cn** The adèle ring assembles completions including infinite places. **Sch** Étale sheaves restrict to generic and closed points.

**Check.** In ℤ[i], 5 splits as (2+i)(2−i), 3 stays prime and 2 ramifies. All primes above them have codimension one.

## U17

**Arithmetic curves and surfaces** · O12-001 · MSC2020 14G40 11G30

Regular proper arithmetic surface · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Regular integral proper flat model of a smooth projective geometrically connected curve over a number field, over its ring of integers. |
| Symmetry | Distinguish automorphisms of the model from generic automorphisms that may fail to extend. |
| Dimension | Total dimension two. Fibers have dimension one. |
| Classification | Keep the generic identification when comparing marked models. A birational modification can change a special fiber. |
| Realization | Horizontal divisors dominate the base. Vertical divisors lie over closed points. |

**G** A rational point of the generic curve extends uniquely to a section by properness over the Dedekind base. **T** The generic H¹ realization alone misses exceptional components. **Cn** Complex fibers see the archimedean curves. **Sch** Nearby cycles at a prime compare generic coefficients with the special fiber.

**Check.** On ℙ¹ over ℤ, a section meets a prime fiber once with multiplicity one. In a local coordinate vanishing on the section the quotient by (p,t) is 𝔽_p.

## U02

**arithmetic threefolds** · O12-002 · MSC2020 14G40 14J20

Arithmetic threefold over Spec ℤ · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Integral projective flat model of a geometrically integral smooth projective surface over ℚ. |
| Symmetry | Automorphisms over ℤ act on every fiber. |
| Dimension | Total dimension three, generic dimension two. The smooth complex fiber has real dimension four. |
| Classification | Record the model and its generic surface separately. |
| Realization | The projective plane over ℤ has projective planes as fibers. |

**G** Test the projective plane by rank-one locally free quotients of the trivial rank-three bundle. **T** The generic cohomology representation does not determine the integral model. **Cn** A metric on the complex fiber is an extra choice and determines a scalar Laplacian. **Sch** The projective bundle formula computes the cohomology of each projective-plane fiber.

**Check.** On the affine chart ℤ[x,y], the chain (0) ⊊ (p) ⊊ (p,x) ⊊ (p,x,y) witnesses total dimension three.

## U04

**integral models** · O12-004 · MSC2020 14G40 14D06

Marked integral model · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | A flat separated finite-type scheme over a Dedekind base with a specified isomorphism of its generic fiber to X. Regularity and properness are extra conditions. |
| Symmetry | Model automorphisms respecting the marking are trivial by schematic density and separatedness. |
| Dimension | For an irreducible model with a nonempty closed fiber over the one-dimensional base, total dimension is dim X + 1. Over ℤ dominance gives such a fiber, over a discrete valuation ring it need not. |
| Classification | Compare by marked isomorphism. Also record proper birational morphisms inducing the marked generic identity. |
| Realization | Blow up a closed point in a special fiber. |

**G** The universal property of the blowup tests invertibility of the pulled-back center ideal. **T** Galois representations on generic cohomology agree across these modifications. **Cn** The analytic generic fiber at infinity misses the center. **Sch** The exceptional divisor supports additional coherent sheaves.

**Check.** Blow up ℙ¹ over ℤ at an 𝔽_p-rational point of its p-fiber. The regular proper flat surface retains generic ℙ¹ but the special fiber now has two projective lines meeting transversely.

## U05

**Arakelov varieties** · O12-005 · MSC2020 14G40 11G50

Arakelov model with Hermitian line bundle · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Use a regular projective flat arithmetic variety with smooth generic fiber and a line bundle with smooth conjugation-invariant Hermitian metric on complex points. |
| Symmetry | Require isometries on the metrized bundle. |
| Dimension | Archimedean data add metric information without changing Krull dimension. |
| Classification | Track isometry classes under tensor product in the arithmetic Picard group with the chosen smooth metric convention. |
| Realization | Finite orders of vanishing and archimedean log norms enter the arithmetic degree. |

**G** Pull back along integral sections to metrized lines on the base. **T** Tensor product multiplies norms and adds degrees. This alone gives no neutral fiber functor. **Cn** Spectral operators on complex fibers require further geometric choices. **Sch** Forgetting the metric gives an invertible object in perfect complexes.

**Check.** On Spec ℤ a generator e of a free line has degree −log ‖e‖. Replacing the rational section e by pe adds log p at the finite place and subtracts log p at infinity, leaving the degree unchanged.

**References.** Liu, *Algebraic Geometry and Arithmetic Curves*, chapters 8–10, and Soulé et al., *Lectures on Arakelov Geometry*. The Arakelov entry chooses one metrized line bundle as a concrete example. Other variants use Green currents or more general metrics.
