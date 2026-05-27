# Working Paper

## Source-Union Audit Result

The W01 checker provides finite source-union audit evidence over the named local
P216/P224/P227/P232/P236 artifacts. It reconciles the 42 P216 mutation IDs with
the P232 row-level verdict table and preserves the verdict counts: 3
`public_discovery`, 3 `rejected_endpoint_payload_missing`, 6
`rejected_private_seeded_only`, 27 `rejected_schema_invalid`, and 3
`rejected_unsupported_public_claim`.

At bucket granularity, P227 and P236 reconcile the same five P216 verdict
classes with zero represented-count drift. The 3 `public_discovery` rows are
local positive controls mapped to `endpoint_payload_present` /
`schema_supported`; the other 39 represented rows are `schema_denied`. The audit
does not infer row-level joins for P227/P236 aggregate buckets.

P224 is compatible for P216 source-count and endpoint-payload deletion
vocabulary checks: it exposes 42 deterministic P216 `mut_*` row keys representing
42 source records, with zero invented joins and zero unsupported endpoint
promotions.

Claim boundary: this is finite local audit evidence only, not a new
factorization method, factor discovery result, relation generator, asymptotic
improvement, or practical RSA break.

## Manager Closure Note

The route closes as appendix material. The useful paper content is the W01
table/report plus the granularity warning: P216/P232 are row-level mutation
evidence, P224 exposes compatible P216 row keys for payload-deletion vocabulary,
and P227/P236 are bucket-level schema evidence only.
