# Q08 · Strings, gravity and holography

[Coverage](COVERAGE_MATRIX.md#physics-theories-and-structures) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Keep three operations distinct. Compactification changes the effective spacetime description. A conformal boundary associates lower-dimensional conformal data to a bulk. A proposed duality compares theories and requires a dictionary for observables.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## PH16

**String theory — Worldsheet, target spaces, moduli of curves** · Q08-016 · MSC2020 81T30 14H10

Closed perturbative string with Euclidean worldsheet · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32) · [T42](FAMILIES_31_45.md#t42)

| Principle | Physics review |
|---|---|
| Structure | Use maps from a Riemann surface Σ to a target Y |
| Symmetry | Divide by worldsheet diffeomorphisms and Weyl symmetry where anomaly cancellation permits |
| Dimension | Σ has two real dimensions, a critical flat superstring target ten |
| Classification | For genus g ≥ 2 unmarked smooth curves have moduli dimension 3g−3 over ℂ |
| Realization | Worldsheet fields include the map and additional theory-dependent fields |

**G** Vary curves and maps. **T** Tensor sectors depend on the theory. **Cn** States require quantization. **Sch** Keep spin data when required.

**Scope.** Model. Critical dimension assumes the specified worldsheet matter and ghosts. The worldsheet is the surface that the string sweeps out, here after continuation to Euclidean signature. The perturbative amplitude of n closed strings sums over the genus g with weight g_s^(2g−2+n) and for 2g−2+n > 0 integrates over the moduli of stable curves with n marked points, genus zero and one included. Open strings need surfaces with boundary, unoriented strings nonorientable ones, superstrings super Riemann surfaces. A target carries a metric G, a B-field, locally a two-form B with H = dB, and a dilaton Φ, for type II strings also Ramond–Ramond fields. Where the Ramond–Ramond fields vanish, conformal invariance asks at leading order for R_{ij} + 2∇ᵢ∇ⱼΦ = ¼HᵢₖₗHⱼᵏˡ, together with equations for B and Φ. Ramond–Ramond flux adds a source, as on AdS₅ × S⁵ in [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33).

**Loss.** Curve moduli forget the map to Y.

**Check.** A genus-two constant map still chooses a target point independently of the three complex curve parameters.

## PH17

**Mirror symmetry — Symplectic and algebraic geometry, Fukaya categories** · Q08-017 · MSC2020 53D37 18G70

A-model branes in an elliptic mirror example · [T18](FAMILIES_16_30.md#t18) · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Use graded Lagrangians with local systems and suitable Floer data |
| Symmetry | Hamiltonian isotopy gives equivalent objects in the appropriate setting |
| Dimension | A Lagrangian circle has half the real dimension of the torus |
| Classification | Fukaya morphisms retain intersection information |
| Realization | Compare coherent sheaves in PH30 |

**G** Vary branes. **T** Products count polygons. **Cn** No universal Hilbert norm follows. **Sch** Retain higher compositions.

**Scope.** Framework. This row describes the input geometry to homological mirror symmetry. The Fukaya category of a compact symplectic manifold has as objects closed Lagrangians with spin structure and local system whose counts of holomorphic discs are unobstructed. For 2c₁ = 0 they also have to carry a grading, and the morphisms are graded by ℤ. Otherwise the morphisms are graded by ℤ/2, the disc count of an object may be a multiple λ of the unit, and each λ has a category of its own. Morphisms are Floer complexes over a Novikov field, and counts of holomorphic polygons give the A∞ operations. The split-closed derived category adds cones and direct summands. Exact Lagrangians in an exact manifold bound no nonconstant holomorphic discs and need no Novikov field (Seidel). The A-branes of physics also include coisotropic submanifolds of larger dimension with a suitable curved line bundle, which this category leaves out. On a surface there are none.

**Loss.** The support alone forgets the local system.

**Check.** On a fixed circle rank-one holonomies +1 and −1 give distinct local systems.

## PH18

**M-theory — 11-dimensional Lorentzian geometry, higher gauge fields** · Q08-018 · MSC2020 83E50 81T33

Low-energy eleven-dimensional supergravity · [T14](FAMILIES_01_15.md#t14) · [T34](FAMILIES_31_45.md#t34) · [T08](FAMILIES_01_15.md#t08)

| Principle | Physics review |
|---|---|
| Structure | Use a Lorentzian metric, a gravitino and locally a three-form potential with four-form field strength |
| Symmetry | Higher gauge transformations glue local potentials |
| Dimension | Circle reduction leaves ten dimensions, compactification on seven internal dimensions leaves four |
| Classification | Use shifted degree-four differential cohomology for the C-field on a spin background |
| Realization | Circle reduction connects to type IIA in the appropriate regime |

**G** Keep higher transition data. **T** Spinors constrain supersymmetry. **Cn** A potential is not a quantum state. **Sch** Higher gerbe data can retain holonomy.

**Scope.** Model. On a spin background the flux quantization includes the gravitational shift λ/2 with λ = p₁/2. Use units with flux G₄/(2π). Cheeger and Simons describe differential cohomology of degree k by characters h of smooth (k−1)-cycles with values in ℝ/ℤ such that h(∂c) = ∫_c F modulo ℤ for a closed form F, the curvature. F has integral periods, so for a U(1) gauge field it is the field strength divided by 2π. Each h has an integral class with real image that of F, and F = 0 leaves the flat characters H^(k−1)(M;ℝ/ℤ). Degree two classifies circle bundles with connection, degree three gerbes with connection, such as the B-field, and degree four 2-gerbes with connection. Type IIA is the closed superstring whose two ten-dimensional supersymmetries have opposite chirality. Reduction on a circle of radius R gives it with g_s = R/√α′ and the massless bosonic fields g, B, Φ, C₁ and C₃. The membrane wrapped on the circle is the string, and the D-branes have an even number p of spatial dimensions.

**Loss.** A global three-form alone misses nontrivial flux sectors.

**Check.** For a globally defined smooth C₃ the integral of dC₃ on a closed four-cycle vanishes by Stokes.

## PH38

**M-theory — 11-dimensional Lorentzian geometry, higher gauge fields** · Q08-018 · MSC2020 81T32 83E50

BFSS matrix quantum mechanics · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37)

| Principle | Physics review |
|---|---|
| Structure | Use nine Hermitian N by N matrices Xⁱ in time and sixteen fermionic partners. The bosonic energy is ½ Σ Tr (Ẋⁱ)² − ½ Σ Tr [Xⁱ,Xʲ]² over i < j, up to scale |
| Symmetry | Unitary conjugation is gauge redundancy |
| Dimension | Matrix size N is distinct from the single time dimension |
| Classification | Commuting tuples admit simultaneous diagonalization |
| Realization | The proposal concerns a large-N regime |

**G** Vary matrix tuples. **T** Adjoint actions organize fields. **Cn** Quantize matrix degrees of freedom. **Sch** Retain gauge stabilizers.

**Scope.** Conjecture. The BFSS large-N identification with M-theory requires the specified limit and kinematics. The limit is N → ∞ with the radius R of the longitudinal circle and the momentum N/R both growing without bound, in the infinite momentum frame. It differs from the ’t Hooft limit of [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33), which fixes g²N.

**Loss.** Eigenvalues omit off-diagonal fluctuations.

**Check.** For two diagonal entries the permutation matrix interchanges the two nine-component positions without changing the gauge class.

## PH19

**Quantum gravity — Model-dependent noncommutative, discrete and categorical geometries** · Q08-019 · MSC2020 83C45 06A06

Causal set approach · [T02](FAMILIES_01_15.md#t02) · [T03](FAMILIES_01_15.md#t03)

| Principle | Physics review |
|---|---|
| Structure | Use a locally finite partial order |
| Symmetry | Relabelings transport the causal order, automorphisms preserve it |
| Dimension | Counting elements measures volume only with a density convention |
| Classification | Classify up to order isomorphism |
| Realization | Interval counts probe causal structure |

**G** Test finite suborders. **T** No tensor functor specified. **Cn** Quantum dynamics needs a separate rule. **Sch** Order ideals retain incidence.

**Scope.** Proposal. A continuum approximation requires extra conditions and a specified scale.

**Loss.** Cardinality alone forgets causal relations.

**Check.** A three-element chain and antichain have the same size but three versus zero strict comparable pairs.

## PH39

**Quantum gravity — Model-dependent noncommutative, discrete and categorical geometries** · Q08-019 · MSC2020 83C65 58B34

Spectral geometry as candidate gravitational data · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Physics review |
|---|---|
| Structure | Choose a represented algebra and a self-adjoint Dirac-type operator with compact resolvent and bounded commutators on the chosen algebra |
| Symmetry | Unitary equivalence preserves represented data |
| Dimension | Spectral growth requires its own convention |
| Classification | A spectral triple supplies kinematics |
| Realization | The commutator seminorm can determine distances |

**G** Probe states. **T** Extra real structure requires axioms. **Cn** Retain the representation and D. **Sch** No quantization follows from the category alone.

**Scope.** Framework. The example tests spectral distance without asserting a complete quantum gravity theory.

**Loss.** Eigenvalues alone omit the algebra action.

**Check.** For diagonal ℂ² on ℂ² with D swapping the coordinates the commutator norm is the absolute difference of the two entries. The two pure states have distance one.

## PH40

**Quantum gravity — Model-dependent noncommutative, discrete and categorical geometries** · Q08-019 · MSC2020 57K16 81T45

Three-dimensional Turaev–Viro state sums · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Use a spherical fusion category over ℂ with the usual nonzero normalization |
| Symmetry | Pachner moves preserve normalized invariants |
| Dimension | Three refers to the dimension of oriented bordisms |
| Classification | Label edges using simple objects |
| Realization | A triangulation presents a topological amplitude |

**G** Vary triangulations. **T** Fusion data govern gluing. **Cn** Finite sums supply amplitudes. **Sch** Keep associators and duals.

**Scope.** Theorem. State-sum invariance in this setting supplies a topological model. Its interpretation as gravity requires separate input.

**Loss.** Topological invariance alone gives no four-dimensional local gravitational modes.

**Check.** For finite-dimensional vector spaces there is one simple label of dimension one, so the normalized closed invariant is one.

## PH20

**Holography — Bulk geometry, boundary theories, operator algebras** · Q08-020 · MSC2020 83E05 81T35

Asymptotically AdS geometry and boundary observables · [T14](FAMILIES_01_15.md#t14) · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Physics review |
|---|---|
| Structure | Use a conformal compactification and specify boundary conditions |
| Symmetry | Changing defining function rescales the boundary metric |
| Dimension | The AdS factor has dimension d+1 and its conformal boundary d |
| Classification | Retain the conformal class and distinguish the choice of state |
| Realization | A proposed dictionary assigns bulk data to boundary observables |

**G** Vary boundary sources. **T** Symmetry constrains correlators. **Cn** Von Neumann algebras of boundary observables require a representation. **Sch** Keep the boundary map separate from duality.

**Scope.** Model. The conformal boundary is geometric. The AdS/CFT comparison in PH33 is a further claim. The holographic principle of ’t Hooft and Susskind bounds the entropy of an isolated, stable system inside a sphere of area A by A/4G_N, so that a theory on the sphere could describe it. For arbitrary spatial regions the bound fails, and in Bousso’s covariant form light sheets of the surface replace the region. The bulk is the gravitating spacetime, with its horizons and interior, the boundary theory a quantum field theory without gravity on its conformal boundary. For AdS itself this theory is conformal, and other asymptotics can break conformal symmetry.

**Loss.** Boundary conformal structure alone need not determine the bulk state.

**Check.** Replacing defining function z by exp(f)z rescales the induced boundary metric by exp(2f).

### Sources and related records

[Worldsheet and target dimensions](CLASSIFIERS_04_PHYSICS.md) · [M-theory flux shift](https://arxiv.org/abs/hep-th/9609122) · Diaconescu, Freed and Moore, [The M-theory 3-form and E8 gauge theory](https://arxiv.org/abs/hep-th/0312069) · [BFSS](https://arxiv.org/abs/hep-th/9610043) · Bombelli et al., *Space-Time as a Causal Set* · Polchinski, *String Theory* · Fukaya, Oh, Ohta and Ono, *Lagrangian Intersection Floer Theory* · Seidel, *Fukaya Categories and Picard–Lefschetz Theory* · Sheridan, [On the Fukaya category of a Fano hypersurface in projective space](https://arxiv.org/abs/1306.4143) · Cheeger and Simons, *Differential characters and geometric invariants* (1985) · Brylinski, *Loop Spaces, Characteristic Classes and Geometric Quantization* (1993) · Brylinski and McLaughlin, *The geometry of degree-four characteristic classes and of line bundles on loop spaces I* (1994) · ’t Hooft, [Dimensional reduction in quantum gravity](https://arxiv.org/abs/gr-qc/9310026) · Susskind, [The world as a hologram](https://arxiv.org/abs/hep-th/9409089) · Bousso, [The holographic principle](https://arxiv.org/abs/hep-th/0203101) · Turaev and Viro, *State sum invariants of 3-manifolds and quantum 6j-symbols* · Barrett and Westbury, [Invariants of Piecewise-Linear 3-Manifolds](https://arxiv.org/abs/hep-th/9311155) · Polishchuk and Zaslow, [Categorical mirror symmetry: the elliptic curve](https://arxiv.org/abs/math/9801119) · [AdS/CFT proposal](https://arxiv.org/abs/hep-th/9711200).
