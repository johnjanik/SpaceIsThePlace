# Analytic stacks, arc-descent and Berkovich motives

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DC-IDs distinguish models of O16 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

DC10 fixes the light condensed convention for analytic rings. DC12 uses the Banach-ring arc-site of Scholze’s Berkovich motives. These tests differ from the v-site in [Z08](OBJECTS_13_DESCENT.md#z08). Neither occurrence of the word analytic by itself selects a site.

## DC10

**analytic stacks** · O16-010 · MSC2020 18F20 46M15 18N60

Affine analytic stacks in the Clausen–Scholze setting · [T35](FAMILIES_31_45.md#t35) · [T34](FAMILIES_31_45.md#t34) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Use an analytic ring A with its underlying light condensed ring and the specified symmetric monoidal localization onto complete modules D(A). Record both pieces. Use the associated analytic affine as the stack example. |
| Symmetry | Equivalences respect the analytic structure, including the class of complete modules. |
| Dimension | The analytic coefficient category supplies no automatic Krull or manifold dimension. |
| Classification | Compare affine presentations by equivalences of analytic rings in this convention. A general stack also requires the chosen analytic descent theory. |
| Realization | For an affine, the assignment of complete coefficients gives the first categorical level in the comparison to [DC11](OBJECTS_16_OPERATIONS.md#dc11). |

**G** On an analytic affine test B use the space of analytic ring maps from A to B. **T** The completed tensor product and unit belong to the input. A field-valued fiber functor is extra data. **Cn** Completeness in this sense does not provide a complex C*-norm. **Sch** Pullback along an analytic ring map uses extension of scalars and the target completion.

**Check.** Applying the completion localization twice gives the same result as once. For a complete object the localization unit is an equivalence. This is a check on the coefficient functor, not a criterion that classifies all analytic stacks.

## DC12

**arc-stacks** · O16-012 · MSC2020 18F10 14G22 18N60

Small arc-stacks on Banach rings · [T33](FAMILIES_31_45.md#t33) · [T28](FAMILIES_16_30.md#t28) · [T34](FAMILIES_31_45.md#t34)

| Principle | Model under review |
|---|---|
| Structure | Use small sheaves of spaces for the arc-topology on opposite Banach rings. A family A → B_i covers if finitely many induced maps of Berkovich spectra jointly surject onto ℳ(A). Fix size bounds for tests. |
| Symmetry | Self-equivalences respect all restriction maps and coherent descent. |
| Dimension | Distinguish the topology of ℳ(A) from cohomological dimensions of coefficient functors. |
| Classification | Use equivalence after arc-sheafification. This topology is not subcanonical. |
| Realization | The affine arc-sheaf ℳ_arc(A) is the sheafification of the functor of bounded ring maps out of A. The ordinary spectrum ℳ(A) supplies the cover test. |

**G** On Banach field probes one may extend the field to lift a map through a covering family. **T** A lift of a seminorm does not determine a tensor fiber functor on motivic coefficients. **Cn** A multiplicative seminorm is different from a state on a complex operator algebra. **Sch** Arc-hypersheaves of complexes on the slice over X supply the ambient coefficients of DC17.

**Check.** Let A be a Banach field with an added square-zero variable ε, using the sum norm on the two coefficients. Every multiplicative seminorm kills ε. The quotient by ε is an arc-cover, although its map on rings has a nonzero kernel.

## DC17

**arc-stacks** · O16-012 · MSC2020 14F42 14C15 18G80

Berkovich motivic coefficients on a small arc-stack X · [T44](FAMILIES_31_45.md#t44) · [T35](FAMILIES_31_45.md#t35) · [T45](FAMILIES_31_45.md#t45)

| Principle | Model under review |
|---|---|
| Structure | Begin with arc-hypersheaves valued in the derived category of abelian groups. Take the finitary, ball-invariant objects as effective coefficients, then tensor-invert the Tate object ℤ(1). |
| Symmetry | Equivalences of the base induce equivalences of the resulting coefficient categories. |
| Dimension | Cohomological degree and Tate twist are separate indices. Neither determines the analytic dimension of X. |
| Classification | Finitary here tests filtered colimits of strictly totally disconnected Banach rings. Ball invariance compares a test Y over X with its relative closed unit ball. |
| Realization | The result is the presentable stable category D_mot(X). Record the transition from effective to stabilized coefficients. |

**G** Evaluate a candidate effective object on Y and pull back along its ball projection. **T** The invertible Tate twist supplies a tensor operation. A motivic Galois group would require additional reconstruction data. **Cn** No spectral triple is extracted by the ball-invariance condition. **Sch** In the six-functor formalism of the cited paper, exceptional operations use the allowed class of maps. For an open immersion j, extension by zero is left adjoint to restriction.

**Check.** For a ball-invariant coefficient, the two sections zero and one of the unit ball give homotopic restriction maps because both invert pullback along the projection. The two sections themselves are still distinct on an ordinary nontrivial field.

**References.** Clausen and Scholze, [Analytic Stacks](https://people.mpim-bonn.mpg.de/scholze/AnalyticStacks.html), and Scholze, [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), lecture IX, on the analytic-ring comparison. DC10 covers the affine input. General analytic stack presentations need further review. For DC12 and DC17 see Scholze, [Berkovich Motives](https://people.mpim-bonn.mpg.de/scholze/BerkovichMotives.pdf), Definitions 1.1–1.2, 1.11, 3.1 and Proposition 9.4.
