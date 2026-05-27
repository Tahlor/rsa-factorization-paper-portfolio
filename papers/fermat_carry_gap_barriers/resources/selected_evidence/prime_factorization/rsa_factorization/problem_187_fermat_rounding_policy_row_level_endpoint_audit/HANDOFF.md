# Handoff

Read `PROBLEM.yaml`, `CLAIMS.yaml`, W01 `RESULT.md`, and W02 `RESULT.md`
first. P187 is closed as goal achieved; the replay and independent verifier
artifacts are complete:

Build a deterministic CPU replay table joining P111 rounding variants, P174 endpoint-normal-form rows, and P179 square-gap balance/source rows into exact_first_success_endpoint, public_window_only, rounding_policy_only, source_only, balance_only, residue_density_only, and unsupported_fermat_endpoint labels.

The replay report is
`workstreams/P187-W01-row-level-endpoint-audit/p187_w01_row_level_endpoint_audit_report.json`.
It covers 405 P111 variants, 33 P174 rows, and 2,534 P179 rows/aggregate units
with zero silent drops, zero invented joins, zero non-endpoint promotions, and
zero inherited drift.

Keep claims bounded to finite retained rows from the named local predecessor
artifacts. Do not run new close-prime searches.

W02 independently parsed the W01 report/table/manifest and predecessor JSON
digests without importing the W01 replay script. It emitted
`workstreams/P187-W02-row-table-independent-verifier/p187_w02_verification_report.json`
with zero failures, zero non-endpoint promotions, zero aggregate-only
promotions, and zero unjoined fail-closed policy mismatches.

This problem should stay closed as appendix evidence unless a concrete defect
is found in the W01 or W02 artifact. Do not create another speculative follow-up
or broaden into a new Fermat search.
