# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Scope Note

Problem 84 is a bridge-gate problem, not a new relation-generation problem. Its
paper value depends on producing a single replayable path from the P072
denominator-free CFRAC aggregate fixture to P082-style endpoint classification.
The target rows are finite toy RSA-style semiprime supplied certificates over
`N=2386591561`; no larger semiprime, asymptotic, smoothness-yield, GNFS, or
practical RSA-break claim is in scope.

## W01 Bridge Evidence

P084-W01 supplies a two-row bridge table from the P072 denominator-free CFRAC
fixtures to P082-style endpoint reason codes. The accepted row
`w04_compact_repair_32-0_factor_recovery_sample_0` has observed
`x^2 mod N = y^2 mod N = 489482672`, minus gcd `47609`, plus gcd `50129`,
selected branch `minus`, and reason `selected_branch_nontrivial_factor`. The
paired malformed row `w03_original_malformed_32-0_factor_recovery_sample_0` is
rejected before endpoint classification as `SQUARE_CONGRUENCE_MISMATCH`. The
machine-readable report records zero expected-vs-observed mismatches.

The accompanying standalone Lean file checks the finite theorem
`p084_w01_denominator_free_minus_nontrivial_endpoint` for the accepted P072
endpoint. This is a finite supplied-certificate theorem, not a general CFRAC
generation theorem.

## W02 Appendix Package

P084-W02 packages the W01 evidence as a compact appendix note and a
machine-readable table. The table is derived directly from the W01 report and
verified by
`workstreams/P084-W02-denominator-endpoint-appendix-package/verify_p084_w02_appendix_table.py`.
The verifier checks that the W01 report is present, valid JSON, contains exactly
two rows, has zero mismatches, and agrees with every table field.

No new Lean theorem is added in W02. The import-composition decision records
that a W02 cross-problem import would only duplicate W01's standalone finite
fixture theorem and would not add a distinct bridge theorem.

## Closure Note

Manager review 2026-05-22T13:00:35Z closes P084 as a bounded appendix package.
The durable claim remains finite and supplied-certificate scoped: two named
toy RSA-style CFRAC rows over `N=2386591561`, one accepted denominator-free
endpoint and one malformed row rejected before endpoint classification, plus
the W01 finite Lean theorem names. No follow-up is opened because it would
duplicate the checked bridge or leave the stated scope.
