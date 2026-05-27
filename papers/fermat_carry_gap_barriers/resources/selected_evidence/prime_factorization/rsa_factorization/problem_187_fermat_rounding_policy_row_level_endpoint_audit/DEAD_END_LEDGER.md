# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-23 W01 Aggregate-Join Boundary

P179 aggregate-only units were retained as aggregate-only rows rather than
expanded by guessed row ids. This is a useful fail-closed boundary, not an
execution blocker: the W01 replay records three unjoined fail-closed rows and
zero aggregate units row-expanded by guess.
