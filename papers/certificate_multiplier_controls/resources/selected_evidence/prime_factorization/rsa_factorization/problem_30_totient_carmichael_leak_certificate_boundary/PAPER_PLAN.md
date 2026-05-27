# Paper Plan

## Target Shape

A formal certificate boundary that separates catastrophic explicit leaks from unsupported RSA factorization claims.

## Core Claim

Supported W01 claim: explicitly supplied `phi(N)` for a fixed RSA semiprime
certificate gives the exact sum candidate `s = N - phi + 1`; with
`D = s^2 - 4N`, nonnegative discriminant, square witness, parity, and recovered
half side conditions, the Lean certificate derives factors whose product is
`N`.

Supported W01 lambda boundary: a `lambda(N)` record is accepted only when the
certificate also supplies the cofactor `c` needed to reconstruct
`phi = lambda * c`; bare `lambda(N)` recovery is not a claim for this paper.

## Baseline

P010 exact-leak semantics; P015 exact-D Lean recovery; P011 supplied factor
certificate kernel.

## Figure/Table/Theorem Plan

- Theorem 1: supplied `phi(N)` bridge to exact-D recovery for fixed `N`
  (`P030.phi_bridge_exact_d_recovers_product`).
- Theorem 2: lambda-with-cofactor reduces to the phi bridge
  (`P030.lambda_cofactor_bridge_exact_d_recovers_product`).
- Certificate schema table: valid phi record, valid lambda-with-cofactor record,
  invalid non-square discriminant, invalid factor-side-condition record.

## Reviewer Risks

- Overclaiming ordinary RSA leakage. Mitigation: every theorem and fixture must
  require an explicitly supplied leak or certificate field.
- Duplicating P015. Mitigation: P30 must contribute the phi/lambda bridge and
  cite P015 only as the exact-D endpoint.
- Lambda ambiguity. Mitigation: keep bare `lambda(N)` out of scope unless W01
  proves a compact theorem; otherwise record it as a boundary.

## Next Thread To Tug

W02 has integrated W01 into the working paper with theorem names, the compact
fixture table, and a reviewer-risk note that bare `lambda(N)` is outside the
checked claim unless a later order supplies new certificate hypotheses.

W02 is not a new proof route. It should not add leak models, side-channel
assumptions, private-key recovery, Coppersmith/lattice claims, GNFS relevance,
or practical RSA-break language.

Manager closure 2026-05-22T04:36:45Z: close P30 as a completed paper-ready
certificate boundary artifact. Any future reopening must provide a distinct
claim-bounded certificate theorem; paper polish, bare-lambda recovery, ordinary
RSA leakage, side-channel assumptions, private-key recovery,
Coppersmith/lattice claims, GNFS relevance, or practical RSA-break language are
not supported follow-ups.
