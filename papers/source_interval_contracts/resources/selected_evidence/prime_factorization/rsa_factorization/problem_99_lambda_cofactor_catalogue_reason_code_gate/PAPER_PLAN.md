# Paper Plan

## Target Shape

Short note potential: Normalize bare-lambda and lambda-with-cofactor rows into explicit accept/reject reason codes. The triage abstract can state that lambda-based certificates need explicit cofactor or phi consistency fields, otherwise they remain ambiguity catalogues rather than factor-recovery evidence.

## Core Claim

Checked claim: a deterministic finite catalogue normalizes P045's generated
lambda/cofactor rows and P030/P074/P088 controls into explicit accept/reject
reason codes. Accepted rows require supplied phi or supplied lambda plus
cofactor consistency and exact-D factor checks; bare-lambda or inconsistent
rows reject before any factor-recovery claim.

## Baseline

P030 supplies the phi/lambda bridge fixtures, P045 supplies the 600-row
bare-lambda/cofactor catalogue plus P030 replays, P074 supplies a two-row
lambda/cofactor divisor-set replay, and P088 supplies the six-row dual-source
consistency slice. P099 must add value by covering the broader catalogue under a
single normal form, not by restating P088.

## Figure/Table/Theorem Plan

- Table: normalized reason-code counts by source class and row type, supported
  by `reason_code_report.json`.
- Table: selected control rows from P030/P074/P088 and their P099 reason codes.
- Predicate: finite accepted/rejected-row predicate in `P099ReasonCodeGate.lean`
  requiring explicit supplied phi or lambda/cofactor consistency plus exact-D
  checks for representative rows.

## Reviewer Risks

- Risk: P099 is merely a repackaging of P045/P088. Mitigation: require full
  P045 generated-row coverage, explicit controls, zero replay mismatches, and a
  rerunnable verifier before adding claims.
- Risk: reason codes blur accepted exact-D recovery with supplied side
  conditions. Mitigation: accepted rows must record their source fields and
  exclude public-N, bare-lambda, private-key, and practical RSA-break claims.

## Closure

P099 is closed after W01. Use this as an appendix/footnote supplied-certificate
boundary unless a future route proposes a new theorem or replay gap beyond the
finite reason-code catalogue.
