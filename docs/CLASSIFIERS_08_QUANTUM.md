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

**Scope.** Model. Quotient normalized vectors by the global phase.

**Loss.** The projector loses the vector phase but retains relative phases.

**Check.** For n = 2 the ray space is ℂℙ¹, a real two-sphere.

## PH11

**Quantum information — Density-operator spaces, tensor categories** · Q08-011 · MSC2020 81P45 81P16 18M40

Finite quantum channels · [T40](FAMILIES_31_45.md#t40) · [T12](FAMILIES_01_15.md#t12) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Positive trace-one matrices form a convex state space |
| Symmetry | Unitary conjugation preserves eigenvalues |
| Dimension | Full-rank interior has real dimension n²−1 |
| Classification | Use completely positive trace-preserving maps for channels |
| Realization | Tensor product composes systems in parallel |

**G** Vary density matrices. **T** Keep the monoidal channel category. **Cn** Use matrix algebras. **Sch** Composition preserves trace.

**Scope.** Model. Partial trace restricts to subsystem observables.

**Loss.** Reduced states forget joint correlations.

**Check.** The Bell vectors (00 ± 11)/√2 in ket notation are orthogonal yet each has both reductions I₂/2.

## PH12

**Quantum field theory — Operator algebra nets, configuration spaces, factorization algebras** · Q08-012 · MSC2020 81T05 46L05

Haag–Kastler observable net on Minkowski space · [T14](FAMILIES_01_15.md#t14) · [T36](FAMILIES_31_45.md#t36)

| Principle | Physics review |
|---|---|
| Structure | Assign a unital observable algebra to each double cone |
| Symmetry | Covariance transports regions and algebras |
| Dimension | Region dimension differs from algebra type |
| Classification | Inclusion induces isotony and spacelike separation imposes commutation |
| Realization | A state yields a GNS representation |

**G** Test nested regions. **T** Sector fusion requires additional assumptions. **Cn** Represent the quasilocal algebra. **Sch** Keep inclusion maps.

**Scope.** Framework. Use a bosonic local net with a chosen state for the representation.

**Loss.** One local factor omits the inclusion pattern.

**Check.** If two regions are spacelike separated, their observables A and B obey AB−BA = 0 in any common larger region.

## PH36

**Quantum field theory — Operator algebra nets, configuration spaces, factorization algebras** · Q08-012 · MSC2020 81T05 18M05

Factorization model on a manifold · [T08](FAMILIES_01_15.md#t08) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Assign complexes to opens with operations for disjoint inputs |
| Symmetry | Permuting inputs uses graded symmetry |
| Dimension | Configurations of k ordered distinct points in dimension d have dimension kd |
| Classification | Impose Weiss descent for a factorization algebra |
| Realization | Disjoint discs organize local products |

**G** Vary disc configurations. **T** Use tensor products of inputs. **Cn** Operator completion is additional. **Sch** Track descent and composition.

**Scope.** Framework. Comparison with Lorentzian nets needs a compatible setting such as time-orderable products with additivity and time-slice assumptions.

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

**Scope.** Framework. Use the modularity theorem only under its VOA hypotheses including suitable simplicity, grading, duality, rationality and C₂-cofiniteness.

**Loss.** A fusion ring forgets braiding.

**Check.** The vacuum axiom Y(1,z) = id makes inserting the vacuum act trivially.

## PH37

**Conformal field theory — Riemann surfaces, vertex operator algebras, conformal nets, modular tensor categories** · Q08-013 · MSC2020 81T40 81T05

Chiral conformal net on the circle · [T17](FAMILIES_16_30.md#t17) · [T36](FAMILIES_31_45.md#t36)

| Principle | Physics review |
|---|---|
| Structure | Assign von Neumann algebras to proper intervals |
| Symmetry | Conformal covariance transports intervals |
| Dimension | The chiral circle has real dimension one |
| Classification | Keep the vacuum and positive-energy representation |
| Realization | Smeared fields can generate interval algebras |

**G** Vary test intervals. **T** Sector categories need analytic hypotheses. **Cn** Use local operator algebras. **Sch** Track inclusions.

**Scope.** Theorem. A simple unitary strongly local VOA yields a conformal net in the Carpi–Kawahigashi–Longo–Weiner setting.

**Loss.** Removing the locality and analytic hypotheses invalidates this construction as a general rule.

**Check.** Fields smeared inside a smaller interval contribute generators to the algebra of every larger interval.

## PH14

**Topological field theory — Bordism categories, higher categories** · Q08-014 · MSC2020 81T45 57R56

Oriented two-dimensional topological field theory · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Physics review |
|---|---|
| Structure | Use a symmetric monoidal functor from bordisms to finite-dimensional complex vector spaces |
| Symmetry | Diffeomorphic bordisms induce the same map relative to boundary |
| Dimension | Spacetime dimension two leaves circle-state dimension free |
| Classification | Classify by commutative Frobenius algebras |
| Realization | Gluing gives composition |

**G** Vary bordisms. **T** Disjoint union gives tensor product. **Cn** No positive inner product is required. **Sch** Extended theories require higher categories.

**Scope.** Theorem. The classification holds for the specified ordinary oriented theory up to isomorphism.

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

**Scope.** Theorem. The derived intersection carries a (−1)-shifted symplectic structure. Quantization requires additional data and anomaly checks.

**Loss.** Ordinary zeros can discard higher cohomology.

**Check.** For a constant function on the affine line the Koszul differential vanishes and a degree −1 generator survives.

### Sources and related records

[Nets and factorization](https://arxiv.org/abs/1903.03396) · [VOAs and conformal nets](https://arxiv.org/abs/1503.01260) · Huang, *Rigidity and modularity of vertex tensor categories* · Kock, *Frobenius Algebras and 2D Topological Quantum Field Theories* · [Shifted symplectic structures](https://arxiv.org/abs/1111.3209).
