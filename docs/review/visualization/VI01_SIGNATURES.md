# VI01 · What kind of object is E?

24 December 2026 · Proposed by Claude · Independent mathematical reviewer unassigned · [Work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [Pilot 5](../PILOT_05.md) · [Edge types](../GPT_PROPOSAL_ET_REGISTRY.md) · [Packet](../comparisons/inclusions.json)

E01 is a pair (C, O): a smooth projective curve C of genus one over ℚ and a rational point O on it. The pair is an object of the groupoid E04(ℚ). Its curve C is a ℚ-scheme of finite type.

The packet answers two questions. Which classes does E01 belong to, and what happens when its origin is forgotten? It holds three kinds of arrow. A membership says that an object has a property. An inclusion says that one property implies another. Neither changes the object. Forgetting the origin does: the curve and all its points stay, O among them, and only the choice of O is dropped. The picture draws the three differently, and the build rejects an inclusion that starts or ends at the pairs. Nothing here is a live relation, and no claim is accepted.

## Conventions

- The base is ℚ. The common universe is the category of schemes over ℚ with all maps over ℚ.
- A class is a property of ℚ-schemes that isomorphisms over ℚ preserve. The inclusions below are implications between such properties. They say nothing about maps, so their type is `subclass-of`. Between two schemes we take all maps over ℚ. With this choice every class spans a full subcategory of the universe, and no row and no claim uses that. The forgetting arrow uses fewer maps: isomorphisms over ℚ, and between pairs only those that carry origin to origin.
- A scheme of finite type over ℚ is glued from finitely many pieces, each given by finitely many polynomial equations in finitely many variables. Proper is the algebraic form of compact: no point is missing.
- A smooth projective curve below is always of dimension one and geometrically connected, which means that it stays connected after every extension of the base field. Its genus is the dimension of H¹(X, 𝒪_X) over ℚ. For a smooth plane curve of degree d this is (d − 1)(d − 2)/2, so a line and a conic have genus 0 and a cubic has genus 1.
- The Jacobian of a curve is a projective group variety whose dimension is the genus. Its rank is the largest number of independent rational points of infinite order on it.
- A curve with an origin is a pair (C, O) of a genus-one curve C over ℚ and a point O in C(ℚ), see [Y05](../../OBJECTS_10_GROUPS.md#y05). An elliptic curve over ℚ is such a pair. The pairs, with the isomorphisms over ℚ that carry origin to origin, form the groupoid E04(ℚ), the ℚ-points of [E04](../PILOT_05.md#e04). A groupoid is a category in which every map is an isomorphism. E04 and Y05 say proper instead of projective. For a smooth curve over a field the two words mean the same.
- E01 stands for any of these pairs. The calculations bind it to the worked curve E: y² = x³ − x with O the point at infinity.
- A translation adds one chosen point P of C(ℚ) in the group law of (C, O). It is written τ_P. Addition is a map of varieties over ℚ (Silverman, *The Arithmetic of Elliptic Curves*, III.3.6), and τ₋P undoes τ_P. So τ_P is an isomorphism from C to itself over ℚ.

## Signature rows

`pointed` means the curves with an origin, `genus-one` the smooth projective curves of genus one, `curves` all smooth projective curves, `finite-type` the schemes of finite type over ℚ and `schemes` all schemes over ℚ. `forget-origin` is the functor F of the next section, and `C` is the curve of the pair E01.

| Relation | Display | Ordered steps | Named inputs and intermediates | Result | Scope | Evidence |
|---|---|---|---|---|---|---|
| member | E01→pointed | ET01.instance-of | object=E01 class=pointed | pointed | pointed/ℚ | 54 |
| forget | pointed→genus-one | ET03.forget-structure | functor=forget-origin source=pointed target=genus-one variance=covariant | genus-one | isomorphisms/ℚ | 337 338 339 340 |
| curve | E01→C | ET03.apply-functor | functor=forget-origin input=E01 | C | isomorphisms/ℚ | 54 |
| under | C→genus-one | ET01.instance-of | object=C class=genus-one | genus-one | ℚ-schemes | 54 |
| genus | genus-one→curves | ET01.subclass-of | smaller=genus-one larger=curves | curves | ℚ-schemes | 341 |
| proper | curves→finite-type | ET01.subclass-of | smaller=curves larger=finite-type | finite-type | ℚ-schemes | 342 |
| scheme | finite-type→schemes | ET01.subclass-of | smaller=finite-type larger=schemes | schemes | ℚ-schemes | 343 |

The scope `pointed/ℚ` consists of all pairs (X, x) of a ℚ-scheme X and a point x in X(ℚ). Such a pair lies in `pointed` when X is a smooth projective curve of genus one. The first four rows form a square: E01 is one of the pairs, F sends the pairs to the genus-one curves, and its value C at E01 is one of them. An instance followed by inclusions composes, so C is of finite type by CLM-0341 and CLM-0342. No such chain starts at E01 itself, because `pointed` is no class of the universe.

## Forgetting the origin

Let F send (C, O) to the curve C, and an isomorphism of pairs to the same map between the curves. F keeps identities, compositions and the direction of maps, so it is a covariant functor. The target is the groupoid of genus-one curves with all isomorphisms over ℚ. Its objects are the members of the class `genus-one`. The value of F at E01 is the underlying curve of E01.

Four questions about F have separate answers. Faithful: do different maps of pairs stay different? Full: does every isomorphism between the underlying curves come from a map of pairs? Essentially injective: are two pairs isomorphic when their curves are? Essentially surjective: is every genus-one curve isomorphic to the curve of some pair?

**CLM-0337, faithful.** A map of pairs is a map of curves with a condition on the origin. Two maps of pairs with the same underlying map are equal.

**CLM-0338, not full.** For P ≠ O the translation τ_P is an isomorphism from the curve C to itself, and it carries O to P. It comes from no map of pairs (C, O) → (C, O). [CLM-0347](#the-worked-curve) gives one by a formula. For a curve with C(ℚ) = {O} nothing is lost, because every automorphism of the curve over ℚ then keeps O. This happens. For y² = x³ + 7 the program PARI/GP finds trivial torsion and rank 0.

**CLM-0339, no two classes merge.** Let f: C → C′ be an isomorphism of curves over ℚ between two pairs (C, O) and (C′, O′), and put P = f(O). Then τ₋P ∘ f carries O to O′, where the translation is taken on (C′, O′). So curves that are isomorphic after forgetting were isomorphic as pairs. This uses the group law and fails in higher genus. On the curve y² = x⁵ + 1 of genus 2 every automorphism commutes with y ↦ −y (Hartshorne, *Algebraic Geometry*, IV.5). That map fixes the point at infinity and moves (0, 1), so no automorphism carries one of these rational points to the other.

**CLM-0340, not every genus-one curve is reached.** A curve in the image has a rational point. The curve D [below](#a-genus-one-curve-without-a-real-point) has none. Conversely a genus-one curve with a rational point is the image of the pair it forms with that point. So the curves that are reached, up to isomorphism, are those in the overlap of [CLM-0344](#four-cases).

By CLM-0337 and CLM-0338 the functor forgets structure in the sense of [LN-S01](../../LANES.md): it is faithful and not full. What it forgets is the choice of a point. Over a genus-one curve C the possible choices are the points of C(ℚ), and there may be none.

F is the composite of two steps. The first forgets which point was chosen and leads to the genus-one curves with a rational point. It is faithful and not full, so it forgets structure. The second forgets that a point exists. It is full and faithful and misses D, so it forgets a property.

The same four answers hold when maps need not be isomorphisms, as long as a map of pairs still carries origin to origin. The first proof never uses that a map is invertible, translations still decide the second, and only isomorphisms enter the last two.

## Strict inclusions

Each inclusion has a proof and a control, an object of the larger class outside of the smaller one.

**CLM-0341, genus one.** The implication is part of the definition. The projective line ℙ¹ is a smooth projective curve, and H¹(ℙ¹, 𝒪) = 0.

**CLM-0342, finite type.** A projective scheme over ℚ is a closed subscheme of a projective space, so finitely many affine pieces cover it, and the ring of each is a finitely generated ℚ-algebra. The affine line 𝔸¹ is of finite type. Its image in ℙ¹ is not closed, because the point at infinity is missing. So 𝔸¹ is not proper over ℚ, hence not projective.

**CLM-0343, the universe.** Every scheme of finite type is a scheme. The spectrum of the field ℚ(t), the generic point of 𝔸¹, is not of finite type. By Zariski’s lemma a field that is finitely generated as a ℚ-algebra is a finite extension of ℚ, and t is transcendental over ℚ.

See Hartshorne, *Algebraic Geometry*, II.3 for finite type, II.4 for proper and projective maps, IV.1 for the genus.

The order view leaves out every line that follows from two others. It compares only the classes listed here, so a class in between, such as the projective schemes, may be missing. Area, height and distance mean nothing.

## Four cases

**CLM-0344.** Two properties of smooth projective curves over ℚ can be compared, because both speak about the same objects: having genus one and having a rational point. All four cases occur.

| | rational point | no rational point |
|---|---|---|
| genus one | E: y² = x³ − x, with four rational points | D, see below |
| other genus | ℙ¹ | the conic N: x² + y² + z² = 0 in ℙ² |

N is smooth of genus 0. The only real solution of its equation is zero, so N has no real point. Smooth plane curves and smooth intersections of two quadrics in ℙ³ are geometrically connected (Hartshorne, III, Exercise 5.5).

The region “genus one with a rational point” differs from the groupoid of curves with an origin. A curve in the region has some rational point. A curve with an origin has one chosen. The worked curve has four rational points, so four pairs lie over it. They are isomorphic to each other by translations.

## An overlap nobody has decided

**CLM-0345.** Compare genus one with the property that the Jacobian has rank at least 100, again among smooth projective curves over ℚ.

- The worked curve y² = x³ − x has genus one and rank 0, by CLM-0346. The curve D is a torsor under it, so its Jacobian is the same elliptic curve. ℙ¹ and the conic N have genus 0, and their Jacobian is a point. None of these four has the second property.
- There are curves of higher genus with the second property. The point P = (3, 5) on E₁: y² = x³ − 2 has infinite order, because 2P = (129/100, −383/1000) and a point of finite order has integer coordinates (Nagell and Lutz). Cut the abelian variety E₁¹⁰⁰ with 99 general hypersurfaces over ℚ. They exist because ℚ is infinite. By Bertini’s theorem this gives a smooth geometrically connected curve Γ, and by the Lefschetz theorem its Jacobian maps onto E₁¹⁰⁰. So the genus of Γ is at least 100. By Poincaré’s complete reducibility the Jacobian contains E₁¹⁰⁰ up to isogeny over ℚ, so its rank is at least 100.
- For genus one nobody knows. The Jacobian of a genus-one curve is an elliptic curve, also when the curve itself has no rational point. So the question asks for an elliptic curve over ℚ of rank at least 100. As of December 2026 none has been found. [Dujella’s table](https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html) lists the records. For a single curve descent bounds the rank in terms of the bad primes. No theorem gives one bound for all curves. The heuristic of Park, Poonen, Voight and Wood, *A heuristic for boundedness of ranks of elliptic curves*, J. Eur. Math. Soc. 21 (2019), suggests that only finitely many elliptic curves over ℚ have rank above 21. It proves nothing, and it does not say whether 100 occurs.

The picture therefore marks this overlap as undecided. It says neither that the overlap is empty nor that something lies in it. [CLM-0345](../../../data/claims/claims.jsonl) has the mathematical status unknown. No line of the order rests on it.

## The worked curve

E: y² = x³ − x, with O the point at infinity. E is smooth because x³ − x has three different roots, and a smooth plane cubic has genus one. [check_inclusions.py](../../../scripts/check_inclusions.py) repeats the calculations of this section and the next in exact arithmetic. Two arguments differ there. It replaces the parity argument of the descent by a search modulo 16, and it tests that D is smooth through the pencil of the two quadrics instead of the gradients.

**CLM-0346, rational points.** E(ℚ) = {O, (0, 0), (1, 0), (−1, 0)}. For a rational point P = (x, y) the numbers x, x − 1 and x + 1 are b, c and bc up to squares, with b and c among ±1, ±2, because the differences of the roots 0, 1, −1 have no other prime factor than 2. Where one of the three numbers is 0, the product of the other two takes its place. O gets the pair (1, 1). The sixteen pairs (b, c) form a group, and P ↦ (b, c) is a homomorphism from E(ℚ) to it with kernel 2E(ℚ), see Silverman, *The Arithmetic of Elliptic Curves*, Proposition X.1.4.

The four rational points above have the pairs (1, 1), (−1, −1), (1, 2) and (−1, −2). These four pairs form a subgroup, so if one pair of a coset comes from a point, every pair of that coset does. A point with pair (b, c) and y ≠ 0 solves bX² − cY² = W² and bcZ² − bX² = W² in integers that are not all even. In two of the three other cosets b and c have opposite signs, and zero is the only real solution. The third coset contains (2, 1). There the two equations force W, Y, X and Z to be even in turn.

So E(ℚ)/2E(ℚ) has order 4. All points of order two are rational, so this order is 2ʳ⁺² for the rank r, and r = 0. Reduction modulo 3 is injective on torsion, and E has four points modulo 3. The rank statement is Fermat’s theorem that 1 is not a congruent number.

**CLM-0347, a translation.** The line through (x, y) and (0, 0) meets E in a third point, and reflecting it gives τ(x, y) = (−1/x, y/x²) for P = (0, 0). The formula extends to an isomorphism from E to itself over ℚ. It exchanges O with (0, 0) and (1, 0) with (−1, 0), and τ ∘ τ is the identity. The table lists the three translations that move O.

| P | τ_P(x, y) | O goes to | (0, 0) goes to | (1, 0) goes to | (−1, 0) goes to |
|---|---|---|---|---|---|
| (0, 0) | (−1/x, y/x²) | (0, 0) | O | (−1, 0) | (1, 0) |
| (1, 0) | ((x + 1)/(x − 1), −2y/(x − 1)²) | (1, 0) | (−1, 0) | O | (0, 0) |
| (−1, 0) | ((1 − x)/(1 + x), −2y/(x + 1)²) | (−1, 0) | (1, 0) | (0, 0) | O |

**CLM-0348 and CLM-0349, automorphisms over ℚ.** An automorphism that keeps O has the form (x, y) ↦ (u²x, u³y) with u⁴ = 1. Over ℚ this leaves u = ±1, so there are 2. An automorphism f of the curve carries O to some P, and τ₋P ∘ f keeps O. So there are 4 · 2 = 8.

Both numbers are statements over ℚ. Over an algebraic closure 4 automorphisms keep O, because j = 1728, see [CLM-0326](../PILOT_05.md#two-tests-for-information-loss). CLM-0082 leaves out this value of j. Infinitely many move O there, because every point gives a translation. So without the origin the geometric automorphism group has dimension 1, and with it dimension 0 (CLM-0055).

So forgetting the origin merges no two isomorphism classes of pairs, by CLM-0339, and some classes of genus-one curves come from no pair, by CLM-0340. This concerns objects. For maps, the worked curve has 2 automorphisms over ℚ that keep O and 8 in all.

## A genus-one curve without a real point

**CLM-0350.** Let D be the curve ut = z², w² + u² + 4t² = 0 in ℙ³ with coordinates t, u, z, w.

- *No real point.* A real solution of the second equation has w = u = t = 0. Then z² = ut = 0 as well.
- *Smooth.* At a singular point the gradients (u, t, −2z, 0) and (8t, 2u, 0, 2w), in the order t, u, z, w, are proportional. If w ≠ 0, then u = t = z = 0, and the second equation gives w = 0. If w = 0, the first two entries give u² = 4t², and the second equation gives u² = −4t². So t = u = 0, and then z = 0.
- *Genus one.* D is a complete intersection of two quadrics in ℙ³, so it is geometrically connected and its canonical bundle is trivial. By Serre duality H¹(D, 𝒪) has the dimension of H⁰(D, 𝒪), which is 1.

Where t = 1 the equation is w² = −z⁴ − 4.

**CLM-0351, D and E.** Over ℚ(i) the map

ψ(z, w) = (−(z² − iw)/2, iz(z² − iw)/2)

is an isomorphism from D to the curve E, with inverse (x, y) ↦ (iy/x, −i(x + 1/x)). Both coordinates of the inverse stay the same when i becomes −i and (x, y) becomes (−1/x, y/x²). Let a bar denote complex conjugation. Then ψ̄ = τ ∘ ψ with the translation τ of CLM-0347. So a point of D with coordinates in ℚ(i) and its conjugate correspond to Q and τ(Q̄) on E.

D is what one obtains from E when conjugation is replaced by conjugation followed by τ. The translation τ therefore explains two of the four answers about F. It is a map of the curve that comes from no map of pairs, so F is not full. Together with conjugation it gives the curve D, which comes from no pair, so F is not essentially surjective. The second effect depends on the point. With (−1, 0) in place of (0, 0) the same construction gives E again, because (−1, 0) = Q − Q̄ for Q = (i, 1 − i).

E acts on D by translations, and exactly one point of E carries a given point of D to another given one. Such a curve is called a torsor under E, and its Jacobian is E. The class of D comes from the homomorphism that sends conjugation to the point (0, 0). See Silverman, *The Arithmetic of Elliptic Curves*, X.2 and X.3. A second calculation confirms the Jacobian: for w² = az⁴ + c it is y² = x³ − 4acx. Here this is y² = x³ − 16x, and x = 4x′, y = 8y′ turns it into E.

## Questions for the reviewer

Two readings by Claude on 24 December 2026, made independently of the author and of each other, tried to refute the claims, the rows and the text above. Every claim held. Their corrections are included. Their answers to the three questions are proposals.

1. Are the signature rows right? In particular, may an object of E04(ℚ) be drawn as `instance-of`, while [R05](../charts/r-05.md) types the same fact as a classifying map? *Proposed answer:* yes. `member` says that the pair has a property. The classifying map says that the pair defines a map Spec ℚ → E04, from which the family can be recovered (CLM-0077). The two are descriptions of one fact and support different conclusions.
2. The classes have no records of their own. The claims therefore stand on E01 and E04, with the class named in `domain`. Should the classes be registered? *Proposed answer:* not for this packet, because the 44 records stay fixed until a separate registration decision. Register a class when a second packet needs a claim about it, since CLM-0341 to CLM-0343 say nothing about E01 in particular.
3. LN-S01 counts forgetting steps from a kind to its base kind. E01 carries an origin, so the step drawn here would come first in its chain. Should the lane count it? *Proposed answer:* yes, by CLM-0337 and CLM-0338. The chain recorded in [LANES.md](../../LANES.md) for E01 has another problem. Its first step, from schemes to topological spaces, is not faithful on ℚ-schemes: conjugation on Spec ℚ(i) is a second map over ℚ and moves no point. The lane ends a chain at such a step. On the curves of this packet the step is faithful and not full, as the next paragraph shows, so the chain from pairs to curves, spaces and sets has three steps that count. The expected value 2 needs a second look, and the lane first needs a fixed list of reviewed steps.

Let f, g: X → Y be maps over ℚ between smooth projective geometrically connected curves with the same map of spaces, and let u be a nonconstant function on Y. If f is not constant, then for every rational number t there is a closed point x of X with u(f(x)) = t. There u(g(x)) = t as well, because f(x) = g(x) and t is rational. So the functions u ∘ f and u ∘ g agree at infinitely many closed points and are equal. This holds for every u, hence f = g. A constant map goes to a rational point, which the map of spaces shows. The step is not full: exchanging O and (0, 0) on E and fixing all other points is a homeomorphism, because the closed subsets are the finite sets of closed points and the whole curve. By the same argument no map of schemes induces it.
