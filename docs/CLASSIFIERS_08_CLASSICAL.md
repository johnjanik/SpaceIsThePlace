# Q08 · Classical mechanics, fields and spacetime

[Coverage](COVERAGE_MATRIX.md#physics-theories-and-structures) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Read Q as configuration space. The total space of initial data, the spacetime base and the space of solutions answer different dimension questions. A choice of dynamics is additional to the geometry.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## PH01

**Newtonian mechanics — Configuration spaces, tangent bundles** · Q08-001 · MSC2020 70G10 70H03

Second-order dynamics on a smooth configuration manifold Q · [T08](FAMILIES_01_15.md#t08) · [T41](FAMILIES_31_45.md#t41)

| Principle | Physics review |
|---|---|
| Structure | Use position and velocity in TQ |
| Symmetry | Coordinate changes lift by differentiation |
| Dimension | n coordinates give 2n initial data for unconstrained motion |
| Classification | An autonomous force law defines a second-order vector field |
| Realization | Integral curves project to trajectories |

**G** Vary initial conditions. **T** No tensor reconstruction assumed. **Cn** Observables pull back along a flow. **Sch** Sections encode velocities.

**Scope.** Model. Smooth regular equations give local evolution. Global completeness needs proof.

**Loss.** Projection to Q forgets velocity.

**Check.** On a line initial velocities ±1 at the origin give distinct free trajectories.

## PH02

**Hamiltonian mechanics — Cotangent bundles, symplectic and Poisson manifolds** · Q08-002 · MSC2020 70H05 53D05

Canonical symplectic phase space · [T18](FAMILIES_16_30.md#t18) · [T41](FAMILIES_31_45.md#t41)

| Principle | Physics review |
|---|---|
| Structure | On T*Q use ω = −dθ for the tautological form θ |
| Symmetry | Symplectomorphisms preserve ω |
| Dimension | Real dimension 2n |
| Classification | Solve ι_Xω = dH |
| Realization | Hamiltonian flow preserves ω |

**G** Vary covectors. **T** Cotangent duality uses linear fibers. **Cn** Quantization requires extra choices. **Sch** Track the differential forms.

**Scope.** Model. A hyperregular Lagrangian identifies velocities with momenta by an invertible Legendre map.

**Loss.** A singular fiber derivative may collapse velocities.

**Check.** For L = mv²/2 with m positive, p = mv and H = p²/(2m).

## PH35

**Hamiltonian mechanics — Cotangent bundles, symplectic and Poisson manifolds** · Q08-002 · MSC2020 53D17 70H05

Degenerate Poisson phase space · [T20](FAMILIES_16_30.md#t20) · [T18](FAMILIES_16_30.md#t18)

| Principle | Physics review |
|---|---|
| Structure | Use the Lie–Poisson bracket on the dual of so(3) |
| Symmetry | Coadjoint action preserves leaves |
| Dimension | Ambient dimension three, regular leaves two, origin zero |
| Classification | Casimir levels organize symplectic leaves here |
| Realization | Hamiltonian motion stays on a leaf |

**G** Vary initial angular momentum. **T** Use the adjoint representation. **Cn** A bracket alone gives no operator domain. **Sch** Restrict observables to leaves.

**Scope.** Model. Identify the dual with ℝ³ using the invariant inner product.

**Loss.** One leaf omits other Casimir values.

**Check.** Squared radius has radial gradient and zero Poisson bracket with every function by the cross-product formula.

## PH03

**Classical field theory — Jet bundles, covariant phase spaces** · Q08-003 · MSC2020 70S05 58A20

Real Klein–Gordon field on globally hyperbolic spacetime with compact Cauchy slices · [T08](FAMILIES_01_15.md#t08) · [T42](FAMILIES_31_45.md#t42) · [T18](FAMILIES_16_30.md#t18)

| Principle | Physics review |
|---|---|
| Structure | First jets encode values and derivatives |
| Symmetry | Conserved symplectic current compares slices |
| Dimension | A first jet fiber has d+1 coordinates over a d-dimensional base |
| Classification | Solutions satisfy a second-order equation |
| Realization | Integrate the current over a Cauchy surface |

**G** Vary sections. **T** Use bilinear pairings. **Cn** Quantized observables require a representation. **Sch** Local jets and global sections differ.

**Scope.** Model. For smooth solutions the current is conserved and the slice integral is independent of the Cauchy surface.

**Loss.** One jet cannot specify arbitrary global Cauchy data.

**Check.** The current u∇v−v∇u has divergence u□v−v□u, zero for solutions of the same mass.

## PH04

**Thermodynamics — Contact geometry, convex spaces** · Q08-004 · MSC2020 80A10 53D10

Energy representation at fixed particle number · [T19](FAMILIES_16_30.md#t19) · [T24](FAMILIES_16_30.md#t24)

| Principle | Physics review |
|---|---|
| Structure | Use α = dU−T dS+P dV |
| Symmetry | Contact transformations preserve the contact distribution |
| Dimension | Five ambient coordinates and a two-dimensional equilibrium surface |
| Classification | A smooth generating function U(S,V) gives a Legendrian graph |
| Realization | Convexity expresses a separate stability condition |

**G** Vary equilibrium states. **T** No fiber functor assumed. **Cn** No dynamics follows. **Sch** Restrict forms to the graph.

**Scope.** Model. Set T = ∂SU and P = −∂VU on a smooth branch.

**Loss.** Contact geometry alone supplies no equation of state.

**Check.** Pulling α back gives dU−∂SU dS−∂VU dV = 0.

## PH05

**Statistical mechanics — Probability spaces, Gibbs states, information geometry** · Q08-005 · MSC2020 82B05 82B03

Finite canonical ensemble in units with Boltzmann constant one · [T12](FAMILIES_01_15.md#t12) · [T40](FAMILIES_31_45.md#t40)

| Principle | Physics review |
|---|---|
| Structure | Normalize exp(−βE) by Z |
| Symmetry | Relabeling preserves the ensemble with energies transported |
| Dimension | One temperature parameter for fixed nonconstant energies |
| Classification | Probabilities form an exponential family |
| Realization | Fisher information in β equals energy variance |

**G** Vary β. **T** Independent systems multiply partition functions. **Cn** Diagonal observables give expectations. **Sch** Keep the reference counting measure.

**Scope.** Model. The negative log partition function is concave in β.

**Loss.** Probabilities alone forget a common energy shift.

**Check.** Energies 0 and 1 at β = 0 have equal probability and variance 1/4.

## PH06

**Special relativity — Minkowski spacetime, Lorentz groups** · Q08-006 · MSC2020 83A05 53B30

Minkowski spacetime · [T14](FAMILIES_01_15.md#t14) · [T23](FAMILIES_16_30.md#t23)

| Principle | Physics review |
|---|---|
| Structure | Fix signature (−,+,+,+) and c = 1 |
| Symmetry | Lorentz transformations fix the origin, translations complete Poincaré symmetry |
| Dimension | Four spacetime coordinates and six Lorentz group dimensions |
| Classification | Separate timelike, null and spacelike vectors |
| Realization | Interval measurements use the quadratic form |

**G** Vary inertial frames. **T** Representations encode fields. **Cn** Unitary state actions require additional data. **Sch** Fields are sections.

**Scope.** Model. Proper orthochronous transformations preserve the chosen orientations.

**Loss.** The interval alone does not distinguish future from past.

**Check.** The vector (1,1,0,0) is nonzero and null.

## PH07

**General relativity — Lorentzian manifolds, spin structures** · Q08-007 · MSC2020 83C05 53C27

Oriented time-oriented Lorentzian four-manifold · [T14](FAMILIES_01_15.md#t14) · [T08](FAMILIES_01_15.md#t08)

| Principle | Physics review |
|---|---|
| Structure | Impose Einstein equations with specified matter and cosmological constant |
| Symmetry | Diffeomorphisms transport all fields |
| Dimension | Metric components are field variables over four dimensions |
| Classification | Spin lifts require vanishing second Stiefel–Whitney class |
| Realization | Spin structures support spinor fields |

**G** Vary metrics and lifts. **T** Spinors use a lifted frame representation. **Cn** Dirac operators require domain data. **Sch** Track gluing of local frames.

**Scope.** Model. A spin choice is extra structure for spinorial matter.

**Loss.** Curvature alone can miss global spin choices.

**Check.** Flat ℝ × T³ has eight spin structures since they form a torsor under H¹(T³,ℤ/2).

## PH08

**Electromagnetism — $U(1)$-bundles, connections** · Q08-008 · MSC2020 78A25 53C05

Electromagnetic connection on a principal U(1)-bundle · [T08](FAMILIES_01_15.md#t08) · [T32](FAMILIES_31_45.md#t32)

| Principle | Physics review |
|---|---|
| Structure | Normalize real curvature F to periods in 2πℤ |
| Symmetry | Gauge changes preserve F |
| Dimension | The fiber is a circle over spacetime |
| Classification | Keep gauge classes of connections |
| Realization | Holonomy measures transport along loops |

**G** Use local potentials with transition functions. **T** Charges label characters. **Cn** Wilson loops give observables. **Sch** Differential cohomology retains integral data.

**Scope.** Model. The image of the first Chern class in real cohomology is represented by F/(2π).

**Loss.** Curvature misses flat holonomy.

**Check.** On a circle of period 2π the flat potential a dθ gives phase exp(2πia) in the positive convention.

## PH09

**Yang--Mills — Principal bundles, gauge orbit stacks** · Q08-009 · MSC2020 70S15 53C07

Classical SU(2) gauge theory on a closed Riemannian four-manifold · [T08](FAMILIES_01_15.md#t08) · [T32](FAMILIES_31_45.md#t32) · [T23](FAMILIES_16_30.md#t23)

| Principle | Physics review |
|---|---|
| Structure | Fix a principal bundle and connection A |
| Symmetry | Gauge transformations conjugate curvature |
| Dimension | The connection space is affine and generally infinite-dimensional |
| Classification | Use its quotient groupoid with stabilizers |
| Realization | Critical points satisfy d_A *F_A = 0 |

**G** Test families of connections. **T** Representations give associated bundles. **Cn** Traced holonomies give observables. **Sch** Retain descent for the quotient.

**Scope.** Model. The Yang–Mills equation restricts the configuration stack to solutions.

**Loss.** Orbit sets discard residual symmetries.

**Check.** On the trivial bundle the zero connection is fixed by constant SU(2) transformations.

### Sources and related records

Arnold, *Mathematical Methods of Classical Mechanics* · Lee and Wald, *Local symmetries and constraints* (1990) · Callen, *Thermodynamics and an Introduction to Thermostatistics* · Wald, *General Relativity* · Lawson and Michelsohn, *Spin Geometry* · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions).
