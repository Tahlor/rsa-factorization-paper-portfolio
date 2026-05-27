# Working Paper

## Reciprocal Floor Endpoint Exactness

For explicitly supplied reciprocal side information, W01 proves the first
direct-interval endpoint theorem in Lean. In natural-number division, for
`S > 0`, `f > 0`, `y_min > 0`, and `y_min <= y_max`,

`y_min <= S / f <= y_max`

is equivalent to

`S / (y_max + 1) + 1 <= f <= S / y_min`.

The checked theorem is
`P029.reciprocal_floor_interval_exact` in
`workstreams/P029-W01-reciprocal-floor-interval-exactness/reciprocal_floor_interval_exactness.lean`.
The same file checks `P029.reciprocal_floor_zero_lower_range_exact`, which
handles the `y_min = 0` side case by using the declared factor range as the
upper endpoint rather than dividing by zero.

The P019 replay artifact
`workstreams/P029-W01-reciprocal-floor-interval-exactness/reciprocal_floor_p019_replay.json`
covers all 396 `reciprocal_floor_2T_over_p` catalogue rows and reports zero
mismatches for intervals, total widths, and expected-factor containment.

This supports only explicit reciprocal leakage and direct interval exactness.
It is not an ordinary-RSA leakage claim, quotient theorem, Coppersmith/lattice
result, or factoring speed-up claim.

## Quotient Square Product Endpoint Exactness

P019 also contains explicit quotient side information
`z = floor(2^U*q/p)` for generated balanced semiprimes with `p <= q`. Given the
public modulus `N = p*q`, this can be rewritten for candidate `p` as
`z = floor((2^U*N)/p^2)`. W02 checks the floor-division part of this endpoint
analogue in Lean. In natural-number division, for `A > 0`, `p > 0`,
`z_min > 0`, and `z_min <= z_max`,

`z_min <= A / (p * p) <= z_max`

is equivalent to

`A / (z_max + 1) + 1 <= p * p <= A / z_min`.

The checked theorem is
`P029.quotient_square_floor_product_interval_exact` in
`workstreams/P029-W02-quotient-square-interval-exactness/quotient_square_interval_exactness.lean`.
The same file checks
`P029.quotient_square_floor_zero_lower_range_product_exact`, which handles the
`z_min = 0` side case by using the declared factor range as the upper endpoint
rather than dividing by zero.

The square-root endpoint form

`floor_sqrt(A / (z_max + 1)) + 1 <= p <= floor_sqrt(A / z_min)`,

intersected with the declared factor-size range, is not Lean-checked here
because local Lean 4.29.1 with `Std` does not expose `Nat.sqrt`. The P019
replay artifact
`workstreams/P029-W02-quotient-square-interval-exactness/quotient_square_p019_replay.json`
covers all 396 `quotient_floor_2U_times_q_over_p` catalogue rows and reports
zero mismatches for intervals, total widths, and expected-factor containment.

This supports explicit quotient leakage product-bound exactness and finite
zero-mismatch catalogue replay only. It is not an ordinary-RSA leakage claim,
fully Lean-checked square-root theorem, Coppersmith/lattice result, or factoring
speed-up claim.

## Manager Closure

Manager review 2026-05-22T04:28:40Z closes P029 as a bounded
interval-exactness note. The supported contribution is claim-bounded to
explicit reciprocal or quotient leakage supplied as side information and to the
direct interval endpoints checked or replayed here. The square-root endpoint
conversion for quotient rows remains unpromoted in Lean because the local
`Std` environment lacks `Nat.sqrt`; keeping P029 active for that API work would
be proof-engineering polish rather than a distinct RSA-factorization solver
route.
