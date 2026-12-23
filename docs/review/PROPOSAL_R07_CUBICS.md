# R07 registration draft · Nodal and cuspidal cubic

23 December 2026 · [R07](charts/README.md) · [registry, ET05](GPT_PROPOSAL_ET_REGISTRY.md) · [draft data](r07-cubics.json) · [executable checks](../../scripts/check_singular_cubics.py)

**Decision requested.** Register two singular curves as E07 and E08, and then publish the first three degeneration relations. The registry asks for both curves before any ET05 relation goes live. This page and its data are a draft. No record, relation, claim or decision has been added to `data/`.

Work over ℚ. A pointed cubic is written y² = x³ + a₂x² + a₄x + a₆ and marked at infinity. Completing the cube brings it to y² = x³ + ax + b. A number u ≠ 0 acts by (a,b) ↦ (u⁴a, u⁶b), and two such equations give isomorphic pointed curves exactly when some u relates them. The curve is smooth when Δ ≠ 0, has a node when Δ = 0 and c₄ ≠ 0, and has a cusp when Δ = c₄ = 0 (Silverman, *The Arithmetic of Elliptic Curves*, III.1.4).

## Nodal

E07 is y² = x³ + x². The two tangents at the origin are y = x and y = −x, both rational.

- **Points.** With m = y/x the curve is x = m² − 1, y = m(m² − 1). The normalization ℙ¹ sends m = 1 and m = −1 to the node and m = ∞ to the marked point. The value (y − x)/(y + x) turns three collinear smooth points into three numbers with product 1, so the smooth points form 𝔾_m.
- **Symmetry.** An automorphism of the pointed curve lifts to a map m ↦ αm + β that preserves {1, −1}. Only m and −m remain. The group is μ₂.
- **Other forms.** Two branches over a node are given by an algebra ℚ(√d), so the pointed nodal cubics are y² = x³ + d·x² with d up to squares. Modulo a prime p > 3 not dividing d the smooth points number p − 1 when d is a square and p + 1 otherwise.

## Cuspidal

E08 is y² = x³.

- **Points.** With m = y/x the curve is x = m², y = m³. The normalization is a bijection on points and a homeomorphism, but y/x is not a regular function at the cusp. The value x/y turns three collinear smooth points into three numbers with sum 0, so the smooth points form 𝔾_a. Modulo p they number p.
- **Symmetry.** The maps m ↦ um preserve the cusp and the marked point. The group is 𝔾_m, acting by (x,y) ↦ (u²x, u³y).
- **Other forms.** There are none over ℚ. A second form would be a 𝔾_m-torsor over ℚ, and Hilbert 90 makes these trivial.

## Seven numbers kept apart

The table uses the quotient [𝔸²/𝔾_m] of all pairs (a,b) by the action above. Its open part Δ ≠ 0 is E04.

| Curve | Curve | Plane of equations | Orbit | Stabilizer | Point of the stack | Coarse point | Deformations − automorphisms |
|---|---|---|---|---|---|---|---|
| smooth, y² = x³ − x | 1 | 2 | 1 | 0, group μ₄ | 0 | j = 1728 | 1 − 0 = 1 |
| nodal, E07 | 1 | 2 | 1 | 0, group μ₂ | 0 | j = ∞ | 1 − 0 = 1 |
| cuspidal, E08 | 1 | 2 | 0 | 1, group 𝔾_m | −1 | none | 2 − 1 = 1 |

The stack has dimension 2 − 1 = 1. The last column gives the same number at every point, also at the cusp, where two deformations meet one infinitesimal automorphism. The cusp itself is a point of dimension −1. The coarse j-line has no point for it, because every orbit has (0,0) in its closure, whatever its j.

## Relations

| Relation | Type and ambient family | Witness | Reading |
|---|---|---|---|
| E07 → E04 | ET05.boundary-stratum-of in the stable pointed curves of genus one | y² = x(x−1)(x−t) at t = 1 | The compactification adds one geometric point. E07 represents it |
| E01 → E08 | ET05.specializes-to in the Weierstrass curves | y² = x³ + s⁴ax + s⁶b at s = 0 | Every elliptic curve has the cusp in the closure of its point |
| E07 → E08 | ET05.specializes-to in the Weierstrass curves | y² = x³ + s²x² at s = 0 | The two tangents at the node come together |

In the first family Δ = 16t²(t−1)² and c₄ = 16(t² − t + 1) have no common zero, so no fiber has a cusp. At t = 1 the fiber is E07 after x ↦ x + 1. At t = 0 it is y² = x³ − x², the twist by −1. Over ℂ both are the same curve, and the registry uses t = 0 there.

In the other two families the change x = s²X, y = s³Y makes every fiber with s ≠ 0 equal to the starting curve. The punctured family therefore extends in two ways, once by the cusp and once by the constant family. Among stable curves only the constant one is allowed. This is why both relations name the ambient family, and why neither may be read as a statement about stable limits.

## Limits after a base change

Each family below has the cusp at t = 0. Among stable curves it has a limit only after the parameter is replaced by a power, and the least power is the order of the automorphism group of the limit.

| Family | Base change | Limit | Automorphisms |
|---|---|---|---|
| y² = x³ + t | t = s⁶ | y² = x³ + 1 | μ₆ |
| y² = x³ − t·x | t = s⁴ | y² = x³ − x | μ₄ |
| y² = x³ + t·x² | t = s² | y² = x³ + x² | μ₂ |

Reason: a change of variables with u multiplies c₄ and c₆ by u⁴ and u⁶. A stable limit needs a u for which both become integral and one of them nonzero at the special point. So the smaller of ord(c₄)/4 and ord(c₆)/6 has to be a whole number. On the coarse space nothing of this shows, since j is constant along each family.

A regular model is a third thing. For y² = x(x−1)(x−t) at t = 0 the minimal regular model has two components, and after t = sᵐ it has 2m. A component without the marked point meets the rest in two points only, so none of these fibers with more than one component is stable. Contracting these components gives the nodal cubic each time.

## What has to be rejected

| Statement | Reason |
|---|---|
| E08 is a boundary point of the stable compactification | It has a cusp and infinitely many automorphisms |
| E01 specializes to E08 among stable curves | The stable limit is E01 |
| E08 specializes to E07 | The closure of the cusp is the cusp |
| A fiber with n > 1 components of a regular model is the stable limit | Its unmarked components carry only two special points |
| An ET05 relation without its ambient family | The three relations above read differently in the two families |

The [script](../../scripts/check_singular_cubics.py) tests every identity above with exact numbers, runs these five as broken copies, and applies the whole draft to a scratch copy of the repository, where `check_data.py` and `check_coverage.py` accept it.

## Applying it

1. Register E07 and E08 in one commit: the two records, their lines in [DIMENSIONS.md](../DIMENSIONS.md), the link from O09-004 in the [matrix](../COVERAGE_MATRIX.md), the crosswalk maps, ten claims, event DEC-0002 with a named reviewer, and a dated entry in the [freeze](../DESIGN_FREEZE.md).
2. Publish the three relations with the remaining four claims in a second commit, so that each step can be undone alone.
3. Regenerate the views and update the [pinned numbers](PINNED_FIXTURES.md). In a trial run these were the only differences:

| Place | Change |
|---|---|
| Core tests and the web integration suite | Records 44 → 46, tiles on the scaffold 21 → 23, parked in the Hausdorff lens 25 → 27 |
| `check_registration_replay.py`, `check_pilot_05.py` | Two new IDs in the roster and in the E-row crosswalk |
| `check_inference.py`, `check_application_contract.py` | Three new relations, each with its own R05 row |
| Release report | Regenerated |

The browser suites were not part of the trial.

## Open points for the reviewer

- **Names.** E07 and E08 are free. The curves are no elliptic curves, so another letter is possible. I would keep E, because both belong to the same family of equations.
- **Ambient families.** The two stacks appear only as text in `params.family`. The first relation would be clearer with a record for the compactification itself. I would wait until a second relation needs it.
- **Citation.** The existence of the compactification rests on Knudsen, *The projectivity of the moduli space of stable curves II*, Math. Scand. 52 (1983). I know the result and have not opened the paper here.
