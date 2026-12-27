# Q01 · Shtuka classifiers

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

CL records state a classification claim with its domain and equivalence relation. The first MSC2020 code is primary. Each row uses the five principles. G tests families, T examines tensor reconstruction, Cn operator models and Sch categorical coefficients. Loss refers only to the indicated comparison.

A point of a shtuka classifier includes the comparison with Frobenius. Keep the base, group, legs, bounds, level, framing and direction of the arrow visible. The examples use different test categories. The first two classify integral bundles or lattices in equal characteristic. The last specifies a rational framed diamond.

## CL15

**Shtukas — Moduli stacks of shtukas, base/group/legs/bounds specified** · Q01-015 · MSC2020 11G09 14G15 14D23

Global GL₁ on a curve over 𝔽_q · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Classification claim |
|---|---|
| Structure | Fix C=ℙ¹, no auxiliary level, two distinct ordered legs x,y of orders +1,−1, the changes of degree as in [AM10](OBJECTS_18_SHTUKAS.md#am10). On an 𝔽_q-scheme S use a line bundle L on C × S and L(x−y) ≅ σ*L with σ=id_C × Frob_q,S |
| Symmetry | Arrows are bundle isomorphisms intertwining the comparison |
| Dimension | The curve has dimension one. The stack has dimension two with moving legs and zero-dimensional fibers over fixed legs |
| Classification | Take the groupoid-valued fiber product of the bounded Hecke stack and the graph of Frobenius over the two bundle endpoints |
| Realization | Completion at a fixed rational leg gives a local object after matching the arrow in CL20 |

**G** A map S′ → S pulls back both leg sections, the line and its identification. **T** Tensor products add modification orders and may leave this fixed bound. **Cn** A counting operator requires a correspondence and conventions for automorphisms. **Sch** The fiber product retains the chosen endpoint isomorphism.

**Loss.** Projection to the leg positions forgets the degree and the Frobenius comparison.

**Check.** At fixed rational legs over an algebraic closure take any degree d. The terminal line has the same degree. Choices of comparison differ by scalars and the scalar action uses the surjective power q−1. Each degree gives one class with stabilizer 𝔽_q×.

## CL20

**Shtukas — Moduli stacks of shtukas, base/group/legs/bounds specified** · Q01-015 · MSC2020 11G09 14G15

Local equal-characteristic GL₁ · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29)

| Principle | Classification claim |
|---|---|
| Structure | At a fixed rational leg and uniformizer z take an invertible R[[z]] module M on an 𝔽_q-algebra R and an isomorphism σ*M → M after inverting z. Fix order +1 by requiring the image lattice zM, as in [AM15](OBJECTS_18_SHTUKAS.md#am15). No framing or level |
| Symmetry | In a basis the matrix changes by b ↦ g⁻¹bσ(g) for an integral unit g |
| Dimension | The order here is one. The dimension of a deformation problem requires more data |
| Classification | Use the groupoid of these pairs with compatible integral isomorphisms. Frobenius fixes z and raises coefficients to q |
| Realization | In CL15 the inclusion at x has matrix z relative to the generator z⁻¹e. Inverting the arrow gives order −1 at x and +1 at y, so use y for this bound |

**G** Base change preserves the image lattice condition. **T** Duality reverses the sign of the bound. **Cn** A numerical return period determines no integral basis change. **Sch** Retain the integral module before taking the rational isocrystal.

**Loss.** Completion forgets the bundle away from the chosen disc.

**Check.** Over 𝔽_q the matrix z is allowed. Its integral map has cokernel 𝔽_q. On a global curve a single uncompensated degree change of one cannot satisfy CL15.

## CL21

**Shtukas — Moduli stacks of shtukas, base/group/legs/bounds specified** · Q01-015 · MSC2020 14G45 14L05 14D20

Framed mixed-characteristic local GLₙ · [T29](FAMILIES_16_30.md#t29) · [T27](FAMILIES_16_30.md#t27) · [T45](FAMILIES_31_45.md#t45)

| Principle | Classification claim |
|---|---|
| Structure | Fix b, one untilt divisor D, a downward modification of length one and level K=GLₙ(ℤ_p). Use the rational local Shimura setting over the completed unramified reflex base |
| Symmetry | Changing the framing gives the J_b(ℚ_p) action. Changing level acts across the tower |
| Dimension | Over a geometric untilt the ambient hyperplane choice has dimension n−1. The target condition still needs checking |
| Classification | On perfectoid tests with untilt classify modifications of the framed Fargues–Fontaine bundle E_b to a fiberwise trivial bundle, with K-level on the resulting local system, up to isomorphism and v-descent |
| Realization | The de Rham Grassmannian parametrizes the lattice change. The target condition and level complete the moduli problem |

**G** Pullback carries the divisor with the modification. **T** A representation of the group transports the modification with its induced bound. **Cn** Hecke operators require varying level or a suitable correspondence. **Sch** Use the diamond with rational framing and level as in [AM16](OBJECTS_18_SHTUKAS.md#am16).

**Loss.** Forgetting the target condition allows lattice changes with the wrong bundle type.

**Check.** At rank one on the geometric curve take E_b=𝒪(1). Subtracting the degree-one divisor gives 𝒪. Starting instead at 𝒪 gives degree −1 and fails the same target test.

**Absolute boundary.** A putative classifier over Spec ℤ still needs a specified test category, pullbacks, descent and specialization to local objects. The [absolute comparison problem](OBJECTS_22_SHTUKAS.md#ma07) remains open. A periodic orbit with coefficient monodromy by itself does not define these families.

**References.** Yun, [Introduction to Shtukas and their Moduli](https://arxiv.org/abs/2411.10248), Hartl and Viehmann, [The Newton stratification on deformations of local G-shtukas](https://arxiv.org/abs/0810.0821), Scholze and Weinstein, [Berkeley Lectures](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf), lectures 19–25.
