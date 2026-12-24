# G10–G14 · Smooth metrics and admissible velocities

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

G-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

## G10

**Riemannian** · O05-010 · MSC2020 53C20 53B20

Connected Riemannian manifolds · [T13](FAMILIES_01_15.md#t13) · [T10](FAMILIES_01_15.md#t10)

| Principle | Model under review |
|---|---|
| Structure | Smooth positive-definite inner product on each tangent space varying smoothly. Use Riemannian isometries |
| Symmetry | Orthonormal frames have structure group O(n). Global isometries can be much smaller |
| Dimension | Real dimension n equals Hausdorff dimension for the induced distance |
| Classification | A diffeomorphism preserves the metric iff it identifies inner products under its derivative |
| Realization | Infimum of curve lengths gives G05. On a complete connected manifold minimizing geodesics join every pair |

**G** Velocities test the quadratic form. **T** Orthogonal representations construct associated bundles. **Cn** On a closed manifold the scalar Laplacian depends on the metric. **Sch** Open descent glues local metric tensors.

**Check.** Standard ℝⁿ has distance given by the norm of the difference. Replacing g by c²g for constant c positive multiplies lengths by c and keeps Hausdorff dimension n.

## G11

**pseudo-Riemannian** · O05-011 · MSC2020 53B30 53C50

Indefinite pseudo-Riemannian manifolds · [T14](FAMILIES_01_15.md#t14)

| Principle | Model under review |
|---|---|
| Structure | Smooth nondegenerate symmetric tensor with p positive and q negative directions, both nonzero. Use isometries |
| Symmetry | Adapted frame group O(p,q) |
| Dimension | Real dimension p+q with signature recorded separately |
| Classification | Signature classifies each tangent form over ℝ. Local curvature and global data are still needed |
| Realization | Levi-Civita connection exists. The indefinite tensor does not yield the ordinary path metric of G10 |

**G** Tangent vectors distinguish signs and null directions. **T** Frame representations supply tensor bundles. **Cn** The metric volume density gives functions a positive L² product. On vector fields the form gives only an indefinite pairing. **Sch** Local tensor fields glue over charts.

**Check.** Take orthogonal unit directions of squared lengths +1 and −1. Their sum is nonzero with squared length zero, excluding a norm obtained directly by taking the square root of the absolute quadratic form.

## G12

**Lorentzian** · O05-012 · MSC2020 53C50 53B30

Time-oriented Lorentzian manifolds · [T14](FAMILIES_01_15.md#t14)

| Principle | Model under review |
|---|---|
| Structure | Use signature (d,1), d ≥ 1, and a continuous future cone choice. Maps preserve metric and time orientation |
| Symmetry | Orthochronous Lorentz frame changes. Flat spacetime also has translations |
| Dimension | Real d+1 with one negative direction |
| Classification | Compare by time-orientation-preserving isometry. A spin lift is additional structure |
| Realization | Future time separation is a supremum of proper times over future causal curves, zero if none. It may be infinite without causal hypotheses |

**G** Light cones and timelike curves test causal data. **T** Spinor bundles require an appropriate lift. **Cn** Hyperbolic field operators require more choices than the causal order. **Sch** Sheaf support conditions can use causal futures.

**Check.** In flat Minkowski coordinates g=−dt²+Σ dxᵢ². From (0,0) to (1,0) time separation is 1. In reverse it is zero. This asymmetry matters when linking to G01.

## G13

**Finsler** · O05-013 · MSC2020 53C60 53B40

Finsler manifolds · [T10](FAMILIES_01_15.md#t10) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | Connected smooth manifolds with positive fiber function F away from zero, continuous with F(0)=0, smooth off zero and positively one-homogeneous. The fiber Hessian of F²/2 is positive definite off zero |
| Symmetry | Diffeomorphisms preserving F |
| Dimension | Real n. For reversible F the length metric has Hausdorff dimension n |
| Classification | The Riemannian subclass has F² quadratic on every fiber |
| Realization | Infimum of F-lengths gives a forward distance. Require reversibility F(v)=F(−v) for the ordinary symmetric metric model |

**G** Oriented curves probe F. **T** General tangent norms need no preferred Euclidean frames. **Cn** Lipschitz tests must specify direction in the asymmetric case. **Sch** Local norms patch when they agree on overlaps.

**Check.** On ℝ take F(v)=abs(v)+v/2. Straight segments give distance 3/2 from zero to one and 1/2 in reverse. The extra linear term integrates to half the endpoint displacement.

## G14

**sub-Riemannian manifolds** · O05-014 · MSC2020 53C17 58A30

Equiregular sub-Riemannian manifolds · [T10](FAMILIES_01_15.md#t10) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general a sub-Riemannian structure on a connected smooth manifold M is a smooth vector bundle U with smooth inner products on its fibers and a smooth bundle map f: U → TM such that the fields f∘σ, for smooth sections σ of U, and their iterated brackets span every tangent space. A horizontal vector v=f(u) has the least norm of such u as its length. Arrows are smooth maps that send horizontal curves to horizontal curves without increasing length. Two structures are the same if a diffeomorphism matches the fields f∘σ and the lengths. Many authors ask that f is injective, so that U is a subbundle D. Distances are always finite and give the manifold topology. The sum in the Dimension row needs constant ranks. For span(∂x, ∂y+x²∂z) the ranks are (2,2,3) on the plane x=0 and (2,3) off it, with sums 5 and 4, and the Hausdorff dimension is 4. On the Grushin plane, with fields ∂x and x∂y, the sums are 3 and 2 and the Hausdorff dimension is 2. The group O(d₁) and the flag of subbundles need constant ranks too. The table keeps these and injective f.

| Principle | Model under review |
|---|---|
| Structure | Connected smooth manifold, smooth horizontal distribution D with an inner product and bracket-generating flag of constant ranks dᵢ. Level i uses brackets of length at most i |
| Symmetry | Diffeomorphisms preserving D and its inner product |
| Dimension | Real n, horizontal rank d₁, Hausdorff dimension Σ i(dᵢ−dᵢ₋₁) with d₀=0 |
| Classification | Compare horizontal isometries. Equal growth vectors alone do not classify local geometry |
| Realization | Minimize length in the sense of infimum over absolutely continuous horizontal paths. Bracket generation ensures finite distance |

**G** Horizontal paths test admissible velocities. **T** Orthonormal horizontal frames have group O(d₁). **Cn** A sub-Laplacian requires a volume convention. **Sch** The flag consists of subbundles under equiregularity.

**Check.** For growth (2,3) the new direction appears at bracket length two. Its weight gives 1·2+2·1=4 despite three manifold coordinates. See [G19](OBJECTS_05_HOMOGENEOUS.md#g19).

**Evidence.** See do Carmo, *Riemannian Geometry*, Chs. 2–3 and 7, O’Neill, *Semi-Riemannian Geometry*, Chs. 3 and 14, Bao–Chern–Shen, *An Introduction to Riemann–Finsler Geometry*, Ch. 1, and Mitchell, *On Carnot–Carathéodory metrics* (1985). That bracket-generating fields join any two points of a connected manifold is the theorem of Rashevskii (1938) and Chow, *Über Systeme von linearen partiellen Differentialgleichungen erster Ordnung* (1939). Agrachev, Barilari and Boscain, *A Comprehensive Introduction to Sub-Riemannian Geometry* (2019), Ch. 3, define structures by bundle maps U → TM, and Ghezzi and Jean, [Hausdorff volume in non equiregular sub-Riemannian manifolds](https://arxiv.org/abs/1501.05342), treat ranks that jump. The weighted dimension formula uses equiregularity.
