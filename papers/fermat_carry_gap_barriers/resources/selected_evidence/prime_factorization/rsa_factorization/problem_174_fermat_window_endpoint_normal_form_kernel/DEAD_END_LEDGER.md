# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-23 P174-W01 Aggregate-Row Limitation

P174-W01 consumed P111 as the checked aggregate rounding-policy report row,
representing 405 generated endpoint-rounding variants, because the P111 report
does not expose every generated variant as a standalone source row. This is not
a blocker for the finite denial claim, but it is a paper-granularity limitation:
any future table that needs per-variant P174 rows should explicitly read the
P111 variant-spec artifact in a follow-up work order.
