# Paper Plan

## Target Shape

Appendix potential: a witness-payload checklist for Coppersmith intake. For non-specialists, the abstract can say that support-shape and source labels are useful screens, but a row is not a small-root factorization route unless it carries an explicit witness and endpoint certificate.

## Core Claim

W01 supports a bounded finite-row claim: for the named P085/P097/P079
Coppersmith-readiness rows, the witness-payload gate classifies all 26 retained
rows as not root-recovery-ready because none carries both an explicit
root-witness source and endpoint certificate. This is a readiness-barrier claim,
not a Coppersmith recovery claim.

## Baseline

P085 W01 readiness linter, P097 W01 positive-control fixture gate, P079 W01
support/sumset replay, and P091 payload normal form.

## Figure/Table/Theorem Plan

- Table: required witness-payload fields by input source family.
- Table: row-level P085/P097/P079 verdicts after the payload gate.
- Appendix note: W01 reports 26 `reject_missing_witness_payload` rows and zero
  `root_recovery_ready` rows.
- Appendix note: inherited P079 Lean theorem names are coverage metadata only
  unless a later work order explicitly requests a Lean check.

## Reviewer Risks

- A linter that only repeats P097 verdicts is not a new contribution; W01 must
  expose an additional root-witness or endpoint-certificate boundary.
- Do not describe any row as a Coppersmith route unless the report carries the
  required witness payload and non-dominated direct-baseline comparison.
- No claim should mention practical RSA breakage, ordinary public-N leakage,
  LLL/BKZ performance, or GNFS relevance.

## Closure Note

Manager closure 2026-05-22T22:31:37Z triaged W01 as a bounded barrier appendix
result. Only a future, separate problem with a concrete root-witness source or
endpoint-certificate fixture should reopen this line.
