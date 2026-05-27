# Paper Plan

## Target Shape

A polished formal appendix showing quotient leakage reduces exactly to direct interval enumeration, including the endpoint step omitted by P029.

## Core Claim

Checked W01 claim: a local Lean endpoint kernel converts checked
quotient-square product bounds `L <= p*p <= H` into exact `p` endpoints using
square-root witness specs, and composes with the P029 product theorem shapes
for explicit quotient leakage rows.

## Baseline

P029-W02 already supplies the checked floor-division/product theorem and a
zero-mismatch CPU replay for all 396 matching P019 quotient rows. P031 should
only close the square-root presentation gap.

## Figure/Table/Theorem Plan

- Theorem 1: `P031.square_product_interval_endpoint_exact`, a monotone-square
  endpoint lemma over `Nat`, parameterized by
  witnesses satisfying `r*r <= n < (r+1)*(r+1)`.
- Theorem 2: `P031.quotient_square_floor_witness_endpoint_exact`, the positive
  `z_min` quotient endpoint composition from P029 product bounds to
  `rlo + 1 <= p <= rhi`.
- Theorem 3: `P031.quotient_square_floor_zero_lower_range_witness_exact`, the
  `z_min = 0` side case where the upper endpoint remains the declared
  factor-range endpoint.
- Table: cite P029 replay counts rather than rerunning a broader benchmark.

## Reviewer Risks

- Missing `Nat.sqrt`, `Nat.find`, and `Finset.range` in local `Std` can turn
  this into library engineering. Keep the theorem witness/spec based.
- The result does not imply ordinary RSA leakage, a practical RSA break, or a
  Coppersmith/lattice speed-up.
- CPU replay supports the P019 catalogue convention but does not replace the
  Lean endpoint proof.

## Next Thread To Tug

Package the W01 theorem statements and P029 replay citation into the working
paper as a compact formal appendix candidate.
