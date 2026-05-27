# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-22T04:42:07Z - P029 Nat.sqrt Import Route

Decision: do not assign a work order that merely imports `Nat.sqrt` or searches
for mathlib-style APIs. Local Lean 4.29.1 with `Std` reports unknown identifiers
for `Nat.sqrt`, `Nat.find`, and `Finset.range`.

Basis: P029-W02 already checked the product-bound theorem and replayed the P019
quotient rows with zero mismatches. The only useful P031 route is a compact
local endpoint kernel parameterized by square-root witness specs. If that route
expands into general square-root library development, close or deprecate P031.

## 2026-05-22T04:46:36Z - Witness Route Succeeded

Decision: the witness-spec route is not a dead end. W01 Lean-checks the local
`RootSpec` endpoint kernel and quotient theorem-shape compositions without
importing or constructing `Nat.sqrt`.

Basis: `sqrt_free_endpoint_kernel.lean` checks with Lean 4.29.1 and the
placeholder scan found no forbidden proof declarations. The result remains
bounded to quotient-square product intervals and does not broaden into a new
leakage or factoring route.

## 2026-05-22T04:51:42Z - Active Solver Route Closed

Decision: close P031 rather than create a P031-W02 packaging work order.

Basis: W01 supplies the missing checked endpoint theorem and the existing
P029-W02 replay already reports zero mismatches for all 396 matching P019
quotient rows. The remaining task is appendix packaging, not a new
RSA-factorization solver route or blocker.
