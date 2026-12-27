# Y09–Y10, Y18–Y20, Y22 and Y31 · Schemes and their test points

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

**Range.** In general X is projective over S if it has a closed immersion over S into ℙ(E) for a quasi-coherent sheaf E of finite type on S. This is the definition of EGA. The table takes E=𝒪ⁿ⁺¹, the definition of Hartshorne, which is a special case. Both agree if S is quasi-compact and has an ample invertible sheaf L, for example if S is affine or quasi-projective over an affine scheme. Then some twist of E by a power of L is a quotient of 𝒪ⁿ⁺¹, and twists do not change ℙ(E). They differ for the disjoint union of all ℙⁿ, n ≥ 0, over a disjoint union of points Spec k, since no single ℙᴺ contains every ℙⁿ. A third notion asks for the first one locally on S and is weaker. Hironaka's proper threefold that is not projective has a map to a projective one with this property. All three imply proper. Without a named base a projective scheme is projective over a field or a ring, where the first two notions agree. Maps are morphisms over S. The table takes a trivial bundle.

| Principle | Model under review |
|---|---|
| Structure | Here require a closed immersion into some ℙⁿ over S. Compare by S-isomorphism unless an embedding is explicitly marked |
| Symmetry | Automorphisms need not preserve a chosen polarization |
| Dimension | Fiber dimensions can differ from ambient projective dimension |
| Classification | Embedded flat families with fixed Hilbert polynomial are parametrized by the Hilbert scheme of [MD02](OBJECTS_17_FUNCTORS.md#md02) over every locally Noetherian base S |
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

**Evidence.** See the Stacks Project, [Projective space](https://stacks.math.columbia.edu/tag/01ND), and Hartshorne, *Algebraic Geometry*, II.2–II.5. The projective convention here uses a finite trivial ambient bundle, and EGA II, 5.5, has the general one. The statement on tensor functors in Y09 is a theorem of Brandenburg and Chirvasitu, [Tensor functors between categories of quasi-coherent sheaves](https://arxiv.org/abs/1202.5147). Hilbert schemes are constructed in Grothendieck, *Techniques de construction et théorèmes d'existence en géométrie algébrique IV : les schémas de Hilbert*, Séminaire Bourbaki 221 (1961). See [Y01 and Y21](OBJECTS_10_VARIETIES.md) for integral finite-type models over fields.

## Y31

**schemes** · O10-009 · MSC2020 13E10 14A15 14B10

Artinian schemes · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | The spectrum of a commutative Artinian ring A, with maps of schemes. Equivalently a Noetherian scheme whose points are all closed, or a finite disjoint union of spectra of local Artinian rings |
| Symmetry | Ring automorphisms of A in reverse. They permute points with isomorphic local rings and can move nilpotents over a fixed point |
| Dimension | Krull dimension zero if nonempty. The finer number is the length ℓ(A)=Σ ℓ(A_x) over the points. If A is finite over a field k, then dim_k A=Σ ℓ(A_x)[κ(x):k] |
| Classification | Two are isomorphic exactly if the rings are. A is the product of its local rings A_x, each with a nilpotent maximal ideal and residue field κ(x). Points, residue fields and lengths do not determine A |
| Realization | A finite discrete space with the ring A_x at the point x. X has nilpotents exactly if some A_x is not a field. The reduced scheme is the disjoint union of the spectra of the κ(x) |

**G** Spectra of local Artinian rings with a fixed residue field are the tests of infinitesimal deformation theory. A map from one to a scheme Y is a point of Y with a local ring map from its local ring. **T** Vector bundles on X have one rank at each point and are free there, so X and its reduced scheme have the same isomorphism classes. The endomorphism ring of the unit bundle is A and keeps the nilpotents. **Cn** For A finite over ℂ the continuous functions on the points form ℂⁿ with n the number of points. A equals this algebra exactly if X is reduced. **Sch** Coherent sheaves on X are the A-modules of finite length. Étale sheaves on X and on its reduced scheme agree.

Three neighboring notions differ. Dimension zero alone is weaker: the spectrum of k[x₁,x₂,…]/(x₁²,x₂²,…) has one point and is not Noetherian. Finite over a field k is stronger: Spec k(t) is Artinian and not finite over k. Finite étale over k is stronger again and means that every A_x is a finite separable field extension of k. An infinite disjoint union of nonempty Artinian schemes is locally Artinian and not affine. [FL02](CLASSIFIERS_04_LOW.md#fl02) compares Artinian schemes with other spaces of dimension zero.

Over an algebraically closed field k there are finitely many isomorphism classes of commutative k-algebras A of dimension n exactly if n ≤ 6.

**Evidence.** Grothendieck and Dieudonné, EGA I, 6.2.1, for the definition. Atiyah and Macdonald, *Introduction to Commutative Algebra* (1969), chapter 8, for the structure of Artinian rings. Schlessinger, *Functors of Artin rings* (1968). Poonen, *Isomorphism types of commutative algebras of finite rank over an algebraically closed field* (2008).

**Check.** Spec ℤ/4 and Spec 𝔽₂[ε]/(ε²) have one point each, the residue field 𝔽₂ and length two. They are not isomorphic, since 1+1 is nonzero in ℤ/4 only. The fibers of x ↦ x² on the affine line over ℚ at 0, 1 and 2 are the spectra of ℚ[x]/(x²), ℚ × ℚ and ℚ(√2). They have one, two and one points. The length is 2, 2 and 1, and the dimension over ℚ is 2 each time.
