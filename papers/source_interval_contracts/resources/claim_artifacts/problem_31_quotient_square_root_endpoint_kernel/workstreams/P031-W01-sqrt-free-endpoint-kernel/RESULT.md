# P031-W01 Result: Sqrt-Free Endpoint Kernel

## Status

Pass. The workstream contains a standalone Lean 4.29.1 certificate,
`sqrt_free_endpoint_kernel.lean`, proving a local witness-based square-root
endpoint kernel over `Nat` and composing it with the P029 quotient-square
product theorem shapes.

## Lean Artifact

The file defines:

- `P031.RootSpec r n := r*r <= n ∧ n < (r+1)*(r+1)`.
- `P031.lower_endpoint_exact`: for `0 < L` and `RootSpec rlo (L - 1)`,
  `L <= p*p` is equivalent to `rlo + 1 <= p`.
- `P031.upper_endpoint_exact`: for `RootSpec rhi H`, `p*p <= H` is equivalent
  to `p <= rhi`.
- `P031.square_product_interval_endpoint_exact`: combines the lower and upper
  endpoint lemmas into
  `(L <= p*p ∧ p*p <= H) ↔ (rlo + 1 <= p ∧ p <= rhi)`.
- `P031.quotient_square_floor_witness_endpoint_exact`: for positive `z_min`,
  composes the P029 product interval shape with the witness endpoint interval
  for `L = A/(z_max+1)+1` and `H = A/z_min`.
- `P031.quotient_square_floor_zero_lower_range_witness_exact`: for `z_min = 0`,
  derives only the lower witness endpoint while preserving the declared
  `factor_lo <= p <= factor_hi` range.

The P029 product theorem shapes are restated locally in namespace `P031` so the
certificate remains standalone.

## Commands Run

- `lean --version`
- `lean problem_31_quotient_square_root_endpoint_kernel/workstreams/P031-W01-sqrt-free-endpoint-kernel/sqrt_free_endpoint_kernel.lean`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_31_quotient_square_root_endpoint_kernel/workstreams/P031-W01-sqrt-free-endpoint-kernel`
- `python3 -m json.tool problem_31_quotient_square_root_endpoint_kernel/artifacts/manifest.json >/dev/null`

The placeholder scan exited with status 1 because it found no matches.

## Pass/Fail Criteria

Pass criteria met:

- The workstream contains a Lean file and this `RESULT.md`.
- The promoted theorem file checks with local Lean 4.29.1 and imports only
  `Std`.
- The checked composition covers both the positive `z_min` quotient endpoint
  shape and the `z_min = 0` lower-endpoint-plus-declared-range shape.
- No unquoted proof placeholders or forbidden declarations were found.

## Claim Boundary

This artifact verifies a formal endpoint conversion for quotient-square product
bounds that have already been reduced to `p*p` inequalities. It does not claim
ordinary RSA leakage, a practical RSA break, asymptotic speed-up, a
Coppersmith/lattice result, GNFS tuning, GPU or remote compute, paid API use,
private credential use, or any new replay beyond the existing P029/P019
evidence.

## Paper Effect

W01 strengthens the core P031 paper claim: the square-root presentation gap
left by P029 is closed without relying on `Nat.sqrt`, by using explicit local
root witnesses. The result can support a compact formal appendix theorem that
turns checked quotient-square product bounds into exact `p` endpoint intervals.
