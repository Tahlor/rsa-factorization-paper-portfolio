# Working Paper

## Draft Scope

P031 is a formal appendix candidate for the quotient-leakage endpoint step
left open by P029-W02. The intended contribution is not new leakage evidence;
it is a checked natural-number endpoint kernel that lets the already checked
`p * p` inequalities be stated as exact `p` intervals.

## Current Evidence

P029-W02 proves the quotient-square floor/product equivalence for positive
`z_min` and the declared-range side case for `z_min = 0`. Its replay reports
396 P019 quotient rows checked and zero mismatches. P031-W01 now checks the
square-root endpoint theorem without `Nat.sqrt`, using explicit witnesses
satisfying `RootSpec`.

## Working Theorem Shape

Use a local witness predicate such as `RootSpec r n := r*r <= n ∧ n < (r+1)*(r+1)`.
For `0 < L`, prove that `L <= p*p` is equivalent to `rlo + 1 <= p` when
`RootSpec rlo (L - 1)`. Prove that `p*p <= H` is equivalent to `p <= rhi`
when `RootSpec rhi H`. Compose these with P029's product endpoint theorem.

## Checked W01 Theorem Summary

`P031.square_product_interval_endpoint_exact` proves
`(L <= p*p ∧ p*p <= H) ↔ (rlo + 1 <= p ∧ p <= rhi)` from `0 < L`,
`RootSpec rlo (L - 1)`, and `RootSpec rhi H`.
`P031.quotient_square_floor_witness_endpoint_exact` composes this with the
positive-`z_min` quotient-square floor/product shape for
`L = A/(z_max+1)+1` and `H = A/z_min`.
`P031.quotient_square_floor_zero_lower_range_witness_exact` handles the
`z_min = 0` side case by deriving only the lower witness endpoint while
preserving the declared factor range.

The checked claim is a presentation and formalization result for explicit
quotient leakage rows already reduced to product intervals. It is not a new RSA
leakage source or factoring algorithm.
