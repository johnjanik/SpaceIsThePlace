# G15–G19 · Nil, geodesics and homogeneous geometry

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

G-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. The four perspectives are G for test objects, T for tensor reconstruction, Cn for operator-algebraic data and Sch for categorical coefficients. Comparisons use the hypotheses in each record.

**Shared model for G15 and G19.** Use the real Heisenberg group H on ℝ³ with product (x,y,z)·(a,b,c) = (x+a,y+b,z+c+xb). The left-invariant frame is X=∂ₓ, Y=∂ᵧ+x∂z, Z=∂z. Its only nonzero basic bracket up to sign is [X,Y]=Z. Both models have the ordinary manifold topology.

## G15

**Nil and Heisenberg geometries** · O05-015 · MSC2020 57K35 22E25

Riemannian Nil geometry · [T13](FAMILIES_01_15.md#t13) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Declare X,Y,Z orthonormal everywhere on H. This fixes a standard left-invariant Riemannian model of Thurston Nil |
| Symmetry | Left translations act transitively by isometries |
| Dimension | Real dimension 3 and Hausdorff dimension 3 |
| Classification | Compare by Riemannian isometry. A compact quotient would require a lattice choice |
| Realization | The tensor is dx²+dy²+(dz−x dy)². All tangent directions are admissible |

**G** Vertical segments test the unit central vector. **T** Orthonormal frames have group O(3). **Cn** Riemannian volume gives a natural L² space. **Sch** Ordinary topology alone misses the choice of admissible curves.

**Check.** The central curve t ↦ (0,0,t) has unit speed. Dilations δᵣ(x,y,z)=(rx,ry,r²z) for r positive rescale the X and Y directions by r but Z by r². Thus they are not Riemannian similarities for r ≠ 1.

## G19

**Nil and Heisenberg geometries** · O05-015 · MSC2020 53C17 22E25

Sub-Riemannian Heisenberg geometry · [T10](FAMILIES_01_15.md#t10) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | Use only span(X,Y) with X,Y orthonormal. The distance is the infimum of horizontal lengths |
| Symmetry | Left translations are isometries. The same δᵣ acts by distance similarities of ratio r |
| Dimension | Topological dimension 3, horizontal rank 2, Hausdorff dimension 4 |
| Classification | Compare horizontal isometries. Hausdorff dimension distinguishes this metric from G15 |
| Realization | Horizontal curves obey dz=x dy. A rectangular loop downstairs creates signed vertical displacement equal to its oriented area |

**G** A horizontal square of side a returns above its starting point by a² with positive orientation. **T** Orthonormal horizontal frames have group O(2). **Cn** With Haar measure a nonnegative sub-Laplacian convention is −X²−Y². **Sch** The same open sets as G15 give the same ordinary sheaves.

**Check.** The Jacobian of δᵣ is r⁴. Translating and dilating the unit ball therefore gives Haar mass c r⁴ at every center for a fixed finite positive c. This uniform ball growth gives Hausdorff dimension 4, agreeing with [G14](OBJECTS_05_TENSORS.md#g14).

## G16

**geodesics** · O05-016 · MSC2020 53C22 58E10

Geodesics in two conventions · [T10](FAMILIES_01_15.md#t10) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | Metric segments here are isometric interval embeddings. An affinely parametrized Riemannian geodesic has zero covariant acceleration. Compare under ambient isometries with parameter fixed |
| Symmetry | Isometries preserve both conditions |
| Dimension | One parameter. Image dimension one for a regular arc |
| Classification | Riemannian geodesics are fixed locally by initial point and velocity. A minimizing segment between given endpoints need not be unique |
| Realization | A unit-speed Riemannian geodesic minimizes on sufficiently short subintervals |

**G** Endpoint and initial-value tests ask different questions. **T** Parallel transport requires a connection. **Cn** No spectral reconstruction assumed. **Sch** Coefficients can be pulled back along paths.

**Check.** A full unit-speed great circle of the unit sphere returns to its initial point after length 2π. It solves the geodesic equation but is not an isometric embedding of the full interval.

## G17

**symmetric spaces $G/K$** · O05-017 · MSC2020 53C35 51M10

Connected Riemannian symmetric spaces · [T13](FAMILIES_01_15.md#t13) · [T23](FAMILIES_16_30.md#t23)

| Principle | Model under review |
|---|---|
| Structure | At every point p require a global isometry fixing p with derivative minus identity there. Use Riemannian isometries |
| Symmetry | Transvections act transitively. K denotes a point stabilizer in a chosen transitive Lie group G of isometries |
| Dimension | Real dim G minus dim K |
| Classification | The symmetry condition imposes more than transitivity. Retain the invariant metric, including its scale |
| Realization | Forgetting the symmetric metric leaves G18. The point symmetry reverses geodesics through p |

**G** Geodesic reversal tests the defining symmetry. **T** Isotropy acts orthogonally on tangent vectors. **Cn** Invariant Laplacians commute with isometries. **Sch** Equivariant sheaves depend on the chosen action.

**Check.** Real hyperbolic n-space for n ≥ 2 is SO₀(n,1)/SO(n) with the standard curvature −1 normalization. Multiplying the metric by c² gives curvature −1/c² with the same quotient presentation.

## G18

**homogeneous spaces $G/H$** · O05-018 · MSC2020 22F30 22E15

Smooth homogeneous spaces · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Fix a Lie group G. Objects G/H use closed subgroups H and arrows are smooth G-equivariant maps |
| Symmetry | G acts by left multiplication. Equivariant automorphisms correspond to N_G(H)/H |
| Dimension | Real dim G minus dim H |
| Classification | G-equivariant isomorphism iff stabilizers are conjugate. Changing G changes the comparison |
| Realization | The quotient G → G/H is a principal H-bundle. A G-invariant Riemannian metric requires an H-invariant inner product on the tangent quotient |

**G** The image of eH must be H-fixed and determines an equivariant map. **T** H-representations give associated bundles. **Cn** Left translation acts on functions. **Sch** Descent along G → G/H retains stabilizer data.

**Check.** For the affine group of the line acting transitively on ℝ, the stabilizer of zero contains dilations. No positive-definite inner product at zero is invariant under doubling. This action admits no invariant Riemannian metric.

**Evidence.** Compare Scott, *The Geometries of 3-Manifolds*, §4, [Nil coordinates in Ray-Marching Thurston Geometries](https://arxiv.org/abs/2010.15801), [Heisenberg scaling and dimension](https://arxiv.org/abs/1311.1972), and Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces*, Ch. IV. Central-coordinate conventions differ across references. All calculations here use the displayed product.
