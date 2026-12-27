# Q06 · Arithmetic curves, towers and modifications

[Coverage](COVERAGE_MATRIX.md#langlands-components) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

Keep the finite-field curve, the Shimura datum and the local field in separate records. A leg is a location for a modification. A level is a choice of additional structure. Neither counts the dimension of the resulting classifier.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## LC01

**Global function-field shtukas — Drinfeld--Lafforgue geometry and global correspondences over function fields** · Q06-001 · MSC2020 11G09 14G15 11F70

Global shtukas for split reductive G on a smooth projective geometrically connected curve over 𝔽q · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Langlands component |
|---|---|
| Structure | Chain bounded modifications at moving legs and identify the last bundle with the first pulled back by Frobenius on the test base |
| Symmetry | Level away from the legs controls Hecke symmetries |
| Dimension | Each independent leg contributes a curve coordinate before modification and closing conditions |
| Classification | Use the fiber product of the iterated Hecke stack with the Frobenius graph |
| Realization | With ℓ prime to q use shtuka cohomology and excursion operators |

**G** Vary the legs and bundles together. **T** Dual-group representations label modifications. **Cn** Hecke operators act on automorphic functions. **Sch** Keep the complex over the leg space.

**Comparison.** Theorem. In Vincent Lafforgue’s cuspidal setting excursion characters yield semisimple global parameters compatible with unramified Satake data. For a nonsplit connected reductive group over the function field take a smooth affine group scheme with connected fibers over the curve as integral model. The definition of a shtuka stays the same. With legs in the open set where this group scheme is reductive, representations of the L-group label the modifications, and the parameters take values in the L-group. A level structure on a finite subscheme N of the curve is a trivialization over N of the first bundle that is compatible with the modifications and the Frobenius identification, with all legs outside N.

**Loss.** A semisimple parameter alone leaves multiplicities unresolved.

**Check.** For Gₘ modifications adding x then subtracting y have net degree zero. A single degree-one addition cannot close because base Frobenius preserves fiber degree. Degree balance alone does not construct the identification.

## LC02

**Local $p$-adic shtukas — Local Frobenius modifications** · Q06-002 · MSC2020 14G45 14L05

One-leg mixed-characteristic local shtuka · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Langlands component |
|---|---|
| Structure | Fix a local field, group, framing class b, bound μ and untilt leg |
| Symmetry | Framing symmetries act by self-quasi-isogenies |
| Dimension | The bound μ controls the relative position. At one leg the cell of a dominant μ has dimension ⟨2ρ,μ⟩ for 2ρ the sum of positive roots |
| Classification | Compare the framed bundle and the trivial bundle away from the leg with the specified modification |
| Realization | Use the diamond of bounded modifications with chosen level |

**G** Test on perfectoid families. **T** Representations turn G-data into vector bundles. **Cn** A group action alone supplies no trace formula. **Sch** Use the relative curve construction.

**Comparison.** Construction. Forget the framing and record the local lattice position in a chosen trivialization. Compare [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21) and [AM16](OBJECTS_18_SHTUKAS.md#am16). In general let E be a non-Archimedean local field with residue field 𝔽_q and 𝒢 a smooth affine group scheme over 𝒪_E with reductive generic fiber. For a perfectoid space S over 𝔽_q a local shtuka is a 𝒢-torsor 𝒫 over S ×̇ Spa 𝒪_E with an isomorphism φ*𝒫 → 𝒫 away from finitely many legs, meromorphic along them, for the q-Frobenius φ of S. The modifications of [LC01](CLASSIFIERS_06_ARITHMETIC.md#lc01) go the other way, from the bundle to its pullback. For S = Spa(R,R⁺) with pseudouniformizer ϖ the space S ×̇ Spa 𝒪_E is the locus [ϖ] ≠ 0 in Spa W_{𝒪_E}(R⁺), see [LC05](CLASSIFIERS_06_ARITHMETIC.md#lc05). A leg S → Spd 𝒪_E is an untilt of S over 𝒪_E. It may lie in characteristic p, and E = 𝔽_q((z)) is the function-field case.

**Loss.** One lattice position cannot recover the framing. If the trivialization is only a basis at the leg, Frobenius descent is lost too.

**Check.** For GL₁ the lattices ξⁿ B⁺dR at a geometric leg have relative exponent n for a uniformizer ξ. A fixed b and bound need not allow every exponent.

## LC03

**Shimura varieties/towers — Arithmetic cohomology and automorphic realization** · Q06-003 · MSC2020 14G35 11G18

Shimura datum (G,X) with sufficiently small compact open finite-adelic level K · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Langlands component |
|---|---|
| Structure | Use the canonical model over the reflex field as in [AM06](OBJECTS_18_SHIMURA.md#am06) |
| Symmetry | Changing level gives Hecke correspondences |
| Dimension | Complex dimension comes from X at finite level |
| Classification | Complex points are G(ℚ) orbits on X × G(𝔸f)/K |
| Realization | Étale cohomology carries Galois actions and the tower of [AM11](OBJECTS_18_SHIMURA.md#am11) carries Hecke actions |

**G** Moduli interpretations depend on the datum. **T** Hodge tensors can constrain the group. **Cn** Hecke convolution acts on suitable realizations. **Sch** Specify compact supports and coefficients.

**Comparison.** Construction. For K′ contained in K the map from level K′ to K forgets level. Pullback goes the other way on ordinary cohomology. For every compact open K the double coset space is a normal quasi-projective variety, open in its projective Baily–Borel compactification, and the quotient stack keeps its stabilizers. If the variety is compact, Matsushima’s formula writes its complex cohomology as the sum over automorphic representations π of m(π) H*(𝔤,K∞;π∞) ⊗ π_f^K, with K∞ the stabilizer of a point of X. In the noncompact case the same sum over the discrete spectrum gives the intersection cohomology of the compactification.

**Loss.** Cohomology in a fixed degree need not see all automorphic representations.

**Check.** Full level 6 on a complex elliptic curve induces level 3 by doubling its ordered basis. Both open modular curves have dimension one.

## LC04

**Rapoport--Zink spaces — Local deformation and uniformization** · Q06-004 · MSC2020 14L05 14D15 14G20

Basic Lubin–Tate case of Rapoport–Zink theory · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Langlands component |
|---|---|
| Structure | Deform a one-dimensional formal group of height h over an algebraically closed residue field with framing quasi-isogeny on the special fiber |
| Symmetry | Self-quasi-isogenies change the framing |
| Dimension | A fixed local deformation chart has relative formal dimension h−1 over Witt vectors |
| Classification | Separate the formal moduli problem from its generic fiber and level tower |
| Realization | The generic fiber provides local analytic geometry |

**G** Test nilpotent thickenings. **T** Extra tensors change the deformation problem. **Cn** A tower action needs a representation space. **Sch** Compare the generic fiber with local shtukas in the corresponding datum.

**Comparison.** Theorem. Lubin–Tate deformation theory gives h−1 formal parameters, see [AM12](OBJECTS_18_LOCAL.md#am12), and [AM07](OBJECTS_18_LOCAL.md#am07) has the space for a p-divisible group of every height and dimension. Global uniformization requires compatible global data and a specified completion. In general fix a p-divisible group over an algebraically closed field of characteristic p with the action of an order and a polarization where wanted. The Rapoport–Zink space is the formal scheme that classifies its deformations with a quasi-isogeny on the special fiber, compatible with these structures and with Kottwitz’s determinant condition on the Lie algebra. After base change to the integers of the completed maximal unramified extension of the local reflex field, the completion of an integral model of a PEL Shimura variety along its basic locus is a quotient of such a space, times the prime-to-p level data, by the rational points of an inner form of the group.

**Loss.** A local chart omits global identifications and prime-to-p level.

**Check.** Height two gives one parameter. The closed residue point still has dimension zero.

## LC05

**Fargues--Fontaine curve — Geometric base for local theory** · Q06-005 · MSC2020 14G45 14H60

Schematic Fargues–Fontaine curve for algebraically closed perfectoid tilt and p-adic coefficient field · [T29](FAMILIES_16_30.md#t29) · [T27](FAMILIES_16_30.md#t27)

| Principle | Langlands component |
|---|---|
| Structure | Choose a uniformizer π of E and embed its residue field 𝔽_q in F. Let Y be the space of [Z17](OBJECTS_13_CURVES.md#z17) with W(𝒪_F) ⊗ 𝒪_E over W(𝔽_q) in place of W(𝒪_F), and let φ_q act on it by x ↦ x^q on 𝒪_F and trivially on 𝒪_E. Take Proj of the graded ring whose degree d ≥ 0 piece consists of the analytic functions f on Y with φ_q(f) = π^d f |
| Symmetry | Bundle automorphisms survive passage to the bundle stack |
| Dimension | The schematic curve has Krull dimension one |
| Classification | Vector bundles split into stable slope pieces in this setting |
| Realization | An untilt over the coefficient field supplies a divisor for modification |

**G** For S = Spa(R,R⁺) perfectoid over 𝔽_q with pseudouniformizer ϖ let W_{𝒪_E}(R⁺) be W(R⁺) ⊗ 𝒪_E over W(𝔽_q) for p-adic E and R⁺[[π]] for E = 𝔽_q((π)). The relative curve X_S is the quotient by φ_q of the locus Y_S where π[ϖ] ≠ 0 in Spa W_{𝒪_E}(R⁺), with φ_q induced by x ↦ x^q on R⁺ and trivial on 𝒪_E. **T** Tensoring line bundles adds degrees. **Cn** On the isocrystal slopes are valuations of Frobenius eigenvalues, and no Hilbert space spectrum enters. **Sch** The relative bundle stack supports the local spectral action.

**Comparison.** Theorem. Isocrystal classes classify bundle isomorphism classes here. An isocrystal of slope λ gives a bundle of slope −λ, as in [Z19](OBJECTS_13_DESCENT.md#z19). The family theory requires more than the set of classes.

**Loss.** Total degree and rank forget the slope decomposition.

**Check.** O(1) ⊕ O(−1) and O² have rank two and degree zero. Only the second is semistable.

### Sources and related records

[Vincent Lafforgue](https://arxiv.org/abs/1209.5352) · [Fargues–Scholze](https://arxiv.org/abs/2102.13459) · Scholze and Weinstein, *Berkeley Lectures on p-adic Geometry* (2020) · Fargues and Fontaine, *Courbes et fibrés vectoriels en théorie de Hodge p-adique* (2018) · Borel and Wallach, *Continuous Cohomology, Discrete Subgroups, and Representations of Reductive Groups* (2000) · Borel and Casselman, *L²-cohomology of locally symmetric manifolds of finite volume* (1983) · Looijenga, *L²-cohomology of locally symmetric varieties* (1988) · Saper and Stern, *L₂-cohomology of arithmetic varieties* (1990) · Rapoport and Zink, *Period Spaces for p-divisible Groups* (1996) · [Shimura levels](OBJECTS_18_SHIMURA.md) · [Local deformation](OBJECTS_18_LOCAL.md) · [Shtuka models](OBJECTS_18_SHTUKAS.md)
