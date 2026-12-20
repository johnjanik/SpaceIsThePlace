# Q01 · Local systems, connections and Higgs bundles

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

CL records state a classification claim with its domain and equivalence relation. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

Fix a smooth connected projective complex curve C of genus g ≥ 2 and a base point. Compare rank one first. CL12 and CL18 compare over the analytic category. CL19 changes both the topology and the coefficients. CL13 and CL22 use the same curve. Their Hitchin map has a different target from the classifier of Higgs bundles.

## CL12

**Flat connections / local systems — $\operatorname{LocSys}_G(X)$, with Betti, de Rham or étale variant** · Q01-012 · MSC2020 14H30 14D23 57M05

Betti local systems with complex general linear group · [T06](FAMILIES_01_15.md#t06) · [T17](FAMILIES_16_30.md#t17) · [T32](FAMILIES_31_45.md#t32)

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

| Principle | Classification claim |
|---|---|
| Structure | Use the same degree, curve and rank as CL13, with no fixed determinant |
| Symmetry | The coarse space suppresses stabilizers |
| Dimension | For r=1 the coarse space has dimension 2g and the Hitchin base dimension g |
| Classification | Closed complex points represent S-equivalence classes with a unique polystable representative up to isomorphism |
| Realization | Nonabelian Hodge theory matches polystable degree-zero Higgs bundles here with semisimple complex local systems. Compare coarse spaces topologically |

**G** A semistable family induces a coarse map. Such maps alone need not recover the family. **T** The harmonic correspondence respects tensor operations on polystable objects of degree zero. **Cn** The unitary rank-one locus corresponds to zero Higgs field. **Sch** The coarse map factors through the associated graded at a semistable point.

**Loss.** This is a different loss from projection to the Hitchin base. The comparison with Betti moduli need not preserve the given complex structure.

**Check.** For lines the coarse product Pic⁰(C) × H⁰(C,K_C) maps to the second factor. Distinct line bundles over a fixed differential are distinct coarse points in a single Hitchin fiber.

**References.** Grothendieck et al., *SGA 1*, exposé XII, Deligne, *Équations différentielles à points singuliers réguliers*, Simpson, *Moduli of representations of the fundamental group of a smooth projective variety* I–II, and Goldman and Xia, [Rank One Higgs Bundles and Representations of Fundamental Groups of Riemann Surfaces](https://arxiv.org/abs/math/0402429).
