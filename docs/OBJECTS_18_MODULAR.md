# Locally symmetric quotients and modular curves

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

AM-IDs distinguish models of O18 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

The same upper half-plane supports a Riemannian quotient, a coarse algebraic curve and a moduli stack. [AM02](OBJECTS_18_MODULAR.md#am02) and [AM03](OBJECTS_18_MODULAR.md#am03) concern smooth elliptic curves in characteristic zero at level Γ₀(N). [AM18](OBJECTS_18_MODULAR.md#am18) defines the curves and stacks of every other level, their cusps and their integral models at primes dividing the level.

## AM01

**Locally symmetric spaces $\Gamma\backslash G/K$** · O18-001 · MSC2020 53C35 22E40

Arithmetic locally symmetric quotient · [T23](FAMILIES_16_30.md#t23) · [T13](FAMILIES_01_15.md#t13) · [T27](FAMILIES_16_30.md#t27)

**Range.** In general let X be a simply connected Riemannian symmetric space ([G17](OBJECTS_05_HOMOGENEOUS.md#g17)), G a Lie group acting transitively on X by isometries with compact stabilizer K, so that X = G/K, and Γ a discrete subgroup of G. Then Γ acts properly and Γ∖X is an orbifold ([L13](OBJECTS_04_FOLIATIONS.md#l13)). For a free action it is a complete Riemannian manifold with parallel curvature, and every connected complete manifold with parallel curvature arises in this way. Up to elements that act trivially, two quotients of X are isometric if and only if their groups are conjugate in Isom(X). In arithmetic G is the group of real points of a connected reductive group over ℚ, K is maximal compact and Γ is commensurable with G(ℤ). For maximal compact K the space X is contractible, and Γ acts freely if and only if it is torsion-free. Both fail for {±1} on S² = O(3)/O(2). The volume is finite if and only if Γ is a lattice, and lattices need not be arithmetic. The table keeps torsion-free arithmetic lattices in semisimple G without compact factors.

| Principle | Model under review |
|---|---|
| Structure | Take a connected semisimple real Lie group G with finite center and no compact factors, maximal compact subgroup K, and torsion-free arithmetic lattice Γ. Give G/K an invariant symmetric metric. |
| Symmetry | Γ acts freely and properly discontinuously. The normalizer of Γ in G induces symmetries of the quotient. |
| Dimension | Real dimension dim G−dim K. The discrete group contributes no Lie dimension. |
| Classification | Keep the presentation and metric. Conjugate lattices give isometric quotients. A quotient with isotropy needs an orbifold or stack convention. |
| Realization | The universal cover G/K is contractible. A Hermitian symmetric domain and a compatible rational datum are additional requirements for the Shimura construction. |

**G** A smooth map from a manifold lifts locally to the domain with locally constant Γ transition maps. **T** Representations of Γ produce flat coefficient bundles. **Cn** The invariant measure supports the Laplacian on square-integrable functions. **Sch** Cohomology with local coefficients agrees with group cohomology for the corresponding Γ-module.

**Check.** For G = SL₂(ℝ) and K = SO(2) the dimension is 3−1=2. A principal congruence subgroup of level at least three acts freely. At level one −I fixes every point.

## AM02

**modular curves $Y_0(N)$** · O18-002 · MSC2020 14G35 11F06 11G18

Open coarse modular curve Y₀(N) · [T27](FAMILIES_16_30.md#t27) · [T17](FAMILIES_16_30.md#t17) · [T26](FAMILIES_16_30.md#t26)

| Principle | Model under review |
|---|---|
| Structure | Fix a positive integer N. Use the coarse curve over ℚ for pairs (E,C) with C cyclic of order N. The complex points are Γ₀(N) orbits in the upper half-plane. |
| Symmetry | The automorphisms of a pair disappear on passing to its coarse point. |
| Dimension | Complex dimension one and real dimension two on the complex realization. |
| Classification | Geometric points classify pairs up to pointed elliptic isomorphism preserving the subgroup. For N ≥ 3 a subgroup generator is additional level data. |
| Realization | The two maps to the j-line remember E and E/C respectively. See [AM14](OBJECTS_18_HECKE.md#am14). |

**G** A family gives a map to the coarse curve. The map need not recover the original family. **T** The degree-one cohomology of the elliptic fibers is naturally defined on the stack. Inversion obstructs its descent to the coarse space. **Cn** The analytic realization carries the hyperbolic orbifold metric inherited from the upper half-plane. **Sch** The compactification X₀(N) adds cusps. Compactly supported cohomology of the open curve has boundary terms in its comparison with ordinary cohomology.

**Check.** At N=1 the coarse curve is the affine j-line. The points 0 and 1728 are ordinary points of that line, even though their lifts have larger stabilizers.

## AM03

**modular curve stacks** · O18-003 · MSC2020 14D23 14G35 14H52

Modular stack of cyclic subgroups · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32)

| Principle | Model under review |
|---|---|
| Structure | On ℚ-schemes an object is an elliptic scheme with a finite étale subgroup of order N locally cyclic in the étale topology. |
| Symmetry | Arrows preserve origin and subgroup. Inversion always preserves C. The generic stabilizer has order two. Dividing all stabilizers by {±1} gives a stacky curve as in [ST24](OBJECTS_15_ORBIFOLDS.md#st24). |
| Dimension | Relative stack dimension one over ℚ. Finite stabilizers keep the dimension unchanged. |
| Classification | This Deligne–Mumford stack has coarse curve AM02. Isomorphisms of objects matter for descent. |
| Realization | Over ℂ the analytic stack uses Γ₀(N) including its ineffective center. Compare [U06](OBJECTS_12_QUOTIENTS.md#u06). |

**G** The forgetful map to the elliptic stack is representable. Over a fixed elliptic scheme its fiber classifies the cyclic subgroups. **T** The Weil pairing controls the symplectic constraint on torsion level structures. **Cn** The complex action groupoid retains loops at elliptic fixed points. **Sch** The universal elliptic scheme gives a rank-two integral Betti local system after complex realization.

**Check.** For prime ℓ the fiber with the source elliptic curve identified has ℓ+1 geometric choices, the lines in 𝔽_ℓ². Passing to the coarse fiber may identify choices under additional automorphisms of E.

**References.** Diamond and Shurman, *A First Course in Modular Forms*, chapters 1–3, Katz and Mazur, *Arithmetic Moduli of Elliptic Curves*, and Milne, [Introduction to Shimura Varieties](https://jmilne.org/math/xnotes/svi.pdf). For the level-one stack see [MD08](OBJECTS_17_CURVES.md#md08). [AM18](OBJECTS_18_MODULAR.md#am18) has the other levels, the cusps and the models over ℤ, and its level Γ₀(N) over ℚ is the stack above.

## AM18

**modular curve stacks** · O18-003 · MSC2020 14G35 11G18 14D23 11F06

Modular stacks and curves of every level, with cusps and integral models · [T27](FAMILIES_16_30.md#t27) · [T32](FAMILIES_31_45.md#t32) · [T17](FAMILIES_16_30.md#t17)

| Principle | Model under review |
|---|---|
| Structure | Let K ⊂ GL₂(ℤ̂) be an open subgroup and N ≥ 1 with K ⊃ K(N), the matrices that are 1 modulo N. An object of the stack 𝒴_K over a ℤ[1/N]-scheme S is an elliptic curve E → S with a section of the étale sheaf of isomorphisms φ: (ℤ/N)² ≅ E[N] modulo φ ~ φ∘k for k ∈ K. The elements of (ℤ/N)² are row vectors, on which K acts from the right |
| Symmetry | Isomorphisms of elliptic curves that carry one section to the other. Over an algebraically closed field the automorphisms of the pair given by E and φ are the u ∈ Aut(E) with φ⁻¹uφ in the image of K modulo N |
| Dimension | Relative dimension one over ℤ[1/N]. The map to the elliptic stack of [MD08](OBJECTS_17_CURVES.md#md08) is finite étale, and its degree is the index of K in GL₂(ℤ̂) |
| Classification | Over ℂ the stack is the disjoint union of the stacks [Γ_c∖ℍ] over the classes c in ℤ̂^×/det K, with Γ_c = SL₂(ℤ) ∩ g_c⁻¹Kg_c for an element g_c of GL₂(ℤ̂) of determinant c. The modular curve Y_K is the coarse space over ℚ. It is a smooth affine curve, and it is geometrically connected if and only if det K = ℤ̂^× |
| Realization | For the group K₁(N) of matrices with lower row (0,1) modulo N the section is the point P = φ(0,1) of exact order N, and Γ_c = Γ₁(N). Here τ ∈ ℍ gives the curve ℂ/(ℤτ+ℤ) with the class of 1/N |

**G** The level structures on one elliptic curve over S form a finite étale scheme over S, the quotient of Isom((ℤ/N)²,E[N]) by K. A multiple of N gives the same stack over the smaller base. **T** H₁ of the universal elliptic curve and its symmetric powers are local systems on 𝒴_K. If −1 ∈ K, the odd powers do not come from Y_K. **Cn** Each Γ_c∖ℍ has finite hyperbolic area, π/3 times the index of the image of Γ_c in PSL₂(ℤ). **Sch** For K′ ⊂ K the map 𝒴_K′ → 𝒴_K is finite étale. [AM17](OBJECTS_18_SHIMURA.md#am17) takes the limit over the p-power levels.

The standard levels, with products over the primes p dividing N:

| Group | Structure on E | Degree over the elliptic stack | All stabilizers trivial |
|---|---|---|---|
| Γ(N) | basis of E[N] | order of GL₂(ℤ/N) | N ≥ 3 |
| Γ₁(N) | point of exact order N | N² ∏(1−p⁻²) | N ≥ 4 |
| Γ₀(N) | cyclic subgroup of order N | N ∏(1+p⁻¹) | for no N |

If all stabilizers are trivial, the stack is a scheme and over ℚ equal to Y_K. At N = 3 the group K₁(3) does not contain −1. Still the curve with j = 0 has an automorphism ω of order three that fixes a point of order three, because 1−ω has degree three.

Every congruence subgroup of SL₂(ℤ), that is every Γ ⊃ Γ(N) for some N, occurs. Take K = Γ·K(N) and c = 1. The group Γ does not determine K. The matrices with lower row (0,1) and those with first column (1,0) modulo N both meet SL₂(ℤ) in Γ₁(N). The first classify embeddings of ℤ/N into E, the second embeddings of μ_N. E ↦ E/(ℤ/N) identifies the two stacks, and this isomorphism does not respect the maps to the j-line. K and the group generated by K and −1 have the same curve. For N ≥ 4 the stack of K₁(N) is this curve, while the stack of {±1}K₁(N) has the stabilizer {±1} at every point. If −1 ∉ K, the components of 𝒴_K over ℂ are stacky curves in the sense of [ST24](OBJECTS_15_ORBIFOLDS.md#st24). If −1 ∈ K, they are gerbes with band {±1} over stacky curves.

Every compact open subgroup of GL₂(𝔸_f) is conjugate to a subgroup of GL₂(ℤ̂), so it gives no further curves. The other subgroups of finite index in SL₂(ℤ), the noncongruence groups, also give algebraic curves with a finite map to the j-line. Their points are no elliptic curves with torsion structure.

**Cusps.** X_K is the smooth projective curve over ℚ that contains Y_K with finite complement, and the added points are the cusps. Over ℂ its components are the Γ_c∖(ℍ ∪ ℙ¹(ℚ)). The compactified stack over ℤ[1/N] is the normalization in 𝒴_K of the stack of generalized elliptic curves with irreducible geometric fibers. It is proper and smooth over ℤ[1/N]. The geometric fibers of a generalized elliptic curve are elliptic curves or polygons of projective lines, and the smooth locus is a group that acts on the whole curve. For Γ(N) and Γ₁(N) the compactified stack classifies generalized elliptic curves with a level structure in the smooth locus that meets every component of every geometric fiber. For Γ₀(N) this description fails at some cusps if N is divisible by a square.

**Primes dividing N.** Drinfeld structures replace the étale conditions. A point P ∈ E(S) has exact order N if the relative divisor Σ[aP] over 1 ≤ a ≤ N is a subgroup scheme of E. A homomorphism φ: (ℤ/N)² → E(S) is a Drinfeld basis if the divisor Σ[φ(v)] is E[N]. A finite locally free subgroup scheme of rank N is cyclic if fppf locally it is Σ[aP] for a point P. The three stacks over ℤ are regular of dimension two, and finite and flat over the elliptic stack. For other K one takes the normalization of the elliptic stack over ℤ in 𝒴_K. In characteristic p the zero section has exact order p, because the divisor p[0] is the kernel of Frobenius.

**Evidence.** Deligne and Rapoport, *Les schémas de modules de courbes elliptiques* (1973), for the stacks with cusps. Katz and Mazur, *Arithmetic Moduli of Elliptic Curves* (1985), chapter 3 for the Drinfeld structures and Theorem 5.1.1 for flatness and regularity. Conrad, *Arithmetic moduli of generalized elliptic curves* (2007). Česnavičius, [A modular description of 𝒳₀(n)](https://arxiv.org/abs/1511.07475) (2017), for the cusps of Γ₀(N). The components over ℂ follow from strong approximation for SL₂. The stabilizers follow from deg(1−u) = 2−tr(u) ≤ 4 for u ≠ 1 in Aut(E).

**Check.** There are 168 points of order 13 in (ℤ/13)², so the stack of Γ₁(13) has degree 168 over the elliptic stack. Its curve has degree 84 over the j-line, because P and −P give isomorphic pairs. No pair has a nontrivial automorphism, and there are 12 cusps. The genus is 1+84/12−12/2 = 2. The curve of Γ₀(13) has degree 14, two elliptic points of order two, two of order three and two cusps, so its genus is 1+14/12−2/4−2/3−2/2 = 0. The map of degree 6 between the compactified curves is ramified over the four elliptic points only, with contributions 3+3+4+4, and 2 = 6·(−2)+14. A curve of level Γ₁(N) therefore cannot be replaced by one of level Γ₀(N).
