# Working Paper

## Appendix Note: P403 Theorem Mutation Fail-Closed Matrix

P412-W01 tests a finite negative-control boundary over the fixed 101-row P403
positive-control theorem/citation index. The checker first validates the P403
report, CSV, and Lean-check status, including `row_count=101`,
`finite_positive_control_endpoint_or_factor_counts=14`,
`rows_with_direct_or_source_labels=76`, `rows_missing_explicit_labels=25`, zero
unsupported endpoint/factor promotions, zero inferred cross-family identities,
and no duplicate citation keys, row drops, or silent row additions.

The W01 mutation matrix then applies four deterministic corruptions to every
P403 row: theorem-label deletion, source-problem swap, duplicate citation-key
injection, and attachment-status flip. All 404 mutated cases fail closed with
zero endpoint/factor promotion, zero inferred cross-family identity, zero row
drops, and zero silent row additions.

This is appendix-scale evidence about bookkeeping robustness. It does not
discover endpoints, recover factors, generate relations, factor public moduli,
or imply practical RSA breakage.
