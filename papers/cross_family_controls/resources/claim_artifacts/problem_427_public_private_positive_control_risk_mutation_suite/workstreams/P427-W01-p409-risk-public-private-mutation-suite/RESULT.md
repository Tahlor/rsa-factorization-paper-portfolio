# P427-W01 Result

Status: pass.

## Commands Run

- `python3 problem_427_public_private_positive_control_risk_mutation_suite/workstreams/P427-W01-p409-risk-public-private-mutation-suite/p427_p409_risk_public_private_mutation_suite.py --self-test`
- `python3 problem_427_public_private_positive_control_risk_mutation_suite/workstreams/P427-W01-p409-risk-public-private-mutation-suite/p427_p409_risk_public_private_mutation_suite.py --self-test --update-manifest`
- `python3 -m json.tool problem_427_public_private_positive_control_risk_mutation_suite/workstreams/P427-W01-p409-risk-public-private-mutation-suite/p427_p409_risk_public_private_mutation_report.json >/dev/null`
- `python3 -m json.tool problem_427_public_private_positive_control_risk_mutation_suite/artifacts/manifest.json >/dev/null`
- `rg -n "endpoint_promotion_acceptances|factor_promotion_acceptances|invented_row_identity_count|silent_row_drops" problem_427_public_private_positive_control_risk_mutation_suite/workstreams/P427-W01-p409-risk-public-private-mutation-suite`

## Graph Duplicate Check

The 2026-05-24T06:13:47Z portfolio graph predates P427 and flags the P409/P383 predecessor cluster as duplicate-sensitive. This artifact stays inside the allowed P427 delta: a P409-specific empirical mutation matrix over retained public/private labels, source-family keys, positive-control identity, attachment status, and reviewer-risk classes. It is not a rebuild of P409/P383/P376/P377/P360/P319/P330 and does not use P411/P425/P403/P420/P424 as canonical inputs.

## Source Paths

- `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_public_private_risk_surface_report.json`
- `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_row_class_projection.csv`
- `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_reviewer_risk_table.csv`
- `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/RESULT.md`
- `problem_409_public_private_positive_control_risk_lean_surface/artifacts/manifest.json`

## Mutation Families

- `public_private_label_flip`
- `source_family_key_deletion`
- `positive_control_identity_collision`
- `attachment_status_ambiguation`
- `reviewer_risk_class_swap`

## Summary Counters

- `row_count`: 143
- `p376_rows`: 101
- `source_union_rows`: 42
- `public_payload_ids`: mut_006, mut_017, mut_028
- `p314_allowed`: 3
- `p314_denied`: 39
- `duplicate_positive_control_identity_keys`: 0
- `unsupported_promotion_rows`: 0
- `unsupported_public_search_promotions`: 0
- `inferred_cross_family_identity_rows`: 0
- `missing_source_family_keys`: 0
- `missing_or_incompatible_joins`: 0
- `p330_ambiguous_attachments`: 8
- `p330_fail_closed_missing_attachments`: 104
- `mutated_cases`: 715
- `fail_closed_mutations`: 715
- `endpoint_promotion_acceptances`: 0
- `factor_promotion_acceptances`: 0
- `unsupported_public_payload_promotions`: 0
- `inferred_cross_family_identity_promotions`: 0
- `missing_source_family_key_acceptances`: 0
- `incompatible_source_union_join_acceptances`: 0
- `ambiguous_attachment_promotions`: 0
- `invented_row_identity_count`: 0
- `silent_row_drops`: 0

## Manifest Status

`problem_427_public_private_positive_control_risk_mutation_suite/artifacts/manifest.json` records the W01 input/output paths, command lines, SHA-256 digests, source counters, mutation family coverage, promotion counters, duplicate/supersession assessment, self-test status, and blockers.

## Claim Boundary

The artifact supports only finite local fail-closed mutation evidence over named P427/P409/P383/P376/P377/P360/P319/P330 artifacts. It does not claim endpoint discovery, factor witness discovery, hidden leakage, public-N factor recovery, cross-family identity inference, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

W01 adds appendix-level empirical/replay evidence that five corrupted public/private reviewer-risk field families over the fixed P409 projection fail closed without manufacturing endpoint or factor evidence.
