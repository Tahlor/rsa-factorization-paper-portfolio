# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Current Draft Boundary

P30 is intended to be a supplied-certificate boundary. The intended first
checked statement is not that RSA moduli leak `phi(N)` or `lambda(N)`, but that
if a record explicitly supplies `phi(N)` for fixed `N`, the checker can compute
`s = N - phi + 1`, compute `D = s^2 - 4N`, and then invoke exact-D recovery
under square, parity, and product side conditions.

For `lambda(N)`, the draft boundary currently requires a certificate cofactor
`c` with `phi = lambda * c`. Bare `lambda(N)` alone is treated as a deferred
or blocked target until a worker proves a compact semiprime-specific theorem.

## W01 Checked Result

`P030-W01-phi-lambda-bridge-certificate` supplies the first checked artifact.
The standalone Lean file proves that a supplied `phi` record with
`s = N - phi + 1`, `D = s*s - 4*N`, `4*N <= s*s`, square/order/parity side
conditions, and recovered half definitions yields `p*q = N`. It also proves
the certified lambda case when the record supplies `lambda`, `cofactor`, and
`phi = lambda*cofactor`, by reusing the phi bridge.

The CPU fixture validator covers four compact records: valid phi, valid
lambda-with-cofactor, invalid non-square discriminant, and invalid factor side
condition. The result JSON records zero mismatches.

## Manager Integration Note 2026-05-22T04:21:38Z

P30 should not close as redundant with P010/P015/P011 yet. The current
publishable unit is the bridge boundary: P010 motivates exact supplied leaks,
P015 supplies the exact-D endpoint shape, and P30 contributes the local
supplied-phi plus certified-lambda bridge into that endpoint.

The next draft pass should add a compact theorem/table section from W01 and
explicitly say that `lambda(N)` without a cofactor certificate remains outside
scope.

## W02 Theorem/Table Boundary

The paper-facing statement supported by W01 is a certificate theorem boundary,
not a leak-discovery theorem. The Lean-checked theorem names are
`P030.discriminant_sub_to_sum_square`,
`P030.phi_bridge_exact_d_recovers_product`, and
`P030.lambda_cofactor_bridge_exact_d_recovers_product`.

For supplied `phi(N)`, the checked bridge takes fixed `N`, explicit `phi`,
`s = N - phi + 1`, `D = s*s - 4*N`, the nonnegative discriminant side
condition `4*N <= s*s`, a square witness, order/parity side conditions, and
the recovered-half definitions, and derives `p*q = N`. For supplied
`lambda(N)`, the checked bridge applies only when the certificate also supplies
a cofactor `c` and the equality `phi = lambda*c`, reducing the record to the
same supplied-phi bridge. Bare `lambda(N)` without a supplied cofactor
certificate remains outside scope.

The fixture evidence is CPU-only validation of four toy records:

| disposition | record id | kind | outcome | reason |
| --- | --- | --- | --- | --- |
| valid phi | `valid_phi_33` | `phi` | accepted | `accepted` |
| valid lambda-with-cofactor | `valid_lambda_cofactor_65` | `lambda_with_cofactor` | accepted | `accepted` |
| invalid non-square discriminant | `invalid_non_square_discriminant_35` | `phi` | rejected | `discriminant_not_square` |
| invalid factor side condition | `invalid_factor_side_condition_33` | `phi` | rejected | `factor_side_condition_mismatch` |

The W01 result JSON records `records=4`, `accepted=2`, `rejected=2`, and
`mismatches=0`. This table validates the finite fixture dispositions only; it
does not extend the Lean theorem or add a new leak model.

## Manager Closure

As of 2026-05-22T04:36:45Z, P30 is closed as a bounded supplied-leak
certificate-boundary artifact. The paper unit is the checked bridge from
explicit `phi(N)` records, and from `lambda(N)` records only with a supplied
cofactor certificate, into exact-D style recovery side conditions. Bare
`lambda(N)` recovery remains outside scope, and no ordinary public-`N` leakage
or practical RSA-break claim is promoted.
