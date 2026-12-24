# Y09–Y10, Y18–Y20 and Y22 · Schemes and their test points

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Y-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Dimensions are Krull unless specified. Analytic comparisons use complex points after choosing a complex realization.

## Y09

**schemes** · O10-009 · MSC2020 14A15

Schemes over a fixed base S · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Locally ringed spaces locally isomorphic to spectra of commutative rings, with a structure map to S. Arrows commute with it |
| Symmetry | Automorphisms over S |
| Dimension | Record absolute dimension and fiber dimensions separately |
| Classification | Yoneda recovers an S-scheme from its functor of points on S-schemes |
| Realization | Restriction to affine probes suffices by gluing. Passing to the underlying topology forgets nilpotents |

**G** Test schemes can carry infinitesimal directions. **T** For quasi-compact quasi-separated X, scheme maps T → X correspond to cocontinuous tensor functors from quasi-coherent sheaves on X to those on T. **Cn** Complex points alone forget nilpotents. **Sch** Quasi-coherent modules glue on affine covers.

**Check.** Spec k and Spec k[ε]/(ε²) each have one point. A dual-number probe distinguishes them because ε may map to any scalar multiple of ε in a k-algebra endomorphism.

## Y10

**affine and projective schemes** · O10-010 · MSC2020 14A15 14A05

Affine schemes over Spec R · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Spectra of commutative unital R-algebras with maps over Spec R |
| Symmetry | Coordinate algebra automorphisms act contravariantly |
| Dimension | Dimension of the coordinate ring, possibly infinite |
| Classification | Anti-equivalent to commutative R-algebras via global sections and Spec |
| Realization | A ring map A → B induces Spec B → Spec A |

**G** An A-valued equation is tested by its image under all R-algebra maps from A. **T** The unit object of the module category has endomorphism ring A. **Cn** A complex realization needs a base map. **Sch** Quasi-coherent sheaves correspond to modules.

**Check.** A principal open D(f) has coordinate ring A localized at f. A test map factors through it exactly when f maps to a unit.

## Y22

**affine and projective schemes** · O10-010 · MSC2020 14A15 14N05

Projective schemes over S · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Here require a closed immersion into some ℙⁿ over S. Compare by S-isomorphism unless an embedding is explicitly marked |
| Symmetry | Automorphisms need not preserve a chosen polarization |
| Dimension | Fiber dimensions can differ from ambient projective dimension |
| Classification | Embedded flat families with fixed Hilbert polynomial are parametrized by the appropriate Hilbert scheme over a field |
| Realization | Forget the immersion to retain a proper S-scheme |

**G** A test scheme carries a family of closed subschemes in the embedded problem. **T** A chosen ample line bundle supplies tensor powers. **Cn** Complex projective points give a compact analytic space over ℂ. **Sch** The homogeneous ideal sheaf retains nonreduced equations.

**Check.** The subscheme X₁²=0 in ℙ¹ over k has one supporting point and local ring k[t]/(t²). Its length is two. The embedding definition allows such examples.

## Y18

**$\operatorname{Spec}R$** · O10-018 · MSC2020 14A15 13B30

Spectrum of a commutative unital ring · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Prime ideals with basic opens D(f) and structure sheaf given there by localization. Ring homomorphisms act by contraction of primes |
| Symmetry | Ring automorphisms induce scheme automorphisms |
| Dimension | Supremum of lengths of strict chains of primes |
| Classification | The locally ringed space recovers R as global sections |
| Realization | A point 𝔭 gives a map from Spec κ(𝔭) and has local ring R localized at 𝔭 |

**G** Maps T → Spec R correspond to ring maps R → Γ(T,𝒪). **T** The unit in R-modules recovers R. **Cn** An arbitrary ring has no chosen C*-norm. **Sch** Stalks distinguish local behavior.

**Check.** For ℤ the prime (0) specializes to each (p). Maps ℤ[x] → 𝔽ₚ sending x to different residues give different test points over the same base prime.

## Y19

**$\mathbb A^n$** · O10-019 · MSC2020 14A15 14R10

Relative affine n-space · [T26](FAMILIES_16_30.md#t26) · [T15](FAMILIES_01_15.md#t15)

| Principle | Model under review |
|---|---|
| Structure | Over Spec R use Spec R[x₁,…,xₙ]. Over S obtain the relative model by base change from ℤ |
| Symmetry | Scheme automorphisms include polynomial changes beyond the affine group for n≥2, and for n=1 when S has nonzero nilpotent functions |
| Dimension | Relative n. The affine line over ℤ has total dimension two |
| Classification | The represented functor sends T over S to n global functions on T |
| Realization | Identifies with a standard open of Y20 after selecting one homogeneous coordinate |

**G** Dual numbers test infinitesimal coordinate changes. **T** The linear action comes from a free rank n module. **Cn** Complex points over ℂ give ℂⁿ. **Sch** Base change preserves the affine-space model.

**Check.** In ℤ[x] the chain (0) ⊊ (p) ⊊ (p,x) has length two, attaining the polynomial-ring dimension over a Noetherian domain of dimension one. The fiber over (p) is an affine line.

## Y20

**$\mathbb P^n$** · O10-020 · MSC2020 14N05 14A15

Relative projective n-space · [T26](FAMILIES_16_30.md#t26) · [T15](FAMILIES_01_15.md#t15)

| Principle | Model under review |
|---|---|
| Structure | Projective space over S with its universal invertible quotient of the trivial rank n+1 bundle. Use S-morphisms |
| Symmetry | PGL acts by projective transformations |
| Dimension | Relative n. Over ℂ the complex points have real dimension 2n |
| Classification | A T-point is a line bundle on T with n+1 generating sections, modulo compatible isomorphism |
| Realization | Over a field this is a one-dimensional quotient, equivalently a line in the dual space |

**G** On a chart where one section generates, ratios give Y19 coordinates. **T** Linear actions descend modulo scalars. **Cn** The analytic space over ℂ is compact. **Sch** Local trivializations glue by invertible transition functions.

**Check.** The identity on ℙ¹ over a field corresponds to 𝒪(1) with two coordinate sections. A pair of global scalar functions cannot represent this map because all such functions are constant. Compare the line convention in [J12](OBJECTS_07_AFFINE.md#j12).

**Evidence.** See the Stacks Project, [Projective space](https://stacks.math.columbia.edu/tag/01ND), and Hartshorne, *Algebraic Geometry*, II.2–II.5. The projective convention here uses a finite trivial ambient bundle. See [Y01 and Y21](OBJECTS_10_VARIETIES.md) for integral finite-type models over fields.
