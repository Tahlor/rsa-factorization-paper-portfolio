# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-22 W01 Row-Level Join Provenance

W01 found no explicit row-level key shared by the P105 multiplier payload report
and the P111 endpoint variant report. The artifact therefore emits a
source-class matrix and records `row_level_join_not_available` on every matrix
row instead of inventing provenance.

This is a useful paper boundary, not an execution failure: the supported claim
is finite source-class accounting only.
