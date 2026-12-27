# Q03 · Cohomological bounds, truncation and degree

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

ZD records give a dimension convention, its inputs and the permissible Z-axis comparison. The first MSC2020 code is primary. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Each placement is local to its stated hypotheses.

A cohomological dimension asks for vanishing above a bound across a specified class of coefficients. An index labels a group in a calculation. Record the functor and coefficients even when the same integer appears in both roles.

## ZD06

**Cohomological — Groups, sheaves and Galois groups** · Q03-006 · MSC2020 20J06 18G20

Discrete group cohomological dimension over R · [T06](FAMILIES_01_15.md#t06) · [T45](FAMILIES_31_45.md#t45)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a discrete group G and a nonzero commutative coefficient ring R |
| Symmetry | Group isomorphism preserves the result for fixed R |
| Dimension | Use the projective dimension of the trivial R[G]-module R |
| Classification | Equivalently take the least nonnegative d above which Hⁱ(G,M) vanishes for all modules M. Use infinity if unbounded |
| Realization | A projective resolution computes these derived invariants |

**G** One nonzero group witnesses a lower bound. An upper bound needs all allowed modules. **T** The trivial representation is the tensor unit. **Cn** No Hilbert completion is part of this definition. **Sch** Resolve the invariants functor in modules. For R = ℤ these are the abelian sheaves on the topos of G-sets, so the bound of [ZD18](CLASSIFIERS_03_DEGREES.md#zd18) for this topos is the same number. [ZD19](CLASSIFIERS_03_DEGREES.md#zd19) treats Galois groups with continuous cohomology.

**Placement.** Record group and coefficient ring together. Do not infer an upper bound from one module.

**Loss.** Forgetting the ring conceals torsion effects.

**Check.** The cyclic group of order p has dimension zero over ℚ by averaging. Over 𝔽_p its periodic resolution gives nonzero cohomology with trivial coefficients in every degree.

## ZD18

**Cohomological — Groups, sheaves and Galois groups** · Q03-006 · MSC2020 55N30 18F20 18G20

Cohomological dimension of global sections · [T33](FAMILIES_31_45.md#t33) · [T45](FAMILIES_31_45.md#t45)

| Principle | Dimension convention |
|---|---|
| Structure | Fix a space or site and the category of abelian sheaves |
| Symmetry | Equivalences of topoi preserve the derived global sections problem |
| Dimension | Use the least nonnegative bound d for vanishing of Hⁱ(X,F) for all i>d and all such F, or infinity |
| Classification | Specify any smaller coefficient class separately |
| Realization | Derived global sections give individual cohomology groups |

**G** Test sheaves, including nonconstant ones, on the chosen topology. **T** A monoidal structure alone gives no vanishing bound. **Cn** No operator realization assumed. **Sch** Changing sites can change the derived global sections functor.

**Placement.** Attach the bound to the site and functor. A lower bound remains a bound.

**Loss.** Restricting to a single constant sheaf may miss higher cohomology.

**Check.** Global sections on a point are exact. On the circle the constant integer sheaf has H¹ equal to ℤ, proving at least one without asserting the upper bound from that test.

## ZD19

**Cohomological — Groups, sheaves and Galois groups** · Q03-006 · MSC2020 12G10 20E18

Continuous ℓ-cohomological dimension · [T27](FAMILIES_16_30.md#t27) · [T33](FAMILIES_31_45.md#t33)

| Principle | Dimension convention |
|---|---|
| Structure | Take the profinite absolute Galois group of a field and discrete ℓ-primary torsion modules with continuous action |
| Symmetry | Changing the separable closure preserves the invariant |
| Dimension | Take the supremum, possibly infinite, of the nonvanishing degrees of continuous cohomology over all such modules |
| Classification | Use the ordinary ℓ-cohomological dimension with this torsion convention. The bound of [ZD18](CLASSIFIERS_03_DEGREES.md#zd18) for the small étale site of the field runs over all discrete modules and can be larger. For a finite field it is two, since H²(ℤ̂,ℤ) ≅ ℚ/ℤ |
| Realization | For a finite field the Galois group is procyclic, isomorphic to the profinite completion of ℤ |

**G** Nonzero continuous homomorphisms to ℤ/ℓ give nonzero first cohomology with trivial action. **T** Finite coefficient systems include tensor powers of finite characters. **Cn** No operator topology replaces continuity of the action. **Sch** The field’s small étale topos realizes discrete continuous Galois modules.

**Placement.** Name the prime and the continuity convention. Separate this invariant from Krull dimension and from an individual étale cohomology group.

**Loss.** Dropping the profinite topology changes the cochain problem.

**Check.** The finite-field group has dimension one at ℓ. Its prime-to-ℓ factor has exact invariants here, and the pro-ℓ factor ℤ_ℓ has the length-one completed resolution by generator minus one. The spectrum of the field has Krull dimension zero.

## ZD14

**Homotopy truncation and cohomological degree — Higher groupoids, spectra, derived categories (not geometric dimension)** · Q03-014 · MSC2020 55S45 55P20 18N60

Homotopy truncation of spaces · [T06](FAMILIES_01_15.md#t06) · [T34](FAMILIES_31_45.md#t34)

| Principle | Dimension convention |
|---|---|
| Structure | For n ≥ 0 require vanishing of all homotopy groups above n at every base point |
| Symmetry | Weak equivalences preserve truncation |
| Dimension | Record an upper bound n or the least level when known. With negative conventions a proposition is −1-truncated and a contractible space is −2-truncated |
| Classification | Postnikov truncation is universal for maps to n-truncated spaces |
| Realization | A nontrivial discrete group G gives a connected 1-type BG |

**G** Maps from pointed spheres detect homotopy groups. **T** No tensor product is required. **Cn** No spectral operator is specified. **Sch** Truncation removes higher homotopy information.

**Placement.** Use a homotopy-level display labelled exact or upper bound. Distinguish algebraic stack dimension in ZD08.

**Loss.** The bound cannot recover lower groups or their extension data.

**Check.** K(ℤ,2) has exact truncation level two and a model ℂP^∞ with cells in unbounded dimensions. A point is also 2-truncated but has lower minimal level.

## ZD23

**Homotopy truncation and cohomological degree — Higher groupoids, spectra, derived categories (not geometric dimension)** · Q03-014 · MSC2020 18G80 55P42

Derived and spectral indexing · [T34](FAMILIES_31_45.md#t34) · [T06](FAMILIES_01_15.md#t06)

| Principle | Dimension convention |
|---|---|
| Structure | Use cochain differentials of degree +1 and stable homotopy groups indexed by integers |
| Symmetry | Quasi-isomorphisms preserve cohomology in each degree |
| Dimension | The shift convention is Hⁱ(K[r])=Hⁱ⁺ʳ(K). Suspension gives πᵢ(ΣE)=πᵢ₋₁(E) |
| Classification | A cohomological degree, range of nonzero degrees and vector dimension are three separate fields |
| Realization | The Eilenberg–Mac Lane spectrum of an abelian group has that group in stable degree zero |

**G** Maps out of shifted units probe individual degrees. **T** Degrees add in the graded tensor convention. **Cn** Operator spectra have a separate meaning. **Sch** The chosen t-structure supplies truncation functors.

**Placement.** Use signed degree only on the named grading. Neither shift computes a negative or positive spatial dimension.

**Loss.** A list of ranks omits maps and extension data.

**Check.** For a five-dimensional vector space V in degree zero, V[2] has dimension five in degree −2. The suspension squared of Hℤ has ℤ in stable degree +2.

**Sources.** Brown, *Cohomology of Groups*, chapter VIII, Serre, *Galois Cohomology*, chapter I, Godement, *Topologie algébrique et théorie des faisceaux*, and Lurie, *Higher Topos Theory*, §5.5.6.

## ZD27

**Homotopy truncation and cohomological degree — Higher groupoids, spectra, derived categories (not geometric dimension)** · Q03-014 · MSC2020 16E45 16W50 16E35 18G70

Graded, differential graded and A∞ noncommutative algebras · [T36](FAMILIES_31_45.md#t36) · [T34](FAMILIES_31_45.md#t34)

| Principle | Classifier review |
|---|---|
| Structure | k is a commutative ring. A graded algebra is a unital associative k-algebra A = ⊕ Aₙ, n ∈ ℤ, with AₘAₙ ⊂ Aₘ₊ₙ and 1 ∈ A₀. A dg algebra has in addition a k-linear d: Aₙ → Aₙ₊₁ with d² = 0 and d(ab) = (da)b + (−1)ⁿa(db) for a ∈ Aₙ. A derived noncommutative algebra is a dg algebra up to quasi-isomorphism |
| Symmetry | A grading is the same as an action of the group scheme 𝔾_m by algebra automorphisms, where t acts on Aₙ by tⁿ. Maps are unital algebra maps that preserve degrees and commute with d if it is given |
| Dimension | n is a label, the grading or the cohomological degree. The rank over k, the global dimension and the Gelfand–Kirillov dimension of A are separate numbers |
| Classification | A quasi-isomorphism is a map of dg algebras that is an isomorphism on the cohomology H(A). Derived algebras are the same if a chain of such maps in both directions joins them. Isomorphism is finer, and the derived Morita equivalence of [NQ01](OBJECTS_19_CATEGORIES.md#nq01) is coarser: for k ≠ 0 it identifies k and M₂(k), which are not quasi-isomorphic |
| Realization | The endomorphisms of a complex C of k-modules form a dg algebra with d(f) = δf − (−1)ⁿfδ in degree n. If C is a bounded complex of finitely generated projective modules, its cohomology is Ext(C,C) |

**G** For a commutative k-algebra R the modules over A ⊗ᴸ R are the families of A-modules over Spec R. If H(A) vanishes in positive degrees, A plays the part of functions on a derived affine noncommutative space. **T** Right modules over a noncommutative A have no tensor product over A in general. Graded k-modules form a symmetric monoidal category, in the dg case with the sign (−1)ᵐⁿ for the exchange of degrees m and n. **Cn** A strongly continuous action of the circle on a C*-algebra has a dense graded subalgebra, the sum of the spectral subspaces, where z acts on degree n by zⁿ. **Sch** Dg algebras up to quasi-isomorphism are the E₁-algebras in the ∞-category D(k), that is algebras whose product is associative up to coherent homotopy.

**Modules.** A graded right A-module is M = ⊕ Mₙ with MₘAₙ ⊂ Mₘ₊ₙ. Maps preserve degrees, and the shift is M(r)ₙ = Mₙ₊ᵣ. Graded modules form an abelian category. A dg module has d with d(ma) = (dm)a + (−1)ⁿm(da) for m of degree n. Inverting quasi-isomorphisms of dg modules gives the derived category D(A). Its smallest triangulated subcategory that contains A and is closed under direct summands is Perf(A). For A in degree 0 the category D(A) is the derived category of ordinary right A-modules, see [DC06](OBJECTS_16_DERIVED.md#dc06).

**A∞-algebras.** An A∞-algebra is a graded k-module A with maps mₙ: A^⊗ⁿ → A of degree 2−n for n ≥ 1 such that Σ(−1)^{r+st} m_{r+1+t}(1^⊗ʳ ⊗ mₛ ⊗ 1^⊗ᵗ) = 0 over all r+s+t = n, for each n. So m₁ is a differential, and m₂ obeys the Leibniz rule and is associative up to the homotopy m₃. Dg algebras are the case mₙ = 0 for n ≥ 3. A map A → B is a family fₙ: A^⊗ⁿ → B of degree 1−n for n ≥ 1 with analogous identities: f₁ commutes with m₁, it respects m₂ up to the homotopy f₂, and so on. It is a quasi-isomorphism if f₁ induces an isomorphism on cohomology. Over a field every A∞-algebra with a unit in cohomology is quasi-isomorphic to a dg algebra, and H(A) has an A∞-structure with m₁ = 0 that is quasi-isomorphic to A. So A∞-algebras are models of the same derived algebras. Over a general k one takes A with a K-projective underlying complex, and the model on H(A) needs H(A) to be projective.

**Graded algebras in geometry.** For a noetherian graded algebra A over a field with Aₙ = 0 for n < 0 and A₀ = k, finitely generated graded modules modulo finite-dimensional ones form the noncommutative projective scheme of Artin and Zhang, see [FL08](CLASSIFIERS_04_MIDDLE.md#fl08).

**Placement.** A negative degree puts nothing on a negative floor. The Weyl algebra over a field k, generated by x in degree 1 and ∂ in degree −1 with ∂x − x∂ = 1, has nonzero elements in every degree, and its Gelfand–Kirillov dimension is two. Give the grading, the kind of sameness and a dimension that is defined for A.

**Evidence.** Năstăsescu and Van Oystaeyen, *Methods of Graded Rings* (2004), for graded algebras and modules. Keller, *Deriving DG categories* (1994), for derived categories of dg modules, and [Introduction to A-infinity algebras and modules](https://arxiv.org/abs/math/9910179) (2001). Lurie, *Higher Algebra*, section 7.1.4, for E₁-algebras. For the Ext algebra of k[x]/(xⁿ), first computed by Madsen, see Vejdemo-Johansson, [Blackbox computation of A∞-algebras](https://arxiv.org/abs/0807.3869) (2008).

**Loss.** The cohomology ring forgets higher products. For A = k[x]/(xⁿ) over a field with n ≥ 3 the ring Ext_A(k,k) is Λ(e) ⊗ k[u] with e in degree 1 and u in degree 2, whatever n is. The A∞-product mₙ(e,…,e) = ±u recovers n. Perf(A) remembers A up to derived Morita equivalence only.

**Check.** Let C be ℤ → ℤ, multiplication by 2, in degrees −1 and 0, a resolution of ℤ/2. End(C) has the ranks 1, 2, 1 in degrees −1, 0, 1. On h: C⁰ → C⁻¹ one gets d(h) = (2h,2h), and on a pair (a,b) acting on C⁻¹ and C⁰ one gets d(a,b) = 2(a−b). The cohomology is 0, ℤ/2, ℤ/2, which are the groups Extⁱ(ℤ/2,ℤ/2) for i = −1, 0, 1. Without the sign, for d(f) = δf − fδ in all degrees, d²f = −2δfδ, and this is −8 for h = 1.
