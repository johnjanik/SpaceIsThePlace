# Real and complex analytic spaces and Stein geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Z-IDs distinguish models of O13 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## Z01

**Real and complex analytic spaces** · O13-001 · MSC2020 32C05 32C07

Reduced real analytic subsets with their function sheaves · [T28](FAMILIES_16_30.md#t28) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Locally take common zeros of finitely many convergent real power series and restrict real analytic functions, quotienting by functions vanishing on the set. |
| Symmetry | Analytic automorphisms preserve smooth and singular loci. |
| Dimension | Use local real dimension, the maximum dimension of nearby smooth strata. Tangent dimension can be larger. |
| Classification | Compare real analytic locally ringed spaces. This convention discards nilpotent thickenings. |
| Realization | Smooth charts recover real analytic manifolds. Singular charts allow branches. |

**G** Test by real analytic maps satisfying the local equations. **T** A local system with a fiber functor detects monodromy on a connected stratum. **Cn** Continuous real-valued functions retain topology but omit convergence of power series. **Sch** The sheaf of analytic functions records which local sections glue across strata.

**Check.** The germ xy = 0 in ℝ² has two branches of dimension one and a two-dimensional tangent space at the origin. The analytic function restricted to either axis must take the same value there.

## Z13

**Real and complex analytic spaces** · O13-001 · MSC2020 32C15 32B05

Complex analytic spaces allowing nilpotents · [T28](FAMILIES_16_30.md#t28) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Hausdorff space glued from closed analytic subspaces of open domains in complex Euclidean space, with structure sheaf locally a quotient by a coherent ideal. |
| Symmetry | Biholomorphisms preserve the structure sheaf including nilpotents. |
| Dimension | Local complex dimension is the Krull dimension of the analytic local ring. A smooth complex d-fold has real dimension 2d. |
| Classification | Compare analytic locally ringed spaces with holomorphic maps. |
| Realization | Analytification sends separated finite-type complex schemes to analytic spaces. Maps from an analytic space S to Xᵃⁿ are the maps S → X of locally ringed spaces over ℂ. This makes it a functor, and the points of Xᵃⁿ are X(ℂ). In general a realization is a functor from one kind of geometry, or from motives, to another geometry or to a coefficient category. A Weil cohomology is one on the Chow motives of [MA03](OBJECTS_22_MOTIVES.md#ma03). |

**G** Tests by nonreduced spaces can distinguish maps agreeing on all classical points. **T** Local systems on the reduced space miss nilpotent directions. **Cn** Functions on the underlying Hausdorff point set lose infinitesimal structure. **Sch** Coherent modules retain the local algebra and its nilpotent ideal.

**Check.** The germ defined by z² = 0 has one point, dimension zero and a one-dimensional tangent space. A map from the analytic dual numbers can send z to any complex multiple of ε with ε² = 0.

## Z02

**Stein spaces** · O13-002 · MSC2020 32E10 32C35

Reduced second-countable Stein spaces · [T28](FAMILIES_16_30.md#t28) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Use holomorphic convexity and separation of points by global holomorphic functions on a reduced complex space. |
| Symmetry | Biholomorphisms transport holomorphic hulls of compact sets. |
| Dimension | Complex dimension varies across examples. Coherent cohomology vanishes in all positive degrees regardless of this dimension. |
| Classification | Steinness is a property. Cartan A gives generation of coherent stalks by global sections and B gives higher cohomology vanishing. |
| Realization | Closed analytic subspaces of complex affine space are Stein. |

**G** Holomorphic maps to the complex line recover global holomorphic functions. **T** Tensor categories of local systems alone cannot distinguish the disc from the complex plane. **Cn** Continuous functions vanishing at infinity on these two homeomorphic spaces yield isomorphic C*-algebras. **Sch** Global sections are exact on coherent sheaves by theorem B.

**Check.** The unit disc and ℂ are both simply connected Stein curves. Liouville’s theorem rules out a biholomorphism since its inverse in one direction would be a bounded nonconstant entire function.

**References.** Krantz and Parks, *A Primer of Real Analytic Functions*, Grauert and Remmert, *Theory of Stein Spaces*, and Serre, *Géométrie algébrique et géométrie analytique*. The real model uses the vanishing ideal. The complex model retains the chosen ideal.
