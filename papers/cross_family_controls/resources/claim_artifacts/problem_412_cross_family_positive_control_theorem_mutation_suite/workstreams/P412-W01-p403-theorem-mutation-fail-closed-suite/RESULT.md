# P412-W01 Result

Status: pass.

## Commands Run

- `python3 problem_412_cross_family_positive_control_theorem_mutation_suite/workstreams/P412-W01-p403-theorem-mutation-fail-closed-suite/p412_p403_theorem_mutation_fail_closed.py --self-test`
- `python3 problem_412_cross_family_positive_control_theorem_mutation_suite/workstreams/P412-W01-p403-theorem-mutation-fail-closed-suite/p412_p403_theorem_mutation_fail_closed.py --self-test --update-manifest`
- `python3 -m json.tool problem_412_cross_family_positive_control_theorem_mutation_suite/workstreams/P412-W01-p403-theorem-mutation-fail-closed-suite/p412_p403_theorem_mutation_fail_closed_report.json >/dev/null`
- `python3 -m json.tool problem_412_cross_family_positive_control_theorem_mutation_suite/artifacts/manifest.json >/dev/null`

## Graph Duplicate Check

The 2026-05-24T05:15:47Z portfolio graph predates P412 and marks the predecessor
cluster as duplicate-sensitive. This artifact stays inside the allowed P412
delta: it mutates the fixed P403 theorem/citation table and does not regenerate
the P376 ledger, the P383 join audit, the completed P403 bridge, or the active
P409 reviewer-risk Lean surface.

## Source Paths

- `problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index_report.json`
- `problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/p403_positive_control_theorem_index.csv`
- `problem_403_cross_family_positive_control_theorem_index/workstreams/P403-W01-positive-control-theorem-index/P403PositiveControlTheoremIndex.lean`

## Mutation Rules

- `theorem_label_deletion`: delete each row's theorem/Lean-source label field and require the row to remain non-identifying, including rows that were already missing explicit labels.
- `source_problem_swap`: rotate each source-problem id through the closed P403 source vocabulary and reject theorem-name, family-label, or prose similarity as identity evidence.
- `duplicate_citation_key_injection`: duplicate the first citation path in each row and quarantine the ambiguity rather than merging identities.
- `attachment_status_flip`: flip fail-closed statuses toward a positive-control-looking status, and explicit statuses toward missing/gap, while permitting no endpoint or factor promotion.

## Summary Counters

- `mutated_cases`: 404
- `fail_closed_mutations`: 404
- `mutation_family_counts`: 101 each for theorem-label deletion, source-problem swap, duplicate citation-key injection, and attachment-status flip
- `unsupported_endpoint_or_factor_promotions`: 0
- `inferred_cross_family_identities`: 0
- `row_drops`: 0
- `silent_row_additions`: 0
- Preserved P403 counters: `row_count=101`, `finite_positive_control_endpoint_or_factor_counts=14`, `rows_with_direct_or_source_labels=76`, `rows_missing_explicit_labels=25`, `ambiguous_attachment_fail_closed=8`, `explicit_constructor_class_fail_closed=18`, `missing_or_gap_attachment_fail_closed=48`, duplicate citation keys empty, row drops empty, silent row additions empty, and P403 Lean check passed.

## Manifest Status

`problem_412_cross_family_positive_control_theorem_mutation_suite/artifacts/manifest.json`
records the W01 inputs, outputs, command lines, SHA-256 digests, preserved P403
counters, mutation counts, zero-counter status, duplicate/supersession
assessment, self-test status, and blockers.

## Claim Boundary

This supports only finite local cross-family positive-control theorem/citation
mutation evidence over the fixed P403 table. It does not claim endpoint
discovery, factor recovery, hidden leakage, relation generation, public-N
factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote
compute relevance, paid API use, private credentials, bounties, leaderboards,
routine tuning, or practical RSA breakage.

## Paper Effect

The result adds an appendix-scale negative-control matrix and reduces reviewer
risk around accidental cross-family identity creation from corrupted theorem
labels, source ids, citation keys, or attachment statuses.
