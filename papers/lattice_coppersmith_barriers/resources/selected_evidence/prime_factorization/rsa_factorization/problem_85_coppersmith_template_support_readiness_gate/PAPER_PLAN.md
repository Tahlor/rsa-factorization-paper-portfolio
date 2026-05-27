# Paper Plan

## Target Shape

Publishable as a reusable Coppersmith-intake barrier if it gives exact rejection reasons before any lattice experiment.

## Core Claim

Supported for P085-W01: a CPU-local readiness gate joins P024 source
classifications, P057 support/sumset and direct-baseline decisions, and P079
formal-coverage flags into one finite verdict table for named RSA
Coppersmith-style template rows.

## Baseline

Baseline inputs are P024-W01 template source audit, P057-W01 sumset
monomial-budget audit, P079-W01 support/sumset lower-bound replay/formal gate,
and P020 source-independence normal form. The comparison baseline is direct
source/accounting rejection before lattice work, not lattice reduction.

## Figure/Table/Theorem Plan

- Table: all P057 rows with P024 membership where applicable, P079 coverage
  where applicable, source class, support size, `|S+S|`, `|S+S+S|`, direct
  baseline, readiness verdict, and fixed reason codes.
- Figure: optional reason-code flow from source gate to support gate to
  direct-baseline gate.
- Theorem: none planned for P085-W01; P079's checked Lean finite support gate
  is inherited evidence only.

## Reviewer Risks

- Joining prior artifacts can become a prose summary if the worker does not
  emit machine-checkable row-level verdicts.
- P079 covers only 7 selected P057 rows; uncovered rows must be labeled as
  missing formal coverage, not silently treated as proved.
- Declared-source controls are not ordinary RSA leakage and should not be
  promoted to lattice follow-up unless the same-source direct baseline is
  beaten.

## Closure

P085 is closed as a reusable intake-gate artifact. The paper contribution is
the finite joined verdict table and reason-code flow. There is no P085 follow-up
unless a future problem supplies a new row that passes the same gate without
reusing public rewrites, redundant leakage, or direct-baseline-dominated input.
