# L07–L12 · Generalized smooth, super and graded structures

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

L-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Comparisons use the hypotheses in each record.

## L07

**diffeological spaces** · O04-007 · MSC2020 58A40 18F20

Diffeological spaces · [T09](FAMILIES_01_15.md#t09)

| Principle | Model under review |
|---|---|
| Structure | Specify plots U → X on Euclidean opens of all dimensions, including constants, closed under smooth precomposition and local gluing. Maps preserve plots |
| Symmetry | Smooth bijections with smooth inverse |
| Dimension | Plot dimension can be arbitrarily large on a fixed space |
| Classification | Isomorphism transports all plots both ways |
| Realization | The final topology of plots is the D-topology. Smooth real functions give an L08 structure |

**G** Plots are the probes. **T** No representation category specified. **Cn** Scalar tests can miss plot data. **Sch** Plots glue as a concrete sheaf on Euclidean opens.

**Check.** On ℝ² take plots locally factoring smoothly through curves. Boman’s theorem gives the usual smooth real functions, yet the identity plot from an open disk cannot factor through a curve because its derivative has rank two.

## L08

**differential spaces** · O04-008 · MSC2020 58A40

Sikorski differential spaces · [T09](FAMILIES_01_15.md#t09)

| Principle | Model under review |
|---|---|
| Structure | A set with a family of real functions containing constants, closed under smooth superposition and localization for the initial topology they define. Maps pull these functions back |
| Symmetry | Bijections preserving the calculus in both directions |
| Dimension | Point derivation dimensions may vary |
| Classification | Isomorphism records the functions and underlying set |
| Realization | Declare a parametrization smooth when every specified function pulls back smoothly. This yields a diffeology |

**G** Real-valued tests determine the allowed parametrizations. **T** No fiber functor fixed. **Cn** Functions form a real algebra, without a preferred C*-norm. **Sch** Localization gives the sheaf of locally defined functions.

**Check.** The standard plane and the curve-generated plane in L07 have identical scalar functions. Passing to functions and then rebuilding plots returns the standard plane. A two-way equivalence needs reflexivity.

## L09

**differentiable spaces** · O04-009 · MSC2020 58A40 18F20

Differentiable spaces in a local C∞-ring convention · [T09](FAMILIES_01_15.md#t09) · [T33](FAMILIES_31_45.md#t33)

**Range.** In general several inequivalent definitions share the name. The first, after Spallek, is in the table: ringed spaces locally modeled on closed subsets of Euclidean opens. Such a space is reduced if the ideal contains every smooth function vanishing on the subset. The second is Chen's: a set X with plots C → X on convex sets C with nonempty interior in any ℝⁿ, containing the constant maps, closed under smooth precomposition and local for open convex covers. Maps preserve plots. The third is Mostow's: a topological space with a sheaf of continuous real functions closed under composition with smooth functions, close to [L08](OBJECTS_04_SMOOTH.md#l08). Its maps pull these functions back. J. W. Smith's version has a stronger closure condition. Sameness is an invertible map. Plots do not separate the point with functions ℝ[x]/(x²) from the ordinary one, and real functions do not separate ℝ/(ℤ+√2ℤ) from a point. The plots of a Chen space on open convex sets generate a diffeology [L07](OBJECTS_04_SMOOTH.md#l07), and two Chen structures on [0,1] can share it. The table keeps the first.

| Principle | Model under review |
|---|---|
| Structure | Use locally ringed spaces locally modeled on closed subsets of Euclidean opens with a quotient smooth structure sheaf by an ideal closed in the C∞ topology and vanishing exactly there. Allow nilpotents. Maps are local C∞-ringed morphisms |
| Symmetry | Automorphisms preserve the full structure sheaf |
| Dimension | Separate support dimension from tangent dimension |
| Classification | Compare local rings and their gluing, including nilpotent ideals |
| Realization | Taking ordinary real values loses infinitesimal functions. Reduced conventions for differentiable spaces also exist |

**G** Dual-number probes detect first-order directions. **T** Tensor reconstruction open. **Cn** Scalar evaluation kills nilpotents. **Sch** Modules over the structure sheaf retain infinitesimal data.

**Check.** At zero the smooth germ quotient by (x²) has basis 1,x by Taylor expansion. Its support is a point with one tangent direction. The quotient by (x) has the same support and zero tangent directions.

## L10

**supermanifolds** · O04-010 · MSC2020 58A50

Real smooth supermanifolds · [T09](FAMILIES_01_15.md#t09)

| Principle | Model under review |
|---|---|
| Structure | Hausdorff second-countable locally ringed spaces with smooth functions tensored locally with an exterior algebra on q odd generators. Maps preserve parity and the smooth structure |
| Symmetry | Superdiffeomorphisms |
| Dimension | Superdimension p even and q odd coordinates |
| Classification | Isomorphism requires the superalgebra sheaf and its gluing |
| Realization | Quotient by the ideal generated by odd functions yields the reduced p-manifold |

**G** Superpoints probe odd coordinates. **T** Super vector spaces use signed symmetry, with no fiber functor specified. **Cn** Ordinary real evaluations vanish on odd elements. **Sch** Graded modules glue over the sheaf.

**Check.** The odd line and the ordinary point each have one ordinary point. Maps from an odd line to itself can scale its odd coordinate by any real number, distinguishing these targets.

## L11

**graded manifolds** · O04-011 · MSC2020 58A50

Nonnegatively graded manifolds · [T09](FAMILIES_01_15.md#t09)

**Range.** In general a graded manifold has finitely many local generators of any nonzero integer degrees next to coordinates of degree zero. It is a Hausdorff second-countable space with a sheaf of ℤ-graded algebras, commutative with the sign rule of the degree, that is locally isomorphic to the functions on a Euclidean open set with such generators. Maps are maps of locally ringed spaces of degree zero, and isomorphisms are the invertible ones. A function of degree k is a sum over the monomials of degree k with smooth coefficients. The sum is finite unless even generators of both signs occur, and then it is a formal power series. Series are needed there: x ↦ x+uv with u of degree 2 and v of degree −2 sends f(x) to its Taylor series in uv. The functions of nonzero degree generate an ideal, and the quotient by it is the sheaf of smooth functions of the body. Some authors let a parity independent of the degree govern the signs. Kostant's graded manifolds are graded by ℤ/2 and are the supermanifolds [L10](OBJECTS_04_SMOOTH.md#l10). The table takes positive degrees.

| Principle | Model under review |
|---|---|
| Structure | Over a manifold as in L03 use local smooth degree-zero functions with finitely many free graded-commutative polynomial generators in positive degrees. Maps preserve degree |
| Symmetry | Degree-preserving automorphisms |
| Dimension | Body dimension and generator count in each degree |
| Classification | Transition maps may mix monomials of the same total degree |
| Realization | Reducing degrees modulo two keeps parity. The result lies in L10 exactly when every generator has odd degree. Over the empty manifold it always does |

**G** Graded probes test homogeneous coordinates. **T** Koszul signs govern tensor products. **Cn** Ordinary scalar points forget positive degrees. **Sch** Graded modules retain all shifts.

**Check.** One degree-two generator t is even and t² can be nonzero. A degree-one generator θ has θ²=0 over ℝ. Counting both as a single new direction omits this distinction.

## L12

**Q-manifolds** · O04-012 · MSC2020 58A50 58A12

NQ-manifolds as a specified Q-manifold class · [T09](FAMILIES_01_15.md#t09) · [T08](FAMILIES_01_15.md#t08)

**Range.** In general a Q-manifold is a supermanifold [L10](OBJECTS_04_SMOOTH.md#l10) with an odd vector field Q such that Q² = ½[Q,Q] = 0. Maps are maps of supermanifolds whose pullback commutes with Q, and isomorphisms are the invertible ones. In the graded version the space is a graded manifold as in the Range of [L11](OBJECTS_04_SMOOTH.md#l11), with generators of any nonzero integer degrees, and Q has degree one. The condition Q² = 0 is an extra demand: with one even coordinate t and one odd coordinate θ the odd field ∂/∂θ + θ ∂/∂t has square ∂/∂t. The prefix N in NQ-manifold means that all degrees are nonnegative. Then Q vanishes at every point of the body, since it sends every function into the ideal of the generators. With generators ξᵢ of degree −1 over coordinates xᵢ and with Qξᵢ = ∂S/∂xᵢ and Qxᵢ = 0, it vanishes only at the critical points of S, as in the local models of [DC16](OBJECTS_16_DERIVED.md#dc16) and [PH15](CLASSIFIERS_08_QUANTUM.md#ph15). In infinite-dimensional topology the word means a manifold modeled on the Hilbert cube, which is unrelated. The table takes NQ-manifolds.

| Principle | Model under review |
|---|---|
| Structure | Equip L11 with a degree-one derivation Q satisfying Q²=0. Pullbacks must commute with Q. More general super Q-manifolds replace degree one by odd parity and keep Q²=0 |
| Symmetry | Graded automorphisms commuting with Q |
| Dimension | Q shifts degree by one independently of body dimension |
| Classification | Use strict Q-isomorphisms. Cohomology alone need not recover Q |
| Realization | For T[1]M functions are differential forms and Q is the exterior derivative |

**G** Q-compatible maps respect differentials. **T** Differential graded tensor data require a coefficient choice. **Cn** A Hilbert adjoint would require analytic data. **Sch** Sheaves of cochain complexes retain the differential.

**Check.** On T[1]ℝ write Qx=θ and Qθ=0. Then Qf=f′θ and Q²f=f″θ²=0. Replacing Q by zero leaves the graded manifold unchanged but enlarges degree-zero cohomology from constants to all smooth functions.

**Evidence.** [Diffeological, Frölicher, and Differential Spaces](https://arxiv.org/abs/1712.04576) treats the plot/function comparison. See Navarro González and Sancho de Salas, *C∞-Differentiable Spaces*, for the local ring approach, and [§2.2 on Q-manifolds](https://arxiv.org/pdf/1809.09899) for the shifted tangent model. On the ringed spaces of L09 see Spallek, *Differenzierbare Räume* (1969). Mostow, *The differentiable space structures of Milnor classifying spaces, simplicial complexes, and geometric realizations* (1979), compares his definition with those of Chen and of J. W. Smith, *The de Rham theorem for general spaces* (1966). For Chen's plots see Baez and Hoffnung, [Convenient Categories of Smooth Spaces](https://arxiv.org/abs/0807.1704), and Stacey, [Comparative Smootheology](https://arxiv.org/abs/0802.2225). For supermanifolds see Kostant, *Graded manifolds, graded Lie theory, and prequantization* (1977), Leites, *Introduction to the theory of supermanifolds* (1980), and Varadarajan, *Supersymmetry for Mathematicians* (2004). For graded manifolds with degrees of both signs see Kotov and Salnikov, [The category of ℤ-graded manifolds](https://arxiv.org/abs/2108.13496), and Vysoký, [Global theory of graded manifolds](https://arxiv.org/abs/2105.02534). For Q-manifolds see Alexandrov, Kontsevich, Schwarz and Zaboronsky, [The Geometry of the Master Equation and Topological Quantum Field Theory](https://arxiv.org/abs/hep-th/9502010). L09 and L11 specify conventions because usage varies.
