# Paper Plan

## Target Shape

Section potential: a cross-family endpoint evidence map. A non-specialist abstract can say multiple proposed factoring mechanisms fail for the same checkable reason: they retain source, recurrence, residue, or policy evidence but not the endpoint payload needed to compute a nontrivial factor.

## Core Claim

Finite local RSA-style semiprime endpoint-evidence artifacts can be summarized
under a common rule: source, recurrence, residue, policy, transfer, or mutation
evidence is not a factor endpoint unless the row retains the payload, endpoint
certificate, exact-square witness, or positive control needed to compute or
verify a nontrivial factor.

## Baseline

P208 W01 cross-family endpoint-evidence matrix: 42 rows across five baseline
families. W01 should refresh that matrix with P214 CFRAC endpoint-boundary
evidence, P216 factor-certificate mutation evidence, P217 approximate-phi
mutation evidence, and P219 multiplier payload-source mutation evidence.

## Figure/Table/Theorem Plan

- One compact triage table with one row per evidence family/source class:
  `family`, `source_row_count`, `denied_row_count`, `allowed_control_count`,
  `endpoint_payload_rule`, `mutation_guard_totals`, `blocker_reason`, and
  `unsupported_factor_claim`.
- One appendix JSON/CSV artifact preserving exact source row counts and
  per-source guard counters.
- No theorem is planned unless a later work order explicitly requests a Lean
  proof check.

## Reviewer Risks

- Overstating a summary matrix as a new factoring method. Mitigation: keep W01
  claim-bounded to completed local artifacts and deny endpoint promotion without
  retained payload.
- Conflating source-row counts with independent mathematical instances.
  Mitigation: report exact source counts and avoid deduplication claims unless a
  later packaging order proves an exact grouping rule.
- Treating positive controls as public discovery. Mitigation: keep
  `allowed_control_count` separate from endpoint promotion and public-discovery
  claims.

## Closure Note

P227 closed on 2026-05-23T06:24:02Z after W01 passed manager verification. The
28-row JSON/CSV matrix is suitable section-level endpoint-payload barrier
evidence. No additional solver work order is open because the remaining useful
step is paper prose/table packaging, not a new factorization artifact.
