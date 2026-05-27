# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Scope Note

The planned contribution is a certificate endpoint for supplied multi-relation
dependencies in RSA-style semiprime factoring workflows. Existing artifacts
already cover single square-congruence gcd certificates and relation-yield
gates; this problem is only justified if W01 records an additional checked
dependency shape rather than restating the aggregate P011 theorem.

## W01 Two-Relation Endpoint

The first checked artifact is a two-row certificate kernel. A relation row is
represented as `x_i^2 = y_i (mod N)`. For two supplied rows, the Lean file proves
that if `aggregateX = x1*x2` and `aggregateY^2 = y1*y2 (mod N)`, then the rows
derive the aggregate square congruence `aggregateX^2 = aggregateY^2 (mod N)`.
That derived congruence is passed to P011-style plus/minus gcd endpoints.

This supports only verification of supplied two-row dependencies. It does not
generate relation rows, prove an arbitrary finite-list dependency theorem, or
claim a factoring speed-up.

## Manager Closure Note

The 2026-05-22T03:52:50Z manager audit closed P023 after re-running the W01 Lean
check, CPU fixture self-test, JSON syntax checks, forbidden-token search, and
manifest digest check. The retained contribution is the compact two-relation
certificate endpoint. A finite-list theorem is not claimed in this draft.
