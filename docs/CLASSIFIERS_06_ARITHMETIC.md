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

**Comparison.** Theorem. In Vincent Lafforgue’s cuspidal setting excursion characters yield semisimple global parameters compatible with unramified Satake data.

**Loss.** A semisimple parameter alone leaves multiplicities unresolved.

**Check.** For Gₘ modifications adding x then subtracting y have net degree zero. A single degree-one addition cannot close because base Frobenius preserves fiber degree. Degree balance alone does not construct the identification.

## LC02

**Local $p$-adic shtukas — Local Frobenius modifications** · Q06-002 · MSC2020 14G45 14L05

One-leg mixed-characteristic local shtuka · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Langlands component |
|---|---|
| Structure | Fix a local field, group, framing class b, bound μ and untilt leg |
| Symmetry | Framing symmetries act by self-quasi-isogenies |
| Dimension | The bound controls relative position independently of bundle rank |
| Classification | Compare the framed bundle and the trivial bundle away from the leg with the specified modification |
| Realization | Use the diamond of bounded modifications with chosen level |

**G** Test on perfectoid families. **T** Representations turn G-data into vector bundles. **Cn** A group action alone supplies no trace formula. **Sch** Use the relative curve construction.

**Comparison.** Construction. Forget the framing and record the local lattice position in a chosen trivialization. Compare [CL21](CLASSIFIERS_01_SHTUKAS.md#cl21).

**Loss.** One lattice position cannot recover the framing or Frobenius descent.

**Check.** For GL₁ the lattices ξⁿ B⁺dR at a geometric leg have relative exponent n for a uniformizer ξ. A fixed b and bound need not allow every exponent.

## LC03

**Shimura varieties/towers — Arithmetic cohomology and automorphic realization** · Q06-003 · MSC2020 14G35 11G18

Shimura datum (G,X) with sufficiently small compact open finite-adelic level K · [T27](FAMILIES_16_30.md#t27) · [T26](FAMILIES_16_30.md#t26)

| Principle | Langlands component |
|---|---|
| Structure | Use the canonical model over the reflex field |
| Symmetry | Changing level gives Hecke correspondences |
| Dimension | Complex dimension comes from X at finite level |
| Classification | Complex points are G(ℚ) orbits on X × G(𝔸f)/K |
| Realization | Étale cohomology carries Galois actions and the tower carries Hecke actions |

**G** Moduli interpretations depend on the datum. **T** Hodge tensors can constrain the group. **Cn** Hecke convolution acts on suitable realizations. **Sch** Specify compact supports and coefficients.

**Comparison.** Construction. For K′ contained in K the map from level K′ to K forgets level. Pullback goes the other way on ordinary cohomology.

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

**Comparison.** Theorem. Lubin–Tate deformation theory gives h−1 formal parameters. Global uniformization requires compatible global data and a specified completion.

**Loss.** A local chart omits global identifications and prime-to-p level.

**Check.** Height two gives one parameter. The closed residue point still has dimension zero.

## LC05

**Fargues--Fontaine curve — Geometric base for local theory** · Q06-005 · MSC2020 14G45 14H60

Schematic Fargues–Fontaine curve for algebraically closed perfectoid tilt and p-adic coefficient field · [T29](FAMILIES_16_30.md#t29) · [T27](FAMILIES_16_30.md#t27)

| Principle | Langlands component |
|---|---|
| Structure | Keep the field pair and the curve construction |
| Symmetry | Bundle automorphisms survive passage to the bundle stack |
| Dimension | The schematic curve has Krull dimension one |
| Classification | Vector bundles split into stable slope pieces in this setting |
| Realization | An untilt supplies a divisor for modification |

**G** Use relative curves to vary the tilt. **T** Tensoring line bundles adds degrees. **Cn** Slope is independent of an operator spectrum. **Sch** The relative bundle stack supports the local spectral action.

**Comparison.** Theorem. Isocrystal classes classify bundle isomorphism classes here. The family theory requires more than the set of classes.

**Loss.** Total degree and rank forget the slope decomposition.

**Check.** O(1) ⊕ O(−1) and O² have rank two and degree zero. Only the second is semistable.

### Sources and related records

[Vincent Lafforgue](https://arxiv.org/abs/1209.5352) · [Fargues–Scholze](https://arxiv.org/abs/2102.13459) · [Shimura levels](OBJECTS_18_SHIMURA.md) · [Local deformation](OBJECTS_18_LOCAL.md) · [Shtuka models](OBJECTS_18_SHTUKAS.md)
