# Paper Plan

## Target Shape

A careful gate for close-prime square-method proposals, either documenting a strict toy improvement over Fermat or proving collapse to the exact offset baseline.

## Core Claim

W01 evidence supports a bounded negative claim: for five predeclared
deterministic close-prime toy family prime semiprime rows, the tested
square-method recurrence gives the same first-success offset and inclusive
candidate count as exact Fermat replay, while the public predictive `x`-scan
gives no strict candidate-count reduction. No claim extends to average-case RSA,
ordinary balanced RSA moduli, prime-gap distributions, or RSA challenge
numbers.

## Baseline

Exact Fermat first-success and offset lower-bound artifacts from P009, P013,
and P025. The direct baseline for every generated row is the exact first
Fermat offset `A - ceil_sqrt(N)` with a square-gap certificate
`A^2 = N + h^2`, where `A = (p + q) / 2` and `h = (q - p) / 2`.

## Figure/Table/Theorem Plan

- Table 1: deterministic close-prime family parameters, actual factor gap,
  exact Fermat offset, recurrence candidate count, predictive `x`-scan
  candidate count, factor certificate, and decision.
- Table 2: fail-closed classification of each tested rule as exact Fermat
  replay, worse-than-Fermat `x`-scan, hidden-factor-dependent, or strict
  certified improvement.
- Optional appendix note: algebraic equivalence between the stated recurrence
  and Fermat difference-of-squares iteration when no independent information
  about `x` or the half-gap is supplied.

## Reviewer Risks

- Mistaking lower loop overhead for fewer mathematical candidates. W01 must
  compare candidate counts/offsets, not wall-clock alone.
- Accidentally using `p`, `q`, or true half-gap information to seed the
  predictive `x`-scan. Such rows must be labeled hidden-factor-dependent and
  cannot support a factoring claim.
- Reopening closed residue-filter or adaptive-transcript tracks. This problem
  is only about the stated close-prime square-method update rules versus exact
  Fermat baselines.

## Closure

Closed on 2026-05-22T07:38:34Z as a bounded negative gate. A follow-up
invariant-isolation work order is not indicated because no strict certified
reduction survived W01, and paper packaging alone is not a distinct solver
artifact for this problem.
