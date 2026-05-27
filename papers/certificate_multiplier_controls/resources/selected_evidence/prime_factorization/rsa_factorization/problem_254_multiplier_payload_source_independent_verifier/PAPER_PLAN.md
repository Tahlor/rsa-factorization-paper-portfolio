# Paper Plan

## Target Shape

Appendix potential: independent verifier for multiplier payload/source controls. A non-specialist abstract can say multiplier-transfer bookkeeping and source policy do not factor an RSA modulus; the verifier checks that only exact-square or retained endpoint-certificate payload evidence can support a claim.

## Core Claim

W01 supports a finite source-independent verifier claim: the verifier
recomputes the P219/P241 multiplier payload/source guard counts from saved
JSON/CSV artifacts and finds no row drift, unmapped labels, unsupported
multiplier promotions, or endpoint promotion without retained endpoint support.

## Baseline

P219 payload/source mutation suite and P241 multiplier payload/source Lean guard:
160 P219 rows, eight mutation families with 20 rows each, P241 permission counts
`deny_payload_or_certificate_missing=60`, `deny_source_policy_only=30`,
`deny_transfer_source_only=40`, and
`deny_unsupported_multiplier_claim=30`.

## Figure/Table/Theorem Plan

Appendix table: verifier input paths and SHA256 digests; P219 mutation-family
counts; P241 permission counts; guard counters for inherited drift, unmapped
labels, endpoint promotions without retained endpoint support, and unsupported
multiplier claim promotions.

## Reviewer Risks

Main risk is circularity: this problem is only useful if W01 parses the P219 and
P241 source report/table files directly and does not import the original worker
implementations. A second risk is overclaiming; the paper use is a finite
bookkeeping barrier, not multiplier discovery or RSA factor recovery.

## Next Thread To Tug

Closed after manager review. The W01 report and summary table are sufficient as
appendix/footnote evidence; any remaining work is manuscript integration, not a
new Problem 254 solver thread.
