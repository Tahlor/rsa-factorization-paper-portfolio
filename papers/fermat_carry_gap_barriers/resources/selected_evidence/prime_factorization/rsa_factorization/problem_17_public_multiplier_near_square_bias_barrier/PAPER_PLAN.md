# Paper Plan

## Target Shape

A negative or positive note on whether public near-square multipliers materially improve RSA semiprime square searches.

## Core Claim

Bounded negative: under the P017-W01 deterministic CPU-local harness, the
tested public near-square multiplier families (`dense_range`, `b_smooth`, and
`square_neighborhood`) do not clear the predeclared 10x Fermat-step reduction
plus gcd-verified recovery gate on deterministic 32-64 bit RSA-style semiprime
samples.

## Baseline

Primary baseline: direct Fermat search on `N`, measured by exact steps from
`ceil(sqrt(N))` to the recovery point for each deterministic balanced semiprime.

Secondary context: P004's residue-guided multiplier benchmark did not meet its
3x relation-yield gate at 40 or 48 bits, and P005's interval-leakage catalogue
found no Coppersmith-style proxy clearing the 10x direct Fermat interval
comparison.

## Figure/Table/Theorem Plan

- Table: per bit size, sample count, public family, candidate budget, best
  near-square score, direct Fermat steps, multiplier-assisted checked offsets,
  step-reduction ratio, and gcd-verified recoveries.
- Figure: distribution of best normalized near-square score
  `(ceil(sqrt(kN))^2 - kN) / sqrt(kN)` by bit size and public family.
- If positive only: short invariant note explaining why the winning family is
  factor-independent and whether the mechanism can plausibly scale.

## Reviewer Risks

- A near-square score alone is not a factorization result; the paper must
  separate closeness to a square from gcd-verified recovery.
- Public multiplier selection must not use `p`, `q`, `p+q`, `q-p`, or any
  factor-equivalent oracle.
- Small-bit CPU samples support only a bounded empirical barrier or lead, not
  an ordinary RSA break or asymptotic claim.

## Closure

Closed by manager review 2026-05-21T23:18:00Z as a bounded near-square
multiplier barrier. This artifact does not support an invariant/proof follow-up
because no named family clears the positive gate.
