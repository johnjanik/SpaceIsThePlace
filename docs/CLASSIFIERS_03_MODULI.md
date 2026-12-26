# Q03 · Schemes, moduli and virtual dimensions

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ZD records give a dimension convention, its inputs and the permissible Z-axis comparison. The first MSC2020 code is primary. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Each placement is local to its stated hypotheses.

Always name the object being measured. For a family over T the geometric fiber, T itself, a presentation of a moduli problem, its stack, its coarse space and its tangent complex can all receive different values.

## ZD03

**Krull / relative — $\operatorname{Spec}\mathbb Z$ has Krull dimension 1; a smooth elliptic family has relative dimension 1** · Q03-003 · MSC2020 13C15 14A15

Krull dimension · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

| Principle | Dimension convention |
|---|---|
| Structure | Take a scheme with its Zariski topology |
| Symmetry | Reduction preserves the underlying topological space |
| Dimension | Use the supremum of lengths of strict chains of nonempty irreducible closed subsets. Count inclusions. The empty scheme has no such chain, and the supremum counts as −∞ |
| Classification | On affine schemes use chains of prime ideals |
| Realization | A field has Krull dimension zero |

**G** Chains of specializations test the order. **T** No tensor rank enters. **Cn** A normed completion is unnecessary. **Sch** Nilpotents are visible to the structure sheaf beyond these chains.

**Placement.** Record the scheme itself. The height of a chosen prime is a local measurement.

**Loss.** The value misses infinitesimal thickening.

**Check.** In ℤ the chain (0) ⊊ (p) is maximal for every prime p, so Spec ℤ ([U08](OBJECTS_12_POINTS.md#u08)) has dimension one. In ℤ[x] one can append (p,x) after (p), and the Noetherian polynomial dimension theorem gives dimension two.

## ZD17

**Krull / relative — $\operatorname{Spec}\mathbb Z$ has Krull dimension 1; a smooth elliptic family has relative dimension 1** · Q03-003 · MSC2020 14A15 14H52

Smooth relative dimension · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a smooth morphism f of locally Noetherian schemes and a point of its source |
| Symmetry | Base change preserves the relative dimension at lifted points |
| Dimension | Use the locally constant rank of the relative differential sheaf, equal to the local geometric fiber dimension |
| Classification | State a single integer for a pure relative dimension |
| Realization | An elliptic scheme E → S is smooth of relative dimension one |

**G** Test on geometric fibers. **T** Top relative forms are exterior powers of the differential bundle. **Cn** No spectral triple enters. **Sch** Relative differentials commute with base change here.

**Placement.** Attach the value to the arrow. Outside the smooth case state a separate fiber convention.

**Loss.** Relative dimension alone omits the dimension of S.

**Check.** For E a complex elliptic curve, E × ℙ¹ → ℙ¹ has total dimension two and relative dimension one. Projection to Spec ℂ instead gives relative dimension two.

## ZD25

**Krull / relative — $\operatorname{Spec}\mathbb Z$ has Krull dimension 1; a smooth elliptic family has relative dimension 1** · Q03-003 · MSC2020 11G05 14F40 14G40

One elliptic curve through several realizations · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44) · [T17](FAMILIES_16_30.md#t17)

| Principle | Dimension convention |
|---|---|
| Structure | Fix an elliptic curve over ℚ, an embedding of an algebraic closure of ℚ into ℂ and a regular proper flat integral model over Spec ℤ |
| Symmetry | Changes of basis preserve realization rank |
| Dimension | The curve has Krull dimension one. The model has Krull dimension two. Complex points form a real surface of complex dimension one |
| Classification | Each value belongs to a specified incarnation |
| Realization | First algebraic de Rham cohomology over ℚ and geometric first étale cohomology over ℚℓ both have rank two |

**G** Base change and passage to complex points are different operations. **T** The nth tensor power of either first cohomology has rank 2ⁿ over its own coefficient field. **Cn** A metric is extra input for a Laplacian. **Sch** Comparison of the realizations requires appropriate scalar extension.

**Placement.** Keep the model, curve, analytic manifold, coefficient and classifier linked by named maps. Never overwrite the dimension of one with that of another.

**Loss.** Rank alone cannot recover periods or a Galois action.

**Check.** For n=3 the tensor rank in the sense of vector dimension is eight. The elliptic stack over ℂ has dimension one. Neither changes the real surface dimension two.

## ZD07

**Virtual — Derived geometry and obstruction theories** · Q03-007 · MSC2020 14A30 14D15

Virtual dimension of a derived zero locus · [T34](FAMILIES_31_45.md#t34) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general let X be a derived scheme or derived Artin stack over a field, locally of finite presentation in the derived sense, so that its cotangent complex is perfect. At a point x the virtual dimension is Σ(−1)ⁱ dim Hⁱ(T_x) for the tangent complex T_x. This number is locally constant. Degree −1 holds infinitesimal automorphisms, degree 0 tangent directions, and positive degrees obstructions. For a smooth Artin stack it is the dimension of [ZD08](CLASSIFIERS_03_MODULI.md#zd08), so −dim G for BG. A classical scheme has such a number by itself exactly if it is a local complete intersection, by a theorem of Avramov, and it is then the local dimension. Otherwise one chooses a perfect obstruction theory. [ZD26](CLASSIFIERS_03_MODULI.md#zd26) defines it on a scheme or Deligne–Mumford stack, and the virtual dimension is its rank. Negative values come from automorphisms, as for B𝔾_m, or from excess equations, as for the origin of the line met with itself in [DC01](OBJECTS_16_DERIVED.md#dc01). Both have the value −1 and are nonempty. The table takes the derived zero locus of a section.

| Principle | Dimension convention |
|---|---|
| Structure | Take a section of a rank-r vector bundle on a smooth d-fold over a field. Use its derived zero locus |
| Symmetry | Quasi-isomorphisms preserve the Euler rank of the perfect tangent complex |
| Dimension | At a zero use the two-term tangent complex in degrees 0 and 1. Its Euler rank is d−r |
| Classification | The differential is the derivative of the section. Kernel gives tangent directions and cokernel the obstruction space of this model |
| Realization | A transverse zero has ordinary local dimension d−r |

**G** Square-zero tests yield infinitesimal directions. **T** Ranks add for direct sums of perfect complexes. **Cn** No analytic Fredholm operator is presupposed. **Sch** The enhancement retains the obstruction term.

**Placement.** Require the specified derived structure or perfect obstruction theory. Never substitute the Euler rank for the observed family dimension without justification.

**Loss.** Truncation can forget excess equations. A nonzero obstruction space need not produce actual obstructions.

**Check.** The zero section of a rank-two bundle on the affine line gives the whole line classically. The derivative is zero, so its virtual dimension is 1−2=−1. The same line with its ordinary smooth structure has virtual dimension one.

## ZD08

**Stack — $\dim BG=-\dim G$ for smooth algebraic group over a field** · Q03-008 · MSC2020 14D23 14A20

Dimension of an algebraic quotient stack · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Dimension convention |
|---|---|
| Structure | Take a smooth algebraic group G acting on a pure-dimensional finite-type scheme R over a field |
| Symmetry | Stabilizers remain part of the stack |
| Dimension | The atlas R → [R/G] has relative dimension dim G, so stack dimension is dim R − dim G. For empty R the stack is empty and gets −∞ as in [ZD03](CLASSIFIERS_03_MODULI.md#zd03) |
| Classification | More generally use local atlas dimension minus relative atlas dimension, see [ST05](OBJECTS_15_ALGEBRAIC.md#st05) for a pure-dimensional atlas of constant relative dimension |
| Realization | At R a point the stack is BG |

**G** A test scheme carries a torsor and an equivariant map. **T** Representations give associated bundles. **Cn** A transformation algebra would be a further realization. **Sch** Descent retains stabilizers even for a single geometric class.

**Placement.** Use the algebraic stack convention and name the base field. Negative values are legitimate here.

**Loss.** The topological classifying space has a different dimension problem.

**Check.** BGLₙ has dimension −n². For a finite étale group Γ the stack BΓ has dimension zero even with nontrivial inertia.

## ZD20

**Stack — $\dim BG=-\dim G$ for smooth algebraic group over a field** · Q03-008 · MSC2020 14H60 14D23 14H10

Bundle and curve classifier dimensions · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a smooth projective connected curve C of genus g over an algebraically closed field and connected reductive G |
| Symmetry | Infinitesimal automorphisms of P contribute H⁰(C,ad P) |
| Dimension | The bundle stack, reviewed over ℂ in [MD12](OBJECTS_17_CURVES.md#md12) and for GLₙ over every field in [ST22](OBJECTS_15_ALGEBRAIC.md#st22), has dimension (g−1) dim G, independent of the degree of P |
| Classification | The tangent complex RΓ(C,ad P)[1] gives h¹−h⁰. The adjoint bundle has degree zero and H² vanishes on the curve |
| Realization | Riemann–Roch evaluates this difference |

**G** A point is a bundle while C is held fixed. **T** The adjoint representation supplies the deformation bundle. **Cn** An analytic gauge presentation requires separate choices. **Sch** Shifting puts infinitesimal automorphisms in degree −1.

**Placement.** Store the fixed curve, bundle, bundle stack and varying-curve stack separately. Non-quasi-compactness alone does not imply infinite local dimension.

**Loss.** Tangent directions by themselves exceed the stack dimension by h⁰(C,ad P), which can be zero.

**Check.** For GL₂ at genera 0,1,2,3,10 the dimensions are −4,0,4,8,36. By contrast varying the curve itself at g=3 gives dimension 3g−3=6 for the curve stack. Every underlying curve has dimension one.

## ZD21

**Stack — $\dim BG=-\dim G$ for smooth algebraic group over a field** · Q03-008 · MSC2020 14L30 14D22 14D23

Geometric quotient versus ambient and stack dimensions · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Dimension convention |
|---|---|
| Structure | Take a smooth group acting on an irreducible variety with a geometric quotient on a dense invariant open |
| Symmetry | Let s be generic stabilizer dimension on that open |
| Dimension | Generic orbit dimension is dim G−s. The quotient dimension is dim R−dim G+s by the fiber dimension theorem |
| Classification | Specify the geometric quotient hypothesis. A categorical quotient may collapse distinct orbit closures |
| Realization | On that open the difference from ZD08 is s |

**G** Check actual fibers before subtracting orbit dimensions. **T** Invariant functions need not separate orbits. **Cn** No operator completion is assumed. **Sch** A coarse class suppresses the stabilizer group.

**Placement.** Identify the presentation, locus and quotient type before comparing parameters. Do not apply the generic orbit formula unconditionally to GIT.

**Loss.** The dimension difference only detects the size of continuous stabilizers, missing finite automorphisms.

**Check.** Let the multiplicative group act trivially on the affine line. Ambient, stack and geometric quotient dimensions are 1,0,1. For scalar multiplication on the affine plane the nonzero locus has geometric quotient ℙ¹, whereas the affine invariant ring of the whole plane consists of constants.

**Sources.** [Stacks Project, dimension at a point of a stack](https://stacks.math.columbia.edu/tag/0AFN), [quotient stacks and classifying stacks](https://stacks.math.columbia.edu/tag/0AFR), [relative fiber dimension](https://stacks.math.columbia.edu/tag/0DRG), Behrend and Fantechi, [The intrinsic normal cone](https://arxiv.org/abs/alg-geom/9601010), Toën and Vezzosi, [Homotopical algebraic geometry II](https://arxiv.org/abs/math/0404373) (2008), for derived stacks, Avramov, [Locally complete intersection homomorphisms and a conjecture of Quillen on the vanishing of cotangent homology](https://arxiv.org/abs/math/9909192) (1999), for perfect cotangent complexes, and the [arithmetic and bundle examples](DIMENSIONS.md). See [CL08](CLASSIFIERS_01_MODULI.md#cl08) for the genus restriction g ≥ 2 on the unmarked curve formula.

## ZD26

**Virtual — Derived geometry and obstruction theories** · Q03-007 · MSC2020 14D15 14C17 14A30 14N35

Perfect obstruction theory on a classical space · [T34](FAMILIES_31_45.md#t34) · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classifier review |
|---|---|
| Structure | X is a scheme or Deligne–Mumford stack locally of finite type over a field k, with cotangent complex L_X. An obstruction theory is a map φ: E → L_X in the derived category, with hⁱ(E) zero for i > 0 and coherent for i = 0 and −1, such that h⁰(φ) is an isomorphism and h⁻¹(φ) is surjective. It is perfect if E is locally a complex of vector bundles E⁻¹ → E⁰ in degrees −1 and 0 |
| Symmetry | Two theories are identified by an isomorphism E ≅ E′ in the derived category that commutes with the maps to L_X. Adding a complex 𝒪 → 𝒪 with the identity changes nothing |
| Dimension | The virtual dimension is rk E⁰ − rk E⁻¹. At a point x it equals dim T_x − dim Ob_x, where T_x and Ob_x are h⁰ and h¹ of the dual of the fiber of E. It is locally constant, and every component of X through x has at least this dimension |
| Classification | The number belongs to the pair (X,E). The same X can carry theories of different rank. Theories of the same rank can differ too: on ℙ¹ the zero maps L → Ω for line bundles L of different degrees are inequivalent, and all have rank 0 |
| Realization | The zero locus X of a section s of a vector bundle V of rank r on a smooth M of dimension d has the theory V^∨ → Ω_M on X, given by the derivative of s. Its rank is d−r |

**G** Let T′ be an affine scheme, T the closed subscheme of an ideal J with J²=0, and g: T → X. The obstruction to an extension of g to T′ lies in Ext¹(g*E,J) and vanishes exactly if g extends. The extensions then form a torsor under Hom(g*E,J). **T** Theories on X and Y add to one on X × Y, and the ranks add. **Cn** In analysis the index of a linearized elliptic equation plays the part of the virtual dimension. E itself is algebraic and comes without an operator. **Sch** E lives on X and sees only the first two cohomology sheaves of L_X. Some authors map E to the truncation of L_X in degrees −1 and 0 only. For perfect E this is the same datum on affine X, and the virtual class uses no more. The first cohomology of the dual of E vanishes exactly if X is smooth of dimension rk E.

A quasi-smooth derived scheme or Deligne–Mumford stack gives a perfect obstruction theory on its classical truncation, by restriction of its cotangent complex. The rank is then the virtual dimension of [ZD07](CLASSIFIERS_03_MODULI.md#zd07). Near a k-point x of a scheme X every perfect obstruction theory has the form of the Realization row up to a complex 𝒪ᵐ → 𝒪ᵐ with the identity: X is closed in a smooth M of dimension dim T_x, E⁰ is Ω_M on X, and E⁻¹ maps onto I/I² for the ideal I of X. So dim Ob_x equations define X near x.

On an Artin stack E can have a third term E¹, which accounts for infinitesimal automorphisms. The virtual dimension is then rk E⁰ − rk E⁻¹ − rk E¹, and BG with G smooth has −dim G.

**Placement.** Name the pair (X,E). The number can be negative while X is nonempty, and it need not be the dimension of X. If X is of finite type, the virtual class of (X,E) lies in the Chow group of dimension rk E, with rational coefficients for a stack. So it is zero if the rank is negative.

**Evidence.** Behrend and Fantechi, [The intrinsic normal cone](https://arxiv.org/abs/alg-geom/9601010) (1997), for the definition, the criterion by square-zero extensions and the virtual class. Schürg, Toën and Vezzosi, [Derived algebraic geometry, determinants of perfect complexes, and applications to obstruction theories for maps and complexes](https://arxiv.org/abs/1102.1150) (2015), for derived structures. Poma, [Virtual classes of Artin stacks](https://arxiv.org/abs/1211.4339) (2015), and Aranha and Pstrągowski, [The intrinsic normal cone for Artin stacks](https://arxiv.org/abs/1909.07478) (2024), for three-term theories.

**Loss.** The number forgets E. A point and the double point x²=0 in the line both get 0 from one equation each, and the obstruction space is 0 in the first case and one-dimensional in the second. E forgets the structure sheaf of a derived scheme that induces it.

**Check.** On the line X=𝔸¹ take E=(𝒪ʳ → Ω_X) with the zero map and φ the identity in degree 0. Since L_X=Ω_X, both conditions hold for every r, and the virtual dimension is 1−r. The case r=2 is the Check of [ZD07](CLASSIFIERS_03_MODULI.md#zd07) with value −1. For stable maps over ℂ of genus g and class β to a smooth projective variety V of dimension n the standard theory has rank (1−g)(n−3)+∫_β c₁(V). For lines in ℙ² this gives 2, the dimension of the dual plane. For g=2, n=4 and c₁(V)=0 it gives −1.
