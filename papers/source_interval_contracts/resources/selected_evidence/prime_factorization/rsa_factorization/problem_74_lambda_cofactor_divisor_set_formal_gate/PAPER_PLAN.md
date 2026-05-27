# Paper Plan

## Target Shape

Publishable as a narrow RSA semiprime factorization-barrier note if the first artifact turns the sourced ambiguity or certificate boundary into reproducible CPU evidence or a Lean-checkable statement.

## Core Claim

P074-W01 supports the finite claim that a supplied-`lambda(N)`
cofactor-candidate gate can separate one P030-style accepted cofactor
certificate from one rejected P045 finite divisor candidate on named toy
RSA-style rows, with checked Lean examples and zero-mismatch CPU replay.

## Baseline

- P030 W01: supplied `phi(N)` and supplied `lambda(N)` plus explicit cofactor
  bridge into exact-D recovery for fixed toy rows.
- P045 W01: finite bare-lambda/cofactor catalogue with zero P030 replay
  mismatches, zero arithmetic mismatches, and zero promoted bare-lambda rows.
- P015 W03: exact-D endpoint certificate shape.

## Figure/Table/Theorem Plan

- Theorem/predicate artifact: `LambdaCofactorGate.lean` checks the finite
  candidate cofactor predicate over `N`, `lambda`, candidate `c`,
  `candidate_phi = lambda*c`, exact-D square/parity, and product side
  conditions for the two named rows.
- Fixture table: one accepted P030-style `valid_lambda_cofactor_65` row and one
  rejected P045 generated divisor candidate,
  `generated_001_small_divisor_candidate`.
- Boundary table: `replay_report.json` preserves reason codes for the accepted
  certified cofactor row and rejected finite divisor candidate with zero
  mismatches.

## Reviewer Risks

- Overclaim risk: this is not a public-`N` or bare-`lambda(N)` recovery route.
- Formalization risk: a useful Lean theorem may reduce to checked predicates
  and concrete examples rather than a reusable general divisor-set theorem.
- Source-data risk: if P045 fields are insufficient for exact replay, record the
  exact missing field and close rather than inventing hidden factor data.

## Next Thread To Tug

No open solver thread. The finite-gate target is complete; future work should
reopen P074 only for a new claim-bounded theorem target or replay gap, not for
paper packaging alone.
