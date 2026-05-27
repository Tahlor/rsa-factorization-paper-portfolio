# Paper Plan

## Target Shape

Appendix potential: a CFRAC positive-constructor absence audit. A non-specialist abstract can say existing CFRAC rows verify useful certificate and recurrence contracts, but none of the retained public rows currently contains all fields needed to claim a factorization endpoint.

## Core Claim

Supported by W01: over named local CFRAC predecessor reports P120/P136/P143/P155,
no retained row instantiates every prerequisite of the P155 positive public
endpoint constructor. The only P155 positive constructor remains synthetic, and
the audit reports it separately from retained predecessor rows.

## Baseline

P120 source-contract labels, P136 endpoint-payload permission rows, P143
recurrence-field permission rows, and P155 public endpoint constructor/permission
kernel.

## Figure/Table/Theorem Plan

- Table: retained-row prerequisite matrix with columns for supplied certificate,
  denominator-free aggregate, recurrence-field readiness, endpoint payload,
  source obligations, clean provenance, certificate boundary, and positive
  constructor verdict.
- Guard counter block: silent drops, unjoined rows, inherited drift, missing
  payload promoted, missing obligations promoted, recurrence-not-ready promoted,
  synthetic rows misreported as retained, and retained rows accepted.
- Optional proof note: closed finite predicate vocabulary for the positive
  constructor absence statement. Lean is not required unless the worker chooses a
  compact Std-only check.

## Reviewer Risks

- Join-key fragility across predecessor reports can make absence evidence weaker
  than a direct row-level replay; W01 must emit explicit unjoined rows instead of
  silent drops.
- P155 already has a synthetic positive constructor, so the paper claim must say
  "no retained predecessor row" rather than "no positive constructor exists."
- Endpoint payload in P136 and recurrence readiness in P143 are separate layers;
  W01 must not infer their conjunction unless the same retained row identity or
  documented predecessor reference supports it.

## Closeout

Manager review closed P185 as section/appendix barrier evidence. W01 found zero
retained positive rows and zero silent drops; three P143 P108-layer row IDs are
explicit `unjoined_fail_closed` rows rather than silent exclusions. No solver
follow-up is open.
