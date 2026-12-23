# Q01 · Algebraic families and stacks

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

CL records state a classification claim with its domain and equivalence relation. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

Use schemes T over ℂ and pullback along T′ → T. Stack values are groupoids with descent. A represented set-valued functor retains its behavior on all tests, including nonreduced ones. A coarse space need not represent the original family problem.

## CL16

**Principal $G$-bundles — $BG$** · Q01-006 · MSC2020 14D23 18F20

Algebraic classifying stack · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Classification claim |
|---|---|
| Structure | Let G be a smooth affine algebraic group of finite type. Use fppf G-torsors |
| Symmetry | The trivial torsor has automorphism group G |
| Dimension | The smooth atlas point → BG has relative dimension dim G, so the stack has dimension −dim G |
| Classification | Maps from T to BG form the groupoid of torsors and equivariant isomorphisms |
| Realization | The tautological torsor pulls back to each classified family |

**G** Trivial torsors over a cover glue along a cocycle by descent. **T** Representations of G give vector bundles on BG. **Cn** No analytic completion is prescribed. **Sch** Quasi-coherent sheaves encode algebraic representations.

**Loss.** The map to the coarse point loses stabilizers and nontrivial families.

**Check.** For G the multiplicative group a torsor is a line bundle with zero section removed. On ℙ¹ the bundles of degrees zero and one give distinct torsors despite the same coarse map.

## CL08

**Smooth proper genus-$g$ curves — $\mathcal M_g$** · Q01-008 · MSC2020 14H10 14D23

Unmarked curves, g ≥ 2 · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | Smooth proper geometrically connected genus-g curves over T |
| Symmetry | Isomorphisms over T retain finite automorphisms of fibers |
| Dimension | Fiber dimension one. Stack dimension 3g−3 follows from H¹ of the tangent bundle by Riemann–Roch, with H⁰ and H² zero |
| Classification | The Deligne–Mumford stack of smooth curves carries the universal family |
| Realization | Relative Jacobians give principally polarized abelian families |

**G** Pullback preserves smoothness and genus. **T** First cohomology carries a symplectic pairing. **Cn** Harmonic representatives require an analytic realization. **Sch** The stack supports higher direct images of the universal family.

**Loss.** The coarse map forgets inertia even where coarse and stack dimensions coincide.

**Check.** At genus two the parameter dimension is three. The hyperelliptic involution remains visible on the stack despite having no infinitesimal direction.

## CL09

**Elliptic curves — $\mathcal M_{1,1}$** · Q01-009 · MSC2020 14H52 14H10 14D23

Pointed genus-one curves · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | An elliptic curve is a smooth proper genus-one family with geometrically connected fibers and a chosen section |
| Symmetry | Arrows preserve the section. Inversion survives |
| Dimension | Fiber, stack and coarse j-line each have dimension one over ℂ for different reasons |
| Classification | The stack represents the groupoid of elliptic families with origin |
| Realization | The j-invariant is the map to the coarse affine line |

**G** A pointed family is the pullback of the universal elliptic curve on the stack. **T** The Tate module carries a Weil pairing. **Cn** Complex uniformization permits a lattice description. **Sch** First relative cohomology gives a rank-two local system after analytification.

**Loss.** A single j-value cannot recover twists over a parameter scheme.

**Check.** Over the punctured affine line with coordinate t, descend a constant elliptic curve along s²=t using inversion. Its first homology has monodromy −I around zero while the constant family has I. Their j-maps coincide.

## CL10

**Principally polarized abelian varieties — $\mathcal A_g$** · Q01-010 · MSC2020 14K10 14D23

Principally polarized abelian schemes of relative dimension g ≥ 1 · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | Classify an abelian scheme A and a principal polarization λ to its dual |
| Symmetry | Group isomorphisms must preserve λ. Inversion acts on every fiber |
| Dimension | Object dimension g. Stack dimension g(g+1)/2 seen in symmetric complex period matrices |
| Classification | The stack of principally polarized abelian varieties classifies families up to compatible isomorphism |
| Realization | Full symplectic level N ≥ 3 with chosen pairing gives a fine cover in this setting |

**G** Base change transports λ with A. **T** The polarization induces a perfect alternating pairing on torsion with roots-of-unity values. **Cn** No operator algebra is needed for representability. **Sch** Relative first homology with pairing varies in families.

**Loss.** Forgetting the polarization discards the chosen self-duality.

**Check.** For g=1 the canonical principal polarization recovers CL09. For g=3 the parameter dimension is six while each fiber has dimension three.

## CL11

**Line bundles — Picard schemes/stacks** · Q01-011 · MSC2020 14K30 14D23

Picard stack in degree d on a fixed smooth connected projective curve C of genus g · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | Take line bundles on C × T of fiber degree d |
| Symmetry | Arrows are bundle isomorphisms. Scalar units on T act as automorphisms |
| Dimension | Fiber rank one. Stack dimension g−1 from g deformation directions and one scalar direction |
| Classification | The Picard stack retains the entire family groupoid |
| Realization | It maps to the degree-d Picard scheme of CL17 as a multiplicative-group gerbe |

**G** Pull back on the T factor. **T** Tensor product adds degrees across components. **Cn** No Hilbert structure is required. **Sch** The tautological line bundle lives over C times the stack.

**Loss.** The natural map to the Picard scheme kills scalar inertia.

**Check.** Over ℙ¹ a fixed degree has one geometric class. Its Picard stack is equivalent to the classifying stack of the multiplicative group, of dimension −1.

## CL17

**Line bundles — Picard schemes/stacks** · Q01-011 · MSC2020 14K30 14C22

Relative Picard scheme with a chosen normalization · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Classification claim |
|---|---|
| Structure | Use C as in CL11 with a chosen point c. Rigidify each line bundle along c × T |
| Symmetry | Rigidification removes the scalar automorphisms |
| Dimension | Picard scheme dimension g. Components are indexed by degree |
| Classification | Represent the sheaf of relative line classes modulo pullbacks from T. With c this is equivalent to classifying normalized families up to rigidified isomorphism |
| Realization | A normalized Poincaré line bundle supplies a universal family for this functor |

**G** Normalize L by tensoring with the inverse pullback of its restriction at c. **T** The degree-zero component is the Jacobian under tensor product. **Cn** No operator model assumed. **Sch** Normalizing commutes with pullback of parameters.

**Loss.** Forgetting the unnormalized family loses twists pulled back from T.

**Check.** Over T=ℙ¹ twist a constant family by the pullback of 𝒪(1). Restriction to c detects the change in CL11 while the maps to the Picard scheme coincide.

## CL14

**Closed subschemes of fixed projective family — Hilbert schemes, chosen Hilbert polynomial** · Q01-014 · MSC2020 14C05 14D22

Embedded flat families with fixed Hilbert polynomial · [T26](FAMILIES_16_30.md#t26) · [T45](FAMILIES_31_45.md#t45)

| Principle | Classification claim |
|---|---|
| Structure | Fix projective X → S over ℂ, S locally Noetherian, a relatively very ample line bundle and polynomial P. Use S-schemes T |
| Symmetry | A closed immersion has no nonidentity automorphism over its ambient scheme |
| Dimension | Fiber dimension for nonempty fibers is deg P. Dimension of the parameter scheme varies with the deformation problem |
| Classification | The relative Hilbert scheme represents closed subschemes of X ×_S T flat over T with polynomial P on geometric fibers |
| Realization | Pull back the universal closed subscheme |

**G** Tests include dual numbers to detect first-order embedded deformations. **T** Twisting by the chosen ample bundle defines the polynomial. **Cn** No spectral interpretation assumed. **Sch** The tangent at a complex point over a fixed base point is Hom of the ideal to the structure sheaf of the subscheme in the fixed fiber.

**Loss.** Forgetting the embedding identifies abstractly isomorphic subschemes.

**Check.** The Hilbert scheme of one point in ℙ² is ℙ². Every geometric fiber is an abstract point of dimension zero, with two independent directions of embedded motion.

**References.** The Stacks Project, [Picard scheme of a curve](https://stacks.math.columbia.edu/tag/0B9R) and [Hilbert functor](https://stacks.math.columbia.edu/tag/0CZX), Deligne and Mumford, *The irreducibility of the space of curves of given genus*, and Faltings and Chai, *Degeneration of Abelian Varieties*, chapter I.
