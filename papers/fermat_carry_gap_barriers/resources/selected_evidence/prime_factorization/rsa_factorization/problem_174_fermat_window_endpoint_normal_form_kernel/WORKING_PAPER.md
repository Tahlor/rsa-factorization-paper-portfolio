# Working Paper

## Working Abstract

This track is testing a proof-level normal form for close-prime Fermat claims.
The intended boundary is narrow: exact first-success endpoint evidence can
justify the close-prime Fermat endpoint, but public window declarations,
rounding policies, adaptive source choices, and lower-bound-only rows should
fail closed unless the endpoint evidence is retained.

W01 now supplies the first checked P174 claim. The CPU replay consumes all five
retained P078 rows, all twenty-five retained P090 rows, and the checked P111
rounding-policy aggregate report row. It records zero inherited drift counters
for P078 mismatches, P090 recurrence mismatches, and P111 endpoint-source
mismatches. The resulting compact table has constructor multiplicities 5
exact-close-prime endpoint, 10 first-success certificate, 1 balanced-gap
lower-bound guard, 5 public-window-only, 405 rounding-policy-only, 10
adaptive-source-only, and 1 unsupported endpoint claim.

The Std-only Lean bridge proves
`endpointPermission_iff_exact_close_prime_first_success_evidence` and denial
theorems for the public-window-only, rounding-policy-only,
adaptive-source-only, balanced-gap-lower-bound-only, and unsupported endpoint
constructors. The paper claim should remain finite to these retained artifacts.
P111 generated variants are represented by the predecessor's checked aggregate
report row, not by per-variant P174 source rows.
