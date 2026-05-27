# Paper Plan

## Target Shape

A finite side-information table showing when approximate phi intervals are only direct enumeration and when exact rows recover factors.

## Core Claim

W01 and W02 support a finite supplied-side-information claim: in 135 deterministic
generated approximate-`phi` interval rows, the induced `s=N-phi+1` interval and
discriminant-square checks reconcile with divisibility-checked direct
`p`-interval enumeration with zero mismatches. Four finite rows clear the W01
10x count gate; all are from generated 96-bit sample_id 1 at radii 16, 32, 64,
and 128. W02 adds an exact-integer accounting lemma for the W01 row format and
audits all W01 generated rows plus four exact P030 controls with zero violating
rows.

## Baseline

Primary baseline: direct factor-interval enumeration for each supplied
`phi_hat +/- E` interval, recording candidate-space size, candidates tested,
cap status if any, recovered-factor status, and runtime.

Source comparison baselines:

- P030 exact supplied-`phi` and certified-`lambda` bridge fixtures.
- P015 exact-discriminant recovery boundary.
- P019 direct interval-enumeration catalogue/reporting pattern.

## Figure/Table/Theorem Plan

- Table 1: W01 approximate-`phi` rows with `N`, bit size, sample id,
  `phi_hat`, error radius, induced `phi` interval, induced `s` interval,
  discriminant-square candidate count, direct `p`-interval candidate count,
  recovered-factor status, and 10x gate result.
- Appendix artifact: deterministic CPU-local Python generator/checker plus
  compact JSON catalogue and manifest digests.
- W02 theorem/proof note for supplied-interval accounting and the exact
  relationship between `phi` intervals, `s` intervals,
  discriminant-square checks, and direct `p` interval enumeration. This is now
  present as a CPU-local proof-note/checker artifact; no Lean order is open.

## Reviewer Risks

- Do not present approximate `phi(N)` as public information for ordinary RSA.
- Do not count exact-`phi` recovery rows as approximate-interval speed-up rows;
  they are certificate controls.
- Do not open Coppersmith/lattice work unless W01 names a row family that beats
  direct enumeration by the predeclared 10x gate.
- Do not widen into side-channel acquisition or generic leakage surveys.

## Next Thread To Tug

Closed by manager review 2026-05-22T07:50:35Z as a bounded paper-section
candidate, not an active solver route. The reusable paper material is the W01
finite count table plus the W02 supplied-interval accounting lemma. Do not open
a solver, Coppersmith/lattice, side-channel, GPU, or remote-compute order from
this artifact.
