# T16–T30 · Structures, symmetries and arithmetic bases

[Matrix](COVERAGE_MATRIX.md) · [Review rules](ONTOLOGY.md) · [Manuscript, master families](SpaceIsThePlace.tex) · Draft, 2026-12-19

Each T-ID indexes an overlapping family. The chosen model fixes the scope of the primary MSC2020 code and any secondary codes. A model can use only the invertible maps. The dimension refers to that model. A comparison is limited to its stated hypotheses. For the language notes, G uses test objects, T uses tensor reconstruction, Cn uses observables and Sch uses categorical coefficients. “Open” means unassessed here. Examples are local to their family, with no automatic approval or propagation of codes to other records.

## T16

**Conformal geometry** · MSC2020 53C18

| Principle | Working scope |
|---|---|
| Structure | Smooth positive-definite conformal classes with conformal diffeomorphisms |
| Symmetry | Conformal group of the chosen class |
| Dimension | Real n≥2 |
| Classification | Metrics differing by a smooth positive factor represent one class on a fixed base |
| Realization | The class of a metric from T13 forgets length scale but keeps angles |

**G** Tangent planes test angles. **T** Conformal frames admit weighted representations. **Cn** A metric representative fixes a volume density. **Sch** Coefficient comparison open.

## T17

**Complex geometry** · MSC2020 32Q99 32C15

| Principle | Working scope |
|---|---|
| Structure | Complex manifolds and holomorphic maps |
| Symmetry | Biholomorphisms |
| Dimension | Complex n, underlying real 2n |
| Classification | Biholomorphism respects holomorphic charts in both directions |
| Realization | Forgetting complex charts gives T08. E02 is an example |

**G** Holomorphic polydisc probes. **T** Holomorphic frames yield tensor bundles. **Cn** Global holomorphic functions are constant on connected compact examples. **Sch** Structure sheaf records local holomorphic functions.

## T18

**Symplectic geometry** · MSC2020 53D05

| Principle | Working scope |
|---|---|
| Structure | Manifolds with closed nondegenerate two-form and symplectomorphisms |
| Symmetry | Symplectic diffeomorphism group |
| Dimension | Real 2n by nondegeneracy |
| Classification | Darboux coordinates give a local normal form, global equivalence requires matching the form |
| Realization | Inverse bivector gives a nondegenerate T20 structure with consistent sign convention |

**G** Surface pullbacks test the form. **T** Symplectic frames give associated bundles. **Cn** Quantization requires further choices. **Sch** Sheaf quantization comparison open.

## T19

**Contact geometry** · MSC2020 53D10

| Principle | Working scope |
|---|---|
| Structure | Cooriented hyperplane fields locally ker α with α∧(dα)ⁿ nowhere zero, coorientation-preserving contactomorphisms |
| Symmetry | Pullback changes a defining form by a positive factor |
| Dimension | Real 2n+1, distribution rank 2n |
| Classification | Same cooriented field iff global defining forms differ by a smooth positive factor |
| Realization | A chosen α yields symplectization with form d(eᵗα) on ℝ×M |

**G** Curves test tangency. **T** No fiber functor selected. **Cn** Reeb dynamics depend on α. **Sch** Microlocal coefficients open.

## T20

**Poisson geometry** · MSC2020 53D17

| Principle | Working scope |
|---|---|
| Structure | Manifolds with Lie bracket on smooth functions satisfying Leibniz, maps preserving brackets by pullback |
| Symmetry | Poisson diffeomorphisms |
| Dimension | Leaf dimension equals even bivector rank at a point, possibly varying |
| Classification | Poisson isomorphism preserves the entire bracket |
| Realization | Symplectic leaves give T18. Zero bracket gives point leaves |

**G** Pairs of functions test the bracket. **T** No tensor category fixed. **Cn** A formal star product exists for every bracket. A quantization by operators requires extra structure. **Sch** Brackets restrict to open sets.

## T21

**Generalized and exceptional geometry** · MSC2020 53D18 53C15

| Principle | Working scope |
|---|---|
| Structure | Untwisted generalized complex structures on TM ⊕ T*M with orthogonal square root of −1 and involutive +i eigenbundle |
| Symmetry | Diffeomorphisms and closed two-form transforms acting on structures |
| Dimension | Real base 2n, real bundle rank 4n |
| Classification | Compare up to these transformations. Exceptional extensions need a separate bundle and group |
| Realization | Complex and symplectic structures give two examples, see Gualtieri, Generalized Complex Geometry |

**G** Test involutivity on local sections. **T** Spinor description uses additional representation data. **Cn** Operator reconstruction open. **Sch** Local eigenbundles glue by descent.

## T22

**Special holonomy geometry** · MSC2020 53C29 53C10

| Principle | Working scope |
|---|---|
| Structure | Riemannian manifolds with parallel defining tensors and tensor-preserving isometries |
| Symmetry | Holonomy lies in the stabilizer, equality needs proof |
| Dimension | G₂ case 7, Spin(7) case 8, see H01–H04 |
| Classification | Classify the chosen reduction and connection up to compatible isometry |
| Realization | Forgetting the parallel form yields T13. Flat tori have trivial holonomy |

**G** Parallel transport around loops tests holonomy. **T** Invariant tensors constrain the holonomy representation. **Cn** Dirac data need spin choices, which a G₂ or Spin(7) reduction fixes. **Sch** Coefficient comparison open.

## T23

**Lie and homogeneous geometry** · MSC2020 22F30 22E15

| Principle | Working scope |
|---|---|
| Structure | For fixed Lie group G use spaces G/H for closed Lie subgroups and smooth equivariant maps |
| Symmetry | G acts by translation, equivariant automorphisms given by normalizer modulo H |
| Dimension | Real dim G−dim H |
| Classification | Equivariant isomorphism iff stabilizers are conjugate |
| Realization | Orbit map identifies the quotient with its transitive model |

**G** A map out of G/H corresponds to an H-fixed point. **T** An H-representation gives an associated homogeneous bundle. **Cn** Functions on G/H carry the translation action. **Sch** Equivariant descent uses the action groupoid.

## T24

**Convex and integral geometry** · MSC2020 52A20 53C65

| Principle | Working scope |
|---|---|
| Structure | Nonempty compact convex bodies in ℝⁿ with Euclidean congruences |
| Symmetry | Stabilizers inside the Euclidean group |
| Dimension | Affine hull dimension, n for bodies with interior |
| Classification | Support functions determine embedded compact convex sets by intersection of supporting half-spaces |
| Realization | Projection volumes and integral valuations extract coarser data |

**G** Linear functionals test support. **T** No fiber functor selected. **Cn** Support functions are scalar observables. **Sch** Sheaf comparison open.

## T25

**Stratified and singular geometry** · MSC2020 58A35 32S60

| Principle | Working scope |
|---|---|
| Structure | Whitney stratified subsets of smooth manifolds with stratum-preserving ambient diffeomorphisms |
| Symmetry | Automorphisms preserve frontier incidence |
| Dimension | Record each real stratum dimension, e.g. crossing axes have 1 and 0 |
| Classification | Frontier poset alone misses link topology |
| Realization | Send strata to their frontier order in T02 |

**G** Local transverse slices probe links. **T** Local systems on strata see monodromy. **Cn** Operator model open. **Sch** Constructible sheaves encode gluing across strata.

## T26

**Algebraic geometry** · MSC2020 14A15

| Principle | Working scope |
|---|---|
| Structure | Schemes over a fixed base S with S-morphisms |
| Symmetry | S-automorphisms |
| Dimension | Krull dimension and fiber dimensions recorded separately |
| Classification | Functor on test S-schemes determines the scheme by Yoneda |
| Realization | On affines ring maps reverse direction. Underlying topology loses nilpotents |

**G** Dual numbers detect tangent directions. **T** Tensor reconstruction needs hypotheses on sheaves and functors. **Cn** Complex points require a base map. **Sch** Quasi-coherent complexes supply coefficients.

## T27

**Arithmetic geometry** · MSC2020 14G40 14G25

| Principle | Working scope |
|---|---|
| Structure | Finite type schemes over Spec ℤ with base-preserving maps. Integral models of ℚ-schemes are taken flat |
| Symmetry | Automorphisms over ℤ |
| Dimension | For E03 total Krull 2, generic fiber 1 |
| Classification | Compare integral models over the base, retaining special fibers |
| Realization | Base change to ℚ forgets the fibers over all primes, good or bad. Reduction modulo p gives a different functor |

**G** ℤp-points test integral lifting. **T** Galois actions on cohomology give representation data. **Cn** Adelic observables need a specified construction. **Sch** Étale coefficients distinguish generic and special fibers.

## T28

**Analytic geometry** · MSC2020 32C15 32A10

| Principle | Working scope |
|---|---|
| Structure | Hausdorff complex analytic spaces locally cut out by holomorphic ideals, with analytic morphisms |
| Symmetry | Analytic automorphisms |
| Dimension | Local complex dimension given by the local analytic ring |
| Classification | Isomorphism uses the structure sheaf including nilpotents |
| Realization | Complex analytification of separated finite type ℂ-schemes maps T26 here. Analytic rings in T35 need separate data |

**G** Analytic test spaces can carry nilpotents. **T** Tensor reconstruction open. **Cn** Global functions can fail to distinguish points. **Sch** Analytic sheaves glue on open covers.

## T29

**Non-Archimedean geometry** · MSC2020 14G22 12J25

| Principle | Working scope |
|---|---|
| Structure | Rigid affinoids over complete nontrivially non-Archimedean K with analytic maps |
| Symmetry | Bounded K-algebra automorphisms act contravariantly |
| Dimension | Krull dimension of the affinoid algebra |
| Classification | Affinoids correspond contravariantly to their affinoid algebras |
| Realization | The closed unit disc has algebra K⟨T⟩. Berkovich and adic points require distinct conventions |

**G** Extension-field points probe bounded evaluations. **T** Fiber functors need coefficients. **Cn** Normed K-algebras require different analysis from complex C*-algebras. **Sch** Admissible covers define sheaf descent.

## T30

**Tropical and characteristic-one geometry** · MSC2020 14T10 15A80

| Principle | Working scope |
|---|---|
| Structure | Min-plus tropical hypersurfaces, using integral affine coordinate changes |
| Symmetry | Integral affine stabilizer of the weighted complex |
| Dimension | For min(0,x,y) the corner locus has polyhedral dimension 1 |
| Classification | Compare embedded complexes with multiplicities. Different polynomials can share a locus |
| Realization | Valuation of torus coordinates forgets units, with closure for tropicalization. Characteristic-one sites remain separate |

**G** A tie for the minimum tests membership in the hypersurface. **T** Tensor comparison open. **Cn** Idempotent addition differs from complex operator addition. **Sch** Polyhedral sheaves require a chosen topology.
