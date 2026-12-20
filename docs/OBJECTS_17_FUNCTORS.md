# Moduli functors, Hilbert and Quot schemes, and Picard classifiers

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

Work over ℂ. For Hilbert and Quot take a fixed projective scheme X with very ample 𝒪(1), a fixed Hilbert polynomial P and locally Noetherian test schemes T. For Picard take a smooth projective connected curve C of genus g with chosen point c.

## MD01

**Moduli spaces and stacks** · O17-001 · MSC2020 14D22 14D23

Fine moduli scheme, moduli stack and coarse space · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Specify objects over T, isomorphisms and pullbacks. A fine scheme represents a set-valued functor. A stack retains descent of objects and arrows. |
| Symmetry | Automorphisms of families appear in the stack. A scheme considered as a stack has trivial inertia. |
| Dimension | Compute dimension separately for the family, the stack and any coarse target. |
| Classification | A coarse moduli map is universal for maps to algebraic spaces and identifies geometric isomorphism classes under the usual algebraically closed field tests. |
| Realization | The identity of a representing scheme gives its universal family by Yoneda. A coarse map alone gives no such conclusion. |

**G** Compare the groupoid of T-families with maps from T to the proposed classifier. **T** Fiber representations detect inertia that may obstruct descent to a coarse target. **Cn** Continuous functions on coarse complex points omit stabilizer representations. **Sch** Descent includes the isomorphisms gluing local objects and the compatibility on triple overlaps.

**Check.** For the order-two constant group H the stack BH has coarse point. Over the punctured affine line the squaring cover is a connected H-torsor and the trivial torsor is disconnected. Both give the same map to the coarse point.

## MD02

**Hilbert schemes** · O17-002 · MSC2020 14C05 14D22

Hilbert scheme of embedded subschemes · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Classify closed subschemes of X × T flat over T with fiber Hilbert polynomial P. |
| Symmetry | An automorphism over the fixed ambient embedding is trivial. Automorphisms of X can still move the subscheme. |
| Dimension | At Z the tangent space is Hom_X(I_Z,𝒪_Z). Its dimension may exceed the local dimension. |
| Classification | The Hilbert scheme represents the family functor. Keep the embedding and polynomial when comparing points. |
| Realization | The universal closed subscheme lies over the Hilbert scheme inside its product with X. |

**G** Dual-number tests give first-order embedded deformations. **T** The universal quotient of 𝒪_X carries the algebra structure of the subscheme. **Cn** The support on complex points cannot detect a nilpotent thickening. **Sch** The universal ideal and structure sheaf fit in a short exact sequence compatible with base change by flatness of the quotient.

**Check.** For P=2 and X a projective line, two distinct points and a doubled point are both allowed. The family x²=t on the affine chart is free of rank two over ℂ[t] with basis 1,x and specializes to the double point. The classifier is Sym²(ℙ¹) ≅ ℙ².

## MD03

**Quot schemes** · O17-003 · MSC2020 14D20 14C05

Grothendieck Quot scheme · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Fix a coherent sheaf F on X. Use coherent quotients of its pullback to X × T, flat over T with fiber Hilbert polynomial P. |
| Symmetry | Automorphisms of F act on quotients. A target automorphism fixing a surjection is the identity. |
| Dimension | For kernel K and quotient Q the tangent space is Hom_X(K,Q). |
| Classification | Identify quotient maps by target isomorphisms commuting with the maps, equivalently by equal kernels. |
| Realization | The universal quotient specializes to the Hilbert family for F=𝒪_X because its kernel is an ideal. |

**G** Pulling back the universal surjection gives the family classified by a test map. **T** A rank-r vector space quotient has a determinant line, giving the Plücker construction in the point case. **Cn** An orthogonal projection onto a representative subspace would require an extra inner product. **Sch** The universal kernel and quotient retain the exact sequence and support deformation calculations.

**Check.** Over a point, rank-two quotients of ℂ⁴ form a four-dimensional Grassmannian. Sending a quotient to its kernel gives the two-plane convention of [W04](OBJECTS_11_FLAGS.md#w04). No preferred complement is needed.

## MD04

**Picard schemes and stacks** · O17-004 · MSC2020 14K30 14H40

Relative Picard scheme in degree d · [T26](FAMILIES_16_30.md#t26) · [T27](FAMILIES_16_30.md#t27)

| Principle | Model under review |
|---|---|
| Structure | For C use the degree-d component of the relative Picard functor. Mod out by pullbacks of lines from T and take fppf sheafification. |
| Symmetry | Pic⁰(C) acts simply transitively on Picᵈ(C). Choosing a degree-d line selects an origin. |
| Dimension | Each component has dimension g with tangent space H¹(C,𝒪_C). |
| Classification | The relative Picard scheme represents this sheaf. Rigidifying at c gives a normalized universal line bundle. |
| Realization | Pic⁰(C) is the Jacobian. The map x ↦ 𝒪(x−c) is the degree-zero Abel map. |

**G** Normalize a family L by tensoring with the pullback of the inverse of its restriction at c. **T** Tensoring lines adds degrees and defines the group law on the degree-zero component. **Cn** Harmonic analysis on the compact complex torus uses the analytic realization. **Sch** The normalized Poincaré line supplies a universal kernel for integral transforms.

**Check.** On ℙ¹ every degree-d component is a point. Its unique geometric class has representative 𝒪(d), with scalar automorphisms retained in MD15.

## MD15

**Picard schemes and stacks** · O17-004 · MSC2020 14K30 14D23

Degree-d Picard stack · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Keep the groupoid of degree-d line bundles on C × T and all their isomorphisms. |
| Symmetry | The inertia group is 𝔾_m acting by scalar multiplication. |
| Dimension | Stack dimension g−1, compared with g for the Picard scheme. |
| Classification | The map to Picᵈ(C) is a 𝔾_m-gerbe neutralized by the normalized universal bundle in this setting. |
| Realization | With the normalization the stack is equivalent to Picᵈ(C) × B𝔾_m. |

**G** Families differing by a line pulled back from T have the same relative class but can represent distinct stack objects. **T** Scalar characters give weights on coefficient bundles. **Cn** Functions on the coarse torus omit these weights. **Sch** The tautological line over the curve times the stack has scalar weight one.

**Check.** On C × ℙ¹ compare a fixed degree-d line pulled back from C with its twist by 𝒪(1) from the second factor. At c their restrictions have different degrees. Both give the same constant Picard scheme map. Compare [ST23](OBJECTS_15_TOPOI.md#st23).

**References.** Grothendieck, *Techniques de construction et théorèmes d’existence en géométrie algébrique IV*, and the Stacks Project on [Quot and Hilbert spaces](https://stacks.math.columbia.edu/download/quot.pdf) and [Picard schemes of curves](https://stacks.math.columbia.edu/tag/0B9R). The relative sheaf here fixes C while varying T. Sheafifying the absolute presheaf of line bundle classes on T itself answers a different question.
