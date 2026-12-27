# O22 · Sites, class spaces and prime orbits

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MA-IDs distinguish models of O22 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Fix ℚ. Use K = ∏ₗ ℤₗ× embedded at finite places with real component one. Distinguish a quotient set, its action groupoid and a semiringed topos. Write ℝ_max for max-plus scalars with absorbing element −∞.

## MA08

**arithmetic and scaling sites** · O22-008 · MSC2020 14A23 18B25 12K10

Connes–Consani arithmetic site · [T30](FAMILIES_16_30.md#t30) · [T33](FAMILIES_31_45.md#t33) · [T27](FAMILIES_16_30.md#t27)

**Range.** In general an arithmetic site is the topos of presheaves on the monoid ℕ^× of positive integers under multiplication, together with an idempotent semiring R on which ℕ^× acts by endomorphisms. [U07](OBJECTS_12_QUOTIENTS.md#u07) gives the definition with the rule for when two of them are the same. It includes the first note of Connes and Consani, where R is ℕ ∪ {∞} with min and addition, and names the analogs over imaginary quadratic fields. The topos, its points and the Classification row are the same for every R. The semiring decides the stalks and the points over an extension, so the Realization row is a statement about ℤ_max and has to be proved again for another R. The Symmetry row and the Check describe the action on ℤ_max. The table takes R = ℤ_max.

| Principle | Model under review |
|---|---|
| Structure | Presheaf topos of the one-object category of positive integers under multiplication, with structure semiring ℤ_max acted on by integral Frobenius maps |
| Symmetry | The nth Frobenius multiplies a finite tropical exponent by n |
| Dimension | The single presenting object gives no Krull dimension for the semiringed topos |
| Classification | Topos points correspond to nonzero ordered subgroups of ℚ up to isomorphism of ordered groups. A point over ℝ_max includes a compatible semiring map |
| Realization | Isomorphism classes of points over ℝ_max identify with MA16 |

**G** Use flat functors for points of the presheaf topos. **T** Monoid actions alone supply no motivic fiber functor. **Cn** Comparison with the adèlic quotient concerns points and scaling. **Sch** The semiring is a sheaf object in the topos.

**Check.** For any finite exponent a, composing Frobenius 2 and 3 gives 6a. This uses max for addition and ordinary addition for tropical multiplication.

## MA14

**arithmetic and scaling sites** · O22-008 · MSC2020 14A23 18F10 15A80

Scaling site · [T30](FAMILIES_16_30.md#t30) · [T33](FAMILIES_31_45.md#t33) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Use the Connes–Consani scalar extension to ℝ_max with the half-line [0,∞) and positive integral dilations, and the structure sheaf of convex piecewise affine functions with integral slopes |
| Symmetry | Real scaling acts on the point classes |
| Dimension | A prime circle has one real direction. The half-line presentation does not assign a dimension to all objects of the topos |
| Classification | Keep the sheaf and site when comparing with the point classification |
| Realization | Point classes correspond to arithmetic-site points over ℝ_max, compatibly with scaling. [U19](OBJECTS_12_QUOTIENTS.md#u19) writes them as an adelic quotient |

**G** Restrict local functions along inclusions of intervals. **T** No neutral Tannakian category is specified. **Cn** The scaling action on the quotient supplies a dynamical realization. **Sch** Descent of sections is stronger than a bijection of point classes.

**Check.** The function max(0,t−1) has slopes 0 and 1. Substitution t ↦ 2t moves its breakpoint to 1/2 and gives slopes 0 and 2.

## MA09

**adèle and idèle class spaces** · O22-009 · MSC2020 11R56 58B34

Abelian adèle class space · [T27](FAMILIES_16_30.md#t27) · [T36](FAMILIES_31_45.md#t36) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Take the additive adèle ring 𝔸=ℝ × 𝔸_f with rational multiplication and form Xᵃᵇ=ℚ× ∖ 𝔸 |
| Symmetry | Idèles act by multiplication through the idèle class group |
| Dimension | Record local place data and individual orbit dimensions. No manifold dimension for the full quotient is assumed |
| Classification | Keep the quotient by ℚ× separate from the subsequent finite-unit quotient |
| Realization | The transformation groupoid retains isotropy suppressed by the orbit set |

**G** A representative is integral at almost every finite place and may vanish at some places. **T** No coefficient representation follows from a bare orbit. **Cn** A specified observable model is the reduced crossed product C₀(𝔸) ⋊ ℚ× with ℚ× discrete. **Sch** Equivariant sheaves retain the action diagram.

**Check.** Zero has stabilizer ℚ×. Every nonzero adèle has a nonzero component forcing its rational stabilizer to be trivial. An adèle with a single vanishing component can therefore have trivial stabilizer and still be noninvertible.

## MA15

**adèle and idèle class spaces** · O22-009 · MSC2020 11R56 11R37

Idèle class group · [T27](FAMILIES_16_30.md#t27) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Use the restricted product of local multiplicative groups with respect to finite unit groups and divide by diagonal ℚ× |
| Symmetry | Multiplication descends and the product formula gives a norm into the positive reals |
| Dimension | For ℚ one real direction remains alongside a profinite norm-one group |
| Classification | Choose the unique representative with positive real component and all finite components units by cancelling valuations and sign |
| Realization | There is a natural injection of underlying classes into MA09. Retain the restricted product topology on idèles |

**G** Test invertibility by checking membership of both a and its componentwise inverse in the adèle ring. **T** Continuous characters multiply under tensor product. **Cn** Unitary characters yield one-dimensional representations. **Sch** Class field theory compares finite-order characters with abelian Galois data.

**Check.** The adèle with real coordinate 1 and component l at every finite prime l has no zero coordinate. Its inverse fails integrality at infinitely many primes, so this adèle is no idèle and its class is missing from the idèle class group.

## MA16

**adèle and idèle class spaces** · O22-009 · MSC2020 11R56 11M55 11R37

Riemann sector and the lift of a prime orbit · [T27](FAMILIES_16_30.md#t27) · [T41](FAMILIES_31_45.md#t41) · [T36](FAMILIES_31_45.md#t36)

| Principle | Model under review |
|---|---|
| Structure | Form X=Xᵃᵇ/K. Start with real coordinate one, finite coordinate zero at p and one away from p |
| Symmetry | Positive real scaling commutes with finite units. Use logarithmic time t for multiplication by exp(t) at infinity |
| Dimension | After quotient by K the orbit is the circle ℝ/(log p)ℤ as a homogeneous space of the scaling group. With the quotient topology on X the orbit is indiscrete |
| Classification | The stabilizer in positive reals is p^ℤ because rational multipliers must be units away from p |
| Realization | In the lift to Xᵃᵇ, finite units away from p record the return. Specify travel direction and reciprocity convention before naming Frobenius |

**G** A finite character unramified at p can test the lifted return. **T** Evaluate the deck action on a chosen representation. **Cn** The finite-adèle corner in [OS11](OBJECTS_20_ARITHMETIC.md#os11) uses a different algebra from the full action of MA09. **Sch** Transport on the lifted orbit supplies local systems in the abelian comparison.

**Check.** After positive time log p, rational rescaling by 1/p restores the real coordinate. The lift then has units 1/p away from p. Reversing travel inverts these units. Distinguish this representative from a chosen arithmetic Frobenius convention. The quadratic example in MA24 cannot detect inversion.

**Sources.** Connes and Consani, [Geometry of the arithmetic site](https://arxiv.org/abs/1502.05580), [The Scaling Site](https://arxiv.org/abs/1507.05818), and [Knots, Primes and the adèle class space](https://arxiv.org/abs/2401.08401), Theorem 1.1. The extra finite-unit quotient and the direction of transport matter for the comparison. For the adèle class space of MA09 with its crossed product see Connes, [Trace formula in noncommutative geometry and the zeros of the Riemann zeta function](https://arxiv.org/abs/math/9811068) (1999). For the idèle class group of MA15 and class field theory see Neukirch, *Algebraic Number Theory*, chapter VI.
