# P085-W01 Result

Status: pass.

## Commands Run

- `python3 problem_85_coppersmith_template_support_readiness_gate/workstreams/P085-W01-coppersmith-template-readiness-linter/coppersmith_template_readiness_linter.py --self-test`
- `python3 -m py_compile problem_85_coppersmith_template_support_readiness_gate/workstreams/P085-W01-coppersmith-template-readiness-linter/coppersmith_template_readiness_linter.py`
- `python3 problem_85_coppersmith_template_support_readiness_gate/workstreams/P085-W01-coppersmith-template-readiness-linter/coppersmith_template_readiness_linter.py --update-manifest`
- `python3 -m json.tool problem_85_coppersmith_template_support_readiness_gate/workstreams/P085-W01-coppersmith-template-readiness-linter/coppersmith_template_readiness_verdicts.json >/dev/null`
- `python3 -m json.tool problem_85_coppersmith_template_support_readiness_gate/artifacts/manifest.json >/dev/null`

## Inputs

- P024 source audit: `problem_24_coppersmith_template_source_audit/workstreams/P024-W01-template-source-audit-table/template_source_audit_report.json`
- P057 support/direct-baseline audit: `problem_57_coppersmith_sumset_monomial_budget_gate/workstreams/P057-W01-sumset-monomial-budget-audit/sumset_monomial_budget_audit_report.json`
- P079 support/sumset replay: `problem_79_coppersmith_sumset_support_lower_bound_formal_gate/workstreams/P079-W01-support-sumset-lower-bound-formal-gate/support_sumset_replay_result.json`

## Outputs

- Linter: `coppersmith_template_readiness_linter.py`
- Verdict table: `coppersmith_template_readiness_verdicts.json`
- Compact summary: `coppersmith_template_readiness_summary.csv`
- Manifest: `problem_85_coppersmith_template_support_readiness_gate/artifacts/manifest.json`

## Checked Counts

- P057 rows covered by the linter: 12 / 12.
- P024 rows joined into P057: 9 / 9.
- P079 rows joined into P057: 7 / 7.
- P057 rows with explicit P079 coverage: 7.
- P057 rows without P079 coverage, not treated as covered: 5.

Inherited fail-closed checks:

- P057 `p020_w01_mismatch_count`: 0.
- P057 `p027_w01_mismatch_count`: 0.
- P057 `selected_rows_missing_required_fields`: `[]`.
- P079 `metric_mismatch_count`: 0.
- P024 rows missing from P057: `[]`.
- P079 rows missing from P057: `[]`.

## Verdict Counts

- `control_declared_source_only`: 3.
- `reject_direct_baseline_dominated`: 2.
- `reject_public_rewrite`: 5.
- `reject_redundant_source`: 2.
- `ready_for_narrow_followup`: 0.

## Claim Boundary

The artifact verifies only finite row-level source/support/formal-coverage/direct-baseline readiness classifications over the named P057 rows. It does not claim LLL/BKZ success, Coppersmith recovery, root recovery, ordinary RSA leakage, practical RSA factorization, or a lattice follow-up result.

## Paper Effect

This strengthens the planned intake-gate claim by replacing the prose gap with a rerunnable CPU-local verdict table. It reduces reviewer risk around silent P079 overclaiming because uncovered rows remain explicitly marked with `formal_p079_missing`.

## Closure Recommendation

Recommend manager closure as a reusable intake-gate artifact unless a later manager wants a narrow follow-up based only on the existing verdict table. No row is classified as `ready_for_narrow_followup`.
