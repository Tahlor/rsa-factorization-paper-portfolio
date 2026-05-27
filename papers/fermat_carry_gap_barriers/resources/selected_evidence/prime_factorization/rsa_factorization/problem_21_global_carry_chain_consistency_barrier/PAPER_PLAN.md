# Paper Plan

## Target Shape

A precise carry-chain barrier note showing whether public multiplication carries give more than local ambiguity for RSA semiprime recovery.

## Core Claim

W01 evidence supports a narrow small-instance continuation claim and W02 turns
the larger-size risk into a recurrence-level branch-growth barrier for the
implemented route. The public-`N` schoolbook carry-prefix counter completes the
24-bit and 32-bit generated samples exactly and meets the stated positive
continuation metric on those adjacent sizes. W02 explains that before the
balanced top-bit column the public recurrence gives each live prefix exactly
two parity-compatible successors. The 40-bit and 48-bit samples hit the
CPU-local live-state cutoff at column 18 with zero nonpublic forced-bit
fraction before top-bit filtering can reduce branching, so no stronger scaling
claim is supported.

## Baseline

Primary baseline: P008-W04 all-width local WECP-w ambiguity theorem, which is
local-window only. Empirical baseline: width-1 column branching and naive
balanced split enumeration for the same generated semiprime samples.

## Figure/Table/Theorem Plan

- W01 table: total bits, sample id/seed, branch count, forced-bit fraction,
  contradiction count, runtime, agreement of inferred singleton bits with true
  generated factors, and baseline comparison.
- W02 barrier note: public recurrence derivation for early prefix doubling and
  live-state table showing where exact rows stop or cutoff rows terminate.
- If negative: close/deprecate this carry-successor route unless a new public
  pruning invariant is proposed outside W01/W02.

## Reviewer Risks

- Branch counting can silently become factor enumeration if true factor bits,
  `p + q`, `phi(N)`, or equivalent leakage are used during propagation.
- A positive small-instance table is not an RSA break; it only justifies a
  narrow invariant/proof follow-up if it beats the stated metric.
- P008-W04 is only a local-window theorem, so W01 must not cite it as settling
  the global carry-chain question.

## Next Thread To Tug

Problem 21 is closed as a precise branch-growth barrier. Do not draft a
Coppersmith handoff or Lean-check order from W02, because it does not identify
a public invariant that survives the 40/48-bit cutoff rows without seeded
factor bits. Any future continuation must be a distinct RSA-specific candidate
with a new public pruning invariant outside the W01/W02 recurrence.
