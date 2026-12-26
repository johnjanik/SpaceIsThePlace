# VI02 · What does a point of the classifier mean?

24 December 2026 · Proposed by Claude · Independent mathematical reviewer unassigned · [Work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [R05 proposal](../PROPOSAL_R05_CLASSIF.md) · [Fixture](../classif.json) · [Edge types](../GPT_PROPOSAL_ET_REGISTRY.md) · [Packet](../comparisons/classifier.json)

E04 classifies elliptic curves over ℚ together with their isomorphisms. So a map from Spec ℚ to E04 is the same as one pointed elliptic curve over ℚ. The packet draws what this sentence says: a square in which the curve E01 is recovered from its map to E04, as the pullback of the family that E04 carries.

The live relation `classif` runs from E04 to E01. It is a line for the reader. The mathematical arrow starts at Spec ℚ and ends at E04. Nothing here changes the live relation, and no claim is accepted.

## Conventions

- The base is ℚ. T stands for any scheme over ℚ, the test scheme. All families, points and isomorphisms below may be pulled back along a map between test schemes, and the constructions respect this.
- M is E04, the moduli stack of elliptic curves, taken over ℚ, see [Pilot 5](../PILOT_05.md#e04). An object of M over T is a pointed elliptic curve F over T. This is a smooth proper family of genus-one curves with a section. Its maps are the isomorphisms that keep the section.
- (U, e) is the universal family over M. An object of U over T is a pointed elliptic curve F over T with a point x of F(T). An isomorphism in U also carries the point.
- S is Spec ℚ, and E over S is the curve of E01 with its origin O. The map f from S to M sends a test scheme T to the family E ×_ℚ T. The viewer writes f_E.
- P is the pullback of U along f. A square of stacks commutes up to a chosen isomorphism, its 2-cell. It is cartesian when the map from its first corner to the pullback, which the 2-cell defines, is an isomorphism.
- The calculations use y² = x³ + ax + b with the point at infinity as origin. In homogeneous coordinates this point is [0:1:0].

## Signature rows

The steps, their types, their inputs and their results are those of the [fixture](../classif.json). The build compares the rows with it. The display column names the arrow that the picture draws for the step.

| Relation | Display | Ordered steps | Named inputs and intermediates | Result | Scope | Evidence |
|---|---|---|---|---|---|---|
| universal | U→E04 | ET10.universal-family | classifier=E04 problem=pointed-elliptic | U/M | pointed/ℚ | 333 |
| classify | SpecQ→E04 | ET10.classifying-map | base=SpecQ classifier=E04 family=E01 | f | pointed/ℚ | 77 |
| restrict | P→SpecQ | ET09.base-change | legs=f,U/M | P/S | pointed/ℚ | 334 |
| identify | E01→P | ET04.sameness-witness | source=E01 target=P/S notion=SN02 | alpha | pointed/ℚ | 335 |
| square | E01→U | ET12.cartesian | map=f projection=U/M family=E01 pullback=P/S comparison=alpha | square-2-cell | pointed/ℚ | 336 |

The two legs of the pullback are an ordered pair, first the classifying map and then the family. SN02 is isomorphism, here of pointed elliptic curves over ℚ. The first four results are used again. The square needs all of them.

## The five steps

**CLM-0333, the family over the classifier.** The map π from U to M forgets the point x. The section e sends F to F together with its own marked point. A point of U is one curve with one more point on it, so U has relative dimension one over M.

**CLM-0077, the classifying map.** A map from S to M is an object of M over S, by the definition of M. For E it is f. An isomorphism between two curves that keeps the origins is the same as an isomorphism between their two maps.

**CLM-0334, the pullback.** An object of P over T is a triple (F, φ, x): a pointed elliptic curve F over T, an isomorphism φ from F to E ×_ℚ T that keeps the marked points, and a point x of F(T). An isomorphism of triples is an isomorphism of the families that carries one φ and one x to the other. φ is part of the data. Without it the points x and −x of E would become the same, because −1 is an isomorphism from E to itself.

**CLM-0335, the comparison.** Send (F, φ, x) to φ(x), and send a point x of E(T) to (E ×_ℚ T, id, x). Going from E to P and back gives φ(x) = x for φ = id. Going from P to E and back turns (F, φ, x) into (E ×_ℚ T, id, φ(x)), and φ itself is the isomorphism between the two triples. A triple has no automorphism except the identity, because an automorphism must commute with φ. So P is a scheme, and it is isomorphic to E. The section e pulls back to the triple (E ×_ℚ T, id, O), so the isomorphism α from E to P carries O to f*e. All of this commutes with pulling back along maps T′ → T.

**CLM-0336, the square.** Let h be α followed by the projection from P to U, so h(x) = (E ×_ℚ T, x). One way from E to M goes down to S and along f. The other goes along h and down along π. Both send x to the family E ×_ℚ T, and the 2-cell is the identity of this family. The map from E to P that this 2-cell defines is α. It is an isomorphism, so the square is cartesian.

[CLM-0068](../PILOT_05.md#e04) and CLM-0091 say what the coarse space keeps. The map from E04 to the j-line forgets the automorphisms and does not tell rational twists apart. The curves y² = x³ − x and y² = x³ − 4x are two different points of E04 over ℚ and one point of the j-line, by CLM-0316, CLM-0318 and CLM-0319.

## The chart

**CLM-0352.** Let W be the plane with coordinates a and b, without the curve 4a³ + 27b² = 0. The point (a, b) gives the equation y² = x³ + ax + b, which is smooth there, with the point at infinity as origin.

Locally on T a pointed elliptic curve F has an equation with five coefficients, by the [general cover](https://stacks.math.columbia.edu/tag/072S) of the Stacks Project. Because 2 and 3 are invertible, completing the square and the cube brings it to the form y² = x³ + ax + b. Two equations of this form for the same F differ by x ↦ u²x, y ↦ u³y with a unit u, and this changes (a, b) to (u⁴a, u⁶b) (Silverman, *The Arithmetic of Elliptic Curves*, III.1, over a field). It also changes the invariant differential ω = dx/2y to ω/u. So a point of W over T is the same as a pair (F, ω) with ω nowhere zero. Such an ω exists locally on T, and two of them differ by a unit. Hence W → M is a torsor under 𝔾ₘ. It is smooth and surjective, and M is the quotient stack of W by 𝔾ₘ.

Over a field K that contains ℚ this means that every pointed elliptic curve comes from a point of W(K), and that two points give isomorphic curves exactly when some u in K with u ≠ 0 carries one to the other.

The coarse map sends (a, b) to j = 1728 · 4a³/(4a³ + 27b²). Scaling by u leaves it unchanged.

W is the only part of the picture on which one can calculate with numbers. A point of W(ℚ) that lies over f is called a lift of f. For the curve E there are many, one for each u.

## The worked comparison

**CLM-0353.** E is y² = x³ − x, so its equation belongs to the point (−1, 0) of W. The lift (−16, 0) belongs to u = 2. Pulling the family back along this lift means putting a = −16 and b = 0 into the equation, so P is y² = x³ − 16x. The comparison is α(x, y) = (4x, 8y). Put (4x, 8y) into the equation of P:

(8y)² − (4x)³ + 16 · 4x = 64 (y² − x³ + x).

So α carries E to P. The inverse is (x, y) ↦ (x/4, y/8). The factor 64 is 2⁶, and the discriminant changes from 64 to 262144 = 2¹² · 64. In homogeneous coordinates α fixes [0:1:0], so origin goes to origin.

Over ℚ the only other possible scale is u = −2, because u⁴ = 16. It gives (x, y) ↦ (4x, −8y), which is α after the map −1. Both are isomorphisms of pointed curves. A square needs one of them, and the packet names α.

The formulas have coefficients in ℚ, so they hold over every field that contains ℚ. The check extends to ℚ(√2) in both orders: first the scaling and then the extension, or the other way round. Both give (−16, 0).

[check_classif.py](../../../scripts/check_classif.py) tests the fixture, [check_square.py](../../../scripts/check_square.py) takes the displayed numbers from it, and the viewer calculates them a second time.

## A square that only commutes

**CLM-0354.** Replace h by the map k(x) = (E ×_ℚ T, 2x). The way over U still ends in the family E ×_ℚ T, so the same 2-cell works and the square commutes. The origin still goes to e, because 2O = O. But the map from E to P that this square defines sends x to (E ×_ℚ T, id, 2x). After the isomorphism of CLM-0335 it is multiplication by 2 on E. This map has degree 4 (Silverman, *The Arithmetic of Elliptic Curves*, III.6.2), so it is no isomorphism, and the square is not cartesian.

On y² = x³ − x one sees this in the rational points. The points O, (0, 0), (1, 0) and (−1, 0) all have 2x = O, see [CLM-0346](VI01_SIGNATURES.md#the-worked-curve).

## What breaks a step

The packet carries five changes. The build applies each one to the fixture and to the exact calculation and asks which step fails first. The viewer asks the same question with its own code. Both answers must agree with the table.

| Change | First step that fails | Why |
|---|---|---|
| f runs from M to S | classify | A classifying map starts at the base of the family. From M to S there is one map over ℚ, whatever the curve is, and the two legs of the pullback no longer meet |
| (0, 0) is the marked point of E, and α stays | identify | α sends (0, 0) to (0, 0), and f*e is the point at infinity |
| (−4, 0) is taken as the lift | restrict | A lift of f has the form (−u⁴, 0), and u⁴ = 4 has no rational solution. The equal j = 1728 does not help, see CLM-0316 |
| the comparison is left out | square | The square has no map from E to P, and the existence of some isomorphism does not choose one |
| x goes to 2x | identify | The map to the pullback has no inverse |

A failed step takes everything with it that uses its result. In the second case another comparison exists: the translation of [CLM-0347](VI01_SIGNATURES.md#the-worked-curve) carries (0, 0) to O, and α after it carries (0, 0) to f*e. In the third case (−4, 0) lies over the classifying map of another curve, y² = x³ − 4x. The pullback along f is never this curve, so the step `restrict` fails, and the comparison waits for it. check_classif.py meets this failure when it compares the two curves. A point of W lies over f exactly when that comparison works, so both questions are one calculation.

## What the example does not prove

The calculation concerns one curve, one lift and one extension. It checks a representative of α on the chart. The general statement is about all test schemes T at once. It needs three things that no example gives: that the assignment is natural in T, that families and isomorphisms glue, and that M and U are the stacks they are said to be. The argument for CLM-0335 treats the first. The second and the third are part of the moduli problem, see the Stacks Project, [Tag 072K](https://stacks.math.columbia.edu/tag/072K). No program has checked these arguments, and the viewer shows no mark that says otherwise.

## Questions for the reviewer

1. Do the five rows state the square with the right roles, and is the order of the two legs in `restrict` acceptable as a convention? *Proposed answer:* yes. The pullbacks for the two orders are canonically isomorphic, and the row fixes one so that the projections have names.
2. The comparison is typed as a `sameness-witness` with the notion SN02, and the pullback as a `base-change`. Is SN02 fine enough? *Proposed answer:* yes, because the scope `pointed/ℚ` says that isomorphisms keep the section. The word alone would not say it.
3. Should U and P get records of their own? *Proposed answer:* not for this packet, because the 44 records stay fixed until a separate registration decision. U deserves a record when a second packet uses it, for example to define modular forms from the invariant differentials of the universal family.
4. Should the five steps now become a typed application on the live relation `classif`? *Proposed answer:* only together with the [draft amendment](../AMENDMENT_DRAFT_R05_APPLICATIONS.md), after this review. The packet needs no change for that.
