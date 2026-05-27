# P411-W01 Result

Status: pass.

## Commands Run

- `python3 problem_411_cross_family_positive_control_theorem_mutation_suite/workstreams/P411-W01-p403-theorem-mutation-suite/p411_p403_theorem_mutation_suite.py --self-test`
- `python3 problem_411_cross_family_positive_control_theorem_mutation_suite/workstreams/P411-W01-p403-theorem-mutation-suite/p411_p403_theorem_mutation_suite.py --self-test --update-manifest`
- `python3 -m json.tool problem_411_cross_family_positive_control_theorem_mutation_suite/workstreams/P411-W01-p403-theorem-mutation-suite/p411_p403_theorem_mutation_report.json >/dev/null`
- `python3 -m json.tool problem_411_cross_family_positive_control_theorem_mutation_suite/artifacts/manifest.json >/dev/null`

## Graph Duplicate Check

The 2026-05-24T05:15:47Z portfolio graph predates P411 and flags the predecessor cluster as duplicate-sensitive. This artifact stays inside the allowed P411 delta: a P403-owned mutation matrix over theorem labels, source-problem ids, citation keys, and attachment statuses. It is not a rebuild of the P376 ledger, P383 public/private join audit, P403 theorem index, or P409 reviewer-risk Lean surface.

## Source Paths

- `problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index.csv`
- `problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index_report.json`

## Mutation Rules

- `theorem_label_deletion`: delete the theorem/Lean source label field and reject the mutated row as unsupported label evidence.
- `source_problem_swap`: rotate the source problem through the closed P403 source-problem vocabulary and reject the mismatch without cross-family identity inference.
- `duplicate_citation_key_injection`: inject a reused citation key marker and quarantine it without row joining or evidence promotion.
- `attachment_status_flip`: rotate the attachment status through the closed P403 status vocabulary and reject the mismatch without status-based promotion.

## Summary Counters

- `p403_rows`: 101
- `rows_with_direct_or_source_labels`: 76
- `rows_missing_explicit_labels`: 25
- `rows_with_intentionally_structural_or_fail_closed_labels`: 48
- `finite_positive_control_endpoint_or_factor_counts`: 14
- `mutated_cases`: 404
- `fail_closed_mutations`: 404
- `unsupported_endpoint_or_factor_promotions`: 0
- `inferred_cross_family_identities`: 0
- `row_drops`: 0
- `silent_row_additions`: 0
- `original_family_totals_preserved`: true

## Manifest Status

`problem_411_cross_family_positive_control_theorem_mutation_suite/artifacts/manifest.json` records the W01 input/output paths, command lines, input and output SHA-256 digests, P403 source counters, mutation counters, duplicate/supersession assessment, self-test status, and blockers.

## Claim Boundary

The artifact supports only finite local fail-closed mutation evidence over the named P403 theorem/citation bridge. It does not claim endpoint discovery, factor recovery, hidden leakage, relation generation, public-N factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

W01 adds appendix-level empirical/replay evidence that corrupted theorem labels, source-problem ids, citation keys, and attachment statuses do not create endpoint/factor promotion evidence or inferred cross-family identities over the fixed P403 rows.
