# Paper Plan

## Target Shape

A compact boundary table for lambda side information: certified cofactor records factor through exact-D, while bare lambda requires an extra justified cofactor source.

## Core Claim

Working target, not yet promoted: for supplied `lambda(N)` records on
RSA-style semiprimes, the missing cofactor `c = phi/lambda` is an independent
certificate field for P030-style recovery; bare `lambda(N)` should be presented
through an ambiguity/boundary catalogue unless W01 shows the route is exhausted.

## Baseline

P030 W01 supplied-`phi` and lambda-with-cofactor bridge certificate, plus P015
exact-D recovery. P030 W01 is the baseline accepted/rejected certificate
validator to replay before adding generated toy semiprimes.

## Figure/Table/Theorem Plan

- Table 1: four P030 W01 fixture dispositions replayed under the P045
  catalogue schema. P045-W01 now supplies this with zero replay mismatches.
- Table 2: generated toy odd-semiprime rows summarizing `N`, `lambda(N)`, true
  `c = phi/lambda`, accepted/rejected candidate counts, and reason-code totals.
  P045-W01 now supplies 120 generated semiprimes and 600 generated candidate
  rows with zero arithmetic mismatches.
- Boundary note: certified cofactor rows factor through P030; bare `lambda(N)`
  rows do not support an RSA break or factor recovery claim without an added
  cofactor source.

## Reviewer Risks

- The route may be only P030 restated in catalogue form; close after W01 if no
  distinct ambiguity table remains.
- Finite toy examples are evidence for certificate-boundary accounting, not
  asymptotic factorization or practical RSA recovery.
- Do not blur supplied `lambda(N)` side information with public-`N` leakage.

## Closure Note

Problem_45 is closed after P045-W01. The compact paper contribution is limited
to the finite boundary table already recorded: accepted lambda rows remain
exactly P030-style supplied-cofactor certificates, and no bare-lambda row is
promoted. Do not create a paper-polishing-only worker task unless a future
researcher candidate supplies a materially new RSA-specific claim.
