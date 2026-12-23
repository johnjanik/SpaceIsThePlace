# J01–J02 and J12–J13 · Affine and projective spaces and atlases

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

J-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## J01

**Affine and projective spaces** · O07-001 · MSC2020 51N10 51A15

Real affine space · [T15](FAMILIES_01_15.md#t15)

| Principle | Model under review |
|---|---|
| Structure | A nonempty torsor for a finite-dimensional real vector space V. Maps preserve affine combinations |
| Symmetry | After choosing an origin the automorphism group is V ⋊ GL(V) |
| Dimension | Real dimension n=dim V |
| Classification | Dimension determines the standard real affine model up to affine isomorphism |
| Realization | Choose coordinates and send x to [x:1] in J12. The omitted hyperplane parametrizes directions |

**G** An affine map is fixed by its values on an affine frame. **T** Differences of points transform by the linear part. **Cn** Affine coordinate functions separate points. A C₀ completion alone omits affine structure. **Sch** Local affine functions define a sheaf.

**Check.** Changing the origin translates all position vectors equally. Their differences stay fixed. The midpoint (x+y)/2 remains well-defined without an origin.

## J12

**Affine and projective spaces** · O07-001 · MSC2020 51A05 51N15

Real projective space · [T15](FAMILIES_01_15.md#t15)

| Principle | Model under review |
|---|---|
| Structure | Lines through zero in a real vector space of dimension n+1. Use projective isomorphisms induced by invertible linear maps |
| Symmetry | PGL(n+1,ℝ), since scalar matrices act trivially |
| Dimension | Real dimension n |
| Classification | The dimension fixes the real projective model. Marking a hyperplane reduces its symmetry to the affine group |
| Realization | Delete the marked hyperplane to obtain J01. A projective transformation moving it changes the affine chart |

**G** A map from a smooth test manifold into projective space specifies a line subbundle of the trivial rank n+1 bundle. **T** Linear representations descend through PGL only when scalars act trivially. **Cn** Functions on real projective space correspond to even continuous functions on the unit sphere. **Sch** The tautological line glues over standard charts.

**Check.** In ℝP² the affine lines y=0 and y=1 have closures Y=0 and Y=Z. They intersect at [1:0:0] on the removed line Z=0.

## J02

**affine and projective manifolds** · O07-002 · MSC2020 53B05 53A15

Flat real affine manifolds · [T15](FAMILIES_01_15.md#t15) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Smooth n-manifolds with charts into ℝⁿ and locally affine transition maps. Use affine diffeomorphisms |
| Symmetry | Automorphisms preserve the flat torsion-free connection |
| Dimension | Real n |
| Classification | Equivalent to a flat torsion-free linear connection on the tangent bundle. Compare by connection-preserving diffeomorphism |
| Realization | J01 embeds in J12 and affine changes extend projectively, giving J13 |

**G** Local affine coordinates have parallel coordinate frames. **T** Linear holonomy acts on tangent tensors and forgets translation holonomy. **Cn** Smooth functions alone need not recover the connection. **Sch** Local parallel vector fields form a local system.

**Check.** On ℝⁿ/ℤⁿ, deck transformations translate by lattice vectors. Linear holonomy is trivial while affine holonomy records the translations.

## J13

**affine and projective manifolds** · O07-002 · MSC2020 53A20 53B10

Flat real projective manifolds · [T15](FAMILIES_01_15.md#t15) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Atlases into ℝPⁿ with changes locally in PGL(n+1,ℝ). Arrows are projective diffeomorphisms. Curved projective connections remain a separate generalization |
| Symmetry | Automorphisms preserve the projective atlas |
| Dimension | Real n |
| Classification | On a connected marked manifold retain the developing local diffeomorphism from its universal cover and the equivariant holonomy representation, modulo simultaneous model change. Holonomy alone omits the developing image |
| Realization | A holonomy-invariant hyperplane avoided by the developing image yields an affine reduction by taking its complement |

**G** Local projective lines test the unparametrized straight paths. **T** A projective holonomy representation needs a lift to give linear holonomy on the original vector space. **Cn** Continuous functions omit the chart group. **Sch** Projective transition functions give locally constant descent data.

**Check.** Take ℝPⁿ itself with the identity atlas, n ≥ 1. Its developing image is all of projective space, so no projective hyperplane can be deleted globally while retaining this atlas. The local affine charts therefore do not give the reduction above.

**Evidence.** See Goldman, *Geometric Structures on Manifolds*, on affine and projective models, developing maps and holonomy. The atlas conventions here concern real locally homogeneous structures. Compare [J03](OBJECTS_07_CONFORMAL.md#j03) for the curved Cartan framework and [L22](OBJECTS_04_BUNDLES.md#l22) for connections.
