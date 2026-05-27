# Paper Plan

## Target Shape

Section-ready lattice/CVP evidence-boundary theorem and table. The
non-specialist abstract can say aggregate relation evidence may support an
audit, but it does not prove a factor unless replay fields and a nontrivial
endpoint payload are both present.

## Core Claim

Supported finite claim after W01: over the finite P124 verdict vocabulary,
`aggregate_only_no_endpoint`, `retained_rank_threshold_replay`,
`endpoint_payload_without_lattice_replay`, and
`unsupported_lattice_factor_claim` do not permit factor-certificate status under
the P142 permission predicate. `replayable_dependency_endpoint` is represented
as the only positive endpoint-permission label, but only as a finite retained-row
permission predicate, not as an arithmetic factorization theorem.

## Baseline

P035 adapted P003 rows, P036 rank-threshold replay, P094 retained-field
completeness, P110 relation/payload join, P113 retention-failure certificate,
and P124 endpoint-boundary linter.

## Figure/Table/Theorem Plan

- Table: complete in
  `workstreams/P142-W01-replay-field-obligation-lean-gate/replay_field_obligation_summary.csv`.
- Theorem: complete in
  `workstreams/P142-W01-replay-field-obligation-lean-gate/replay_field_obligation_gate.lean`.
- Appendix evidence: P124 input SHA256s, verdict counts, zero inherited drift,
  and zero boundary guard failures.

## Reviewer Risks

- The result is finite and source-artifact-bound; it must not be framed as a
  general impossibility theorem for lattice/CVP factoring.
- The positive label is permission-only. It is not a claim that any retained row
  factors a named RSA modulus beyond the source artifact's finite endpoint
  payload semantics.
- If the worker cannot replay P124 row coverage and verdict counts exactly, the
  route must fail closed.

## Closure Packaging

Use the W01 table and theorem in a paper section with the claim boundary copied
from `CLAIMS.yaml` and `RESULT.md`. No additional P142 solver order is needed
unless future source artifacts change the finite P124 vocabulary.
