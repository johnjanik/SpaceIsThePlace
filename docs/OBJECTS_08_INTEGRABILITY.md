# N01–N06 and N26 · Complex charts and differential forms

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

N-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## N01

**Almost complex** · O08-001 · MSC2020 32Q60 53C10

Almost complex manifolds · [T08](FAMILIES_01_15.md#t08) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | A smooth endomorphism J of TM with J²=−Id. Maps intertwine J via their derivatives |
| Symmetry | Adapted frames have group GL(m,ℂ) |
| Dimension | Real 2m, complex tangent rank m |
| Classification | Isomorphisms are J-preserving diffeomorphisms. Vanishing of the Nijenhuis tensor of [SG04](CLASSIFIERS_02_COMPATIBILITY.md#sg04) is equivalent to integrability for smooth J |
| Realization | J induces an orientation and a complex splitting of the complexified tangent bundle |

**G** Complex-linear derivatives test maps. **T** Complex frames give associated tensors. **Cn** No preferred Hilbert structure. **Sch** Sections of the (0,1) distribution test involutivity.

**Check.** On ℂ² span the (0,1) directions by ∂/∂z̄₁ and ∂/∂z̄₂ + z̄₁ ∂/∂z₂ near zero. This is complementary to its conjugate there. Their bracket ∂/∂z₂ lies outside the span at zero, obstructing complex charts.

## N02

**complex and real analytic manifolds** · O08-002 · MSC2020 32Q57 32C15

Complex manifolds · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Atlases into ℂᵐ with biholomorphic transitions and holomorphic maps |
| Symmetry | Biholomorphisms |
| Dimension | Complex m and real 2m |
| Classification | Compatible atlases determine the same structure. Equivalently use integrable N01 |
| Realization | Forget to real analytic charts in N26 |

**G** Holomorphic polydisc maps probe charts. **T** Holomorphic frames give tensor bundles. **Cn** Global holomorphic functions may fail to separate points. **Sch** Holomorphic functions glue on opens.

**Check.** On a compact connected example every global holomorphic function is constant by the maximum principle. Local charts still distinguish nearby points.

## N26

**complex and real analytic manifolds** · O08-002 · MSC2020 58A07 32C05

Real analytic manifolds · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Atlases into ℝⁿ with transitions locally given by convergent real power series. Use real analytic maps |
| Symmetry | Analytic diffeomorphisms |
| Dimension | Real n of either parity |
| Classification | Compare analytic structures by analytic maps with analytic inverses |
| Realization | Forget to smooth manifolds. N02 gives even-dimensional examples |

**G** Open balls provide local tests. **T** Analytic frame changes act on tensor bundles. **Cn** Smooth completion can obscure analyticity. **Sch** Use the sheaf of real analytic germs.

**Check.** The function equal to exp(−1/x²) away from zero and zero at zero is smooth with zero Taylor series at zero. It fails to agree with that series on every neighborhood.

## N03

**Riemann surfaces** · O08-003 · MSC2020 30F10 53C18

Connected Riemann surfaces · [T17](FAMILIES_16_30.md#t17) · [T16](FAMILIES_16_30.md#t16)

| Principle | Model under review |
|---|---|
| Structure | Connected complex manifolds from N02 with m=1, and holomorphic maps |
| Symmetry | Biholomorphisms |
| Dimension | Complex 1, real 2 |
| Classification | Equivalent to oriented conformal surfaces under orientation-preserving conformal isomorphisms. Genus alone classifies compact oriented topology |
| Realization | A conformal metric supplies angles and an area form after choosing scale |

**G** Holomorphic disks test complex structure. **T** Differentials are sections of the canonical line. **Cn** Spectral data depend on a metric choice. **Sch** Meromorphic functions form a sheaf.

**Check.** The square and hexagonal lattices give tori of genus one. Their shortest nonzero vectors number four and six respectively. No complex homothety relates the lattices, so the complex tori differ.

## N04

**almost symplectic** · O08-004 · MSC2020 53D15 53C10

Almost symplectic manifolds · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | A smooth nondegenerate two-form ω with form-preserving diffeomorphisms |
| Symmetry | Frame reduction to Sp(2m,ℝ) |
| Dimension | Real 2m |
| Classification | Nonvanishing top wedge ωᵐ tests nondegeneracy. Closedness is an additional condition |
| Realization | Contraction identifies tangent and cotangent bundles |

**G** Pairs of tangent vectors test ω. **T** Symplectic frames induce tensor representations. **Cn** Quantization is unspecified. **Sch** Forms restrict to opens.

**Check.** On ℝ⁴ use ω=dx∧dy+exp(x) dz∧dt. Its square never vanishes, while dω=exp(x) dx∧dz∧dt is nonzero.

## N05

**symplectic** · O08-005 · MSC2020 53D05 53D17

Symplectic manifolds · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | An N04 form with dω=0 and symplectomorphisms |
| Symmetry | Hamiltonian flows preserve ω where defined |
| Dimension | Real 2m |
| Classification | Darboux gives one local model per dimension. Global symplectomorphism can depend on periods |
| Realization | The nondegenerate inverse defines a Poisson structure in N17. See [cotangent bundles](OBJECTS_04_BUNDLES.md#l20) |

**G** Surface integrals measure periods. **T** Compatible linear data reduce frames further to U(m). **Cn** Quantization needs additional input. **Sch** Closedness can be checked locally.

**Check.** Every two-form on a surface is closed by degree. Two positive area forms on the sphere with distinct total areas cannot be related by pullback along a diffeomorphism.

## N06

**contact** · O08-006 · MSC2020 53D10 53D05

Cooriented contact manifolds · [T19](FAMILIES_16_30.md#t19) · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | A field ker α with α∧(dα)ᵐ nowhere zero. Use coorientation-preserving contactomorphisms |
| Symmetry | Positive rescaling preserves the cooriented field |
| Dimension | Real 2m+1, contact rank 2m |
| Classification | Defining forms for the same cooriented field differ by a positive function |
| Realization | Symplectization gives d(exp(t)α) on ℝ × M |

**G** Curves test tangency to the field. **T** The contact planes carry a conformal symplectic structure. **Cn** Reeb dynamics need a chosen form. **Sch** Local defining forms glue up to positive factors. Without a coorientation a contact structure is a field of hyperplanes that is locally the kernel of such a form, glued up to nonzero factors. An example is ker(cos(θ/2)dx + sin(θ/2)dy) on ℝ² × S¹.

**Check.** For α=dz−x dy on ℝ³, dα=−dx∧dy and α∧dα never vanishes. The Reeb vector R, given by α(R)=1 and dα(R,·)=0, is ∂z. Doubling α halves the Reeb vector while leaving the planes unchanged.

**Evidence.** Newlander–Nirenberg, *Complex analytic coordinates in almost complex manifolds* (1957), Forster, *Lectures on Riemann Surfaces*, Cannas da Silva, *Lectures on Symplectic Geometry*, sections on Darboux coordinates and contact geometry, and Geiges, *An Introduction to Contact Topology*, for fields without coorientation. See [N07–N12](OBJECTS_08_HERMITIAN.md) for the compatibility conditions and [N17](OBJECTS_08_POISSON.md#n17) for the inverse construction.
