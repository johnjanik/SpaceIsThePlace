# O21 · Flows, suspensions and prime monodromy

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DY-IDs distinguish models of O21 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

## DY01

**Flow spaces** · O21-001 · MSC2020 37C10 37C27

Smooth real flow on a compact manifold · [T41](FAMILIES_31_45.md#t41) · [T08](FAMILIES_01_15.md#t08)

| Principle | Model under review |
|---|---|
| Structure | A complete vector field defines Φ with Φ₀=id and Φₛ₊ₜ=ΦₛΦₜ |
| Symmetry | Time-preserving conjugacy intertwines every Φₜ |
| Dimension | The time group has dimension one. Fixed orbits have dimension zero and regular orbits have immersed dimension one |
| Classification | Classify the orbit as a homogeneous space by its closed stabilizer in ℝ. Record separately how it sits in the phase space |
| Realization | Translation by t(1,α) on ℝ²/ℤ² gives a linear flow |

**G** Test a point by solving Φₜ(x)=x. **T** Characters of the torus supply eigenfunctions. **Cn** An invariant probability measure gives a unitary Koopman action. **Sch** Pullback transports observables and equivariant sheaves.

**Check.** For irrational α the stabilizer is zero and each orbit is dense. Its closure has dimension two. For α=2/3 the least positive period is three.

## DY02

**suspensions** · O21-002 · MSC2020 37C10 37B20

Dynamical suspension with roof · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04)

**Range.** In general f is a homeomorphism of a Hausdorff space X and r: X → (0,∞) is continuous, and at every x the sums r(x)+r(f(x))+… and r(f⁻¹(x))+r(f⁻²(x))+… diverge, as for compact X or r bounded below. The quotient is then Hausdorff, and every point has exactly one representative with 0 ≤ t < r(x). Both fail for f(x,y)=(2x,y/2) and r=x²+y² on ℝ²∖{0}. For an invertible nonsingular map of a measure space, see [DY06](OBJECTS_21_SYSTEMS.md#dy06), r is measurable and the sums diverge almost everywhere, which a finite invariant measure forces. An invariant μ gives the invariant measure μ×dt of mass ∫r dμ, which the Cn row needs to be finite. If f is continuous without an inverse and the forward sums diverge, gluing (x,r(x)) to (f(x),0) gives a semiflow. An action on X of a closed subgroup Γ of a topological group G gives the G-space (G×X)/Γ with (gγ,x) ~ (g,γx). Constant roof L is Γ=Lℤ in ℝ. An action of π₁(B) on F gives a foliated bundle over the manifold B. Suspensions are the same if a homeomorphism, or an isomorphism modulo null sets, respects the actions. The table keeps compact metric X.

| Principle | Model under review |
|---|---|
| Structure | Fix a homeomorphism f of compact metric X and a continuous positive roof r. Identify (x,t+r(x)) with (f(x),t) on X × ℝ |
| Symmetry | Translation of t descends to the suspension |
| Dimension | A d-manifold section gives a (d+1)-manifold total space |
| Classification | Retain the section, first return map f and return time r to describe the flow |
| Realization | For constant roof L use DY03. Normalizing a variable roof to one generally changes the clock |

**G** Test a periodic point by accumulating roof values around its cycle. **T** A linear cocycle adds transport along returns. **Cn** An invariant probability on X gives a flow probability by integrating along roof intervals and dividing by the mean roof. **Sch** Return maps compose the identifications of fibers.

**Check.** For a two-cycle with roof values 2 and 3 the suspended orbit closes in time 5. Unit roof would give time 2.

## DY03

**mapping tori** · O21-003 · MSC2020 55R10 37C10

Mapping torus as a bundle over a time circle · [T41](FAMILIES_31_45.md#t41) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | For a homeomorphism f of F and L>0 glue (t+L,v) to (t,f(v)) |
| Symmetry | Conjugating f gives an isomorphic bundle with the chosen flow |
| Dimension | Base dimension one and total dimension d+1 for a d-manifold fiber |
| Classification | The bundle alone can forget return dynamics. Keep the section and translation flow when recording f |
| Realization | Projection to ℝ/Lℤ has fiber F and forward return f |

**G** Pullback to the real line trivializes the bundle. **T** A linear f gives a local system with a generator of π₁ acting by f. **Cn** Pullback by f acts on continuous functions for compact F. **Sch** Sections on a cut interval satisfy s(0)=f(s(L)).

**Check.** For F a real line, +1 gives a cylinder and −1 the open Möbius line bundle. Both project to the same base circle. A nonzero vector in the second returns after 2L.

## DY16

**mapping tori** · O21-003 · MSC2020 37C27 11R37 11M55

Prime circle with arithmetic coefficients · [T41](FAMILIES_31_45.md#t41) · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44)

| Principle | Model under review |
|---|---|
| Structure | Use the Riemann-sector orbit Cₚ of [OS20](OBJECTS_20_ARITHMETIC.md#os20) with L=log p. Choose a finite-image Galois representation V over ℂ and use arithmetic Frobenius Aₚ on inertia invariants |
| Symmetry | Changing basis conjugates Aₚ. Different Frobenius lifts act identically on the invariant space |
| Dimension | The real base dimension is one. The complex fiber rank is the dimension of the inertia-fixed subspace at p |
| Classification | Apply DY03 to the coefficient space with forward gluing Aₚ. If V has abelian image, this is the return of the lifted orbit in [AC04](CLASSIFIERS_11_BASE.md#ac04) after positive time, by the unit 1/p that the reciprocity map of [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) sends to arithmetic Frobenius. Read as ζ ↦ ζᵘ, as in AC04, the same unit gives the inverse of Aₚ. Retain the flat structure since a bare complex bundle on a circle loses monodromy |
| Realization | The local Artin factor is det(1−exp(−sL)Aₚ on inertia invariants)⁻¹. With geometric Frobenius, as in [LI04](CLASSIFIERS_07_ARITHMETIC.md#li04) and in the Bridge of [LI02](CLASSIFIERS_07_ARITHMETIC.md#li02), the same formula is the factor of the dual of V |

**G** Parallel transport around k turns acts by Aₚᵏ. **T** Take tensor products of representations before forming inertia invariants at ramified primes. **Cn** For unitary transport the lifted time action on square-integrable sections is unitary. **Sch** The local system remembers transport up to isomorphism.

**Check.** At p=3 both the trivial character and the sign character of ℚ(i) have L=log 3. Their return maps are +1 and −1, giving factors 1/(1−3^(−s)) and 1/(1+3^(−s)). At p=2 the sign character has zero inertia invariants and local factor 1.

## DY22

**suspensions** · O21-002 · MSC2020 55P40 55P35

Topological suspension for comparison · [T06](FAMILIES_01_15.md#t06) · [T04](FAMILIES_01_15.md#t04)

| Principle | Model under review |
|---|---|
| Structure | For a based CW complex X form the reduced suspension S¹ smash X by collapsing both ends and the basepoint interval to one point |
| Symmetry | Based maps induce maps of suspensions |
| Dimension | Suspending a based sphere Sⁿ gives Sⁿ⁺¹ |
| Classification | Use based homotopy equivalence. The construction requires no return map |
| Realization | The suspension functor is left adjoint to based loops |

**G** Based maps from ΣX into Y correspond to based maps from X into ΩY. **T** The smash product supplies the monoidal operation. **Cn** No invariant measure or evolution is prescribed. **Sch** In spectra the suspension becomes invertible.

**Check.** The reduced suspension of the one-point based space is a point. The unit-roof dynamical suspension of its identity is a circle.

**Scope and sources.** DY16 applies the coefficient convention in [ARITHMETIC.md](ARITHMETIC.md), M05, M09 and A08–A10. The displayed mapping torus packages supplied monodromy. Recovering it from an arithmetic cover requires a separate theorem. See Connes and Consani, [Knots, Primes and the adèle class space](https://arxiv.org/abs/2401.08401), Serre, *Linear Representations of Finite Groups* and *Local Fields*, Katok and Hasselblatt, *Introduction to the Modern Theory of Dynamical Systems*, and Hatcher, *Algebraic Topology*, chapter 4. For the measurable suspensions of DY02 see Ambrose and Kakutani, *Structure and continuity of measurable flows* (1942), and for the suspension of a group action, also called the induced action, Furman, [A survey of measured group theory](https://arxiv.org/abs/0901.0678).
