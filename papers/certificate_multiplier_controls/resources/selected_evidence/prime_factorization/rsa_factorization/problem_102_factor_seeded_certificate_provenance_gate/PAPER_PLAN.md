# Paper Plan

## Target Shape

Short note potential: Provide a fail-closed provenance classifier for proof-carrying factor certificates and factor-seeded controls. For a non-specialist, the paper would explain that checking a supplied divisor is valuable verification evidence but does not by itself show a mechanism for discovering factors.

## Core Claim

W01 evidence supports the bounded claim that a deterministic finite linter can
separate supplied-factor verification rows, independent endpoint certificate
rows, and explicit side-information certificate rows from public/discovery
evidence across the named P090, P091, P011, and P030 fixtures without changing
the upstream accept/reject expectations.

## Baseline

- P090 source labels for close-prime controls, especially five
  `factor_seeded` controls rejected from supported claims.
- P091 payload normal form and validation report over ten supplied
  factor-certificate rows with zero expected-outcome mismatches.
- P011 proof-carrying certificate JSON fixtures for direct-product and
  square-congruence factor certificates.
- P030 phi/lambda bridge fixtures for supplied exact-D factor endpoints.

## Figure/Table/Theorem Plan

- Table: W01 row family, row id, upstream outcome, retained factor-bearing fields,
  provenance label, reason code, and whether the row may support discovery
  evidence.
- Table: W01 guard totals for factor-bearing rows, verification-only rows,
  independent endpoint rows, explicit side-information rows, public-search
  evidence rows, and discovery-label violations.
- Optional proof note only if W01 naturally isolates a small predicate; no Lean
  proof check is required for the first linter.

## Reviewer Risks

- A validator that merely repeats P091 arithmetic checks would not be new; W01
  must add retained-field provenance reason codes.
- P090 factor-seeded controls are already rejected by P090; P102 must show the
  cross-artifact provenance rule rather than restating the close-prime result.
- No claim may imply factor discovery, hidden leakage detection, or an RSA break
  from rows that already contain `p`, `q`, a divisor, a cofactor, or a
  factor-derived endpoint.

## Next Thread To Tug

W02 completed the paper-facing provenance table and guard-total summary from
`provenance_linter_report.json`. Manager review on 2026-05-22 closed the route:
the finite package is enough for a short-note section or appendix table. Do not
add a source-family fixture inside P102 unless the problem is explicitly
reopened with a narrower new motivation.
