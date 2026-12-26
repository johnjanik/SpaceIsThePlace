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
| Classification | With a kinetic metric fixed, an autonomous force law defines a second-order vector field on TQ |
| Realization | Integral curves project to trajectories |

**G** Vary initial conditions. **T** No tensor reconstruction assumed. **Cn** Observables pull back along a flow. **Sch** Sections encode velocities.

**Scope.** Model. Smooth regular equations give local evolution. Global completeness needs proof. In an inertial frame N particles obey mᵢẍᵢ = Fᵢ(x,ẋ,t), and Galilean transformations pass to every other inertial frame. A constraint on velocities, as for a rolling body, restricts the motion to a subset of TQ.

**Loss.** Projection to Q forgets velocity.

**Check.** On a line initial velocities ±1 at the origin give distinct free trajectories.

## PH02

**Hamiltonian mechanics — Cotangent bundles, symplectic and Poisson manifolds** · Q08-002 · MSC2020 70H05 53D05

Canonical symplectic phase space · [T18](FAMILIES_16_30.md#t18) · [T41](FAMILIES_31_45.md#t41)

| Principle | Physics review |
|---|---|
| Structure | On T*Q use ω = −dθ for the tautological form θ of [L20](OBJECTS_04_BUNDLES.md#l20), called λ there |
| Symmetry | Symplectomorphisms preserve ω |
| Dimension | Real dimension 2n |
| Classification | Solve ι_Xω = dH |
| Realization | Hamiltonian flow preserves ω |

**G** Vary covectors. **T** Cotangent duality uses linear fibers. **Cn** Quantization requires extra choices. **Sch** Track the differential forms.

**Scope.** Model. A hyperregular Lagrangian identifies velocities with momenta by an invertible Legendre map. On any symplectic or Poisson manifold an observable f evolves by ḟ = {f,H} + ∂f/∂t, also for a Hamiltonian H that depends on time. On a symplectic manifold {f,g} = ω(X_f,X_g).

**Loss.** A singular fiber derivative may collapse velocities.

**Check.** For L = mv²/2 with m positive, p = mv and H = p²/(2m).

## PH35

**Hamiltonian mechanics — Cotangent bundles, symplectic and Poisson manifolds** · Q08-002 · MSC2020 53D17 70H05

Degenerate Poisson phase space · [T20](FAMILIES_16_30.md#t20) · [T18](FAMILIES_16_30.md#t18)

| Principle | Physics review |
|---|---|
| Structure | Use the Lie–Poisson bracket on the dual of so(3) |
| Symmetry | Coadjoint action preserves leaves, which are the orbits of [N21](OBJECTS_08_POISSON.md#n21) |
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

**Scope.** Model. For smooth solutions the current is conserved and the slice integral is independent of the Cauchy surface. In general fields are sections of a fiber bundle E, and the k-jet bundle JᵏE records their Taylor polynomials of order k. A section of it is the jet of a section of E exactly if it pulls the contact forms back to zero. A Lagrangian on JᵏE gives the Euler–Lagrange equations, and each continuous symmetry of its action a conserved Noether current. The covariant phase space is the space of solutions with the closed two-form of Lee and Wald, the integral of the symplectic current over a Cauchy surface that is compact or on which the fields decay fast enough. In gauge theories the form is degenerate along the gauge transformations that are trivial at infinity.

**Loss.** One jet cannot specify arbitrary global Cauchy data.

**Check.** The current u∇v−v∇u has divergence u□v−v□u, zero for solutions of the same mass.

## PH04

**Thermodynamics — Contact geometry, convex spaces** · Q08-004 · MSC2020 80A10 53D10

Energy representation at fixed particle number · [T19](FAMILIES_16_30.md#t19) · [T24](FAMILIES_16_30.md#t24)

**Range.** In general a system with r pairs of conjugate variables has the contact space ℝ²ʳ⁺¹ with α = dU−Σpᵢdqᵢ, and its equilibrium states form a submanifold of dimension r on which α vanishes, called Legendrian. Variable particle number adds the pair (μ,N). The states also form a convex space in the sense of [J16](OBJECTS_07_CONVEX.md#j16). Mixing is its operation, and the entropy S is a concave function on it, S(tx+(1−t)y) ≥ tS(x)+(1−t)S(y) for 0 < t < 1. For the extensive coordinates U, V, N this space is a convex subset of ℝ³ as in [J09](OBJECTS_07_CONVEX.md#j09). The abstract notion is needed when values of S in [−∞,+∞] are mixed as well, since this set with its mixtures lies in no vector space. Where S is smooth and ∂S/∂U > 0, S is locally concave in (U,V) exactly if U is locally convex in (S,V), because the graph is the same surface and the points with smaller S are those with larger U. This is the stability condition of the Realization row. The table takes r = 2.

| Principle | Physics review |
|---|---|
| Structure | Use α = dU−T dS+P dV |
| Symmetry | Contact transformations preserve the contact distribution |
| Dimension | Five ambient coordinates and a two-dimensional equilibrium surface |
| Classification | A smooth generating function U(S,V) gives a Legendrian graph |
| Realization | Convexity expresses a separate stability condition |

**G** Vary equilibrium states. **T** No fiber functor assumed. **Cn** No dynamics follows. **Sch** Restrict forms to the graph.

**Scope.** Model. Set T = ∂U/∂S and P = −∂U/∂V on a smooth branch. Along reversible changes dU = T dS − P dV, the first law with heat T dS and work −P dV. Each particle species whose number N varies adds a term μ dN, with μ its chemical potential. In an isolated system the entropy cannot decrease, which is the second law.

**Loss.** Contact geometry alone supplies no equation of state.

**Check.** Pulling α back gives dU−(∂U/∂S) dS−(∂U/∂V) dV = 0.

## PH05

**Statistical mechanics — Probability spaces, Gibbs states, information geometry** · Q08-005 · MSC2020 82B05 62B11

Finite canonical ensemble in units with Boltzmann constant one · [T12](FAMILIES_01_15.md#t12) · [T40](FAMILIES_31_45.md#t40)

| Principle | Physics review |
|---|---|
| Structure | Normalize exp(−βE) by Z, for β > 0 the law of [I12](OBJECTS_06_STATES.md#i12) |
| Symmetry | Relabeling preserves the ensemble with energies transported |
| Dimension | One temperature parameter for fixed nonconstant energies |
| Classification | Probabilities form an exponential family |
| Realization | Fisher information in β equals energy variance |

**G** Vary β. **T** Independent systems multiply partition functions. **Cn** Diagonal observables give expectations. **Sch** Keep the reference counting measure.

**Scope.** Model. The negative log partition function is concave in β. For a quantum system with trace-class exp(−βH) the Gibbs state is ρ = exp(−βH)/Z. In an infinite classical system a Gibbs measure satisfies the DLR equations: the law in each finite region, conditioned on the configuration outside, is the finite ensemble with that boundary condition. In an infinite quantum system an equilibrium state φ of the C*-algebra of observables satisfies the KMS condition φ(A α(iβ)(B)) = φ(BA) of [I14](OBJECTS_06_STATES.md#i14) for the dynamics α and analytic B. Several equilibrium states at one β mark a phase transition. The microcanonical ensemble fixes the energy in place of β. The grand canonical one lets the particle number N vary with weight exp(−β(E−μN)) for a chemical potential μ. Out of equilibrium the law of a classical system evolves by the Liouville equation, and the Boltzmann equation follows the one-particle density of a dilute gas.

**Loss.** Probabilities return only the products β(Eᵢ−Eⱼ). At a known β ≠ 0 a common energy shift is lost, at β = 0 all energies are.

**Check.** Energies 0 and 1 at β = 0 have equal probability and variance 1/4.

## PH06

**Special relativity — Minkowski spacetime, Lorentz groups** · Q08-006 · MSC2020 83A05 22E43 53B30

Minkowski spacetime · [T14](FAMILIES_01_15.md#t14) · [T23](FAMILIES_16_30.md#t23)

| Principle | Physics review |
|---|---|
| Structure | Fix signature (−,+,+,+) and c = 1 |
| Symmetry | Lorentz transformations fix the origin and form the group O(3,1) of [SG03](CLASSIFIERS_02_FRAMES.md#sg03), translations complete Poincaré symmetry |
| Dimension | Four spacetime coordinates and six Lorentz group dimensions |
| Classification | Separate timelike, null and spacelike vectors |
| Realization | Interval measurements use the quadratic form |

**G** Vary inertial frames. **T** Representations encode fields. **Cn** Unitary state actions require additional data. **Sch** Fields are sections.

**Scope.** Model. Proper orthochronous transformations preserve the chosen orientations. A particle of mass m has a four-momentum p with η(p,p) = −m². Its total is conserved in collisions, and a free particle moves along a straight timelike line, or a null line if m = 0.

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

**Scope.** Model. The manifold is one of [G12](OBJECTS_05_TENSORS.md#g12) with d = 3 and an orientation. A spin structure lifts its bundle of oriented and time-oriented orthonormal frames from SO₀(3,1) to the double cover SL(2,ℂ). These lifts correspond to the spin structures of [CL05](CLASSIFIERS_01_TOPOLOGY.md#cl05) for any Riemannian metric on the same manifold. The choice is extra structure for spinorial matter. The equations are Ric − ½Rg + Λg = 8πG T with c = 1. Freely falling test bodies follow timelike geodesics, and initial data on a three-manifold that satisfy the vacuum constraint equations determine a maximal globally hyperbolic vacuum development up to isometry. In an asymptotically flat spacetime a black hole is the region outside the causal past of future null infinity.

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

**G** Use local potentials with transition functions. **T** Charges label characters. **Cn** Wilson loops give observables. **Sch** Differential cohomology, defined in [PH18](CLASSIFIERS_08_GRAVITY.md#ph18) with curvature F/(2π), retains integral data.

**Scope.** Model. The image of the first Chern class in real cohomology is represented by F/(2π). The field equations are dF = 0 and d⋆F = ⋆J for a current J, up to units and the sign convention of ⋆, and a charge q feels the Lorentz force q(E + v × B).

**Loss.** Curvature misses flat holonomy.

**Check.** On a circle of period 2π the flat potential a dθ gives phase exp(2πia) for the covariant derivative d−iA. The sign of F/(2π) above belongs to the same derivative. With d+iA, the form of [DY20](OBJECTS_21_MAPPINGS.md#dy20) and of the Check of [L22](OBJECTS_04_BUNDLES.md#l22), both signs change.

## PH09

**Yang--Mills — Principal bundles, gauge orbit stacks** · Q08-009 · MSC2020 70S15 53C07

Classical SU(2) gauge theory on a closed Riemannian four-manifold · [T08](FAMILIES_01_15.md#t08) · [T32](FAMILIES_31_45.md#t32) · [T23](FAMILIES_16_30.md#t23)

| Principle | Physics review |
|---|---|
| Structure | Fix a principal bundle and connection A, see [L18](OBJECTS_04_BUNDLES.md#l18) and [L22](OBJECTS_04_BUNDLES.md#l22) |
| Symmetry | Gauge transformations conjugate curvature |
| Dimension | The connection space is affine and generally infinite-dimensional |
| Classification | Use its quotient groupoid with stabilizers |
| Realization | Critical points satisfy d_A *F_A = 0 |

**G** Test families of connections. **T** Representations give associated bundles. **Cn** Traced holonomies give observables. **Sch** Retain descent for the quotient.

**Scope.** Model. The Yang–Mills equation restricts the configuration stack to solutions. The theory has the same form for every compact gauge group with an invariant inner product on its Lie algebra, in every dimension and signature, with matter fields as sections of associated bundles. The gauge orbit stack assigns to a test manifold T the groupoid of G-bundles on T × M with connection along M. For a compact simple group it is an open problem whether the quantum theory on ℝ⁴ exists with a mass gap, and [PH12](CLASSIFIERS_08_QUANTUM.md#ph12) says what is known.

**Loss.** Orbit sets discard residual symmetries.

**Check.** On the trivial bundle the zero connection is fixed by constant SU(2) transformations.

### Sources and related records

Arnold, *Mathematical Methods of Classical Mechanics* · Lee and Wald, *Local symmetries and constraints* (1990) · Callen, *Thermodynamics and an Introduction to Thermostatistics* · Baez, Lynch and Moeller, [Compositional Thermostatics](https://arxiv.org/abs/2111.10315) (2021) · Kobayashi and Nomizu, *Foundations of Differential Geometry*, volume I · Atiyah, Hitchin and Singer, *Self-duality in four-dimensional Riemannian geometry* (1978) · Amari and Nagaoka, *Methods of Information Geometry* · Wald, *General Relativity* · Lawson and Michelsohn, *Spin Geometry* · Marsden and Ratiu, *Introduction to Mechanics and Symmetry* · Bloch, *Nonholonomic Mechanics and Control* · Olver, *Applications of Lie Groups to Differential Equations* · Saunders, *The Geometry of Jet Bundles* (1989) · Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics* · Georgii, *Gibbs Measures and Phase Transitions* · Cercignani, Illner and Pulvirenti, *The Mathematical Theory of Dilute Gases* (1994) · Taylor and Wheeler, *Spacetime Physics* · Jackson, *Classical Electrodynamics* · Freed and Uhlenbeck, *Instantons and Four-Manifolds* · Benini, Schenkel and Schreiber, *The stack of Yang–Mills fields on Lorentzian manifolds* (2018) · Jaffe and Witten, *Quantum Yang–Mills Theory* · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions).
