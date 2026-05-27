# Paper Plan

## Target Shape

Publishable as a narrow RSA semiprime factorization-barrier note if the first artifact turns the sourced ambiguity or certificate boundary into reproducible CPU evidence or a Lean-checkable statement.

## Core Claim

For explicitly supplied matching P019 reciprocal and quotient bands, the joint
p-candidate set is exactly the integer intersection of the two already-certified
single-source intervals. Any tightening is interval arithmetic over supplied
side information, not public-N-only leakage.

## Baseline

- P019 direct interval enumeration over explicit reciprocal and quotient leak
  rows.
- P063-W01 reciprocal band/range composition theorem plus 396-row replay.
- P063-W02 quotient witness/range composition theorem plus 396-row replay.

## Figure/Table/Theorem Plan

- Table: paired-row counts by bit size, precision bits, row type, and
  truncation side.
- Table: joint intersection width versus reciprocal width, quotient width, and
  best single-source/direct-interval baseline.
- Theorem/skeleton: integer interval intersection containment for
  `max(lo1, lo2) <= p <= min(hi1, hi2)` under membership in both source
  intervals.

## Reviewer Risks

- Duplicate-packaging risk: P077 is only useful if it clearly separates joint
  supplied-leakage intersection from any stronger factorization claim.
- Source-consistency risk: paired rows must match on `sample_id`, `N`, `p`,
  `q`, row type, known bits/fraction, truncation side, and precision bits.
- Claim-risk: even a one-candidate joint interval is not ordinary RSA leakage
  unless the side information source is public or independently justified,
  which is outside this problem's scope.

## Next Thread To Tug

None. P077 is closed with the W01 barrier result; any future paper consolidation
should reuse this as a bounded supplied-leakage interval-intersection note, not
as a new active solver route.
