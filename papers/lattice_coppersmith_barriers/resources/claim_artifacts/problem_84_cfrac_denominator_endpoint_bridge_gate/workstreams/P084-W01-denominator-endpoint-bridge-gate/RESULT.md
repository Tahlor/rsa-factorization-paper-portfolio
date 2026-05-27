# P084-W01 Result

## Status

Pass. The workstream bridges the two named P072 denominator-free CFRAC rows to
P082-style endpoint outcomes with zero expected-vs-observed mismatches, and
Lean checks a finite fixture theorem for the accepted endpoint.

## Commands Run

- `python3 problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W01-denominator-endpoint-bridge-gate/p084_denominator_endpoint_bridge.py --self-test`
- `python3 problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W01-denominator-endpoint-bridge-gate/p084_denominator_endpoint_bridge.py`
- `lean problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W01-denominator-endpoint-bridge-gate/p084_denominator_endpoint_bridge.lean`

## Rows

- `w04_compact_repair_32-0_factor_recovery_sample_0`: accepted supplied
  denominator-free endpoint over `N=2386591561`, `x=2162071595`,
  `y=1811955009`; observed `x^2 mod N = y^2 mod N = 489482672`, minus gcd
  `47609`, plus gcd `50129`, minus and plus endpoint classes `nontrivial`,
  selected branch `minus`, reason `selected_branch_nontrivial_factor`, with
  zero mismatches.
- `w03_original_malformed_32-0_factor_recovery_sample_0`: rejected before
  endpoint classification because observed `x^2 mod N = 489482672` and
  `y^2 mod N = 2375084726`; reason `SQUARE_CONGRUENCE_MISMATCH`, with zero
  mismatches.

## Lean

Checked theorem names:

- `p084_w01_denominator_free_square_congruence`
- `p084_w01_denominator_free_minus_nontrivial_endpoint`
- `p084_w01_denominator_free_minus_nontrivial_factor`

The Lean file is standalone and finite-fixture scoped. It reuses the P082-style
endpoint shape locally and instantiates the P072 supplied denominator-free
endpoint. No theorem is promoted beyond the listed checked names.

## Claim Boundary

This artifact covers only the two named finite supplied toy RSA-style CFRAC
fixtures over `N=2386591561`. It verifies square-congruence status, P082-style
endpoint classes, selected-branch reason code, and the finite accepted endpoint
theorem. It does not claim relation generation, dependency discovery,
smoothness-yield improvement, asymptotic speed-up, GNFS improvement, larger RSA
coverage, or practical RSA breakage.

## Recommendation

Continue Problem 84 only if the next manager wants paper packaging or a less
standalone Lean composition. Do not close solely because W01 completed; the
paper route may still need an appendix table or import-composition decision.
