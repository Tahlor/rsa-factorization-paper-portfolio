# P121-W01 Result

## Status

Pass. The CPU-local P121 linter generated a source/support/witness-contract
verdict table and compact CSV summary, then updated the P121 artifact manifest.

## Commands Run

- `python3 problem_121_coppersmith_source_support_witness_contract_gate/workstreams/P121-W01-source-support-witness-contract-linter/p121_source_support_witness_contract_linter.py --self-test`
- `python3 -m py_compile problem_121_coppersmith_source_support_witness_contract_gate/workstreams/P121-W01-source-support-witness-contract-linter/p121_source_support_witness_contract_linter.py`
- `python3 problem_121_coppersmith_source_support_witness_contract_gate/workstreams/P121-W01-source-support-witness-contract-linter/p121_source_support_witness_contract_linter.py --update-manifest`
- `python3 -m json.tool problem_121_coppersmith_source_support_witness_contract_gate/workstreams/P121-W01-source-support-witness-contract-linter/p121_witness_contract_verdicts.json >/dev/null`
- `python3 -m json.tool problem_121_coppersmith_source_support_witness_contract_gate/artifacts/manifest.json >/dev/null`

## Inputs

- `problem_20_coppersmith_source_independence_normal_form/workstreams/P020-W01-source-independence-normal-form-classifier/source_independence_report.json`
- `problem_24_coppersmith_template_source_audit/workstreams/P024-W01-template-source-audit-table/template_source_audit_report.json`
- `problem_43_supplied_prime_bits_coppersmith_boundary/workstreams/P043-W01-supplied-prime-bit-boundary-audit/supplied_prime_bit_boundary_audit_report.json`
- `problem_57_coppersmith_sumset_monomial_budget_gate/workstreams/P057-W01-sumset-monomial-budget-audit/sumset_monomial_budget_audit_report.json`
- `problem_79_coppersmith_sumset_support_lower_bound_formal_gate/workstreams/P079-W01-support-sumset-lower-bound-formal-gate/support_sumset_replay_result.json`
- `problem_85_coppersmith_template_support_readiness_gate/workstreams/P085-W01-coppersmith-template-readiness-linter/coppersmith_template_readiness_verdicts.json`
- `problem_97_coppersmith_readiness_positive_control_fixture_gate/workstreams/P097-W01-positive-control-fixture-gate/p097_positive_control_fixture_report.json`

## Inherited Checks

- P057 `p020_w01_mismatch_count`: 0
- P057 `p027_w01_mismatch_count`: 0
- P079 `metric_mismatch_count`: 0
- P085 fail-closed `pass`: true
- P097 historical drift: 0
- P097 fixture expected-vs-observed mismatches: 0
- P097 safety `pass`: true

## Coverage

- P085 historical readiness rows: 12 required, 12 emitted.
- P097 fixture rows: 7 required, 7 emitted.
- P079 support replay rows: 7 required, 7 emitted.
- Retained P020/P024/P043/P057 source rows: 56 required, 56 emitted.
- Retained source rows joined by stable or explicit mapped row name: 36.
- Retained source rows emitted fail-closed as unjoined: 20.

## Verdict Counts

- `declared_source_only`: 10
- `support_shape_only`: 8
- `direct_baseline_dominated`: 5
- `positive_control_with_witness_payload`: 0
- `missing_endpoint_certificate`: 4
- `reject_public_rewrite`: 26
- `reject_redundant_source`: 9
- `unjoined_retained_source_row`: 20

## Witness And Endpoint Counts

- Witness payload present: 0 rows.
- Endpoint certificate present: 0 rows.
- Source/support-only rows marked witness-ready: 0 rows.
- P097 fixture/control rows lacking payload and endpoint certificate but otherwise
  nonpublic-source candidates were classified as `missing_endpoint_certificate`,
  not as witness-ready.

## Manifest

`artifacts/manifest.json` contains the W01 entry with input paths, command lines,
parameters, output paths, SHA256 digests, inherited checks, coverage counts,
aggregate counts, and safety checks.

## Claim Boundary

The artifact supports only finite contract classification over the named
Coppersmith intake rows and fixtures. It does not claim lattice success,
Coppersmith root recovery, ordinary public-N leakage, practical factoring, or an
RSA break.

## Recommendation

Continue to manager review. A useful next paper-facing step would be a short
appendix note explaining the 20 unjoined retained source rows and why the P097
fixtures contain no explicit witness payload or endpoint certificate.
