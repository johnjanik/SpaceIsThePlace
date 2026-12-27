# Moduli functors, Hilbert and Quot schemes, and Picard classifiers

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

MD-IDs distinguish models of O17 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

The tables work over ℂ. The Range lines and MD23 name their own base. For Hilbert and Quot take a fixed projective scheme X with very ample 𝒪(1), a fixed Hilbert polynomial P and locally Noetherian test schemes T. For Picard take a smooth projective connected curve C of genus g with chosen point c.

## MD01

**Moduli spaces and stacks** · O17-001 · MSC2020 14D22 14D23

Fine moduli scheme, moduli stack and coarse space · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

**Range.** In general the base is any scheme S. A moduli problem is a stack 𝓜 over S that sends T to the families over T with their isomorphisms and pullbacks. A moduli space of 𝓜 is an algebraic space M over S, often a scheme, with a map 𝓜 → M. It is fine if the map is an equivalence, so that families over T correspond to maps T → M. It is coarse if the map is universal for maps to algebraic spaces and bijective from isomorphism classes to points over every algebraically closed field. More kinds are in use. A good moduli space, or more generally an adequate one, identifies objects over an algebraically closed field k whose closures in 𝓜 ×_S k meet, such as S-equivalent bundles or representations with the same semisimplification. A gauge-theoretic moduli space is the topological space of solutions of a differential equation modulo gauge transformations. [MD23](OBJECTS_17_FUNCTORS.md#md23) defines and separates the kinds. The general notion of a classifier with a universal family stands in [CL23](CLASSIFIERS_01_MODULI.md#cl23). The table takes schemes over ℂ and the first two kinds.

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

**Range.** In general S is a locally Noetherian scheme, such as Spec ℤ, a curve over 𝔽_p or a field, X is projective over S as in [Y22](OBJECTS_10_SCHEMES.md#y22), and 𝒪(1) is very ample over S. For locally Noetherian S-schemes T the functor of the table then uses X ×_S T. By Grothendieck it is represented by a scheme Hilbᴾ(X/S), projective over every affine open part of S and compatible with base change in S. The union over all P does not depend on 𝒪(1). For quasi-projective X one asks that the subschemes are proper over T and gets an open part of the Hilbert scheme of a projective closure. For a separated algebraic space X of finite presentation over S the functor of closed subspaces that are flat and proper over T is an algebraic space (Artin). It need not be a scheme: Hironaka gives a proper smooth threefold X with a free involution σ such that X/σ is no scheme, and X/σ is closed in the space of subschemes of length two. For nonseparated X even an algebraic space need not exist. Tangent space and dimension in the table belong to a fiber over S. The table takes S = Spec ℂ.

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

**Range.** In general S, X, 𝒪(1) and T are as in the Range line of [MD02](OBJECTS_17_FUNCTORS.md#md02), and F is any coherent sheaf on X, flat over S or not. The functor takes coherent quotients of the pullback of F to X ×_S T that are flat over T with Hilbert polynomial P on the fibers. By Grothendieck it is represented by a scheme Quotᴾ(F/X/S), projective over every affine open part of S and compatible with base change in S. For X = S and constant P = r it parametrizes the locally free quotients of F of rank r, a Grassmannian bundle if F is locally free. For S = Spec ℤ, F = ℤ/p and r = 1 it is Spec 𝔽_p. For quasi-projective X the support of the quotient has to be proper over T. For separated algebraic spaces X and sheaves F, both of finite presentation, one gets an algebraic space. The tangent space of the table is that of the fiber over a point of S. If F is flat over S and Ext¹(K,Q) = 0 on this fiber, the scheme is smooth over S at Q. The example ℤ/p, where K = 0, shows that flatness is needed. The table takes S = Spec ℂ.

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

**Range.** In general f: X → S is flat, proper and of finite presentation, and 𝒪_S = f_∗𝒪_X holds after every base change, as it does for geometrically reduced and geometrically connected fibers. The relative Picard functor is the fppf sheaf attached to T ↦ Pic(X ×_S T). By Artin it is an algebraic space. It is a scheme if X is locally projective over S with geometrically integral fibers (Grothendieck), and for every proper scheme over a field (Murre, Oort). For x²+y²=tz² over ℝ[[t]] it is no scheme (Mumford). If f has a section, its T-points are Pic(X_T)/Pic(T). In general the obstruction to a line bundle lies in H²(T,𝔾_m): the conic x²+y²+z²=0 over ℝ has only line bundles of even degree, and its Picard scheme is the constant group ℤ. Over a field the tangent space at 0 is H¹(X,𝒪_X). In characteristic 0 this gives the dimension. In characteristic 2 an Enriques surface with h¹(𝒪)=1 ([Y25](OBJECTS_10_SURFACES.md#y25)) has a Picard scheme of dimension 0. If dim X ≥ 2, classes in the Néron–Severi group replace degrees. The table takes a curve over ℂ with a point c.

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

**Range.** In general f: X → S is flat, proper and of finite presentation. The Picard stack assigns to T the groupoid of line bundles on X_T = X ×_S T with all isomorphisms. It is an algebraic stack, locally of finite presentation over S. The automorphisms of an object over T are the units of Γ(X_T,𝒪). If 𝒪_S = f_∗𝒪_X holds after every base change, these are the units of T, and the stack is a 𝔾_m-gerbe over the Picard space of [MD04](OBJECTS_17_FUNCTORS.md#md04). The gerbe is trivial exactly if the product of X and the Picard space over S carries a universal line bundle, for example if f has a section. For the real conic in MD04 it is not trivial over the point of degree one, where its class is that of the quaternions. Over a field deformations lie in H¹(X,𝒪_X) and obstructions in H²(X,𝒪_X), and the dimension is dim Pic − h⁰(𝒪_X). For every proper curve X, singular or not, H²(X,𝒪_X) vanishes and the dimension is −χ(𝒪_X). For a nodal plane cubic over ℂ it is 0, and Pic⁰ is 𝔾_m. The table takes a smooth curve over ℂ with a point.

| Principle | Model under review |
|---|---|
| Structure | Keep the groupoid of degree-d line bundles on C × T and all their isomorphisms. |
| Symmetry | The inertia group is 𝔾_m acting by scalar multiplication. |
| Dimension | Stack dimension g−1, compared with g for the Picard scheme. |
| Classification | The map to Picᵈ(C) is a 𝔾_m-gerbe neutralized by the normalized universal bundle in this setting. |
| Realization | With the normalization the stack is equivalent to Picᵈ(C) × B𝔾_m. |

**G** Families differing by a line pulled back from T have the same relative class but can represent distinct stack objects. **T** Scalar characters give weights on coefficient bundles. **Cn** Functions on the coarse torus omit these weights. **Sch** The tautological line over the curve times the stack has scalar weight one.

**Check.** On C × ℙ¹ compare a fixed degree-d line pulled back from C with its twist by 𝒪(1) from the second factor. At c their restrictions have different degrees. Both give the same constant Picard scheme map. Compare [ST23](OBJECTS_15_TOPOI.md#st23).

**References.** Grothendieck, *Techniques de construction et théorèmes d’existence en géométrie algébrique IV*, Nitsure, [Construction of Hilbert and Quot schemes](https://arxiv.org/abs/math/0504590) (2005), Artin, *Algebraization of formal moduli I* (1969), Lundkvist and Skjelnes, [Non-effective deformations of Grothendieck’s Hilbert functor](https://arxiv.org/abs/math/0603473) (2008), Knutson, *Algebraic Spaces* (1971), for the example of Hironaka in MD02, Huybrechts and Lehn, *The Geometry of Moduli Spaces of Sheaves* (1997), for the obstructions in MD03, Kleiman, [The Picard scheme](https://arxiv.org/abs/math/0504020) (2005), Bosch, Lütkebohmert and Raynaud, *Néron Models* (1990), chapter 8, and the Stacks Project on [Quot and Hilbert spaces](https://stacks.math.columbia.edu/download/quot.pdf) and [Picard schemes of curves](https://stacks.math.columbia.edu/tag/0B9R). The relative sheaf here fixes C while varying T. Sheafifying the absolute presheaf of line bundle classes on T itself answers a different question.

## MD23

**Moduli spaces and stacks** · O17-001 · MSC2020 14D22 14D23 14L24 58D27

Fine, coarse, good and gauge-theoretic moduli spaces · [T32](FAMILIES_31_45.md#t32) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | A moduli problem is a stack 𝓜 over a base scheme S, as in [MD01](OBJECTS_17_FUNCTORS.md#md01). A moduli space is an algebraic space M over S with a map π: 𝓜 → M of one of the kinds defined below. In gauge theory it is the topological space of solutions of an equation modulo a group of gauge transformations. The map π belongs to the datum |
| Symmetry | M keeps no automorphisms. A fine M exists only if all automorphism groups are trivial. For an algebraic stack with finite inertia a coarse M exists. If π is good, the objects that are closed in a geometric fiber of π have linearly reductive automorphism groups |
| Dimension | 𝓜 and M have the same dimension if the automorphism groups of general objects are finite and π separates general objects. For the scalar action of 𝔾_m on 𝔸ⁿ the stack [𝔸ⁿ/𝔾_m] has dimension n−1, and its good moduli space is a point for every n ≥ 0 |
| Classification | Let 𝓜 be of finite type over an algebraically closed field. The points of a fine or a coarse M are the isomorphism classes. The points of a good M are the classes of objects whose closures in 𝓜 meet. Each class contains exactly one closed object, called polystable. For semistable bundles this relation is S-equivalence |
| Realization | For a linearly reductive group G over a field and an affine scheme Spec A with G-action the map [Spec A/G] → Spec A^G is a good moduli space. A projective quotient by such a group in geometric invariant theory is a good moduli space of the stack of semistable points |

**G** A family over T gives a map T → M. Every map T → M comes from a family that is unique up to a unique isomorphism exactly if M is fine. **T** A vector bundle on a locally Noetherian 𝓜 descends to a good moduli space M exactly if the automorphism group of every closed object acts trivially on its fiber. **Cn** Continuous functions on a space of gauge classes are the gauge-invariant continuous functions on the space of solutions. They do not see stabilizers. **Sch** For a good π the pushforward of quasi-coherent sheaves is exact, and π_∗π^∗F = F for every quasi-coherent sheaf F on M.

| Kind | Condition on π: 𝓜 → M | Examples |
|---|---|---|
| Fine | π is an equivalence | [MD02](OBJECTS_17_FUNCTORS.md#md02), normalized line bundles in [CL17](CLASSIFIERS_01_MODULI.md#cl17) |
| Coarse | π is universal for maps to algebraic spaces and bijective from isomorphism classes to points over every algebraically closed field | the j-line in [MD08](OBJECTS_17_CURVES.md#md08) |
| Good | M is quasi-separated, π is quasi-compact, pushforward along π is exact on quasi-coherent sheaves, and 𝒪_M = π_∗𝒪_𝓜 | semistable pairs in [MD06](OBJECTS_17_GAUGE.md#md06), representations in [MD18](OBJECTS_17_SYSTEMS.md#md18) |
| Adequate | as good, with exactness replaced by a weaker condition: if 𝒜 → ℬ is a surjection of quasi-coherent algebras on 𝓜, then locally on M every section of π_∗ℬ has a power that lifts to π_∗𝒜 | quotients of affine schemes by GLₙ in characteristic p |
| Gauge-theoretic | M is the set of solutions modulo gauge transformations with the quotient topology | [MD21](OBJECTS_17_GAUGE.md#md21), [MD24](OBJECTS_17_GAUGE.md#md24) |

**Separating examples.** For a finite group H ≠ 1 the stack BH over ℂ has the coarse space Spec ℂ, which is also good, and it is not fine. Over 𝔽_p the stack B(ℤ/p) has the coarse space Spec 𝔽_p, which is adequate and not good, since taking invariants under ℤ/p is not exact. The map from [𝔸¹/𝔾_m] to a point is good and not coarse, because it identifies the class of 0 with the class of the points x ≠ 0. The stack [ℙ¹/𝔾_m] has no good moduli space: all its points would go to one point of M, and the fiber would contain two closed objects, 0 and ∞.

**Existence.** An algebraic stack with finite inertia has a coarse space (Keel and Mori, Rydh). A good π is universal for maps to algebraic spaces if 𝓜 is locally Noetherian (Alper). Over a field of characteristic zero an algebraic stack of finite type with affine diagonal has a separated good moduli space exactly if it is Θ-reductive and S-complete (Alper, Halpern-Leistner and Heinloth). For every discrete valuation ring R with uniformizer ϖ these conditions ask that families over U/𝔾_m extend to V/𝔾_m, where U is V without its fixed closed point. The first takes V = Spec R[x], the second V = Spec R[s,t]/(st−ϖ), with x and s of weight one and t of weight −1.

**Gauge theory.** Here a family over a manifold T gives a continuous map T → M, and M has no functor of points on schemes. Theorems of Donaldson, Uhlenbeck and Yau, of Hitchin and of Simpson identify some of these spaces with complex points of algebraic moduli spaces. The identifications are homeomorphisms and can change the complex structure, as between [MD06](OBJECTS_17_GAUGE.md#md06) and [MD18](OBJECTS_17_SYSTEMS.md#md18).

**Other tests.** Over complex analytic spaces, or other test objects as in [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40), fine and coarse are defined in the same way, with spaces of that kind in place of algebraic spaces. Complex K3 surfaces with a marking have such a fine moduli space, a complex manifold of dimension 20 that is not Hausdorff, see [MD10](OBJECTS_17_POLARIZED.md#md10).

**Evidence.** Definition and theorems. Mumford, Fogarty and Kirwan, *Geometric Invariant Theory* (1994), for fine, coarse and quotient spaces, Keel and Mori, [Quotients by groupoids](https://arxiv.org/abs/alg-geom/9508012) (1997), Rydh, [Existence and properties of geometric quotients](https://arxiv.org/abs/0708.3333) (2013), Alper, [Good moduli spaces for Artin stacks](https://arxiv.org/abs/0804.2242) (2013) and *Adequate moduli spaces and geometrically reductive group schemes* (2014), Alper, Halpern-Leistner and Heinloth, [Existence of moduli spaces for algebraic stacks](https://arxiv.org/abs/1812.01128) (2023), Donaldson and Kronheimer, *The Geometry of Four-Manifolds* (1990), for gauge theory, and Huybrechts, *Lectures on K3 Surfaces* (2016), for marked K3 surfaces.

**Loss.** If the coarse space M of an algebraic stack is not fine, it forgets automorphisms, and different families over T can give the same map. A nontrivial étale double cover of a curve T and the trivial one both give the constant map from T to the coarse space of B(ℤ/2). A good M also forgets extensions, since it keeps only the polystable object of each class.

**Check.** Let 𝔾_m act on 𝔸² over a field by t·(x,y) = (tx,t⁻¹y). The good moduli space of the quotient stack is 𝔸¹ through c = xy. One orbit lies over each c ≠ 0, and three orbits lie over c = 0, of which only the origin is closed. Over 𝔽_q this gives q+2 orbits of rational points and q values of c. On the part x ≠ 0 the quotient is a fine moduli space, the line 𝔸¹. On 𝔸²∖0 it is the line with two origins, a fine moduli space that is not separated.
