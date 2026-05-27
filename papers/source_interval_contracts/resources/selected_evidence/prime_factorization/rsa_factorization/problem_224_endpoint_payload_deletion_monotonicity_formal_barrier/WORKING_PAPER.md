# Working Paper

## Endpoint-Evidence Deletion Barrier

W01 provides finite evidence for an endpoint-evidence deletion barrier over the
named local predecessor artifacts P198/P204/P205/P214/P216/P217/P219. The
artifact emits 752 rows or source-provided buckets; the 23 P205 buckets
represent 4,890 source records, so the replay covers 5,619 predecessor source
records in total.

The checker separates retained endpoint evidence from deleted payload,
private-seeded-only, transfer-only, source-policy-only, provenance-only,
branch-only, unsupported, malformed/drifted, and unjoined fail-closed
bookkeeping. Its self-test records zero invented joins and zero unsupported
endpoint promotions. The associated Std-only Lean file defines
`EndpointSupported` over the closed P224 constructor vocabulary and proves that
the denied singleton constructors do not support the endpoint predicate; it also
proves the general denial theorem when no retained endpoint constructor is
present.

This is not a practical RSA break and does not recover factors. The claim is
limited to finite replay behavior over the named predecessor reports.

Manager review on 2026-05-23T06:17:00Z closed the route as goal achieved. The
paper value is a compact section or appendix barrier; broader source-row schema
mechanization is outside this P224 result.
