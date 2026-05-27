# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-23 P239 Supersession Check

Decision: not superseded. P239 is a useful formal guard over grouped
P191/P213/P217/P224 labels, but it does not by itself audit all 45 P217 CSV
rows, all five P217 source-family counts, P217's full forbidden-promotion guard
counter set, and P217 manifest input/output SHA256 coverage. Keep P242 active
for one narrow independent-verifier work order.

## 2026-05-23 P242 Closure Check

Decision: closed as goal achieved, not a dead end. P242-W01 independently
verified the retained P217 rows, counts, zero guard counters, manifest digests,
and available predecessor coverage summaries. The only retained-field
limitation is that P203 does not preserve one mapping row per aggregate
predecessor row; W01 handles this by checking the retained top-level P203
constructor, verdict, guard, predecessor-coverage, and self-test fields. That
limitation is recorded in the claim and does not block the bounded appendix
verification result.
