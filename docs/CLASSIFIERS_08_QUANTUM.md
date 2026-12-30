# Q08 · Quantum states, observables and field theories

[Coverage](COVERAGE_MATRIX.md#physics-theories-and-structures) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

PH12 and PH36 compare two ways of assigning observables to regions. PH13 and PH37 distinguish algebraic chiral fields from analytic nets. Any conversion between the two requires hypotheses on the particular theory.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## PH10

**Quantum mechanics — Hilbert and projective Hilbert spaces, operator algebras** · Q08-010 · MSC2020 81P16 81R15

Finite-dimensional pure states · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Physics review |
|---|---|
| Structure | Take rays of ℂⁿ and observable algebra Mₙ(ℂ) |
| Symmetry | Unitary transformations preserve probabilities |
| Dimension | Projective space has real dimension 2n−2 |
| Classification | A unit vector determines a rank-one projector |
| Realization | Expectations are traces against that projector |

**G** Vary lines. **T** Compose systems by tensor product. **Cn** Use vector states. **Sch** Keep the tautological line.

**Scope.** Model. Quotient normalized vectors by the global phase. In general pure states are rays of a separable Hilbert space with transition probability abs(⟨x,y⟩)² for unit vectors, and mixed states are the density operators of PH11. Observables are self-adjoint operators with their spectral measures, and exp(−itH/ħ) gives the time evolution for a Hamiltonian H. A measurement of A on x gives a value in the Borel set B with probability ⟨x,E(B)x⟩ for the spectral measure E of A. Wigner’s theorem lifts the symmetries of the transition probability to unitary or antiunitary operators.

**Loss.** The projector loses the vector phase but retains relative phases.

**Check.** For n = 2 the ray space is ℂℙ¹, a real two-sphere.

## PH11

**Quantum information — Density-operator spaces, tensor categories** · Q08-011 · MSC2020 81P45 81P47 81P16 18M40

Finite quantum channels · [T40](FAMILIES_31_45.md#t40) · [T12](FAMILIES_01_15.md#t12) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Positive trace-one matrices form a convex state space |
| Symmetry | Unitary conjugation preserves eigenvalues |
| Dimension | Full-rank interior has real dimension n²−1 |
| Classification | Use completely positive trace-preserving maps for channels |
| Realization | Tensor product composes systems in parallel |

**G** Vary density matrices. **T** Keep the monoidal channel category. **Cn** Use matrix algebras. **Sch** Composition preserves trace.

**Scope.** Model. Partial trace restricts to subsystem observables. On a general Hilbert space the states are the positive trace-class operators of trace one, which give the normal states of B(H). A state of a C*-algebra is a positive functional of norm one. A measurement is a family of positive operators Eᵢ that sum to one, with outcome i of probability Tr(ρEᵢ), and −Tr ρ log ρ is the entropy. An error-correcting code is a subspace on which one channel undoes every error of a given set. A monoidal category has a tensor product, a unit and associativity and unit isomorphisms that satisfy the pentagon and triangle identities, and the channels form one. A tensor category over a field is in addition linear with a bilinear tensor product. Etingof, Gelaki, Nikshych and Ostrik also ask that it be locally finite, abelian and rigid with simple unit.

**Loss.** Reduced states forget joint correlations.

**Check.** The Bell vectors (00 ± 11)/√2 in ket notation are orthogonal yet each has both reductions I₂/2.

## PH12

**Quantum field theory — Operator algebra nets, configuration spaces, factorization algebras** · Q08-012 · MSC2020 81T05 46L05

Haag–Kastler observable net on Minkowski space · [T14](FAMILIES_01_15.md#t14) · [T36](FAMILIES_31_45.md#t36)

**Range.** In general five frameworks define quantum field theories, each with its own notion of sameness: (a) nets of operator algebras on a spacetime, as in the table, (b) quantum fields as operator-valued distributions that satisfy the Wightman axioms, (c) Euclidean correlation functions, often the moments of a probability measure on distributions, which gives path integrals a meaning, (d) formal power series in the couplings, renormalized order by order, and the factorization algebras of [PH36](CLASSIFIERS_08_QUANTUM.md#ph36), and (e) functors on categories of bordisms, see [PH14](CLASSIFIERS_08_QUANTUM.md#ph14) and [PH13](CLASSIFIERS_08_QUANTUM.md#ph13). In (a) a map of nets is a family of unital ∗-homomorphisms 𝒜(O) → ℬ(O) that commute with inclusions and symmetries, and an isomorphism if all of them are. The paragraphs Frameworks and Relations define (b) to (d) and say what is known between them. No framework is known to contain all quantum field theories of physics, so a statement has to name its framework. The table takes (a) on Minkowski space with bosonic observables.

| Principle | Physics review |
|---|---|
| Structure | Assign a unital C∗-algebra of observables to each double cone |
| Symmetry | Covariance transports regions and algebras |
| Dimension | Region dimension differs from algebra type |
| Classification | Inclusion induces isotony and spacelike separation imposes commutation |
| Realization | A state yields a GNS representation |

**G** Test nested regions. **T** Sector fusion requires additional assumptions. **Cn** Represent the quasilocal algebra. **Sch** Keep inclusion maps.

**Scope.** Framework. Use a bosonic local net with a chosen state for the representation. A locally covariant theory assigns algebras functorially to globally hyperbolic spacetimes and their causal embeddings. These are isometric, keep orientation and time orientation, and their image contains every causal curve between two of its points. With fermions the algebras are ℤ/2-graded and odd elements anticommute at spacelike separation.

**Frameworks.** (b) The Wightman axioms ask for a Hilbert space H with a unitary representation of the universal cover of the Poincaré group whose energy–momentum spectrum lies in the closed forward cone, an invariant unit vector Ω, unique up to phase, and fields φ(f). These are operators on a common dense domain that contains Ω and is mapped to itself. They depend linearly on the test function f, with tempered distributions as matrix elements, transform covariantly, and commute or anticommute if the supports are spacelike separated. The polynomials in the fields applied to Ω span a dense subspace. Two theories are the same if a unitary map carries representation, Ω and fields over, equivalently if all correlation functions ⟨Ω,φ(f₁)…φ(f_n)Ω⟩ agree. (c) The Osterwalder–Schrader axioms require of Euclidean correlation functions invariance under Euclidean motions, symmetry, reflection positivity, decay of correlations and a bound on their growth. Theories with equal functions are the same. In the probabilistic form the functions are the moments of a probability measure on the tempered distributions on ℝᵈ. The free field of mass m > 0 is the Gaussian measure μ with covariance (−Δ+m²)⁻¹, see [I15](OBJECTS_06_MEASURES.md#i15). The path integral for an interaction V is the limit of the normalized measures exp(−V)μ, with cutoffs and counterterms in V, when the cutoffs are removed, if this limit exists. (d) Epstein and Glaser construct time-ordered products inductively, first for distinct points and then on the diagonals, where each order leaves finitely many constants free. Costello defines a perturbative theory by effective actions I[L] for all length scales L > 0 that are related by the renormalization group flow and become local for L → 0. Without gauge symmetry the extensions from one order in ħ to the next form a torsor under the local functionals. Local changes of the fields lead to equivalent theories.

**Relations.** Free fields exist in all of (a) to (d). In spacetime dimension two the models P(φ)₂ and in dimension three φ⁴₃ are constructed as measures as in (c). In dimension four the scaling limits of the critical nearest-neighbor Ising and φ⁴ lattice models are Gaussian (Aizenman and Duminil-Copin). Two constructions of pure Yang–Mills theory in dimension four were announced in October and November 2026, by OpenAI and by Sussman and Alpöge. Both are reported with proofs in the proof assistant Lean, and neither is refereed as of December 2026. An assessment of the first (Douglas, Jaffe, Nissim and Rajasekaran) finds for every compact simple gauge group a theory of kind (b) that is a scaling limit of lattice gauge theory. It leaves open whether the limit in infinite volume is unique and whether the theory has a mass gap. For nets as in (a) Buchholz and Fredenhagen construct C∗-algebras from every Lagrangian of a scalar field in every dimension, and in dimension four it is open whether those with interaction have vacuum states. Euclidean functions that satisfy the linear growth condition of Osterwalder and Schrader come from exactly one theory of kind (b). The condition is not necessary. For a free field φ of mass m > 0 in dimension two and real α ≠ 0 the field :exp(αφ): is of kind (b) (Jaffe), and at n coinciding points its Euclidean functions have a singularity of order α²n(n−1)/4π, which grows faster than linearly in n. Fields as in (b) generate a net as in (a) if they satisfy further conditions, and a net does not single out fields.

**Loss.** One local algebra omits the inclusion pattern.

**Check.** If two regions are spacelike separated, their observables A and B obey AB−BA = 0 in any common larger region.

## PH36

**Quantum field theory — Operator algebra nets, configuration spaces, factorization algebras** · Q08-012 · MSC2020 81T05 18M05

Factorization model on a manifold · [T08](FAMILIES_01_15.md#t08) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general M is any manifold, and the assignment F takes values in complexes or in another symmetric monoidal category with homotopy colimits. A map F → G is a family of maps F(U) → G(U) that respects the operations, an equivalence if all of them are. The configurations of the Dimension row form the space Conf_k(M) of k-tuples of pairwise distinct points of M with the topology of Mᵏ, and Conf₀(M) is a point. It is open in Mᵏ and has dimension kd if M has dimension d. The symmetric group S_k acts freely, and the quotient is the space of unordered configurations. Injective maps M → N induce maps, other maps need not. The homotopy type of M does not determine that of Conf_k(M): Conf₂(ℝ) has two components, and Conf₂ of a point is empty. Closed examples for k = 2 are the lens spaces L(7,1) and L(7,2). In field theory the space of all fields has the same name, for example sections of a bundle in [DY14](OBJECTS_21_MAPPINGS.md#dy14) or connections in [DY20](OBJECTS_21_MAPPINGS.md#dy20). It has infinite dimension in general. The table takes a fixed M and ordered configurations.

| Principle | Physics review |
|---|---|
| Structure | Assign complexes to opens with operations for disjoint inputs |
| Symmetry | Permuting inputs uses graded symmetry |
| Dimension | Configurations of k ordered distinct points in dimension d have dimension kd |
| Classification | Impose Weiss descent for a factorization algebra |
| Realization | Disjoint discs organize local products |

**G** Vary disc configurations. **T** Use tensor products of inputs. **Cn** Operator completion is additional. **Sch** Track descent and composition.

**Scope.** Framework. Comparison with Lorentzian nets needs a compatible setting such as time-orderable products with additivity and time-slice assumptions. The equivalence of Benini, Perin and Schenkel is for theories with values in an ordinary category and leaves out complexes up to quasi-isomorphism. An open cover of U is a Weiss cover if every finite subset of U lies in one of its members, and Weiss descent says that F(U) is the homotopy colimit of F over the finite intersections of the members. The multiplicative axiom asks in addition that F(U) ⊗ F(V) → F(U ⊔ V) be an equivalence for disjoint U and V. On algebraic curves Beilinson and Drinfeld define factorization algebras by quasi-coherent sheaves on the powers of the curve that restrict to each other along the diagonals and are external products away from them, with a unit. For complexes Benini, Carmona, Grant-Stuart and Schenkel reduce the comparison with Lorentzian nets to a family of problems, one for each spacetime.

**Loss.** A collection of complexes alone forgets multiplication.

**Check.** Insert two disjoint discs in a third and then in a fourth. The iterated product agrees coherently with direct insertion.

## PH13

**Conformal field theory — Riemann surfaces, vertex operator algebras, conformal nets, modular tensor categories** · Q08-013 · MSC2020 81T40 17B69 18M20

Chiral conformal theory on complex curves · [T17](FAMILIES_16_30.md#t17) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Vertex operators Y(a,z) encode products in local coordinates |
| Symmetry | Virasoro modes encode conformal symmetry and affine currents give further examples |
| Dimension | Conformal weight grades states on a real two-dimensional surface |
| Classification | Suitable rationality and finiteness hypotheses yield modular representation categories |
| Realization | Conformal blocks vary with marked curves |

**G** Vary insertion points. **T** Fusion supplies tensor structure. **Cn** Unitarity requires more data. **Sch** Conformal blocks carry sewing maps.

**Scope.** Framework. Use the modularity theorem only under its VOA hypotheses including suitable simplicity, grading, duality, rationality and C₂-cofiniteness. A vertex operator algebra is a graded space V with finite-dimensional pieces and grading bounded below, a vacuum 1, a conformal vector and fields Y(a,z) with Y(a,z)1 = a + O(z), [L₋₁,Y(a,z)] = ∂Y(a,z) and (z−w)ᴺ[Y(a,z),Y(b,w)] = 0 for large N. The modes of the conformal vector satisfy the Virasoro relations [Lₘ,Lₙ] = (m−n)Lₘ₊ₙ + c(m³−m)/12 δₘ₊ₙ,₀ with central charge c, and L₀ gives the grading. The affine Kac–Moody algebra of a simple Lie algebra 𝔤 is the central extension [aₘ,bₙ] = [a,b]ₘ₊ₙ + m(a,b)δₘ₊ₙ,₀K of its loop algebra 𝔤[t,t⁻¹], with K central and (a,b) the invariant form for which long roots have square length two. It belongs to the untwisted affine Dynkin diagram of 𝔤, see [W15](OBJECTS_11_ROOTS.md#w15). On a module of level k the element K acts by k. Write the Killing form as 2h∨(a,b), which defines the dual Coxeter number h∨. The vacuum module of level k is generated by a vector 1 with aₘ1 = 0 for m ≥ 0 and has no further relations. For k ≠ −h∨ its vector Σ (Jₐ)₋₁(Jᵃ)₋₁1/(2(k+h∨)), with Jₐ and Jᵃ dual bases of 𝔤, is conformal with c = k dim 𝔤/(k+h∨). At the critical level k = −h∨ it has no conformal vector. The derivations −d/dt and −t d/dt then replace L₋₁ and L₀, and the other axioms hold. See [C08](review/charts/chart-08.md) for modules at this level. A modular tensor category is a finite semisimple ribbon category with simple unit and invertible S-matrix. Segal defines a full two-dimensional theory as a projective functor to Hilbert spaces from the category with disjoint unions of parametrized circles as objects and Riemann surfaces between them as morphisms, multiplicative for disjoint unions.

**Loss.** A fusion ring forgets braiding.

**Check.** The vacuum axiom Y(1,z) = id makes inserting the vacuum act trivially.

## PH37

**Conformal field theory — Riemann surfaces, vertex operator algebras, conformal nets, modular tensor categories** · Q08-013 · MSC2020 81T40 81T05

Chiral conformal net on the circle · [T17](FAMILIES_16_30.md#t17) · [T36](FAMILIES_31_45.md#t36)

| Principle | Physics review |
|---|---|
| Structure | Assign von Neumann algebras to proper intervals, commuting for disjoint intervals |
| Symmetry | Conformal covariance transports intervals |
| Dimension | The chiral circle has real dimension one |
| Classification | Keep the vacuum and positive-energy representation |
| Realization | Smeared fields can generate interval algebras |

**G** Vary test intervals. **T** Sectors form a braided tensor category. Complete rationality makes its finite-index part modular. **Cn** Use local operator algebras. **Sch** Track inclusions.

**Scope.** Theorem. A simple unitary strongly local VOA yields a conformal net in the Carpi–Kawahigashi–Longo–Weiner setting. A conformal net with positive energy and a cyclic invariant vacuum vector satisfies Haag duality on the circle: the commutant of the algebra of an interval is the algebra of the complementary interval.

**Loss.** Without unitarity there is no vacuum Hilbert space. Carpi, Kawahigashi, Longo and Weiner conjecture strong locality for every simple unitary VOA. Wang and Yang announced a proof in a preprint of December 2026, which is not refereed.

**Check.** Fields smeared inside a smaller interval contribute generators to the algebra of every larger interval.

## PH14

**Topological field theory — Bordism categories, higher categories** · Q08-014 · MSC2020 81T45 57R56

Oriented two-dimensional topological field theory · [T06](FAMILIES_01_15.md#t06) · [T08](FAMILIES_01_15.md#t08) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Use a symmetric monoidal functor from bordisms to finite-dimensional complex vector spaces |
| Symmetry | Diffeomorphic bordisms induce the same map relative to boundary |
| Dimension | Spacetime dimension two leaves circle-state dimension free |
| Classification | Classify by commutative Frobenius algebras |
| Realization | Gluing gives composition |

**G** Vary bordisms. **T** Disjoint union gives tensor product. **Cn** No positive inner product is required. **Sch** Extended theories require higher categories.

**Scope.** Theorem. The classification holds for the specified ordinary oriented theory up to isomorphism. In dimension n the source category has closed (n−1)-manifolds as objects and n-dimensional bordisms up to diffeomorphism relative to the boundary as morphisms, with orientations, framings or spin structures as chosen. Extended theories also assign values to manifolds of every lower dimension down to points. Their source is a symmetric monoidal (∞,n)-category of bordisms with corners. An (∞,n)-category has k-morphisms for every k ≥ 1, composed up to coherent equivalence and invertible for k > n, and complete n-fold Segal spaces are one model. The cobordism hypothesis of Baez and Dolan, for which Lurie outlines a proof and Grady and Pavlov announce a full one in a preprint, says that framed extended theories correspond to the fully dualizable objects of the target by their value on a point. These have duals whose evaluation and coevaluation have adjoints, and so on through degree n−1. Oriented theories correspond to the homotopy fixed points of SO(n) on the space of these objects.

**Loss.** Restricting to closed surfaces omits explicit boundary maps.

**Check.** The pair of pants multiplies circle states. Gluing a unit disc gives the identity cylinder by the unit law.

## PH15

**BV quantization — Derived spaces, shifted symplectic structures** · Q08-015 · MSC2020 81T70 14A30

Finite-dimensional classical BV model in characteristic zero · [T34](FAMILIES_31_45.md#t34) · [T18](FAMILIES_16_30.md#t18)

| Principle | Physics review |
|---|---|
| Structure | Use the derived critical locus of a function on a smooth variety |
| Symmetry | The BV bracket has degree +1 |
| Dimension | The symplectic shift −1 is a degree |
| Classification | Intersect the differential graph with the zero section in the cotangent bundle |
| Realization | The Koszul complex keeps derived equations |

**G** Test derived families. **T** Pair fields and antifields. **Cn** Quantum operators need further choices. **Sch** Use shifted forms.

**Scope.** Theorem. The derived intersection, the derived critical locus of [DC16](OBJECTS_16_DERIVED.md#dc16), carries a (−1)-shifted symplectic structure in the sense of [DC05](OBJECTS_16_DERIVED.md#dc05). Quantization requires additional data and anomaly checks. For a theory with gauge symmetry add generators for ghosts in degree 1 and for their antifields in degree −2. Quantization replaces the master equation {S,S} = 0 by ½{S,S} + ħΔS = 0 for the second-order BV operator Δ, and an obstruction to solving it is an anomaly. For fields Δ is singular and needs renormalization, see Costello. With smooth in place of algebraic functions the derived critical locus is a derived manifold, a space with a sheaf of simplicial C^∞-rings that is locally the derived zero set of a smooth map ℝⁿ → ℝᵏ. Spaces of fields on a spacetime of positive dimension are infinite-dimensional and lie outside this class.

**Loss.** Ordinary zeros can discard Koszul cohomology in negative degrees.

**Check.** For a constant function on the affine line the Koszul differential vanishes and a degree −1 generator survives.

### Sources and related records

Haag and Kastler, *An algebraic approach to quantum field theory* (1964) · Brunetti, Guido and Longo, *Modular structure and duality in conformal quantum field theory* (1993) · Kawahigashi, Longo and Müger, *Multi-interval subfactors and modularity of representations in conformal field theory* (2001) · [Nets and factorization](https://arxiv.org/abs/1903.03396) · [AQFTs and prefactorization algebras](https://arxiv.org/abs/2412.07318) · [VOAs and conformal nets](https://arxiv.org/abs/1503.01260) · Wang and Yang, [Strong locality and sharp insertion radii for unitary vertex operator algebras](https://arxiv.org/abs/2612.34460) (2026) · Huang, *Rigidity and modularity of vertex tensor categories* · Kock, *Frobenius Algebras and 2D Topological Quantum Field Theories* · Frenkel and Ben-Zvi, *Vertex Algebras and Algebraic Curves* · Bakalov and Kirillov, *Lectures on Tensor Categories and Modular Functors* · Segal, *The definition of conformal field theory* (2004) · Baez and Dolan, *Higher-dimensional algebra and topological quantum field theory* (1995) · Lurie, *On the Classification of Topological Field Theories* (2009) · Grady and Pavlov, [The geometric cobordism hypothesis](https://arxiv.org/abs/2111.01095) (2021) · Costello, *Renormalization and Effective Field Theory* · Costello and Gwilliam, *Factorization Algebras in Quantum Field Theory* · Beilinson and Drinfeld, *Chiral Algebras* · Spivak, *Derived smooth manifolds* (2010) · Brunetti, Fredenhagen and Verch, *The generally covariant locality principle* (2003) · Haag, *Local Quantum Physics* · von Neumann, *Mathematical Foundations of Quantum Mechanics* · Bargmann, *Note on Wigner’s theorem on symmetry operations* (1964) · Nielsen and Chuang, *Quantum Computation and Quantum Information* · Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics* · Etingof, Gelaki, Nikshych and Ostrik, *Tensor Categories* · [Shifted symplectic structures](https://arxiv.org/abs/1111.3209) · Streater and Wightman, *PCT, Spin and Statistics, and All That* (1964) · Osterwalder and Schrader, *Axioms for Euclidean Green’s functions* I (1973) and II (1975) · Glimm and Jaffe, *Quantum Physics: A Functional Integral Point of View* (1987) · Epstein and Glaser, *The role of locality in perturbation theory* (1973) · Aizenman and Duminil-Copin, [Marginal triviality of the scaling limits of critical 4D Ising and φ⁴₄ models](https://arxiv.org/abs/1912.07973) (2021) · Jaffe and Witten, *Quantum Yang–Mills theory* (2006) · Fadell and Neuwirth, *Configuration spaces* (1962) · Longoni and Salvatore, [Configuration spaces are not homotopy invariant](https://arxiv.org/abs/math/0401075) (2005) · Jaffe, *Entire functions of the free field* (1965) · Buchholz and Fredenhagen, [A C∗-algebraic approach to interacting quantum field theories](https://arxiv.org/abs/1902.06062) (2020) · Douglas, Jaffe, Nissim and Rajasekaran, *Validation of the OpenAI Yang–Mills construction* (2026) · Wood, [AI Comes for Quantum Field Theory, Partially Solving Yang–Mills Millennium Problem](https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/) (2026).
