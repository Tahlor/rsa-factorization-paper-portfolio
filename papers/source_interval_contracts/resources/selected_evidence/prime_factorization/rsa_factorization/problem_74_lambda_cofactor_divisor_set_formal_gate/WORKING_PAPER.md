# Working Paper

## Scope

P074 studies a narrow certificate boundary for RSA-style toy semiprimes when
`lambda(N)` and a candidate cofactor record are explicitly supplied. The target
is a finite predicate/formal gate over named rows, not a method for deriving
`lambda(N)`, the cofactor, or the factors from public `N`.

## Current Evidence

P074-W01 provides local checked evidence:

- `LambdaCofactorGate.lean` checks concrete finite supplied-candidate gate
  examples for `p030_replay_valid_lambda_cofactor_65` and
  `generated_001_small_divisor_candidate`.
- `replay_report.json` covers exactly those two P045 rows with zero
  observed-vs-catalogue mismatches and no missing source-field blockers.

This evidence separates one accepted supplied true-cofactor certificate from
one rejected finite divisor candidate whose recomputed discriminant is not a
square.

## Manager Closure

P074 is closed after W01. The finite supplied-lambda/cofactor-candidate gate
met the problem success metric, and the remaining work is presentation rather
than a new RSA-factorization-specific solver task. No bare-lambda, public-N, or
large-N recovery route is opened from this evidence.

## Draft Claim Boundary

Any future claim must name the checked Lean theorem or CPU replay artifact and
must stay within supplied candidate-cofactor records for finite toy rows. Bare
`lambda(N)`, ordinary RSA leakage, private-key recovery, practical RSA breaks,
Coppersmith/lattice speedups, and large-`N` behavior are out of scope.
