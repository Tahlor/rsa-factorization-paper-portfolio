# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Work-In-Progress Scope Note

P152 is not a new factoring method. It is a proposed bridge from the existing
P126/P129 finite source-policy tables to a small Lean-checkable permission rule:
public shortcut permission should fail closed for fixed predicates, adaptive
transcripts, supplied balance/ratio or phi rows, endpoint-only policy rows, and
unsupported public Fermat labels unless a retained close-prime first-success
endpoint constructor is present.

W01 now emits a row-conserving fixture and checked Lean file, so the following
bounded statement is supported by `CLAIMS.yaml`.

## Supported Source-Policy Bridge

The P152 replay fixture normalizes exactly 720 retained P126 rows and 469
retained P129 rows or aggregates into a closed constructor vocabulary without
cross-report deduplication. The combined fixture has 1189 rows: 15
`close_prime_first_success` rows are marked public-shortcut permitted and 1174
rows are fail-closed. The local Lean theorem defines the same constructor
vocabulary and checks that permission holds iff the constructor is
`closePrimeFirstSuccess`.

This is a finite source-policy statement only. It does not claim factor
recovery, public balance or phi leakage, a public-N Fermat shortcut, a
close-prime detector, asymptotic speedup, or practical RSA breakage.

## Manager Disposition

P152 is closed as section-level source-policy bridge material. The completed
artifact is useful for paper packaging because it converts retained P126/P129
policy labels into a row-conserving fixture plus a checked fail-closed Lean
permission theorem. No further P152 solver order is justified without a new,
distinct RSA-factorization source-policy question.
