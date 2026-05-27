# P737-W01 Result

Status: pass.

## Artifact

Built `report.json`, `accepted_payload_swap_rows.csv`, and
`P679AcceptedPayloadSwap.lean` from the named P722, P729, P730, and P732 local
inputs, with P733, P734, P735, and P736 checked only as duplicate-sensitive
controls. The payload-swap predicate was defined before row generation: each
mutation keeps one accepted P732 subject row and borrows the witness/payload
package from a different accepted P732 row. The borrowed package is recorded
only as an adversarial mutation input.

## Counters

- `accepted_original_rows=136`
- `accepted_extension_rows=104`
- `accepted_payload_packages=240`
- `generated_nonself_payload_swap_mutations=57360`
- `payload_swap_admission_count=0`
- `p011_validator_acceptance_after_payload_swap_count=0`
- `original_class_misclassification_count=0`
- `extension_class_misclassification_count=0`
- `invented_payload_field_count=0`
- `inferred_row_identity_count=0`
- `predecessor_rows_promoted_as_new_factor_evidence=0`
- all solver/search/Coppersmith/lattice/GNFS/remote/GPU counters are `0`
- `unsupported_factor_claims=0`
- `missing_input_count=0`
- `unparsable_input_count=0`

## Commands Run

```text
python3 -m py_compile problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/build_p679_accepted_payload_swap.py
python3 problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/build_p679_accepted_payload_swap.py --p722-report problem_722_p679_accepted_witness_validator_replay_manifest/workstreams/P722-W01-p679-accepted-witness-validator-replay/report.json --p722-rows problem_722_p679_accepted_witness_validator_replay_manifest/workstreams/P722-W01-p679-accepted-witness-validator-replay/p679_validator_replay_rows.csv --p729-report problem_729_p679_certificate_boundary_partition_theorem/workstreams/P729-W01-p679-certificate-boundary-partition-theorem/report.json --p729-rows problem_729_p679_certificate_boundary_partition_theorem/workstreams/P729-W01-p679-certificate-boundary-partition-theorem/p679_certificate_boundary_partition_rows.csv --p730-report problem_730_p679_family_adapter_extension_partition/workstreams/P730-W01-p679-family-adapter-extension-partition/report.json --p730-rows problem_730_p679_family_adapter_extension_partition/workstreams/P730-W01-p679-family-adapter-extension-partition/extension_partition_rows.csv --p732-report problem_732_p679_original_extension_certificate_admission_surface/workstreams/P732-W01-p679-original-extension-certificate-admission-surface/report.json --p732-rows problem_732_p679_original_extension_certificate_admission_surface/workstreams/P732-W01-p679-original-extension-certificate-admission-surface/p679_admission_surface_rows.csv --p733-report problem_733_p679_original_required_field_deletion_falsifier/workstreams/P733-W01-p679-original-required-field-deletion-falsifier/report.json --p734-report problem_734_p679_admission_key_collision_falsifier/workstreams/P734-W01-p679-admission-key-collision-falsifier/report.json --p735-report problem_735_p679_denied_source_splice_nonpromotion_falsifier/workstreams/P735-W01-p679-denied-source-splice-nonpromotion-falsifier/report.json --p736-report problem_736_p679_accepted_source_swap_nonpromotion_falsifier/workstreams/P736-W01-p679-accepted-source-swap-nonpromotion-falsifier/report.json --out-json problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/report.json --out-csv problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/accepted_payload_swap_rows.csv --out-lean problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/P679AcceptedPayloadSwap.lean
python3 -m json.tool problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/report.json >/tmp/p737_accepted_payload_swap_report.json
python3 CSV header and 57,360-row parse check for accepted_payload_swap_rows.csv
lean problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier/P679AcceptedPayloadSwap.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_737_p679_accepted_payload_swap_nonpromotion_falsifier/workstreams/P737-W01-p679-accepted-payload-swap-nonpromotion-falsifier || true
```

## Claim Boundary

This is finite adversarial nonpromotion evidence over completed toy
RSA-semiprime P722/P729/P730/P732 artifacts only, with P733/P734/P735/P736 used
as controls. It does not construct certificates, infer same-row witness,
product/certificate, source, row, class, or P011 validator identity, run factor
search, or claim practical RSA breakage.

## Paper Effect

Weakens accepted witness/payload transfer as a certificate-laundering shortcut
and reduces reviewer risk for the certificate_multiplier_controls lane with
mixed JSON/CSV/Lean evidence.
