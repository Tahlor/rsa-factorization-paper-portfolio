# Status

Current State: closed by manager review 2026-05-22T04:28:40Z as a bounded
interval-exactness note. The problem is a narrow proof/verification successor
to P019, not a new leakage attack. P019 already supplies finite catalogue
evidence; W01 adds checked reciprocal `floor(2^T/p)` endpoint evidence. W02
adds checked quotient-square product-bound evidence plus a zero-mismatch
replay for the quotient rows, but does not promote a fully Lean-checked
square-root endpoint theorem.

Latest Review: W01 was reusable enough to justify exactly one separate
quotient-template work order,
`P029-W02-quotient-square-interval-exactness`. The theorem target was limited
to explicit `floor(2^U*q/p)` leakage with known `N = p*q`, rewritten as
`floor((2^U*N)/p^2)`, and the matching P019 quotient rows.

Latest Worker Result: `P029-W02-quotient-square-interval-exactness` produced
`quotient_square_interval_exactness.lean`, which Lean checks locally and proves
`P029.quotient_square_floor_product_interval_exact` plus the `z_min = 0`
declared-range side case
`P029.quotient_square_floor_zero_lower_range_product_exact`. These are product
endpoint theorems for `p * p`, not checked square-root endpoint theorems; local
Lean 4.29.1 with `Std` does not expose `Nat.sqrt`. The replay script covered
all 396 P019 `quotient_floor_2U_times_q_over_p` rows: 66 exact-leak rows, 330
high-bit truncated rows, 66 zero-lower rows, and zero mismatches for intervals,
widths, or expected-factor containment.

Previous Worker Result: `P029-W01-reciprocal-floor-interval-exactness`
produced `reciprocal_floor_interval_exactness.lean`, which Lean checks locally
and proves `P029.reciprocal_floor_interval_exact` plus the `y_min = 0` range
side case `P029.reciprocal_floor_zero_lower_range_exact`. The replay script
covered all 396 P019 `reciprocal_floor_2T_over_p` rows: 66 exact-leak rows,
330 high-bit truncated rows, 66 zero-lower rows, and zero mismatches for
intervals, widths, or expected-factor containment.

Manager Closure 2026-05-22T04:28:40Z: no new solver work order is open. The
problem success metric is met by the checked reciprocal theorem and
zero-mismatch CPU replay; W02 supplies a checked quotient product-bound theorem
and zero-mismatch quotient replay. The remaining square-root endpoint theorem
is a narrow Lean API formalization blocker, not a separate RSA-factorization
route worth keeping in an active slot.
No Coppersmith follow-up, ordinary-RSA leakage claim, or practical-break
statement is promoted by W01 or W02.

Blocker: the final quotient square-root endpoint theorem is not Lean-checked
because the local Lean `Std` environment lacks `Nat.sqrt`; W02 checks the
equivalent `p * p` endpoint bounds and records the remaining formalization gap.
This blocker is closed with the route rather than queued as P029-W03.
