# VI06 · Evidence audit and signatures for the elliptic circuit

23 December 2026 · Proposed by Claude · Independent mathematical reviewer unassigned · [Work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md) · [Pilot 5](../PILOT_05.md) · [C03](../charts/chart-03.md) · [Global chart](../../../data/charts/global.json)

The circuit binds record `E01` to chart `global`, identity `h1e`. The binding is written in [langlands.json](../comparisons/langlands.json). Record `h1E` and identity `h1e` are different keys, and nothing is resolved by comparing their names. The rows below type the four links in the format of [R05](../charts/r-05.md). They add no relation and no claim.

## Signature rows

| Relation | Display | Ordered steps | Named inputs and intermediates | Result | Scope | Evidence |
|---|---|---|---|---|---|---|
| etale | h1E→E06 | ET06.realization-value | motive=h1E recipe=ladic-H1 | E06 | h1e/l | 78 |
| modularity | E06→fE | ET06.invariant-of ET04.sameness-witness | representation=E06 form=fE recipe=trace-at-p | SN12 | h1e/good-p≠l | 79 |
| explicit | fE→LEs | ET06.invariant-of | form=fE recipe=Dirichlet-series | LEs | h1e/absolute | 80 |
| hasseweil | h1E→LEs | ET06.invariant-of ET04.sameness-witness | motive=h1E form=fE recipe=Euler-product | LEs | h1e/all-p | 81 |

R05 types M04 → M05 over the same arrow `etale` as `realization-value`, so the first row follows it. C03 calls `explicit`, `hasseweil` and `etale` forward observations and says that `modularity` records a scoped transfer. A sameness step in SN12 records equal observations. It identifies no objects.

## What the audit found

| Check | Result |
|---|---|
| Support by identity | Each of the four arrows cites two claims, one for `h1e` and one for `m04`. The four `h1e` claims are 0078 to 0081. |
| Prerequisites | No `m04` claim occurs among the prerequisites of the four. |
| Empty position | All 13 claims on `flow` are scoped to `m04`. The only claim on `gestalt`, 0187, is blocked and conjectural. |
| Reverse arrows | `converse` 0302 has weight ≥ 2 and asks for all primitive twists coprime to N. `shimura` 0303 has weight ≥ 3. Neither carries an identity, so neither is used for E. |
| Frobenius | 0079 and 0086 use geometric Frobenius on E06. The `m04` claims 0116 and 0119 use arithmetic Frobenius. |

## Answers of 23 December 2026

John Janik answered the four questions of the first audit. These answers settle how the packet is built. They accept no claim.

| Question | Answer | What was done |
|---|---|---|
| Should CLM-0079 be a prerequisite of CLM-0081? | Yes | Added. Blocking 0079 now closes the direct route as well as the long one. Claims 0079, 0080 and 0081 also cite Diamond–Shurman, chapter 8. |
| Which claim states the continuation of L(E, s)? | Look in the supplied chapter | Page 362 states it. CLM-0328 is drafted from there and rests on 0081. No link rests on it. |
| May the third link end at the record `LEs`? | Yes, keep the links | Unchanged. |
| Should the modular side be calculated too? | Yes | CLM-0329 to 0332 state the conductors and newforms of the two worked curves. See [Pilot 5](../PILOT_05.md#conductors-and-newforms-of-the-two-curves). |

## Where the published sources are used

Diamond–Shurman, *A First Course in Modular Forms*, chapters 5 and 8. Pages follow the supplied copies.

| Claim | Place | What the place says | What it leaves to us |
|---|---|---|---|
| 0079 | Theorem 8.8.1, p. 356 | Some newform f of level N_E has aₚ(f) = aₚ(E) for all primes p | The trace on E06 is on the dual of the Tate module. The chapter works with Pic⁰ (Proposition 8.3.2, p. 325). |
| 0080 | Equation 8.43, p. 361, with Proposition 5.9.1, p. 200, and Theorem 5.9.2, p. 201 | L(s, f) is the series Σ aₙ(f) n⁻ˢ and an Euler product. In weight 2 the series converges absolutely when Re(s) > 2. | nothing |
| 0081 | Theorem 8.8.3, p. 362 | L(s, f) = L(s, E) for some newform of level N_E | That L(h¹(E), s) is L(E, s) is our description of the motive. |
| 0328 | Remark after Theorem 8.8.4, p. 362 | Continuation and functional equation from Theorem 5.10.2 now apply to L(s, E) | Theorem 5.10.2 is in section 5.10. The supplied copy of chapter 5 ends at p. 203, before that section. [Pilot 5](../PILOT_05.md#global-comparison) writes out a proof from Exercise 5.5.1 and Proposition 5.9.1. |
| 0329, 0330 | Section 8.3, p. 324 | Definition of the conductor and its possible exponents | The two values. The chapter refers to Tate's algorithm and does not carry it out. |

Martin–Ono, *Eta-quotients and elliptic curves*, Proc. Amer. Math. Soc. 125 (1997), 3169–3176. Theorem numbers follow the manuscript of 6 May 1996 that John Janik supplied.

| Claim | Place | What the place says | What it leaves to us |
|---|---|---|---|
| 0329, 0331 | Theorems 1 and 2, conductor 32 | η²(4τ)η²(8τ) is a newform and belongs to y² = x³ + 4x | The isogeny of degree 2 from y² = x³ − x to that curve. [Pilot 5](../PILOT_05.md#conductors-and-newforms-of-the-two-curves) writes it down. |
| 0330, 0332 | Theorems 1 and 2, conductor 64 | η⁸(8τ)/(η²(4τ)η²(16τ)) is a newform and belongs to y² = x³ − 4x | nothing |

## Questions for the reviewer

1. Are the four signature rows right?
2. Is the proof of CLM-0328 in [Pilot 5](../PILOT_05.md#global-comparison) right? Theorem 5.10.2 would settle the claim too, once someone has read it. The claim states the continuation only and leaves out the functional equation.

A third question, whether the two newforms are right, now has a published answer. Theorem 1 of Martin and Ono lists both. Claims 0331 and 0332 still await human acceptance.
