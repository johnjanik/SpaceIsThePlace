# R07 registration draft · Nodal and cuspidal cubic

23 December 2026 · Drafted by Claude · Independent mathematical reviewer unassigned · Next dependency R06 · [R07](../POST_PILOT_WORK_PLAN.md) · [registry, ET05](GPT_PROPOSAL_ET_REGISTRY.md) · [draft data](r07-cubics.json) · [executable checks](../../scripts/check_singular_cubics.py)

**Decision requested.** Register two singular curves as E07 and E08, and then publish the first three degeneration relations, each with a typed application. The registry asks for both curves before any ET05 relation goes live. This page and its data are a draft. No record, relation, claim, application or decision has been added to `data/`.

Work over ℚ. A pointed cubic is written y² = x³ + a₂x² + a₄x + a₆ and marked at infinity. Completing the cube brings it to y² = x³ + ax + b. A number u ≠ 0 acts by (a,b) ↦ (u⁴a, u⁶b), and two such equations give isomorphic pointed curves exactly when some u relates them. The curve is smooth when Δ ≠ 0, has a node when Δ = 0 and c₄ ≠ 0, and has a cusp when Δ = c₄ = 0 (Silverman, *The Arithmetic of Elliptic Curves*, III.1.4).

## Nodal

E07 is y² = x³ + x². The two tangents at the origin are y = x and y = −x, both rational.

- **Points.** With m = y/x the curve is x = m² − 1, y = m(m² − 1). The normalization ℙ¹ sends m = 1 and m = −1 to the node and m = ∞ to the marked point. The value (y − x)/(y + x) turns three collinear smooth points into three numbers with product 1, so the smooth points form 𝔾_m.
- **Symmetry.** An automorphism of the pointed curve lifts to a map m ↦ αm + β that preserves {1, −1}. Only m and −m remain. The group is μ₂.
- **Other forms.** The two branches over the node are given by the algebra ℚ[z]/(z² − d), so the pointed nodal cubics are y² = x³ + d·x² with d up to squares. For an integer d and a prime p > 3 not dividing it the smooth points number p − 1 when d is a square modulo p and p + 1 otherwise.

## Cuspidal

E08 is y² = x³.

- **Points.** With m = y/x the curve is x = m², y = m³. The normalization is a bijection on points and a homeomorphism, but y/x is not a regular function at the cusp. The value x/y turns three collinear smooth points into three numbers with sum 0, so the smooth points form 𝔾_a. Modulo p they number p.
- **Symmetry.** The maps m ↦ um preserve the cusp and the marked point. The group is 𝔾_m, acting by (x,y) ↦ (u²x, u³y).
- **Other forms.** There are none over ℚ. The isomorphisms from E08 to a second form are a 𝔾_m-torsor over ℚ, and Hilbert 90 makes these trivial.

## Dimensions kept apart

The table uses the quotient [𝔸²/𝔾_m] of all pairs (a,b) by the action above. Its open part Δ ≠ 0 is E04.

| Example | Curve | Plane of equations | Orbit | Stabilizer | Point of the stack | Place on the coarse space | Deformations − automorphisms |
|---|---|---|---|---|---|---|---|
| smooth, y² = x³ − x | 1 | 2 | 1 | 0, group μ₄ | 0 | j = 1728 | 1 − 0 = 1 |
| nodal, E07 | 1 | 2 | 1 | 0, group μ₂ | 0 | j = ∞ | 1 − 0 = 1 |
| cuspidal, E08 | 1 | 2 | 0 | 1, group 𝔾_m | −1 | none | 2 − 1 = 1 |

The stack has dimension 2 − 1 = 1. The last column gives the same number at every point, also at the cusp, where two deformations meet one infinitesimal automorphism. The cusp itself is a point of dimension −1. The coarse space with coordinate j is a ℙ¹, of dimension 1. It belongs to the pairs (a,b) ≠ (0,0). The cusp has no point on it, because every orbit has (0,0) in its closure, whatever its j. For the same reason the only invariant functions on the whole quotient are constants.

## Relations

| Relation | Type and ambient family | Witness | Reading |
|---|---|---|---|
| E07 → E04 | ET05.boundary-stratum-of in the stable pointed curves of genus one | y² = x(x−1)(x−t) at t = 1 | The compactification adds one geometric point, of dimension 0. E07 is the curve over it |
| E01 → E08 | ET05.specializes-to in the Weierstrass curves | y² = x³ + s⁴ax + s⁶b at s = 0 | Every elliptic curve has the cusp in the closure of its point |
| E07 → E08 | ET05.specializes-to in the Weierstrass curves | y² = x³ + s²x² at s = 0 | The two tangents at the node come together |

Every component of a stable pointed curve has 2g − 2 + n ≥ 1, where g is the genus of its normalization and n counts its marked points and node branches. For arithmetic genus one and one marked point these numbers add up to 1. So the curve has a single component and is a Weierstrass cubic with (a,b) ≠ (0,0), and the compactification is [(𝔸² ∖ 0)/𝔾_m]. Its boundary Δ = 0 is one orbit over an algebraic closure, with stabilizer μ₂.

In the first family Δ = 16t²(t−1)² and c₄ = 16(t² − t + 1) have no common zero, so no fiber has a cusp. At t = 1 the fiber is E07 after x ↦ x + 1. At t = 0 it is y² = x³ − x², the twist by −1. Over ℂ both are the same curve, and the registry uses t = 0 there.

In the other two families the change x = s²X, y = s³Y makes every fiber with s ≠ 0 equal to the starting curve. The punctured family therefore has two limits among Weierstrass curves. The equation in the table ends in the cusp, and so does the same equation with sᵏ in place of s for every k ≥ 1. The constant family ends in the starting curve. Among stable curves only the constant one is allowed. This is why both relations name the ambient family, and why neither may be read as a statement about stable limits.

## Limits after a base change

Each family below has the cusp at t = 0. Among stable curves it has a limit only after the parameter is replaced by a power. The least power divides the order of the automorphism group of the limit. In the three families where t enters to the first power the two are equal. In the second row the least power is 3 and the group has order 6.

| Family | Base change | Limit | Automorphisms |
|---|---|---|---|
| y² = x³ + t | t = s⁶ | y² = x³ + 1 | μ₆ |
| y² = x³ + t² | t = s³ | y² = x³ + 1 | μ₆ |
| y² = x³ − t·x | t = s⁴ | y² = x³ − x | μ₄ |
| y² = x³ + t·x² | t = s² | y² = x³ + x² | μ₂ |

Reason: a change of variables with u multiplies c₄ and c₆ by u⁴ and u⁶. A stable limit needs a u for which both become integral and one of them nonzero at the special point. So the smaller of ord(c₄)/4 and ord(c₆)/6 has to be a whole number. On the coarse space nothing of this shows, since j is constant along each family.

A regular model is a third thing. For y² = x(x−1)(x−t) at t = 1 the minimal regular model has two components, and after t = 1 + sᵐ it has 2m. A component without the marked point meets the rest in two points only, so none of these fibers with more than one component is stable. Contracting the components without the marked point gives E07 each time. At t = 0 the two tangents are conjugate over ℚ. After t = sᵐ the model there has m + 1 components over ℚ and 2m over ℂ.

## Applications

Each relation comes with one application in the [format drafted for R05](AMENDMENT_DRAFT_R05_APPLICATIONS.md). The two specializations have the same six steps. Here they are for E01 → E08, with η the generic point of the s-line:

| Step | Type | From | Output |
|---|---|---|---|
| generic fiber | ET09.generic-fiber-of | the family W, the point η | W_η over ℚ(s) |
| constant curve | ET09.base-change | E01, the inclusion ℚ → ℚ(s) | C_η over ℚ(s) |
| general comparison | ET04.sameness-witness | W_η → C_η | x = s²X, y = s³Y |
| special fiber | ET09.special-fiber-of | W, the point s = 0 | W₀ over ℚ |
| special comparison | ET04.sameness-witness | W₀ → E08 | the identity |
| limit | ET05.specializes-to | W and both comparisons | the specialization in the named family |

The boundary relation needs three steps: the fiber of y² = x(x−1)(x−t) at t = 1, its comparison with E07 by x ↦ x + 1, and ET05.boundary-stratum-of with E04 as the open part.

Six signatures are new. The registry has none for ET05 yet, and the existing fiber and comparison signatures do not accept singular curves. All six are part of the draft data. The rules of the R05 contract accept the three applications, and two rules are added for ET05. Both comparisons start at fibers of the one family, and they end at the two curves of the relation. The family in the last step has to be the one that the relation names.

## What has to be rejected

| Statement | Reason |
|---|---|
| E08 is a boundary point of the stable compactification | It has a cusp and infinitely many automorphisms |
| E01 specializes to E08 among stable curves | The stable limit is E01 |
| E08 specializes to E07 | The closure of the cusp is the cusp |
| A fiber with n > 1 components of a regular model is the stable limit | Its unmarked components carry only two special points |
| An ET05 relation without its ambient family | The three relations above read differently in the two families |

The [script](../../scripts/check_singular_cubics.py) recomputes the dimension table and the table of limits and compares their rows with this page. It compares every printed equation in the data with its coefficients. Rows 1, 2, 3 and 5 are tried as broken copies, and so are a missing base, a missing marking and the dimension −1 entered for E08. For row 4 it counts components after the blow-ups. The applications have nine broken copies, among them a second family, exchanged fibers and the starting curve as its own limit. It does not test formulas in the running text, the content and subject of the claims other than the two dimensions, the wording of the register lines, or the citations. These need a reader. The script then applies the whole draft to a scratch copy of the repository, where `check_data.py` and `check_coverage.py` accept it.

## Applying it

1. Register E07 and E08 in one commit: the two records, their lines in [DIMENSIONS.md](../DIMENSIONS.md), the link from O09-004 in the [matrix](../COVERAGE_MATRIX.md), four maps and a new reason on the crosswalk component O09-004#v04, the two tiles on the scaffold, ten claims, a register event with a named reviewer, and a dated entry in the [freeze](../DESIGN_FREEZE.md). The integrator assigns the event its ID.
2. Publish the three relations with the remaining four claims in a second commit, and stamp `relations/edges.json` 0.1.2, since `etypes` came with that version. The applications and signatures follow in the same commit if the R05 format is adopted by then. This commit can be undone alone. Undoing the first needs the second undone before it, and a retire event for each ID once the register event is accepted.
3. Regenerate the views and update the [pinned numbers](PINNED_FIXTURES.md). In a trial run these were the only differences:

| Place | Change |
|---|---|
| Core tests and the web integration suite | Records 44 → 46, tiles on the scaffold 21 → 23, parked in the Hausdorff lens 25 → 27 |
| `check_registration_replay.py`, `check_pilot_05.py` | No edit. The first passes once the register event is accepted, the second once the crosswalk component carries the review maps to DIMENSIONS.md |
| `check_inference.py` | Relation inventory 6 → 9 |
| `check_application_contract.py` | The three applications and six signatures of this draft move into its data |
| `check_singular_cubics.py` | No edit. After registration it compares the live records and relations with this draft and leaves the trial run out |
| Release report | Regenerated |

The web integration suite was run on a scratch build and changes in exactly the two numbers of the first row that it pins, 46 and 27. The longer browser suites were not run to the end.

## Open points for the reviewer

- **Names.** E07 and E08 are free. The curves are no elliptic curves, so another letter is possible. I would keep E, because both belong to the same family of equations.
- **Ambient families.** The two stacks appear only as text in `params.family`. The first relation would be clearer with a record for the compactification itself. I would wait until a second relation needs it.
- **Citation.** The argument under Relations gives the compactification directly. The general reference is Knudsen, *The projectivity of the moduli space of stable curves, II: The stacks M_{g,n}*, Math. Scand. 52 (1983), 161–199. I have not opened the paper here.
- **Gate.** The work plan puts R07 after the relevant R06 inputs. R06 is published as a [packet](charts/r-06.md) that no person has reviewed. Should these two registrations go ahead of that review?
- **Applications.** The R05 draft decides whether a new relation must carry an application only after the six old ones have passed. Should the second commit wait for that? The applications are ready in either case.
- **Signatures.** The kinds `cubic-family`, `pointed-cubic`, `specialization` and `boundary-stratum` are new. Are they the right words, or should a family over any base and a curve with any singularities have one kind each?
- **Dimensions in the data.** Only the dimension 1 of each curve enters the records. Should the other registered values of the table follow as claims? They are LN-SY01 = 0, LN-SY02 = 2 and LN-C02 = 1 for E07, and LN-SY01 = 1 and LN-C02 = 2 for E08.
- **Scaffold.** The draft gives both curves a tile at height 1. The validator does not ask for one, and E05 and E06 have none.
