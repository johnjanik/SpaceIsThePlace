# Locally symmetric quotients and modular curves

[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

AM-IDs distinguish models of O18 entries. The first MSC2020 code is primary. G describes test objects, T tensor reconstruction, Cn operator algebras and Sch categorical coefficients. Dimensions use the convention in each record.

The same upper half-plane supports a Riemannian quotient, a coarse algebraic curve and a moduli stack. The last two entries concern smooth elliptic curves in characteristic zero. Cusps and integral models at primes dividing the level require additional data.

## AM01

**Locally symmetric spaces $\Gamma\backslash G/K$** · O18-001 · MSC2020 53C35 22E40

Arithmetic locally symmetric quotient · [T23](FAMILIES_16_30.md#t23) · [T13](FAMILIES_01_15.md#t13) · [T27](FAMILIES_16_30.md#t27)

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
| Symmetry | Arrows preserve origin and subgroup. Inversion always preserves C. The generic stabilizer has order two. |
| Dimension | Relative stack dimension one over ℚ. Finite stabilizers keep the dimension unchanged. |
| Classification | This Deligne–Mumford stack has coarse curve AM02. Isomorphisms of objects matter for descent. |
| Realization | Over ℂ the analytic stack uses Γ₀(N) including its ineffective center. Compare [U06](OBJECTS_12_QUOTIENTS.md#u06). |

**G** The forgetful map to the elliptic stack is representable. Over a fixed elliptic scheme its fiber classifies the cyclic subgroups. **T** The Weil pairing controls the symplectic constraint on torsion level structures. **Cn** The complex action groupoid retains loops at elliptic fixed points. **Sch** The universal elliptic scheme gives a rank-two integral Betti local system after complex realization.

**Check.** For prime ℓ the fiber with the source elliptic curve identified has ℓ+1 geometric choices, the lines in 𝔽_ℓ². Passing to the coarse fiber may identify choices under additional automorphisms of E.

**References.** Diamond and Shurman, *A First Course in Modular Forms*, chapters 1–3, Katz and Mazur, *Arithmetic Moduli of Elliptic Curves*, and Milne, [Introduction to Shimura Varieties](https://jmilne.org/math/xnotes/svi.pdf). For the level-one stack see [MD08](OBJECTS_17_CURVES.md#md08).
