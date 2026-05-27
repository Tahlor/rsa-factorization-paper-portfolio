# Paper Plan

## Target Shape

A negative or positive note on adaptive residue filters for Fermat square-gap search, positioned after the fixed-predicate barrier.

## Core Claim

Closed-route bounded negative shape after P006-W02: the named deterministic
adaptive transcript policies with `t <= 4` and modulus products `<= 15015`
showed no zero-false-negative `10x` pruning improvement over the P002 fixed
modulus-product QR baseline, and a Lean-checked abstract theorem proves that
last-`t` rules over any period-`M` observation stream reduce after warmup to a
fixed periodic predicate with P002-style complete-period and endpoint bounds.

Manager closure 2026-05-21T18:10:24Z: no additional solver work order is open.
The active route is closed as a bounded negative periodic-transcript barrier.

## Baseline

The baseline is the closed P002 fixed-predicate barrier: predicates determined
only by `a mod M` have exact complete-period survivor density and at most
`2 * M` endpoint error on arbitrary Fermat scan windows.

## Figure/Table/Theorem Plan

- Table 1: deterministic semiprime distribution, bit size, modulus product,
  transcript length, adaptive policy, candidates scanned, survivors, false
  negatives, runtime, fixed-density expectation, and observed/excess ratio.
- Figure 1 if useful: pruning ratio versus bit size for fixed and adaptive
  policies under the same CPU-local candidate budget.
- Proposition: any finite transcript rule whose observations are functions of
  `a mod M` and whose update stores only the last `t` observations is itself
  periodic after warmup over period `M`, with complete-period and endpoint
  count consequences on the scan shifted by `t`.

## Reviewer Risks

- A trained or sample-specific policy could leak the true Fermat target from
  labels; P006-W01 must separate policy construction from test instances or
  clearly label any oracle/audit-only result.
- Excess pruning on tiny windows may be endpoint behavior rather than a
  mechanism; compare against complete-period or P002 endpoint bounds.
- A negative benchmark without a transcript-to-period explanation is only an
  empirical non-improvement, not a barrier result.

## Formalization Status

P006-W02 proved the narrow bridge from the empirical audit to a barrier
statement: if the observation stream is periodic because each observation is
determined by `a mod M`, then a decision rule depending only on the current
observation and finite last-`t` transcript is a fixed periodic predicate after
warmup. The Lean artifact also instantiates P002-style complete-period density
and endpoint bounds outside the finite warmup prefix on the shifted scan.

## Next Thread To Tug

No active P006 thread remains. A future reopen should require a materially
different RSA/Fermat adaptive mechanism outside finite last-`t` periodic
observations, not a larger rerun or minor reparameterization of the QR-mask
transcript policies.
