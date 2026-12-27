# Q04 · Exceptional groups, homogeneous spaces and lattices

[Coverage](COVERAGE_MATRIX.md) · [Dimension conventions](COVERAGE_MATRIX.md#dimension-conventions) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The bold heading preserves the source bundle. Each example below names the measurement or explains why it stays unplaced. ZD numbers refer to Q03. MSC2020 tags in the heading collect the row codes in order of first use, primary first. G tests families, T tensor structure, Cn operator models and Sch categorical coefficients.

## FL15

**14 — Compact $G_2$ Lie group — Exceptional algebraic group** · Q04-015 · MSC2020 22E15 17A75 20G41

[T23](FAMILIES_16_30.md#t23) · [T22](FAMILIES_16_30.md#t22) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general an exceptional algebraic group over a field k is a smooth connected affine group over k that is semisimple of type G₂, F₄, E₆, E₇ or E₈ over an algebraic closure. Its dimension over k is 14, 52, 78, 133 or 248, so fourteen means type G₂. The groups of type G₂ over k are the automorphism groups Aut(C) of the octonion algebras C over k. These are the unital algebras of dimension eight, associativity not required, that carry a quadratic form N with nondegenerate polar form and N(xy)=N(x)N(y). Aut(C) and Aut(C′) are isomorphic exactly if C and C′ are. Aut(C) is split if C has zero divisors. Otherwise C is a division algebra and Aut(C) has no proper parabolic subgroup over k. Over algebraically closed, finite and non-Archimedean local fields only the split group occurs. Over ℝ and over ℚ there are two. Over ℝ the algebra 𝕆 of [SX19](SUPPLEMENTAL_08_TOPOLOGY.md#sx19) gives compact G₂ as group of real points, and the split octonions give the split group. For the other four types see [FL19](CLASSIFIERS_04_EXCEPTIONAL.md#fl19). The table takes the compact and the split group.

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

**Range.** In general an exceptional homogeneous variety over a field k is a smooth variety with an action of an exceptional group G ([FL15](CLASSIFIERS_04_EXCEPTIONAL.md#fl15)) that is transitive over an algebraic closure. If it has a k-point with stabilizer H, a closed subgroup scheme, it is G/H. For smooth H it is projective exactly if H is parabolic ([W06](OBJECTS_11_FLAGS.md#w06)) and affine exactly if the identity component of H is reductive. Without a k-point it is a form of such a quotient. Over an algebraically closed field only E₆/P₁ and the dual E₆/P₆ are quotients of dimension 16 by parabolic subgroups. The affine variety F₄/Spin₉ also has dimension 16. Over ℂ it is the complexification of the compact plane 𝕆P², and it is the complement of the hyperplane section F₄/P₄ in E₆/P₁. So F₄ has two orbits on E₆/P₁, of dimensions 16 and 15. The plane 𝕆P² is also the set of real points of a real form of E₆/P₁. The group is then the real form of E₆ of real rank two with maximal compact subgroup F₄. The table takes 𝕆P² and E₆/P₁ over ℂ.

| Principle | Floor review |
|---|---|
| Structure | Take the compact Cayley plane as a homogeneous space |
| Symmetry | The compact isotropy group is Spin(9) |
| Dimension | Subtract Lie dimensions for the smooth quotient |
| Classification | Specify the form of the exceptional group and stabilizer |
| Realization | A projective algebraic model has its own scalar field |

| Example | MSC2020 | Convention | Placement or qualification |
|---|---|---|---|
| Compact octonionic projective plane 𝕆P² | 53C35 17C40 | ZD02 | F₄/Spin(9) has real dimension sixteen. The idempotent model uses the exceptional Jordan algebra. The points and lines of the plane stand in [J14](OBJECTS_07_AFFINE.md#j14). |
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
| Niemeier lattices and their classification | 11H55 11H56 | ZD04 | Each rank 24. The number 24 of classes counts points and gives no 24-dimensional moduli space. [SX36](SUPPLEMENTAL_08_COMPLEX.md#sx36) defines three moduli problems attached to these lattices. |

**G** Test for roots by looking for squared norm two. **T** Orthogonal sums add ranks. **Cn** Theta series count norm shells. **Sch** The isometry group retains data lost by the set of classes.

**Placement.** Show the lattice, real ambient space and classification separately.

**Loss.** A discrete lattice has covering dimension zero. The finite list of classes also has dimension zero in the discrete topology.

**Check.** The Leech lattice has no roots. The orthogonal sum of three E₈ root lattices has rank 24 and 720 roots. They occupy the same ambient floor.

## FL19

**52, 78, 133, 248 — Compact $F_4,E_6,E_7,E_8$ Lie groups — Corresponding exceptional algebraic groups (dimension over base field)** · Q04-019 · MSC2020 20G41 22E15

[T23](FAMILIES_16_30.md#t23) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general an algebraic group of type F₄, E₆, E₇ or E₈ over a field k is a smooth connected affine group that is semisimple of this type over an algebraic closure. For each root datum ([W16](OBJECTS_11_ROOTS.md#w16)) there is exactly one split group over k. Types F₄ and E₈ have one datum. E₆ and E₇ have two, the simply connected one with center μ₃ or μ₂ and the adjoint one with trivial center. The split group that corresponds to a compact group K has the root datum of K. For k=ℂ it is the complexification of K. So a choice between the two compact groups of [W18](OBJECTS_11_GROUPS.md#w18) also fixes the algebraic group. All other groups of these types are forms of the split ones ([W21](OBJECTS_11_ROOTS.md#w21)) and have the same dimension over k. The groups of type F₄ are the automorphism groups of Albert algebras. Over a finite field each split group of type E₆ has one further form, and the other types have none. Over ℝ each root datum of type F₄, E₆, E₇, E₈ has 3, 5, 4, 3 forms, and exactly one of them is compact. The table takes the compact and the split groups.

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

**Sources.** Bourbaki, *Lie Groups and Lie Algebras*, chapters IV–VI, Baez, [The Octonions](https://arxiv.org/abs/math/0105155), and Conway and Sloane, *Sphere Packings, Lattices and Groups*, chapter 16. Springer and Veldkamp, *Octonions, Jordan Algebras and Exceptional Groups* (2000), for groups over a field. Yokota, [Exceptional Lie groups](https://arxiv.org/abs/0902.0431), for the compact groups. Pazourek, Tuček and Franek, [Hyperplane section 𝕆ℙ²₀ of the complex Cayley plane as the homogeneous space F₄/P₄](https://arxiv.org/abs/1006.3407) (2011), and Qiu, [Plücker coordinates and the Rosenfeld planes](https://arxiv.org/abs/2401.07735) (2024), for the orbits of F₄ on E₆/P₁. Compare [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09).
