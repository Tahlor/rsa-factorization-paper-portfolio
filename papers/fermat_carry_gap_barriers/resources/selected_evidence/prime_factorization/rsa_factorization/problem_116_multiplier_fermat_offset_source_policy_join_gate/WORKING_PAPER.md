# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Scope Note

P116 is an integration gate between two finite barrier artifacts. P105 keeps
supplied multiplier square-congruence transfer rows separate from exact
Fermat-offset rows; P111 keeps public endpoint policies separate from
supplied-window and factor-seeded endpoint policies. W01 should determine
whether a compact join table adds a paper-useful source-policy boundary without
claiming a new factoring method.

## W01 Source-Policy Matrix

The W01 linter validates the upstream P105 and P111 reports before joining. It
checks P105's required row counts and zero expected-outcome drift, checks P111's
45 policy specs, 405 generated endpoint variants, zero endpoint-source
mismatches, zero public strict-reduction flags, 36 supplied-window strict
reductions, and 90 factor-seeded rejections, then emits a 20-row source-class
matrix.

The matrix is not a row-level join. P105 multiplier rows and P111 endpoint
variants do not expose a shared row key, so W01 records
`row_level_join_not_available` and keeps the claim source-class bounded. Within
that boundary, the checked matrix records zero promotions of transfer-only
multiplier evidence, supplied-window endpoint evidence, or factor-seeded
endpoint evidence into public strict Fermat reductions.
