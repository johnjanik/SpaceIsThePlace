# Q01 · Local systems, connections and Higgs bundles

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

CL records state a classification claim with its domain and equivalence relation. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

The tables fix a smooth connected projective complex curve C of genus g ≥ 2 and a base point. The Range lines name their own spaces, bases and groups. Compare rank one first. CL12 and CL18 compare over the analytic category. CL19 changes both the topology and the coefficients. CL13 and CL22 use the same curve. Their Hitchin map has a different target from the classifier of Higgs bundles.

## CL12

**Flat connections / local systems — $\operatorname{LocSys}_G(X)$, with Betti, de Rham or étale variant** · Q01-012 · MSC2020 14H30 14D23 57M05

Betti local systems with complex general linear group · [T06](FAMILIES_01_15.md#t06) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general X is a connected space with a universal cover, π = π₁(X,x), and G is an affine group scheme, flat and of finite presentation over a ring k. An object over a k-scheme T is a G-torsor P on T with a homomorphism π → Aut(P). An arrow is an isomorphism of torsors that commutes with π. The stack is the quotient [Hom(π,G)/G] by conjugation. Hom(π,G) is an affine scheme, of finite type over k if π is finitely generated, and the stack is algebraic. For a nonconnected X take the product over the components. A curve of genus g with m ≥ 1 punctures has a free group π on 2g+m−1 generators, and the stack is [G^(2g+m−1)/G], of dimension (2g+m−2) dim G for smooth G over a field. Prescribing conjugacy classes around the punctures gives smaller stacks. For a Lie group G homomorphisms π → G up to conjugation classify bundles with flat connection, see [L22](OBJECTS_04_BUNDLES.md#l22). The derived version Map(X,BG) has virtual dimension −χ(X) dim G for a finite complex X. The table takes a curve with g ≥ 2 and G = GLᵣ over ℂ.

| Principle | Classification claim |
|---|---|
| Structure | Representations of the topological fundamental group in GLᵣ(ℂ), with families given by locally free parameter bundles carrying the action |
| Symmetry | Changing a frame conjugates the representation. Its centralizer is the stabilizer |
| Dimension | At rank one the representation variety is a torus of complex dimension 2g and the quotient stack has dimension 2g−1 |
| Classification | Use the quotient stack of representations by GLᵣ. Over complex points this is the local system groupoid |
| Realization | Take monodromy of horizontal sections in CL18 |

**G** Test on parameter schemes with a rank-r bundle and invertible matrices satisfying the surface relation locally in frames. **T** Fibers at the base point give an exact tensor functor on local systems of varying rank. **Cn** Unitary monodromy is an additional condition. **Sch** Local systems retain transport along paths.

**Loss.** The affine character variety retains closed orbits and identifies a representation with its semisimplification.

**Check.** Choose a nonzero homomorphism to the additive group of ℂ. Insert its values above the diagonal in unipotent two-by-two matrices. This gives a nonsplit representation with the same character point as the trivial rank-two representation.

## CL18

**Flat connections / local systems — $\operatorname{LocSys}_G(X)$, with Betti, de Rham or étale variant** · Q01-012 · MSC2020 14D20 14F10 53C05

de Rham classifier on C · [T26](FAMILIES_16_30.md#t26) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

**Range.** In general X is a smooth scheme of finite type over a field k of characteristic 0 and G a linear algebraic group. An object over T is a G-torsor on X × T with a flat connection relative to T. Arrows are isomorphisms that respect the connections. On a curve every connection is flat relative to T. On the plane d + x dy has curvature dx∧dy, so flatness is a condition. For proper X the stack is algebraic and locally of finite type. For other X it need not be: on 𝔸¹ the connections d and d + t dx are isomorphic over k[t]/(tⁿ) for every n by the gauge exp(−tx), but not over k[[t]]. One then prescribes logarithmic or bounded poles along a normal crossings divisor at infinity. Over ℂ flat connections with regular singularities on X correspond to representations of the topological fundamental group (Deligne). Irregular ones such as d + dx on 𝔸¹ have trivial monodromy and are not seen there. [MD19](OBJECTS_17_SYSTEMS.md#md19) treats the derived stack. The table takes a curve with g ≥ 2 and G = GLᵣ.

| Principle | Classification claim |
|---|---|
| Structure | Vector bundles on C × T with integrable connection relative to T |
| Symmetry | Gauge maps intertwine the connections |
| Dimension | In rank one the coarse dimension is 2g, with g parameters for the degree-zero line and g for the choice of connection |
| Classification | Use the stack of bundles with relative flat connection. Compare complex points with CL12 by Riemann–Hilbert for the smooth proper curve |
| Realization | Horizontal analytic sections give the local system. Tensoring a local system with holomorphic functions gives the inverse analytically |

**G** Pull back a family along a change of T retaining the relative differential. **T** Horizontal sections preserve tensor products. **Cn** A parallel positive Hermitian metric requires unitarizable monodromy. **Sch** The de Rham complex computes cohomology of the local system analytically.

**Loss.** The analytic correspondence preserves morphisms. Forgetting the connection loses transport. No algebraic isomorphism of moduli schemes is claimed.

**Check.** On the trivial line, d and d+ω for a nonzero holomorphic one-form are distinct. An everywhere invertible global holomorphic gauge is constant and cannot remove ω.

## CL19

**Flat connections / local systems — $\operatorname{LocSys}_G(X)$, with Betti, de Rham or étale variant** · Q01-012 · MSC2020 14F35 14F20

Étale classifier with fixed ℓ-adic coefficients · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

**Range.** In general X is a connected locally Noetherian scheme with étale fundamental group π at a geometric point, and G an affine group scheme of finite type over ℤ_ℓ. Let Λ be a finite ℤ_ℓ-algebra such as 𝔽_ℓ or 𝒪_E, with E a finite extension of ℚ_ℓ, or E itself. A G-local system is a continuous homomorphism π → G(Λ), and arrows are conjugations by G(Λ). Nontrivial G-torsors over Λ give twisted versions, such as orthogonal sheaves with a nonsplit form. Over ℚ̄_ℓ the values lie in G(E) for some E. For GLᵣ and 𝒪_E these are lisse sheaves, and a representation over E preserves a lattice, which is not unique. For normal X they give all locally constant E-sheaves of finite rank for the pro-étale topology. A nodal cubic has more: monodromy ℓ around its loop preserves no lattice. The representations form a groupoid. A stack needs a notion of family, since continuity is no algebraic condition: the homomorphisms Ẑ → GL₁(E) are given by the units of 𝒪_E. The stack of local systems with restricted variation (Arinkin, Gaitsgory and others) is one. The table takes Λ = ℤ_ℓ, G = GLᵣ and a curve over ℂ.

| Principle | Classification claim |
|---|---|
| Structure | Use lisse ℤℓ sheaves of rank r, described by compatible locally constant finite free systems modulo ℓᵐ |
| Symmetry | Change of integral frame acts by GLᵣ(ℤℓ) conjugation |
| Dimension | Rank r and the truncation index m supply no moduli dimension |
| Classification | At a geometric base point take continuous representations of the étale fundamental group in GLᵣ(ℤℓ) with continuous intertwiners that are isomorphisms |
| Realization | Over ℂ finite covers correspond to finite topological covers. The étale fundamental group is the profinite completion |

**G** At each finite level test transport on a finite free module and impose compatibility under reduction. **T** The stalk is a tensor fiber functor on lisse coefficients. **Cn** No complex Hilbert completion is part of this classifier. **Sch** Take the inverse system with its transition maps. No algebraic parameter stack over arbitrary tests is asserted.

**Loss.** One finite reduction loses higher congruence information.

**Check.** Send a generator of a free cyclic quotient of the surface group to 1+ℓ² in ℤℓ units. The map extends to the profinite completion by finite reductions. It agrees with the trivial character modulo ℓ² but differs modulo ℓ³.

## CL13

**Higgs bundles — Hitchin moduli, stability and degree specified** · Q01-013 · MSC2020 14H60 14D20 14D23

Semistable Higgs stack at degree zero · [T26](FAMILIES_16_30.md#t26) · [T32](FAMILIES_31_45.md#t32)

**Range.** [MD25](OBJECTS_17_GAUGE.md#md25) defines semistable Higgs bundles for every connected reductive group G on every smooth projective variety over ℂ, with fixed determinant and with poles at marked points. It states semistability by parabolic reductions, which for GLᵣ is the slope condition of the table. The semistable pairs form an open substack of the stack of all pairs. For other degrees d one requires slope at most d/r for every nonzero proper invariant subbundle. For a fixed line bundle Λ, as in Hitchin's paper of 1987, objects carry an isomorphism det E ≅ Λ and a trace-free field, and stable objects have the r-th roots of unity as automorphisms in place of all scalars. Over C the stack of stable pairs then has dimension 2(r²−1)(g−1), compared with 2r²(g−1)+1 for varying determinant. The coarse space is [CL22](CLASSIFIERS_01_COEFFICIENTS.md#cl22). The table takes GLᵣ, degree zero and a curve with g ≥ 2.

| Principle | Classification claim |
|---|---|
| Structure | Rank-r degree-zero bundle E with a field E → E ⊗ K_C. Require nonpositive slope for every nonzero proper invariant subbundle |
| Symmetry | Bundle isomorphisms intertwine Higgs fields. Stable objects have scalar automorphisms |
| Dimension | In rank one the stack has dimension 2g−1. Its objects are line bundles with an extra differential |
| Classification | Families over T use the relative canonical line and fiberwise semistability. Keep the stack before passing to S-equivalence |
| Realization | Characteristic coefficients give the Hitchin map to the sum of spaces of sections of powers K_C through degree r |

**G** The field and bundle pull back together. **T** Tensoring lines adds the Higgs fields. **Cn** Harmonic metrics enter the polystable correspondence. **Sch** The deformation complex uses the commutator with the field.

**Loss.** The Hitchin base forgets the bundle and can forget extension data.

**Check.** Take a nonsplit extension of the trivial line by itself with zero Higgs field. It is semistable. The stack separates it from its split graded object.

## CL22

**Higgs bundles — Hitchin moduli, stability and degree specified** · Q01-013 · MSC2020 14D22 14H60 14H70

Coarse Higgs moduli and the rank-one comparison · [T17](FAMILIES_16_30.md#t17) · [T26](FAMILIES_16_30.md#t26)

**Range.** [MD25](OBJECTS_17_GAUGE.md#md25) defines the coarse spaces for every connected reductive group G. A coarse space here is a good moduli space of the semistable stack as in [MD23](OBJECTS_17_FUNCTORS.md#md23): its points are S-equivalence classes, and it is coarse in the strict sense, with points the isomorphism classes, only on the stable part. In degree d prime to r all semistable pairs are stable, and the space is smooth. For a fixed determinant Λ with trace-free field the stable part has dimension 2(r²−1)(g−1), compared with 2r²(g−1)+2 for varying determinant. The space for varying determinant is the quotient of the product with T^∗Pic⁰(C) by the r-torsion points of Pic⁰(C). The nonabelian Hodge comparison of the table needs degree zero, and for higher-dimensional X vanishing rational Chern classes. The table takes GLᵣ, degree zero and a curve with g ≥ 2.

| Principle | Classification claim |
|---|---|
| Structure | Use the same degree, curve and rank as CL13, with no fixed determinant |
| Symmetry | The coarse space suppresses stabilizers |
| Dimension | For r=1 the coarse space has dimension 2g and the Hitchin base dimension g. [MD06](OBJECTS_17_GAUGE.md#md06) and [MD14](OBJECTS_17_GAUGE.md#md14) have the dimensions for every rank |
| Classification | Closed complex points represent S-equivalence classes with a unique polystable representative up to isomorphism |
| Realization | Nonabelian Hodge theory matches polystable degree-zero Higgs bundles here with semisimple complex local systems. Compare coarse spaces topologically |

**G** A semistable family induces a coarse map. Such maps alone need not recover the family. **T** The harmonic correspondence respects tensor operations on polystable objects of degree zero. **Cn** The unitary rank-one locus corresponds to zero Higgs field. **Sch** The coarse map factors through the associated graded at a semistable point.

**Loss.** This is a different loss from projection to the Hitchin base. The comparison with Betti moduli need not preserve the given complex structure.

**Check.** For lines the coarse product Pic⁰(C) × H⁰(C,K_C) maps to the second factor. Distinct line bundles over a fixed differential are distinct coarse points in a single Hitchin fiber.

**References.** Grothendieck et al., *SGA 1*, exposé XII, Deligne, *Équations différentielles à points singuliers réguliers*, Simpson, *Moduli of representations of the fundamental group of a smooth projective variety* I–II, Bhatt and Scholze, [The pro-étale topology for schemes](https://arxiv.org/abs/1309.1198) (2015), Pantev and Toën, [Moduli of flat connections on smooth varieties](https://arxiv.org/abs/1905.12124) (2022), Arinkin, Gaitsgory, Kazhdan, Raskin, Rozenblyum and Varshavsky, [The stack of local systems with restricted variation and geometric Langlands theory with nilpotent singular support](https://arxiv.org/abs/2010.01906) (2020), and Goldman and Xia, [Rank One Higgs Bundles and Representations of Fundamental Groups of Riemann Surfaces](https://arxiv.org/abs/math/0402429).
