# Q04 · Exceptional groups, homogeneous spaces and lattices

[Coverage](COVERAGE_MATRIX.md) · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The bold heading preserves the source bundle. Each example below names the measurement or explains why it stays unplaced. ZD numbers refer to Q03. MSC2020 tags in the heading collect the row codes in order of first use, primary first. G tests families, T tensor structure, Cn operator models and Sch categorical coefficients.

## FL15

**14 — Compact $G_2$ Lie group — Exceptional algebraic group** · Q04-015 · MSC2020 22E15 17A75 20G41

[T23](FAMILIES_16_30.md#t23) · [T22](FAMILIES_16_30.md#t22) · [T26](FAMILIES_16_30.md#t26)

| Principle | Floor review |
|---|---|
| Structure | Use the compact automorphism group of the octonions or a smooth split group of type G₂ |
| Symmetry | The compact group preserves multiplication and norm |
| Dimension | Its Lie algebra has rank two and twelve roots after complexification |
| Classification | Distinguish real forms and base fields |
| Realization | Act on the imaginary octonions to obtain the seven-dimensional representation |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Compact G₂ | 22E15 17A75 | ZD02 | Real group dimension 14. |
| Split algebraic G₂ | 20G41 | ZD03 | Algebraic dimension 14. Its complex points have real dimension 28. |

**G** Test the group by its stabilizer action. **T** The invariant positive three-form selects compact G₂. **Cn** The group and representation give different Hilbert spaces of functions. **Sch** Representations supply associated bundles.

**Placement.** Use fourteen for the group, seven for its tangent representation in FL09.

**Loss.** Lie rank alone does not determine dimension.

**Check.** The stabilized three-form orbit has dimension 49−14=35. The underlying representation remains seven-dimensional.

## FL16

**16 — Cayley/octonionic projective plane $\mathbb{OP}^2$ — Exceptional homogeneous varieties** · Q04-016 · MSC2020 53C35 17C40 14M17 20G41

[T23](FAMILIES_16_30.md#t23) · [T13](FAMILIES_01_15.md#t13) · [T26](FAMILIES_16_30.md#t26)

| Principle | Floor review |
|---|---|
| Structure | Take the compact Cayley plane as a homogeneous space |
| Symmetry | The compact isotropy group is Spin(9) |
| Dimension | Subtract Lie dimensions for the smooth quotient |
| Classification | Specify the form of the exceptional group and stabilizer |
| Realization | A projective algebraic model has its own scalar field |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Compact octonionic projective plane 𝕆P² | 53C35 17C40 | ZD02 | F₄/Spin(9) has real dimension sixteen. The idempotent model uses the exceptional Jordan algebra. |
| Complex Cayley plane | 14M17 20G41 | ZD02 | E₆/P₁ in Bourbaki numbering has complex dimension 16 and real dimension 32. The opposite minuscule node gives the dual presentation. |

**G** Test at the identity coset. **T** The real spin module of Spin(9) models its tangent space. **Cn** Invariant Laplacians depend on the metric. **Sch** The stabilizer representation gives the tangent bundle.

**Placement.** Keep the compact real and projective complex models on separate axes.

**Loss.** The name Cayley plane can hide a change of field and homogeneous presentation.

**Check.** The compact quotient has dimension 52−9·8/2=16. The complex projective Cayley plane uses a different group and parabolic.

## FL17

**24 — Leech lattice ambient geometry — Niemeier lattices and associated moduli** · Q04-017 · MSC2020 11H31 11H06 11H55 11H56

[T03](FAMILIES_01_15.md#t03) · [T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Floor review |
|---|---|
| Structure | Fix a positive definite even unimodular integral lattice of rank 24 |
| Symmetry | Integral isometries preserve the norm and roots |
| Dimension | Rank equals the dimension of the real span |
| Classification | The Niemeier classification gives 24 isometry classes including the Leech lattice |
| Realization | Tensoring with ℝ gives a Euclidean space |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Leech lattice | 11H31 11H06 | Ambient rank | Real span dimension 24, minimum nonzero squared norm four. |
| Niemeier lattices and their classification | 11H55 11H56 | ZD04 | Each rank 24. The number 24 of classes counts points and gives no 24-dimensional moduli space. |

**G** Test for roots by looking for squared norm two. **T** Orthogonal sums add ranks. **Cn** Theta series count norm shells. **Sch** The isometry group retains data lost by the set of classes.

**Placement.** Show the lattice, real ambient space and classification separately.

**Loss.** A discrete lattice has covering dimension zero. The finite list of classes also has dimension zero in the discrete topology.

**Check.** The Leech lattice has no roots. The orthogonal sum of three E₈ root lattices has rank 24 and 720 roots. They occupy the same ambient floor.

## FL19

**52, 78, 133, 248 — Compact $F_4,E_6,E_7,E_8$ Lie groups — Corresponding exceptional algebraic groups (dimension over base field)** · Q04-019 · MSC2020 20G41 22E15

[T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

| Principle | Floor review |
|---|---|
| Structure | Choose a compact simple group or a smooth split simple group of the given type |
| Symmetry | The adjoint representation differentiates conjugation |
| Dimension | Dimension equals Lie rank plus number of roots |
| Classification | Global central quotients can have identical Lie dimensions |
| Realization | Compact real and split algebraic dimensions agree numerically for each type |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| F₄ | 20G41 22E15 | ZD02 ZD03 | 4+48=52. Complex group as a real manifold 104. |
| E₆ | 20G41 22E15 | ZD02 ZD03 | 6+72=78. Complex group as a real manifold 156. |
| E₇ | 20G41 22E15 | ZD02 ZD03 | 7+126=133. Complex group as a real manifold 266. |
| E₈ | 20G41 22E15 | ZD02 ZD03 | 8+240=248. Complex group as a real manifold 496. |

**G** Base extension to ℂ preserves algebraic dimension. **T** The adjoint module has the given dimension. **Cn** The Laplacian on a compact form acts on a different space. **Sch** Changing the group form can change its representation category.

**Placement.** In each row use real dimension for the compact form and dimension over the field for the split algebraic group. Double only for the underlying real manifold of the complex group.

**Loss.** The number alone forgets the center and real form. For 78 it also forgets the type, since Spin(13) and compact Sp(6) have the dimension and rank of E₆.

**Check.** For E₈ the adjoint representation has dimension 248. Its root lattice has rank eight, and a four-manifold carrying its intersection form is a third object.

**Sources.** Bourbaki, *Lie Groups and Lie Algebras*, chapters IV–VI, Baez, [The Octonions](https://arxiv.org/abs/math/0105155), and Conway and Sloane, *Sphere Packings, Lattices and Groups*, chapter 16. Compare [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09).
