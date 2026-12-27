# N13–N16 and N27 · Cones and exceptional holonomy

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

N-IDs identify models. O-IDs index source mentions. The first MSC2020 code is primary. G covers test objects, T tensor reconstruction, Cn operator-algebraic data and Sch categorical coefficients. Each comparison uses the hypotheses in its record.

## N13

**quaternionic-Kähler** · O08-013 · MSC2020 53C26 53C29

Quaternionic-Kähler geometry · [T22](FAMILIES_16_30.md#t22) · [T13](FAMILIES_01_15.md#t13)

| Principle | Model under review |
|---|---|
| Structure | Riemannian 4m-manifolds with m ≥ 2 and a parallel rank-three subbundle of endomorphisms locally spanned by orthogonal quaternionic triples. Compare by isometries preserving the subbundle |
| Symmetry | Holonomy contained in Sp(m)Sp(1) |
| Dimension | Real 4m. The four-dimensional convention is separate and asks for Einstein metrics with W₊=0 in the orientation of the triples, called self-dual in the opposite orientation |
| Classification | Allow the hyperkähler case. Only the quaternionic span must be parallel |
| Realization | The unit sphere in each span gives an associated twistor bundle |

**G** Local triples are frames of the span. **T** Sp(1) rotations mix the three local generators. **Cn** No distinguished scalar operator recovers the span here. **Sch** Transition functions glue the rank-three bundle.

**Check.** Quaternionic projective space ℍP³ has real dimension twelve and positive scalar curvature with its standard metric. It cannot be hyperkähler because hyperkähler metrics are Ricci-flat.

## N14

**Sasakian** · O08-014 · MSC2020 53C25 53D10

Sasakian geometry via a cone · [T19](FAMILIES_16_30.md#t19) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Riemannian M equipped with a compatible complex structure on the cone (0,∞) × M making dr²+r²g Kähler. Maps preserve the cone structure and radius |
| Symmetry | Structure-preserving isometries preserve the Reeb field |
| Dimension | Base real 2n+1 and cone real 2n+2 |
| Classification | Fixing the cone complex structure fixes more than a contact distribution |
| Realization | At r=1 the complex image of r∂ᵣ gives a Reeb direction. Its metric dual is a contact form |

**G** Radial slices recover rescaled metrics. **T** Cone holonomy lies in U(n+1). **Cn** The Reeb field generates a flow on a compact base. **Sch** Transverse data glue in foliation charts.

**Check.** The cone on the unit round S²ⁿ⁺¹ identifies with punctured ℂⁿ⁺¹. Multiplication by i sends each radial vector to the circle direction of the Hopf action.

## N15

**3-Sasakian** · O08-015 · MSC2020 53C25 53C26

3-Sasakian geometry · [T19](FAMILIES_16_30.md#t19) · [T22](FAMILIES_16_30.md#t22)

| Principle | Model under review |
|---|---|
| Structure | Choose an ordered hyperkähler triple on the metric cone. Arrows preserve the triple and radius |
| Symmetry | The three Reeb fields generate the local Lie algebra of Sp(1) up to conventions |
| Dimension | Real base 4m−1 and cone 4m |
| Classification | The triple determines a sphere of Sasakian structures on the base |
| Realization | Choose one cone complex structure to obtain N14 |

**G** The three radial images are orthogonal on the unit slice. **T** Cone holonomy lies in Sp(m). **Cn** A chosen Reeb flow yields one family of operators. **Sch** Transverse quotients can require orbifold coefficients.

**Check.** The round S⁷ has cone ℍ² minus zero. The unit quaternions act freely with quotient ℍP¹ ≅ S⁴. Fiber dimension three plus base dimension four gives seven.

## N16

**$G_2$ and $\operatorname{Spin}(7)$ manifolds** · O08-016 · MSC2020 53C29 53C10

Positive three-forms and torsion-free G₂ structures · [T22](FAMILIES_16_30.md#t22)

| Principle | Model under review |
|---|---|
| Structure | A smooth three-form φ pointwise equivalent to the compact G₂ model, the constant form written out in [NQ16](OBJECTS_19_DEFORMATIONS.md#nq16). [SG09](CLASSIFIERS_02_HOLONOMY.md#sg09) counts the parameters of such forms. Use diffeomorphisms preserving φ |
| Symmetry | Frame stabilizer G₂, dimension 14 |
| Dimension | Real base dimension seven |
| Classification | The torsion-free test is dφ=0 and d(★φ)=0 with the induced metric and orientation. Equivalently ∇φ=0 |
| Realization | The form induces a metric and cross product. [H02](DIMENSIONS.md) is the parallel case |

**G** Adapted frames test the algebraic orbit condition. **T** The parallel form constrains holonomy to G₂. **Cn** Metric operators alone are not asserted to recover φ. **Sch** Both differential tests are local.

**Check.** The constant model on a flat seven-torus passes both tests but has trivial metric holonomy. A nonconstant conformal scaling exp(3f)φ remains positive while acquiring derivative 3 exp(3f) df∧φ, nonzero where df is nonzero.

## N27

**$G_2$ and $\operatorname{Spin}(7)$ manifolds** · O08-016 · MSC2020 53C29 53C10

Admissible Cayley forms and torsion-free Spin(7) structures · [T22](FAMILIES_16_30.md#t22)

| Principle | Model under review |
|---|---|
| Structure | A four-form Ω pointwise in the GL(8,ℝ) orbit of the standard Cayley form, which [SG13](CLASSIFIERS_02_HOLONOMY.md#sg13) writes out. [SG10](CLASSIFIERS_02_HOLONOMY.md#sg10) counts the parameters of such forms. Compare by form-preserving diffeomorphisms |
| Symmetry | Frame stabilizer Spin(7), dimension 21 |
| Dimension | Real base dimension eight |
| Classification | For an admissible form, closure dΩ=0 is equivalent to ∇Ω=0. Full Spin(7) holonomy requires additional evidence |
| Realization | The induced metric and orientation make Ω self-dual. [H04](DIMENSIONS.md) records the parallel case |

**G** Frame tests must precede the differential test. **T** A parallel Cayley form constrains holonomy. **Cn** The induced Hodge star gives a self-duality check. **Sch** Local compatible forms define the reduction.

**Check.** The model orbit has dimension 64−21=43 whereas four-forms in eight dimensions form a 70-dimensional vector space. Closure alone cannot establish admissibility. A constant Cayley form on a flat torus again gives proper holonomy containment.

**Evidence.** See Boyer–Galicki, *Sasakian Geometry*, their survey [3-Sasakian manifolds](https://arxiv.org/abs/hep-th/9810250) for the definition by a hyperkähler metric cone, and Joyce, *Compact Manifolds with Special Holonomy*, chapters on G₂ and Spin(7). The dimensions of groups, form orbits, manifolds and cones describe different objects.
