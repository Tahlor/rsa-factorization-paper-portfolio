# Paper Plan

## Target Shape

A small barrier catalogue for reciprocal-style RSA semiprime leakage, showing when it is merely interval leakage in different coordinates.

## Core Claim

P019-W01 supports a bounded finite-catalogue claim: for generated balanced
32-96 bit semiprime samples with explicitly supplied reciprocal/quotient side
information, the tested exact and high-bit truncated leaks reduce to induced
factor intervals, and the accounting proxy gives no row family with a 10x
improvement over direct interval enumeration. This is not an ordinary RSA
factoring claim and not a proof for all semiprimes.

## Baseline

Direct exact interval enumeration over the induced factor interval or interval
union. For quotient leakage, convert a scaled `q/p` approximant to a bound on
`p` through `q=N/p`; for reciprocal leakage, convert
`y=floor(2^T/p)` or `floor(2^T/q)` to the corresponding reciprocal interval.
Use P005/P010 only as comparison points for interval and exact-leak semantics,
not as evidence for this problem.

## Figure/Table/Theorem Plan

- Table 1: deterministic balanced semiprime sample set, bit sizes, seed, and
  reciprocal/quotient precision grid.
- Table 2: exact reciprocal leak rows for `floor(2^T/p)` and `floor(2^T/q)`,
  with known bits, induced interval width, candidates tested, runtime, and
  recovery status.
- Table 3: scaled `q/p` approximant rows with interval bounds for `p`, direct
  enumeration cost, and recovery status.
- Table 4: comparison rows against direct interval enumeration and any
  Coppersmith-style accounting proxy. A follow-up is justified only if a named
  row family beats the direct baseline by at least 10x.
- Optional proof-note slot: exact inequalities converting reciprocal and
  quotient floors into factor intervals.

## Reviewer Risks

- Reciprocal/quotient leaks are explicit side information; do not imply that
  ordinary RSA moduli leak them.
- High precision may be factor-equivalent by direct interval shrinkage. Report
  this as a barrier, not a new attack.
- Small 32-96 bit CPU catalogues support only finite barrier evidence unless a
  later proof note proves a general interval bound.

## Next Thread To Tug

The current catalogue does not justify a Coppersmith shift-synthesis follow-up.
The remaining useful thread is a concise proof note showing the reciprocal and
quotient interval inequalities generally, or manager closure as an
interval-equivalence barrier.
