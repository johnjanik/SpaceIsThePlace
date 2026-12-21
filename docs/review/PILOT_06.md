# Pilot 6 · The sign motive of ℚ(i)

20 December 2026 · [Matrix](../COVERAGE_MATRIX.md) · [Arithmetic register](../ARITHMETIC.md#6-the-quadratic-test) · [Claims](../../data/claims/claims.jsonl)

**At 3 the return recovers the entire rational C₂ action. At 5 it forgets the action. Both functors are faithful.** The difference can be seen with two lines on the same circle. Select the prime before asking which objects the dynamical realization distinguishes.

| World | Record | What the comparison preserves |
|---|---|---|
| Motivic | M04 | Sign projector on a two-point geometric fiber |
| Galois | M05 | Nontrivial action of the quadratic quotient |
| Automorphic | M07 | Quadratic idèle class character with specified local normalization |
| Analytic | M08 | Dirichlet beta function with its local factors |

The fifth dot A10 is an additional prime-dependent comparison. M06 is a Dirichlet description and M09 supplies local factors. They are not extra global worlds. M01–M03 are source cards. M06 and M09 are registered manifestations. Keep all names and MSC assignments in [Arithmetic](../ARITHMETIC.md). The comparisons below apply to the m04 instance of the [global chart](../../data/charts/global.json), with no general Langlands assertion.

## M01

**0189–0194.** A map out of ℚ[t]/(t²+1) selects a root. The irreducible separable quadratic gives a field of degree two, with square class −1. Its deck group has two elements and dimension zero. See the source computation below.

## M02

**0195–0200.** The unique nonidentity element has order two, generates the group and exchanges the two embeddings. Every group automorphism fixes this generator. Thus M02 has order two while Aut(M02) has order one.

## M03

**0201–0207.** Use the rational projector calculation below. In an eigenbasis, commuting with diag(1,−1) forces both off-diagonal entries to vanish. Invertible intertwiners form 𝔾ₘ × 𝔾ₘ, of dimension 2. The deck involution is only a finite subgroup. The coarse rank-two multiplicity pairs (2,0), (1,1), (0,2) are isolated. The unframed component at (1,1) is the classifying stack of that torus, of dimension −2 by [B02](PILOT_04.md#b02). Floor zero records M01's Krull dimension. Neither rank nor classifier dimension determines this placement.

## M04

**Source and projector · 0093–0095.** M01 is Spec ℚ(i) over ℚ. It represents solutions of $x^2+1=0$ in ℚ-algebras. The field spectrum has one point, Krull dimension zero and degree two. After base change to an algebraic closure the two embeddings are exchanged by complex conjugation c, generator of M02. On the rational permutation object M03 the projectors are

$$
e_+=(1+c)/2,\qquad e_-=(1-c)/2.
$$

They sum to the identity, multiply to zero and have images spanned by (1,1) and (1,−1). The second image is M04. Both have rank one, weight zero and Hodge type (0,0). The eigenbasis has determinant −2, so this particular splitting does not descend to the integral lattice at 2. This coefficient issue is separate from ramification at the base prime 2.

**Placement.** Retain a link to the source floor labeled “Krull 0 of M01”. With a strict intrinsic-dimension filter park M04 and its coefficient manifestations. The unqualified LN-D03 value in the live data needs that owner annotation. Degree 2, rank 1, weight 0 and period log p require separate labels.

**Symmetry and classification · 0096–0100.** Over ℚ every involution splits into its two eigenspaces. Equivariant maps preserve them. Thus the sign and unit exhaust the simple rational representations. Rational finite étale correspondences on the splitting extension act as equivariant matrices on the two embeddings. The orbit indicators on pairs give the identity and swap matrices. Splitting idempotents and taking finite sums gives the quadratic Artin category equivalent to rational C₂ representations. This justifies the LN-R02 equivalence reading on this restricted category. It gives no equivalence with unstructured vector spaces or with all local systems.

| Question | Answer | Display consequence |
|---|---|---|
| Which group acts through the sign? | C₂, image order 2 and ℓ-adic Lie dimension 0 | The image belongs to M05. |
| Which linear automorphisms commute with the action on M04? | Every nonzero scalar. The algebraic automorphism group is 𝔾ₘ of dimension 1. | LN-SY01 is 1 for this owner. The card’s 0 and order 2 describe a different group. |
| Which tensor automorphisms preserve the fiber functor? | A scalar on the sign must square to 1 because its tensor square is the unit. This gives μ₂ ≅ C₂ over ℚ. | Recover the acting group by tensor reconstruction. |

The space of framed one-dimensional characters is cut out by $t^2=1$. Its sign point is reduced and isolated. Forgetting the frame retains scalar automorphisms, so its unframed stack component is B𝔾ₘ of dimension −1 by [Pilot 4](PILOT_04.md#b02). Rigidity alone cannot justify LN-C01 = 0 without specifying the classifier. The count LN-R01 = 5 also remains pending a stamped registry. Both claims are blocked.

## M05

**Galois character · 0101–0105.** Restrict the absolute Galois group to ℚ(i) and take its sign. Its kernel fixes exactly ℚ(i). For odd p, arithmetic Frobenius on the residue field acts by $i\mapsto i^p$. The eigenvalue on the sign line equals +1 for p ≡ 1 and −1 for p ≡ 3 modulo 4. This agrees with M06, the primitive character modulo 4. It cannot factor through modulus 2 because it distinguishes 1 from 3.

At 2 the identity $2=-i(1+i)^2$ in ℤ[i] gives total ramification. Inertia surjects onto C₂. The sign has no inertia invariants. The value χ₋₄(2) = 0 extends a Dirichlet character by zero and cannot be an invertible return matrix. The sign squared is trivial, so taking invariants after tensoring gives rank 1, whereas tensoring the two invariant spaces gives rank 0. Keep inertia until the local factor is formed.

## M06

**0208–0212.** The two units modulo 4 form C₂. Sending 3 to −1 defines its nontrivial character. It cannot descend modulo 2 since 1 and 3 then agree, so the conductor is 4. Extend by zero on even inputs. Compare M05 at odd primes and the idèle normalization below.

## M07

**Reciprocity · 0106–0107.** Use the idèle class group A04 and normalize reciprocity by arithmetic Frobenius on unramified uniformizers. One explicit character on idèles x is

$$
\operatorname{sgn}(x_\infty)\,
\chi_{-4}(2^{-v_2(x_2)}x_2)
\prod_{p\ \mathrm{odd}}\chi_{-4}(p)^{v_p(x_p)}.
$$

Evaluate the 2-adic unit modulo 4. Only finitely many valuations contribute. On a diagonal odd prime the two identical signs cancel, on 2 both finite contributions are 1, and on −1 the real and 2-adic signs cancel. Multiplicativity gives triviality on every diagonal rational unit, including fractions. The character descends to A04, with odd parity at infinity and conductor exponent two at 2. Its local value on 2 is 1 in this normalization while its restriction to 2-adic units is nontrivial. Neither that uniformizer value nor the Dirichlet zero replaces the inertia calculation.

## M08

**Finite L-function · 0108–0111.** For $T=p^{-s}$ take the reciprocal determinant on inertia invariants as in M09. The denominators below are polynomials, before taking reciprocals.

| Prime | Sign invariant rank | Sign denominator | Full M03 denominator |
|---|---:|---|---|
| 2, ramified | 0 | 1 | 1−T |
| 3, inert | 1 | 1+T | 1−T² |
| 5, split | 1 | 1−T | (1−T)² |

On the zero-dimensional invariant space the empty determinant is 1. The full permutation object retains the unit factor even at 2. Absolute convergence for Re(s) > 1 permits Euler expansion and gives

$$
L(s,M04)=L(s,M05)=L(s,M07)=\beta(s)
=\sum_{n\ge0}\frac{(-1)^n}{(2n+1)^s},
\qquad L(s,M03)=\zeta(s)\beta(s).
$$

These are finite-place products. For completion, odd parity uses $\Gamma_{\mathbb R}(s+1)$ with $\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2)$ and conductor factor $4^{s/2}$. Keep these separate from every prime orbit.

## M09

**0213–0219.** Apply the M08 determinant calculation prime by prime. On the unramified line the determinant is 1−χ₋₄(p)T. At 2, inertia contains conjugation acting by −1. The invariant subspace is zero and the empty determinant equals 1. There is no zero Frobenius eigenvalue. Absolute convergence for Re s > 1 permits multiplying the geometric series to recover M08.

## A08

**Marked orbit · 0112.** In the Riemann sector A07 take the adèle with p-coordinate zero and all other coordinates one. After scaling, a rational compensator must be a unit at all primes other than p and positive at infinity. Hence it is a power of p. Every such power works after dividing by the finite units. The stabilizer is $p^{\mathbb Z}$. The homogeneous orbit parameter is a real circle, dimension 1. This computation uses A07, not the raw quotient A05.

## A09

**Period · 0113.** With scaling by $e^t$ the additive stabilizer is $(\log p)\mathbb Z$. Its least positive element identifies p by exponentiation. The same base period works for both lines. It gives no choice of representation.

## A10

**Transport · 0114.** For an odd prime choose the arithmetic return. Glue $(t+\log p,v)$ to $(t,\rho(\mathrm{Frob}_p)v)$. In the diagonal cover convention $(t,u)\sim(t+\log p,pu)$ a forward lift returns by $p^{-1}$. Use the reverse loop or invert this deck action for the arithmetic convention. The sign hides any reversal. As an independent check, the order-four character modulo 5 sending 2 to i sends its inverse 3 to −i. Here 2 is unramified for the modulo-5 example only.

## Transport

- **0115–0118.** Follow M04 → M05 by étale realization, then M05 → M07 by abelian reciprocity, and M07 → M08 by its Hecke series. The direct M04 → M08 path agrees prime by prime. The chart label “modularity” here specializes to class field theory.
- **0119–0120.** The global flow arrow ends at A10. The graph relation flowglue points to A08, the base. Its text about separating the lines needs the inert-prime condition. At a split prime even the added transport agrees.
- **0121–0123.** On [route steps 5–7](../../data/routes/prime-to-adele.json), indexed from zero, mark the orbit, read the period, then add coefficients. Reversing the last step forgets the coefficient. The comparison with Z20 in step 8 stays dashed. No absolute shtuka follows from this example.

### The same functor test at two primes

Use the functor from rational C₂ representations to finite-rank rational local systems on the oriented circle given by restriction along ℤ → C₂, sending 1 to Frobenius. The following are independent claims about that entire domain, not properties inferred from a single line.

| Property | p = 3 · 0124–0129 | p = 5 · 0130–0135 |
|---|---|---|
| Faithful | Yes | Yes |
| Full | Yes | No |
| Fully faithful | Yes | No |
| Essentially injective | Yes | No |
| Essentially surjective | No | No |
| Conservative | Yes | Yes |

At 3 the generator surjects onto C₂. Intertwining the return is exactly intertwining c, which proves full faithfulness. At 5 every return is the identity. The unit and sign images are isomorphic and their Hom space gains a dimension. At both primes maps keep their underlying matrices, and an invertible intertwiner has an equivariant inverse. A rational line with return 2 is outside both images because every return in the image squares to the identity. This supplies a negative witness for essential surjectivity. No observed collision licenses an ID merge.

## Four languages and evidence

| Language | Test and scope |
|---|---|
| Grothendieck | Evaluate M01 on test algebras and keep descent on geometric points. |
| Tannakian | Use [AC05–AC07](../CLASSIFIERS_11_COEFFICIENTS.md#ac05) for the fiber functor, intertwiners and ramification. |
| Connes | The abelian cover supplies unramified monodromy once the extension and orientation are specified. See [Connes–Consani, Theorem 1.1 and equation (4)](https://arxiv.org/pdf/2501.06560) and [AC04](../CLASSIFIERS_11_BASE.md#ac04). |
| Scholze | Push the constant ℚℓ sheaf along the finite étale source map and split the permutation sheaf by the two projectors. This requires no global absolute geometry. |

See also [MA24](../OBJECTS_22_ABSOLUTE.md#ma24), [the signed amendment](AMENDMENT_2026-12-20_SAMENESS_PROPERTIES.md), [the manuscript](../SpaceIsThePlace.tex#L999-L1017), and Neukirch, *Algebraic Number Theory*, chapters VI–VII. The [regression script](../../scripts/check_pilot_06.py) tests finite witnesses and ledger consistency. Run it with python3, adding **--write** to update this pilot’s matrix block. The general arguments above require human review. App measurements, support flags and the decision log are unchanged.
