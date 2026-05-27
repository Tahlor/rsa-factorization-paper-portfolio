# P029-W02 Result: Quotient Square Interval Exactness

## Status

Pass with a bounded Lean formalization blocker. The workstream contains a
standalone Lean certificate for the quotient-square product endpoint, a
pure-Python P019 replay script, and compact JSON replay output for the
`quotient_floor_2U_times_q_over_p` rows.

The final square-root endpoint theorem is not promoted as Lean-checked in this
environment because local Lean 4.29.1 with `Std` does not expose `Nat.sqrt`.
The checked theorem stops at the equivalent `p * p` endpoint bounds; the Python
replay verifies the square-root interval computation with exact CPU arithmetic
against the P019 generated catalogue.

## Lean Artifact

`quotient_square_interval_exactness.lean` proves two `Nat` endpoint theorems:

- `P029.quotient_square_floor_product_interval_exact`: for `A > 0`, `p > 0`,
  `z_min > 0`, and `z_min <= z_max`,
  `z_min <= A / (p * p) <= z_max` is equivalent to
  `A / (z_max + 1) + 1 <= p * p` and `p * p <= A / z_min`.
- `P029.quotient_square_floor_zero_lower_range_product_exact`: for
  `z_min = 0`, membership in the quotient-square floor band plus a declared
  factor range is equivalent to the lower product endpoint plus the declared
  range. This avoids division by zero; the upper `p` endpoint is the supplied
  `factor_hi`.

This is a checked floor-division certificate, not a checked `floor_sqrt`
endpoint certificate. The remaining Lean target would add a natural square-root
API proving that `L <= p * p` and `p * p <= H` are equivalent to
`isqrt(L - 1) + 1 <= p` and `p <= isqrt(H)` for the exact endpoint values.

## CPU Replay

`replay_quotient_square_p019.py` filters the P019 catalogue to
`leak_model == "quotient_floor_2U_times_q_over_p"`, recomputes the endpoint
interval from `N`, `leak_min`, `leak_max`, `prime_bit_length`, and
`precision_bits` using `A = (1 << precision_bits) * N`, intersects it with
`[2^(prime_bit_length-1), isqrt(N)]`, and compares `intervals`,
`total_interval_width`, and `contains_expected_factor`.

Replay summary from `quotient_square_p019_replay.json`:

- rows covered: 396
- exact-leak rows: 66
- high-bit-truncated rows: 330
- `z_min = 0` rows: 66
- mismatches: 0

## Commands Run

- `lean problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness/quotient_square_interval_exactness.lean`
- `python3 problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness/replay_quotient_square_p019.py --write-json`
- placeholder-token scan over `problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness`
- `python3 -m json.tool problem_29_reciprocal_quotient_interval_exactness_theorem/workstreams/P029-W02-quotient-square-interval-exactness/quotient_square_p019_replay.json >/dev/null`

## Claim Boundary

This artifact verifies only explicit quotient side information of the form
`floor(2^U * q / p)` or high-bit ranges of that supplied value, with known
`N = p * q` and candidate relation `floor((2^U * N) / p^2)`. It supports a
checked product-bound floor theorem and a zero-mismatch replay of the matching
P019 generated catalogue rows. It does not claim ordinary RSA leakage, a
practical RSA break, asymptotic speed-up, Coppersmith or lattice success, GNFS
tuning, a fully Lean-checked square-root endpoint theorem, GPU/remote compute,
paid API use, or private credential use.

## Paper Effect

W02 strengthens the quotient-template evidence by checking the core
floor-division inequality and replaying all matching P019 rows with zero
mismatches. It also records a precise formalization blocker for the final
square-root endpoint theorem under the local Lean environment. P029 should not
broaden into Coppersmith/lattice follow-up from this order; after manager
review, the remaining choice is to close as a bounded interval-exactness note
or assign a narrow square-root-API formalization task. W02 does not show the
quotient template is too specific for the P019 row family; it covers all
matching rows, but the fully checked square-root theorem is still blocked.
