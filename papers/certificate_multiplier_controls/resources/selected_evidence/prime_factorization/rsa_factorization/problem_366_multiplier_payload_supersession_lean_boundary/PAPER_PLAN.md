# Paper Plan

## Target Shape

Appendix/footnote material: multiplier payload/source supersession Lean
boundary. It tells readers that multiplier-shaped rows were checked for
certificate coverage and verifier agreement, and that superseded or
transfer-only rows do not support factorization claims.

## Core Claim

Supported by W01 as claim `P366-C01`: over the named local P300/P241/P254/P224
multiplier payload/source artifacts, P300's fully superseded rows, transfer-only
rows, payload-deleted rows, source-policy-only rows, and unsupported multiplier
claim rows do not provide endpoint or factor evidence unless retained endpoint
payload, exact-square/certificate, direct divisibility, or certificate-retention
support is present. Retained positive controls and out-of-scope summary rows are
not promoted as new factor evidence.

## Baseline

P300 multiplier payload/source supersession audit, P241 multiplier
payload/source Lean guard, P254 independent verifier, and P224 endpoint payload
deletion monotonicity Lean boundary.

## Figure/Table/Theorem Plan

- Table: exactly the 20 P300/P241 mapping rows with source, row class, label,
  row count, P300 gap status, P254 verifier status, and promotion-permission
  verdict. W01 emits this table at
  `workstreams/P366-W01-multiplier-supersession-lean-boundary/p366_multiplier_supersession_table.csv`.
- Theorem: a Std-only finite Lean predicate over P300 row status and support
  constructors, with denials for fully superseded rows lacking retained endpoint
  support and examples for transfer-only, payload-deleted, source-policy-only,
  and unsupported multiplier labels. W01 checks this at
  `workstreams/P366-W01-multiplier-supersession-lean-boundary/p366_multiplier_supersession_boundary.lean`.
- Appendix note: all claims are finite and local to named artifacts; no
  multiplier search, factor recovery, or practical RSA break is asserted.

## Reviewer Risks

- Duplication risk with P241/P224/P300: W01 must make the distinct contribution
  explicit as a P300-level boundary rather than re-proving predecessor guards.
- Count drift risk: the worker must fail closed on any row-count, status,
  digest, or source-path drift.
- Overclaim risk: retained positive controls and out-of-scope summary rows must
  not be described as new factor evidence.

## Closure

Closed by manager review 2026-05-24T02:22:48Z. W01 supplies the intended table,
Lean boundary, manifest, and supported claim `P366-C01`; no successor thread is
open inside this problem.
