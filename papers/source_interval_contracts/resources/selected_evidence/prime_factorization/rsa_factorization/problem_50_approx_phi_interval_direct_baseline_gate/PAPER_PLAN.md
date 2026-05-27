# Paper Plan

## Target Shape

A finite side-information table showing when approximate phi intervals are only direct enumeration and when exact rows recover factors.

Status: closed as paper-ready boundary evidence for the supplied-interval model.

## Core Claim

First artifact supported, bounded claim: for explicitly supplied approximate
`phi(N)` intervals in the P050-W01 generated catalogue, the induced `s=p+q`
interval can be checked by finite discriminant-square candidates and compared
row-by-row with direct factor-interval enumeration. The catalogue has zero
generated interval-arithmetic mismatches and 22 generated rows clearing the
predeclared 10x direct-baseline metric. No ordinary public-`N` leakage is
claimed.

## Baseline

Direct factor-interval enumeration induced by the same supplied
`phi_hat +/- E` record. Reference context: P030 exact supplied-phi bridge, P015
exact-discriminant recovery, and P019 direct interval-enumeration accounting.

## Figure/Table/Theorem Plan

- Table 1: exact P030 phi fixture import and exact-phi acceptance/rejection
  disposition.
- Table 2: at least 120 generated approximate-phi rows with `phi_hat`, `E`,
  induced `s` interval, discriminant candidate count, direct p-interval count,
  recovered-factor status, interval-arithmetic mismatch count, and 10x gate
  status.
- Possible theorem note only after the catalogue isolates a precise finite
  certificate boundary; otherwise present as a direct-enumeration barrier.

## Reviewer Risks

- The side information is explicitly supplied; the work must not imply ordinary
  RSA moduli leak approximate phi.
- A faster `s`-candidate loop is only meaningful when compared against the
  same-row direct p-interval baseline.
- Exact-phi rows recover factors only under the P030/P015 certificate
  conditions; approximate rows are finite searches, not proof of practical
  RSA breakage.

## Integrated Boundary

`P050-W02-supplied-phi-interval-certificate-note` is the theorem/proposition
boundary for explicitly supplied approximate `phi(N)` intervals. The empirical
proposition is finite and tied to the W01 JSON rows and the direct `p`
baseline. No new P050 work order is open.
