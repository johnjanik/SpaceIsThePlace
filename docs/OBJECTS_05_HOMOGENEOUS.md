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
| Symmetry | Left translations act transitively by isometries. The full isometry group Nil⋊O(2) and a closed quotient stand in [SX23](SUPPLEMENTAL_08_THREE.md#sx23) |
| Dimension | Real dimension 3 and Hausdorff dimension 3 |
| Classification | Compare by Riemannian isometry. A compact quotient would require a lattice choice |
| Realization | The tensor is dx²+dy²+(dz−x dy)². All tangent directions are admissible |

**G** Vertical segments test the unit central vector. **T** Orthonormal frames have group O(3). **Cn** Riemannian volume gives a natural L² space. **Sch** Ordinary topology alone misses the choice of admissible curves.

**Check.** The central curve t ↦ (0,0,t) has unit speed. Dilations δᵣ(x,y,z)=(rx,ry,r²z) for r positive rescale the X and Y directions by r but Z by r². Thus they are not Riemannian similarities for r ≠ 1.

## G19

**Nil and Heisenberg geometries** · O05-015 · MSC2020 53C17 22E25

Sub-Riemannian Heisenberg geometry · [T10](FAMILIES_01_15.md#t10) · [T23](FAMILIES_16_30.md#t23)

**Range.** In general let V be a real vector space of dimension 2n ≥ 2 with a symplectic form ω. The Heisenberg group is V × ℝ with product (v,s)·(w,t)=(v+w, s+t+ω(v,w)/2). For n=1 the coordinate s=z−xy/2 gives the product above. An inner product on V, moved by left translations, gives a sub-Riemannian metric with horizontal curves ds=ω(v,dv)/2. An inner product on V ⊕ ℝ gives a left-invariant Riemannian metric, as in [G15](OBJECTS_05_HOMOGENEOUS.md#g15). Write ω(v,w)=⟨Jv,w⟩ and let ±iλⱼ be the eigenvalues of J, with λ₁ ≥ … ≥ λₙ > 0. Two of the sub-Riemannian metrics are isometric iff their λ agree up to a common factor. So up to isometry there is one for n=1, and there are infinitely many for n ≥ 2, the standard one having equal λⱼ. An automorphism and a rescaling of s make (0,1) a unit vector orthogonal to V. Then the λⱼ themselves classify the Riemannian metrics. The dimension is 2n+1, the horizontal rank 2n and the Hausdorff dimension 2n+2, but 2n+1 for Riemannian metrics. Arrows are smooth nonexpanding maps. Horizontal frames have group O(2n). The table keeps n=1.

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

**Range.** In general a geodesic is a curve c on an interval that is locally shortest and has constant speed. Every parameter then has a neighborhood on which d(c(s),c(t))=v·abs(s−t) with one v ≥ 0. Where only a connection or an indefinite metric is given, the condition is zero covariant acceleration, and on a Riemannian manifold the two agree. This wide meaning includes closed geodesics and full great circles. A metric segment, also called a minimizing geodesic, is the narrower notion in which the equation holds for all s and t of the interval. Geodesics are the same if an isometry matches them as parametrized curves, or if they differ by t ↦ at+b with a>0. That initial point and velocity determine a geodesic holds for every smooth connection. It fails in metric spaces, where segments branch in a tripod, and for the horizontal curves of [G19](OBJECTS_05_HOMOGENEOUS.md#g19), where curves of different curvature start with the same velocity. The table Settings below gives the condition in each geometry. The principle table keeps segments and Riemannian geodesics.

| Principle | Model under review |
|---|---|
| Structure | Metric segments here are isometric interval embeddings. An affinely parametrized Riemannian geodesic has zero covariant acceleration. Compare under ambient isometries with parameter fixed |
| Symmetry | Isometries preserve both conditions |
| Dimension | One parameter. Image dimension one for a regular arc |
| Classification | Riemannian geodesics are fixed locally by initial point and velocity. A minimizing segment between given endpoints need not be unique |
| Realization | A unit-speed Riemannian geodesic minimizes on sufficiently short subintervals |

**G** Endpoint and initial-value tests ask different questions. **T** Parallel transport requires a connection. **Cn** No spectral reconstruction assumed. **Sch** Coefficients can be pulled back along paths.

**Settings.** Here ċ is the velocity and v ≥ 0 a constant.

| Setting | Condition on c | What holds there |
|---|---|---|
| Metric space | Every parameter has a neighborhood on which d(c(s),c(t))=v·abs(s−t) | A segment satisfies this for all s and t. Two points need not be joined by a geodesic, see [G05](OBJECTS_05_COMPARISON.md#g05). A geodesic space, as in [G03](OBJECTS_05_COMPARISON.md#g03), [G04](OBJECTS_05_COMPARISON.md#g04) and [G06](OBJECTS_05_METRICS.md#g06), is a metric space in which any two points are joined by a segment. The sides of a geodesic triangle, as in [G20](OBJECTS_05_COMPARISON.md#g20), are segments, and a geodesic ray is a curve on [0,∞) that satisfies the equation for all s and t with v=1 |
| Connection ∇ on the tangent bundle | ∇ċ ċ=0 | No length is needed. The torsion of ∇ has no influence |
| Riemannian metric | ∇ċ ċ=0 for the Levi-Civita connection | Equivalent to the condition of the first row |
| Pseudo-Riemannian or Lorentzian metric g | ∇ċ ċ=0 for the Levi-Civita connection | g(ċ,ċ) is constant, so c stays timelike, null or spacelike. Timelike geodesics of a Lorentzian manifold locally maximize proper time. There is no path distance, so the first row does not apply |
| Finsler metric F | F(ċ)=v and c is locally shortest for the forward distance. Equivalently c solves the Euler–Lagrange equation of F²/2 | If F is not reversible, the reversed curve need not be a geodesic |
| Sub-Riemannian metric | c is horizontal of constant speed and locally shortest | The projections of the solutions of Hamilton’s equations for half the squared dual norm, called normal, are geodesics. Some authors keep only these. There are shortest curves of another kind |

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

**Evidence.** Compare Scott, *The Geometries of 3-Manifolds*, §4, [Nil coordinates in Ray-Marching Thurston Geometries](https://arxiv.org/abs/2010.15801), Seuret and Vigneron, [Multifractal analysis of functions on Heisenberg and Carnot groups](https://arxiv.org/abs/1311.1972), for Heisenberg scaling and dimension, and Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces*, Ch. IV. For geodesics see do Carmo, *Riemannian Geometry*, Ch. 3, Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature*, I.1, O’Neill, *Semi-Riemannian Geometry*, Chs. 3 and 5, Bao–Chern–Shen, *An Introduction to Riemann–Finsler Geometry*, Chs. 5 and 6, and Montgomery, *Abnormal minimizers* (1994). For the Heisenberg groups of all dimensions see Capogna, Danielli, Pauls and Tyson, *An Introduction to the Heisenberg Group and the Sub-Riemannian Isoperimetric Problem* (2007), Biggs and Nagy, *A classification of sub-Riemannian structures on the Heisenberg groups* (2013), Vukmirović, *Classification of left-invariant metrics on the Heisenberg group* (2015), Kishimoto, *Geodesics and isometries of Carnot groups* (2003), and Kivioja and Le Donne, *Isometries of nilpotent metric groups* (2017). Central-coordinate conventions differ across references. All calculations here use the displayed product.
