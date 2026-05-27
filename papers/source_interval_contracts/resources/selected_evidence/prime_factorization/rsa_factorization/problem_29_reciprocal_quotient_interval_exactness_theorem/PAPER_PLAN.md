# Paper Plan

## Target Shape

A formal exactness note showing when reciprocal/quotient leakage is just direct interval enumeration, not a new factoring mechanism.

## Core Claim

Promoted for checked endpoint templates only: for explicitly supplied
reciprocal leakage `y = floor(S/p)` or a high-bit range
`y_min <= y <= y_max`, the admissible factor values are exactly the closed
integer interval induced by the reciprocal floor endpoints, intersected with a
declared factor-size range. For explicitly supplied quotient leakage
`z = floor(2^U*q/p)` with known `N = p*q`, W02 checks the equivalent
floor-division product bounds for `floor((2^U*N)/p^2)` and replays the
square-root interval computation on the P019 quotient catalogue with zero
mismatches, but the final square-root endpoint theorem is not Lean-checked in
the local `Std` environment. These are direct-interval exactness statements,
not factoring speed-ups.

## Baseline

P019 reciprocal/quotient catalogue and P005/P012 direct-enumeration baselines.
The comparison baseline is direct enumeration over the induced factor interval.

## Figure/Table/Theorem Plan

- Theorem 1: checked in Lean as `P029.reciprocal_floor_interval_exact`, with
  the `y_min = 0` side case checked as
  `P029.reciprocal_floor_zero_lower_range_exact`.
- Table 1: P019 `reciprocal_floor_2T_over_p` rows replayed against the theorem
  endpoint formula with zero mismatches: 396 rows total, 66 exact-leak rows,
  330 high-bit-truncated rows.
- Theorem 2a: checked in Lean as
  `P029.quotient_square_floor_product_interval_exact`, with the `z_min = 0`
  side case checked as
  `P029.quotient_square_floor_zero_lower_range_product_exact`. This proves the
  `p * p` product endpoint equivalence, not the square-root endpoint theorem.
- Table 2: P019 `quotient_floor_2U_times_q_over_p` rows replayed against the
  exact CPU square-root endpoint formula with zero mismatches: 396 rows total,
  66 exact-leak rows, 330 high-bit-truncated rows.

## Reviewer Risks

- The reciprocal statement is Lean-checked. The quotient product-bound
  statement is Lean-checked, but the square-root endpoint conversion remains a
  formalization blocker because local Lean 4.29.1 with `Std` lacks `Nat.sqrt`.
- Exact interval recovery requires explicit supplied leakage; it says nothing
  about ordinary RSA moduli leaking reciprocals.
- The quotient replay is finite catalogue evidence, not a proof over all
  semiprimes.

## Manager Disposition

Closed by manager review 2026-05-22T04:28:40Z. The paper contribution is a
bounded exactness note with one fully checked reciprocal endpoint theorem, one
checked quotient product-bound endpoint theorem, and two zero-mismatch P019
replays. The optional square-root endpoint conversion is recorded as a Lean API
formalization blocker and is not queued as another solver work order. Do not
open a Coppersmith/lattice follow-up from W02.
