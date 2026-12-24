# Kato fans, cone complexes and Artin fans

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

DG-IDs distinguish models of O14 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Use additive notation for sharp fine saturated monoids P. Sharp means the only unit is 0. For one chart the three constructions below determine the same monoid P. They differ in the geometry they build from it and in the maps that geometry allows.

## DG06

**Kato fans** · O14-006 · MSC2020 14A21 14M25

Kato fan with sharp monoid sheaf · [T31](FAMILIES_31_45.md#t31) · [T03](FAMILIES_01_15.md#t03)

| Principle | Model under review |
|---|---|
| Structure | Glue prime spectra of sharp fine saturated monoids with basic opens obtained by localization followed by quotienting out units. Allow the empty prime ideal. |
| Symmetry | Isomorphisms preserve both specialization and the local sharp monoids. |
| Dimension | For a chart P the maximum length of a face chain is the rank of its group completion. This need not be the dimension of a space carrying the log chart. |
| Classification | A monoid prime has a face as its complement. The stalk at the prime is the sharpening after inverting that face. |
| Realization | For a simple normal crossings pair without branch identifications, the local fan records the boundary strata and their characteristic monoids. |

**G** A map from a chart P to a sharp test monoid has a face as its zero set. The induced map from the stalk at the complementary prime is local. **T** The group completions provide lattices. They omit coefficients along strata. **Cn** Continuous complex functions on a finite specialization chain are constant and lose its order. **Sch** Restriction maps between stalks encode generization by sharpening.

**Check.** For ℕ² the four faces are the origin, two coordinate rays and the whole quadrant. The corresponding stalk ranks are 2,1,1,0. The fan has four points even when a boundary stratum contains infinitely many scheme points.

## DG07

**cone complexes** · O14-007 · MSC2020 14T15 14A21

Integral rational polyhedral cone complex · [T03](FAMILIES_01_15.md#t03) · [T30](FAMILIES_16_30.md#t30) · [T31](FAMILIES_31_45.md#t31)

| Principle | Model under review |
|---|---|
| Structure | Glue cones Hom(P,ℝ≥0) along integral faces, with ℝ≥0 additive. Keep their lattices Hom(Pᵍᵖ,ℤ). Use ordinary cone complexes without self-identifications here. |
| Symmetry | Automorphisms preserve integral structures and attaching maps. |
| Dimension | A chart cone has dimension rank Pᵍᵖ. A fixed positive base value can cut its dimension by one. |
| Classification | Compare integral cone complexes with specified face maps. An embedded fan additionally uses one ambient lattice as in [K16](OBJECTS_01_INCIDENCE.md#k16). |
| Realization | A monoid map P → Q induces a cone map in the reverse direction by precomposition. |

**G** Nonnegative real test values give points. Nonnegative integer values describe integral contact orders. **T** The dual lattice pairing does not select a category of local systems. **Cn** Continuous functions on the support discard the integral lattice. **Sch** Compatible coefficients on faces can be viewed as a diagram over the face category.

**Check.** The chart of [DG14](OBJECTS_14_LOG.md#dg14) yields (a,b) ↦ a+b. Over c positive the closed slice has endpoints (0,c) and (c,0). For an integer c it contains c+1 integral points. Only the interior has both coordinates positive and hence center at the node.

## DG15

**log stacks** · O14-005 · MSC2020 14A21 14D23 14M25

Artin cone and its gluing into an Artin fan · [T31](FAMILIES_31_45.md#t31) · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Over ℂ use the quotient of Spec ℂ[P] by the torus Spec ℂ[Pᵍᵖ] acting by the grading. Give it the descending toric log structure. Glue such charts along face opens in the fan case. |
| Symmetry | Orbits retain torus stabilizers. The rank of the stabilizer equals the codimension of the toric stratum. |
| Dimension | The quotient has stack dimension zero since atlas and torus have equal dimension. The associated real cone can have positive dimension. |
| Classification | The local quotient stack retains boundary symmetries. Its orbit poset drops the stabilizers. |
| Realization | The toric atlas maps to its Artin cone, forgetting the choice of toric framing. |

**G** For P = ℕ a test object is a line bundle with section. A trivialization gives the lift to the affine line. **T** The stabilizer at the zero section acts by integer weights on its representations. **Cn** A complex transformation groupoid retains isotropy after choosing analytic topology. **Sch** Quasi-coherent sheaves on the affine quotient correspond to group-completion-graded modules over ℂ[P].

**Check.** For ℕ² the atlas has dimension two and the quotient has dimension zero. At the origin the stabilizer is the two-dimensional torus. The diagonal monoid map of DG14 corresponds to tensoring the two lines and multiplying their sections.

**References.** Ulirsch, [Functorial tropicalization of logarithmic schemes](https://arxiv.org/abs/1310.6269) and [Non-Archimedean geometry of Artin fans](https://arxiv.org/abs/1603.07589). The axis-exchange example in [DG05](OBJECTS_14_LOG.md#dg05) has branch monodromy. It requires retaining the action or using a generalized cone complex.
