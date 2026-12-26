# Q08 · Strings, gravity and holography

[Coverage](COVERAGE_MATRIX.md#physics-theories-and-structures) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Keep three operations distinct. Compactification changes the effective spacetime description. A conformal boundary associates lower-dimensional conformal data to a bulk. A proposed duality compares theories and requires a dictionary for observables.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## PH16

**String theory — Worldsheet, target spaces, moduli of curves** · Q08-016 · MSC2020 81T30 14H10

Closed perturbative string with Euclidean worldsheet · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32) · [T42](FAMILIES_31_45.md#t42)

**Range.** In general a perturbative background is a two-dimensional conformal field theory on the worldsheet whose central charges cancel those of the ghosts. The bosonic string needs c = 26 for left-movers and right-movers. Types IIA and IIB need N = 1 supersymmetry with c = 15 on both sides, with Ramond ground states of opposite chirality for IIA and equal chirality for IIB. Heterotic strings need c = 26 on one side and N = 1 with c = 15 on the other. In flat ten-dimensional space with supersymmetry 16 of the 26 come from a lattice, E₈⊕E₈ or D₁₆⁺. Type I is IIB with unoriented and open strings. D-branes are boundary conditions that preserve conformal symmetry and, if present, N = 1. Isomorphic theories are one background, also for different targets as in [PH31](CLASSIFIERS_08_CORRESPONDENCES.md#ph31). A worldsheet with h handles, b boundary circles and m crosscaps has the weight g_s^(2h−2+b+m) apart from insertions. The sum over h diverges for the bosonic string. Beyond it definitions are only proposed, as in [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33). The table takes closed strings.

| Principle | Physics review |
|---|---|
| Structure | Use maps from a Riemann surface Σ to a target Y |
| Symmetry | Divide by worldsheet diffeomorphisms and Weyl symmetry where anomaly cancellation permits |
| Dimension | Σ has two real dimensions, a critical flat superstring target ten |
| Classification | For genus g ≥ 2 unmarked smooth curves have moduli dimension 3g−3 over ℂ. [MD07](OBJECTS_17_CURVES.md#md07) has these stacks and defines stable curves with marked points |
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

**Scope.** Framework. This row describes the input geometry to homological mirror symmetry. The Fukaya category of a compact symplectic manifold has as objects closed Lagrangians with spin structure and local system whose counts of holomorphic discs are unobstructed. For 2c₁ = 0 they also have to carry a grading, and the morphisms are graded by ℤ. Otherwise the morphisms are graded by ℤ/2, the disc count of an object may be a multiple λ of the unit, and each λ has a category of its own. Morphisms are Floer complexes over the Novikov field, whose elements are the formal sums Σ zᵢT^(rᵢ) with zᵢ in ℂ and real rᵢ → ∞. Counts of holomorphic polygons, each weighted by T^a for its area a and by the holonomy along its boundary, give the A∞ operations. The split-closed derived category adds cones and direct summands. Exact Lagrangians in an exact manifold bound no nonconstant holomorphic discs and need no Novikov field (Seidel). The A-branes of physics also include coisotropic submanifolds of larger dimension with a suitable curved line bundle, which this category leaves out. On a surface there are none.

**Loss.** The support alone forgets the local system.

**Check.** On a fixed circle rank-one holonomies +1 and −1 give distinct local systems.

## PH18

**M-theory — 11-dimensional Lorentzian geometry, higher gauge fields** · Q08-018 · MSC2020 83E50 81T33

Low-energy eleven-dimensional supergravity · [T14](FAMILIES_01_15.md#t14) · [T34](FAMILIES_31_45.md#t34) · [T08](FAMILIES_01_15.md#t08)

**Range.** M-theory is the name of an expected quantum theory in eleven dimensions. No definition is known. What is defined is its low-energy limit, supergravity with metric, gravitino and C-field. In a gauge with G = dC the bosonic action is (1/2κ²) ∫ (R⋆1−½G∧⋆G−⅙C∧G∧G), the C-field satisfies d⋆G+½G∧G = 0, and there are 32 real supercharges. Membranes carry the charge ∫ (⋆G+½C∧G) over a surrounding S⁷ and five-branes the charge ∫ G over a surrounding S⁴. The low-energy theories on such branes are conformal theories in dimensions three and six, see [PH32](CLASSIFIERS_08_CORRESPONDENCES.md#ph32) and [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33). If spacetime has a boundary, each component of it, of dimension ten, carries gauge fields of E₈ (Hořava and Witten). Proposals for the full theory are the matrix model of [PH38](CLASSIFIERS_08_GRAVITY.md#ph38) and, for anti-de Sitter asymptotics, the boundary theories of [PH33](CLASSIFIERS_08_CORRESPONDENCES.md#ph33). The reductions of the Dimension row are defined in [SX74](SUPPLEMENTAL_05_RELATIONS.md#sx74). The table keeps the supergravity limit.

| Principle | Physics review |
|---|---|
| Structure | Use a Lorentzian metric, a gravitino and locally a three-form potential with four-form field strength |
| Symmetry | Higher gauge transformations glue local potentials |
| Dimension | Circle reduction leaves ten dimensions, compactification on seven internal dimensions leaves four |
| Classification | Use shifted degree-four differential cohomology for the C-field on a spin background |
| Realization | Circle reduction connects to type IIA in the appropriate regime |

**G** Keep higher transition data. **T** Spinors constrain supersymmetry. **Cn** A potential is not a quantum state. **Sch** Higher gerbe data can retain holonomy.

**Scope.** Model. On a spin background the flux quantization includes the gravitational shift λ/2 with λ = p₁/2. Use units with flux G₄/(2π). Cheeger and Simons describe differential cohomology of degree k by characters h of smooth (k−1)-cycles with values in ℝ/ℤ such that h(∂c) = ∫_c F modulo ℤ for a closed form F, the curvature. F has integral periods, so for a U(1) gauge field it is the field strength divided by 2π. Each h has an integral class with real image that of F, and F = 0 leaves the flat characters H^(k−1)(M;ℝ/ℤ). Degree two classifies circle bundles with connection, degree three gerbes with connection, such as the B-field, and degree four 2-gerbes with connection, see [ST26](OBJECTS_15_GERBES.md#st26). Type IIA is the closed superstring whose two ten-dimensional supersymmetries have opposite chirality. Reduction on a circle of radius R gives it with g_s = R/√α′ and the massless bosonic fields g, B, Φ, C₁ and C₃. The membrane wrapped on the circle is the string, and the D-branes have an even number p of spatial dimensions.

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

**Range.** In general a discrete model replaces the manifold by combinatorial data and adds a weight or a dynamics. Four kinds are in use. (a) Causal sets, the partial orders of the table, where for all x and y only finitely many z satisfy x ≤ z ≤ y. Points sprinkled at random with constant density into a globally hyperbolic spacetime give examples. For large n almost all orders on n points have three levels (Kleitman and Rothschild) and approximate no manifold, so a dynamics has to suppress them. (b) Triangulated manifolds with edge lengths, the calculus of Regge. (c) Dynamical triangulations, where all edges are equal and the triangulation varies. (d) Spin networks, graphs with representations of a compact group, as a basis of quantum states. The paragraphs Triangulations and Spin networks define (b) to (d). Sameness is an order isomorphism in (a), a simplicial isomorphism that keeps lengths in (b) and (c), and an isomorphism of labeled graphs in (d). No quantum dynamics on them is proved to have general relativity in dimension four as a limit. The table keeps (a).

| Principle | Physics review |
|---|---|
| Structure | Use a locally finite partial order |
| Symmetry | Relabelings transport the causal order, automorphisms preserve it |
| Dimension | Counting elements measures volume only with a density convention |
| Classification | Classify up to order isomorphism |
| Realization | Interval counts probe causal structure |

**G** Test finite suborders. **T** No tensor functor specified. **Cn** Quantum dynamics needs a separate rule. **Sch** Order ideals retain incidence.

**Scope.** Proposal. A continuum approximation requires extra conditions and a specified scale.

**Triangulations.** Take a triangulated closed n-manifold, n ≥ 2, and a length for every edge such that each n-simplex is isometric to a simplex in ℝⁿ. An (n−2)-simplex h has the deficit angle δ_h = 2π minus the sum of the dihedral angles at h. Regge’s action −(1/8πG) Σ_h δ_h vol(h) takes the place of −(1/16πG) ∫R in Riemannian signature. For n = 2 the sum Σ_h δ_h is 2πχ. By Schläfli’s identity the variation of the angles drops out, so the field equations are Σ_h δ_h ∂vol(h)/∂l_e = 0 for every edge e, for n = 3 simply δ_e = 0. For fine triangulations of a smooth Riemannian manifold with simplices of bounded shape the curvature measures converge (Cheeger, Müller and Schrader). In a dynamical triangulation all edges have one length, the action depends only on the numbers of n-simplices and (n−2)-simplices, and one sums exp(−S) over triangulations. Causal versions use Minkowskian simplices with timelike edges and a fixed slicing by time.

**Spin networks.** Let K be a compact Lie group, for gravity SU(2), and Γ a finite oriented graph with edge set E and vertex set V. A spin network assigns an irreducible representation to each edge and to each vertex an equivariant map from the tensor product of the incoming representations to that of the outgoing ones. With orthonormal choices of these maps and normalization the networks form an orthonormal basis of L²(Kᴱ/Kⱽ), the functions of connections on Γ up to gauge transformations (Baez). In loop quantum gravity Γ is embedded in a three-manifold, and two embedded networks are identified if a diffeomorphism carries one to the other. The operator for the area of a surface that crosses edges with spins jₑ away from the vertices has the eigenvalue 8πγG Σ √(jₑ(jₑ+1)) with a parameter γ > 0 (Rovelli and Smolin). The dynamics is a further constraint or a spin foam as in [PH40](CLASSIFIERS_08_GRAVITY.md#ph40), and no choice is established.

**Loss.** Cardinality alone forgets causal relations.

**Check.** A three-element chain and antichain have the same size but three versus zero strict comparable pairs.

## PH39

**Quantum gravity — Model-dependent noncommutative, discrete and categorical geometries** · Q08-019 · MSC2020 83C65 58B34

Spectral geometry as candidate gravitational data · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

**Range.** In general three kinds of noncommutative models are in use. (a) A spectral triple (𝒜,H,D) as in [OS05](OBJECTS_20_SPECTRAL.md#os05) with an action that depends on the spectrum of D. [NQ28](OBJECTS_19_DEFORMATIONS.md#nq28) says when such a triple is a noncommutative manifold. (b) Finite or fuzzy geometries: 𝒜 and H are finite-dimensional and fixed, and a measure on the space of allowed operators D takes the place of an integral over metrics. (c) Coordinates of spacetime with nontrivial commutators, such as [x^μ,x^ν] = iθ^μν in [NQ07](OBJECTS_19_DEFORMATIONS.md#nq07), on whose algebra fields are defined. In (a) and (b) two geometries are the same if a unitary map carries algebra, D and all further data over, in (c) if an isomorphism of the algebras respects the coordinates or a given symmetry. The paragraph Models after Scope defines the actions and names the standard examples. All three supply candidates for the kinematics of gravity. None is known to give a quantum theory with general relativity in dimension four as its limit. The table takes (a) without an action.

| Principle | Physics review |
|---|---|
| Structure | Choose a represented algebra and a self-adjoint Dirac-type operator with compact resolvent and bounded commutators on the chosen algebra |
| Symmetry | Unitary equivalence preserves represented data |
| Dimension | Spectral growth requires its own convention |
| Classification | A spectral triple supplies kinematics |
| Realization | The commutator seminorm can determine distances |

**G** Probe states. **T** Extra real structure requires axioms. **Cn** Retain the representation and D. **Sch** No quantization follows from the category alone.

**Scope.** Framework. The example tests spectral distance without asserting a complete quantum gravity theory.

**Models.** (a) The spectral action is Tr f(D/Λ) for a positive even function f that decreases fast enough and a scale Λ. For the Dirac operator of a closed spin manifold of dimension four its expansion for large Λ begins with terms of order Λ⁴, Λ² and Λ⁰. The first is a multiple of the volume and the second a negative multiple of ∫R, as in the Einstein–Hilbert action in Riemannian signature. Products with finite triples add gauge fields and a Higgs field (Chamseddine and Connes). This is a classical action. (b) For fixed 𝒜, H, grading and real structure of finite dimension the operators D that satisfy the axioms form a finite-dimensional real vector space, and Barrett and Glaser study the measures exp(−S(D))dD on it with S(D) = g₂Tr D²+g₄Tr D⁴. The fuzzy sphere is an example of 𝒜: the matrix algebra M_N(ℂ) generated by the three operators of the irreducible representation of SU(2) of dimension N, with a Laplace operator that has the eigenvalues l(l+1) for l < N (Madore). (c) Doplicher, Fredenhagen and Roberts take commutators [x^μ,x^ν] = iQ^μν that commute with all coordinates and whose joint spectrum is invariant under the Lorentz group. In κ-Minkowski space [x⁰,xʲ] = (i/κ)xʲ and [xʲ,xᵏ] = 0 with a deformed Poincaré symmetry (Majid and Ruegg).

**Loss.** Eigenvalues alone omit the algebra action.

**Check.** For diagonal ℂ² on ℂ² with D swapping the coordinates the commutator norm is the absolute difference of the two entries. The two pure states have distance one.

## PH40

**Quantum gravity — Model-dependent noncommutative, discrete and categorical geometries** · Q08-019 · MSC2020 57K16 81T45

Three-dimensional Turaev–Viro state sums · [T07](FAMILIES_01_15.md#t07) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general a state sum in dimension n labels the simplices of a triangulated closed oriented n-manifold by objects and morphisms of a category, multiplies local weights and sums over the labelings. By a theorem of Pachner two triangulations of a closed piecewise linear manifold are related by finitely many local moves, so a sum that these moves preserve is an invariant of the manifold. With boundaries it gives a topological theory as in [PH14](CLASSIFIERS_08_QUANTUM.md#ph14). For n = 3 the category is spherical fusion, as in the table. For n = 4 ribbon fusion categories give the sums of Crane and Yetter and spherical fusion 2-categories those of Douglas and Reutter. Spin foam models of gravity use similar labels with weights that Pachner moves do not preserve. Their value depends on the triangulation, and no limit is established. State sums are the same if the theories are isomorphic. Different categories can give one theory: vector spaces graded by a finite group G and representations of G do. The paragraph Dimension four after Scope says more. The table takes n = 3.

| Principle | Physics review |
|---|---|
| Structure | Use a spherical fusion category over ℂ with the usual nonzero normalization |
| Symmetry | Pachner moves preserve normalized invariants |
| Dimension | Three refers to the dimension of oriented bordisms |
| Classification | Label edges using simple objects |
| Realization | A triangulation presents a topological amplitude |

**G** Vary triangulations. **T** Fusion data govern gluing. **Cn** Finite sums supply amplitudes. **Sch** Keep associators and duals.

**Scope.** Theorem. State-sum invariance in this setting supplies a topological model. Its interpretation as gravity requires separate input.

**Dimension four.** In the sum of Crane and Yetter simple objects label the triangles and morphisms the tetrahedra of an oriented triangulated four-manifold W, and each 4-simplex contributes a number built from the associativity and the braiding. If the ribbon category is modular, the invariant depends only on the signature and the Euler characteristic of W (Crane, Kauffman and Yetter). The sum of Douglas and Reutter is defined for every spherical fusion 2-category. Spin foams are such sums for representations of Spin(4) or SL₂(ℂ). Ooguri’s sum for a compact group has no restriction on the labels, describes a theory of flat connections and in general diverges. The models of Barrett and Crane and of Engle, Livine, Pereira and Rovelli restrict the labels so that the data at a 4-simplex describe its geometry. Their boundary states are spin networks as in [PH19](CLASSIFIERS_08_GRAVITY.md#ph19).

**Loss.** Topological invariance alone gives no four-dimensional local gravitational modes.

**Check.** For finite-dimensional vector spaces there is one simple label of dimension one, so the normalized closed invariant is one.

## PH20

**Holography — Bulk geometry, boundary theories, operator algebras** · Q08-020 · MSC2020 83E05 81T35

Asymptotically AdS geometry and boundary observables · [T14](FAMILIES_01_15.md#t14) · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Physics review |
|---|---|
| Structure | Use a conformal completion as in [J08](OBJECTS_07_BOUNDARIES.md#j08), also called a conformal compactification, and specify boundary conditions |
| Symmetry | Changing defining function rescales the boundary metric |
| Dimension | The AdS factor has dimension d+1 and its conformal boundary d |
| Classification | Retain the conformal class and distinguish the choice of state |
| Realization | A proposed dictionary assigns bulk data to boundary observables |

**G** Vary boundary sources. **T** Symmetry constrains correlators. **Cn** Von Neumann algebras of boundary observables require a representation. **Sch** Keep the boundary map separate from duality.

**Scope.** Model. The conformal boundary is geometric. The AdS/CFT comparison in PH33 is a further claim. The holographic principle of ’t Hooft and Susskind bounds the entropy of an isolated, stable system inside a sphere of area A by A/4G_N, so that a theory on the sphere could describe it. For arbitrary spatial regions the bound fails, and in Bousso’s covariant form light sheets of the surface replace the region. The bulk is the gravitating spacetime, with its horizons and interior, the boundary theory a quantum field theory without gravity on its conformal boundary. For AdS itself this theory is conformal, and other asymptotics can break conformal symmetry.

**Loss.** Boundary conformal structure alone need not determine the bulk state.

**Check.** Replacing defining function z by exp(f)z rescales the induced boundary metric by exp(2f).

### Sources and related records

[Worldsheet and target dimensions](CLASSIFIERS_04_PHYSICS.md) · [M-theory flux shift](https://arxiv.org/abs/hep-th/9609122) · Diaconescu, Freed and Moore, [The M-theory 3-form and E8 gauge theory](https://arxiv.org/abs/hep-th/0312069) · [BFSS](https://arxiv.org/abs/hep-th/9610043) · Bombelli et al., *Space-Time as a Causal Set* · Polchinski, *String Theory* · Fukaya, Oh, Ohta and Ono, *Lagrangian Intersection Floer Theory* · Seidel, *Fukaya Categories and Picard–Lefschetz Theory* · Sheridan, [On the Fukaya category of a Fano hypersurface in projective space](https://arxiv.org/abs/1306.4143) · Cheeger and Simons, *Differential characters and geometric invariants* (1985) · Brylinski, *Loop Spaces, Characteristic Classes and Geometric Quantization* (1993) · Brylinski and McLaughlin, *The geometry of degree-four characteristic classes and of line bundles on loop spaces I* (1994) · ’t Hooft, [Dimensional reduction in quantum gravity](https://arxiv.org/abs/gr-qc/9310026) · Susskind, [The world as a hologram](https://arxiv.org/abs/hep-th/9409089) · Bousso, [The holographic principle](https://arxiv.org/abs/hep-th/0203101) · Turaev and Viro, *State sum invariants of 3-manifolds and quantum 6j-symbols* · Barrett and Westbury, [Invariants of Piecewise-Linear 3-Manifolds](https://arxiv.org/abs/hep-th/9311155) · Polishchuk and Zaslow, [Categorical mirror symmetry: the elliptic curve](https://arxiv.org/abs/math/9801119) · [AdS/CFT proposal](https://arxiv.org/abs/hep-th/9711200) · Gross, Harvey, Martinec and Rohm, *Heterotic string* (1985) · Polchinski, [Dirichlet branes and Ramond–Ramond charges](https://arxiv.org/abs/hep-th/9510017) (1995) · Gross and Periwal, *String perturbation theory diverges* (1988) · Cremmer, Julia and Scherk, *Supergravity theory in eleven dimensions* (1978) · Hořava and Witten, [Heterotic and type I string dynamics from eleven dimensions](https://arxiv.org/abs/hep-th/9510209) (1996) and [Eleven-dimensional supergravity on a manifold with boundary](https://arxiv.org/abs/hep-th/9603142) (1996) · Aharony, Bergman, Jafferis and Maldacena, [N=6 superconformal Chern–Simons-matter theories, M2-branes and their gravity duals](https://arxiv.org/abs/0806.1218) (2008) · Surya, [The causal set approach to quantum gravity](https://arxiv.org/abs/1903.11544) (2019) · Kleitman and Rothschild, *Asymptotic enumeration of partial orders on a finite set* (1975) · Regge, *General relativity without coordinates* (1961) · Cheeger, Müller and Schrader, *On the curvature of piecewise flat spaces* (1984) · Ambjørn, Görlich, Jurkiewicz and Loll, [Nonperturbative quantum gravity](https://arxiv.org/abs/1203.3591) (2012) · Baez, [Spin network states in gauge theory](https://arxiv.org/abs/gr-qc/9411007) (1996) · Rovelli and Smolin, [Discreteness of area and volume in quantum gravity](https://arxiv.org/abs/gr-qc/9411005) (1995) · Chamseddine and Connes, [The spectral action principle](https://arxiv.org/abs/hep-th/9606001) (1997) · Barrett, [Matrix geometries and fuzzy spaces as finite spectral triples](https://arxiv.org/abs/1502.05383) (2015) · Barrett and Glaser, [Monte Carlo simulations of random non-commutative geometries](https://arxiv.org/abs/1510.01377) (2016) · Madore, *The fuzzy sphere* (1992) · Doplicher, Fredenhagen and Roberts, [The quantum structure of spacetime at the Planck scale and quantum fields](https://arxiv.org/abs/hep-th/0303037) (1995) · Majid and Ruegg, [Bicrossproduct structure of κ-Poincaré group and non-commutative geometry](https://arxiv.org/abs/hep-th/9405107) (1994) · Pachner, *P.L. homeomorphic manifolds are equivalent by elementary shellings* (1991) · Crane and Yetter, [A categorical construction of 4D topological quantum field theories](https://arxiv.org/abs/hep-th/9301062) (1993) · Crane, Kauffman and Yetter, [State-sum invariants of 4-manifolds](https://arxiv.org/abs/hep-th/9409167) (1997) · Douglas and Reutter, [Fusion 2-categories and a state-sum invariant for 4-manifolds](https://arxiv.org/abs/1812.11933) (2018) · Ooguri, [Topological lattice models in four dimensions](https://arxiv.org/abs/hep-th/9205090) (1992) · Barrett and Crane, [Relativistic spin networks and quantum gravity](https://arxiv.org/abs/gr-qc/9709028) (1998) · Engle, Livine, Pereira and Rovelli, [LQG vertex with finite Immirzi parameter](https://arxiv.org/abs/0711.0146) (2008).
