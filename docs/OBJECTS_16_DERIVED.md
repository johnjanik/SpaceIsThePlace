# Derived schemes, stacks, symplectic shifts and coefficients

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DC-IDs distinguish models of O16 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use simplicial commutative algebras over a field k. In characteristic zero one may use commutative differential graded algebras in nonpositive cohomological degrees. Cohomological shift [1] moves degree zero to degree −1. All fiber products in derived constructions are homotopy fiber products.

## DC01

**Derived schemes** · O16-001 · MSC2020 14A30 13D07

Derived scheme · [T34](FAMILIES_31_45.md#t34) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Glue affine spectra of simplicial commutative k-algebras along Zariski opens. Truncation takes the ordinary spectrum of π₀ on each chart. |
| Symmetry | Self-equivalences act on the full structure sheaf including higher homotopy modules. |
| Dimension | Give the Krull dimension of the truncation separately from the virtual rank of a perfect cotangent complex. |
| Classification | Affine equivalence requires equivalence of the representing algebras. The ring π₀ alone can lose intersection data. |
| Realization | The derived fiber product of affines uses the derived tensor product of rings. |

**G** A B-test of Spec A is the mapping space of k-algebras from A to B. **T** Perfect modules have a tensor product. A point gives pullback but does not automatically give a neutral Tannakian category. **Cn** Scalar functions on ordinary points miss the higher Tor groups. **Sch** Modules over the derived tensor product retain the excess intersection.

**Check.** Intersect the origin of the affine line with itself over k[t]. Resolving k by multiplication by t and tensoring with k gives k → k with zero differential in degrees −1,0. Both Tor₁ and Tor₀ are k. The truncation is a point and the virtual dimension is −1. Compare [U03](OBJECTS_12_MODELS.md#u03).

## DC02

**derived stacks** · O16-002 · MSC2020 14A30 18N60

Derived stack on derived affines · [T34](FAMILIES_31_45.md#t34) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | A space-valued functor on derived tests satisfying étale descent. Geometricity and atlas conditions are extra hypotheses. |
| Symmetry | Loops at a test object encode self-equivalences and their higher homotopies. |
| Dimension | Keep stack dimension where defined, cotangent amplitude and truncation level separate. |
| Classification | Compare by natural equivalence on all tests. Restricting to discrete rings sees only the classical test problem. |
| Realization | The derived classifying stack of GL_n classifies rank-n locally free modules on derived affines. |

**G** Evaluate on a split square-zero extension B ⊕ M to study lifts over B. **T** Representations give associated bundles, with the ordinary fiber functor recovered in the classical case. **Cn** A coarse orbit space omits automorphisms and derived deformations. **Sch** A cotangent complex corepresents derivations under the usual representability hypotheses.

**Check.** At the trivial bundle the tangent complex is gl_n[1]. Its degree −1 records infinitesimal automorphisms, giving virtual rank −n². Compare [ST21](OBJECTS_15_ALGEBRAIC.md#st21).

## DC05

**shifted symplectic stacks** · O16-005 · MSC2020 14A30 53D05

n-shifted symplectic derived Artin stack · [T34](FAMILIES_31_45.md#t34) · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | Over characteristic zero use a derived Artin stack locally of finite presentation with a closed two-form of degree n inducing an equivalence T_X → L_X[n]. Closedness includes coherent derived de Rham data. |
| Symmetry | Preserving the form requires compatible homotopies. |
| Dimension | The shift measures cohomological degree. Record it separately from the virtual dimension over the base, the rank of T_X. An odd shift forces this rank to be zero, since T_X and L_X have equal rank and T_X ≃ L_X[n]. |
| Classification | Compare equivalences carrying the chosen closed form to the other one. |
| Realization | A smooth symplectic variety gives the zero-shifted case. A nondegenerate invariant symmetric form on the Lie algebra of a reductive group gives a 2-shifted form on BG. |

**G** A test pulls back the closed form. Its pullback need not remain nondegenerate. **T** A nondegenerate invariant pairing gives an equivariant identification of the adjoint representation with its dual. **Cn** Quantization needs additional choices beyond the shifted form. **Sch** The underlying two-form is a map T_X ⊗ T_X → 𝒪_X[n] in quasi-coherent coefficients and identifies T_X with L_X[n].

**Check.** For GL_n the trace pairing pairs the matrix unit E_ij with E_ji. The tangent gl_n[1] identifies with gl_n dual shifted by one, precisely the cotangent shifted by two. The stack dimension remains −n².

## DC16

**shifted symplectic stacks** · O16-005 · MSC2020 14A30 53D05

Derived critical locus and the classical BV example · [T34](FAMILIES_31_45.md#t34) · [T18](FAMILIES_16_30.md#t18)

| Principle | Model under review |
|---|---|
| Structure | For a regular function f on a smooth characteristic-zero variety M intersect the zero section and the graph of df in the cotangent bundle in the derived sense. |
| Symmetry | Symmetries of the pair (M,f) induce symmetries of the critical locus. |
| Dimension | Virtual dimension zero by the two Lagrangian dimensions. The canonical symplectic shift is −1. |
| Classification | Keep the derived structure and the shifted form. The ordinary critical set omits obstruction groups. |
| Realization | Locally the Koszul complex of the partial derivatives models the structure sheaf. |

**G** A derived test gives a map to M and a homotopy between its two lifts to the cotangent bundle. **T** The Hessian pairs variations with each other and the shifted form pairs them with covectors. This supplies no canonical fiber functor. **Cn** A BV quantization or operator algebra is additional physical input. **Sch** At a critical point the tangent complex is tangent → cotangent in degrees 0,1 with differential the Hessian.

**Check.** On the affine line f=x²/2 gives an invertible Hessian at zero. For f=0 the differential vanishes everywhere. Both virtual dimensions are zero although the classical critical loci have dimensions zero and one.

## DC06

**derived categories** · O16-006 · MSC2020 18G80 13D09

Derived category of modules with its stable enhancement · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | For a commutative ring R localize complexes of R-modules at quasi-isomorphisms. Distinguish the stable ∞-category from its triangulated homotopy category. |
| Symmetry | Exact autoequivalences include shifts. A shift need not preserve the tensor unit. |
| Dimension | Report cohomological degrees and Tor amplitude for the specified object. There is no default floor for the category. |
| Classification | Equivalences in the enhancement induce triangulated equivalences. Recovering coherent functorial data from a triangulated presentation needs justification. |
| Realization | Derived tensor and derived Hom are computed with suitable resolutions. |

**G** Mapping spaces retain homotopies between maps of complexes. **T** Derived tensor is symmetric monoidal. Perfect complexes are dualizable. **Cn** A differential on a complex does not by itself define a self-adjoint operator on a Hilbert space. **Sch** Fibers and cofibers determine exact triangles in the homotopy category.

**Check.** The complex ℤ → ℤ given by multiplication by 2 in degrees −1,0 resolves ℤ/2. Derived tensor with ℤ/2 has two nonzero cohomology groups, while ordinary tensor of the two quotient modules has just the degree-zero term.

**References.** Toën and Vezzosi, *Homotopical Algebraic Geometry II*, and Pantev, Toën, Vaquié and Vezzosi, [Shifted Symplectic Structures](https://arxiv.org/abs/1111.3209), especially the classifying-stack and Lagrangian intersection results. See the [Stacks Project on derived categories](https://stacks.math.columbia.edu/download/derived.pdf) for classical localization.
