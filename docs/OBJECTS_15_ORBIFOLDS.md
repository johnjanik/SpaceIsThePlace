# Weighted lines, stacky curves, orbifolds and Seifert fibrations

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ST-IDs distinguish models of O15 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

ST08 and ST19 use complex algebraic stacks. ST09–ST12 use smooth quotient stacks. The Seifert model specifies both the three-dimensional total space and the orbifold base. Keep real and complex dimensions explicit.

## ST08

**weighted projective lines** · O15-008 · MSC2020 14D23 14M25

Weighted projective stack ℙ(a,b) · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | For positive integers a,b divide ℂ² minus the origin by 𝔾_m acting with weights a,b. Allow ineffective actions. |
| Symmetry | On the first and second axes the stabilizers are μ_a and μ_b. Off both axes the stabilizer is μ_gcd(a,b). |
| Dimension | Complex stack dimension one and real analytic dimension two. |
| Classification | Compare the stacks with their inertia. Their coarse projective lines alone cannot determine the weights. |
| Realization | A compact smooth presentation of the analytic stack uses the circle action on S³ with the same weights. ST12 treats the coprime case. |

**G** A test consists of a line bundle L and sections of its powers a and b with no common zero. **T** The weight-one character gives a line bundle detecting the stabilizers. **Cn** The compact action groupoid gives an equivariant operator model after analytification. **Sch** Equivariant coherent sheaves on the punctured plane encode sheaves on the quotient.

**Check.** ℙ(2,3) has trivial generic stabilizer and special orders 2 and 3. ℙ(4,6) has generic order two and special orders 4 and 6. Both have coarse space ℙ¹.

## ST09

**stacky intervals** · O15-009 · MSC2020 57R18 57S17

Interval with two mirror endpoints · [T32](FAMILIES_31_45.md#t32) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Take the quotient stack of the unit circle by complex conjugation. Allow reflections in the orbifold convention. |
| Symmetry | The two fixed points have order-two isotropy acting by tangent reflection. All other stabilizers are trivial. |
| Dimension | Real dimension one. The mirror strata have dimension zero. |
| Classification | Record both endpoint groups with their tangent actions. |
| Realization | The real part gives the coarse interval [−1,1]. |

**G** A test consists of a double cover and an equivariant circle-valued map. **T** A boundary fiber can transform by the sign character. **Cn** The crossed product by reflection retains the endpoint actions. **Sch** An equivariant local system includes involutions over the two endpoints.

**Check.** Near 1, conjugation takes the angular coordinate θ to −θ. The local coarse half-interval forgets the sign on the tangent line, whereas the stack retains it.

## ST10

**circles and curves** · O15-010 · MSC2020 57R18 57S17

Stacky circles from cyclic actions · [T32](FAMILIES_31_45.md#t32) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | Let the cyclic group C_n act on S¹ by multiplying by the kth powers of nth roots of unity. |
| Symmetry | The common stabilizer has order gcd(n,k), including n for the trivial action. |
| Dimension | Real dimension one in every case. |
| Classification | Separate free actions, effective quotients and residual ineffective isotropy. |
| Realization | Writing d = gcd(n,k), the map z ↦ z^(n/d) identifies the coarse quotient with a circle. |

**G** A test uses a principal C_n-bundle with equivariant map to S¹. **T** A character restricts to the common stabilizer on each fiber. **Cn** Transformation groupoid convolution includes the finite group labels. **Sch** Descent for the free action recovers sheaves on the quotient circle.

**Check.** For n ≥ 2 the choice k=1 presents an ordinary circle. The choice k=0 gives S¹ × BC_n, having the same coarse space and isotropy C_n everywhere.

## ST19

**circles and curves** · O15-010 · MSC2020 14D23 14H30

Stacky curve from a root of a marked divisor · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26) · [T31](FAMILIES_31_45.md#t31)

| Principle | Model under review |
|---|---|
| Structure | For a smooth complex curve C, a point D and integer r ≥ 2, take the rth root stack of the line bundle and canonical section of D. |
| Symmetry | The stabilizer is μ_r over D and trivial on the complement. |
| Dimension | Complex dimension one. The marked residual gerbe has dimension zero. |
| Classification | Retain the map to C and the root order. The marking fixes where the inertia occurs. |
| Realization | In a local parameter x the chart is the quotient of u by μ_r acting through scalar multiplication with x = u^r. |

**G** A test over C specifies a line with section and an identification of its rth tensor power with the pulled-back pair. **T** Fiber characters record weights modulo r. **Cn** After complex realization the local action rotates the uniformizing disc. **Sch** Equivariant modules in the chart retain the μ_r grading.

**Check.** For r=3 a loop around the puncture permutes the three lifts by a primitive cube root. The missing center is restored with order-three inertia. Compare the everywhere-banded root gerbe [ST14](OBJECTS_15_GERBES.md#st14).

## ST11

**3D orbifolds** · O15-011 · MSC2020 57R18 57M60

Effective three-dimensional cyclic orbifold chart · [T32](FAMILIES_31_45.md#t32) · [T08](FAMILIES_01_15.md#t08) · [T25](FAMILIES_16_30.md#t25)

| Principle | Model under review |
|---|---|
| Structure | Use [ℝ³/C_n] for n ≥ 2 acting by rotation through 2π/n about an axis. |
| Symmetry | The axis has full cyclic isotropy and the complement has trivial isotropy. |
| Dimension | Real chart dimension three, singular stratum dimension one. |
| Classification | Keep the normal-plane representation together with the group along the axis. |
| Realization | Write the chart as ℂ × ℝ. The map (z,t) ↦ (zⁿ,t) realizes a coarse space homeomorphic to ℝ³. |

**G** A test map to the quotient stack is a principal C_n-cover of the test with a rotation-equivariant map to ℝ³. **T** The tangent representation splits into the trivial axis and a rotation plane. **Cn** Continuous functions on the coarse space cannot distinguish the different n. The smooth invariant functions on the chart determine n. **Sch** Sheaf fibers on the axis can carry nontrivial cyclic characters.

**Check.** With the Euclidean quotient metric a small normal circle of radius ρ has length 2πρ/n. The quotient topology alone misses the cone angle.

## ST12

**Seifert fibered stacks** · O15-012 · MSC2020 57K35 57S15 57R18

Seifert circle bundle over an orbifold stack · [T32](FAMILIES_31_45.md#t32) · [T23](FAMILIES_16_30.md#t23) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | Let S¹ act on S³ in ℂ² with coprime positive weights a,b. Use the quotient stack as base and S³ as the total manifold. |
| Symmetry | The action is locally free. The coordinate orbits have multiplicities a and b. A multiplicity of one gives an ordinary fiber. |
| Dimension | The total space has real dimension three, the fibers dimension one and the base stack dimension two. |
| Classification | Compare circle bundles over orbifold bases. Multiplicities alone need not classify general Seifert fibrations. |
| Realization | The base is the smooth orbifold of ST08. Each positive real scaling orbit in the punctured plane meets S³ once by strict monotonicity of its squared norm. |

**G** Pullback of S³ to a test of the base stack is an ordinary principal circle bundle. **T** Characters of the circle give associated lines on the orbifold. **Cn** The crossed product for the weighted action retains the exceptional orbit data. **Sch** Equivariant bundles on S³ descend to orbifold vector bundles.

**Check.** Weights (1,1) give the Hopf fibration. Weights (2,3) keep S³ fixed and give two exceptional fibers over a coarse two-sphere. The map to that coarse sphere fails to be a principal circle bundle at those fibers.

**References.** Cadman, [Using stacks to impose tangency conditions on curves](https://arxiv.org/abs/math/0312349), Amer. J. Math. 129 (2007), 405–427, Geiges and Lange, [Seifert fibrations of lens spaces](https://arxiv.org/abs/1608.06844), and Adem, Leida and Ruan, *Orbifolds and Stringy Topology*. These are particular presentations of the source examples, including one local three-dimensional chart.
