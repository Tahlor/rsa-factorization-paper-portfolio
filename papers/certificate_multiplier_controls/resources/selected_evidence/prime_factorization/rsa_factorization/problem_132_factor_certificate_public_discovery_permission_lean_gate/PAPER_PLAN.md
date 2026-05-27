# Paper Plan

## Target Shape

Section potential: a plain-English certificate ladder showing that a certificate can prove a supplied factor is correct without proving how it was found. This is useful for publication triage because it keeps proof-carrying artifacts valuable while preventing overclaims.

## Core Claim

A certificate can verify a supplied factor without licensing a
public-discovery claim. P132's proposed contribution is the Lean-checkable
permission predicate for that boundary, not a new factor-discovery method.

## Baseline

P011 supplies proof-carrying factor-certificate fixtures, P091 normalizes
shared-factor payloads, P102 separates factor-seeded provenance from discovery
evidence, and P115 gives the finite CPU source-family public-discovery
contract. P132 must add a formal permission gate rather than duplicate the P115
linter.

## Figure/Table/Theorem Plan

- Table: W01 joined P011/P091/P102/P115 rows with expected permission outcomes
  and drift/duplicate-source guards: 213 retained rows, zero drift, zero joined
  mismatches, and two retained public-discovery endpoint rows.
- Lean: W01 checked a finite permission predicate and fixture theorems showing
  that `PublicDiscoveryPermission` requires upstream acceptance, a
  public-candidate payload shape, and retained public-discovery provenance.
  Checked theorem names in `CLAIMS.yaml` show that
  `factor_seeded_verification_only`, verification-only accepted certificates,
  and malformed/rejected certificates do not imply public-discovery permission.
- Claim boundary note: accepted rows prove verification or endpoint permission
  only for retained toy RSA-style certificate rows.

## Reviewer Risks

- P115 may already be sufficient as a CPU intake rule, so P132 must justify its
  formal value by checked Lean predicates or record a duplicate-route closure.
- No artifact may infer how a supplied factor was discovered unless the retained
  row explicitly carries public-discovery provenance.
- Direct product/divisor payloads are public-discovery evidence only under an
  explicit public-discovery provenance label; P011/P091 verification-only rows
  must remain rejected for public-discovery status.

## Next Thread To Tug

None inside P132. The section/appendix artifact is complete; an optional paper
engineering step could bridge generated row encodings more tightly to the Lean
vocabulary, but that is not required by the P132 success metric.
