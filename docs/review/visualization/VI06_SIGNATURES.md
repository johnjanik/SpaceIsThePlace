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

## Questions for the reviewer

1. Pilot 5 says that equality with the modular L-function uses modularity and local compatibility. CLM-0081 cites the theorem in its source, but 0079 is not among its prerequisites. Should it be? Until then the viewer counts the theorem as supported only while both routes are.
2. The text of the `explicit` link on the chart says that it gives the continuation of L(E, s). CLM-0080 covers only the half-plane of absolute convergence. A claim for the continuation is missing.
3. CLM-0080 ends at L(f_E, s). The dot is the record `LEs`. The two are one function by CLM-0081. Is it right to let the third link end at that dot?
4. A finite check on the modular side needs the level and first coefficients of the newforms of the two worked curves. No claim states them. The viewer therefore computes only the point counts and says so.
