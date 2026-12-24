# O19 · Deformations and spectral dimension

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

NQ-IDs distinguish models of O19 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

For the compact examples below spectral dimension means the abscissa of convergence of Tr((1+D²)^(−s/2)). A change of D can change the answer. A skew matrix indexing a product is deformation data. Its parameter count does not compute any moduli quotient.

## NQ05

**quantum tori** · O19-005 · MSC2020 46L87 58B34

Higher smooth quantum torus · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Fix a real skew d by d matrix Θ. Use rapidly decreasing Fourier coefficients with UⱼUₖ = exp(2πiΘⱼₖ) UₖUⱼ |
| Symmetry | The gauge torus acts by phases |
| Dimension | Flat spectral dimension d from lattice growth. There are d(d−1)/2 independent real skew entries before identifications |
| Classification | The ordered generators fix the relations. Integral skew shifts preserve the phases |
| Realization | Represent by left multiplication on the trace Hilbert space tensored with spinors |

**G** The coefficient at zero gives a trace state. **T** Fourier weights add under twisted multiplication. **Cn** The C∗-completion retains the gauge action. **Sch** Smooth projective modules carry connection data.

**Check.** For d=4 six skew entries control the product. The number of Fourier modes of length at most R grows as R⁴.

## NQ06

**noncommutative torus $A_\alpha$** · O19-006 · MSC2020 46L55 58B34 46L80

Irrational rotation algebra · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38) · [T41](FAMILIES_31_45.md#t41)

| Principle | Model under review |
|---|---|
| Structure | Take U,V unitary with VU = exp(2πiα) UV for irrational α |
| Symmetry | Independent phases rotate the generators |
| Dimension | Flat smooth triple has spectral dimension two. The inducing circle has dimension one |
| Classification | Let ℤ act on the circle with pullback z ↦ exp(2πiα)z. Isomorphism classes correspond to α up to sign and integers, strong Morita classes to GL₂(ℤ) orbits |
| Realization | The crossed product identifies U with the coordinate and V with the implementer |

**G** A character would force the phase to equal one. **T** The gauge grading is by ℤ². **Cn** Use the trace selecting the constant mode. **Sch** The smooth algebra admits projective modules and index pairings.

**Check.** On UᵐVⁿ the flat Dirac square in normalized units has eigenvalue m²+n². Summability holds exactly for real s greater than two.

## NQ07

**Moyal planes** · O19-007 · MSC2020 53D55 58B34

Nondegenerate Moyal plane · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Deform Schwartz functions on ℝ²ᵐ by a constant invertible skew form using the Moyal product |
| Symmetry | Translations preserve the product |
| Dimension | Localized spectral dimension 2m for the flat nonunital triple |
| Classification | Fix the form and the Schwartz algebra. The operator norm closure loses smooth information |
| Realization | Weyl quantization gives compact operators after completion |

**G** Use vector states in a chosen representation. **T** Translations grade plane waves in the multiplier description. **Cn** Left Moyal multiplication acts on ordinary spinors. **Sch** Smooth modules and the completed algebra encode different regularity.

**Check.** For m=2 the Euclidean Dirac operator has continuous spectrum. Localized resolvent tests give dimension four even though the unlocalized heat trace is infinite.

## NQ09

**noncommutative 3-spheres and higher spheres** · O19-009 · MSC2020 58B34 46L87

Toric odd spheres · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Deform the unit sphere in ℂʳ for r ≥ 2 by the coordinate torus and a real skew matrix |
| Symmetry | Coordinate rotations survive the twist |
| Dimension | The inherited spin Dirac spectrum gives dimension 2r−1 |
| Classification | Twist products of weights a,b by exp(πi aᵀΘb) |
| Realization | The sphere relation Σ zⱼ* zⱼ = 1 survives |

**G** A scalar character must respect all pairwise phases. **T** The twist is a bicharacter on torus weights. **Cn** Use the isospectral representation of NQ10. **Sch** The weight decomposition tracks the deformed product.

**Check.** At r=2 a nontrivial commutation phase forces one coordinate to vanish at a character. The Dirac counting exponent remains three.

## NQ10

**Connes--Landi manifolds and quantum spheres** · O19-010 · MSC2020 58B34 46L87

Connes–Landi isospectral deformation · [T36](FAMILIES_31_45.md#t36) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | Fix a closed spin manifold with an effective isometric action of a torus of rank at least two and a compatible spin lift, using a cover when needed |
| Symmetry | Twist the smooth weight algebra as in NQ09 |
| Dimension | The Dirac eigenvalue counting exponent stays equal to the real manifold dimension |
| Classification | Specify the torus action and cocycle along with the original spin geometry |
| Realization | Deform the representation on spinors and retain D |

**G** Test the twisted multiplication in the represented algebra. **T** Associativity follows from the cocycle identity. **Cn** A bounded commutator with D is a Lipschitz condition. Smoothness needs every iterated commutator with (1+D²)^(1/2) to be bounded. **Sch** The triple defines an analytic K-homology class for the deformed algebra.

**Check.** For S⁴ in ℂ² × ℝ the two phase rotations leave the real coordinate invariant. It stays central and the exponent stays four.

## NQ16

**quantum $G_2$ spaces (framework-dependent)** · O19-016 · MSC2020 58B34 46L87

A seven-dimensional example with invariant G₂ form · [T36](FAMILIES_31_45.md#t36) · [T37](FAMILIES_31_45.md#t37) · [T38](FAMILIES_31_45.md#t38)

| Principle | Model under review |
|---|---|
| Structure | On the flat seven-torus with periodic spinors choose the constant positive form e¹²³+e¹⁴⁵+e¹⁶⁷+e²⁴⁶−e²⁵⁷−e³⁴⁷−e³⁵⁶. Twist translations in the first two directions |
| Symmetry | Translations preserve the form. Flat holonomy is trivial |
| Dimension | Seven is the flat spectral dimension |
| Classification | This project example keeps a classical invariant tensor in the torus-deformed differential calculus. It asserts no general definition of quantum G₂ holonomy |
| Realization | Use the central translation-invariant coframe with twisted coefficients |

**G** Test the deformed derivations on Fourier modes. **T** The classical tensor stabilizer is compact G₂. **Cn** Use the flat triple of NQ05. **Sch** The differential graded algebra retains a closed three-form.

**Check.** Every coframe factor has weight zero and zero exterior derivative. The displayed form and its constant Hodge dual remain closed. Compare the distinct quantum symmetry in NQ24.

**References.** Rieffel, *C∗-algebras associated with irrational rotations*, Gayral et al., [Moyal Planes are Spectral Triples](https://arxiv.org/abs/hep-th/0307241), and Connes and Landi, [Noncommutative Manifolds, the Instanton Algebra and Isospectral Deformations](https://arxiv.org/abs/math/0011194). NQ16 applies the torus construction to a chosen flat example.
