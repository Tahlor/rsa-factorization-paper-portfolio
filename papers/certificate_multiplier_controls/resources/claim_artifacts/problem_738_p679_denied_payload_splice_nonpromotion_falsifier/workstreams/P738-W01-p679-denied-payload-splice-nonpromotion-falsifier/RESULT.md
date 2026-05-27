# P738-W01 Result

Status: pass.

## Artifact

Built `report.json`, `denied_payload_splice_rows.csv`, and
`P679DeniedPayloadSplice.lean` from the named P723, P722, P730, and P732 local
inputs, with P735 and P737 checked only as duplicate-sensitive controls. The
payload-splice predicate was defined before row generation: each mutation keeps
one P723 minimal denied representative and borrows one accepted witness/payload
package from either the P722 original accepted rows or the P730 extension
accepted rows, cross-checked by P732 explicit row-local keys. The borrowed
package is recorded only as an adversarial mutation input.

## Counters

- `p723_minimal_denial_rows=80`
- `accepted_original_payload_packages=136`
- `accepted_extension_payload_packages=104`
- `accepted_payload_packages=240`
- `generated_denied_payload_splice_mutations=19200`
- `payload_splice_admission_count=0`
- `p011_validator_acceptance_after_payload_splice_count=0`
- `denied_class_misclassification_count=0`
- `invented_payload_field_count=0`
- `inferred_row_identity_count=0`
- `predecessor_rows_promoted_as_new_factor_evidence=0`
- all solver/search/Coppersmith/lattice/GNFS/remote/GPU counters are `0`
- `unsupported_factor_claims=0`
- `missing_input_count=0`
- `unparsable_input_count=0`

## Commands Run

```text
python3 -m py_compile problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/build_p679_denied_payload_splice.py
python3 problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/build_p679_denied_payload_splice.py --p723-report problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/report.json --p723-rows problem_723_p679_denial_reason_minimal_counterexample_corpus/workstreams/P723-W01-p679-denial-reason-minimal-counterexample-corpus/p679_minimal_denial_rows.csv --p722-report problem_722_p679_accepted_witness_validator_replay_manifest/workstreams/P722-W01-p679-accepted-witness-validator-replay/report.json --p722-rows problem_722_p679_accepted_witness_validator_replay_manifest/workstreams/P722-W01-p679-accepted-witness-validator-replay/p679_validator_replay_rows.csv --p730-report problem_730_p679_family_adapter_extension_partition/workstreams/P730-W01-p679-family-adapter-extension-partition/report.json --p730-rows problem_730_p679_family_adapter_extension_partition/workstreams/P730-W01-p679-family-adapter-extension-partition/extension_partition_rows.csv --p732-report problem_732_p679_original_extension_certificate_admission_surface/workstreams/P732-W01-p679-original-extension-certificate-admission-surface/report.json --p732-rows problem_732_p679_original_extension_certificate_admission_surface/workstreams/P732-W01-p679-original-extension-certificate-admission-surface/p679_admission_surface_rows.csv --p735-report problem_735_p679_denied_source_splice_nonpromotion_falsifier/workstreams/P735-W01-p679-denied-source-splice-nonpromotion-falsifier/report.json --p737-report problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/report.json --out-json problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/report.json --out-csv problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/denied_payload_splice_rows.csv --out-lean problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/P679DeniedPayloadSplice.lean
python3 -m json.tool problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/report.json >/tmp/p738_denied_payload_splice_report.json
python3 CSV header and 19,200-row parse check for denied_payload_splice_rows.csv
lean problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/P679DeniedPayloadSplice.lean
```

## Claim Boundary

This is finite adversarial nonpromotion evidence over completed toy
RSA-semiprime P722/P723/P730/P732 artifacts only, with P735/P737 used as
controls. It does not construct certificates, infer same-row witness,
product/certificate, source, row, P011 validator identity, or factor evidence,
run factor search, or claim practical RSA breakage.

## Paper Effect

Weakens denied-row witness/payload transfer as a certificate-laundering
shortcut and reduces reviewer risk for the certificate_multiplier_controls lane
with mixed JSON/CSV/Lean evidence.
