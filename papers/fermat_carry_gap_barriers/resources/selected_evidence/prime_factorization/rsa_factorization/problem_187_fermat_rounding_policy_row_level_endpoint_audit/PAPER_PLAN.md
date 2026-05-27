# Paper Plan

## Target Shape

Appendix potential: a Fermat rounding-policy audit. A non-specialist abstract can say endpoint choices and rounding policies can change how a close-prime search is described, but they do not create a factor unless the exact first Fermat square or a retained factor payload is present.

## Core Claim

W01 supports a bounded appendix claim: over the named P111/P174/P179 finite
local artifacts, endpoint permission is retained only for rows carrying exact
Fermat first-success evidence, exact square witness evidence, or retained factor
payload evidence; public-window-only, rounding-policy-only, balance-only,
source-only, residue-density-only, unsupported, and unjoined aggregate rows are
non-endpoints or fail-closed.

## Baseline

P111 Fermat rounding endpoint-policy linter, P174 Fermat endpoint normal-form
Lean bridge, and P179 square-gap balance/source endpoint regression.

## Figure/Table/Theorem Plan

W01 should emit a compact row-level audit table with one row per P111 rounding
variant, retained P174 row or explicitly aggregate-marked unit, and retained
P179 source/balance/residue unit. The table must include row id, source path,
evidence family, final endpoint label, reason codes, inherited drift counters,
and factor/first-success payload status.

## Reviewer Risks

- P174 already proves the aggregate P111 denial; W01 must add row-level clarity
  rather than restating the aggregate.
- P111 exposes variant identities, but P179 contains aggregate-only units; W01
  must mark aggregate rows explicitly and fail closed rather than inventing
  joins.
- No claim may imply public close-prime detection, new Fermat speedup, or
  practical RSA breakage.

## Closure Verification

W02 independently checked the W01 normalized report, compact audit table,
manifest digests, and predecessor JSON count assumptions without importing the
W01 replay script. It passed with no digest, coverage, promotion, or table
summary drift. P187 is closed as appendix evidence. Do not add another search
route.
