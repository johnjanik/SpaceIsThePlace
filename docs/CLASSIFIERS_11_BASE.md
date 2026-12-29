# Q11 · Base, local structures and arithmetic rescaling

[Coverage](COVERAGE_MATRIX.md#absolute-candidate-components) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft for human review. Lean unassessed.

The six entries of $\mathcal X_{\rm abs}=(\mathcal X,\mathcal O_{\mathcal X},\Theta,\mathcal C_{\rm mot},\mathcal L,L_{\mathcal X})$ specify a research problem. The proposed base, an individual shtuka over it and a moduli problem classifying such objects must have separate identities. A local theorem below concerns only its stated source and target.

| Component | Available input | Missing comparison |
|---|---|---|
| Base | Adèle class quotient, scaling site, local period geometries | One category of tests with descent and localization |
| Structure | Integral rings, crystalline comparison and complex periods in their own domains | Compatible pullbacks including bad primes and infinity |
| Rescaling | Scaling orbits and abelian covering monodromy | Coherent lift to all proposed coefficients |

Keep the dynamical, motivic and numerical shadows simultaneously accessible. Changing the lens selects a comparison. It cannot establish that the three outputs come from a common object.

The first MSC2020 code is primary. G tracks families, T tensor reconstruction, Cn operator models and Sch categorical coefficients. Status applies to the stated comparison only.

## AC01

**$\mathcal X$ — Absolute arithmetic base** · Q11-001 · MSC2020 14A23 11R56 18F20

Common base and descent · [T27](FAMILIES_16_30.md#t27) · [T36](FAMILIES_31_45.md#t36) · [T45](FAMILIES_31_45.md#t45)

| Principle | Absolute candidate review |
|---|---|
| Structure | Start with the proposed base X and distinguish its prospective dynamical image ℚ× ∖ 𝔸 from the further quotient by finite unit idèles |
| Symmetry | Record stabilizers before passing to orbit sets |
| Dimension | Leave the dimension of X unassigned |
| Classification | Specify objects over each test, their equivalences and coherent descent along covers |
| Realization | Require localization maps to primewise geometry and a comparison at infinity |

**G** Give pullbacks for test maps and verify gluing. **T** A compatible fiber theory can test automorphisms. **Cn** The action groupoid retains isotropy. **Sch** Compare [DC11](OBJECTS_16_OPERATIONS.md#dc11) before calling the base a Gestalt.

**Evidence.** Open requirement. Construct the common source and comparison functors of Three Shadows §§2–3 and 8. Keep the adèle ring with zero distinct from the idèle group. Sites of tests with covers and descent are defined in [SX40](SUPPLEMENTAL_01_DESCENT.md#sx40), and six definitions of schemes over 𝔽₁ are compared in [DG19](OBJECTS_14_ABSOLUTE.md#dg19). Connes and Consani construct a curve (Spec ℤ)_𝔽₁ by pulling the 𝔽₁-structure sheaf of the arithmetic site back to Spec ℤ, see [On the Absolute Geometry of Spec ℤ](https://arxiv.org/abs/2606.06604) (2026). None of these is chosen as the base X.

**Loss.** An orbit set can identify objects while discarding their automorphism groups. A list of local fibers does not specify gluing.

**Check.** For rational multiplication on 𝔸 the zero adèle has stabilizer ℚ×. Any adèle with at least one nonzero component has trivial rational stabilizer. This tests the quotient presentation before taking finite units.

## AC02

**$\mathcal O_{\mathcal X}$ — Integral, analytic and period structures** · Q11-002 · MSC2020 14F30 14G45 14F20

Integral crystalline benchmark · [T27](FAMILIES_16_30.md#t27) · [T29](FAMILIES_16_30.md#t29) · [T44](FAMILIES_31_45.md#t44)

| Principle | Absolute candidate review |
|---|---|
| Structure | Fix a complete discretely valued mixed-characteristic field K with perfect residue field and absolute Galois group G_K |
| Symmetry | Morphisms must intertwine Frobenius and the realized Galois action |
| Dimension | Lattice rank is separate from the dimension of a period space |
| Classification | Use prismatic F-crystals on the ring of integers of K, over the absolute prismatic site of [LC21](CLASSIFIERS_06_REALIZATIONS.md#lc21) |
| Realization | Étale realization gives G_K-stable lattices in crystalline representations |

**G** Specify the prisms and base change. **T** Check unit and tensor maps. **Cn** No scaling flow is recovered by this equivalence. **Sch** Keep the Frobenius isomorphism after inverting the prism ideal.

**Evidence.** Local theorem. Bhatt–Scholze, Theorem 5.6, gives the stated equivalence. A comparison with the proposed global structure still needs a localization functor and a specified modification or leg as in [LC02](CLASSIFIERS_06_ARITHMETIC.md#lc02).

**Loss.** Inverting p forgets which embedded lattice was chosen. A ramified representation cannot simply be assumed crystalline.

**Check.** The unit crystal realizes the trivial rank-one integral representation. Inside the rational line the inclusions of ℤₚ and pℤₚ differ by index p even though their rational spans agree.

## AC03

**$\mathcal O_{\mathcal X}$ — Integral, analytic and period structures** · Q11-002 · MSC2020 14F40 14C15 11G05

Archimedean and filtered comparison · [T27](FAMILIES_16_30.md#t27) · [T44](FAMILIES_31_45.md#t44) · [T17](FAMILIES_16_30.md#t17)

| Principle | Absolute candidate review |
|---|---|
| Structure | For a smooth projective variety over ℚ compare rational Betti and filtered de Rham cohomology after extending to ℂ |
| Symmetry | Record complex conjugation and changes of rational basis |
| Dimension | Hodge numbers refine rank |
| Classification | Require compatibility of period maps with tensor products and duals |
| Realization | Test the unit, a Tate line and then H¹ of an elliptic curve |

**G** Pullback must commute with comparison. **T** Fix the Tate convention. **Cn** A real-time action supplies no period matrix. **Sch** Record the comparison over the extended scalars.

**Evidence.** Benchmark. In cohomological conventions ℚ(−1) has Hodge type (1,1). Its de Rham generator represented by dz/z on the multiplicative group integrates to 2πi on the positive unit circle, as in [LC19](CLASSIFIERS_06_REALIZATIONS.md#lc19). This is a separate example of comparison for a smooth open variety.

**Loss.** The rational vector space alone cannot distinguish the Tate line from the unit. A complex comparison alone omits the integral model.

**Check.** For an elliptic curve the de Rham H¹ has rank two with a one-dimensional Fil¹. A candidate retaining only two unfiltered coordinates fails this test.

## AC04

**$\Theta$ — Arithmetic rescaling** · Q11-003 · MSC2020 37C27 11R37 11R18

Abelian orbit transport with a direction check · [T27](FAMILIES_16_30.md#t27) · [T41](FAMILIES_31_45.md#t41) · [T36](FAMILIES_31_45.md#t36)

| Principle | Absolute candidate review |
|---|---|
| Structure | Use the prime orbit of length L = log p and the lifted fiber of prime-to-p units from Connes–Consani. Read a unit u as ζ ↦ ζᵘ on prime-to-p roots of unity, the inverse of its image under the reciprocity map of [LI01](CLASSIFIERS_07_ARITHMETIC.md#li01) |
| Symmetry | In logarithmic coordinates the diagonal quotient identifies (t,u) with (t+L,pu) |
| Dimension | L is a period and does not determine a coefficient rank |
| Classification | For positive real-coordinate scaling start at (0,u) and return from (L,u) to (0,p⁻¹u) |
| Realization | To implement arithmetic Frobenius u ↦ pu take the reverse loop in these coordinates, or explicitly invert the forward deck action |

**G** Track the base point and orientation. **T** Compose the chosen deck element with the coefficient representation. **Cn** Distinguish this action from KMS modular time. **Sch** Record gluing and comparison maps separately.

**Evidence.** Cover theorem. Connes–Consani, Theorem 1.1 and equation (4), supply the mapping torus. The indicated loop choice reconciles that presentation with [MA24](OBJECTS_22_ABSOLUTE.md#ma24) using arithmetic Frobenius. On the adèle class space extending the lift beyond abelian transport remains open. Deninger’s dynamical systems for arithmetic schemes (2018) have a cover for every Galois extension of ℚ, and the return along a closed orbit over an unramified p acts there as a Frobenius element.

**Loss.** Quadratic characters take equal values on an element and its inverse and cannot audit the direction. Arithmetic rescaling also differs from centering and dividing tensor weights by √n.

**Check.** At p = 2 project the prime-to-p units onto (ℤ/5)×. Arithmetic Frobenius is 2, inverse 3. For the complex character with χ(2) = i the predicted scalars are i and −i. Use the marked character, since the rational two-dimensional sum of conjugate characters hides this swap.

### Sources and related records

Project note *Three Shadows of Absolute Arithmetic Geometry*, §§2–3, 7–8 · [Connes–Consani, Theorem 1.1](https://arxiv.org/abs/2401.08401) · Deninger, [Dynamical systems for arithmetic schemes](https://arxiv.org/abs/1807.06400), Corollary 3.3 and Theorem 6.1 · Morishita, [On a relation between Deninger’s foliated dynamical systems and Connes–Consani’s adelic spaces](https://arxiv.org/abs/2508.15971) (2025), section 2.2, and Theorem 3.6, which compares both spaces for abelian extensions and reverses the flow · [Bhatt–Scholze, Theorem 5.6](https://arxiv.org/abs/2106.14735) · [Local models](OBJECTS_22_SHTUKAS.md#ma17) · [Periods](CLASSIFIERS_06_REALIZATIONS.md#lc19) · [Prime orbit](CLASSIFIERS_10_SCALING.md#sc02).
