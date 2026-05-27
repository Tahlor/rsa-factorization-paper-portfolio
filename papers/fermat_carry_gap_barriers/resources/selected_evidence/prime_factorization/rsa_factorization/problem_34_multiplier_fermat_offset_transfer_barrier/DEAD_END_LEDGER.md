# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-22 W01 Minimum-Theorem Variant

W01 did not formalize a quantified minimum theorem over all same-parity factor
pairs of `T`. The work order allowed an explicit no-earlier-square premise if
the quantified minimum was not needed in one pass, and
`first_success_from_no_earlier_square` checks that form. This is not an
execution blocker for the bounded barrier because the replay verifies the
recorded first offsets directly for the retained P017 rows.
