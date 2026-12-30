# Packet drafts · rules of the room

One file per packet: `chart-01.md` … `chart-13.md` for C packets, `r-01.md` … `r-11.md` for R packets. Created 21 December 2026 with the [dispatch map](../DISPATCH_READINESS.md); the contract is [POST_PILOT_WORK_PLAN.md](../../POST_PILOT_WORK_PLAN.md) §Assignment contract, which wins over this summary.

**Header, first lines of every packet file:** assignee · base SHA · reviewer · state (`drafting` · `review` · `integration` · `published`) · next dependency.

**A draft may:** read anything; create and edit its own packet file; cite claims and components by their existing IDs; propose new claims, crosswalk components and decision events **with local labels** (`c01-a`, `c01-b`, …) carrying every schema 0.1.1 field except the real ID; include the occurrence table (chart and JSON path, displayed wording, source intake and component IDs, MSC justification, endpoint types, direction, variance, parameters, base and coefficients, construction, citation, proof status, edit status, reverse reading, counterexample or boundary case, dependencies, consumers).

**A draft may not:** write to `data/` (streams, charts, views, bundle), scripts, fixtures, or another packet's file; mint `CLM-`/`DEC-` IDs or reserve them by guessing offsets; mark anything accepted; soften or strengthen displayed wording (propose the change; card edits are the integrator's, freeze-amendment changes the owner's).

**Publication** is the integrator's, one packet (or one edge, if split) per atomic commit, per the plan's checklist: real IDs assigned against current main, stream appends, exact-edge `support.refs`, card corrections, tests, regenerated bundle, inventory and coverage, fixture updates per [PINNED_FIXTURES.md](../PINNED_FIXTURES.md). Acceptance afterward is the owner's, never the drafter's.

**Ledgers.** The packets on intake rows, R02b, R03b, R06 to R09 and R09b, have a second file such as `r-06-ledger.md` with one line per review. The publisher writes both files from the merged reviews. R11 has two more files: `r-11-statements.md` with one line per sentence, and `r-11-additions.md` with sentences that the owner can choose.
