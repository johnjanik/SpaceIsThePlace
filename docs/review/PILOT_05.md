# Pilot 5 · One elliptic curve across the atlas

20 December 2026 · [Coverage](../COVERAGE_MATRIX.md) · [E01–E06](../DIMENSIONS.md#5-one-elliptic-curve-across-bases) · [Claims 0054–0092, 0316–0332](../../data/claims/claims.jsonl)

Fix a pointed elliptic curve E over ℚ. The origin, base, choice of integral model, coefficient field and Frobenius convention all matter. Select the same E throughout a comparison. Only the relevant hypotheses travel with it. The three global intake records stay at intake and E05 is a registered manifestation.

## E01

**11G05, 14H52 · algebraic curve.** E is smooth, projective and geometrically connected of genus one with a rational point. Its Krull dimension is 1. The group of geometric automorphisms fixing the origin is finite of dimension 0. In characteristic zero its order is 2 away from j = 0 and 1728, and 6 and 4 respectively at those values. These are geometric orders. Over ℚ a given automorphism may fail to descend. Allowing translations would change the automorphism problem.

**Lane correction.** The [lane fixture](../LANES.md) gives absence of a canonical real structure as the parking reason. E over ℚ already has a real form by scalar extension along ℚ ⊂ ℝ. The locus E(ℝ) is a smooth nonempty real one-manifold by smoothness and the origin. Keep LN-D01 parked on the scheme card until a real realization is specified. The separate real locus has no live ID. Do not copy the real dimension of E02 onto E01.

## E02

**14H52 · analytic torus.** E over ℂ analytifies to ℂ/Λ. The period lattice has integral rank two. Pointed isomorphisms lift to complex scalings carrying one lattice onto the other. Scaling Λ onto itself gives the pointed automorphism group. This compact complex manifold has complex dimension 1 and underlying real dimension 2. Its first singular cohomology is Hom(Λ,ℤ), free of rank two. The equality of the last two numbers has different explanations.

A comparison must distinguish E(ℝ), the fixed locus of conjugation in E(ℂ), from forgetting the complex charts on all of E(ℂ). See Silverman, *The Arithmetic of Elliptic Curves*, chapters III and VI.

## E03

**14G40 · arithmetic surface.** Supply a regular, integral, proper, flat finite-type model over Spec ℤ and an identification of its generic fiber with E. No minimality is assumed. The dimension formula over the one-dimensional regular base gives total Krull dimension 2. Each closed fiber is a divisor cut out locally by a nonzerodivisor p, pure of dimension 1, as is the generic fiber. Relative dimension belongs to the morphism to Spec ℤ. Regularity of the total space permits singular special fibers.

An automorphism compatible with the chosen generic identification agrees with the identity on the dense generic fiber and therefore everywhere by integrality and separatedness. This differs from allowing arbitrary model automorphisms. Blow up a closed point of a smooth special fiber of a regular model. The new regular proper surface is integral and flat over ℤ by torsion-freeness. The exceptional curve changes the special fiber while the generic fiber stays fixed. Thus generic restriction has no unique inverse on this class of models. See [Stacks Project, models over a DVR](https://stacks.math.columbia.edu/tag/0C2R) for the local setting and [U04](../OBJECTS_12_MODELS.md#u04).

## E04

**14D23, 14H52 · classifier.** Over ℚ the moduli stack of elliptic curves classifies smooth proper genus-one families with a section and section-preserving isomorphisms. In characteristic zero the open Weierstrass locus $4a^3+27b^2\ne0$ in the affine plane has a scaling action of weights 4 and 6. Quotienting subtracts one group dimension, giving stack dimension 1. The stabilizers are finite, with inversion surviving at every geometric point. See [Stacks Project, smooth cover](https://stacks.math.columbia.edu/tag/072S) and [dimension](https://stacks.math.columbia.edu/tag/0AFN).

The coarse j-line also has dimension 1. It forgets inertia and rational forms. LN-C01 on E01 refers to the dimension of this classification problem at the point, LN-D05 on E04 measures the stack itself, and LN-D03 on E01 measures the curve. Equal readings do not establish an identification.

## Geometric relations

| Relation | Supported reading | Limit on traversal |
|---|---|---|
| intmodel · 0075 | Choose E03 together with a generic identification. | Record the choice. The edge card alone supplies no particular model. |
| analytify · 0076 | E01 → base change to ℂ → analytification E02. | The card once said “in the real lane 1 → 2”, corrected on 22 December 2026. The start is Krull 1. Within E02, LN-I02 converts complex 1 to real 2. |
| classif · 0077 | E04 classifies E01. The corresponding mathematical point is Spec ℚ → E04. | Navigation from the classifier to an example is not a universal selection of representatives. |

## E05

**14F40 · CLM-0220–0224.** Algebraic de Rham cohomology in degree one has a line of regular differentials and a one-dimensional quotient $H^1(E,\mathcal O_E)$ by Hodge–de Rham degeneration and genus one. Integration gives the comparison

$$
H^1_{\mathrm{dR}}(E/\mathbb Q)\otimes_{\mathbb Q}\mathbb C
\simeq H^1_{\mathrm{sing}}(E(\mathbb C),\mathbb Q)\otimes_{\mathbb Q}\mathbb C.
$$

The extension to ℂ matters. Neither a choice of periods nor a preferred rational basis follows from rank. CLM-0058 concerns the comparison on E01. Pullback preserves regular differentials and acts contravariantly. CLM-0222 measures a vector space, not a geometric floor. See [AC03](../CLASSIFIERS_11_BASE.md#ac03) and Grothendieck, *On the de Rham cohomology of algebraic varieties* (1966).

## E06

**14F20, 11G05 · arithmetic realization.** For a prime ℓ use geometric cohomology with ℚℓ coefficients. It is the linear dual of the covariant rational Tate module, with contragredient Galois action. The coefficient dimension is 2. The determinant is the inverse cyclotomic character, in contrast to the cyclotomic determinant on the Tate module. For non-CM E, Serre’s open image theorem gives ℓ-adic Lie dimension 4. This concerns the Galois image, not the rank or the curve. See [Zywina’s account of the open image theorem](https://arxiv.org/abs/1102.4656).

The rational representation retains the ℚ-isogeny class among elliptic curves over ℚ. Faltings’s isogeny theorem identifies rational homomorphisms after tensoring with ℚℓ with equivariant maps on rational Tate modules. A nonzero homomorphism of elliptic curves is an isogeny. Conversely an isogeny induces an isomorphism after rationalization. This uses the whole representation, not a coincident trace. See Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörper* (1983), and the correction (1984).

## Global comparison

Only the **h1e** instance of the [global chart](../../data/charts/global.json) is being reviewed. The dynamical socket remains empty. Claims about this instance supply no blanket support for other objects using the same chart edges.

| Intake record | MSC2020 context | Fixed meaning |
|---|---|---|
| h1E · 0072 | [MA12](../OBJECTS_22_MOTIVES.md#ma12) · 14C15, 11G05, 14F40 | Rational Chow summand defined by the diagonal minus origin × E and E × origin. On cohomology this isolates degree one. |
| fE · 0073 | [LI02](../CLASSIFIERS_07_ARITHMETIC.md#li02) · 11G05, 11F11, 11F80 | Normalized weight-two cuspidal newform of level the conductor N of E and trivial character. |
| LEs · 0074 | LI02 · 11G05, 11F11, 11F80 | Finite Hasse–Weil L-function in classical normalization, excluding the archimedean completion. |

The codes above qualify the linked reviews. Reassess individual primary codes at registration.

1. **etale · 0078.** Realize the degree-one projector to obtain E06. Keep its Galois action.
2. **modularity · 0079.** For a good prime p distinct from ℓ, use geometric Frobenius on E06 or arithmetic Frobenius on the Tate module. The two inversions cancel under duality. Both give $P_p(T)=1-a_pT+pT^2$ with $a_p=p+1-\#E(\mathbb F_p)$. Arithmetic Frobenius on E06 instead gives $1-(a_p/p)T+T^2/p$. Use the correct convention before comparing the newform coefficient. That the coefficient equals the count at every prime is the modularity theorem in its first version. See Diamond–Shurman, chapter 8, Theorem 8.8.1 (p. 356), with Definition 8.3.1 and Proposition 8.3.2 (pp. 324–325). The trace on E06 follows by duality.
3. **explicit · 0080.** The newform gives the Dirichlet series with coefficients $a_n$ and first coefficient 1 in its half-plane of absolute convergence. See the same chapter, equation 8.43 (p. 361). For a cusp form of weight 2 the series converges absolutely when Re(s) > 2, by chapter 5, Proposition 5.9.1 (p. 200).
4. **hasseweil · 0081.** With $T=p^{-s}$ multiply the reciprocal local polynomials. For split and nonsplit multiplicative reduction the polynomials are $1-T$ and $1+T$ respectively. For additive reduction use 1. At p = ℓ use an auxiliary prime different from p for the unramified calculation. Equality with the modular L-function uses modularity and local compatibility, not extrapolation from the good-prime tests. See [Breuil–Conrad–Diamond–Taylor, Theorem A](https://dash.harvard.edu/entities/publication/73120378-8338-6bd4-e053-0100007fdf3b) and Diamond–Shurman, *A First Course in Modular Forms*, chapter 8, Theorem 8.8.3 (p. 362). CLM-0079 is a prerequisite, as John Janik confirmed on 23 December 2026.

**CLM-0328, continuation.** L(E, s) continues to all complex s. Page 362 of the same chapter states it as a consequence of Theorem 8.8.3: continuation and the functional equation of the L-function of a newform now hold for L(E, s). The book proves it for newforms in Theorem 5.10.2. The supplied copy of chapter 5 ends at page 203, before section 5.10, so that theorem has not been read for this review. The claim states the continuation only.

**A proof to check.** Drafted by Claude from the pages at hand. It is not the text of Theorem 5.10.2.

1. Let f be the newform of E, with level N and weight 2. Put $\Lambda(s)=\int_0^\infty f(iy)\,y^{s-1}\,dy$.
2. For Re(s) > 2 the series $\sum a_n n^{-s}$ converges absolutely (Proposition 5.9.1, p. 200). Integrating term by term gives $\Lambda(s)=(2\pi)^{-s}\,\Gamma(s)\,L(s,f)$.
3. Let $g=w_Nf$, with $w_N$ the operator of the matrix with rows (0, −1) and (N, 0). It maps cusp forms of weight 2 for Γ₁(N) to cusp forms of the same kind (Exercise 5.5.1, p. 187). In weight 2 the definition gives $f(i/(Ny))=-N\,y^2\,g(iy)$.
4. A cusp form has no constant term, so f(iy) and g(iy) are both at most a constant times $e^{-2\pi y}$ for y ≥ 1. By step 3, f(iy) also tends to 0 faster than every power of y as y → 0.
5. So the integral converges for every complex s, uniformly on compact sets, and Λ is entire. Since 1/Γ is entire, $L(s,f)=(2\pi)^s\,\Lambda(s)/\Gamma(s)$ is entire. CLM-0081 gives L(E, s) = L(s, f).

The proof uses modularity only in its last sentence. The formula was compared with the L-function of each worked curve in PARI/GP 2.15.4, outside the repository, at s = 3, 2.5, 1, 0.5, −0.5 and −1.5. The twelve values differ from PARI by less than 10⁻⁸.

Page numbers of chapters 5 and 8 follow the copies that John Janik supplied on 23 December 2026. Other printings may differ.

## Two tests for information loss

Use $E:y^2=x^3-x$ and its quadratic twist $E':y^2=x^3-4x$. The coordinate change $(x,y)\mapsto(2x,2\sqrt2\,y)$ gives an isomorphism after extending scalars. Both have j = 1728. Their rational forms differ because the ratio 4 of the linear coefficients is not a fourth power in ℚ.

| Curve | Prime | Affine counts by x | With infinity | Trace | Good polynomial |
|---|---:|---|---:|---:|---|
| E | 3 | 1, 1, 1 | 4 | 0 | 1 + 3T² |
| E | 5 | 1, 1, 2, 2, 1 | 8 | −2 | 1 + 2T + 5T² |
| E′ | 3 | 1, 1, 1 | 4 | 0 | 1 + 3T² |
| E′ | 5 | 1, 0, 1, 1, 0 | 4 | 2 | 1 − 2T + 5T² |

**CLM-0316–0327.** These results as twelve proposed claims on E01, each bound to its own equation: the isomorphism over ℚ and over ℚ(√2), j, the traces at 3 and 5 with their counts, the singular equations at 2, and complex multiplication. The map above goes to its negative under √2 ↦ −√2, which is the descent datum of the twist. Over a closure (x,y) ↦ (−x,iy) acts on both, so each has geometric endomorphism ring ℤ[i]. Modulo 3 the two equations coincide, since 4 ≡ 1.

The complex torus and j cannot separate these rational forms. A single trace at 3 also fails, while 5 separates them. Both curves have CM, so neither tests the non-CM dimension claim. At 2 both displayed equations have singular reduction and the good-prime routine must decline them. No bad local factor is inferred just from a nonminimal equation.

## Conductors and newforms of the two curves

The modular side of the comparison, found without counting points.

| Curve | Discriminant | Type at 2 | Conductor | Newform | Expansion |
|---|---|---|---:|---|---|
| E | 2⁶ | III | 32 | η(4z)²η(8z)² | q − 2q⁵ − 3q⁹ + 6q¹³ + 2q¹⁷ + … |
| E′ | 2¹² | I₂* | 64 | η(8z)⁸/(η(4z)²η(16z)²) | q + 2q⁵ − 3q⁹ − 6q¹³ + 2q¹⁷ + … |

1. **Conductor.** Tate's algorithm at 2 gives the exponents 5 and 6. No other prime is bad. An exponent of at least 2 means additive reduction, so both local factors at 2 are 1.
2. **Level 32.** S₂(Γ₀(32)) has dimension 1 and S₂(Γ₀(16)) is zero. The eta quotient is a cusp form of level 32, so it is the only newform there.
3. **Level 64.** S₂(Γ₀(64)) has dimension 3. The old part has dimension 2 and comes from level 32, where T₅ acts by −2. The eta quotient is an eigenform with T₅ = 2, checked up to the Sturm bound 16. It is therefore new, and level 64 has only one newform.
4. **Which newform belongs to which curve.** The newform attached to a curve has the conductor as its level. Each of the two levels has only one newform, so no coefficient is needed to choose it.
5. **The test.** The coefficients at 3 and 5 are 0 and −2 for E, 0 and 2 for E′. The point counts give the same traces. Both sides also agree at every prime from 3 to 97.

**CLM-0329–0332.** The two conductors as claims on E01 and the two newforms as claims on f_E, each bound to its equation. [newforms.py](../../scripts/newforms.py) carries out the steps in integers. The viewer finds the same coefficients another way, as sums of the Gaussian integers α ≡ 1 mod 2+2i of norm n, with the sign (2/n) for E′. Agreement at finitely many primes is a test of CLM-0079 and does not prove it.

**Published table.** Y. Martin and K. Ono, *Eta-quotients and elliptic curves*, Proc. Amer. Math. Soc. 125 (1997), no. 11, 3169–3176.

- **Theorem 1** lists all twelve eta quotients that are newforms of weight 2. The entries for conductors 32 and 64 are the two above.
- **Theorem 2** gives one curve for each. For 64 it is E′ itself. For 32 it is y² = x³ + 4x, a different curve from E. The map (x, y) ↦ (y²/x², −y(1 + x²)/x²) is an isogeny of degree 2 from E to it. Isogenous curves have the same conductor and the same L-function, so the entry covers E as well.
- **Theorem 3** gives the coefficients. They are 0 at p ≡ 3 mod 4. At p ≡ 1 mod 4 write p = (2n+1)² + 4m² with n, m ≥ 0. Then the coefficient is (−1)ⁿ⁺ᵐ(4n+2) at level 32 and (−1)ⁿ(4n+2) at level 64. The checker compares this with the expansions at every prime from 3 to 97.

Theorem numbers follow the manuscript of 6 May 1996 that John Janik supplied on 23 December 2026. The printed version has not been compared with it.

## Four languages and release boundary

| Language | Input and output | Information boundary |
|---|---|---|
| Grothendieck | The pointed family on each test maps into E04. | The coarse invariant omits automorphisms and twists. |
| Tannakian | Compare tensor realizations of the category generated by h¹(E) with a specified fiber functor. | Rank two alone determines neither the tensor category nor its group. |
| Connes | Continuous complex functions recover the compact Hausdorff space underlying E02. | Recovering a distinguished point, arithmetic descent or a metric requires additional data. |
| Scholze | Use étale pushforward to the base and take degree one at a geometric point. | A p-adic comparison needs separate hypotheses, coefficients and period data. |

Keep LN-R01 = 3 blocked until a reviewed registry verifies distinct worlds for E02, E05 and E06. No graph-derived forgetful depth is certified. E05 now has a display name and no independent scaffold tile. Chart support and human acceptance are unchanged. Run **python3 scripts/check_pilot_05.py** to check the typed values, example counts, comparison paths and matrix. Add **--write** to refresh the marked block.
