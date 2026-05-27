# Paper Plan

## Target Shape

Section potential: factor-certificate source-union guard. A non-specialist abstract can say a certificate supports a factoring claim only when explicit public endpoint evidence or retained payload evidence is present; private controls, deleted payloads, and schema-denied rows are checked as non-evidence.

## Core Claim

Supported W01 claim: for the finite P216/P232/P246/P262 factor-certificate
mutation rows and P246/P236 schema buckets, the source-union endpoint guard
permits only explicit retained endpoint payload or positive local-control
evidence and denies private-only controls, deleted payloads, invalid mutations,
schema-denied rows, unsupported certificate claims, and public-discovery rows
without retained payload evidence.

## Baseline

P216 mutation suite; P224 endpoint-payload deletion vocabulary; P232 checked
Lean mutation guard; P236 cross-family endpoint schema core; P246 source-union
audit; P262 independent verifier.

## Figure/Table/Theorem Plan

- Table: P246/P262 row-label mapping into the P272 closed constructor vocabulary
  is emitted by W01.
- Theorem family: W01 proves negative constructor denial and positive coverage
  for positive local-control and retained endpoint-payload evidence.
- Appendix note: granularity boundary between P246 row-level records and P246/P236
  bucket-level schema-denial records.

## Reviewer Risks

- The result is an evidence-boundary formalization, not a factoring method.
- P246 and P262 may already be sufficient unless W01 adds genuinely reusable Lean
  theorem names over the source-union labels.
- Any schema-denied bucket-level theorem must not be presented as a row-level join
  unless the source artifact exposes deterministic row keys.

## Next Thread To Tug

Use W01 for paper integration, reviewer-risk reduction, or a compact appendix
table. Do not broaden the claim into factor recovery or certificate discovery.
