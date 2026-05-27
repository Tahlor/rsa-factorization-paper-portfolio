# Paper Plan

## Target Shape

A compact barrier catalogue for symmetric RSA semiprime leakage, with exact recovery thresholds and ambiguity witnesses.

## Core Claim

First artifact supported empirically: for named high-bit and low-bit
truncations of `p+q`, `phi(N)`, and `|p-q|` on deterministic generated
balanced RSA-style semiprimes, the benchmark records direct exact-leak
candidate-search cost, capped rows, successful discriminant recoveries, and
same-size side-channel collision witnesses on 32-96 bit samples.

The supported claim is a small-sample catalogue and barrier table, not an
ordinary RSA attack and not a completed Coppersmith result.

## Baseline

Exact recovery from full `p+q` or full `phi(N)` via the quadratic
discriminant, exact recovery from full `|p-q|` via
`p+q = sqrt((p-q)^2 + 4N)`, and direct enumeration of missing leak bits before
running the corresponding discriminant check.

## Figure/Table/Theorem Plan

- Table 1: deterministic sample set, bit sizes, prime balance constraints, and
  sample seed.
- Table 2: high-bit truncation rows for `p+q`, `phi(N)`, and `|p-q|`, with
  missing bits, candidate values tested, runtime, and recovery status.
- Table 3: low-bit truncation rows for the same leaks, with congruence modulus,
  candidate values tested, runtime, and recovery status.
- Table 4: bounded ambiguity/collision witnesses across distinct same-size
  samples that share a truncated leakage value, explicitly marked as not
  fixed-`N` factorization ambiguity.
- Theorem/proof-note slot: P010-W02 now states that exact symmetric leakage is
  factor-equivalent for a fixed semiprime `N` after square-discriminant and
  parity checks; truncated leakage gives a search interval or congruence class
  over exact leak values.

## Reviewer Risks

- Fixed-`N` ambiguity can be overstated. Since a valid exact symmetric leak
  value determines the factor pair, failures should be reported as search-cost
  or cap failures, not as multiple factorizations of the same `N`.
- `phi(N)` and `p+q` are algebraically equivalent for known `N`
  (`phi(N)=N-(p+q)+1`), so any separated tables must explain that they test
  leakage encodings, not independent mathematical mechanisms.
- Finite 32-96 bit CPU measurements do not imply practical RSA breakage.

## Next Thread To Tug

P010-W01 found no row family whose accounting proxy beats direct exact-leak
enumeration by a verified metric. P010-W02 completed the exact-leak and
truncation semantics proof note and found no sharper theorem target beyond
interval/congruence enumeration. P010 is closed as a direct-enumeration barrier
catalogue. Optional machine-checking of the P010-W02 propositions would be a
new formalization preference, not a continuation needed to support the current
paper claims.
